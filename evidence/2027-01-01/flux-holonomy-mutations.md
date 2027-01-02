# generated 2027-01-02T00:23:44Z -- capture header added by scripts/fix-receipt-headers.py; the capture below is untouched
# flux-holonomy — the break-the-code receipt

**Receipt:** [`flux-holonomy/`](flux-holonomy/) — the raw output of every break,
each captured from the test run and then reverted.

**The rule:** a test that has never been seen to fail is not evidence. Each key
test of `flux-holonomy` was shown to fail when the code is deliberately broken,
and every break was reverted afterwards (the branch tip is clean).

## The five required suites, and the break that killed each

| # | the deliberate break | the test that caught it | failures | raw output |
|---|---|---|---|---|
| 1 | `pi` sums the **whole register file** instead of the conserved registers — the fiber leaks into the quotient | `quotient_laws` | 3 of 5 | [`break1-quotient_laws.txt`](flux-holonomy/break1-quotient_laws.txt) |
| 2 | the commutator **always reports a zero defect** | `aliased_store_load` | 1 of 3 | [`break2-aliased_store_load.txt`](flux-holonomy/break2-aliased_store_load.txt) |
| 3 | a **taken branch falls through** instead of leaving the pair | `fuel_branch` | 3 of 3 | [`break3-fuel_branch.txt`](flux-holonomy/break3-fuel_branch.txt) |
| 4 | the fiber term sums register **values** instead of their **differences** | `false_positive_control` | 3 of 4 | [`break4b-false_positive_control.txt`](flux-holonomy/break4b-false_positive_control.txt) |
| 5 | pi-closure compares **only the conserved total `T`** | `loop_detection` | 1 of 4 | [`break5-loop_detection.txt`](flux-holonomy/break5-loop_detection.txt) |
| 6 | the observable-cell comparison in `holonomy_defect` replaced by `false` | `loop_detection` | 1 of 5 | [`break6-loop_detection.txt`](flux-holonomy/break6-loop_detection.txt) |

And the **kill test itself**, shown to kill: the same break as #2 (the commutator
reporting zero) drops the corpus recall to **0.000**, below the §7.6 threshold of
0.80, and the threshold assertion fires —
[`break2b-kill_test.txt`](flux-holonomy/break2b-kill_test.txt).

## Break 6 came from outside, and it found a dead branch

**A note on the provenance of break 6, added later and without changing
anything above.** Break 6 is the only break in the table above that **root
did not invent**: it was **Casey's own break**, made in Casey's own checkout
and reported by Casey, and it is recorded here because it found something
root's own breaks had not. The raw output linked from row 6 is **root's
reproduction** of Casey's break — the same bytes, applied by root afterwards
so that the receipt could be captured — and not a break root chose. Rows 1 to
5 are root's. The attribution is stated here rather than folded into the
table so that the table keeps the shape it had when it was captured.

**Correction, added after the fact, beside the claim rather than by rewriting
it.** The attribution in the paragraph above — "it was **Casey's own break**,
made in Casey's own checkout and reported by Casey" — is **wrong**, and so is
the sentence that follows it. **Break 6 was Claude Code's break**, made in
Claude Code's own checkout and reported by Claude Code during the review of
this crate. It was not Casey's, and it was not root's. What root did was
**reproduce** it afterwards, in Casey's checkout, so that the raw output
linked from row 6 could be captured; the reproduction is root's, the break is
Claude Code's. Rows 1 to 5 are root's. The same correction is carried in
PR #3's body and in the INDEX row for this receipt, so that the three places
that state the attribution agree.

Break 6 was **Claude Code's break**, not root's and not Casey's: replacing the memory-cell
comparison in `holonomy_defect` (`start.mem(address) != end.mem(address)`) with
`false` left **all 25 tests green**. Root's diagnosis was that the term is
**unreachable on a pi-closed window** — `pi` includes the contents of the
declared memory window, so two states that share a quotient share those
contents, and the term cannot fire on a closed window. It was not merely
untested; it was **dead code on the only input the function was written for**.

The fix is a test that measures the magnitude on a deliberately **non**-closed
pair, where the term fires: `the_fiber_term_counts_differing_observable_memory_cells`.
With the break applied it fails (`left: 0, right: 1`); with the code restored
it passes. The redundancy itself is now documented in `loops.rs` and in the
README, because a term that cannot fire on a closed window is a fact about the
design and not only about the test.

## One candidate break that was **not** discriminating

Making a constant-address store **always write cell 0** — so that two stores to
different constant cells would collide — left `false_positive_control` **green**.
The reason is exact: both orders wrote the *same value*, so the two end states
were identical and the defect was legitimately zero. A break that the suite does
not catch is a fact about the suite, not about the code, and it is recorded
rather than quietly dropped:
[`break4a-NONDISCRIMINATING.txt`](flux-holonomy/break4a-NONDISCRIMINATING.txt).

This is also why the control class has two halves. A break that makes a *value*
collide is caught by the order of the two writes; a break that makes the
*fiber term* wrong is caught by the control class. Both had to be present for
the control to be worth anything.

## What the breaks were, in words

1. **`pi` leaked the fiber.** `t` became the sum over all 64 registers, so a
   scratch register that moved changed the quotient: `t: 23` against `t: 122`
   where the conserved total was `4`.
2. **The commutator was blind.** `commutator_defect` returned `Defect::zero()`
   before replaying anything, so the aliased diamond was silent.
3. **The branch semantics were wrong.** A taken branch fell through to the next
   instruction instead of leaving the pair, so `B;A` also decremented the fuel
   and the fuel coordinate difference became **0** instead of 1.
4. **The fiber term was a magnitude, not a difference.** The scratch registers'
   *values* were summed instead of the difference between the two end states, so
   every control pair reported a non-zero defect.
5. **Closure was partial.** Only the conserved total was compared, so a window
   was reported where the quotient had actually changed — the failure mode a
   hash-based closure test would have had.

Every break was reverted with `git checkout -- <file>` and the branch tip is
clean; the suite is green at 25 tests, 0 failures.
