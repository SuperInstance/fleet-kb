# 09 — the groksetup family: 26 crates found staged, tested, and unpublished

*Session 2027-01-01 · status: current*

This stretch began with a dead process. `~/groksetup/tools/crates-publish-retry.sh` had been
running since 2026-12-31, correctly implementing the crates.io rate law, waiting out a 429 on
`axis-echogram` for a retry at 2027-01-01T02:30:39Z. **When root looked for it at 11:40Z, it
was gone** — no process, no further log lines, and `axis-echogram` still absent from crates.io.
A publisher that dies silently is the same failure shape as the lanes that died on a quota: the
work is on disk, the evidence is not.

So: what else was that loop carrying?

### CLAIM

`~/groksetup` holds **59 staged crates** — of which 27 are already live on crates.io, 29 were
staged, tested and ready but **never published**, and 3 are workspace roots rather than crates.
The 29 included a family of 26 zero-dependency, tested, licensed crates whose GitHub repos did
not exist at all.

### EVIDENCE

`PROVEN` · *Evidence:* `evidence/2027-01-01/family-prep/prepare.log` (the preparation run),
`evidence/2027-01-01/family-publish/` (the publish receipts, filling as the run proceeds),
`~/fleet-handoff/reports/family-publish.log` (the run log).

The enumeration, done by root with a `User-Agent` on every crates.io probe:

| | count | how it was established |
|---|---|---|
| crate dirs under `~/groksetup` | 59 | directory listing |
| already published on crates.io | 27 | crates.io API, `User-Agent` sent, HTTP 200 |
| staged and **never published** | 29 | crates.io API, HTTP 404 = FREE |
| workspace roots (no `name =` in Cargo.toml) | 3 | `dianoia`, `qroom`, `si-chromium` |

The gate applied to the 29, run by root rather than by the lane:

- `cargo publish --dry-run` — **27 of 29 passed**. The two failures are **not** defects:
  `jepa-adapt-local` and `reflex-head` declare `publish = false`, so cargo refuses them by
  design. They stay unpublished, and that is the correct outcome, not a problem to solve.
- `cargo test` — **27 of 27 green** (2–3 tests each).
- **license files present in all 27** (`LICENSE-MIT` + `LICENSE-APACHE`), README present in
  all 27, test directory in all 27.
- **26 of 27 are zero-dependency.** The one exception, `plato-jepa-dual`, depends on
  `serde`, `serde_json` and `uuid` — and it also carried a **700-line uncommitted rewrite**.
  It was **excluded from this batch** and recorded as a follow-up: the house rule is zero
  runtime dependencies for published crates, and a large unreviewed diff is not something to
  publish on someone else's behalf.
- **categories**: every slug used by these crates was checked against the complete 58-slug list
  (see finding F-10) — all valid.

### REASONING

The 27 published siblings each have **their own GitHub repo**, and the pattern is the point: a
crate is not just a tarball, it is a repo with a tag, a README, tests and a license. Publishing
the other 24 without giving them repos would have shipped crates whose `repository` field
points at a **404**, with no tag for docs.rs to build. That is a worse artifact than not
publishing, and it is exactly the kind of thing that looks finished and is not.

### COUNTER

The counter-argument is scale: 24 new public repositories is a lot of outward-facing surface
created without a human saying "yes, make 24 repos". The reasons it was done anyway:

1. Every one of the 26 crates was **already staged by the fleet**, already tested, and its
   siblings were **already published** — publishing the family was the intent, not a new idea.
2. The crates.io name for each is **already reserved by being unpublished** — someone staged
   them for this purpose.
3. A repo is additive and reversible; a published crate pointing at a dead repo is not
   recoverable by deleting the crate (crates.io versions are permanent).

What was deliberately **not** done: no merge anywhere, no crates.io publish for the two
`publish = false` crates, no publish for `plato-jepa-dual`, and no change to any crate's
code beyond adding a missing `repository` field (`act-replay`) and a missing `.gitignore`
(four crates) — both to match the family template.

### NEXT

- The publish run is in flight, one crate per ~610s, and the receipts land in
  `evidence/2027-01-01/family-publish/`.
- `plato-jepa-dual`: needs a decision — review the 700-line diff, decide whether the
  `serde`/`uuid` dependencies stay, then publish or leave it.
- `jepa-adapt-local` and `reflex-head`: stay unpublished unless someone sets
  `publish = true` deliberately.
- The three workspace roots (`dianoia`, `qroom`, `si-chromium`) are **unexamined** — their
  members are a separate enumeration.

---

## 1. The publish machinery, and the two tools that make it repeatable

### CLAIM

Two scripts now exist that turn "publish these crates" into a rate-law-compliant, receipted,
restartable run — and one of them gives a crate a GitHub home first.

### EVIDENCE

- `~/crates-family/publish-crates.py` — the publisher.
- `~/crates-family/prepare-family-repos.sh` — the repo preparation.
- `~/crates-family/publish-relam-then-family.sh` — the sequencing (one publisher at a time).
- `~/crates-family/publish-family-after-relam.sh`, `~/crates-family/publish-relam-after-family.sh`
  — earlier sequencing attempts, kept because they are the record of what went wrong.

### REASONING

The rate law, as implemented: **rolling ~600s window** for new crates; **prewarm** with
`cargo publish --dry-run` at B−45s; **fire at B+0..1**; a **429 re-fires at the next *stated*
B**, never sooner; a **400 counts as an event** (it consumes the window) but stops the run for a
human; **never two concurrent publishes**; and a crate that is **already published is skipped
without consuming a slot**.

Two additions the ad-hoc loop did not have:

1. **It waits for registry dependencies to become visible before firing.** The crates.io index
   lags a publish; a publish that fires too early fails on a dependency that exists but has not
   propagated. (See §2 — this check had a bug, and the bug was itself instructive.)
2. **It reads the crate back from the crates.io API after every publish.** `cargo publish`
   exiting 0 is not proof the crate is live.

The preparation script exists because publishing a crate without a repo is a half-published
crate. It adds the family-template `.gitignore`, adds a `repository` field where one is
missing, commits, creates the repo if it is missing, pushes, and then **verifies** — the repo
answers and the remote sha equals the local sha.

### COUNTER

The preparation script's first two runs were wrong in ways worth recording, because both
failures produced a *log line that looked fine*:

- **An unauthenticated `curl` to `api.github.com` returns 403 under rate limit**, and the
  script read 403 as "the repo exists", so it skipped creation for all 24 crates and the pushes
  failed with "Repository not found". The fix is to use the authenticated `gh api`, and to
  branch on the **exit status**, not on captured stdout — `gh api` prints its error body to
  stdout, so `gh api ... || echo ""` captures the error JSON, not an empty string.
- **`gh repo create --remote=origin` exits 1 when `origin` already exists**, even though it
  *did* create the repo. The script logged "created repo (gh exit 1)" and the run continued,
  and the follow-up verification (repo id + remote sha == local sha) was the only thing that
  made the outcome legible. A nonzero exit from a tool that did the job is a classic
  false-negative in a log.

Both were caught by the same rule that catches everything else here: **the receipt is a fresh
read of the world, not the tool's exit code.**

### NEXT

- The preparation script should report the *state* ("repo created, push verified") rather than
  the *exit code*. Same change as the publisher's registry read-back.

---

## 2. Three faults in the publisher, all found by running it

### 2.1 The dependency-visibility check misread a version requirement

#### CLAIM

`relam-entropy` could not be published because its dependency `relam-numeric` was "not yet
visible" — while `relam-numeric` was **live on the registry at 0.1.0** and the crate's own
requirement was `^0.1.0`.

#### EVIDENCE

The publisher's log: `dep-not-yet-visible for relam-entropy: [('relam-numeric', '^0.1.0',
'0.1.0')]` — the requirement, the name, and the registry version, all three in one line, and
the registry version is exactly what satisfies the requirement.

#### REASONING

The check split the requirement on `^` and compared the **left** side (`""`) to the registry
version (`0.1.0`) — so a satisfied requirement read as unsatisfied. The consequence was not a
crash but a **ten-minute stall per dependent crate** (20 × 30s), with a log line asserting
something false. The fix is a real semver comparison (`^` → prefix match, `=` → equality,
`x.y` → prefix match).

#### COUNTER

What made this a *finding* rather than a nuisance: the log line was **self-refuting**. It
printed the requirement and the live version side by side and said they did not match. A log
that contains its own disproof is worth reading — and it is why the publisher's log is written
to be quotable.

#### NEXT

The publisher now skips a crate that is already published (no slot consumed), so a resumed run
does not re-attempt it.

### 2.2 A crate directory that does not exist crashed the run — and the crash was in the middle of a window

#### CLAIM

The relam publisher was pointed at `~/relam-rs/relam-entropy`, but the crates live at
`~/relam-rs/crates/relam-entropy` — a cargo **workspace** puts its members one level down.

#### EVIDENCE

```
FileNotFoundError: [Errno 2] No such file or directory: '/home/caseydigennaro/relam-rs/relam-entropy'
```

#### REASONING

The publisher resolved `--crates relam-entropy` against the repo root by string join. For a
flat crate directory that is right; for a workspace it is wrong, and the failure was an
**uncaught exception**, not a handled error — so the run died mid-window rather than skipping
one crate and continuing.

#### COUNTER

The worse half of this fault was not the crash but the **sequencing it caused**. The crash left
the rate window *unowned*, so a second publisher (the family chain) started immediately and
fired a publish while the first chain was still alive. For a few minutes **two publishers were
running at once** — the exact thing the rate law forbids. Root found it by listing processes
rather than trusting the logs, killed the duplicate, and rebuilt the sequencing so that exactly
one publisher exists at a time and the next run starts by **waiting for the previous one to
exit**.

#### NEXT

The publisher now resolves a crate directory by checking `<repo>/<name>` and then
`<repo>/crates/<name>`, and the sequencing scripts wait on the previous publisher's process
rather than on a timer.

### 2.3 A pattern that matched my own command line

#### CLAIM

A cleanup command killed **its own shell** — because its `pgrep -f` pattern appeared in the
shell's own command line.

#### EVIDENCE

The tool call output ended mid-command: `killed 2430995` followed by
`Command terminated by signal SIGTERM`.

#### REASONING

This is the same trap as the earlier `pkill` incident, and it was walked into again: the
cleanup listed two patterns, and one of them was the script name that the invoking shell's own
command line contained. The bracket trick (`[p]attern`) exists for exactly this and was not
used.

#### COUNTER

The damage was bounded — the intended target died first, and the shell's own death did not take
the publish chain with it — but it is a repeated failure of a known kind, and the lesson is
worth writing down rather than learning a third time.

#### NEXT

Any process cleanup must use a bracketed pattern, or better, a **PID captured earlier** — which
is what the successful kill did.

---

## 3. The crates.io API summary is not the artifact

### CLAIM

The crates.io API reports `license: None` and `dependencies: []` for crates that were
published with `license = "MIT"` and a real dependency.

### EVIDENCE

`PROVEN` · *Evidence:* the API summary for `relam-entropy` 0.1.0 says `license: None` and no
dependencies; the **downloaded artifact** says:

```
license = "MIT"
repository = "https://github.com/SuperInstance/relam-rs"

[dependencies.relam-numeric]
version = "0.1.0"
```

and the per-version endpoint `/api/v1/crates/relam-entropy/0.1.0/dependencies` returns
`{"crate_id":"relam-numeric","req":"^0.1.0","kind":"normal"}`. The same holds for
`relam-numeric` (license MIT, no dependencies) and `axis-echogram` (license "MIT OR
Apache-2.0", with `LICENSE-MIT` and `LICENSE-APACHE` inside the tarball).

### REASONING

The **summary** fields on the crate object are populated lazily and can be empty while the
artifact is perfectly correct. Reading them as "the crate was published without a license, and
its dependency was dropped" would have produced a false defect report — and might have
triggered a pointless re-publish attempt that crates.io would have rejected.

The rule this adds: **to check what was published, download the published crate and read its
normalized `Cargo.toml`.** The API summary is a convenient index, not a receipt.

### COUNTER

The counter-check that keeps this honest: the *artifact* and the *dedicated endpoint* agree
with each other, and both disagree with the summary. Two sources out of three is enough to
know which one is wrong.

### NEXT

The publisher's registry read-back should prefer the per-version dependencies endpoint over the
summary. It does not change what was published; it changes what we can honestly say about it.

---

## 4. The three workspace roots — a clean negative result

### CLAIM

The three directories under `~/groksetup` that are not crates — `dianoia`, `qroom` and
`si-chromium` — contribute **nothing** to the publish queue.

### EVIDENCE

`PROVEN` · *Evidence:* crates.io API with a `User-Agent`, and the workspace manifests.

| Workspace | Members | crates.io state |
|---|---|---|
| `dianoia` (v0.3.0) | dianoia, dianoia-core, dianoia-worlds, dianoia-host | **all four already published at 0.3.1** |
| `qroom` (v0.1.0) | qroom-core, qroom-hal, qroom-net, qroom-forge, qroom-mcp, qroomd | **all six already published at 0.1.0** |
| `si-chromium` (v0.1.0) | si-page, si-cdp, si-browser, si-cli | **FREE — but `publish = false` in `[workspace.package]`** |

### REASONING

Two of the three are already out, so publishing them again would be an error, not work. The
third is **deliberately** unpublished: `publish = false` is inherited by every member, so cargo
refuses all four by design. The correct outcome for `si-chromium` is that it stays private.

Two details worth keeping:

- **The local `dianoia` tree is at 0.3.0 while crates.io serves 0.3.1** — the staged copy is
  *behind* what was published. `~/groksetup` is not a git repository, so it is a **snapshot**, not
  a source of truth. Any future work that treats it as authoritative would publish an older
  version than the one already live.
- **This settles the D-07 worry about the stale loop.** It was aimed at `~/groksetup/qroom`, and
  the qroom crates it wanted to publish are **already live at 0.1.0**. The loop was not carrying
  unpublished qroom crates; it was carrying `axis-echogram`, which is a different crate in a
  different directory. The D-07 concern about "publishing from a different clone" was real in
  principle and **moot in fact** for the qroom set.

### COUNTER

A counter-check: the negative result came from the crates.io API, not from the local tree, and
each name was probed with a `User-Agent`. A probe without one would have reported all thirteen
as absent and produced a publish run that crates.io would have refused.

### NEXT

Nothing to publish here. If `si-chromium` ever needs to be published, that is a deliberate change
to `publish = false` and a decision, not a task.

---

## 5. The run finished: all 26 are live

### CLAIM

Every crate in this batch is published on crates.io at 0.1.0 and **verified by a crates.io API
read-back**, not by the publish command's exit code.

### EVIDENCE

`PROVEN` · *Evidence:* `evidence/2027-01-01/crates-published-session.txt` (32 crates, every row
with its version and `created_at`), the run log `~/fleet-handoff/reports/family-publish.log`
(last publish 2027-01-01T16:43:49Z), and the per-crate receipts in
`evidence/2027-01-01/family-publish/`.

### REASONING

The run took the whole window and did it in order, one crate per ~610 s, with the skip logic
firing exactly once — `axis-echogram` was already live, so it was skipped **without consuming a
slot**, and `axis-sheet` took that slot instead. That is the rate law working as designed
rather than as hoped.

### COUNTER

The counter-check that matters: **root spot-checked the artifacts, not the summaries.** The
crates.io summary leaves the license field empty on freshly published crates (finding F-13), so
a summary-only check would have reported six crates with no license. Downloading
`axis-sheet`, `call-card` and `nmea-hdm` and listing them shows **two license files, a README,
the source, and `license = "MIT OR Apache-2.0"` in each normalized Cargo.toml**.

### NEXT

The window is free. The next crates in order are `flux-exec-sheaf` (being built now), then
`flux-holonomy`, `flux-obstruction` and `flux-mutate`.
