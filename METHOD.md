# METHOD — how this knowledge base is written

This file is the contract. If you are a follow-up agent reading this KB for the first time, read
this page and you will know how to find anything, and how to add to it without breaking the next
reader's ability to find anything.

---

## 1. Why a second record exists at all

The fleet already has a durable record: `~/fleet-handoff/NOTES.md` (a chronological log, ~2900
lines) and the append-only tape `~/fleet-handoff/fleet-state/state.tape.jsonl`. Both are excellent
at **recording what happened**. Neither is good at **finding**. A log answers "what happened at
02:21"; it does not answer "what do we know about the 254-byte cap, and who established it, and
is it still true?" — and that second question is the one that matters when context is gone.

**A DISAMBIGUATION, because "fleet-handoff" names two different things and confusing them
wastes an hour.**

- `~/fleet-handoff/` — the **local operational directory**: NOTES.md, ROADMAP.md, the tape,
  `reports/`, `designs/`, `grok-lanes/`, `fleet-state/`. **It is NOT a git repository**, and its
  contents are not on GitHub.
- `SuperInstance/fleet-handoff` on GitHub — a **different project**: the quest/runner repo
  (`BOOTSTRAP.md`, `QUESTS.md`, `LESSONS.md`, `runner/`, `jobs/`, `releases/`). It has no NOTES.md.

So the log stays local and **this repo is where the publishable reasoning lives** — which is the
right split anyway: a log full of local paths and operational detail should not be pushed, and
the reasoning should be.

So the split is:

| | holds | fails at |
|---|---|---|
| `NOTES.md` + the tape | chronology, decisions as they were made, the receipt trail | retrieval — it is a log, not an index |
| **this KB** | indexed, cross-referenced, evidence-located, amendable knowledge | chronology — deliberately |

**Neither is authoritative over the other.** A claim in this KB cites the log; the log records the
moment. When they disagree, the log's timestamp wins and this KB gets an amendment note.

---

## 2. The five-part shape of every document

Every substantive section in this KB has these five parts, in this order, under these headings.
The headings are the point — a reader who knows the shape can jump straight to the part they need.

### CLAIM
One sentence. What is asserted. No hedging, no narrative.

### EVIDENCE
Where it is established, as a locator a reader can open:

- `path:line` — e.g. `NOTES.md:2849`
- `evidence/2027-01-01/<file>.txt` — raw command output, captured verbatim and **never edited
  after capture**
- `repo/path@sha` — a specific commit on GitHub
- a URL plus the date it was retrieved, for anything off-box

### REASONING
Why the claim follows. **This is the part that is worth amending.** A reader with more
information should be able to correct the reasoning without touching the claim. Write the argument,
not the conclusion.

### COUNTER
What would falsify this, and what was tried and rejected instead. The negative space. This is
where the expensive mistakes live, and they are the reason this section exists — a KB that only
records what worked teaches the next agent to repeat the failures.

### NEXT
What a follow-up agent should do with this. If there is nothing to do, say so plainly.

---

## 3. Evidence labels

Every claim carries exactly one label. The labels are ordered by how much they should be trusted.

| Label | Means | Trust it for |
|---|---|---|
| `PROVEN` | directly observed, with a locator | decisions |
| `MEASURED` | a number from a run, with the run id | decisions |
| `REPORTED` | a lane or a document said so; **not independently verified** | orientation only |
| `INFERRED` | follows from evidence, not directly observed | hypotheses |
| `SPECULATIVE` | a guess, untested | nothing |
| `CONTRADICTED` | was asserted, and has been disproven | **valuable — see §4** |
| `STALE` | was true, may not be now | re-verification first |

**A `REPORTED` claim is not a receipt.** The fleet's own doctrine: a lane saying "succeeded" is
not evidence that anything happened; the disk is. When you upgrade a claim from `REPORTED` to
`PROVEN`, say in the amendment what you ran.

---

## 4. The amendment protocol — corrections are kept, never deleted

A document that was wrong and got fixed is **more** useful than one that was right. So:

1. **Never silently rewrite a claim.** If a claim is wrong, add a dated note under it:
   `> AMENDED 2027-01-01T08:00Z — was wrong about X. The evidence was <locator>. Now reads <Y>.`
   and change the label to `CONTRADICTED` or to the new label.
2. **Amendments are additive, at the bottom of the section they correct.** A reader who scrolls to
   the end of a section sees the full history; a reader who reads top to bottom sees the current
   state.
3. **Record the cause, not just the fix.** "The crates.io sweep omitted a User-Agent" is worth
   ten times more than "the crates.io sweep was fixed".
4. **If the correction came from another model, say which one and cite its evidence.** The fleet
   runs several tiers; a correction from a higher tier is itself evidence.

---

## 5. Layout and naming

```
fleet-kb/
  README.md          what this is, and the entry points
  METHOD.md          this file - the contract
  INDEX.md           one line per document: path, what it answers, status, last touched
  templates/
    doc.md           the five-part shape, as a fill-in template
  evidence/
    YYYY-MM-DD/      raw captured command output, never edited after capture
  sessions/
    YYYY-MM-DD/      NN-<slug>.md, numbered so the reading order is stable
  scripts/           verification helpers, so a claim can be re-checked
```

**Session numbering.** `00` is the brief (what happened, in order). `01` is the tasklist (the
product). `02`–`05` are architecture, findings, decisions, open questions. `06` is the handoff —
the page a follow-up agent reads first, and the only one written to be read on its own.

**Slugs are short and stable.** Renaming a document breaks every cross-reference, so do not
rename. If a document is superseded, the new one gets a new number and the old one gets a
`SUPERSEDED BY` note at the top.

---

## 6. INDEX.md is the only hand-maintained file

Everything else is discovered by reading the tree. The INDEX exists so a reader with no context
can pick a starting point in one screen. Each line:

```
path | what it answers | status | last touched
```

`status` is one of `current`, `draft`, `superseded`, `needs-review`.

---

## 7. What belongs here, and what does not

**Belongs here:** architecture and why it is shaped that way; findings with evidence; decisions
and their reversals; the state of work in flight; open questions with an owner; the failure modes
of the tooling itself.

**Does not belong here:**

- **Code.** It lives in its own repo, with its own tests and its own PRs. This KB links to it.
- **A chronological log.** That is `NOTES.md` and the tape.
- **A plan with no owner and no gate.** A plan that cannot fail a gate is a wish. If you want to
  record a wish, record it as `SPECULATIVE` in the open-questions page, with the question that
  would settle it.
- **Anything a lane merely reported.** That is `REPORTED`, and it stays `REPORTED` until someone
  runs the command.

---

## 8. The one rule that overrides everything

**Receipts or decorative.** If you cannot point at a locator for a claim, you do not have a claim —
you have a story. Write it down as `SPECULATIVE` and say what would settle it.

The fleet has already paid for this lesson twice in one night: a crates.io sweep that omitted a
`User-Agent` and reported **every** crate as unpublished (a probe that fails *open* is worse than
no probe), and a verification report that certified two scripts that did not exist. Both are
recorded in `sessions/2027-01-01/03-findings.md` with their causes.

---

*Method established 2027-01-01. Amend §1–§8 by adding notes; do not renumber.*