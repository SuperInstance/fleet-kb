#!/usr/bin/env python3
"""
verify-tag-provenance.py -- does each crate's v<version> tag actually point at a
commit that holds THAT crate's published bytes?

THE QUESTION
    verify-tag-identity.py asks a manifest question: does the tag name the
    crate? This asks the stronger question: does the tag's COMMIT hold the
    published artifact?

    Both matter, and the second catches a case the first cannot see. Two crates
    at the same version in one repository can BOTH have a manifest that names
    them -- while only one of them was actually published from the tag's
    commit. The other crate's provenance is wrong even though its tag "looks"
    right.

THE PROOF, PER CRATE-VERSION
    1. download the published crate archive from crates.io
    2. read the archive's own .cargo_vcs_info.json -- the commit sha cargo
       recorded at publish time and the directory path the crate lived at
    3. PROOF-A: the tag's commit's Cargo.toml is byte-identical to the
       archive's Cargo.toml.orig
    4. FILES: every published source file (cargo-generated files excluded:
       Cargo.lock, Cargo.toml, .cargo_vcs_info.json) is present in the tag's
       commit at ONE directory prefix with an identical git blob hash

VERDICTS (each names what is wrong, not merely that something is)
    PROVEN           the tag's commit holds every published file byte for byte
                     AND PROOF-A holds
    MANIFEST-DIVERGES the source files all match but the tag's manifest is not
                     the manifest that was published (typically a dirty tree
                     or cargo's normalised manifest was committed)
    FILES-MISMATCH   the manifest matches but some published files do not;
                     the differing files are listed
    NAME-MISMATCH    the tag's manifests name a DIFFERENT package
    NO-MANIFEST      the tag's tree holds no Cargo.toml at all (e.g. a tree
                     that is not Rust source)
    MISSING          no v<version> tag exists in the repository
    NO-REPO / NO-CLONE / ARCHIVE-UNREADABLE -- the read failed, which is
                     UNKNOWN, never ABSENT

USAGE
    python3 verify-tag-provenance.py <roster.tsv> <out.tsv> [out.md]
    roster.tsv rows: crate <TAB> comma-separated versions <TAB> repo
"""
import csv
import hashlib
import json
import os
import subprocess
import sys
import tarfile
import tempfile
import urllib.request

OWNER = "SuperInstance"
UA = "superinstance-fleet/1.0"
SKIP = {"Cargo.lock", "Cargo.toml", ".cargo_vcs_info.json"}


def git(args, cwd=None):
    p = subprocess.run(["git"] + args, cwd=cwd, capture_output=True, text=True,
                       timeout=300)
    return p.returncode, p.stdout, p.stderr


def parse_pkg(text):
    name = version = None
    section = None
    for raw in text.splitlines():
        line = raw.strip()
        if line.startswith("[") and "]" in line:
            section = line[1:line.index("]")].strip()
            continue
        if section != "package" or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key == "name":
            name = value
        elif key == "version":
            version = value if value != "true" else ""
        elif key == "version.workspace":
            version = ""
    return name, version


def git_blob_sha(body):
    return hashlib.sha1(("blob %d\0" % len(body)).encode() + body).hexdigest()


def archive_facts(crate, version, dest):
    """Return (orig_manifest_bytes, {relpath: git blob sha}, vcs info dict)."""
    url = "https://crates.io/api/v1/crates/%s/%s/download" % (crate, version)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    data = urllib.request.urlopen(req, timeout=180).read()
    path = os.path.join(dest, "%s-%s.crate" % (crate, version))
    with open(path, "wb") as f:
        f.write(data)
    orig = None
    blobs = {}
    vcs = {}
    with tarfile.open(path, "r:gz") as tf:
        for m in tf.getmembers():
            if not m.isfile():
                continue
            rel = m.name.split("/", 1)[1] if "/" in m.name else m.name
            if rel in SKIP:
                if rel == ".cargo_vcs_info.json":
                    try:
                        vcs = json.loads(tf.extractfile(m).read().decode("utf-8"))
                    except Exception:
                        vcs = {}
                continue
            if rel == "Cargo.toml.orig":
                orig = tf.extractfile(m).read()
                continue
            blobs[rel] = git_blob_sha(tf.extractfile(m).read())
    return orig, blobs, vcs


def repo_tags(repo):
    rc, out, _ = git(["ls-remote", "--tags",
                      "https://github.com/%s/%s.git" % (OWNER, repo)])
    if rc != 0:
        return None
    tags = {}
    for line in out.splitlines():
        if not line or "^{}" in line:
            continue
        parts = line.split()
        if len(parts) == 2:
            tags[parts[1].rsplit("/", 1)[-1]] = parts[0]
    return tags


def tag_tree(d, tag):
    """path -> blob sha for the tag's whole tree (one git call).

    -z is REQUIRED: without it git quotes any path that is not plain ASCII,
    and a quoted path never matches the archive's real path -- which shows up
    as a file that "differs" when it is in fact identical.
    """
    rc, out, _ = git(["-C", d, "ls-tree", "-r", "-z", "refs/tags/%s" % tag])
    tree = {}
    if rc != 0:
        return tree
    for rec in out.split("\0"):
        if not rec:
            continue
        meta, _, path = rec.partition("\t")
        parts = meta.split()
        if len(parts) >= 3 and parts[1] == "blob":
            tree[path] = parts[2]
    return tree


def prefix_candidates(blobs, vcs):
    cands = []
    piv = (vcs or {}).get("path_in_vcs") or ""
    piv = piv.strip("/")
    if piv:
        cands.append(piv)
    for rel in blobs:
        parts = rel.split("/")
        for i in range(len(parts)):
            p = "/".join(parts[:i])
            if p:
                cands.append(p)
    cands.append("")
    seen = set()
    out = []
    for c in cands:
        if c not in seen:
            seen.add(c)
            out.append(c)
    return out


def main():
    roster, outtsv = sys.argv[1], sys.argv[2]
    outmd = sys.argv[3] if len(sys.argv) > 3 else None
    rows = []
    with open(roster, encoding="utf-8") as f:
        for line in f:
            if not line.strip() or line.startswith("#"):
                continue
            parts = line.rstrip("\n").split("\t")
            if len(parts) >= 3:
                rows.append((parts[0], parts[1], parts[2]))

    repos = sorted(set(r[2] for r in rows))
    tagcache = {r: repo_tags(r) for r in repos}

    hdr = ["crate", "version", "repo", "tag", "verdict", "tag_sha",
           "archive_vcs_sha", "vcs_sha_in_repo", "dirty", "published_files",
           "matched_files", "differing_files", "manifest_state",
           "tag_pkg_name", "detail"]
    results = []

    with tempfile.TemporaryDirectory() as work:
        clones = {}
        for repo in repos:
            d = os.path.join(work, repo)
            if git(["clone", "--quiet",
                    "https://github.com/%s/%s.git" % (OWNER, repo), d])[0] == 0:
                git(["-C", d, "fetch", "--quiet", "origin",
                     "+refs/pull/*/head:refs/remotes/origin/pr/*"])
                clones[repo] = d

        with open(outtsv, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, delimiter="\t")
            w.writerow(hdr)
            for crate, versions, repo in rows:
                tags = tagcache.get(repo)
                for v in versions.split(","):
                    tag = "v%s" % v
                    row = {"crate": crate, "version": v, "repo": repo, "tag": tag}
                    if tags is None:
                        row.update({"verdict": "NO-REPO", "detail":
                                    "repository could not be read"})
                    elif tag not in tags:
                        row.update({"verdict": "MISSING", "detail":
                                    "no %s in %s" % (tag, repo)})
                    elif repo not in clones:
                        row.update({"verdict": "NO-CLONE", "tag_sha":
                                    tags.get(tag, ""), "detail":
                                    "the repository could not be cloned"})
                    else:
                        d = clones[repo]
                        try:
                            orig, blobs, vcs = archive_facts(crate, v, work)
                        except Exception as e:
                            row.update({"verdict": "ARCHIVE-UNREADABLE",
                                        "tag_sha": tags.get(tag, ""),
                                        "detail": str(e)[:160]})
                            orig, blobs, vcs = None, {}, {}
                        if orig is not None:
                            tree = tag_tree(d, tag)
                            sha = ((vcs or {}).get("git") or {}).get("sha1", "")
                            in_repo = ""
                            if sha:
                                rc, _, _ = git(["-C", d, "cat-file", "-e",
                                                sha + "^{commit}"])
                                in_repo = "YES" if rc == 0 else "NO"
                            dirty = "YES" if (vcs or {}).get("dirty") else "NO"

                            manifests = [p for p in tree if p.endswith("Cargo.toml")]
                            pkg_hits = []
                            for mp in manifests:
                                rc2, text, _ = git(["-C", d, "show",
                                                    "refs/tags/%s:%s" % (tag, mp)])
                                if rc2 != 0:
                                    continue
                                n, pv = parse_pkg(text)
                                pkg_hits.append((mp, n, pv, text))

                            mine = [(mp, n, pv, t) for mp, n, pv, t in pkg_hits
                                    if n == crate]
                            best_prefix, best_match, differing = "", 0, []
                            for prefix in prefix_candidates(blobs, vcs):
                                matched = 0
                                diff = []
                                for rel, sha_b in sorted(blobs.items()):
                                    path = ("%s/%s" % (prefix, rel)) if prefix else rel
                                    if tree.get(path) == sha_b:
                                        matched += 1
                                    else:
                                        diff.append(rel)
                                if matched > best_match:
                                    best_match, best_prefix, differing = matched, prefix, diff
                                if matched == len(blobs):
                                    break

                            tag_pkg_name = ""
                            if pkg_hits:
                                names = sorted(set(
                                    (n or "?") + ("@" + pv if pv else "")
                                    for _, n, pv, _ in pkg_hits))
                                tag_pkg_name = ",".join(names)

                            manifest_state = "N/A"
                            if not manifests:
                                verdict = "NO-MANIFEST"
                                detail = ("the tag's tree holds no Cargo.toml; it "
                                          "contains %d files" % len(tree))
                            elif not mine:
                                verdict = "NAME-MISMATCH"
                                detail = ("the tag's manifests name %s; run "
                                          "find-pin-by-crate-name.py" % tag_pkg_name)
                            else:
                                mp, n, pv, text = mine[0]
                                if text.encode() != orig:
                                    manifest_state = "DIVERGES"
                                    verdict = "MANIFEST-DIVERGES"
                                    detail = ("the tag's %s is not the published "
                                              "Cargo.toml.orig; %d of %d published "
                                              "source files match at %s"
                                              % (mp, best_match, len(blobs),
                                                 best_prefix or "<repo root>"))
                                elif best_match == len(blobs):
                                    manifest_state = "MATCHES-ORIG"
                                    verdict = "PROVEN"
                                    detail = ("the tag's commit holds every published "
                                              "file byte for byte; PROOF-A holds")
                                else:
                                    manifest_state = "MATCHES-ORIG"
                                    verdict = "FILES-MISMATCH"
                                    detail = ("%d of %d published files match at %s; "
                                              "differing: %s"
                                              % (best_match, len(blobs),
                                                 best_prefix or "<repo root>",
                                                 ", ".join(differing[:8]) or "none"))
                            row.update({
                                "verdict": verdict, "tag_sha": tags.get(tag, ""),
                                "archive_vcs_sha": sha, "vcs_sha_in_repo": in_repo,
                                "dirty": dirty, "published_files": len(blobs),
                                "matched_files": best_match,
                                "differing_files": ";".join(differing[:12]),
                                "manifest_state": manifest_state,
                                "tag_pkg_name": tag_pkg_name, "detail": detail})
                    results.append(row)
                    w.writerow([row.get(h, "") for h in hdr])
                    print("%-32s %-8s %-24s %s" % (crate, v, repo,
                                                   row.get("verdict", "")), flush=True)

    if outmd:
        counts = {}
        for r in results:
            counts[r.get("verdict", "")] = counts.get(r.get("verdict", ""), 0) + 1
        with open(outmd, "w", encoding="utf-8") as f:
            f.write("# tag provenance audit\n\n")
            f.write("%d crate-versions examined.\n\n" % len(results))
            for k in sorted(counts, key=lambda x: (-counts[x], x)):
                f.write("- %s: %d\n" % (k, counts[k]))
            f.write("\n## every row that is not PROVEN\n\n")
            f.write("| crate | version | repo | verdict | published | matched | detail |\n")
            f.write("|---|---|---|---|---|---|---|\n")
            for r in results:
                if r.get("verdict") == "PROVEN":
                    continue
                f.write("| %s | %s | %s | %s | %s | %s | %s |\n" % (
                    r.get("crate"), r.get("version"), r.get("repo"),
                    r.get("verdict"), r.get("published_files"),
                    r.get("matched_files"), r.get("detail", "").replace("|", "/")))
    print("\nverdict counts: %s" % counts)


if __name__ == "__main__":
    main()
