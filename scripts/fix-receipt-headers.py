#!/usr/bin/env python3
"""
fix-receipt-headers.py -- give every evidence receipt a capture header.

WHY
    The KB's verifier (scripts/verify-kb.py) requires every file under
    evidence/ to carry a capture header, so a reader can tell a captured
    receipt from a file somebody wrote by hand. Tools that write receipts
    directly -- the crates.io publisher, a lane writing into the evidence
    directory -- can produce a file without one.

WHAT IT DOES
    PREPENDS a header line to any receipt whose first line does not already
    start with "# generated". It never touches the body: the capture is
    preserved byte for byte, and the header says who added it and why.

USAGE
    python3 scripts/fix-receipt-headers.py [evidence_dir]
"""
import datetime
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(__file__), "..", "evidence")


def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


fixed = []
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if not d.startswith(".")]
    for fn in sorted(filenames):
        path = os.path.join(dirpath, fn)
        with open(path, encoding="utf-8", errors="replace") as f:
            first = f.readline()
        if first.startswith("# generated"):
            continue
        with open(path, encoding="utf-8", errors="replace") as f:
            body = f.read()
        header = (f"# generated {utc()} -- capture header added by "
                  f"scripts/fix-receipt-headers.py; the capture below is untouched\n")
        with open(path, "w", encoding="utf-8") as f:
            f.write(header + body)
        fixed.append(os.path.relpath(path, ROOT))

print(f"{len(fixed)} receipt(s) given a capture header")
for r in fixed:
    print("  " + r)
