# 06 — Handoff: what a follow-up agent should read, in order

*Session 2027-01-01 · status: current*

This page is written to be read on its own, by an agent with no other context, who has been asked to
pick up the work. It is the shortest path from zero to useful.

---

## In 60 seconds

The SuperInstance fleet develops many things at once on one Jetson Thor. A durable chronological log
lives in `~/fleet-handoff/NOTES.md` and an append-only tape at
`~/fleet-handoff/fleet-state/state.tape.jsonl`. **This repo is the indexed, evidence-located layer
over them.** If you need "what happened at 02:21", read NOTES.md. If you need "what do we know
about X, who established it, and is it still true", read this.

**Two rules that decide almost everything:**

1. **Receipts or decorative.** A claim without a locator is a story. Verify on disk, every time.
2. **Route by decision-maturity.** M4 for open decisions, Flash for decisions already made, local
   models for bounded work.

---

## The reading order

| # | Page | Read it for |
|---|---|---|
| 1 | `00-session-brief.md` | what happened, in order, and what was produced |
| 2 | `01-tasklist.md` | **the product** — every stream, its state, and its next action |
| 3 | `02-architecture.md` | how the pieces fit: the two tier ladders, the repos, the registries, the harness hazards |
| 4 | `03-findings.md` | the failures, their costs, and their causes — **read before repeating a mistake** |
| 5 | `04-decisions.md` | the decisions and the reversals, with reasons |
| 6 | `05-open-questions.md` | what is unresolved and who owns it |
| 7 | `../METHOD.md` | how to write in this repo |

---

## State at handoff

*Refreshed 2027-01-01T11:52Z.*

- **Merging is paused.** Root opens PRs and does not merge them (D-08). Do not merge.
- **82 pull requests are open in the org** — **55 fleet-authored, 27 dependency bumps, 9 of them
  drafts.** The census, generated from the GitHub search API rather than from anyone's memory,
  is `evidence/2027-01-01/open-pr-census-root.md`. The queue that matters is in
  `01-tasklist.md` section B.
- **Four lanes are hot right now** and one M4 design lane runs off-slot:
  the CI quintet, the CI trio+quartet, **REPERTORY** (claim map + the `scene-thermo` /
  `seam-ledger` bridge — its PR is already open), and the **qroom LAN tier** (install and run
  `qroomd` on loopback, prove the `/health` and `/vitals` receipts, prove the public tier
  stays replay-only). The off-slot M4 lane is designing the Geometric Turn.
- **The crates.io publish is running.** `relam-numeric`, `relam-entropy` and `axis-echogram`
  are **live and registry-verified**; the rest of the relam set and **23 more staged crates**
  (the `~/groksetup` family, each with a GitHub repo that did not exist a day ago) are queued at
  one crate per ~610s. The publisher is `~/crates-family/publish-crates.py`.
- **The npm family is staged and pre-flighted**; it needs one word from Casey (2FA) and then one
  command.
- **Still Casey-only:** the npm 2FA, the `.dev` DNS flip, "SET A, go" on the P2 packet, the
  video-cutscene window word, the GPU-hours word, and the pixel review of
  `https://qroom-zoo.pages.dev/` (byte- and route-verified, 61/61, never seen).
- **The Geometric Turn** has a plan and a superseding review on disk
  (`~/fleet-handoff/designs/geometric-turn-{plan,review}.md`); the M4 lane is turning them into
  a build-ready decision. Step 1 (pure Rust, zero GPU) is the buildable slice.

---

## If you are picking up work

**To finish a dead lane's work:**

1. Read the brief at `/tmp/lane-ci-*.md`.
2. Read the PR that lane opened, and the **actual CI logs** — not the lane's summary.
3. Push the branch **before** anything else (D-06), then write the PR body, then the report at
   `~/fleet-handoff/reports/`, then the tape cell.
4. **Do not merge.**

**To build something new:**

1. Write the brief first, and put it on disk. A brief that states the objective, the evidence
   already gathered, the house laws, the push order, the tape-cell command, and the reply format
   is the single highest-leverage artifact in this fleet.
2. Dispatch it. Four slots; `mcode exec --model minimax/MiniMax-M4` runs off-slot for design work.
3. **Verify what it produced on disk.** A lane's "succeeded" is not a receipt — see F-02, which is
   the counter-example, and F-04, where four lanes died before writing their reports.

---

## The harness rules that will bite you

Full table in `02-architecture.md` §6. The four that bite hardest:

- **Multi-line payloads go through `run_code`'s `inputs` object — and it must be an OBJECT.**
  Backticks and `${...}` inside a `run_code` program break the JavaScript. If quoting fights you,
  **drop a layer** rather than adding escapes.
- **Deferred tools are called inside `run_code`**, never as top-level calls.
- **`read` with a `limit` then `write` replaces the file** with what was read.
- **Never mutate rustup**, and never install elixir/mix/zig on this box. One cargo at a time, and
  **verify binaries by md5** — a shared `CARGO_TARGET_DIR` has already produced a fake green here.

---

## The evidence rule, one more time

When you write a claim, write the locator next to it. When you write a report, generate it **from a
directory listing**, not from your own account of what you did. Those are not the same thing, and
the difference is the difference between a receipt and a decoration.

---

*Last updated 2027-01-01. Amend; do not rewrite.*