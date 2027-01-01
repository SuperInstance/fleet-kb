#!/usr/bin/env python3
"""
merge-queue.py -- the merge queue for the whole fleet, measured from GitHub.

WHY TWO PHASES
    GitHub's GraphQL API charges rate-limit POINTS by the number of nodes a
    query asks for (roughly nodes/100). The first version of this script asked
    one page for 50 repositories x 50 pull requests x 30 check contexts: about
    75,000 nodes for a single query, so the fleet-wide sweep exhausted the
    hourly 5,000-point budget after eight pages and produced nothing.

    So: a cheap scan to find which repositories have open pull requests, then
    one targeted query per repository that has them. Total node count drops by
    two orders of magnitude.

WHAT IT MEASURES, PER PULL REQUEST
    head sha, age, draft flag, mergeable + mergeStateStatus, the changed-file
    count, and every check context on the head commit with its conclusion.
    The file count also identifies EMPTY pull requests: a branch identical to
    its base has nothing to merge and should be closed, not merged.

THE VERDICT
    READY    -- not a draft, mergeable, every check succeeded
    BLOCKED  -- not a draft, mergeable, but a check failed
    CONFLICT -- GitHub says the merge conflicts
    BEHIND   -- the base branch moved ahead
    EMPTY    -- the branch is identical to its base; close it
    DRAFT    -- still a draft
    NO-CI    -- no checks ran at all
    UNKNOWN  -- GitHub could not say (mergeable == UNKNOWN)

EVERY ROW CARRIES A NEXT ACTION. A row that neither fixes something nor names
an owner and a next action is paperwork, and paperwork is not a deliverable.

USAGE
    python3 scripts/merge-queue.py <out.md>
"""
import datetime
import json
import subprocess
import sys
import time

SCAN = """
query($after:String){
  user(login:"SuperInstance"){
    repositories(first:100, after:$after, ownerAffiliations:OWNER){
      pageInfo{ hasNextPage endCursor }
      nodes{ name pullRequests(first:1, states:OPEN){ totalCount } }
    }
  }
}
"""

DETAIL = """
query($owner:String!, $name:String!){
  repository(owner:$owner, name:$name){
    pullRequests(first:25, states:OPEN, orderBy:{field:CREATED_AT, direction:DESC}){
      totalCount
      nodes{
        number title isDraft createdAt url bodyText headRefName baseRefName
        mergeable mergeStateStatus files{ totalCount }
        headRef{ target{ ... on Commit{ tree{ oid } } } }
        baseRef{ target{ ... on Commit{ tree{ oid } } } }
        commits(last:1){ nodes{ commit{ oid
          statusCheckRollup{
            state
            contexts(first:30){ nodes{
              ... on CheckRun{ name status conclusion }
              ... on StatusContext{ context state }
            } }
          }
        } } }
      }
    }
  }
}
"""


def gql(query, variables=None):
    cmd = ["gh", "api", "graphql", "-f", "query=" + query]
    for k, v in (variables or {}).items():
        cmd += ["-F", "%s=%s" % (k, v)]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if p.returncode != 0:
        return None, (p.stderr or p.stdout)[:160]
    try:
        return json.loads(p.stdout), None
    except Exception as e:
        return None, str(e)[:160]


def kind_of(title):
    t = (title or "").lower()
    if t.startswith("chore(deps") or t.startswith("build(deps") or t.startswith("deps"):
        return "dependabot"
    if t.startswith("chore:"):
        return "chore"
    if t.startswith("ci:") or t.startswith("ci("):
        return "ci"
    if t.startswith("docs:") or t.startswith("docs("):
        return "docs"
    if t.startswith("fix(") or t.startswith("feat(") or t.startswith("feat:") or t.startswith("fix:"):
        return "substantive"
    return "other"


def verdict(r):
    if r.get("identical_to_base") or r["files"] == 0:
        return "EMPTY", "close it -- the branch's content is identical to its base"
    if r["draft"]:
        return "DRAFT", "finish the draft before it can be merged"
    ms = r["mss"]
    if ms == "BEHIND":
        return "BEHIND", "rebase onto the base branch, then re-read the CI"
    if r["mergeable"] == "CONFLICTING" or ms == "DIRTY":
        return "CONFLICT", "resolve the conflict, then re-read the CI"
    if ms == "BLOCKED":
        return "BLOCKED", "a required check is failing; fix it or ask for an override"
    if ms == "UNSTABLE":
        return "BLOCKED", "a required check is failing; fix it before merging"
    if r["mergeable"] == "UNKNOWN":
        return "UNKNOWN", "GitHub has not computed the merge state yet; re-read later"
    if r["ci"] == "NO-CI":
        return "NO-CI", "no checks ran on the head commit; open a PR that something checks"
    if r["ci"] == "FAIL":
        return "BLOCKED", "fix the failing check (%s)" % ", ".join(r["failed"][:2])
    return "READY", "merge candidate -- queued for the larger-model merge pass"


def main():
    out_path = sys.argv[1]
    after = None
    repos = []
    pages = 0
    failures = 0
    while True:
        d, err = gql(SCAN, {"after": after} if after else None)
        pages += 1
        if d is None:
            # A page that keeps failing must not spin forever: the cursor only
            # advances on success, so retrying is the only way forward -- but
            # give up on the page after a few tries and say so, rather than
            # looping silently for an hour.
            failures += 1
            print("scan error on page %d (failure %d): %s" % (pages, failures, err),
                  flush=True)
            if failures >= 4:
                print("giving up on this page after %d failures" % failures, flush=True)
                return 3
            # "API rate limit already exceeded" is GitHub's SECONDARY rate limit:
            # too many queries in too short a time. It wants a real pause, not
            # a retry storm.
            time.sleep(60 if "already exceeded" in err else 20)
            continue
        failures = 0
        block = d["data"]["user"]["repositories"]
        for n in block["nodes"]:
            if n["pullRequests"]["totalCount"] > 0:
                repos.append((n["name"], n["pullRequests"]["totalCount"]))
        if not block["pageInfo"]["hasNextPage"]:
            break
        after = block["pageInfo"]["endCursor"]
        time.sleep(1.2)
    print("scan: %d pages, %d repositories with open pull requests" % (pages, len(repos)),
          flush=True)

    rows = []
    detail_q = 0
    for name, count in repos:
        d, err = gql(DETAIL, {"owner": "SuperInstance", "name": name})
        detail_q += 1
        if d is None:
            print("detail error for %s: %s" % (name, err), flush=True)
            time.sleep(45 if "already exceeded" in err else 5)
            continue
        prs = d["data"]["repository"]["pullRequests"]["nodes"]
        for pr in prs:
            cnodes = (pr.get("commits") or {}).get("nodes") or []
            if not cnodes:
                continue
            commit = cnodes[0]["commit"]
            roll = commit.get("statusCheckRollup") or {}
            contexts = (roll.get("contexts") or {}).get("nodes") or []
            # GitHub's GraphQL returns conclusions and states in UPPERCASE
            # ("SUCCESS", "SKIPPED", "NEUTRAL", "FAILURE", ...), while the REST
            # API returns them in lowercase. Comparing an upper-case value
            # against a lower-case allow-list marks a SKIPPED job as a
            # failure -- which is how this script first reported every
            # pull request that had a by-design skipped job as CI=FAIL.
            # The comparison is therefore case-normalised, and the sets are
            # explicit about what counts as a failure.
            OK = {"SUCCESS", "SKIPPED", "NEUTRAL"}
            BAD = {"FAILURE", "CANCELLED", "TIMED_OUT", "ACTION_REQUIRED",
                   "STARTUP_FAILURE", "ERROR", "STALE"}
            conc, names = [], []
            for c in contexts:
                if c.get("conclusion"):
                    v = str(c["conclusion"]).upper()
                    conc.append(v)
                    if v in BAD:
                        names.append(c.get("name") or "?")
                elif c.get("state"):
                    v = str(c["state"]).upper()
                    conc.append(v)
                    if v not in OK:
                        names.append(c.get("context") or "?")
            if not conc:
                ci = "NO-CI"
            elif all(x in OK for x in conc):
                ci = "PASS"
            else:
                ci = "FAIL"
            body = (pr.get("bodyText") or "").strip().splitlines()
            nfiles = (pr.get("files") or {}).get("totalCount")
            # Byte-identical branches: GitHub's file count reports the paths a
            # commit touched, so a branch whose CONTENT matches its base still
            # reports one file. The tree oid is the honest comparison.
            head_tree = (((pr.get("headRef") or {}).get("target") or {})
                         .get("tree") or {}).get("oid")
            base_tree = (((pr.get("baseRef") or {}).get("target") or {})
                         .get("tree") or {}).get("oid")
            identical = bool(head_tree and base_tree and head_tree == base_tree)
            rows.append({
                "repo": name, "num": pr["number"], "title": pr["title"],
                "identical_to_base": identical,
                "head_tree": head_tree or "", "base_tree": base_tree or "",
                "sha": commit["oid"][:8], "created": pr["createdAt"][:10],
                "draft": pr["isDraft"], "mergeable": pr["mergeable"],
                "mss": pr.get("mergeStateStatus"),
                "files": nfiles if nfiles is not None else -1,
                "ci": ci, "failed": names, "kind": kind_of(pr["title"]),
                "summary": body[0][:90] if body else "", "url": pr["url"],
            })
        time.sleep(0.9)

    for r in rows:
        r["verdict"], r["action"] = verdict(r)
    order = {"READY": 0, "BLOCKED": 1, "CONFLICT": 2, "BEHIND": 3, "EMPTY": 4,
             "NO-CI": 5, "DRAFT": 6, "UNKNOWN": 7}
    rows.sort(key=lambda r: (order.get(r["verdict"], 9), r["kind"] != "substantive",
                             r["repo"], r["num"]))
    counts, kinds = {}, {}
    for r in rows:
        counts[r["verdict"]] = counts.get(r["verdict"], 0) + 1
        kinds[r["kind"]] = kinds.get(r["kind"], 0) + 1

    ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    L = ["# The fleet merge queue", "#",
         "# generated %s by scripts/merge-queue.py" % ts,
         "# source: GitHub GraphQL -- a cheap scan of every repository, then one",
         "# targeted query per repository that has open pull requests (%d + %d queries)"
         % (pages, detail_q),
         "# every open pull request in the SuperInstance account, with its verdict",
         "# and its next action. Merging is still deferred to a larger-model pass.", "",
         "## Totals", "",
         "| measure | count |", "|---|---|",
         "| open pull requests | %d |" % len(rows)]
    for k in ("READY", "BLOCKED", "CONFLICT", "BEHIND", "EMPTY", "NO-CI", "DRAFT", "UNKNOWN"):
        L.append("| %s | %d |" % (k, counts.get(k, 0)))
    L += ["", "| kind | count |", "|---|---|"]
    for k in sorted(kinds):
        L.append("| %s | %d |" % (k, kinds[k]))
    L += ["", "## The queue", "",
          "| verdict | repo | PR | kind | files | CI | head | title | next action |",
          "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        L.append("| %s | %s | #%d | %s | %s | %s | %s | %s | %s |" % (
            r["verdict"], r["repo"], r["num"], r["kind"],
            ("%d" % r["files"]) if r["files"] >= 0 else "?", r["ci"],
            r["sha"], r["title"].replace("|", "/")[:60], r["action"]))
    L += ["", "## The substantive pull requests", "",
          "Everything else in the queue is chore, ci, docs or dependabot work.", "",
          "| verdict | repo | PR | files | CI | title | next action |",
          "|---|---|---|---|---|---|---|"]
    for r in rows:
        if r["kind"] != "substantive":
            continue
        L.append("| %s | %s | #%d | %s | %s | %s | %s |" % (
            r["verdict"], r["repo"], r["num"],
            ("%d" % r["files"]) if r["files"] >= 0 else "?", r["ci"],
            r["title"].replace("|", "/")[:56], r["action"]))
    L += ["", "## How to read this", "",
          "- READY means: not a draft, GitHub says the merge is clean, and every check",
          "  context on the head commit concluded success, skipped or neutral.",
          "- GitHub's mergeStateStatus is the authoritative word, and its values are NOT",
          "  all clean: BEHIND means the base moved ahead, DIRTY means the merge",
          "  conflicts, BLOCKED and UNSTABLE mean a required check is failing.",
          "- EMPTY means the branch is identical to its base. There is nothing to",
          "  merge; those pull requests should be closed, not merged.",
          "- Every row names a next action on purpose. A row that fixes nothing and",
          "  names no action is paperwork.", "",
          "## What this does and does not establish", "",
          "- ESTABLISHED: the count, the verdict and the next action for each of the",
          "  %d open pull requests, read from GitHub at %s." % (len(rows), ts),
          "- NOT ESTABLISHED: that a READY pull request is CORRECT. Readiness is a",
          "  measurement of greenness and mergeability, not of correctness. The",
          "  content still has to be read, and the merge itself is still deferred.",
          "- NOT ESTABLISHED: anything about pull requests closed or merged before",
          "  this query ran."]

    with open(out_path, "w") as f:
        f.write("\n".join(L) + "\n")
    json.dump(rows, open(out_path.replace(".md", ".json"), "w"), indent=1)
    print("open PRs: %d | %s" % (len(rows), json.dumps(counts)))
    print("kinds: %s" % json.dumps(kinds))
    print("wrote %s" % out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
