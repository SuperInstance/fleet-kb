# generated 2027-01-02T01:17:07Z -- capture header added by scripts/fix-receipt-headers.py; the capture below is untouched
# flux-mutate — the corpus rebuilt, the baselines, and the five §7.6 numbers

## THE FIRST CORPUS WAS TOO EASY TO MEAN ANYTHING

**The corpus this crate first carried was not a test, and the numbers it
produced do not mean what they look like.** It had five distinct
class+opcode shapes and **no safe program touched memory at all**, so a
detector that flags *"the program contains a LOAD, or the first two
immediates do not sum to 20"* scored **500/500 with zero false positives**
on it. The five §7.6 numbers it produced — separation 1.000, leakage
0.0000, degeneracy 0.0000, no fragility, 10.6 us — are real measurements
**of a corpus that cannot tell the geometric layer from a proxy**. They are
kept, with this sentence beside them, because a number without the sentence
is the decorative kind.

**The critique and the detector are Claude Code's, not Casey's.** Claude Code
reviewed the first corpus, wrote the detector that solved it, and said
plainly that the corpus had to be rebuilt before any number could mean
anything. **The instruction to harden and rebuild the corpus was Claude
Code's, not Casey's.** **CORRECTION:** an earlier version of this receipt
said "Casey asked for the corpus to be hardened and for whatever came out to
be reported, including a failure". That was wrong: **the instruction to
harden and rebuild was Claude Code's too** — as were the request for the
baselines and for the plain-testing comparator.

**What Casey typed himself:** the order to build `flux-mutate` at all, with
the labels re-derived by an independent replay harness that shares no code
with the generator, a draft PR only, and the five §7.6 checks reported as
they came out — including a failure. The detector is reproduced **verbatim**
in `crates/flux-mutate/tests/dumb_baseline.rs`, credited in that file's
header, and named **`load-or-sum`** in the design, in the PR and below.

**Correction — the seed and the thresholds were NOT committed before the
first measurement.** They were not: the first run was made on the source
tree that later became the pin commit `5d608a3`. The earlier version of
this receipt said they were committed before the numbers were measured.
They were not, and the claim is corrected here beside the record rather
than by rewriting it. The **second** corpus's seed, thresholds and pass
marks *are* committed, with the design, **before** the second measurement —
commits `1c22fb4` and `d10cf49`, both pushed before anything was scored.

**Pull request:** [SuperInstance/flux-geometry#4](https://github.com/SuperInstance/flux-geometry/pull/4) — **draft**, open, base `feat/flux-holonomy`, head `feat/flux-mutate` at `47f1b407a4e84a9dcf59b4348fe2faaf882ac9b1`.
**Plan:** `~/fleet-handoff/designs/geometric-turn-plan.md` §8.1 (the crate is third, ahead of `flux-obstruction`, "because its corpus is what can prove or kill the whole idea"), §7.4 (the four classes and their ground truth), §7.6 (the five falsification numbers), §6.1 (the required suites).

## What was built

The fourth crate of the Geometric Turn: the **corpus** that can prove or
kill the whole idea. The geometric crates are instruments; an instrument
that is never shown a *known* answer proves nothing.

**The corpus:** 1,000 programs — 125 per class per dialect, in two dialects,
which is 500 per dialect and 250 per class across the two, and is exactly the
plan's §7.4 table and §7.6's "500 programs" on each side of the split.

| Class | Mutation | Ground truth |
|---|---|---|
| C0 clean | the seed program, with a **commuting** pair in its pair slot | `||[A,B]|| = 0`, `H_coh <= tau0` |
| C1 order-dependent | the same program, with a **non-commuting** pair in the same slot | `||[A,B]|| > 0` |
| C2 broken invariant | one write to a conserved register edited, at a varied position and by a varied size — and in 20% of the cases **restored** before the halt | the invariant was broken |
| C3 control | a same-class opcode substitution **or** a branch target moved by one instruction | `||[A,B]|| = 0`, `H_coh <= tau0` |

## Why the rebuilt corpus is harder

* **The same pair slot in every program.** Two instructions, at a varied
  position, of one of four shapes: `STORE`/`LOAD`, `LOAD`/`STORE`,
  `DEC`/`MOV`, `MOVI`/`MOV`. The safe program fills the slot with the
  commuting version and the order-dependent program with the non-commuting
  one, so the two carry the **same opcode sequence and the same length**. A
  shape detector cannot separate them and a length detector cannot either.
* **The safe programs load and store.** The memory section carries a
  commuting **aliased** pair (`STORE [A], V` then `LOAD R, [A]`, the cell
  already holding `V`) and a commuting **non-aliased** pair (`STORE [A], V`
  then `LOAD R, [B]`, `A != B`). Both survive the static filter — two
  memory accesses through a base register may alias — so the replay has to
  stay silent on them.
* **Four conserved registers**, each written exactly once, so a break can be
  placed at four distinct places in the program, at sizes 1, 2 and 7.
* **Twenty per cent of the breaks are restored** before the halt: the
  invariant is broken in the middle and right again at the end.
* **The lengths and the shapes vary**: the body is 4 to 24 steps drawn from a
  menu, and the corpus holds 212 distinct opcode sequences.

The design is `crates/flux-mutate/CORPUS-DESIGN.md`, committed **before**
the corpus was implemented and before any number was measured, together with
the seed, the thresholds and the pass marks in `src/pins.rs`. It also
predicts its own degeneracy — see below.

## The independent label harness, and the two bugs it caught

The plan's risk for this crate is named in its own risk register (§9): *"the
corpus labels are generated by the same code that generates the programs, so
'ground truth' is a tautology and every separation number in §7.6 is
circular."* The cheap test that catches it is `label_soundness`: **an
independent replay harness re-derives every C0/C1/C3 label, and any
disagreement voids the corpus.**

`crates/flux-mutate/tests/harness/` is that harness:

* its own **decoder**, written from the published opcode tables;
* its own **instruction type**, so a bug in the encoder cannot hide inside a
  shared definition;
* its own **interpreter** and its own arithmetic;
* it sees only the **bytes**.

The only two things it borrows from the generator are the *name* of a dialect
and the *seed* — declarations, not implementations. It never looks at the
instruments' answers while deriving a label.

### It caught a real bug, and the corpus was wrong before it was right

The first version of the C1 template took the two aliasing blocks to be the
last two operations *of the program*, which put the halt in the middle of the
pair: **the load ended up after the halt, never executed, and the whole C1
class was silently dead.** The harness reported **250 programs whose label
said "order-dependent" and whose bytes said nothing of the sort** — the exact
failure the plan's risk register predicts, caught by the cheap test the plan
named for it, before any number was read.

### It caught a second one, in the rebuilt corpus

The pair slot could land next to the initialisation's write of the same
register, which puts two writes of one register next to each other — an
order dependence in a class that must not have one. The harness reported
**54 programs**; the slot now never sits at the head of the body.

## The five §7.6 numbers

Measured by `cargo test -p flux-mutate --test section_7_6 -- --nocapture` at
`opt-level=2`, on the pinned corpus. The raw output is in
[`flux-mutate/section_7_6.txt`](flux-mutate/section_7_6.txt).

| # | the plan's falsification | measured | threshold | fires? |
|---|---|---|---|---|
| 1 | separation: recall on C1 ∪ C2 at zero false positives on C0 ∪ C3 | **0.904** (452/500) | ≥ 0.80 | no |
| 2 | syntax leakage: control programs producing a non-zero defect | **0.0000** (0/250) | ≤ 0.05 | no |
| 3 | degeneracy: C0/C2 pairs with identical `H_coh` | **0.1920** (48/250) | ≤ 0.10 | **YES** |
| 4 | dialect fragility | **none** — both dialects recall 0.904 | one must not pass alone | no |
| 5 | performance: mean per-program time | **31.7 us** end to end, **24.5 us** scoring | ≤ 50 us | no |

**One of the five fires. §7.6.3 fires, and the corpus was designed to make it
fire.** The separation number is above the floor, the leakage is zero, the two
dialects agree and the cost is inside the budget — but the degeneracy is
0.1920 against a ceiling of 0.10.

The breakdown of number 1: the **commutator caught 250/250** of the C1
programs and the **sheaf caught 202/250** of the C2 programs. Neither
instrument carries the other.

### Why it fires, and why the share was not changed

The design predicted a degeneracy of ≈ 0.20 **before** the measurement, on
the grounds that the restored breaks are 20% of C2 and are invisible at the
halt: `H_coh` charges the declared invariant **at the halt**, and the
transition edges do not guard the conserved total for a `Move` class. The
measured number is 0.1920 (48 of 250 C0/C2 pairs; the restored breaks are 48
of 250 C2 programs). **The share of restored breaks was not changed after the
measurement to make the gate hold.**

Restricted to the breaks that are still broken at the halt, the degeneracy is
**0.0000** (0 of 202) — the plan's own §1.3 worry, and a different question
from §7.6.3.

**A restored break counts as a bug, and here is why.** The conserved total is
*declared* to be 20. A program that writes 9 into a conserved register and
writes 10 back later has **broken the declared invariant**, at a definite
point, with a definite value. The sheaf's energy asks a different question —
it asks whether the program is coherent **at the halt** — and the two
questions coincide only when the invariant is still broken at the end. The
gap between them **is** the finding: the stalk does not measure the
invariant, and the corpus was built to show it.

## The bar: the baselines

A corpus is only a test if **no proxy can solve it**, so the simple detectors
are in the repository and measured on the same corpus, with the same
threshold rule. Every one of them reads **only the bytes**; none of them
sees a class. The pass mark: **the geometric layer's separation must be
strictly greater than every baseline's, and its leakage must not exceed any
baseline's.**

| method | separation | leakage | what it is |
|---|---|---|---|
| **geometric** | **0.9040** | 0.0000 | the commutator and the sheaf together |
| `load-or-sum` | 0.0000 | 0.8400 | **Claude Code's detector, verbatim** |
| `touches-memory` | 0.0000 | 0.8400 | the number of LOAD and STORE instructions |
| `opcode-outlier` | 0.0000 | 0.0000 | 1 if the opcode sequence is not a common one |
| `length-outlier` | 0.0040 | 0.8960 | the distance from the modal instruction count |
| `conserved-deviation` | 0.5000 | 0.0000 | the number of writes to a conserved register with the wrong value |

The proxy that solved the first corpus scores **0.0000** here, and the best
baseline of all of them — a static reader of the conserved writes — reaches
**0.5000**. The geometric layer reaches **0.9040**. The pass mark holds.

The raw output is in [`flux-mutate/baselines.txt`](flux-mutate/baselines.txt).

### The plain-testing comparator, reported separately

`plain-testing` runs the program once per adjacent pair, with the pair
swapped, and compares the final outputs; it also checks the conserved total
at the halt. No sheaf, no commutator.

| method | separation | mean per program |
|---|---|---|
| **geometric** | 0.9040 | 26.5 us |
| `plain-testing` | **0.9040** | 98.1 us |

**They tie.** That is not a pass mark — it is reported beside the numbers,
because a tie between the geometric layer and plain testing means **the
corpus does not ask anything of the geometry that running the program does
not already answer**. The geometric layer is 3.7 times cheaper, and that is
the only difference this corpus can show.

**Plain testing finds the same 452 and misses the same 48.** The two methods
detect the same 452 of the 500 positives, and both miss the same 48 — the
restored breaks, which are invisible to a check of the conserved total at the
halt as surely as they are invisible to the sheaf's constraint edge.

### What a program is scored on

Two instruments, one number:

* `flux-holonomy`'s **commutator**: the largest `||[A,B]||` over the
  adjacent pairs the static filter did **not** clear. The pair is chosen by
  the filter, never by the label — otherwise the number would be measuring
  the corpus rather than the instrument.
* `flux-exec-sheaf`'s **energy**: the integer Dirichlet energy `H_coh`,
  which charges the declared invariant at the halt.

The score of a program is the **larger** of the two: both are non-negative
integers and both are zero exactly when nothing was found.

`tau0` is the plan's threshold on `H_coh`, and the plan gives it no number.
It is taken to be **zero** — the strictest reading.

## The gates

| gate | result |
|---|---|
| `cargo test --workspace --all-targets --locked` | **63 tests pass, 1 fails** — the §7.6.3 degeneracy gate, which fires by design |
| `cargo +1.75.0 test --workspace --all-targets --locked` (MSRV 1.75) | **63 tests pass, 1 fails** — the same gate |
| `cargo fmt --all --check` | clean |
| `cargo clippy --workspace --all-targets --locked -- -D warnings` (toolchain 1.101) | clean |
| `cargo +1.75.0 clippy -p flux-mutate --all-targets --locked -- -D warnings` | clean |
| zero-dep law | no runtime dependency anywhere in the workspace; `cargo tree -p flux-mutate --edges normal` prints one line |

The **one failing test is the receipt**, not a defect in the harness: the
test asserts the plan's §7.6.3 ceiling of 0.10, the measured degeneracy is
0.1920, and the design says in advance that it would be. The test reports all
five numbers before it fails, so a run that fires one gate still shows the
other four. **PR #4's CI is red on purpose**, and it will stay red until
Casey decides what the corpus's degeneracy means.

### Nothing was tuned to pass

The second corpus's seed (`0x5CA1_AB1E_0000_0002`), its per-class count,
the five thresholds and the pass mark are **constants in `src/pins.rs`,
committed with the design, before the corpus was implemented and before any
number was measured** — commits `1c22fb4` and `d10cf49`. The corpus's
digest is pinned in `seed_regression` and was **checked against an
independent implementation** of FNV-1a (a Python one over the same dumped
bytes), not only against the crate's own — see
[`flux-mutate/corpus-digest.txt`](flux-mutate/corpus-digest.txt).

The digest for the second corpus is `0x198dfe1cdad6a88f` over a 128,258-byte
canonical stream.

## The first corpus, and what its numbers meant

The first corpus's five numbers were separation 1.000, leakage 0.0000,
degeneracy 0.0000, no fragility and 10.6 us, and **none of them meant what it
looked like**, because a proxy detector solved the corpus outright. The
numbers are kept in the git history of this receipt (commit `930c7d1`) and
in the section above, with the sentence that explains them.

## Honest limitations

* **The memory semantics are declared by this crate.** The published
  `fluxvm` 0.1.0 interpreter defines `LOAD`/`STORE` in its opcode table
  and does **not** execute them — its interpreter implements `NOP`, `MOV`,
  `IADD`, `INC`, `DEC`, `MOVI`, the branches and `HALT`, and a `LOAD` byte
  falls through to `InvalidOpcode`. The corpus therefore declares
  `mem[rs1] = rd` itself, and **it is a model corpus for the geometric layer,
  not one that runs on the published VM today.** This is stated in
  `ops.rs`, in the README and in the PR.
* **The corpus is synthetic.** Every program is built from the corpus's own
  instruction subset, 17 to 43 instructions long. The plan's §7.5 budget is
  costed against a forty-instruction reference trace, so the performance
  number is a number for *this* corpus, not for a real trace.
* **The C0 and C1 programs of a family differ in the data, not in the
  opcodes.** For two of the four shapes they are byte-identical apart from
  one immediate; for the other two they differ in the one register the second
  instruction reads. A detector written against the corpus's internals could
  in principle separate them, which is why the baselines are fixed and simple
  rather than corpus-specific.
* **The harness's order comparison is over data.** A branch has no data
  effect, so it cannot make a pair order-dependent. That is the right scope
  for a C1 class defined as memory footprints aliasing through a register,
  and the corpus's own branch is never taken — the harness **checks** that
  and reports any program whose branch was taken as unsound for this
  comparison.
* **A pair that includes a halt is not reorderable.** The harness skips those
  pairs, because a halt ends the program. `flux-holonomy`'s static filter
  clears them for a different reason — a halt has an empty footprint — and
  the two agree here, but the filter's claim is a *data*-level claim, not a
  control-level one. Worth knowing before the filter is trusted with a
  program that does something after its halt.
* **The measurements are of the instruments, not of a VM.** Nothing here says
  a real FLUX program has these defects; it says the instruments find the
  defects that were planted in a corpus whose ground truth was re-derived
  independently.
* **Step 1 failed on degeneracy.** The plan says that if any one of the five
  checks fires, Step 1 has failed, and one fired — it fires by design, and
  the design says in advance that it would. **The Geometric Turn is paused
  here: no sheaf hardening, no `flux-obstruction`.** The fleet's decision on
  that is Casey's.

**Not merged. Not published. Publishing is not authorised.**

**One mis-ingest on the tape, recorded rather than papered over.** The first
write of this lane's cell was refused (the target path had not been read in
that session), so the ingest ran against a stale input file and carried
**another lane's payload** under the address `lanes.flux.mutate`. The tape is
append-only and hash-chained, so that record (seq 299) stands as written; the
correct cell was ingested after it at **seq 300**, the tape verifies (**301
records, verified YES**, head `64cc2960`), and the superseding record **names
the mis-ingest in its own summary**.
