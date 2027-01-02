#!/usr/bin/env python3
"""
push-proven-tags.py -- push the git tags that docs.rs needs, but only after
re-proving each one against the published bytes.

WHY A SEPARATE SCRIPT
    scripts/restore-tags.py finds candidates itself and proved 34 tags. The
    remaining candidates needed a deeper search (every ref, every commit, the
    history matching by content) and were produced by a lane, so they are
    inputs here rather than something this script rediscovers. A lane's
    candidate is an accusation, not a receipt: this script re-proves each one
    before the tag moves.

THE PROOF, PER CANDIDATE
    1. the candidate commit exists on the remote
    2. every published source file (src/, tests/, benches/, examples/, root
       .rs files) exists in that commit at ONE directory prefix with an
       identical git blob hash
    3. the commit's Cargo.toml carries the PUBLISHED version number
    4. the tag is absent, or already points exactly here

    Step 3 is what caught the one candidate that would have been wrong:
    tagging si-conservation-enforcer 0.1.1 at the published sha would have
    published a crate whose own manifest says 0.1.0.

    The tree is read with "git ls-tree -r -z" deliberately: without -z, git
    quotes paths containing non-ASCII characters, and a crate whose fixture is
    named "cafe-test.txt" (with non-ASCII characters) can then never match.
    That single missing flag is why eval-seal failed in the first pass.

USAGE
    python3 push-proven-tags.py <candidates.tsv> <out.tsv>
    candidates.tsv rows: crate <TAB> version <TAB> repo <TAB> sha <TAB> note
"""
import datetime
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
CODE_DIRS = ("src/", "tests/", "benches/", "examples/")


def sh(args, cwd=None, timeout=300):
    p = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    return p.returncode, p.stdout, p.stderr


def git(*args, cwd=None):
    return sh(["git"] + list(args), cwd=cwd)


def blob_sha(data):
    h = hashlib.sha1()
    h.update(b"blob %d\0" % len(data))
    h.update(data)
    return h.hexdigest()


def published(crate, version):
    """published source files -> blob sha, plus the published version"""
    url = "https://crates.io/api/v1/crates/%s/%s/download" % (crate, version)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    files, version_in_manifest = {}, ""
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tf:
        for m in tf.getmembers():
            if not m.isfile():
                continue
            rel = m.name.split("/", 1)[1] if "/" in m.name else ""
            if rel in ("Cargo.lock", ".cargo_vcs_info.json", "Cargo.toml"):
                continue
            body = tf.extractfile(m).read()
            if rel == "Cargo.toml.orig":
                mm = re.search(r'^version\s*=\s*"([^"]+)"',
                               body.decode("utf-8", "replace"), re.M)
                if mm:
                    version_in_manifest = mm.group(1)
            files[rel] = blob_sha(body)
    code = {r: b for r, b in files.items()
            if r.startswith(CODE_DIRS) or (r.endswith(".rs") and "/" not in r)}
    return code, files, version_in_manifest


def tree_map(d, sha):
    """path -> blob sha for a commit, with -z so non-ASCII paths survive"""
    rc, so, se = git("ls-tree", "-r", "-z", sha, cwd=d)
    if rc != 0:
        return None
    out = {}
    for entry in so.split("\0"):
        if not entry:
            continue
        meta, _, path = entry.partition("\t")
        parts = meta.split()
        if len(parts) == 3:
            out[path] = parts[2]
    return out


def main():
    cand_path, out_path = sys.argv[1], sys.argv[2]
    rows = []
    for line in open(cand_path):
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("#"):
            continue
        p = line.split("\t")
        if len(p) < 4:
            continue
        rows.append({"crate": p[0], "version": p[1], "repo": p[2], "sha": p[3],
                     "note": p[4] if len(p) > 4 else ""})
    tmp = tempfile.mkdtemp(prefix="proven-tags-")
    results = []
    for r in rows:
        code, allfiles, pubver = published(r["crate"], r["version"])
        url = "https://github.com/%s.git" % r["repo"]
        d = os.path.join(tmp, r["crate"] + "-" + r["version"])
        os.makedirs(d, exist_ok=True)
        sh(["git", "-C", d, "init", "-q"])
        sh(["git", "-C", d, "remote", "add", "origin", url])
        rc, so, se = git("fetch", "--quiet", "--depth", "1", "origin", r["sha"], cwd=d)
        fetched = rc == 0
        if not fetched:
            git("fetch", "--quiet", "origin",
                "+refs/heads/*:refs/remotes/origin/*",
                "+refs/tags/*:refs/remotes/origin/tags/*",
                "+refs/pull/*/head:refs/remotes/pull/*", cwd=d)
            fetched = git("cat-file", "-e", r["sha"] + "^{commit}", cwd=d)[0] == 0
        verdict, detail = "NOT-PROVEN", ""
        remote_sha = ""
        if not fetched:
            detail = "the candidate commit is not reachable from any ref"
        else:
            trees = tree_map(d, r["sha"])
            if trees is None:
                detail = "cannot read the candidate tree"
            else:
                cands = None
                for rel, want in code.items():
                    hits = {p[: -len(rel)].rstrip("/") for p, b in trees.items()
                            if b == want and (p.endswith("/" + rel) or p == rel)}
                    cands = hits if cands is None else (cands & hits)
                    if not cands:
                        break
                if not cands:
                    detail = "no prefix in the candidate holds the published source files"
                elif len(cands) > 1:
                    detail = "AMBIGUOUS: %d candidate package roots" % len(cands)
                else:
                    prefix = list(cands)[0]
                    p = (prefix + "/") if prefix else ""
                    rc, so, se = git("show", "%s:%sCargo.toml" % (r["sha"], p), cwd=d)
                    committed = ""
                    if rc == 0:
                        mm = re.search(r'^version\s*=\s*"([^"]+)"', so, re.M)
                        committed = mm.group(1) if mm else ""
                    if committed != r["version"]:
                        detail = ("the candidate's manifest says version %r, not %r -- "
                                  "tagging here would publish the wrong version"
                                  % (committed, r["version"]))
                    else:
                        want_tag = "v" + r["version"]
                        rc2, so2, se2 = git("ls-remote", "--tags", url, "refs/tags/" + want_tag)
                        if rc2 == 0 and so2.strip():
                            remote_sha = so2.split()[0]
                            if remote_sha == r["sha"]:
                                verdict = "ALREADY-TAGGED"
                                detail = ("the tag already points here (%d/%d source files matched)"
                                          % (len(code), len(code)))
                            else:
                                detail = ("the tag already exists and points elsewhere (%s)"
                                          % remote_sha[:8])
                        else:
                            rc3, so3, se3 = git("push", "origin",
                                                "%s:refs/tags/%s" % (r["sha"], want_tag), cwd=d)
                            if rc3 != 0:
                                detail = "push failed: " + (se3 or so3).strip()[:70]
                            else:
                                rc4, so4, _ = git("ls-remote", "--tags", url,
                                                  "refs/tags/" + want_tag)
                                remote_sha = so4.split()[0] if so4.strip() else ""
                                if remote_sha == r["sha"]:
                                    verdict = "TAGGED"
                                    detail = ("%d/%d published source files matched byte for byte; "
                                              "committed version %s; remote verified"
                                              % (len(code), len(code), committed))
                                else:
                                    detail = "the remote says %s" % (remote_sha[:8] or "nothing")
        results.append({"crate": r["crate"], "version": r["version"], "repo": r["repo"],
                        "sha": r["sha"], "verdict": verdict, "detail": detail,
                        "remote": remote_sha, "files": len(code), "note": r["note"]})
        print("%-26s %-8s %-14s %s" % (r["crate"], r["version"], verdict, detail[:88]), flush=True)

    ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    with open(out_path, "w") as f:
        f.write("crate\tversion\trepo\tsha\tverdict\tfiles\tremote_sha\tdetail\n")
        for r in results:
            f.write("\t".join([r["crate"], r["version"], r["repo"], r["sha"], r["verdict"],
                                str(r["files"]), r["remote"], r["detail"].replace("\t", " ")]) + "\n")
    counts = {}
    for r in results:
        counts[r["verdict"]] = counts.get(r["verdict"], 0) + 1
    print("\n%s  (generated %s)" % (json.dumps(counts), ts))
    print("wrote %s" % out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())