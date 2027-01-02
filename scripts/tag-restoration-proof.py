#!/usr/bin/env python3
"""
tag-restoration-proof.py -- a DIFFERENTIAL receipt for the tag restoration.

WHY THIS EXISTS
    The tag-restore script writes its CURRENT state. Run twice, it shows the
    second run's view: everything already tagged. That is the truth, but it is
    not evidence of what was CHANGED, and "34 tags were pushed" is an account,
    not a receipt.

    This script therefore diffs two captured states:
      BEFORE  evidence/2027-01-01/tag-census.txt   (19:05:45Z, the sweep list)
      AFTER   the remote, read now over the git protocol

    and prints, per crate-version, what the census said was missing and what
    the remote actually holds now, with the sha. The delta IS the receipt.

USAGE
    python3 tag-restoration-proof.py [out.md]
"""
import datetime
import os
import subprocess
import sys

CENSUS = os.path.expanduser("~/fleet-kb/evidence/2027-01-01/tag-census.txt")


def sh(args):
    p = subprocess.run(args, capture_output=True, text=True, timeout=120)
    return p.returncode, p.stdout.strip(), p.stderr.strip()


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser(
        "~/fleet-kb/evidence/2027-01-01/tag-restoration-proof.md")
    rows = []
    for line in open(CENSUS):
        if not line.startswith("| "):
            continue
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) < 4 or c[0] == "crate" or set(c[0]) <= set("-: "):
            continue
        rows.append((c[0], c[1], c[2]))
    ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    L = ["# Tag restoration: a differential receipt", "#",
         "# generated %s by scripts/tag-restoration-proof.py" % ts,
         "# BEFORE: evidence/2027-01-01/tag-census.txt (19:05:45Z) -- the crates the",
         "#         census found with NO tag in their repository.",
         "# AFTER:  the remote, read now over the git protocol (git ls-remote).",
         "# The delta between the two is the receipt. A claim that '34 tags were",
         "# pushed' is an account; this is the measurement.", "",
         "## Per crate-version", "",
         "| crate | version | repository | BEFORE (census) | AFTER (remote tag) | sha |",
         "|---|---|---|---|---|---|"]
    restored = still = unknown = 0
    for crate, ver, repo in rows:
        url = "https://github.com/%s.git" % repo
        rc, so, se = sh(["git", "ls-remote", "--tags", url, "refs/tags/v" + ver])
        sha = ""
        if rc == 0 and so:
            sha = so.split()[0]
        if sha:
            after = "TAGGED v" + ver
            restored += 1
        elif rc != 0:
            after = "UNKNOWN (ls-remote failed: %s)" % (se or so)[:40]
            unknown += 1
        else:
            after = "STILL MISSING"
            still += 1
        L.append("| %s | %s | %s | no tag | %s | %s |" % (
            crate, ver, repo, after, sha[:8]))
    L += ["", "## The delta", "",
          "- crates the census found WITHOUT a tag: **%d**" % len(rows),
          "- of those, now carrying the tag on the remote: **%d**" % restored,
          "- still without the tag: **%d**" % still,
          "- unknown (the remote could not be read): **%d**" % unknown, "",
          "## What this does and does not establish", "",
          "- ESTABLISHED: for every row marked TAGGED, the tag v<version> exists on",
          "  the remote NOW and the sha is recorded. Combined with the BEFORE census,",
          "  that is the restoration, measured rather than asserted.",
          "- NOT ESTABLISHED: what each tag points at. The proof that a tag points at",
          "  the published bytes lives in scripts/restore-tags.py and the comparison it",
          "  performs (per-file git blob hashes plus Cargo.toml.orig). This receipt",
          "  answers a different question: is the tag THERE."]

    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        f.write("\n".join(L) + "\n")
    print("census rows: %d | now tagged: %d | still missing: %d | unknown: %d"
          % (len(rows), restored, still, unknown))
    print("wrote %s" % out)
    return 0


if __name__ == "__main__":
    sys.exit(main())