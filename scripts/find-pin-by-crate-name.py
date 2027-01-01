#!/usr/bin/env python3
"""
find-pin-by-crate-name.py -- find the commit that a crate-version's tag SHOULD
point at, when the repository's v<version> tag currently names a DIFFERENT
crate.

THE PROBLEM
    A git tag v<version> names a VERSION, not a CRATE. When one repository
    publishes several crate names at the same version, only one of them can
    own that tag. The others' tags point at another crate's tree.

    Measured instances (SuperInstance):
      conservation-enforcer-rs 0.1.0  -- tag v0.1.0 holds si-conservation-enforcer
      flux-exec-sheaf        0.1.0  -- tag v0.1.0 holds flux-trace
      perspect-runtime      0.1.0  -- tag v0.1.0 holds perspect-lab
      perspect-runtime      0.2.0  -- tag v0.2.0 holds perspect-lab

WHAT THIS DOES
    For one crate-version, it enumerates every commit in the repository and
    keeps those whose manifest declares THAT crate's name at THAT version.
    Each candidate is then proved against the published crates.io archive:

      PROOF-A  the commit's Cargo.toml is byte-identical to the archive's
               Cargo.toml.orig
      FILES    every published source file is present at one directory prefix
               with an identical git blob hash

    A candidate that satisfies both is a valid pin: pointing a tag at it
    makes the tag describe the published artifact exactly.

USAGE
    python3 find-pin-by-crate-name.py <crate> <version> <repo>
"""
import hashlib
import io
import json
import os
import subprocess
import sys
import tarfile
import tempfile
import urllib.request

OWNER = "SuperInstance"
UA = "superinstance-fleet/1.0"


def git(args, cwd=None):
    p = subprocess.run(["git"] + args, cwd=cwd, capture_output=True, text=True,
                       timeout=300)
    return p.returncode, p.stdout, p.stderr


def fetch_archive(crate, version, dest):
    url = "https://crates.io/api/v1/crates/%s/%s/download" % (crate, version)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    data = urllib.request.urlopen(req, timeout=180).read()
    path = os.path.join(dest, "%s-%s.crate" % (crate, version))
    with open(path, "wb") as f:
        f.write(data)
    return path


def archive_facts(crate_path):
    """Return (manifest_orig_bytes, {relative path: git blob sha}) for the
    published archive. cargo-generated files are excluded: cargo rewrites
    them, so they can never be compared byte-for-byte."""
    skip = {"Cargo.lock", "Cargo.toml", ".cargo_vcs_info.json"}
    orig = None
    blobs = {}
    with tarfile.open(crate_path, "r:gz") as tf:
        for m in tf.getmembers():
            if not m.isfile():
                continue
            rel = m.name.split("/", 1)[1] if "/" in m.name else m.name
            if rel in skip:
                if rel == "Cargo.toml":
                    continue
                continue
            if rel == "Cargo.toml.orig":
                orig = tf.extractfile(m).read()
                continue
            body = tf.extractfile(m).read()
            # git object id: sha1(b"blob <len>\0" + content), NOT a bare sha1
            blobs[rel] = hashlib.sha1(
                ("blob %d\0" % len(body)).encode() + body).hexdigest()
    return orig, blobs


def manifest_candidates(repo_dir, crate, version):
    """Return {commit: manifest path} for every commit whose tree carries a
    manifest declaring this crate name at this version."""
    rc, commits, _ = git(["-C", repo_dir, "rev-list", "--all"])
    if rc != 0:
        return {}
    hits = {}
    for c in commits.split():
        rc, listing, _ = git(["-C", repo_dir, "ls-tree", "-r", "--name-only", c])
        if rc != 0:
            continue
        for m in listing.splitlines():
            if not m.endswith("Cargo.toml"):
                continue
            rc, text, _ = git(["-C", repo_dir, "show", "%s:%s" % (c, m)])
            if rc != 0:
                continue
            name = ver = None
            section = None
            for raw in text.splitlines():
                line = raw.strip()
                if line.startswith("[") and "]" in line:
                    section = line[1:line.index("]")].strip()
                    continue
                if section != "package" or "=" not in line:
                    continue
                k, _, v = line.partition("=")
                v = v.strip().strip('"')
                key = k.strip()
                if key == "name":
                    name = v
                elif key == "version":
                    ver = v if v != "true" else ""
                elif key == "version.workspace":
                    # inherited from the workspace root: no literal here
                    ver = ""
            if name == crate and (ver == version or ver == ""):
                hits.setdefault(c, m)
                break
    return hits


def prove(repo_dir, commit, manifest_path, orig, blobs):
    """Return (ok, detail)."""
    if orig is None:
        return False, "the published archive has no Cargo.toml.orig"
    rc, text, _ = git(["-C", repo_dir, "show", "%s:%s" % (commit, manifest_path)])
    if rc != 0:
        return False, "the candidate's manifest could not be read"
    if text.encode() != orig:
        return False, "PROOF-A failed: the candidate's manifest differs from the published Cargo.toml.orig"
    # every published source file must sit at ONE directory prefix inside the
    # commit. The prefix is not known: a crate published from a repository
    # root has files at the root AND under src/, so several prefixes are
    # possible. Each candidate prefix is tried and the one that matches EVERY
    # published file wins.
    candidates = set()
    for rel in blobs:
        parts = rel.split("/")
        for i in range(len(parts)):
            candidates.add("/".join(parts[:i]))
    # a workspace member's files live under the member's own directory
    mdir = os.path.dirname(manifest_path)
    if mdir:
        candidates.add(mdir)
        for rel in blobs:
            parts = rel.split("/")
            for i in range(len(parts)):
                candidates.add("%s/%s" % (mdir, "/".join(parts[:i])))
    best = 0
    for prefix in sorted(candidates, key=len):
        matched = 0
        for rel, sha in blobs.items():
            path = ("%s/%s" % (prefix, rel)) if prefix else rel
            rc, blob, _ = git(["-C", repo_dir, "rev-parse", "%s:%s" % (commit, path)])
            if rc == 0 and blob.strip() == sha:
                matched += 1
        if matched > best:
            best = matched
        if matched == len(blobs):
            return True, "%d/%d published source files matched byte for byte; PROOF-A holds" % (
                matched, len(blobs))
    return False, "only %d of %d published source files matched byte for byte" % (best, len(blobs))


def main():
    crate, version, repo = sys.argv[1], sys.argv[2], sys.argv[3]
    url = "https://github.com/%s/%s.git" % (OWNER, repo)
    with tempfile.TemporaryDirectory() as work:
        repo_dir = os.path.join(work, repo)
        rc, _, err = git(["clone", "--quiet", url, repo_dir])
        if rc != 0:
            print("CLONE FAILED: %s" % err)
            return 1
        # a crate can have been published from a commit that lives only on an
        # UNMERGED pull request head, so pull refs must be fetched as well
        git(["-C", repo_dir, "fetch", "--quiet", "origin",
             "+refs/pull/*/head:refs/remotes/origin/pr/*"])
        crate_path = fetch_archive(crate, version, work)
        orig, blobs = archive_facts(crate_path)
        cands = manifest_candidates(repo_dir, crate, version)
        print("%s %s in %s: %d candidate commit(s) whose manifest names it" %
              (crate, version, repo, len(cands)))
        proven = []
        for c, m in sorted(cands.items()):
            ok, detail = prove(repo_dir, c, m, orig, blobs)
            print("  %s  %-46s %s" % (c[:12], m, detail))
            if ok:
                proven.append((c, m))
        if proven:
            print()
            print("VALID PIN CANDIDATE(S):")
            for c, m in proven:
                print("  %s  manifest=%s" % (c, m))
        else:
            print()
            print("NO VALID PIN FOUND: no commit in %s both names %s %s and holds the published bytes"
                  % (repo, crate, version))
    return 0


if __name__ == "__main__":
    sys.exit(main())
