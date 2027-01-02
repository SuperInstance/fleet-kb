# fleet-kb

**The indexed, evidence-located knowledge base for the SuperInstance fleet.**

This repo answers a different question from `fleet-handoff/NOTES.md`. The log answers *what happened
at 02:21*. This answers *what do we know about the 254-byte cap, who established it, is it still
true, and what would falsify it* — the question you actually have when the context that held the
answer is gone.

---

## Start here

| | |
|---|---|
| **New to this repo** | [`METHOD.md`](METHOD.md) — the contract: how documents are shaped, what the evidence labels mean, how corrections are recorded |
| **Picking up work** | [`sessions/2027-01-01/06-handoff.md`](sessions/2027-01-01/06-handoff.md) — written to be read on its own |
| **Looking for something** | [`INDEX.md`](INDEX.md) — one line per document |
| **Before repeating a mistake** | [`sessions/2027-01-01/03-findings.md`](sessions/2027-01-01/03-findings.md) |

---

## What is in here

```
  METHOD.md            the contract - read first
  INDEX.md             one line per document: what it answers, status, last touched
  templates/doc.md     the five-part shape, as a fill-in template
  sessions/            one folder per session, numbered so the reading order is stable
    2027-01-01/
      00-session-brief.md   what happened, in order, and what it produced
      01-tasklist.md        THE PRODUCT - every stream, its state, its next action
      02-architecture.md     how the pieces fit; the harness hazards
      03-findings.md        the failures, their costs, their causes
      04-decisions.md       the decisions and the reversals, with reasons
      05-open-questions.md  what is unresolved and who owns it
      06-handoff.md         the entry point for a follow-up agent
  evidence/            raw captured command output, never edited after capture
  scripts/             verification helpers, so a claim can be re-checked
```

---

## The rules this repo lives by

**1. Receipts or decorative.** A claim without a locator is a story, not a claim. Every claim here
carries one of: `path:line`, a file under `evidence/`, a commit sha, or a URL plus a retrieval date.

**2. Corrections are kept, never deleted.** A document that was wrong and got fixed is more useful
than one that was right. Amendments are dated notes under the section they correct, and the cause is
recorded next to the fix.

**3. Evidence labels are honest.** `PROVEN` / `MEASURED` / `REPORTED` / `INFERRED` / `SPECULATIVE` /
`CONTRADICTED` / `STALE`. A lane saying *"succeeded"* is `REPORTED`, and it stays `REPORTED` until
someone runs the command.

**4. The negative space is recorded.** Every finding has a **COUNTER** section: what was tried and
rejected, and what would falsify it. A KB that only records what worked teaches the next agent to
repeat the failures.

**5. A probe that fails open is worse than no probe.** It manufactures confidence. Send a
`User-Agent`; treat a parse error as `UNKNOWN`, never `ABSENT`.

---

## Relationship to the rest of the fleet

| | holds |
|---|---|
| `fleet-handoff/NOTES.md` + the tape | **chronology** — what happened, when, with the receipt trail |
| **this repo** | **indexed knowledge** — what is known, where it is proven, and what would change it |
| a project's own repo | **code**, tests, CI, and its own PRs |

Neither record is authoritative over the other. A claim here cites the log; when they disagree, the
log's timestamp wins and this repo gets an amendment note.

---

*This repo is opened as a pull request, not merged, while a larger model is available to work
through the work with Casey. See `sessions/2027-01-01/04-decisions.md` D-08.*