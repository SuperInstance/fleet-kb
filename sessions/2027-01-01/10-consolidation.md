# 10 — Consolidation: the published surface, the merge queue, and the lanes that said "succeeded"

*Session 2027-01-01 (second block) · status: current*

This block did less building and more measuring. The build lines kept running
throughout — a fleet-wide CI permissions sweep (203 pull requests), a red-CI
repair lane, and the second FLUX crate — and root spent its own time turning
their claims into receipts, then fixing what the receipts exposed.

**Receipts in `evidence/2027-01-01/`:**

| file | what it shows |
|---|---|
| `tag-restore.md` + `tag-restore-receipt.tsv` | 34 git tags restored; every one proven and re-verified on the remote |
| `docsrs-verification.md` | 115 of 115 library crate-versions serve live API documentation |
| `permissions-root-verification.md` | root's independent re-derivation of 20 of the 203 permissions pull requests |
| `ci-permissions-census.md/.json` | the lane's own census (238 repositories measured) |
| `red-ci-lane.md` | the red-CI repair lane's report |
| `merge-queue.md` + `.json` | the merge queue: every open pull request with a verdict and a next action |
| `flux-exec-publish/` | the publish receipt for `flux-exec-sheaf` 0.1.0 |

---

## F-22. Every published gem is live on RubyGems — checked, not assumed

### CLAIM

The six published gems are on rubygems.org at the versions the receipt claims.

`PROVEN` · *Evidence:* `https://rubygems.org/api/v1/versions/<gem>.json`, read
2027-01-01T20:07Z

### EVIDENCE

`flux-asm` 0.2.0 · `fleet-tape` 0.1.1 · `receipt-rail` 0.1.0 · `jcs-rb` 0.1.0 ·
`flux-conformance` 0.1.0/0.1.1/0.1.2 · `qroom-client` 0.1.0 — eight versions, all present.

### REASONING

RubyGems has no rate war (`gem push` is instant) and no publish window, so the
only question a gem ever asks is whether it is really there. It is.

### COUNTER

The registry answers a 404 for a name that was never pushed, and a gem that
pushed but whose version was later yanked still lists. This receipt records
existence, not quality.

### NEXT

- No action needed. The npm publish remains blocked on Casey's 2FA (E403).

---

## F-23. The fleet's own pull-request sweep exhausted GitHub's API budget — and `rate_limit` under-reported it

### CLAIM

The core REST budget was exhausted (5000/5000) during the permissions sweep, but
`gh api rate_limit` reported 909 used and 4091 remaining for the same token.

`PROVEN` · *Evidence:* `gh api -i repos/SuperInstance/fleet-kb` headers versus
`curl .../rate_limit`; 2027-01-01T19:46Z and 20:08Z

### EVIDENCE

- A real call returned `HTTP/2.0 403`, `X-RateLimit-Limit: 5000`,
  `X-RateLimit-Used: 5000`, `X-RateLimit-Remaining: 0`,
  `X-RateLimit-Reset: 1798834337` (2027-01-01T20:12:17Z).
- At the same moment, `/rate_limit` said `used: 909, remaining: 4091`, reset 20:33:40Z.
- `git ls-remote --tags` and `git push` worked throughout: the git protocol is
  not the REST API and has no budget.
- The **search** API (30/min) and the **GraphQL** API (5000 points/hour) are
  separate buckets and kept working.

### REASONING

The failure mode is the familiar one: a 403 body that reads like an empty
result. A lane asking "does this repo have tags?" through a rate-limited
endpoint gets an error body, and an error body looks exactly like "no tags" —
which would have produced a receipt claiming a tag is missing when it is
present, or a push of a tag that already exists.

### COUNTER

- The 5000/hour figure is generous until 203 pull requests are opened at once:
  each pull request costs several calls, and a sweep multiplies.
- The budget resets on the hour, so the fleet cannot treat it as a daily pool.

### NEXT

- **Every lane reads GitHub over `git ls-remote`, not the REST API.** Written
  into the tag-restore lane's brief mid-flight when the first 403s appeared.
- GitHub's GraphQL charges **points by node count** (roughly nodes/100). A query
  asking for 50 repositories x 50 pull requests x 30 check contexts is ~75,000
  nodes — 750 points for ONE query. The merge-queue script was rewritten into a
  cheap scan plus one targeted query per repository that has pull requests.
- When a probe is rate-limited, the answer is UNKNOWN. Never ABSENT.

> AMENDED 2027-01-01T21:12Z — the under-reporting was confirmed a SECOND time and on a
> SECOND budget. `/rate_limit` reported the GraphQL bucket as **2005 used / 2986
> remaining**; a real GraphQL call's headers said **5000 used / 0 remaining**, reset
> 21:44:40Z. So the endpoint under-reports BOTH budgets, and it is not a REST-only
> quirk. The rule is unchanged and now twice-proven: **the headers on a real call are
> the measurement; `/rate_limit` is a rumour.**

---

## F-24. A lane's "GREEN" is not a receipt — and two of the failures were pre-existing

### CLAIM

The permissions lane reported every pull request GREEN. Root's independent
re-derivation of a sample of 20 found 2 with failing checks and 3 with an empty
diff.

`CONTRADICTED` (partially) · *Evidence:* `evidence/2027-01-01/permissions-root-verification.txt`

### EVIDENCE

- Root re-derived each verdict from the remote, not from the lane's report:
  the branch sha on the remote equals the sha the lane recorded; only files
  under `.github/workflows/` changed; every workflow on the pull request head
  parses as YAML and declares `permissions:`; the diff only adds permission
  lines; GitHub's own checks were read through GraphQL.
- **18 of 20 OK. 2 FAIL**: `plato-engine-block-zig` #2 (2 of 4 checks failing)
  and `sunset-ecosystem` #39 (1 of 8 checks failing).
- **3 of 20 had an empty diff** — the branch is byte-identical to its base, so
  there is nothing to merge: `plato-engine-block-zig` #2, `session-miner` #2,
  `ternary-spreadsheet` #3.
- Differential gate: `sunset-ecosystem`'s **main** branch is itself red
  (`CI=cancelled`, `Commit-Caster=success`). The pull request did not break a
  green build; it inherited a broken one.

### REASONING

Two different errors, and the difference matters. The failing checks are
**pre-existing divergences**, so the pull requests are not the cause and must
not be "fixed" by weakening a gate — the vessel differential-gate pattern: pin
the known divergence, fail only on NEW ones. The empty pull requests are a
different animal: they are noise. A pull request whose branch is identical to
its base should be closed, not merged, and 3 in 20 suggests roughly 30 of the
203.

### COUNTER

- The lane's guard script is sound on its own terms: it verified 342 workflow
  files across all 203 branches with 0 problems. It checks *permissions
  declaration*, not *CI greenness* and not *diff emptiness*. Both lanes can be
  right about different things.
- A 20-of-203 sample bounds the error rate, it does not enumerate it.

### NEXT

- The guard is **not wired into CI as a required check**. Until it is, it is a
  script nobody runs. Wiring it is the next action, and it is root's.
- Empty pull requests belong in the merge queue as a distinct verdict so they
  can be closed in one pass. `merge-queue.py` now emits **EMPTY**.

---

## F-25. A lane can finish "succeeded" having pushed nothing and written no report

### CLAIM

The tag-restore lane ended with status `succeeded` and delivered no tags, no
report, and no receipt.

`PROVEN` · *Evidence:* no files at `~/fleet-handoff/reports/tag-restore*`; zero
tags on the sampled remotes; the lane's own working files survived only in
`/tmp/tagrestore/`

### EVIDENCE

- `ls ~/fleet-handoff/reports/tag-restore*` → *No such file or directory*.
- `git ls-remote --tags` on five of the target repositories → no tags.
- What survived: 26 per-crate comparison JSONs and `cargover.tsv` in
  `/tmp/tagrestore/`, the lane's last act being a mid-refactor of its comparator.
- Its own narrative ended at *"the paths resolve relative to the member's
  manifest directory, not the worktree root"* — it was still fixing its tool.

### REASONING

The harness reports a lane's exit status, not its deliverable. A lane that runs
for forty minutes, writes working files to /tmp, and stops one step before
finishing reports success to the parent. **Receipts-or-decorative** is not a
style preference; it is the only thing standing between "the fleet did a thing"
and "the fleet believes it did a thing".

### COUNTER

- The lane's surviving comparison data was genuinely useful: it identified the
  published sha for 29 of the 31 crates, and root's own proof reused that lead
  after re-deriving it independently.
- A lane that fails loudly and leaves its evidence behind is more useful than
  one that fails silently.

### NEXT

- **Root finished the job** from the lane's evidence: `scripts/restore-tags.py`
  (`evidence/2027-01-01/tag-restore-receipt.tsv`).
- A lane's deliverable is a FILE, not a claim. Ask for the path.

---

## F-26. `cargo publish` does not push a tag, and docs.rs builds from the tag

### CLAIM

Every published fleet crate needs the git tag `v<version>` in its own
repository, or its documentation is built from whatever the default branch
holds instead of the published commit. Root restored 34 of them, each proven
against the published bytes.

> **AMENDED 2027-01-01T21:05Z — the strong form ("no tag = no documentation") was WRONG.**
> `eval-seal` 0.1.0 has no tag on its remote and still serves a live rustdoc index, naming
> every published module; `strip-check` 0.1.0 has no `v0.1.0` and still serves live
> documentation. docs.rs falls back to another ref — normally the default branch — and builds
> from that. The tag's job is to **pin** the documentation to the published commit, so that it
> cannot describe code that was never published. The sweep stands; the stated symptom was
> wrong. See F-21's amendment in `03-findings.md`.

`PROVEN` · *Evidence:* `evidence/2027-01-01/tag-restore-receipt.tsv`, `tag-restore.md`

### EVIDENCE

- The authoritative commit for each crate is in `.cargo_vcs_info.json` **inside
  the published tarball** — cargo writes the exact git sha there.
- The proof compares git blob hashes: every published source file must exist
  inside that commit at ONE directory prefix with identical content, and
  `Cargo.toml.orig` must equal the commit's `Cargo.toml` byte for byte.
- **34 tags pushed. 34 re-verified from the remote by root: OK=34, FAIL=0.**
- 13 crate-versions remain untagged, each for a recorded reason:
  12 tree-mismatch (the published bytes are in no commit of the repository) and
  1 unknown repository (`traj-divergence` — the repository does not exist).
- No tag was moved, deleted or force-updated. Only additions.

### REASONING

The published crate is a byte-for-byte fact; the tag is a pointer at the code
that produced it. When the pointer is missing, the crate is on crates.io and
discoverable, but undocumented and unreachable by API search. Nothing in the
registry API mentions this, so the only honest test is to ask docs.rs for the
page.

### COUNTER

- `cargo publish` refuses a dirty tree, so for a crate published from a clean
  checkout the published sha IS the tagged commit, and the tag is exact by
  construction. The proof is still done per crate, because crates published
  from rewritten or never-pushed branches need the history search.
- A tag that points at the wrong commit is worse than no tag: it publishes
  documentation for the wrong code. Hence: prove, then tag; never guess.

### NEXT

- The 12 tree-mismatch crates need a human decision: republish at a version
  whose commit is on the remote, or accept them as undocumented. Named in the
  receipt, one line each.
- `scripts/restore-tags.py` is idempotent and re-runnable; the roster comes
  from the published-crate receipts, so a newly published crate is picked up on
  the next run.

---

## F-27. A 200 from docs.rs is not documentation — three false positives in root's own verifier

### CLAIM

`scripts/verify-docsrs.py` had to be corrected three times before its verdict
meant anything. The final rule: a library crate is documented only when the
page returns 200, carries a rustdoc "Crate Items" section, and names every
public module the published `lib.rs` declares.

`CORRECTED` · *Evidence:* `evidence/2027-01-01/docsrs-verification.md`

### EVIDENCE

1. **The JSON API lies by omission.** `https://docs.rs/api/v1/crates/<crate>`
   answers **400 with an HTML body**. A parser expecting JSON reads a web page.
2. **The URL segment is the LIBRARY name.** `attempt-complete` is served at
   `/attempt_complete/`; the hyphenated URL returns **404 for a fully
   documented crate**. `si-conservation-enforcer` is served at
   `/conservation_enforcer/` — a third name again, from its `[lib]` section.
3. **Legitimately absent modules are not defects.** A private module
   (`mod error;` plus `pub use error::Error;`) is not documented and must not be
   demanded. A binary-only package (`qroomd`, `quilt-mhs-cli`) has no library
   target at all and docs.rs does not document binaries — recorded as
   NOT-APPLICABLE, not as a failure. A module behind
   `#[cfg(feature = "audit")]` is not built by the default docs.rs build, so
   rustdoc correctly leaves it out.

**Final measurement: 115 LIVE, 2 not applicable, 0 without.**

### REASONING

Every one of these is the same failure wearing different clothes: a test that
does not know what it is testing. The first version asked for the crate name;
the second asked for private modules; the third asked for feature-gated
modules. Each looked rigorous. Each would have reported a defect that does not
exist — the paperwork failure in its purest form, a receipt that looks like
work.

### COUNTER

- The corrections were found only because the verifier compares against the
  PUBLISHED BYTES (the tarball) rather than against a list someone wrote down.
- "0 without" is a statement about this roster and this moment, not a law.

### NEXT

- The verifier is a script, not a note: `scripts/verify-docsrs.py`, re-runnable
  against any receipt.

---

## F-28. Two crates in one repository cannot share a version number

### CLAIM

`flux-trace` and `flux-exec-sheaf` are both 0.1.0 in `SuperInstance/flux-geometry`.
docs.rs resolves a crate's documentation from the tag `v<version>` **in that
repository**, so the two crates compete for the same tag name.

`PROVEN` · *Evidence:* `git ls-remote --tags SuperInstance/flux-geometry` →
one tag, `v0.1.0` → 59125811 (the flux-trace commit, which does not contain
`crates/flux-exec-sheaf`)

### EVIDENCE

- `flux-exec-sheaf` 0.1.0 published 2027-01-01T20:19:21Z; its artifact carries
  `sha1: f754e08125459d64d347411d14ed086e42ee885f` and
  `path_in_vcs: crates/flux-exec-sheaf`.
- The tag `v0.1.0` points at 59125811, which contains only `crates/flux-trace`.
- Both crates nevertheless serve live documentation today, and the
  flux-exec-sheaf page names the right modules (coboundary, laplacian, energy,
  graph, dense, restriction, spectrum, stalk) — so docs.rs found a build it
  liked. **The mechanism is not established** and is recorded as such.

### REASONING

The collision is latent, not active: today the second crate got served anyway.
The next version bump of either crate at the same version number will make the
two fight, and the loser will serve the other's documentation or none.

### COUNTER

- crates.io versions are independent of repository tags, so publishing both at
  0.1.0 is legal and the crate itself is unaffected. Only the documentation
  shares the namespace.
- The qroom repository has the same shape: `qroom-core`, `qroomd`, and
  friends all at 0.1.0.

### NEXT

- Before publishing another version of either crate in a multi-crate
  repository, give each crate its own version line. Recorded, not fixed — the
  version line is a shared workspace field, so this is a design decision for
  the next agent, and it must not be made unilaterally while the merge pause
  holds.

---

## F-29. The merge queue had to be rebuilt on GraphQL, and GraphQL charges by node count

### CLAIM

The merge queue is the fleet's most important unbuilt artifact, and the first
implementation of it could not be run: four REST calls per pull request at 363
open pull requests is ~1,450 core calls, and the core budget was empty.

`PROVEN` · *Evidence:* `evidence/2027-01-01/merge-queue.md`, `.json`

### EVIDENCE

- The open pull request count was established three independent ways —
  GraphQL per-repository sums, the search API total, and REST listings per
  repository — all agreeing on the same number.
- The first GraphQL version asked for 50 repositories x 50 pull requests x 30
  check contexts per page. GitHub charges points by node count: ~75,000 nodes
  for one query, so the hourly 5,000-point budget was gone after eight pages
  and the run produced **no artifact at all**.
- The rewrite is a cheap scan (every repository, one node each) plus one
  targeted query per repository that actually has pull requests.

### REASONING

A budget-aware tool is not a slower tool; it is the only tool that runs. The
first version failed silently in the worst way — it exited with an error and
wrote nothing, and a merge queue that does not exist looks exactly like a
merge queue that is empty.

### COUNTER

- Readiness is a measurement of greenness and mergeability, **not of
  correctness**. A READY pull request still has to be read.
- Merging remains deferred to a larger-model pass (D-08). This artifact is
  the queue that pass would work through, and it says so.

### NEXT

- The queue names a next action on every row. A row that fixes nothing and
  names no owner is paperwork, and paperwork is not a deliverable.
- The EMPTY verdict is new: pull requests whose branch is identical to their
  base should be closed rather than merged.

---

## F-30. The lane that repaired red CI found four repos it could not fix, and said so

### CLAIM

The red-CI lane fixed what it could and named what it could not, with owners.

`PROVEN` · *Evidence:* `evidence/2027-01-01/red-ci-lane.md` (270 lines)

### EVIDENCE

- Fixed repos carry local reproductions of the failures (261 passed / 7
  skipped in one suite, 12 passed in another, `check_db_connection()` returning
  True under SQLAlchemy 2.0.23, `npm ci --dry-run` exit 0 over 1446 packages).
- It declined to fix things by weakening a gate: "make this repo green" was
  scoped to fixing the code, and a gate change would be reported instead.
- It named four remaining reds with owners and commands, including
  `DMLogn8n` (whose lint debt alone is a 157-file repair) and
  `hermes-construct` (which stays red until `.hermes/` is committed or the
  test retired).
- It also reported its own bug: a CRLF normalisation that rewrote three files
  end to end, caught and fixed with **follow-up commits, no force-push**.

### REASONING

The lane's value is not the count of green repos; it is that its remaining
reds are each attached to an owner and a command. That is the difference
between a backlog and a queue.

### COUNTER

- `nix` is not installed on Thor, so the hermes build is verified only by CI.
- 64 modules under hermes `tests/gateway/` fail to collect locally — an
  environment gap, recorded as such rather than as a code failure.

### NEXT

- `DMLogn8n` and `hermes-construct` need an owner decision before they can
  move. Both are named in the report.

## F-31. The residency heat exists, was extracted, and now has an oracle that cannot be faked

### CLAIM

The L4 residency heat is now a real zero-dependency crate, `residency-heat`, built by **extracting**
OpenConstruct's existing state machine — not by repurposing `heat-spectral`, and not by writing a
lookalike.

`PROVEN` · *Evidence:* `evidence/2027-01-01/` (the crate's report and CI), the crate's own
`tests/oracle/residency.rs`, and root's independent re-run of the tests.

### EVIDENCE

- **51 tests pass** on root's own re-run (the lane's own count was the same).
- **Zero runtime dependencies**, measured two ways: the manifest has **no `[dependencies]` section
  at all**, and `cargo tree --edges normal` prints exactly one line — the crate itself. The
  `serde`/`serde_json` dev-dependencies exist only so the *oracle* compiles unchanged.
- **The oracle is upstream, byte for byte.** `tests/oracle/residency.rs` is 529 lines with sha256
  `ee7da81b9a433313…`, and root re-downloaded OpenConstruct's `residency.rs` from GitHub and
  compared: **IDENTICAL**. The CI job `oracle-is-upstream` re-downloads it and diffs it again on
  every run.
- The differential test compares state and anomaly flag against that oracle over the original's own
  fixtures at every window length, over a NaN quality, and over **4,000 generated traces** — and
  asserts the sweep was not vacuous. Twelve discrimination tests each **fail if the classifier is
  broken** (flatten the quality, default the roads, metronome the rhythm, break each on the cold
  side, shorten the anomaly prefix, change the window, hard-code the thresholds).
- The public surface is the shape the guide asked for: `HeatState { Warm, Cooling, Cold }`,
  `HeatReading`, `heat(observations, window, config)`, `Observation`, `SignalError`, and a
  `substrates` module — so the mechanism knows nothing about rooms or LoRAs.
- PR #1 is open, 6 CI checks green, nothing published.

### REASONING

The proof that matters here is the oracle. A classifier extracted from another crate and tested
against itself proves only that the code agrees with itself. Vendoring the upstream file
**byte-for-byte** and diffing it in CI means the oracle cannot drift, cannot be quietly edited, and
cannot be replaced with a stub that always agrees.

### COUNTER

- The oracle is vendored rather than depended on, because cargo refuses one dependency naming both
  `git` and `path` and the upstream package is not at its repository root. The cost is a 529-line
  copy that must be re-synced by hand when upstream moves. The CI job catches that: a changed
  upstream file fails the diff, loudly.
- `confidence` has no oracle — only its definition, bounds, monotonicity and determinism were
  tested, not its usefulness. The 4,000-trace sweep is a strong finite check, not a formal
  equivalence proof.

### NEXT

- The wardrobe adapter has never seen a real REPERTORY trace; its fixtures were written for this
  crate. The first real trace is the test that matters.
- Not published. The name is free on crates.io; publication is not authorised.

---

## F-32. My own merge queue reported every pull request with a skipped job as CI=FAIL

### CLAIM

The merge-queue artifact — the queue a larger-model merge pass would work from — had **a wrong CI
column**, and it was wrong in a way that looked entirely plausible.

`PROVEN` · *Evidence:* the queue's row for `flux-geometry` #1 and #2 read `CI: FAIL` with
`failed = [lint, test, msrv, zero-dep-law]`, while `gh pr checks` on the same pull requests reads
**pass** for all four, and the raw GraphQL contexts read `conclusion: "SUCCESS"`.

### EVIDENCE

- The classifier compared GraphQL's conclusions against a mixed-case allow-list. GraphQL returns
  them **UPPERCASE** (`SUCCESS`, `SKIPPED`, `NEUTRAL`, `FAILURE`); the REST API returns them
  lowercase. `"SUCCESS"` happened to be in the set (it had been added for the REST path) and
  `"SKIPPED"` was not — so a pull request whose checks included a **by-design skipped job** (the
  flux crates' `failure-logs` job skips by design) was reported as CI=FAIL, and named the
  *passing* jobs as the failures.
- **EMPTY never fired.** GitHub's pull-request file count reports the paths a commit *touched*, so
  a branch whose content is byte-identical to its base still reports one file. Root's earlier
  git-diff measurement found 3 of 20 sampled branches byte-identical; the queue could never see
  that. The fix compares the **tree oids** of the head and the base, which is the honest
  comparison.

### REASONING

This is the same failure the whole fleet keeps meeting, in a new costume: a probe that cannot say
"I don't know" says something confident instead. The artefact was not decorative — it was
*wrong*, and wrong in the direction of blocking merges. It was caught only because root compared
the artifact against `gh pr checks` for a specific pull request instead of trusting the artifact's
own summary.

### COUNTER

- The artifact had been generated by a script that ran to completion, wrote 66 KB, and reported
  plausible totals. Nothing about it looked wrong. The catch came from a spot check against a
  second source — which is the only reason it was caught at all.
- A cheaper defence would have been to classify from `statusCheckRollup.state` (a single
  SUCCESS/PENDING/FAILURE field) instead of from the per-context conclusions. That is the simpler
  signal and it is what the rollup is for.

### NEXT

- The classifier now normalises case, treats SKIPPED and NEUTRAL as non-failing, names an explicit
  set of failing conclusions (`FAILURE`, `CANCELLED`, `TIMED_OUT`, `ACTION_REQUIRED`,
  `STARTUP_FAILURE`, `ERROR`, `STALE`), and detects emptiness by comparing tree oids.
- The queue was regenerated with the fix. **The merge queue's numbers before this finding are not
  to be used.**

---
---

## Corrections kept, not deleted

- **F-23**: the first statement of the rate-limit finding said there were *two*
  credential buckets. The measurement says otherwise: one bucket, and
  `/rate_limit` under-reports it. The finding above is the corrected form.
- **F-27**: three verifier revisions, all three kept in the script's git
  history. The rule that survived is the one above.
- **F-24**: the permissions lane's own report still claims every pull request
  is green. That claim is **not** deleted from the record; it is corrected here,
  and the lane's own guard script remains valid for what it actually checks.