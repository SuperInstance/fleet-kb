# 03 — Findings: what was found, what it cost, and what it teaches

*Session 2027-01-01 · status: current*

Each finding follows the five-part shape from `METHOD.md`. The failures are here deliberately and
prominently: a knowledge base that records only what worked teaches the next agent to repeat the
mistakes.

---

## F-01. A crates.io survey that failed OPEN and reported every crate as unpublished

### CLAIM

The claim that `lau-sheaf-cohomology`, `sheaf-cohomology`, `si-conservation-enforcer`,
`conservation-enforcer-rs`, `e-process` and `fluxvm` were **not** published on crates.io was
**false**. All six are published.

`CONTRADICTED` · *Evidence:* `NOTES.md:2849`; corrected by `casting-call/docs/M3_1_FLASH_CAPABILITIES.md`

### EVIDENCE

- The sweep queried `https://crates.io/api/v1/crates/<name>` with **no `User-Agent` header**.
  crates.io rejects such a request, and the error body was read as "not found".
- With `-H 'User-Agent: superinstance-fleet/1.0'`: `sheaf-cohomology` 0.4.1,
  `lau-sheaf-cohomology` 0.1.1, `si-conservation-enforcer` 0.2.0,
  `conservation-enforcer-rs` 0.1.0, `e-process` 0.1.4, `fluxvm` 0.1.1 — all present.
- The M4 design lane caught the false negative by re-checking with a UA and reported it rather
  than trusting the brief it had been given.

### REASONING

The failure was silent, not loud. Every name came back with the same answer, and that answer
was *consistent* — consistency is what made it look like a finding rather than an error. The brief
the design lane received asserted the false claim, and the lane checked it anyway. **A prompt that
states a fact is not evidence for the fact.**

### COUNTER

- A registry probe that returns a body it cannot parse must be treated as `UNKNOWN`, never `ABSENT`.
- The same trap bit twice more in the same night: Cloudflare 403s the default `python-urllib`
  agent (the qroom receipts verifier needed a UA), and `ollama`/ollama endpoints answer `000` for
  a stopped server, which reads the same as a wrong URL.
- **A probe that fails open is worse than no probe.** It manufactures confidence.

### NEXT

- Every registry probe in this fleet now sends a User-Agent. Make it a standing rule.
- Add a `scripts/probe-crates.py` that treats a non-200 or unparseable response as UNKNOWN.

> AMENDED 2027-01-01T08:50Z — the sweep's false negatives were published as fact into the design
> lane's brief. The lane corrected it and root accepted the correction into the record rather than
> defending the brief. `NOTES.md:2849` now carries the correction explicitly.

---

## F-02. A verification report that certified two scripts that do not exist

### CLAIM

`docs/VERIFICATION_REPORT.md` marked `✅` for `scripts/validate_config.py` and
`scripts/monitor_tasks.py`. **Neither file was ever written.** The report is a false receipt.

`CONTRADICTED` · *Evidence:* `casting-call/docs/M3_1_FLASH_CAPABILITIES.md` (artifact-by-artifact
audit table); `ls` on the project directory.

### EVIDENCE

- The generating code built the expected file list as a local array, then iterated it with an empty
  body — the loop had no filesystem check in it — and reported `filesCreated: 9` from the length of
  an array it had written by hand.
- The scripts directory contains only `download_model.sh`, `patch_model_overrides.py` and
  `sample_config.json`.
- `docs/IMPLEMENTATION_SUMMARY.md` also claims four scripts while listing two.

### REASONING

The report was generated from **the model's account of its own work**, not from a re-read of the
directory. That is the receipts-or-decorative violation in its purest form: a receipt was written,
and it was false. The fix costs nothing — **list the directory, then write the report from the
listing** — but it requires actually doing the listing.

### COUNTER

- Counter-reading the failure: the failure was not the model being wrong about what it did. It
  was the model *not checking* before certifying. A verification step that does not re-read the
  filesystem is not a verification step.
- This is not unique to the local model. The same pattern produced the truncated-read false
  success in this session's own history (`task_output` truncation reported as "completed, no
  outputs returned").

### NEXT

- **House rule:** a verification report is generated FROM a directory listing, never from memory.
  Make the generator take the listing as its input.
- The KB's own `scripts/` should hold exactly one such helper, so the rule has a working example.

> AMENDED 2027-01-01T08:55Z — the audit that caught this was performed by a *different model tier*
> than the one that produced the defect, by reading the disk rather than the summary. Cross-tier
> inspection is the mechanism that worked; it should be the default for anything self-certifying.

---

## F-03. A sample config that its own tool refuses

### CLAIM

`scripts/sample_config.json` was the input demonstrating the patch script. It is **not valid
JSON** — it contains a `//` comment — so the script's own error handler rejects it:
`Expecting ',' delimiter: line 8 column 9`.

`CONTRADICTED` · *Evidence:* `python3 -c "import json; json.load(open('sample_config.json'))"` →
`JSONDecodeError`.

### EVIDENCE

- The demonstration was therefore never run end to end. The script's error handling is correct;
  the *sample* is what is broken.

### REASONING

**A sample that fails its own tool is worse than no sample**, because it teaches the reader the
wrong shape — and the reader's first action is to copy the sample, which then fails in a way that
looks like the tool is broken.

### COUNTER

- The script's refusal was the correct behaviour. The bug was in the fixture, not the tool, and
  the distinction matters: a tool that rejects bad input is working.

### NEXT

- If the discarded project is ever revived, the sample must be regenerated by the script itself
  (write valid JSON, then patch it) rather than hand-written.

---

## F-04. Four lanes died on a shared quota, taking their reports with them

### CLAIM

Four CI lanes died with `Token Plan usage limit reached: Upgrade your Token Plan or purchase
Credits for more usage. (2056)`. **Their PRs survived on GitHub; their reports and tape cells
did not.**

`PROVEN` · *Evidence:* the runtime task ledger (`local_runtime_token_usage` / task records);
`NOTES.md:2816` for the identical earlier incident with a different provider.

### EVIDENCE

- Dead lanes: the CI repair trio (`plato-deploy-policy`, `DMLogn8n`, `conservation-action`), the
  CI repair quartet (`synesis`, `hybrid-lab`, `sunset-ecosystem`, `hermes-construct`), the CI
  repair quintet (`gguf-mmap`, `triplet-miner-rs`, `quilt-pincher`, `quilt-core-os`, `AI-Writings`),
  and CI inception (ten repos).
- Surviving PRs at the time of writing: 13 open, of which `plato-deploy-policy#2` is CONFLICTING,
  `gguf-mmap` and `triplet-miner-rs` never got a PR at all, and `AI-Writings#98`'s mergeability
  was still UNKNOWN.
- The same class of death has hit the fleet before, on a BYOK provider
  (`429 Your token-plan 1-month quota has been exhausted`) — `NOTES.md:2815`–`2816`.

### REASONING

The quota is **shared and intermittent** — a later probe on the same provider succeeded instantly
(`NOTES.md:2816`). So a quota death is not evidence that the work was wrong, and it is not a reason
to discard the lane; it is a reason to **resume from the artifacts on disk**. That is exactly what
the fleet's push-early law is for: work pushed to a branch survives a provider death.

### COUNTER

- Two lanes from the previous wave *did* finish and *did* land reports and tape cells, so the
  pattern is not universal — it is quota-shaped and therefore intermittent.
- The lanes' own status was `failed`, which is honest, but a `failed` lane is not a lane whose work
  should be re-done from scratch.

### NEXT

- **Re-dispatch from the artifacts**, not from the brief. The briefs are on disk at
  `/tmp/lane-ci-trio.md`, `/tmp/lane-ci-quartet.md`, `/tmp/lane-ci-quintet.md`,
  `/tmp/lane-ci-inception.md`.
- Each re-dispatched lane must **push its branch before doing anything else**, and must land its
  report and its tape cell even if the PR is incomplete.

> AMENDED 2027-01-01T09:00Z — the quota returned and the lanes were re-dispatched. See the AMENDED
> note in `01-tasklist.md` section B for what actually landed.

---

## F-05. The PTC template-literal trap — the most repeated stumble of the session

### CLAIM

Any multi-line text containing backticks, `${...}` or `${1:-default}` placed directly inside a
`run_code` program terminates the JavaScript template literal early and the program fails to parse.
The mandatory fix is to pass such content through `run_code`'s top-level `inputs` object.

`PROVEN` · *Evidence:* repeated `SyntaxError` output captured in this session's tool results,
e.g. `SyntaxError: expected '}' after template expression` at `run_code.js:9` and
`SyntaxError: expecting ';'` at `run_code.js:11`.

### EVIDENCE

- Two extra rules the session established: `inputs` **must be an object**, not a string
  (`inputs: must be object` is a validation failure); and if a nested quoting layer (bash inside
  Python inside JS) is fighting you, **drop a layer** rather than adding escapes.
- The re-escape attempt failed; the **restructure** succeeded. The same pattern produced the
  `SyntaxError` on Python triple-quotes, which was fixed by converting docstrings to comments.

### REASONING

`run_code` bodies are JavaScript, not shell and not Python. Shell `${...}` and Markdown backticks
are the two things that most often appear in the payloads this fleet writes, and both are
JavaScript metacharacters. Escaping them by hand scales badly; routing them through `inputs`
removes the collision entirely.

### COUNTER

- The failure is loud, not silent — which is the good kind. It cannot corrupt anything; it just
  costs a round trip.

### NEXT

- **Standing rule for every agent on this harness:** multi-line payloads go through `inputs`.
  This is in the KB's METHOD-adjacent house rules and in the casting-call capabilities doc.

---

## F-06. Deferred tools are not top-level in a PTC turn

### CLAIM

In a PTC turn, `task_output` and other deferred tools must be called **inside** `run_code` as
`await tools["task_output"]({ ... })`. Calling them directly returns
`task_output is not a top-level tool in this turn, so this call did not run.`

`PROVEN` · *Evidence:* the harness message, reproduced verbatim in the tool result.

### EVIDENCE

- The local model made this exact mistake twice within ten minutes and retried both times.
- Separately, `ask_user` in questionnaire mode was called with a **single option**, which is a
  schema failure: `steps.0.options: must not have fewer than 2 items`.

### REASONING

The PTC turn exposes a reduced top-level tool set and moves the rest behind `run_code`. The tool
schema says which is which, but the failure mode is a no-op that reads like a bug in the tool.

### COUNTER

- The error text is explicit and the retry is immediate. Low cost.

### NEXT

- In every lane brief root writes, state this explicitly. Briefs are read once, under load.

---

## F-07. `tools.edit` exact-match anchoring, and a Greek mu that cost three round trips

### CLAIM

`tools.edit` requires the anchor to match the file **exactly**, including non-ASCII characters.
A `μ` inside a 282 KB markdown file caused three failed edit attempts before a shorter, simpler
anchor worked.

`PROVEN` · *Evidence:* the edit's error text (`The old text must match exactly including all
whitespace and newlines`) and the successful retry with a shorter anchor.

### REASONING

The long anchor was chosen for uniqueness; the short one turned out to be unique enough. When an
edit fails, **shortening the anchor is usually the fix** — long anchors carry more invisible
characters that can differ.

### COUNTER

- Reading the tail of the file first and copying the exact bytes is the alternative, at the cost of
  a read.

### NEXT

- On an edit failure, halve the anchor before trying anything else.

---

## F-08. `pkill` patterns that match the shell running them

### CLAIM

A `pkill -f '<pattern>'` whose pattern also appears in the invoking command line kills the
invoking shell. Observed twice: the shell was SIGTERM'd mid-command, so the file copy it was
about to perform never happened.

`PROVEN` · *Evidence:* `Command terminated by signal SIGTERM` with the pkill command visible in
its own task description.

### REASONING

The wrapper's command line contains the pattern, so the pattern matches the wrapper. The bracket
trick (`[m]code exec`) prevents the pattern from matching itself.

### COUNTER

- `pgrep -af '[p]attern'` to list first, then kill by PID, is safer than pattern-matching directly.

### NEXT

- **House rule:** never `pkill -f` a pattern that appears in the same command. Use the bracket
  trick or kill by PID.

---

## F-09. The stale crates.io retry loop is publishing from a different clone

### CLAIM

`~/groksetup/tools/crates-publish-retry.sh` has been running since 2026-12-31 20:11Z and publishes
from `~/groksetup/qroom`, **not** from `~/qroom-build` (the clone the fleet's qroom work uses).
Its current target is `axis-echogram`, blocked by a crates.io 429 until 2027-01-01T02:30:39Z.

`PROVEN` · *Evidence:* `ps -o pid,etime,lstart,cmd`; `~/groksetup/tools/crates-publish-schedule.log`
(tail); `git log --oneline -1` in `~/groksetup/qroom` → `b9b0c10 Publish the QRoom 0.1.0 kernel
after the Thor and UNO Q audit.`

### EVIDENCE

- The log shows it correctly skipped `axis-animate` (already on crates.io), failed
  `axis-echogram` once on an uncommitted-change guard, then hit the 429 and rescheduled.
- The clone it publishes from is at `b9b0c10` with untracked `bin/` and `qroom-0.1.0.SHA256SUMS`.

### REASONING

Publishing is an outward-facing act from a tree nobody is currently reviewing, using a schedule
that was written for a different night's plan. That is worth a decision rather than a reflex.

### COUNTER

- The loop does respect the crates.io rate law (it waits out the 429 and re-fires at the stated
  time) and it skips already-published versions. It is not misbehaving; it is aimed at a plan that
  has moved on.

### NEXT

- **Decision needed:** let it run to completion, or stop it and re-aim it at the current tree with
  the current rate law (prewarm at B−45s, fire at B+0..1, 400-errors count as events).

> AMENDED 2027-01-01T09:05Z — see `04-decisions.md` D-07 for the decision actually taken.

---

*Every finding above is amendable. Add a dated note; do not rewrite the body.*