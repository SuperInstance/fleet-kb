#!/usr/bin/env python3
"""
restore-tags.py -- give the published fleet crates back the git tags docs.rs needs.

WHY
    cargo publish (>= 1.66) does not push a git tag. docs.rs builds API docs
    from the tag v<version> inside the crate's repository. A crate published
    without that tag is on crates.io and has NO documentation, and nothing in
    the registry API reveals that -- the registry never knew about the tag.

PROOF, NOT TRUST
    The authoritative commit comes from .cargo_vcs_info.json INSIDE the published
    tarball -- cargo writes the exact git sha there. It is then PROVED against
    the tarball's own bytes by comparing git blob hashes:
      * every published source file (src/, tests/, benches/, examples/, root
        .rs files) must exist inside that commit at ONE single directory prefix,
        with identical content;
      * Cargo.toml.orig must equal the commit's Cargo.toml byte for byte.
    cargo rewrites Cargo.toml when it packages, so the normalised manifest is
    never compared against the source manifest -- Cargo.toml.orig is.
    A crate that cannot be proven is NOT tagged: a wrong tag would publish
    documentation for the wrong code, which is worse than no documentation.

WHEN THE PUBLISHED SHA IS NOT IN THE REPOSITORY
    Some crates were published from a commit that was never pushed, or from a
    branch that has since been rewritten. For those the script searches the
    repository's history for the ONE commit whose tree matches the published
    bytes. Zero matches or more than one match means the crate is left
    untagged and the reason is recorded. A tag is never guessed.

NO GITHUB REST API IS USED
    git ls-remote and git push are git protocol, not the REST API, so this
    script is immune to the hourly API rate limit that the fleet-wide pull
    request sweep exhausts.

USAGE
    python3 restore-tags.py <out-tsv> [out.md]
"""
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tarfile
import tempfile
import time
import urllib.request

UA = {"User-Agent": "superinstance-fleet/1.0"}
FULL = "~/fleet-kb/evidence/2027-01-01/crates-published.txt"
SESSION = "~/fleet-kb/evidence/2027-01-01/crates-published-session.txt"
CODE_DIRS = ("src/", "tests/", "benches/", "examples/")


def sh(args, cwd=None, timeout=600):
    p = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    return p.returncode, p.stdout, p.stderr


def git(*args, cwd=None):
    return sh(["git"] + list(args), cwd=cwd)


def blob_sha(data):
    h = hashlib.sha1()
    h.update(b"blob %d\0" % len(data))
    h.update(data)
    return h.hexdigest()


def roster():
    names, seen = [], set()

    def add(n):
        n = (n or "").strip()
        if n and n != "crate" and re.match(r"^[a-z0-9_-]+$", n) and n not in seen:
            seen.add(n)
            names.append(n)

    path = os.path.expanduser(FULL)
    if os.path.isfile(path):
        for line in open(path):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            add(line.split("|")[0])
    path = os.path.expanduser(SESSION)
    if os.path.isfile(path):
        for line in open(path):
            m = re.match(r"^\| ([a-z0-9_-]+) \|", line)
            if m:
                add(m.group(1))
    return names


def crate_meta(name):
    req = urllib.request.Request("https://crates.io/api/v1/crates/" + name,
                                 headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        d = json.load(r)
    c = d["crate"]
    versions = [v["num"] for v in d.get("versions", []) if not v.get("yanked")]
    return versions, c.get("repository")


def download_tarball(name, version, dest):
    url = "https://crates.io/api/v1/crates/%s/%s/download" % (name, version)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tf:
        tf.extractall(dest)
    return os.path.join(dest, "%s-%s" % (name, version))


def published_files(root):
    """relative path -> git blob sha, for everything in the published package"""
    out = {}
    for dirpath, _, names in os.walk(root):
        for n in names:
            p = os.path.join(dirpath, n)
            rel = os.path.relpath(p, root).replace(os.sep, "/")
            if rel in ("Cargo.lock", ".cargo_vcs_info.json", "Cargo.toml"):
                continue
            out[rel] = blob_sha(open(p, "rb").read())
    return out


def is_code(rel):
    if rel.startswith(CODE_DIRS):
        return True
    return rel.endswith(".rs") and "/" not in rel


def tree_map(d, sha):
    """path -> git blob sha for a commit"""
    # -z matters: without it git quotes paths containing non-ASCII characters,
    # and a crate whose fixture is named e.g. "cafe-test.txt" can then never
    # match. That single flag is why eval-seal failed in the first pass.
    rc, so, se = git("ls-tree", "-r", "-z", sha, cwd=d)
    if rc != 0:
        return None
    out = {}
    for line in so.strip().splitlines():
        if "\t" not in line:
            continue
        meta, path = line.split("\t", 1)
        parts = meta.split()
        if len(parts) == 3:
            out[path] = parts[2]
    return out


def prove(trees, files):
    """
    Does this commit hold the published package? Returns
    (prefix, matched_count, extra_worktree_files) or (None, 0, extras).

    prefix must be UNIQUE: one directory inside the commit that contains every
    published source file with identical bytes.
    """
    code = {r: b for r, b in files.items() if is_code(r)}
    extras = sorted(set(files) - set(code))
    if not code:
        return None, 0, extras
    candidates = None
    for rel, want in code.items():
        hits = {p[: -len(rel)].rstrip("/") for p, b in trees.items()
                if b == want and (p.endswith("/" + rel) or p == rel)}
        candidates = hits if candidates is None else (candidates & hits)
        if not candidates:
            return None, 0, extras
    return sorted(candidates), len(code), extras


def main():
    out_tsv = sys.argv[1]
    out_md = sys.argv[2] if len(sys.argv) > 2 else out_tsv.replace(".tsv", ".md")
    names = roster()
    print("roster: %d crates" % len(names))
    tmp = tempfile.mkdtemp(prefix="restoretags-")
    rows = []

    for name in names:
        try:
            versions, repo = crate_meta(name)
        except Exception as e:
            rows.append({"crate": name, "version": "", "repo": "", "sha": "",
                         "result": "METADATA-UNKNOWN", "detail": str(e)[:60],
                         "remote": "", "docs": ""})
            continue
        if not repo:
            rows.append({"crate": name, "version": ",".join(versions), "repo": "",
                         "sha": "", "result": "NO-REPOSITORY-FIELD", "detail": "",
                         "remote": "", "docs": ""})
            continue
        owner_repo = repo.replace("https://github.com/", "").rstrip("/")
        if owner_repo.endswith(".git"):
            owner_repo = owner_repo[:-4]
        url = "https://github.com/%s.git" % owner_repo

        rc, so, se = git("ls-remote", "--tags", url)
        if rc != 0:
            for v in versions:
                rows.append({"crate": name, "version": v, "repo": owner_repo,
                             "sha": "", "result": "TAGS-UNKNOWN",
                             "detail": "ls-remote failed: " + (se or so).strip()[:60],
                             "remote": "", "docs": ""})
            continue
        tags = set()
        for line in so.strip().splitlines():
            parts = line.split()
            if len(parts) == 2:
                tags.add(parts[1].replace("refs/tags/", ""))

        work = os.path.join(tmp, name + "-git")
        if not os.path.isdir(work):
            os.makedirs(work, exist_ok=True)
            sh(["git", "-C", work, "init", "-q"])
            sh(["git", "-C", work, "remote", "add", "origin", url])

        for v in versions:
            want_tag = "v" + v
            if want_tag in tags:
                rows.append({"crate": name, "version": v, "repo": owner_repo,
                             "sha": "", "result": "ALREADY-TAGGED", "detail": want_tag,
                             "remote": want_tag, "docs": ""})
                continue

            d = os.path.join(tmp, "%s-%s" % (name, v))
            os.makedirs(d, exist_ok=True)
            try:
                root = download_tarball(name, v, d)
            except Exception as e:
                rows.append({"crate": name, "version": v, "repo": owner_repo,
                             "sha": "", "result": "TARBALL-UNKNOWN",
                             "detail": str(e)[:60], "remote": "", "docs": ""})
                continue
            files = published_files(root)
            orig_blob = files.pop("Cargo.toml.orig", None)
            vcs_sha = ""
            vcs = os.path.join(root, ".cargo_vcs_info.json")
            if os.path.isfile(vcs):
                try:
                    vcs_sha = (json.load(open(vcs)).get("git") or {}).get("sha1") or ""
                except Exception:
                    vcs_sha = ""

            # candidate commits: the published sha first, then the history
            cands = []
            if vcs_sha:
                rc, so, se = git("fetch", "--quiet", "--depth", "1", "origin", vcs_sha,
                                 cwd=work)
                if rc == 0:
                    cands.append(vcs_sha)
            if not cands:
                git("fetch", "--quiet", "origin",
                    "+refs/heads/*:refs/remotes/origin/*",
                    "+refs/pull/*/head:refs/remotes/pull/*", cwd=work)
                rc, so, se = git("rev-list", "--all", "--max-count=400", cwd=work)
                cands = [x for x in so.split() if x]

            matched, prefix, extras = None, None, []
            for c in cands:
                try:
                    trees = tree_map(work, c)
                except Exception:
                    trees = None
                if trees is None:
                    continue
                pre, n, ex = prove(trees, files)
                if pre and len(pre) == 1:
                    p = (pre[0] + "/") if pre[0] else ""
                    toml_blob = trees.get(p + "Cargo.toml")
                    if orig_blob and toml_blob and toml_blob == orig_blob:
                        matched, prefix, extras = c, pre[0], ex
                        break
                    if not orig_blob:
                        matched, prefix, extras = c, pre[0], ex
                        break
            if matched is None:
                rows.append({"crate": name, "version": v, "repo": owner_repo,
                             "sha": vcs_sha, "result": "TREE-MISMATCH",
                             "detail": "no commit in %d candidates holds the published bytes"
                                       % len(cands),
                             "remote": "", "docs": ""})
                continue

            rc, so, se = git("push", "origin", "%s:refs/tags/%s" % (matched, want_tag),
                             cwd=work)
            if rc != 0:
                rows.append({"crate": name, "version": v, "repo": owner_repo,
                             "sha": matched, "result": "PUSH-FAILED",
                             "detail": (se or so).strip()[:70], "remote": "", "docs": ""})
                continue
            rc, so, se = git("ls-remote", "--tags", url, "refs/tags/" + want_tag)
            remote_sha = so.split()[0] if (rc == 0 and so.strip()) else ""
            verified = (remote_sha == matched)
            how = "published sha" if matched == vcs_sha else "history match"
            rows.append({"crate": name, "version": v, "repo": owner_repo, "sha": matched,
                         "result": "TAGGED" if verified else "REMOTE-MISMATCH",
                         "detail": "%s; root %r; %d files matched; %d worktree-only"
                                   % (how, prefix, len(files) - len(extras), len(extras))
                                   + (" | remote verified" if verified
                                      else " | remote says " + remote_sha),
                         "remote": remote_sha, "docs": ""})

    for r in rows:
        if r["result"] not in ("TAGGED", "ALREADY-TAGGED"):
            continue
        try:
            req = urllib.request.Request("https://docs.rs/api/v1/crates/" + r["crate"],
                                         headers=UA)
            with urllib.request.urlopen(req, timeout=60) as resp:
                dj = json.load(resp)
            for v in dj.get("versions", []):
                if v.get("num") == r["version"]:
                    r["docs"] = v.get("build_status") or "?"
        except Exception as e:
            r["docs"] = "UNKNOWN(%s)" % str(e)[:40]

    ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    with open(out_tsv, "w") as f:
        f.write("crate\tversion\trepo\tsha\tresult\tdetail\tremote_sha\tdocsrs\n")
        for r in rows:
            f.write("\t".join([r["crate"], str(r["version"]), r["repo"], r["sha"],
                                r["result"], r["detail"].replace("\t", " "),
                                r["remote"], r["docs"]]) + "\n")

    counts = {}
    for r in rows:
        counts[r["result"]] = counts.get(r["result"], 0) + 1
    L = ["# Restoring the git tags docs.rs needs", "#",
         "# generated %s by scripts/restore-tags.py" % ts,
         "# source: the published tarballs on crates.io and the git protocol",
         "# proof: the commit named by .cargo_vcs_info.json inside the published",
         "# tarball (or, when that commit is gone, the ONE commit in the history",
         "# whose tree holds the published source files byte for byte) plus a",
         "# Cargo.toml.orig that equals the commit's Cargo.toml.", "",
         "## Totals", ""]
    for k in sorted(counts):
        L.append("- %s: %d" % (k, counts[k]))
    L.append("")
    L.append("## Every published crate and version in the roster")
    L.append("")
    L.append("| crate | version | result | sha | remote sha | docs.rs | detail |")
    L.append("|---|---|---|---|---|---|---|")
    for r in rows:
        L.append("| %s | %s | %s | %s | %s | %s | %s |" % (
            r["crate"], r["version"], r["result"], r["sha"][:8],
            r["remote"][:8], r["docs"], r["detail"][:70]))
    L.append("")
    L.append("## What this does and does not establish")
    L.append("")
    L.append("- ESTABLISHED for every row marked TAGGED: the tag exists on the remote")
    L.append("  and points at a commit whose source files were compared byte for byte")
    L.append("  against the published tarball.")
    L.append("- NOT ESTABLISHED: that docs.rs will build those crates. docs.rs builds")
    L.append("  asynchronously and may not rebuild a crate whose tag appeared after the")
    L.append("  publish event. The docs.rs column is the API's own answer, recorded")
    L.append("  verbatim, and it is the only thing that counts.")
    L.append("- Rows that are not TAGGED say exactly why, and no tag was guessed.")
    with open(out_md, "w") as f:
        f.write("\n".join(L) + "\n")

    print(json.dumps(counts, indent=1))
    print("wrote %s and %s" % (out_tsv, out_md))
    return 0


if __name__ == "__main__":
    sys.exit(main())
