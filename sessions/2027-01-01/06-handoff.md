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

- **Merging is paused.** Root opens PRs and does not merge them (D-08). Do not merge.
- **13 PRs** from the four quota-dead CI lanes are open and need a report each. The merge-ready queue
  is in `01-tasklist.md` section B.
- **Two briefs are written and un-dispatched:** `/tmp/lane-relam-rs.md` (14 KB) and
  `/tmp/lane-qroom-bridge.md` (12.8 KB).
- **One lane died mid-deliverable and left no report:** the Geometric Turn design lane's report IS
  on disk at `~/fleet-handoff/designs/geometric-turn-plan.md` (1,089 lines) plus its review.
- **The npm family is staged and pre-flighted**; it needs one word from Casey (2FA) and then one
  command.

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