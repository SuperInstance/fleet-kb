#!/usr/bin/env python3
"""
verify-tag-identity.py -- does each published crate's v<version> tag point at a
commit that actually IS that crate?

THE DEFECT CLASS THIS FINDS
    A git tag named v<version> identifies a VERSION, not a CRATE. When one
    repository publishes two crate names at the same version -- and the fleet
    has eight such repositories -- only one of them can own the tag name.
    The other crate's tag therefore points at a tree belonging to a DIFFERENT
    crate: its manifest says another package's name, and its source is
    another crate's source.

    The measured instance: SuperInstance/conservation-enforcer-rs publishes
    BOTH `conservation-enforcer-rs` 0.1.0 AND `si-conservation-enforcer`
    0.1.0. The two crates have completely different source trees (different
    lineages, 245 lines versus 2468 lines of src/lib.rs). The repository's
    single v0.1.0 tag can hold only one of them.

    This script does not assert which crate SHOULD own the tag -- that is a
    policy question. It measures the collision and reports, per crate-version:

      MATCH          the tag v<version> exists and its Cargo.toml declares
                     THIS package name at THIS version
      NAME-MISMATCH  the tag exists but declares a DIFFERENT package name
                     (or a different version): the tag points at another crate
      MISSING        no v<version> tag exists in the repository
      NO-REPO        the repository cannot be read

    Every read is over the git protocol (ls-remote / fetch), which is not
    subject to the GitHub REST rate limit.

USAGE
    python3 verify-tag-identity.py <roster.tsv> <out.tsv>
    roster.tsv rows: crate <TAB> comma-separated versions <TAB> repo
"""
import os
import subprocess
import sys
import tempfile
import csv

OWNER = "SuperInstance"


def git(args, cwd=None):
    p = subprocess.run(["git"] + args, cwd=cwd, capture_output=True, text=True,
                       timeout=180)
    return p.returncode, p.stdout.strip(), p.stderr.strip()


def parse_pkg(manifest_text):
    """Return (name, version) from a Cargo.toml without a TOML parser.
    Deliberately minimal: it must not need the file to be a valid manifest,
    because a tag that points at the wrong crate is exactly the case we are
    measuring."""
    name = version = None
    section = None
    for raw in manifest_text.splitlines():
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
            # "version.workspace = true" means the version is inherited from
            # the workspace root; the member manifest carries no literal.
            version = value if value != "true" else ""
    return name, version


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
        if len(parts) != 2:
            continue
        sha, ref = parts
        tags[ref.rsplit("/", 1)[-1]] = sha
    return tags


def manifest_at(repo, tag, workdir, crate):
    """Fetch one tag shallowly and return (name, version, sha) from its
    Cargo.toml, or None if the tag or the manifest cannot be read."""
    bare = os.path.join(workdir, repo.replace("/", "_") + ".git")
    if not os.path.isdir(bare):
        git(["init", "--bare", "-q", bare])
        git(["-C", bare, "remote", "add", "origin",
             "https://github.com/%s/%s.git" % (OWNER, repo)])
    rc, _, err = git(["-C", bare, "fetch", "-q", "--depth=1", "origin",
                      "refs/tags/%s:refs/tags/%s" % (tag, tag)])
    if rc != 0:
        return None
    rc, listing, _ = git(["-C", bare, "ls-tree", "-r", "--name-only",
                           "refs/tags/%s" % tag])
    if rc != 0:
        return None
    manifests = [p for p in listing.splitlines() if p.endswith("Cargo.toml")]
    root = "Cargo.toml" if "Cargo.toml" in manifests else None
    ordered = ([root] if root else []) + [m for m in manifests if m != root]
    found = None
    fallback = None
    for m in ordered:
        rc2, text, _ = git(["-C", bare, "show",
                            "refs/tags/%s:%s" % (tag, m)])
        if rc2 != 0:
            continue
        n, v = parse_pkg(text)
        if not n:
            continue
        if n == crate:
            found = (n, v, m)
            break
        if fallback is None:
            fallback = (n, v, m)
    if found is None and fallback is None:
        return None
    picked = found or fallback
    rc, sha, _ = git(["-C", bare, "rev-parse", "refs/tags/%s" % tag])
    return picked[0], picked[1], sha, picked[2]


def main():
    roster, outtsv = sys.argv[1], sys.argv[2]
    rows = []
    with open(roster, encoding="utf-8") as f:
        for line in f:
            if not line.strip() or line.startswith("#"):
                continue
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 3:
                continue
            rows.append((parts[0], parts[1], parts[2]))

    repos = sorted(set(r[2] for r in rows))
    tagcache = {}
    with tempfile.TemporaryDirectory() as work:
        for repo in repos:
            tagcache[repo] = repo_tags(repo)
            if tagcache[repo] is None:
                print("repo unreachable: %s" % repo, file=sys.stderr)

        with open(outtsv, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, delimiter="\t")
            w.writerow(["crate", "version", "repo", "tag", "verdict",
                        "tag_sha", "tag_pkg_name", "tag_pkg_version",
                        "tag_manifest_path", "detail"])
            for crate, versions, repo in rows:
                tags = tagcache.get(repo)
                if tags is None:
                    for v in versions.split(","):
                        w.writerow([crate, v, repo, "", "NO-REPO", "", "", "", "",
                                    "repository could not be read over the git protocol"])
                    continue
                for v in versions.split(","):
                    tag = "v%s" % v
                    if tag not in tags:
                        w.writerow([crate, v, repo, tag, "MISSING", "", "", "", "",
                                    "no %s in %s" % (tag, repo)])
                        continue
                    got = manifest_at(repo, tag, work, crate)
                    if got is None:
                        w.writerow([crate, v, repo, tag, "UNREADABLE",
                                    tags.get(tag, ""), "", "", "",
                                    "tag exists but its manifest could not be read"])
                        continue
                    name, pver, sha, mpath = got
                    # an absent literal version means the member manifest
                    # inherits it from the workspace root
                    pver = pver or ""
                    if name == crate and (pver == v or pver == ""):
                        verdict = "MATCH"
                        if pver == "":
                            detail = ("the tag names this crate; its version is inherited "
                                      "from the workspace root (version.workspace = true)")
                        else:
                            detail = "the tag names this crate at this version"
                    elif name and name != crate:
                        verdict = "NAME-MISMATCH"
                        detail = "tag v%s points at package '%s' %s, not '%s' %s" % (
                            v, name, pver or "(workspace-inherited)", crate, v)
                    else:
                        verdict = "VERSION-MISMATCH"
                        detail = "tag v%s points at package '%s' version %s, not %s" % (
                            v, name, pver, v)
                    w.writerow([crate, v, repo, tag, verdict, sha, name or "",
                                pver or "", mpath, detail])
                    print("%-32s %-8s %-24s %s" % (crate, v, repo, verdict))


if __name__ == "__main__":
    main()
