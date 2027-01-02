#!/usr/bin/env python3
"""
merge-readiness.py -- for every open pull request in the SuperInstance
organisation, decide how ready it is to merge, and rank the queue.

WHY THIS EXISTS
    The fleet's standing instruction is: build in branches, open pull
    requests, DO NOT MERGE until larger models help work through the work.
    That makes the merge queue the fleet's most important unbuilt artifact
    -- because nobody can start a merge pass without knowing which PRs are
    green, which conflict, which are drafts, and which have been sitting
    since last night.

    This script produces that queue FROM THE GITHUB API, not from anyone's
    account of what they opened.

WHAT IT MEASURES, PER PR
    head sha, age, draft flag, mergeable_state (MERGEABLE / CONFLICTING /
    UNKNOWN), the CI conclusion for the head commit, the changed-file count,
    and the author's own description of the change (first line).

THE VERDICT
    READY   -- not a draft, MERGEABLE, and every check run succeeded
    BLOCKED -- not a draft and MERGEABLE, but at least one check failed
    CONFLICT / DRAFT / NO-CI / UNKNOWN

USAGE
    python3 scripts/merge-readiness.py <out.md> [max_pages]
"""
import datetime
import json
import subprocess
import sys
import time

UA = {"User-Agent": "superinstance-fleet/1.0"}


def gh(args):
    p = subprocess.run(["gh", "api"] + args, capture_output=True, text=True)
    if p.returncode != 0:
        return None
    try:
        return json.loads(p.stdout)
    except Exception:
        return None


def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def main():
    out_path = sys.argv[1]
    max_pages = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    items = []
    for page in range(1, max_pages + 1):
        d = gh([f"search/issues?q=org:SuperInstance+is:pr+is:open&per_page=100&page={page}"])
        if not d:
            break
        batch = d.get("items", [])
        if not batch:
            break
        items.extend(batch)
        if len(batch) < 100:
            break
        time.sleep(1)

    rows = []
    for it in items:
        repo = it["repository_url"].rsplit("/", 1)[-1]
        num = it["number"]
        pr = gh([f"repos/SuperInstance/{repo}/pulls/{num}"])
        if not pr:
            continue
        head = pr.get("head", {}).get("sha", "")
        mergeable = pr.get("mergeable_state") or "UNKNOWN"
        draft = bool(pr.get("draft"))
        checks = gh([f"repos/SuperInstance/{repo}/commits/{head}/check-runs"]) or {}
        runs = checks.get("check_runs", [])
        conclusions = [r.get("conclusion") for r in runs]
        if not runs:
            ci = "NO-CI"
        elif all(c in ("success", "skipped", "neutral") for c in conclusions):
            ci = "PASS"
        else:
            ci = "FAIL"
        files = gh([f"repos/SuperInstance/{repo}/pulls/{num}/files"]) or []
        body = (pr.get("body") or "").strip().splitlines()
        first = body[0][:80] if body else ""
        created = it.get("created_at", "")
        rows.append({
            "repo": repo, "num": num, "title": pr.get("title", "")[:70],
            "sha": head[:8], "age": created, "draft": draft,
            "mergeable": mergeable, "ci": ci, "files": len(files),
            "summary": first,
            "failed": [r.get("name") for r in runs if r.get("conclusion") not in
                       ("success", "skipped", "neutral")][:3],
        })
        time.sleep(0.15)

    def verdict(r):
        # GitHub's mergeable_state is the authoritative word, and it has
        # values that are NOT "clean": "dirty" means the merge CONFLICTS,
        # "unstable" means a required check is failing, "behind" means the
        # base branch has moved ahead, "blocked" means branch protection
        # refuses the merge. Treating any of those as READY is how a queue
        # becomes decorative.
        if r["draft"]:
            return "DRAFT"
        ms = r["mergeable"]
        if ms in ("CONFLICTING", "dirty"):
            return "CONFLICT"
        if ms == "behind":
            return "BEHIND"
        if ms == "blocked":
            return "BLOCKED"
        if ms in ("unstable",):
            return "BLOCKED"
        if ms in ("UNKNOWN", "unknown"):
            return "UNKNOWN"
        if r["ci"] == "FAIL":
            return "BLOCKED"
        if r["ci"] == "NO-CI":
            return "NO-CI"
        return "READY"

    for r in rows:
        r["verdict"] = verdict(r)

    order = {"READY": 0, "BLOCKED": 1, "BEHIND": 2, "NO-CI": 3,
             "CONFLICT": 4, "UNKNOWN": 5, "DRAFT": 6}
    rows.sort(key=lambda r: (order[r["verdict"]], r["repo"], r["num"]))

    counts = {}
    for r in rows:
        counts[r["verdict"]] = counts.get(r["verdict"], 0) + 1

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(f"# generated {utc()} -- merge readiness for every open pull request\n")
        f.write("# source: the GitHub API (search + pull + check-runs + files), gh CLI, authenticated\n")
        f.write(f"# open PRs measured: {len(rows)}\n")
        f.write("# verdicts: " + ", ".join(f"{k}={counts.get(k,0)}" for k in
                ["READY","BLOCKED","NO-CI","CONFLICT","UNKNOWN","DRAFT"]) + "\n")
        f.write("#\n")
        f.write("## The queue, ranked\n")
        f.write("#\n")
        f.write("| verdict | repo | PR | age (created) | head | files | CI | mergeable_state | title |\n")
        f.write("|---|---|---|---|---|---|---|---|---|\n")
        for r in rows:
            f.write(f"| {r['verdict']} | {r['repo']} | #{r['num']} | {r['age'][:10]} | "
                    f"{r['sha']} | {r['files']} | {r['ci']} | {r['mergeable']} | "
                    f"{r['title'].replace('|','/')} |\n")
        f.write("\n## What each non-READY PR would need\n")
        f.write("#\n")
        for r in rows:
            if r["verdict"] == "READY":
                continue
            need = {
                "DRAFT": "it is a draft -- it was never meant to be merged as-is",
                "CONFLICT": "it conflicts with its base branch (mergeable_state: "
                           f"{r['mergeable']}); it needs a rebase",
                "BEHIND": "its base branch has moved ahead (mergeable_state: behind); "
                          "it needs its branch updated",
                "UNKNOWN": "GitHub has not computed mergeability yet; re-check",
                "BLOCKED": (f"a failing check: {', '.join(r['failed']) or '(unnamed)'}"
                            if r["ci"] == "FAIL"
                            else f"branch protection refuses it (mergeable_state: {r['mergeable']})"),
                "NO-CI": "it has no check runs at all -- nothing gates it",
            }[r["verdict"]]
            f.write(f"- **{r['repo']} #{r['num']}** ({r['verdict']}) — {need}. "
                    f"Head {r['sha']}, {r['files']} files, created {r['age'][:10]}.\n")
        f.write("\n## Totals\n")
        f.write("#\n")
        for k in ["READY", "BLOCKED", "NO-CI", "CONFLICT", "UNKNOWN", "DRAFT"]:
            f.write(f"- {k}: {counts.get(k,0)}\n")
        f.write(f"- total: {len(rows)}\n")
    print(f"wrote {out_path}")
    print(" ".join(f"{k}={counts.get(k,0)}" for k in
                   ["READY","BLOCKED","NO-CI","CONFLICT","UNKNOWN","DRAFT"]))


if __name__ == "__main__":
    main()
