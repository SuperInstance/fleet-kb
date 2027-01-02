#!/usr/bin/env python3
"""
push-percrate-tags.py -- push a PER-CRATE tag (`<crate>-v<version>`) at a
commit that provably holds that crate's published bytes.

WHY A SEPARATE SCRIPT
    push-proven-tags.py always pushes `v<version>` and refuses when that tag
    already points elsewhere -- which is exactly the multi-crate collision
    case: one repository, two crate names, one version. The fleet has already
    answered that case ONCE, in `perspect`, with per-crate tags
    (runtime-v0.1.0, runtime-v0.2.0, runtime-v0.3.0, lab-v0.3.0). This script
    extends that existing convention to the rest of the fleet.

    It is ADDITIVE BY CONSTRUCTION: it only ever creates a tag name that does
    not exist, it refuses to move an existing tag, and it verifies the remote
    afterwards. No existing tag is touched.

THE PROOF, PER CANDIDATE
    1. the candidate commit is reachable from the remote
    2. every published source file (cargo-generated files excluded: Cargo.lock,
       Cargo.toml, .cargo_vcs_info.json) exists in that commit at ONE
       directory prefix with an identical git blob hash
    3. PROOF-A: the commit's Cargo.toml at that prefix is byte-identical to the
       published archive's Cargo.toml.orig
    4. the manifest's version literal equals the published version
    5. the target tag does not exist -- or already points exactly here
    6. after the push, `git ls-remote` confirms the remote holds it

    The tree is read with "git ls-tree -r -z" deliberately: without -z git
    quotes non-ASCII paths and such a file can never match.

USAGE
    python3 push-percrate-tags.py <candidates.tsv> <out.tsv>
    candidates.tsv rows: crate <TAB> version <TAB> repo <TAB> sha <TAB>
                         tag_name <TAB> note
"""
import csv
import hashlib
import json
import os
import re
import subprocess
import sys
import tarfile
import tempfile
import urllib.request

UA = {"User-Agent": "superinstance-fleet/1.0"}
SKIP = {"Cargo.lock", "Cargo.toml", ".cargo_vcs_info.json"}


def sh(args, cwd=None, timeout=300):
    p = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    return p.returncode, p.stdout, p.stderr


def git(*args, cwd=None):
    return sh(["git"] + list(args), cwd=cwd)


def blob_sha(data):
    return hashlib.sha1(("blob %d\0" % len(data)).encode() + data).hexdigest()


def published(crate, version, dest):
    """(files{rel: blob sha}, orig manifest bytes, vcs info)"""
    url = "https://crates.io/api/v1/crates/%s/%s/download" % (crate, version)
    req = urllib.request.Request(url, headers=UA)
    data = urllib.request.urlopen(req, timeout=180).read()
    path = os.path.join(dest, "%s-%s.crate" % (crate, version))
    with open(path, "wb") as f:
        f.write(data)
    files, orig, vcs = {}, None, {}
    with tarfile.open(path, "r:gz") as tf:
        for m in tf.getmembers():
            if not m.isfile():
                continue
            rel = m.name.split("/", 1)[1] if "/" in m.name else m.name
            if rel == "Cargo.toml.orig":
                orig = tf.extractfile(m).read()
                continue
            if rel in SKIP:
                if rel == ".cargo_vcs_info.json":
                    try:
                        vcs = json.loads(tf.extractfile(m).read().decode("utf-8"))
                    except Exception:
                        vcs = {}
                continue
            files[rel] = blob_sha(tf.extractfile(m).read())
    return files, orig, vcs


def tree_map(d, sha):
    rc, out, _ = git("-C", d, "ls-tree", "-r", "-z", sha)
    if rc != 0:
        return None
    t = {}
    for rec in out.split("\0"):
        if not rec:
            continue
        meta, _, path = rec.partition("\t")
        parts = meta.split()
        if len(parts) >= 3 and parts[1] == "blob":
            t[path] = parts[2]
    return t


def manifest_version(text):
    mm = re.search(r'^\s*version\s*=\s*"([^"]+)"', text, re.M)
    return mm.group(1) if mm else ""


def main():
    cand_path, out_path = sys.argv[1], sys.argv[2]
    rows = []
    for line in open(cand_path):
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("#"):
            continue
        p = line.split("\t")
        if len(p) < 5:
            continue
        rows.append({"crate": p[0], "version": p[1], "repo": p[2], "sha": p[3],
                     "tag": p[4], "note": p[5] if len(p) > 5 else ""})
    tmp = tempfile.mkdtemp(prefix="percrate-tags-")
    results = []
    hdr = ["crate", "version", "repo", "tag", "sha", "verdict", "files_matched",
           "files_total", "proof_a", "remote_sha", "detail"]
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(hdr)
        for r in rows:
            files, orig, vcs = published(r["crate"], r["version"], tmp)
            repo = r["repo"]
            if "/" not in repo:
                repo = "SuperInstance/" + repo
            url = "https://github.com/%s.git" % repo
            d = os.path.join(tmp, "%s-%s-%s" % (r["crate"], r["version"], r["repo"]))
            os.makedirs(d, exist_ok=True)
            git("-C", d, "init", "-q")
            git("-C", d, "remote", "add", "origin", url)
            rc, _fo, fe = git("-C", d, "fetch", "--quiet", "--depth", "1", "origin",
                                r["sha"])
            fetch_err = (fe or _fo).strip()[:160]
            if rc != 0:
                rc2, _fo2, fe2 = git("-C", d, "fetch", "--quiet", "origin",
                                     "+refs/heads/*:refs/remotes/origin/*",
                                     "+refs/tags/*:refs/remotes/origin/tags/*",
                                     "+refs/pull/*/head:refs/remotes/pull/*")
                fetch_err = fetch_err + " | fallback: " + (fe2 or _fo2).strip()[:160]
            reachable = git("-C", d, "cat-file", "-e", r["sha"] + "^{commit}")[0] == 0
            verdict, detail = "NOT-PROVEN", ""
            remote_sha, proof_a, matched, total = "", "N/A", 0, len(files)
            if not reachable:
                detail = ("the candidate commit is not reachable from any ref"
                          + (" [" + fetch_err + "]" if fetch_err else ""))
            else:
                trees = tree_map(d, r["sha"])
                if trees is None:
                    detail = "cannot read the candidate tree"
                else:
                    prefixes = set()
                    for rel in files:
                        hits = {p[: -len(rel)].rstrip("/") for p, b in trees.items()
                                if b == files[rel] and (p.endswith("/" + rel) or p == rel)}
                        prefixes = hits if prefixes == set() else (prefixes & hits)
                        if not prefixes:
                            break
                    if not prefixes:
                        detail = "no directory prefix holds every published file"
                    elif len(prefixes) > 1:
                        detail = ("AMBIGUOUS: %d candidate package roots"
                                  % len(prefixes))
                    else:
                        prefix = list(prefixes)[0]
                        matched = len(files)
                        mp = ("%s/Cargo.toml" % prefix) if prefix else "Cargo.toml"
                        rc2, so2, _ = git("-C", d, "show", "%s:%s" % (r["sha"], mp))
                        if rc2 != 0:
                            detail = "the candidate has no manifest at %s" % mp
                        elif orig is None:
                            detail = "the published archive has no Cargo.toml.orig"
                        elif so2.encode() != orig:
                            proof_a = "FAILS"
                            detail = ("the candidate's %s is not the published "
                                      "Cargo.toml.orig" % mp)
                        else:
                            proof_a = "HOLDS"
                            committed = manifest_version(so2)
                            if committed and committed != r["version"]:
                                detail = ("the manifest says version %r, not %r"
                                          % (committed, r["version"]))
                            else:
                                rc3, so3, se3 = git("-C", d, "ls-remote", "--tags",
                                                    url, "refs/tags/" + r["tag"])
                                if rc3 == 0 and so3.strip():
                                    remote_sha = so3.split()[0]
                                    if remote_sha == r["sha"]:
                                        verdict = "ALREADY-TAGGED"
                                        detail = ("the tag already points here "
                                                  "(%d/%d files matched)"
                                                  % (matched, total))
                                    else:
                                        verdict = "CONFLICT"
                                        detail = ("the tag already exists and points "
                                                  "elsewhere (%s); nothing was pushed"
                                                  % remote_sha[:12])
                                else:
                                    rc4, so4, se4 = git(
                                        "-C", d, "push", "origin",
                                        "%s:refs/tags/%s" % (r["sha"], r["tag"]))
                                    if rc4 != 0:
                                        detail = ("push failed: "
                                                  + (se4 or so4).strip()[:90])
                                    else:
                                        rc5, so5, _ = git("-C", d, "ls-remote",
                                                         "--tags", url,
                                                         "refs/tags/" + r["tag"])
                                        remote_sha = so5.split()[0] if so5.strip() else ""
                                        if remote_sha == r["sha"]:
                                            verdict = "TAGGED"
                                            detail = ("%d/%d published files matched byte "
                                                      "for byte; PROOF-A holds; the "
                                                      "remote now holds the tag"
                                                      % (matched, total))
                                        else:
                                            detail = ("the remote says %s"
                                                      % (remote_sha[:12] or "nothing"))
            row = {"crate": r["crate"], "version": r["version"], "repo": r["repo"],
                   "tag": r["tag"], "sha": r["sha"], "verdict": verdict,
                   "files_matched": matched, "files_total": total,
                   "proof_a": proof_a, "remote_sha": remote_sha, "detail": detail}
            results.append(row)
            w.writerow([row[h] for h in hdr])
            print("%-28s %-7s %-22s %-12s %s" % (r["crate"], r["version"], r["tag"],
                                                  r["sha"][:12], verdict), flush=True)
    print("\nverdicts: %s" % {v: sum(1 for x in results if x["verdict"] == v)
                              for v in sorted(set(x["verdict"] for x in results))})


if __name__ == "__main__":
    main()
