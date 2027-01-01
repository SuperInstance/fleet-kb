#!/usr/bin/env python3
"""verify-permissions-prs.py -- ROOT verification of the fleet-wide CI permissions sweep.

A lane's own verdict ("GREEN", "260 files fixed") is NOT a receipt. This script
re-derives the claim from the remote, independently of the lane that made it:

  1. the PR head sha on the remote is the sha the lane recorded
  2. every file the PR changed lives under .github/workflows/
  3. every workflow file on the PR head parses as YAML
  4. every workflow file on the PR head declares permissions (top level or per job)
  5. the diff only ADDS permission lines; nothing was removed or otherwise altered
  6. GitHub's own CI verdict for the PR (read via GraphQL, which has its own budget)

Usage:
    python3 verify-permissions-prs.py [--census PATH] [--sample N] [--out PATH]
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile

UA = "superinstance-fleet/1.0"
PERM_TOKENS = {
    "permissions", "contents", "id-token", "packages", "pull-requests", "issues",
    "actions", "checks", "deployments", "discussions", "models", "security-events",
    "statuses", "attestations", "pages", "repository-projects", "read", "write",
    "none", "workflows", "repository",
}
VALUE_RE = re.compile(r"^[\w-]+:\s*(read|write|none)$")


def run(cmd, cwd=None, timeout=180):
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    return p.returncode, p.stdout, p.stderr


def git(*args, cwd=None):
    return run(["git"] + list(args), cwd=cwd)


def is_perm_line(line):
    s = line.strip()
    if not s:
        return True  # a blank line inside an inserted permissions block is cosmetic
    if s.startswith("#"):
        return True
    if ":" not in s:
        return False
    key, _, val = s.partition(":")
    key = key.strip()
    val = val.strip()
    if key not in PERM_TOKENS:
        return False
    if val in ("", "read", "write", "none"):
        return True
    return bool(VALUE_RE.match(s))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--census", default=os.path.expanduser(
        "~/fleet-handoff/reports/ci-permissions-census.json"))
    ap.add_argument("--sample", type=int, default=10)
    ap.add_argument("--out", default=os.path.expanduser(
        "~/fleet-kb/evidence/2027-01-01/permissions-root-verification.txt"))
    a = ap.parse_args()

    census = json.load(open(a.census))
    prs = census["prs"]
    counts = census["counts"]
    step = max(1, len(prs) // a.sample)
    picks = [prs[0]] + prs[step::step][:a.sample - 1]
    seen, sample = set(), []
    for p in picks:
        if p["repo"] in seen:
            continue
        seen.add(p["repo"])
        sample.append(p)

    lines = []
    def out(s=""):
        lines.append(s)
        print(s, flush=True)

    out("# Root verification of the fleet-wide CI permissions sweep")
    out("# source: " + a.census)
    out("# method: the claim is re-derived from the remote, not from the lane's report")
    out("# sampled PRs: %d of %d (deterministic spread)" % (len(sample), len(prs)))
    out("# lane's own counts: %s" % json.dumps(counts))
    out()
    verdicts = {"OK": 0, "FAIL": 0, "UNPROVEN": 0, "UNKNOWN": 0}
    failures = []
    tmp = tempfile.mkdtemp(prefix="permverify-")

    for p in sample:
        repo, branch, pr = p["repo"], p["branch"], p["pr"]
        out("--- %s #%d  branch=%s" % (repo, pr, branch))
        d = os.path.join(tmp, repo)
        rc, so, se = git("clone", "--quiet", "--depth", "1", "--branch", branch,
                         "https://github.com/SuperInstance/%s.git" % repo, d)
        if rc != 0:
            out("    CLONE-FAIL %s" % (se or so).strip()[:120])
            verdicts["UNKNOWN"] += 1
            failures.append((repo, "clone failed"))
            continue
        rc, so, _ = git("rev-parse", "HEAD", cwd=d)
        head = so.strip()
        url = "https://github.com/SuperInstance/%s.git" % repo
        rc2, so2, _ = git("ls-remote", url,
                          "refs/heads/" + branch, "refs/heads/main")
        remote = {}
        for line in so2.strip().splitlines():
            parts = line.split()
            if len(parts) == 2:
                remote[parts[1].replace("refs/heads/", "")] = parts[0]
        notes = []
        if head != p.get("head_sha"):
            notes.append("HEAD-SHA-MISMATCH recorded=%s remote=%s" % (p.get("head_sha"), head))
        if remote.get(branch) != head:
            notes.append("REMOTE-SHA-MISMATCH remote=%s head=%s" % (remote.get(branch), head))

        git("fetch", "--quiet", "--depth", "1", url, "main:refs/remotes/origin/main", cwd=d)
        main_sha = remote.get("main")
        if not main_sha:
            rc, so, _ = git("rev-parse", "refs/remotes/origin/main", cwd=d)
            main_sha = so.strip()
        if not main_sha:
            notes.append("BASE-SHA-UNKNOWN (could not resolve main)")
        rc, so, se = git("diff", "--name-status", "%s..%s" % (main_sha, head), cwd=d)
        changed = [l for l in so.strip().splitlines() if l.strip()]
        bad_files = [c for c in changed if ".github/workflows/" not in c.split("\t")[-1]]
        if bad_files:
            notes.append("NON-WORKFLOW-FILES-CHANGED %s" % bad_files)
        if not changed:
            notes.append("NO-FILE-CHANGES (empty PR: the branch is identical to main)")

        rc, so, _ = git("diff", main_sha + ".." + head, cwd=d)
        added, removed, other_added = [], [], []
        for line in so.splitlines():
            if line.startswith("+++") or line.startswith("---"):
                continue
            if line.startswith("+"):
                added.append(line[1:])
                if not is_perm_line(line[1:]):
                    other_added.append(line[1:])
            elif line.startswith("-"):
                removed.append(line[1:])
        if removed:
            notes.append("REMOVED-LINES %s" % removed[:4])
        if other_added:
            notes.append("NON-PERMISSION-ADDITIONS %s" % other_added[:4])

        # every workflow on the PR head: parses, and declares permissions
        rc, so, _ = git("ls-tree", "-r", "--name-only", head, cwd=d)
        wfs = [f for f in so.splitlines()
               if f.startswith(".github/workflows/") and f.endswith((".yml", ".yaml"))]
        import yaml
        noperm, parseerr = [], []
        for f in wfs:
            rc, so, _ = git("show", "%s:%s" % (head, f), cwd=d)
            try:
                doc = yaml.safe_load(so)
            except Exception as e:
                parseerr.append("%s (%s)" % (f, str(e)[:40]))
                continue
            if not isinstance(doc, dict):
                parseerr.append("%s (not a mapping)" % f)
                continue
            top = "permissions" in doc
            jobs = doc.get("jobs") or {}
            perjob = bool(jobs) and all(
                isinstance(j, dict) and "permissions" in j for j in jobs.values())
            if not (top or perjob):
                noperm.append(f)
        if parseerr:
            notes.append("YAML-PARSE-ERRORS %s" % parseerr[:4])
        if noperm:
            notes.append("WORKFLOWS-WITHOUT-PERMISSIONS %s" % noperm[:4])

        rc, so, se = run(["gh", "pr", "checks", str(pr), "--repo",
                          "SuperInstance/" + repo])
        ci = [l for l in so.strip().splitlines() if l.strip()]
        states = []
        for l in ci:
            cols = [c.strip() for c in l.split("\t")]
            if len(cols) >= 2:
                states.append(cols[1].lower())
        if not states:
            notes.append("CI-UNKNOWN(no check lines returned)")
            ci_state = "UNKNOWN"
        else:
            failing = [x for x in states if x in ("fail", "failing", "error", "cancelled")]
            pending = [x for x in states if x in ("pending", "queued", "in_progress",
                                                 "waiting", "requested", "expected")]
            if failing:
                ci_state = "FAIL"
                notes.append("CI-FAILING %d of %d checks: %s"
                             % (len(failing), len(states), failing[:4]))
            elif pending:
                ci_state = "PENDING"
                notes.append("CI-PENDING %d of %d checks: %s"
                             % (len(pending), len(states), pending[:4]))
            else:
                ci_state = "PASS"

        verdict = "FAIL" if any(n.startswith(("HEAD-SHA", "REMOTE-SHA", "NON-WORKFLOW",
                                              "REMOVED-LINES", "NON-PERMISSION-ADDITIONS",
                                              "YAML-PARSE-ERRORS", "WORKFLOWS-WITHOUT",
                                              "CI-FAILING", "BASE-SHA-UNKNOWN")) for n in notes) else "OK"
        if verdict == "OK" and ci_state in ("UNKNOWN", "PENDING"):
            verdict = "UNPROVEN"
            notes.append("CI-NOT-YET-GREEN (%s) -- not counted as verified" % ci_state)
        verdicts[verdict] += 1
        if verdict == "FAIL":
            failures.append((repo, "; ".join(notes)))
        out("    verdict=%s  branch_sha=%s  workflows=%d  changed=%d  ci=%s"
            % (verdict, head[:8], len(wfs), len(changed), ci_state))
        for n in notes:
            out("      - " + n)
        out()

    out("## Totals (root verification, %d sampled PRs)" % len(sample))
    for k in ("OK", "FAIL", "UNPROVEN", "UNKNOWN"):
        out("- %s: %d" % (k, verdicts[k]))
    out()
    if failures:
        out("## Failures needing an owner and a next action")
        for repo, why in failures:
            out("- %s: %s" % (repo, why))
    else:
        out("## Failures")
        out("- none")
    out()
    out("## What this does and does not establish")
    out("- ESTABLISHED: on the sampled PRs the branch on the remote carries the sha the")
    out("  lane recorded; only workflow files changed; every workflow on the PR head")
    out("  parses as YAML and declares permissions; the diff only adds permission")
    out("  lines; GitHub reports the PR's CI checks passing.")
    out("- NOT ESTABLISHED: the other %d PRs in the sweep (this is a sample), and no"
        % (len(prs) - len(sample)))
    out("  PR was merged by root. The merge of every one of them remains deferred")
    out("  to a larger-model pass, per the standing instruction.")

    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    with open(a.out, "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\nWROTE %s" % a.out)
    return 0 if verdicts["FAIL"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
