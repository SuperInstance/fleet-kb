# 01 — The tasklist: everything on the plate

*Session 2027-01-01 · status: current · this is the product*

Every line has a state and a next action. States:

- **DONE** — merged or published, and independently re-verified on disk.
- **IN FLIGHT** — work exists, a lane or a PR is live, and the next action is to finish it.
- **BLOCKED** — waiting on a decision or a credential that only Casey can supply.
- **QUEUED** — a brief exists and is ready; it needs a slot.
- **DESIGNED** — the thinking is done and written; the building is not started.

---

## A. qroom — the room kernel and its zoo

| Item | State | Next action |
|---|---|---|
| L1 — five sim profiles as pinned data | DONE | — (main `e6270dc`) |
| L2 — `web/qroom-chain.js` chain walker, 13 goldens | DONE | — (main `bcf909e`) |
| L3 — `web/sim/` page shell, spreadsheet + room | DONE | — (main `bfd56f3`) |
| L4 — seven visual tutorials T1–T7 | DONE | — (PR #10 merged, main `2af2d0d3`) |
| L5 — public Pages deploy + receipts | DONE | — (live at `https://qroom-zoo.pages.dev/`) |
| L6 — arduino-router bridge client | QUEUED | brief at `/tmp/lane-qroom-bridge.md`; needs a slot |
| LAN live tier on Thor (qroomd on 127.0.0.1) | QUEUED | `docs/qroomd.service` exists but is **not installed**; no daemon is running |
| CI action pins → v7 | DONE | — (PR #11 merged, main `aca8215b`) |

**L6 note — why it is not simply "build it":** the router socket `/var/run/arduino-router.sock`
**does not exist on this box** and `arduino-reset` is not installed. The assignment is therefore
the fake socket, the 254-byte cap, and the codec — not a compromise, the whole scope. Hardware
work is Casey-gated.

---

## B. CI repair lanes — four lanes died on a quota, with work on disk

All four lanes died with the same error: `Token Plan usage limit reached ... (2056)`. **A lane dying
is not a lane finishing.** Their PRs survived; their reports did not.

| Repo | PR | State | Next action |
|---|---|---|---|
| synesis | #1 | IN FLIGHT, MERGEABLE, red CI | finish the PR, land a report |
| quilt-k3s | #14 | IN FLIGHT, MERGEABLE | re-run the chaos job, land a report |
| quilt-pincher | #43 | IN FLIGHT, MERGEABLE, green | land a report; verify the dependabot-branch reasoning |
| quilt-core-os | #5 | IN FLIGHT, MERGEABLE, `build-snap` still red | decide: is it a code fix or a signing/toolchain blocker? |
| AI-Writings | #98 | IN FLIGHT, mergeability UNKNOWN | re-check; the generator may need a secret only Casey has |
| plato-deploy-policy | #2 | IN FLIGHT, **CONFLICTING** | rebase onto main, then finish |
| gguf-mmap | — | **no PR** | the lane died before opening one; the diagnosis is known (rustfmt drift) |
| triplet-miner-rs | — | **no PR** | the lane died before opening one; red since 2026-05-27, log 410-gone |

> **AMENDED 2027-01-01T09:45Z — the quota returned and all four lanes were RE-DISPATCHED,**
> resuming from the artifacts on disk rather than from the briefs:
> `bg_5a6c5931` (the quintet, with the diagnoses root already pulled from the job logs),
> `bg_5beee768` (CI inception — verify the five open PRs, build the five missing ones),
> `bg_972d4d43` (the trio and the quartet — including the CONFLICTING plato-deploy-policy#2
> and the synesis#1 token-permissions failure), and `bg_88baed8b` (**relam-rs**, the Rust port,
> fresh from its brief). Each lane was told to push its branch FIRST, then write the PR body,
> then the report, then the tape cell — the push-early law (D-06), because a quota death has
> already taken one set of reports with it.
>

---

## C. CI inception — ten repos that have never been gated

Root's fleet-wide sweep (all 201 repos, 983 workflow runs) found ten repos with **no
`.github/workflows` directory at all** — the contents API 404s, so their code has never been gated
by anything. The lane got through five before it died.

| Repo | State | Next action |
|---|---|---|
| fleet-cell | IN FLIGHT, PR #1 open, green | land a report; note this is the tool that verifies the tape |
| verdict-bind | IN FLIGHT, PR #1 open, green | land a report |
| kv-tier | IN FLIGHT, PR #1 open | land a report |
| attempt-complete | IN FLIGHT, PR #2 open | land a report |
| consensus-watch | IN FLIGHT, PR #1 open | land a report |
| devils-seat | **not started** | needs a slot |
| jcs-rb | **not started** | needs a slot (Ruby) |
| receipt-rail | **not started** | needs a slot (Ruby) |
| fleet-tape | **not started** | needs a slot (Ruby) |
| qroom-client-ruby | **not started** | needs a slot (Ruby) |

> **AMENDED 2027-01-01T10:15Z — SECTION C IS DONE: TEN OF TEN GATED, ALL GREEN, NOTHING
> MERGED.** The resumed lane `bg_5beee768` closed it. All ten now carry a CI workflow and a green
> run: fleet-cell #1, verdict-bind #1, kv-tier #1, attempt-complete #2, consensus-watch #1,
> devils-seat #1, fleet-tape #1, receipt-rail #1, jcs-rb #1, qroom-client-ruby #1 — **all OPEN, all
> NOT MERGED**, verified independently by root after the lane reported (each PR's checks read
> `pass`). Report: `~/fleet-handoff/reports/ci-inception.md` (610 lines). Tape: ten cells at
> `lanes.ci-inception.<repo>`, 234 records, verified.
>
> **The lane caught the dead lane smuggling a semantic change into a CI PR.** The earlier
> revision of consensus-watch had added `rust-version = "1.75"` plus a v4→v3 lockfile rewrite
> — a crate change wearing a CI PR's clothes. The crate declares no `rust-version` on main, so
> the house rule applies (skip the msrv job and say so); the lane **reverted it**, and root
> confirmed the PR is now CI-only (`.github/workflows/ci.yml` is its sole file) and the Cargo.toml
> still declares no `rust-version`. It still measured the floor — **43/43 on rustc 1.75.0** — so
> declaring it is the owner's call, and the PR body says so.
>
> **Two more corrections it made to the dead lane's work.** devils-seat was not "not started" —
> PR #1 was already open and green, so the dead lane got through six, not five. And all five of
> the dead lane's PR bodies still carried the placeholder *"run ids and conclusions: recorded here
> once the runs finish"* — the runs had finished. The lane filled in the real run ids and
> conclusions.
>
> **A defect found by RUNNING the chain, not reading it:** a scratch `GEM_HOME` hides the
> runner's system gems, so the Ruby suites died on `cannot load such file -- minitest/autorun`
> before any assertion ran. minitest is now installed into the scratch home. That is the whole
> argument for running gates rather than reasoning about them.
>
> **Honest limits the lane recorded rather than papered over:** Ruby here is 3.2.3 (not 3.12.3 as
> the brief said — still satisfies `>= 3.0`); the box's `1.74.0` toolchain carries a cargo but no
> rustc, so the local 1.74 floors ran on 1.74.1 while CI installs the true 1.74.0; devils-seat's
> three on-box checks use absolute `/home/caseydigennaro` paths and skip loudly on a runner, so
> **CI proves only the committed-fixture half** of that suite — a pre-existing suite-design issue,
> untouched, and flagged for root.

---

## D. Ruby portfolio

| Gem | State |
|---|---|
| flux-asm 0.2.0 | DONE (live) |
| fleet-tape 0.1.1 | DONE (live) |
| receipt-rail 0.1.0 | DONE (live) |
| jcs-rb 0.1.0 | DONE (live) |
| flux-conformance 0.1.2 | DONE (live) |
| qroom-client 0.1.0 | DONE (live) — root-verified: registry sha == downloaded sha |

---

## E. crates.io publishing

- 31 crates live. `PROVEN` — see `evidence/2027-01-01/crates-published.txt`.
- A **stale retry loop** is running: `~/groksetup/tools/crates-publish-retry.sh`, started 2026-12-31
  20:11Z, still alive after ~3h. It is waiting out a crates.io 429 on `axis-echogram` (next slot
  2027-01-01T02:30:39Z). It publishes from `~/groksetup/qroom` (a **different clone** than
  `~/qroom-build`) — check that the tree it publishes from is the tree we want published.
- **Action:** confirm the loop's target list and whether it should keep running.

---

## F. npm family — blocked on Casey, but the tool is ready

- **BLOCKED** on the npm E403 (2FA disabled + a granular token that cannot bypass it).
- **READY:** `~/npm-family/publish-npm.py` pre-flights all six staged packages and prints the
  registry state, the version, and the tarball inventory. `--dry-run` publishes nothing.
- Six packages: `@superinstance/erised-exocortex` 0.1.0, `@superinstance/exoj` 0.1.3,
  `@superinstance/jev-garden` 0.1.0, and three unscoped name reservations at 0.0.1.
- **Next action (Casey):** fix the 2FA. Then one command: `python3 ~/npm-family/publish-npm.py`.

---

## G. The Geometric Turn — designed, not built

- **DESIGNED.** `~/fleet-handoff/designs/geometric-turn-plan.md` (1,089 lines) plus
  `geometric-turn-review.md`, the review that supersedes it.
- Proposed: repo `SuperInstance/flux-geometry`, five zero-dep crates
  (`flux-trace` → `flux-exec-sheaf` → `flux-holonomy` → `flux-obstruction` → `flux-mutate`),
  published at ~610-second spacing.
- **Two blocking facts the plan surfaced, both Casey-gated:**
  - **There are no MiniCPM weights on Thor.** Only llama.cpp *conversion* code and a chat
    template. The plan substitutes Dory2.0-4B-NVFP4 + Qwen3-0.6B-BF16.
  - **torch / trl / unsloth / transformers / peft are all absent.** The review's Steps 2 and 3
    cannot start without an install lane and Casey's word.
- **Step 1 (pure Rust, zero GPU) is the buildable slice.**

---

## H. `relam-rs` — a Rust port of `SuperInstance/relam`

- **QUEUED.** Brief at `/tmp/lane-relam-rs.md`, 14 KB, written and ready.
- The hard part is spelled out in the brief: the estimators can match numpy to ~1e-15 or
  bit-exactly, but **the KS trajectory cannot be bit-exact, because the system is chaotic** — the
  gate has to be statistical, with the trajectory labelled "same algorithm, different rounding".
- **DISPATCHED** 2027-01-01T09:45Z as `bg_88baed8b`.
- Proposed crates: `relam-entropy`, `relam-transfer`, `relam-ks`, `relam-capacity`,

  `relam-control`; repo `SuperInstance/relam-rs`. All names verified FREE on crates.io.

---

## H-bis. REPERTORY — the swarm runtime

| Item | State | Next action |
|---|---|---|
| the architecture guide | DESIGNED | versioned at `fleet-kb/designs/`; the claim map is `07-repertory.md` |
| **the claim map** | QUEUED | brief at `/tmp/lane-repertory.md`; **"Phase 0 (done)" is FALSE** — no `repertory` repo, no `superinstance-thor/` tree |
| the L2 bridge (`scene-thermo` + `seam-ledger`) | QUEUED | the one slice not blocked on a model server; both crate names verified FREE |
| `heat`, `yoke`, `a2a` family, `quthe`, `si-renyi` | GAPS | five named components with no repo; `heat` has only a placeholder crate |
| the crates.io name `repertory` | COLLIDED | TAKEN by an unrelated crate (0.0.0); `repertory-rs` is free |

> **AMENDED 2027-01-01T10:40Z — Casey supplied the REPERTORY guide** ("for when another lane
> opens"). Root verified its claims against the fleet BEFORE writing the brief: 17 of the named
> repos exist, **five named components do not exist at all** (`heat`, `yoke`, `a2a`, `quthe`,
> `si-renyi`), **the `repertory` crates.io name is taken** by an unrelated crate, **every
> endpoint the guide names is down** (8001/8730/9000 all answer 000), **vLLM and torch are not
> installed**, and the guide's **"Phase 0 (done)" is not true** — there is no `repertory` repo
> and no `superinstance-thor/` tree. The brief is built on that map rather than on the guide's
> own claims. It will dispatch into the first free slot.

---

## I. Sites

| Site | State |
|---|---|
| `superinstance.ai` | DONE — live, remote == local byte-verified, 31 crates + 2 pypi + 5 gems listed |
| `qroom-zoo` (Pages) | DONE — live, 61 files byte-verified against receipts |

---

## J. Casey-gated — nothing here can be done by an agent

| Item | What is needed |
|---|---|
| npm publish | fix 2FA / a token that can bypass it; then one command |
| `.dev` apex/www DNS flip | wrangler OAuth lacks DNS rights; the token in `/etc/environment` is invalid |
| P2 apply | the packet at `~/fleet-handoff/reports/p2-decision-packet.md`; needs "SET A, go" |
| GPU-hours | a word on GPU time — gates Geometric Turn Steps 2 and 3 |
| video cutscene | a window word |
| pixel review of the qroom page | the in-app browser is dead on this box; the page needs Casey's eyes |
| qoder | logged in and credential-fresh, but inference returns 403 with a pricing URL — a plan/entitlement gate |
| MiniCPM weights | absent; either download them or accept the substitute |
| hardware | the arduino-router socket is not on this box; `arduino-reset` is not installed |

---

## K. Housekeeping

- `~/session-2027-01-01-task-orchestration-optimization/` — **DISCARDED.** Built from a misreading of
  a historical task list as if it were this session's work. Its *verification report certifies two
  scripts that do not exist* and its sample config is invalid JSON. Kept only as evidence of the
  failure mode; the audit is in `03-findings.md` and the salvageable content is in
  `casting-call/docs/M3_1_FLASH_CAPABILITIES.md`.
- ~200 unread background-task records accumulate in the runtime. They are mostly historical
  failures and are not a work queue; treat `task_query` as the queue, not the transcript.

---

*Maintained as an append-with-notes document. Each row gets an AMENDED note rather than being
silently rewritten.*