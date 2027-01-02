#!/usr/bin/env python3
"""
audit-tag-pins.py -- for every published crate-version, WHICH TAG actually
holds its published bytes?

WHY THIS EXISTS
    The fleet's tag namespace has two shapes in the wild:
      * the conventional `v<version>` tag, and
      * a PER-CRATE tag of the form `<crate>-v<version>`.
    `perspect` already uses the second shape (runtime-v0.1.0, runtime-v0.2.0,
    runtime-v0.3.0, lab-v0.3.0) and those tags hold the published bytes. An
    audit that only looks at `v<version>` therefore reports a collision that
    the fleet has already resolved, and reports crates as unpinned that are
    in fact pinned.

    This script asks the namespace-free question: of ALL the tags in the
    repository whose name ends in `v<version>`, which one -- if any -- holds
    this crate's published files byte for byte?

THE PROOF, PER CANDIDATE TAG
    PROOF-A : the tag's manifest at the crate's directory is byte-identical to
              the published archive's Cargo.toml.orig
    FILES   : every published source file (cargo-generated files excluded:
              Cargo.lock, Cargo.toml, Cargo.toml.orig, .cargo_vcs_info.json)
              is present in the tag's commit at one directory prefix with an
              identical git blob hash
    A tag PINS a crate-version when every published file matches. Whether the
    manifest matches too is reported separately (MANIFEST-DIVERGES), because a
    dirty publish or cargo's normalised manifest can make the manifest differ
    while every line of code is identical.

    WHEN TWO TAGS BOTH HOLD THE BYTES, the one whose commit EQUALS the
    archive's own recorded publish commit wins; that is the only tiebreak
    that is a fact rather than a preference.

USAGE
    python3 audit-tag-pins.py <roster.tsv> <out.tsv> [out.md]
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
    """path -> blob sha for the tag's whole tree.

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


def prefixes(blobs, vcs):
    cands = []
    piv = ((vcs or {}).get("path_in_vcs") or "").strip("/")
    if piv:
        cands.append(piv)
    for rel in blobs:
        parts = rel.split("/")
        for i in range(len(parts)):
            p = "/".join(parts[:i])
            if p:
                cands.append(p)
    cands.append("")
    seen, out = set(), []
    for c in cands:
        if c not in seen:
            seen.add(c)
            out.append(c)
    return out


def evaluate(d, tag, tree, blobs, orig, crate, vcs):
    """Return (matched, total, differing, manifest_state, prefix, names_crate)."""
    best = (0, None, [])
    for prefix in prefixes(blobs, vcs):
        matched = 0
        diff = []
        for rel, sha in sorted(blobs.items()):
            path = ("%s/%s" % (prefix, rel)) if prefix else rel
            if tree.get(path) == sha:
                matched += 1
            else:
                diff.append(rel)
        if matched > best[0]:
            best = (matched, prefix, diff)
        if matched == len(blobs):
            break
    matched, prefix, diff = best
    manifest_state = "N/A"
    names_crate = False
    if orig is not None:
        mp = None
        for cand in sorted(tree):
            if not cand.endswith("Cargo.toml"):
                continue
            if prefix and cand.startswith(prefix + "/"):
                mp = cand
                break
        if mp is None:
            for cand in sorted(tree):
                if cand.endswith("Cargo.toml"):
                    mp = cand
                    break
        if mp is not None:
            rc, text, _ = git(["-C", d, "show", "refs/tags/%s:%s" % (tag, mp)])
            if rc == 0:
                n, _pv = parse_pkg(text)
                names_crate = (n == crate)
                if text.encode() == orig:
                    manifest_state = "MATCHES-ORIG"
                else:
                    manifest_state = "DIVERGES"
    return matched, len(blobs), diff, manifest_state, prefix or "", names_crate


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
    hdr = ["crate", "version", "repo", "conventional_tag", "conventional_sha",
           "conventional_matched", "percrate_tag", "percrate_sha",
           "percrate_matched", "published_files", "manifest_state",
           "pinned_by", "archive_vcs_sha", "pin_is_publish_commit",
           "differing_files", "detail"]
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
                tags = tagcache.get(repo) or {}
                for v in versions.split(","):
                    row = {"crate": crate, "version": v, "repo": repo}
                    conv = "v%s" % v
                    row["conventional_tag"] = conv
                    row["conventional_sha"] = tags.get(conv, "")
                    if repo not in clones:
                        row.update({"detail": "the repository could not be cloned",
                                    "pinned_by": "UNKNOWN"})
                        results.append(row)
                        w.writerow([row.get(h, "") for h in hdr])
                        continue
                    d = clones[repo]
                    try:
                        orig, blobs, vcs = archive_facts(crate, v, work)
                    except Exception as e:
                        row.update({"detail": "archive unreadable: %s" % str(e)[:120],
                                    "pinned_by": "UNKNOWN"})
                        results.append(row)
                        w.writerow([row.get(h, "") for h in hdr])
                        continue
                    publish_sha = ((vcs or {}).get("git") or {}).get("sha1", "")
                    row["archive_vcs_sha"] = publish_sha
                    cands = [t for t in tags if t.endswith("v" + v)]
                    cands.sort(key=lambda t: (t != conv, t))
                    scored = []
                    for tag in cands:
                        tree = tag_tree(d, tag)
                        matched, total, diff, mstate, prefix, names = evaluate(
                            d, tag, tree, blobs, orig, crate, vcs)
                        is_pub = 1 if (publish_sha and tags[tag] == publish_sha) else 0
                        score = (matched == total, is_pub, names, mstate == "MATCHES-ORIG",
                                 matched)
                        scored.append((score, tag, tags[tag], matched, total, diff,
                                       mstate, prefix))
                        if tag == conv:
                            row["conventional_matched"] = matched
                    if not scored:
                        row.update({"detail": "no tag in the repository names v%s" % v,
                                    "pinned_by": "NONE"})
                    else:
                        scored.sort(key=lambda s: s[0], reverse=True)
                        (_s, tag, sha, matched, total, diff, mstate, prefix) = scored[0]
                        row.update({
                            "percrate_tag": tag, "percrate_sha": sha,
                            "percrate_matched": matched,
                            "published_files": total,
                            "manifest_state": mstate,
                            "pinned_by": tag if matched == total else "NONE",
                            "pin_is_publish_commit":
                                "YES" if (publish_sha and sha == publish_sha) else "NO",
                            "differing_files": ";".join(diff[:12]),
                            "detail": ("%d/%d published files match at %s; manifest %s"
                                       % (matched, total, prefix or "<root>", mstate))})
                    results.append(row)
                    w.writerow([row.get(h, "") for h in hdr])
                    print("%-32s %-8s %-24s %s" % (crate, v, repo,
                                                   row.get("pinned_by")), flush=True)

    counts = {}
    for r in results:
        counts[r.get("pinned_by", "?")] = counts.get(r.get("pinned_by", "?"), 0) + 1
    if outmd:
        with open(outmd, "w", encoding="utf-8") as f:
            f.write("# tag pin inventory\n\n")
            f.write("%d published crate-versions examined.\n\n" % len(results))
            f.write("## which tag pins each crate-version\n\n")
            f.write("| crate | version | repo | pinned by | sha | matched | manifest | publish commit |\n")
            f.write("|---|---|---|---|---|---|---|---|\n")
            for r in results:
                f.write("| %s | %s | %s | %s | %s | %s/%s | %s | %s |\n" % (
                    r.get("crate"), r.get("version"), r.get("repo"),
                    r.get("pinned_by"), (r.get("percrate_sha") or "")[:12],
                    r.get("percrate_matched"), r.get("published_files"),
                    r.get("manifest_state"), r.get("pin_is_publish_commit")))
            none = [r for r in results if r.get("pinned_by") == "NONE"]
            f.write("\n## unpinned by ANY tag (%d)\n\n" % len(none))
            for r in none:
                f.write("- %s %s (%s): %s\n" % (r.get("crate"), r.get("version"),
                                                r.get("repo"), r.get("detail")))
    print("\npinned_by counts: %s" % counts)


if __name__ == "__main__":
    main()
