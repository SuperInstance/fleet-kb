#!/usr/bin/env python3
"""
compare-censuses.py -- compare two open-PR census files field by field and
write a receipt.

WHY THIS EXISTS
    A second census, taken 11 minutes after the first, is only a comparison if
    the comparison is GENERATED from the two files. Doing it by eye is how a
    verification report ends up certifying a falsehood (finding F-02 in
    sessions/2027-01-01/03-findings.md).

    It is also the receipt for the local model's measured capability: the
    local model wrote one of these files.

USAGE
    python3 scripts/compare-censuses.py <fileA> <fileB> <out>

NOTE ON FRESHNESS
    Two rows in the later census are absent from the earlier one. That is not
    a defect: a snapshot is only as fresh as its timestamp. The script reports
    such rows as "later-only" and leaves the judgement to the reader.
"""
import datetime
import sys


def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse(path, has_ci):
    """Return {key: {field: value}} for a census markdown file."""
    rows = {}
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) < 4 or cells[0] == "repo":
                continue
            if set(cells[0]) <= set("-: "):
                continue
            key = (cells[0].split("/")[-1], cells[1].lstrip("#"))
            row = {"title": cells[2]}
            if has_ci:                      # root format: repo | #n | title | draft
                row["draft"] = cells[3]
            else:                           # local format: repo | n | title | branch | sha | draft | ...
                row["branch"] = cells[3]
                row["sha"] = cells[4]
                row["draft"] = cells[5]
                row["col6"] = cells[6]
                row["ci"] = cells[7]
            rows[key] = row
    return rows


def main():
    a_path, b_path, out = sys.argv[1], sys.argv[2], sys.argv[3]
    a = parse(a_path, has_ci=True)
    b = parse(b_path, has_ci=False)
    shared = set(a) & set(b)
    only_a = sorted(set(a) - set(b))
    only_b = sorted(set(b) - set(a))

    title_bad = [k for k in shared if a[k]["title"][:40].lower() != b[k]["title"][:40].lower()]
    draft_bad = [k for k in shared
                 if (a[k]["draft"].lower() == "yes") != (b[k]["draft"].lower() == "true")]
    sha_bad = [k for k in shared if b[k]["sha"][:8] == "" or len(b[k]["sha"]) < 7]
    ci_empty = [k for k in shared if b[k].get("ci", "") == ""]

    with open(out, "w", encoding="utf-8") as f:
        f.write(f"# generated {utc()} -- scripts/compare-censuses.py\n")
        f.write(f"# A = {a_path}\n")
        f.write(f"# B = {b_path}\n")
        f.write(f"# rows: A={len(a)} B={len(b)} shared={len(shared)} "
                f"only_in_A={len(only_a)} only_in_B={len(only_b)}\n")
        f.write("#\n")
        f.write("## Field-level disagreements on the shared rows\n")
        f.write("#\n")
        f.write(f"- title differs: {len(title_bad)}\n")
        f.write(f"- draft flag differs: {len(draft_bad)}\n")
        f.write(f"- sha missing/short: {len(sha_bad)}\n")
        f.write(f"- B's CI column empty: {len(ci_empty)} of {len(shared)}\n")
        f.write(f"- B's column 6 holds: "
                f"{sorted({b[k].get('col6','') for k in shared})}\n")
        f.write("\n## Only in A (the earlier census)\n#\n")
        for k in only_a:
            f.write(f"- {k[0]} #{k[1]} — {a[k]['title'][:60]}\n")
        f.write("\n## Only in B (the later census)\n#\n")
        for k in only_b:
            f.write(f"- {k[0]} #{k[1]} — {b[k]['title'][:60]}\n")
        f.write("\n## Totals\n#\n")
        f.write(f"- shared rows with every compared field equal: "
                f"{len(shared) - len(title_bad) - len(draft_bad) - len(sha_bad)}\n")
        f.write(f"- rows only in the later census (check freshness before calling them errors): "
                f"{len(only_b)}\n")
    print(f"wrote {out}")
    print(f"shared={len(shared)} title_bad={len(title_bad)} draft_bad={len(draft_bad)} "
          f"ci_empty={len(ci_empty)}/{len(shared)} only_in_B={len(only_b)}")


if __name__ == "__main__":
    main()
