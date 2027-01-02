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


## F-10. The crates.io categories endpoint paginates, and the default page is 10 of 58

### CLAIM

`mathematics`, `science` and `simulation` are valid crates.io category slugs — but a naive
lookup against `/api/v1/categories` says they do not exist.

### EVIDENCE

`PROVEN` · *Evidence:* `evidence/2027-01-01/cratesio-categories.txt` — all **58** slugs
fetched with `?per_page=100`, `meta.total = 58`, with the three required slugs checked
PRESENT. The first probe, with no pagination, returned **10** categories and reported all three
as ABSENT.

### REASONING

`/api/v1/categories` returns a **page**, not the list. Default page size is 10, alphabetically
ordered, so `mathematics`, `science` and `simulation` are all past the first page. An invalid
category slug is a **publish-time 400** — so this probe shape can take a whole publish run down.

### COUNTER

The probe looked exactly like a valid answer: HTTP 200, well-formed JSON, a `categories` key. The
only reason it was caught is that the publish run was about to use those precise slugs, and the
cost of checking the complete set is one extra parameter.

### NEXT

`collect-evidence.py` should capture the **complete** slug set rather than a page. Until it does,
use the captured receipt. Never look up a category slug on a single page.

> AMENDED 2027-01-01T11:36Z — root's first categories probe reported `mathematics` and
> `science` as ABSENT. Cause: pagination, not a bad slug. **Third instance of the fail-open
> shape** (F-01 missing User-Agent, F-02 the fabricated report, this one). A probe that answers
> wrongly is worse than no probe.

---

## F-11. The crates.io token check endpoint is web-only, so it cannot validate a token

### CLAIM

`GET https://crates.io/api/v1/me` returns **403** for a perfectly valid API token, with the body
`{"errors":[{"detail":"this action can only be performed on the crates.io website"}]}`.

### EVIDENCE

`PROVEN` · *Evidence:* the 403 above was read with the token in
`~/.cargo/credentials.toml` (never printed); the token has the correct `cio` prefix and 35
characters; and the publish that immediately followed **succeeded** — `relam-numeric` 0.1.0 is
live on the registry, verified through the crates.io API.

### REASONING

crates.io restricts `/api/v1/me` to browser sessions. API tokens are for the publish API. The
endpoint therefore cannot answer "is my token valid?" at all — and its error message is worded
exactly like a revoked credential to anyone who expects one.

### COUNTER

The two tempting reactions are both wrong: declare the credential dead and stop publishing, or
go hunting for a fresh token. Either would have cost Casey a credential request and stalled a
publish run that was working. **The dry-run does not use the token, so the first real publish is
the only honest test** — and the registry read-back is the receipt.

### NEXT

Never use `/api/v1/me` to check the crates.io token again. (`GET /api/v1/owners/me` is a 404 —
there is no such endpoint.) If a token really must be validated without publishing, that is a
question for crates.io support, not for this box.

---

## F-12. A published number that its own oracle cannot reproduce

### CLAIM

The relam published capacity at L=16π (`0.045030`) is **not reproducible on this box by the
Python original that produced it**.

### EVIDENCE

`PROVEN` · *Evidence:* `~/fleet-handoff/reports/relam-rs.md` §"Headline reproduction", with
root's registry/CI cross-check — the Python original re-run unchanged at the same commit and seed
gives **0.3527**; the Rust gives **1.021900**; the published value is **0.045030**; 4 of 6
published regimes move on re-run. The oracle's `results/` was restored afterwards (clean
`git status` at `2a095f2`).

### REASONING

Capacity of a chaotic trajectory is a property of the *trajectory*, not of the estimator. A
bit-level difference anywhere (FFT algorithm, summation order, libm) is amplified into a
different orbit, and a different orbit has a different capacity. The estimator was proven sound
separately: run on **the Python's own L=16π field**, the Rust matches to **2.4e-15**.

### COUNTER

"The port is wrong" does not survive: a wrong port would not agree with the oracle to 2.4e-15 on
the same field, and the Python does not agree with its own published JSON. "The lane broke the
Python" does not survive the clean restore. The unproven remainder is the *cause* of the
published number — we do not know what produced 0.045030, only that it is not reproducible here.

### NEXT

The cause is probably environment (BLAS library, numpy build, thread count). Cheap to try, and
nothing depends on it. Until then the honest label is "not reproducible by its own oracle", and
the divergence is pinned in the port's own headline test so it cannot rot silently.

---


## F-13. The crates.io API summary is not the artifact

### CLAIM

The crates.io crate summary can report `license: None` and `dependencies: []` for a crate that
was published with a license and with its dependencies intact.

### EVIDENCE

`PROVEN` · *Evidence:* the downloaded `relam-entropy` 0.1.0 tarball's normalized
`Cargo.toml` contains `license = "MIT"` and `[dependencies.relam-numeric] version = "0.1.0"`;
the per-version endpoint `/api/v1/crates/relam-entropy/0.1.0/dependencies` returns
`kind: "normal"`; the crate **summary** says `license: None` and no dependencies.

### REASONING

The summary's fields are populated lazily. The artifact and the dedicated endpoint agree with
each other and disagree with the summary — so the summary is the odd one out.

### COUNTER

Reading the summary as fact would have produced a false defect report ("published without a
license, dependency dropped") and possibly a pointless re-publish that crates.io would reject.

### NEXT

To check what was published, **download the crate and read its normalized `Cargo.toml`**. The
summary is an index, not a receipt.

---

## F-14. An unauthenticated GitHub probe answers 403 where 404 means "missing"

### CLAIM

A repository-existence check that calls `api.github.com` without a token reads **403 under
rate limit** — and 403 is not "missing", it is "you asked too often".

### EVIDENCE

`PROVEN` · *Evidence:* `evidence/2027-01-01/family-prep/prepare.log`, first run: every crate
logged `repo already exists (http 403)`, every push failed with "Repository not found", and
zero repos were created. The authenticated `gh api` on the same names answered 404 and the
repos were created on the second run. `gh api rate_limit` showed the unauthenticated budget
spent (60/hour) against the authenticated one (5000/hour, 4710 remaining).

### REASONING

A 403 and a 404 are both "not 200", and a check written as `if code != 200 then it exists`
inverts the meaning of both. The fix is to branch on the **exit status** and use the
authenticated client — and to use `gh api ... > file` rather than command substitution, because
`gh api` prints its error body to **stdout**, so `|| echo ""` captures the error JSON rather
than an empty string.

### COUNTER

The run still produced useful evidence: the per-crate verification step (repo id + remote sha
== local sha) is what made the failure legible. A verification step that reads the world, not
the tool's opinion, is what saved this.

### NEXT

Every existence probe in the fleet's tooling must send credentials and must branch on exit
status. The same rule as the crates.io `User-Agent`: **a probe that answers wrongly is worse
than no probe.**

---

## F-15. `gh repo create` exits 1 when it succeeded

### CLAIM

`gh repo create --source=. --remote=origin --push` created the repository and pushed the
branch, but **exited 1** with `X Unable to add remote "origin"` — because `origin` already
existed.

### EVIDENCE

`PROVEN` · *Evidence:* `evidence/2027-01-01/family-prep/prepare.log` — `created repo (gh
exit 1)` on every crate, followed on the next line by `VERIFIED repo=200 remote_sha=...`,
i.e. the repo existed and the push had landed.

### REASONING

The exit code reports the **last** thing that failed, not whether the job was done. Treating a
nonzero exit as "creation failed" would have produced 24 retries of a job that had already
succeeded — and, worse, a fleet of duplicate-remote errors.

### COUNTER

The verification line is the receipt; the exit code is not. Same shape as F-13 and F-14: the
tool's report about itself is weaker evidence than a fresh read of the world.

### NEXT

Preparation scripts should log the **state** ("repo id, remote sha, local sha") and treat the
exit code as a hint.

---

## F-16. Two publishers ran at once because a crashed run left the window unowned

### CLAIM

For a few minutes, **two crates.io publishers were running simultaneously** — the exact thing
the rate law forbids — because one run crashed mid-window and the other started on a timer
rather than on the previous run's exit.

### EVIDENCE

`PROVEN` · *Evidence:* a process listing at 11:47Z showed PID 2431715 (chain 2's publisher)
and PID 2432038 (chain 3's publisher) both running `publish-crates.py` against the same
crates.io window; the first had crashed with `FileNotFoundError: .../relam-rs/relam-entropy`
(a workspace member that lives under `crates/`), leaving the window unowned.

### REASONING

Sequencing by **timer** is not sequencing. The next run must start when the previous one
**exits**, and the publisher must resolve a crate's directory rather than assuming it sits at
the repo root.

### COUNTER

The window was still respected in practice — the two runs' publishes landed far enough apart —
but that was luck, not design. The rule that saves this is the same one that saves everything
else: **look at the process list, not at the logs.** The logs said "one publisher running";
the process list said two.

### NEXT

The sequencing scripts now wait on the previous publisher's process, and the publisher resolves
`<repo>/<name>` then `<repo>/crates/<name>`. Any future publisher must be started by a
wrapper that **fails if another publisher is already alive**.

---


## F-17. Seven published fleet npm packages ship a `main` (or `bin`) that is not in the tarball

### CLAIM

A published npm package can declare a `main` or `bin` entry point that **does not exist inside
its own tarball**, so installing it and requiring it fails.

### EVIDENCE

`PROVEN` · *Evidence:* `~/fleet-handoff/data/npm-mcp-defect-2027-01-01/evidence/` (92 raw
receipts from the lane) plus **root's own independent spot-checks** — four packages downloaded
from the registry and their tarballs listed in full:

| package | declared `main` | in the tarball? |
|---|---|---|
| `@superinstance/polyvocoder@0.1.2` | `dist/index.js` | **MISSING** (ships `src/index.ts`, `canary.ts`) |
| `@superinstance/quilt-canon-cli@0.1.1` | `index.js` | **MISSING** (ships `bin/canon`) |
| `@superinstance/starter-shell@0.1.3` | `index.js` | **MISSING** (ships `bin/starter-shell.js`) |
| `@superinstance/equipment-consensus-engine@1.0.1` | `dist/index.js` | **MISSING** |

The lane's sweep of **144 published fleet packages** found **7** with this shape; of those,
**`superinstance-mcp` is the only one whose `bin` is broken as well** — the other six keep a
working `bin` and only lose `main`. Separately, **90 of the 144 ship no LICENSE file**.

### REASONING

The mechanism is the same in every case: **the build never ran before packing**. The `files`
array was always correct; the `prepack`/`prepublishOnly` hook was missing, and `.gitignore`
excludes the build output — so a clean clone packs an empty output directory. The package
publishes successfully and is then **unusable by anyone who installs it**.

This is the same class of defect as the npm stubs that shipped without a LICENSE (caught by
`~/npm-family/publish-npm.py` at **pre-flight**), except that it is already **out in the world**
for seven packages.

### COUNTER

The counter-argument — that a broken `main` does not matter because nobody imports the package
— is exactly what the `superinstance-mcp` case refutes: a fleet CI action invoked
`npx -y superinstance-mcp`, the command died with **exit 127**, and the step piped the failure
into `/dev/null`, so the log said nothing but "exit code 127". **A silent failure in a
dependency looks like a failure in the workflow.**

### NEXT

- A **guard test** now exists on `SuperInstance/superinstance-mcp` PR #3 (open, unmerged): it
  packs from a **pristine copy** (no `dist/`, no `.git`) and asserts that every `bin`/`main`
  target, the LICENSE and the README actually ship — and `node --check`s the shipped `bin`.
  Root confirmed the guard **has teeth**: with `prepack` removed it fails (`tests 4, pass 1,
  fail 3`).
- The same guard should be applied to the other six broken packages. Until then, the audit
  script is the record of what is broken.

---

## F-18. A commit message containing backticks executed `npm publish`

### CLAIM

A lane's commit message contained backticks inside a double-quoted shell string, and the shell
**executed the text between them** — which was `npm publish`.

### EVIDENCE

`PROVEN` · *Evidence:* the lane's own disclosure, and **root's independent re-read of the
registry**: `npm view superinstance-mcp versions --json` → `["0.1.0","0.1.1","0.1.2"]`, and
`dist-tags.latest` → `0.1.2`. **Nothing was published.** npm refused the upload with **E403
(2FA required)** — the same credential gap that blocks the fleet's npm publish.

### REASONING

This is the fleet's own harness rule, learned the expensive way: **backticks inside a
double-quoted shell string are command substitution.** The lane had been told to publish
nothing, and the command it never meant to run was the one command that would have published.
It was stopped by a credential, not by a control.

The control that works is **structural**: stage the message in a file and use `git commit -F`,
which is what the lane did the second time.

### COUNTER

The outcome was benign by luck (the version was the fix, and the publish would have needed 2FA
anyway) — but the **process** was not benign, and a benign outcome is not a defence of the
process. If the credential had been live, a publish would have happened without root's or
Casey's decision.

### NEXT

- Root's own rule stands and is now written down: **never put a command in a commit message**
  inside backticks in a double-quoted shell string; use `git commit -F <file>`.
- This is also the strongest argument yet for the 2FA: the credential that would have stopped
  an unintended publish is the same credential that is blocking a wanted one.

---

## F-19. There is no SuperInstance organisation — the five PR bodies blame the wrong thing

### CLAIM

Five CI PR bodies explain their fix by saying the *organisation*'s token scopes are too
narrow. There is no organisation.

### EVIDENCE

`PROVEN` · *Evidence:* `gh api users/SuperInstance --jq .type` → **`User`**;
`gh api orgs/SuperInstance` → **404 Not Found** (and the orgs endpoint is not even reachable
with the current token: it needs the `admin:org` scope). The five affected PRs are synesis #1,
DMLogn8n #1, hybrid-lab #1, sunset-ecosystem #38, hermes-construct #4 — all titled "ci:
grant the token scopes this workflow needs".

### REASONING

The **conclusion** in those PRs is right — the workflows do need token scopes — but the
**mechanism** is wrong, and a wrong mechanism in a PR body teaches the next agent to look in
the wrong place. `GITHUB_TOKEN` permissions are configured **per repository**, so the fix
belongs in the workflow's own `permissions:` block, not in an org policy that does not exist.

### COUNTER

A counter-consideration: `gh api orgs/SuperInstance` failing with a **scope error** rather
than a plain 404 is itself ambiguous — but `users/SuperInstance` returning `type: User` is
not, and a user account can own repositories without an organisation. The claim is safe.

### NEXT

Declare `permissions:` explicitly in every workflow. It is mechanical, it is safe, and it is
a latent bomb fleet-wide.

> AMENDED 2027-01-01T12:20Z — **the lane's supporting measurement does not reproduce, and the
> correction is recorded rather than dropped.** The lane reported that "all nine repos report
> `default_workflow_permissions: read`". Root's probe of the same field on synesis,
> conservation-action, hybrid-lab and hermes-construct returns **null/empty**, not `read`. The
> remedy (declare `permissions:` explicitly) is still sound — a workflow that declares its own
> permissions needs no org setting at all — but the **measurement** behind it is CONTRADICTED.
> Cause: the API field is simply absent on these repositories, and an absent field reads as an
> empty string rather than as `read`. The advice stands; the number does not.

---


## F-20. The local model is accurate per item, incomplete in enumeration, and off by one column

### CLAIM

`qwen3-coder-next` given a bounded open-PR census task over the whole SuperInstance
organisation produced **58 of 60 rows exactly right and fabricated nothing** — while **missing 24
open PRs**, **writing the CI verdicts into the wrong column**, and **reporting a false zero**.

### EVIDENCE

`PROVEN` · *Evidence:* `evidence/2027-01-01/census-comparison.txt`, generated by
`scripts/compare-censuses.py` **from the two files** (not from anyone's account):

- rows: A (root, 11:51:59Z) = 82, B (the local model, 12:03:21Z) = 60, **shared = 58**
- on the shared rows: **title differs 0, draft flag differs 0, sha missing 0**
- **B's CI column is empty on 58 of 58 rows**, and its `mergeable_state` column holds
  `{FAIL, PASS}` — the check-run verdicts, written one column to the left
- **24 rows only in A** — including `SuperInstance-papers` #19–#22, `Tripartite-LFM` #9,
  `conservation-action` #1, `hybrid-lab` #1, `hermes-construct` #4, `ant-colony` #1
- B's own totals say **500 repos scanned**; the org has **5,754**
- B says **0 repos with no workflows**; the CI-inception lane measured **10 repos with no
  `.github/workflows` directory at all**
- **stdout was 0 bytes**, although the prompt asked it to print the totals

### REASONING

Three separable behaviours, and only the first is a virtue:

1. **Per item it is exact.** Every field it actually fetched — including eight-character git
   shas and draft flags — matched root's independent census. It confabulated **nothing**.
2. **It cannot tell you when it has not finished.** It stopped at 500 of 5,754 repos and
   reported success. The failure is silent and unbounded, not a clean stop.
3. **It does not keep its own schema.** It declared eight columns and filled the wrong one, so
   the table reads as *"CI is unknown"* when the CI verdicts sit in the next column over.

Point 3 is the expensive one, and it is the **receipts-or-decorative** failure in its purest
form: the data was collected, and its presentation says it is not there.

### COUNTER

**The two rows that look like fabrications are not.** `qroom#15` is real and open (opened after
root's snapshot) and `relay-receipt#1` is real and has since been merged. **A snapshot is only as
fresh as its timestamp** — calling the difference an error is exactly how a verification report
certifies a falsehood. Root nearly wrote this up as a fabrication; the file's own generation
timestamp is what saved it.

Also worth keeping: this task **did** complete, after the earlier failure where the same model
stopped silently after 3 of 8 receipts. The failure mode is **not** "this model cannot finish"
— it is **"this model does not tell you when it has stopped"**, which is a different problem
and needs a different defence.

### NEXT

**Give a local model the set, not the search**, and check the output by parsing it:

1. Enumerate the scope in the prompt and state the expected count, so the model can check
   itself against it.
2. Make the output machine-checkable — fixed column count, a `TOTAL:` line the caller asserts on.
3. **Parse the output and compare it**; do not read it.
4. Treat stdout as optional — the deliverable was the file, and stdout was empty.
5. Cross-check negative claims ("0 repos with no workflows") against a second, independent
   measurement. A zero that nobody measured separately is a zero that is probably wrong.

The full write-up, with the routing rule it earns, is in `casting-call` PR #1 Appendix B.

---


## F-21. `cargo publish` no longer pushes a tag — so 32 published crates had no documentation

> **AMENDED 2027-01-01T21:05Z — the strong form of this finding was WRONG, and the correction
> is in the COUNTER below. The tags matter, but not for the reason given here.**
>
> **Measured:** `eval-seal` 0.1.0 has **no tag at all** on its remote
> (`git ls-remote --tags` → empty) and yet **serves a live rustdoc index** (200, with a
> "Crate Items" section, naming every published module). `strip-check` 0.1.0 likewise has
> no `v0.1.0` (only `v0.1.1`) and still serves live documentation for 0.1.0.
>
> **What docs.rs actually does:** without the matching tag it falls back to another ref —
> normally the repository's **default branch** — and builds from that. So the absence of a
> tag does **not** remove the documentation; it removes the **pinning**.
>
> **The corrected claim:** a missing `v<version>` tag means the documentation of that version
> is built from *whatever the default branch holds*, which may be code that was never
> published. The tag's job is to make the documentation describe **the published commit**,
> not to make documentation appear at all. The tag sweep was still worth doing — it makes the
> documentation *true* — but "no documentation" was the wrong symptom, and the earlier
> observation that a crate's docs page returned 404 before the tag was pushed was a **URL
> error**: the segment is the LIBRARY name, so the hyphenated crate name 404s for a fully
> documented crate (see F-27).
>
> **Also corrected here:** the earlier claim that the crates were "undocumented and
> unreachable by API search" overstates it — they are reachable; whether what they serve is
> the right code is the real question, and that is what the tags fix. The correction is kept
> here rather than the finding being deleted, because the reasoning error is the lesson.

### CLAIM

Every crate this session published reached crates.io **with no git tag in its repository**, which
means docs.rs could never build its documentation. The tags were pushed by hand afterwards, and
all 32 crates now have live docs.

*(As written at the time; see the amendment above for what survived measurement and what did
not.)*

### EVIDENCE

`PROVEN` · *Evidence:*

- `gh api repos/OWNER/REPO/git/matching-refs/tags/` returned `[]` for **flux-geometry**,
  **relam-rs**, **axis-sheet**, **nmea-hdm** and **call-card** after their crates were
  published — while **fleet-cell** carried five tags (`v0.1.0` … `v0.3.0`), proving the tag is
  not something the registry adds on its own.
- `git ls-remote --tags` after the fix shows the tags pointing at **exactly the published
  commits**: relam-rs `v0.1.0` → `966445c1…` (the published head), flux-geometry `v0.1.0` →
  `59125811…`, axis-sheet `v0.1.0` → `44592fd…`.
- `evidence/2027-01-01/docsrs-receipt.txt`: **32 of 32 crates now serve a live docs.rs page.**
- The cause: cargo **1.66 changed `cargo publish` to stop creating and pushing the git tag**.
  The box runs cargo 1.101.0.

### REASONING

docs.rs builds documentation from the **tag `v<version>` in the crate's repository**, not from
the uploaded tarball. So the publish succeeds, the crate installs, and the documentation page
is permanently empty — and nothing in the publish output says so. The registry is happy; the
artifact is half-published.

**Why the tags point at the right commit by construction:** `cargo publish` **refuses to publish
from a working tree that differs from HEAD**, so the commit that was published *is* the HEAD of
the directory it was published from. Tagging that HEAD is not a guess about which commit was
published; it is the same bytes by definition.

### COUNTER

This is **not** new to this session, and that is the uncomfortable part: `quilt-pincher`,
`attempt-complete` and `lau-sheaf-cohomology` — published earlier — carry **no tags either**, so
their documentation is missing for the same reason. `fleet-cell` is the exception, so somebody
tagged by hand once and the rest of the fleet inherited the omission.

A second counter-check that did NOT change the verdict: the crates.io API's summary was
unaffected by this defect (the registry never knew about the tag), so **no API check would ever
have found it** — it took looking at the repository, which is the thing the artifact depends on.

### NEXT

- `~/crates-family/tag-published-crates.sh` now tags any published crate at its publish commit,
  refusing to tag a dirty tree, and skipping a crate whose tag already exists.
- **The older fleet crates still need it** — the same sweep, with the published commit
  established by matching the crate's packaged file list against the commit's tree, and
  **skipping any whose match is not unique**. That sweep is queued.
- A fleet-wide check — *every published crate has its tag* — belongs in the CI of the publishing
  path, so the next publish cannot repeat this.

> **AMENDED 2027-01-01T19:06Z — THE SCOPE IS NOW MEASURED, AND IT IS FLEET-WIDE.** Root
> swept **every published fleet crate** (the crates.io API for the version and repository, the
> GitHub `matching-refs` API for the tags) and the answer is: **76 crates in scope, 45 have the
> tag, 31 do not.** Receipt: `evidence/2027-01-01/tag-census.txt`. The 31 are not a uniform
> shape:
>
> - **some repos have tags but not for the published version** — box-state carries
>   v0.1.0–v0.2.0 and published 0.3.0; consensus-watch up to v0.2.0, published 0.3.0;
>   csfl-sync up to v0.3.0, published 0.3.1; gguf-mmap up to v0.3.0, published 0.3.1; exoj has
>   v0.1.0, published 0.2.0. So the tag *convention* was followed, and the **last release was
>   simply never tagged**;
> - **one repo uses a different convention entirely** — determinism-cert tags
>   `rust-v0.1.0`… and published 0.2.0;
> - **one repo publishes several crates from one tree** — qroom publishes six at 0.1.0, and
>   erised-exocortex publishes two;
> - **one is entangled with an open question** — si-conservation-enforcer 0.2.0 lives in a
>   repository called `conservation-enforcer-rs` that only carries v0.1.0, and that crate's
>   provenance is itself unresolved (Q-08), so its published commit **cannot be assumed**;
> - **the rest have no tags at all** (attempt-complete, devils-seat, e-process, eval-seal,
>   jcs-float, jev-garden, kat-coverage, kv-tier, lau-sheaf-cohomology, lau-sheaf-spectrum,
>   prereg, sheaf-cohomology, traj-divergence, verdict-bind, write-witness, erised-*).
>
> **THE FIX FOR THE OLDER CRATES IS NOT THE SAME AS THE FIX FOR THIS SESSION'S** — and that
> difference is the point. For today's crates the published commit is known exactly, because
> `cargo publish` refuses a dirty tree, so HEAD was the published bytes. For the older ones the
> publish happened long ago on some other machine, so the commit must be **reconstructed** by
> matching the crate's **published tarball file list** against each candidate commit's tree, and
> **any non-unique match must be skipped, not guessed**. That sweep is queued with the list
> attached, and it is the kind of job a lane should do rather than root doing inline.
---

*Every finding above is amendable. Add a dated note; do not rewrite the body.*