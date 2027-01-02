# The Geometric Turn — M4: the order monoid, the CPU/GPU split, and the bar it has to clear

**Status: design only.** Nothing here has been built, measured on the GPU, or scored. Every
number is either produced by a command in §0 or labelled a *prediction* committed before the
measurement that would test it. The correction (C1–C7) overrides the original brief: the summed
address is dead as a detector, the pass mark is **speed or size**, and the competitor is the
**plain last-writer tracker**, not a straw man.

**Committed before any scoring, on 2027-01-01 AKST.** This document is committed to this
repository, branch `docs/fleet-kb-initial`, as `designs/geometric-turn-gpu-design.md`. The
commit that carries this file is the receipt of that ordering: its parent contains no
measurement of K1-K7, so the pass marks in §2.1 and the predictions in §2.2 cannot have been
written after the fact. Root read the whole document and committed it; **the design itself is
M4's** (MiniMax-M4, run through `mcode exec` with the corrected brief), and **C1-C7 are
Claude Code's correction** to M4's first brief, folded in before M4 wrote a word of this
version. Casey's contribution is the question's shape, not its answer.

**One fact added at commit time, from Claude Code.** The GPU's foreign load is
`thor-gpu-math.service`, **Casey's own service**, which loops forever and must be left
running. That does not change §5.3: no timing taken while it runs counts, so **K1-K3 are
undecided, not failed**, and the honest work today is accuracy (K5, K6, K7) rather than speed.
No GPU job was started while this was written or while it was committed.

---

## 0. Receipts for this document

| # | Command (read-only) | What it produced, and where it is used |
|---|---|---|
| R1 | `python3 /home/caseydigennaro/projects/mcode-steer-order-address-check.py` (from `/tmp`) | Reproduces exactly: `associativity failures 0`; adjacent swap, reads tagged — address `{caught: 7945, missed: 0, false_alarm: 3747, quiet: 8308}`, plain `{caught: 7945, missed: 0, false_alarm: 2854, quiet: 9201}`; full shuffle, reads tagged — address `{caught: 19805, missed: 0, false_alarm: 182, quiet: 13}`, plain `{caught: 19805, missed: 0, false_alarm: 167, quiet: 28}`; full shuffle untagged — address `{caught: 19790, missed: 7, …}`, plain `{caught: 19797, missed: 0, …}`. §1, §2, §3.2 |
| R2 | `lscpu`, `free -g`, `cat /proc/loadavg`, `nproc` | aarch64, 14 CPUs, 1 NUMA node, L1d 896 KiB (14 instances), L2 14 MiB, L3 16 MiB; 122 GB RAM (46 used, 76 available); loadavg `4.66 5.04 5.34`. §4, §5 |
| R3 | `nvidia-smi --query-gpu=name,compute_cap,driver_version,memory.total,memory.used,utilization.gpu,utilization.memory --format=csv` | `NVIDIA Thor, 11.0, 595.113, [N/A], [N/A], 97 %, 0 %`. §4, §5 |
| R4 | `nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv` | Four foreign processes: two `/home/caseydigennaro/ml/.venv/bin/python` (6223 MiB, 102 MiB), two `/usr/local/lib/ollama/llama-server` (3466 MiB, 7444 MiB). §5.3 — the contamination detector |
| R5 | `~/gpu-queue/gpuq status`, `gpuq list`, `cat ~/gpu-queue/status.json`, `cat ~/gpu-queue/README.md`, `gpuq add --help` | `running: nothing`, `queued: jacquard-sentinel-4 [jacquard]`, `feeder: OFF`, one no-successor hold since 2026-11-03, 1649 done, 1 failed, 2840772.2 s idle. `gpuq add` takes exactly `--lane --name --cmd`. §5 |
| R6 | `/usr/local/cuda/bin/nvcc --version` | `release 13.5, V13.5.79`. §4 |
| R7 | `cargo --version`, `python3 -c "import numpy; print(numpy.__version__)"` | cargo/rustc 1.101.0; numpy 1.26.4. §5 |
| R8 | reads of `geometric-turn-plan.md` (§7.5–§7.7, §8, §9, §10), `CORPUS-DESIGN.md`, `src/pins.rs`, `tests/section_7_6.rs`, `tests/baselines.rs`, `tests/harness/{machine,score,decoder,mod}.rs`, `flux-holonomy/src/{quotient,defect}.rs` | the five thresholds, the pass marks, the at-the-halt comparator, `ever_broken`, `Variant::InvariantRestored`, `pi = (T,F,W,O)`. §1–§3 |
| R9 | reads of `shard-sum-0.1.1/{src/lib.rs,ports/shard_sum.h,tests/thor_vector.rs}`, `constraint-theory-core-0.3.4/src/golden/cell.rs`, `flux-fracture/src/{coalesce,graph}.rs`, `pythagorean48-codes/src/lib.rs`, `/tmp/si-originals-readmes/pythagorean48/README.md`, `seam-ledger/src/{hodge,judgment}.rs`, `fleet-cell/src/cell.rs`, `23-Penrose-Address.md`, `eisenstein-0.3.1`, `quilt-mhs-0.2.0`, `quilt-raw` | §7 reuse map |
| R10 | `ls`/`find` for `hnf-lattice`, `settle-tape`, `plato-address` | **Not on this box** (registry plus a bounded `find` over `/home/caseydigennaro` and `/tmp`, depth 6). §7, §8 — no API is invented for them |
| R11 | web: `docs.nvidia.com/cuda/cuda-for-tegra-appnote/` (13.5); `developer.nvidia.com/blog/whats-new-in-cuda-toolkit-13-0-for-jetson-thor-…`; `docs.nvidia.com/cuda/cuda-programming-guide/02-basics/understanding-memory.html`; `github.com/NVIDIA/warp/blob/main/design/hardware-coherent-memory-access.md` | §4.4, §8 |

Quoted from the existing receipt `/home/caseydigennaro/fleet-kb/evidence/2027-01-01/flux-mutate.md`:
separation 0.9040 for both the geometric layer (26.5 us) and `plain-testing` (98.1 us); degeneracy
0.1920 (48/250); 31.7 us end to end, 24.5 us scoring. I did **not** re-run `section_7_6`; the
receipt's *restricted* degeneracy figure was not read and is not quoted.

---

## 1. The question

### 1.1 The one question

> **Q1 — cost as programs grow.** Scoring a **recorded trace** once, is the per-cell order monoid
> `(w, r, t, c, e)` cheaper than the cheapest plain tracker that achieves the *same* detection —
> on one core, on all 14 cores, and on the GPU — and does it stay cheaper as the program grows?

> **Declare the order monoid decorative, and do not start Step 2, if ANY of these hold:**
> 1. on **one core**, at every length in the sweep, its median cost per trace event is **not at
>    least 1.25x lower** than the cheapest plain competitor that matches its detection (K1);
> 2. on **14 cores**, the same comparison fails at every length (K2);
> 3. on the **GPU**, there is **no** (length, batch) point where it beats the best CPU
>    configuration by 1.25x at a batch of 65,536 programs or fewer (K3);
> 4. its **bytes per cell** are not smaller at any length (K4);
> 5. the GPU integers differ from the CPU integers on **any** program, including the overflow cell
>    and the out-of-range case (K5).
>
> If 1–4 all hold, the correct output is the sentence: **the order monoid is decorative; the idea
> is dropped.** That is a legitimate result, not a failure to be hidden.

### 1.2 Why this question and not the other two

**Candidate A — a recorded trace that cannot be re-run.** This is the *setting*, not the question.
The monoid needs one pass over a recorded trace and no re-execution — but so does a plain per-step
assertion, and the harness already contains one (`harness::machine::ever_broken`, R8: it walks
`trace.steps` and judges the observed conserved total at every step). "Works without re-running"
discriminates nothing between geometry and plain testing. It is folded into Q1 as the *definition
of the workload*: every implementation consumes the same recorded trace and never re-executes.

**Candidate B — pinpointing the faulty step.** Already answered, against the geometric layer. R1:
with reads tagged, the monoid and the plain last-writer tracker catch the *same* 19,805 of 19,805
true full-shuffle cases and the *same* 7,945 of 7,945 adjacent swaps, and the plain tracker gives
**fewer** false alarms on adjacent swaps (2,854 vs 3,747). The plain tracker names a step too
(`o[t] = last[a]`). So pinpointing is a **requirement** (§2.2 gate K6), not a claim.

**Candidate C — cost as programs grow.** The only question the evidence leaves open. The existing
lead is real but fragile: 26.5 us against 98.1 us is a **one-core, one-program** number, and
`plain-testing` re-runs the program once per adjacent pair — a different algorithm from one pass
over a recorded trace. Casey names exactly how that lead dies: *swapped replays also parallelise
well*. So the question must be re-asked with the plain tracker parallelised the same way, on the
same data, at several lengths. That is Q1.

**More than one?** Yes, one subordinate question. The programme is paused on the 48 restored
breaks and the answer costs one CPU run, so it is asked as **Q2** and gated as K7 — but it is not
*the* question, because the plain per-step assertion gets the same chance and is predicted to catch
all 48.

**None?** If K1–K4 all fail, then yes: there is no measurement left that favours the geometric
layer on this corpus, and the honest output is a one-line receipt saying so (§6.6).

### 1.3 What Q1 may not claim

Not better detection, not fewer false alarms, not better pinpointing. R1 measured all three and
the plain tracker wins or ties on each. The case rests entirely on **nanoseconds per event** and
**bytes per cell**.

---

## 2. The kill rule, written FIRST

### 2.1 The pass marks (committed before any measurement)

| id | implementation | what it keeps |
|---|---|---|
| **G1** | the per-cell order monoid `(w, r, t, c, e)`, reads tagged | 32 B/cell, fixed |
| **P1** | the plain last-writer tracker, verbatim from the toy script: `last[d] = t` per cell plus `o[t] = last[a]` per read event | 4 B/cell + 8 B/read event |
| **P2** | last-writer per cell only (no read map) | 4 B/cell |
| **S1** | a plain struct compare of the two per-cell record arrays — the speed baseline for "the same data, no algebra" | whatever G1 stores |

**P2 is included because it is the cheapest thing that could beat G1.** It is not the fair
competitor for *detection* — without the read map it cannot see read order — so the pass mark is
against **the cheapest plain variant that matches G1's detection on the 20,000-swap grid**, which
is P1 unless a measurement shows otherwise. That determination is itself a measurement (§5.2, M0)
and is reported whichever way it goes.

| mark | statement | number that decides it |
|---|---|---|
| **K1** one core | G1 median ns/event ≤ 0.80 × min(P1, P2, S1) at **every** length | ratio ≤ 0.80, paired bootstrap 95% CI excluding 1.0 |
| **K2** 14 cores | same on 14 cores, plus G1 speedup ≥ 8x over one core at batch 1,024 | ratio ≤ 0.80; speedup ≥ 8.0 |
| **K3** GPU | at some (length, batch), GPU ns/program ≤ 0.80 × best CPU configuration, batch ≤ 65,536 | ratio ≤ 0.80; crossover B*(L) reported |
| **K4** size | G1 bytes/cell ≤ plain bytes per (cell + read events) at some length ≥ 64 | 32 vs 4 + 8·(reads/cells) |
| **K5** equality | GPU integers == CPU integers **bit for bit on every program**, including the overflow cell and the out-of-range case | 0 mismatches over 1,000 programs × every length × every batch. **Zero tolerance, no band** |
| **K6** detection non-inferiority (a gate, not a win) | on the 20,000-swap grid with reads tagged: G1 `missed == 0` and `caught == P1 caught` | 0 misses, equal caught. The **false-alarm difference is reported, not gated** — R1 predicts G1 is worse (3,747 vs 2,854) |
| **K7** the 48 | per-step remainder catches all 48 restored breaks with no new false positives on C0 ∪ C3; `ever_broken` catches the same 48 | 48/48 both; leakage with the per-step check on ≤ 0.05 |

**The kill rule in one paragraph.** If G1 is not at least 1.25x cheaper than the cheapest plain
competitor that matches its detection — on one core (K1), on 14 cores (K2) and at some GPU point
(K3) — or is not smaller (K4), then **the address encoding and the GPU path are decorative and this
document must say so in those words**. K5 is absolute: one differing integer voids the GPU path
whatever the timings say. K6 and K7 are gates: failing them does not make the idea decorative, it
removes the last reason to prefer it over plain testing, and that must be recorded.

### 2.2 Predictions, committed to paper before measurement

| # | prediction | falsified by |
|---|---|---|
| **P1** | G1 is **smaller** than P1 for every length ≥ 16 with 4 cells and ≥ 50% reads | K4 |
| **P2** | G1 is **not** faster than P1 on one core at length 40; the two are within 1.25x | K1 at L=40 |
| **P3** | any G1 advantage appears at **length ≥ 256**, where P1's per-read-event map starts to miss cache and G1's fixed 32 B/cell does not | K1 at L ≥ 256 |
| **P4** | 14-core G1 beats 14-core P1 by ≥ 1.25x at batch ≥ 1,024 | K2 |
| **P5** | the GPU wins only at batch ≥ 4,096 at length 64; below that launch and sync cost dominate | K3 |
| **P6** | the coherent path (CPU writes, GPU reads, no copy) is **not** slower than an explicit copy on Thor | §6.3 |
| **P7** | a per-step remainder check catches **all 48** restored breaks — and so does `ever_broken`; geometry gains nothing on the 48 | K7 |
| **P8** | Morton layout buys **nothing** measurable (4–64 cells fit in L1; one cell per GPU thread) | §3.8 |

### 2.3 What "drop it" means

If K1–K4 fail: write the receipt, state that the order monoid is decorative, delete nothing, build
nothing further on it, and leave the Geometric Turn paused on the tie with plain testing. The
existing crates are untouched by that verdict; only the monoid and the GPU path are dropped.

---

## 3. The address encoding

### 3.1 What is dead, and what is kept

**Dead as a detector: the summed address.** C1 records that an address built by adding fixed step
changes puts `A;B` and `B;A` in the same cell every time — 0 of 20,000 swaps noticed. I accept
that measurement; I did not re-run it (R1's script does not implement the summed address). It is
not proposed as a detector anywhere below, and no later section smuggles it back as one.

**Kept: the summed address as the conservation instrument only** — "was a value written, and by how
much". **New: the order question is carried by the per-cell monoid**, which is what R1 measured.

### 3.2 The monoid, exactly

Per memory cell (a register in the quotient, or a declared memory-window address), keep five
integers and combine them with

```
mul(x, y) = ( x.w + y.w,  x.r + y.r,  x.t + y.t,
              x.c + y.c + x.w * y.r,
              x.e + y.e + x.w * y.t )
```

A **write** at step tag `t` is `(1, 0, t, 0, 0)`. A **read** at step tag `t` is
`(0, 1 + (t << 16), 0, 0, 0)` — the read tag is packed into `r` exactly as the toy script does,
because **the toy script's numbers are the only evidence there is, and changing the element would
invalidate them**. The tag is load-bearing, not an optimisation: untagged reads miss 7 of 19,797
full shuffles (R1).

| field | type | why that width |
|---|---|---|
| `w` writes | `u32` | ≤ L_MAX = 65,536 |
| `t` last write tag | `u32` | tag ∈ [1, 65,536] |
| `r` read accumulator | `u64` | `r ≤ L + 2^16·Σtags ≤ 2^16 + 2^16·2^31 < 2^47` |
| `c` write-before-read | `u64` | `c ≤ L · r_max < 2^16 · 2^47 = 2^63` |
| `e` write-order | `u64` | `e ≤ L · L = 2^32` |

Record layout `(w: u32, t: u32, r: u64, c: u64, e: u64)` = **32 bytes**, naturally aligned.

**Exactness and the declared bound.** The scorer accepts at most **L_MAX = 65,536 steps** with tags
in `[1, 65,536]`; anything longer is refused with an enum error (no panics on untrusted input)
and never silently truncated. Under that bound the inequalities above hold, so `c` and `e`
**cannot** overflow `u64` — that is the exactness argument, and it is why the bound exists. The
arithmetic is nevertheless **checked** with a sticky overflow flag, because the bound is a promise
about the input, not a property of it. House law permits wrapping arithmetic; this path does not
use it, because "no wrap, ever" is the stronger requirement and costs one branch per event.

**Associativity and the join.** `(x·y)·z` and `x·(y·z)` both give
`c = x.c + y.c + z.c + x.w·y.r + x.w·z.r + y.w·z.r`, and the same for `e`; the identity is
`(0,0,0,0,0)`. R1 measured 0 associativity failures over 20,000 random triples. **The join
property the GPU path depends on:** a cell's event list may be cut into *ordered* chunks, each
folded left-to-right on a different core or thread, and the chunk products combined with `mul` **in
trace order**. What does *not* parallelise is the fold inside one chunk — `mul` is not
commutative, by design. So the parallelism is: across programs (free), across cells (free), across
ordered chunks of one cell (joinable). That is the constraint the kernel in §4.5 must respect, and
the reason a naive atomic reduction is wrong here.

**No floats.** Nothing in this path is `f32`. The `pythagorean48-codes` `to_f32`/`from_f32`
helpers and any tolerance-based holonomy check are excluded wherever exact matching is the claim.

### 3.3 The address: four coordinate words with guard bits

`pi(s) = (T, F, W, O)` (`flux-holonomy/src/quotient.rs`, R8): `T` = the sum over declared
conserved registers, `F` = fuel, `W` = winding, `O` = the output coordinates. The address is
**four `u64` words, one per coordinate, plus one `u64` flags word**:

```
addr = [ T_word, F_word, W_word, O_word, flags ]     // 40 bytes per step
coordinate word: bits 0..55  = value + 2^55   (offset binary, exact, no truncation)
                 bits 56..62 = reserved, MUST be zero (non-zero = malformed)
                 bit  63     = GUARD: set when the coordinate left its declared range
flags:           bit 0 overflow (sticky), bit 1 out-of-range, bit 2 malformed
```

**Why per-word and not one packed integer.** `T` is a *sum* of up to 8 `i32` registers, so it
needs 40 bits, not 32; three more `i32` coordinates need 32 each. A single 64-bit packed address
cannot hold `40 + 32 + 32 + 32 = 136` bits without narrowing a coordinate, and narrowing is
exactly the truncation this design forbids. A 128-bit packing needs 128-bit arithmetic on the GPU
(no native `u128`) and interleaved guard bits to stop a field bleeding into its neighbour. The
per-word layout costs 40 bytes instead of 16 and buys: no field ever straddles a word, so §3.6's
decode cannot bleed **by construction**, and the kernel uses only `u64` add/sub/compare. The
packed-`u128` variant is built **only if** the size measurement says 16 bytes per step matters;
the prediction is that it does not, since a 40-instruction program already costs 26.5 us.

**Guard bits are for range, not for hashing.** A coordinate leaving its declared range sets bit 63
of its word and bit 1 of `flags`; the address is then **invalid** and the step goes to the
**marked overflow cell** — a distinguished record in the buffer, never a wrapped number. A
difference is decoded only when all guard bits are clear. There is no modular arithmetic in the
address at all.

**The overflow cell.** One reserved record per program, written when any guard bit is set or the
trace exceeds L_MAX, carrying `(step index, which coordinate, the offending value)`. The GPU
kernel writes the same record at the same index for the same input — part of K5, not an
afterthought.

### 3.4 How loop closure is decided

A loop is closed at a back edge when **both** hold: (1) the address at the head equals the address
at the back edge field by field with guard bits clear, and (2) the per-cell monoid value at the
head equals the value at the back edge. Address equality alone is **not** closure — the fleet's own
warning, in its own words (`/tmp/si-originals-readmes/pythagorean48/README.md`, R9): *"`Trail::closed`
is about facing, not place"*, and *"walk 10, 1, 1 and 1 steps with quarter turns between: you face
as before, 9 steps from home"*. A loop can return to the same `(T,F,W,O)` while the cells
underneath were written in a different order. The monoid is what makes the second condition
checkable without re-running.

### 3.5 How commutativity is decided

`A` and `B` commute **iff** for every cell `mul(A_cell, B_cell) == mul(B_cell, A_cell)` **and**
the address difference in both orders is zero with guard bits clear. `c` counts write-before-read
pairs weighted by read tag; `e` counts write-order pairs weighted by write tag. Swapping changes
`c` and `e` exactly when order matters. R1: 19,805 of 19,805 true shuffles caught with reads
tagged, 0 missed.

### 3.6 How the address difference decodes — the pinpointing claim, precisely

For steps `i` and `j` with guard bits clear, `Δ = addr_j − addr_i` is a **per-word checked
subtraction**, and each word decodes to one signed coordinate delta:

```
ΔT = (T_word_j − 2^55) − (T_word_i − 2^55)      // which coordinate moved, and by how much
ΔF, ΔW, ΔO likewise
```

**When two coordinates move at once**, both deltas are exact and independent — the whole reason for
the per-word layout. In a packed integer a simultaneous move can be misread as one large move in a
single coordinate if any field bleeds; here there is nothing to bleed into. The report is a
4-tuple of signed deltas plus the step indices.

**The honest limit.** The address difference names a **coordinate**, not a **step**. The step comes
from the monoid's `t` and the trace index carried alongside — and the plain tracker names a step
too. So the claim is *exactness of the coordinate delta*, not superiority of the pinpoint.

### 3.7 The "one plane of addresses" claim

**Which plane.** With the corpus manifest (four conserved registers, `total = 20`), the plane is
the set of addresses whose `T` word decodes to exactly 20, with `F`, `W`, `O` free. A
hyperplane in the four coordinate words — not a lattice plane, not a tiling.

**Provable.** If the address is computed at every executed step and every step after
initialisation is checked, then a program that leaves the plane at any step is detected: `T` is a
field of an exact integer word and the comparison is exact. That is a statement about the check,
and it holds.

**Not provable — the open question.** Whether the per-step check catches **the 48 restored breaks**
is a different claim and needs its own test:

* The 48 are breaks **repaired before the halt** (`Variant::InvariantRestored`, R8). An at-the-halt
  check cannot see them; both the sheaf's constraint edge and `plain_testing` check at the halt,
  which is why both miss all 48.
* A per-step check sees them **iff** the break happens at a step the check examines. The harness's
  guard (`ever_broken`) only starts judging *once every conserved register has been written at
  least once* — before that the total is legitimately partial. **If any of the 48 lands before
  initialisation completes, the per-step check suppresses it and misses exactly the cases it was
  built for.** That is the sharpest falsification available, and why K7 is a measurement, not an
  assumption.
* The same guard is what keeps leakage down: a naive per-step check fires on C0 and C3 during
  initialisation and would blow the 0.05 ceiling. **Leakage must be re-measured with the per-step
  check on**, at the same operating point, or a 48/48 number means nothing.

**Fairness, as a requirement and not a footnote.** The plain per-step assertion (`ever_broken`) gets
the same chance at the 48, on the same traces, with the same guard, and its result is reported
beside the geometric one. P7 predicts both catch 48/48 — so geometry gains **nothing** on the 48;
the win, if any, is that the per-step remainder is computed inside the same pass as the monoid and
is therefore free.

### 3.8 Plain packed layout versus Morton layout

Morton interleaves the bits of the four coordinate words into one word. It is **rejected for the
verdict path** for a precise reason: you cannot subtract two Morton codes and read off per-coordinate
deltas. The decode needs **masked subtraction** — de-interleave each coordinate with a mask and a
shift before subtracting — which costs more than the per-word subtraction and reintroduces the bleed
§3.6 exists to prevent.

What locality could Morton buy? Only if neighbouring cells were touched together. Here the cells are
4–64 registers/addresses touched in trace order, and the whole working set fits in L1d (896 KiB
across 14 instances, R2). **P8 predicts Morton buys nothing measurable.** Measured, if anyone
insists: (a) CPU — cache-miss counts and ns/event for both layouts on the same corpus; (b) GPU —
achieved memory throughput and ns/program at the same batch. Within noise ⇒ dropped, and said so.

### 3.9 No hashing, and the fiber

**No hashing anywhere in the address or the detector** — not a hash, not a digest folded into the
address. `shard-sum` is an order-free additive digest built on `mix32`: a hash, and order-free **by
construction**, which disqualifies it twice over. Rejected, not reused (§7).

**The fiber stays as the cell's contents.** Scratch registers, the FP file, `pc`, `sp`, `flags`
and memory layout never enter the address or the monoid; they stay in the cell record as data. Loop
closure and commutativity are decided on the quotient and the monoid; the fiber is what makes a
reported defect checkable without re-running.

### 3.10 Existing systems: reused and rejected

Reused: the `pi = (T,F,W,O)` projection and its manifest (`flux-holonomy`); the trace record
(`flux-trace`); `ever_broken` and the independent label harness (`flux-mutate`);
`flux-fracture`'s independent-block split as the shape of the CPU work partition. Rejected, with
reasons: `shard-sum` (hash, order-free by construction); `constraint-theory-core::golden::Cell`
(an exact *direction* cell on a sphere whose `parent()` is the coarser answer — the coarsening is
the opposite of what a linear coordinate delta needs); `eisenstein` (exact 2D hex coordinates; the
quotient here is four independent integers, not a hex lattice); `fleet-cell` and `quilt-raw`
(string addresses derived from content digests — no arithmetic; `quilt-raw` has no address scheme at
all, grep for "address" returns nothing); `seam-ledger`'s Hodge split (localises a leak to a seam in
a flow matrix — a different computation from a coordinate delta, and its `Noul` is an `f64`
tolerance); `pythagorean48-codes` (`f32` conversions and a `serde` dependency: the first breaks
exactness, the second breaks the zero-dep law); the Penrose address (an aperiodic 5D→2D
cut-and-project space whose point is that positions are *not* translation-equivalent — this design
needs the opposite, a linear translation-covariant coordinate system).

## 4. The CPU/GPU split and the memory model

### 4.1 The split

The 14 CPU cores run the branchy programs and write **one shared buffer** of recorded traces; the
GPU scores many traces **in place, with no copy**. The CPU never scores; the GPU never interprets.
The buffer is one `mmap`'d region: one fixed-width record per (program, step), the per-cell monoid
records, and one overflow record per program.

### 4.2 The comparison grid — nine cells, not three

| | one core | 14 cores | GPU |
|---|---|---|---|
| **G1** geometry (monoid + address + per-step remainder) | yes | yes | yes |
| **P1** plain last-writer tracker (full) | yes | yes | yes |
| **P2** plain last-writer per cell only | yes | yes | yes |
| **S1** plain struct compare on the same data | yes | yes | yes |

Casey's rule: *swapped replays also run well in parallel and could erase the speed lead.* So plain
testing gets all three configurations too, and the speed baseline is a plain struct compare on the
same data. A GPU number compared only against a single-threaded CPU number is not a result.

### 4.3 Shared memory versus explicit copy — two implementations, both measured

* **A (no copy):** one `mmap`'d buffer; the CPU writes records; the kernel is launched on the same
  virtual addresses and reads them in place.
* **B (explicit copy):** the CPU writes ordinary memory; `cudaMemcpyAsync` into a device allocation
  precedes the kernel.

Same integers, different transport. P6 predicts A is not slower than B on Thor, because device
memory, host memory and unified memory are all the same physical SoC DRAM. If A is slower, the
premise of the GPU path is wrong on this hardware (§6.3).

### 4.4 What "in place, no copy" requires — guarantees versus unverified

Quoted from NVIDIA's documents (R11):

* CUDA for Tegra 13.5, Table 1: *"Pageable host memory | Cached | Cached if
  cudaDeviceProp::pageableMemoryAccess is 1, else not directly accessible"*.
* CUDA for Tegra 13.5: *"On platforms that have cudaDeviceProp::pageableMemoryAccess as 1 for the
  iGPU device, GPU L2 caching is enabled for system allocations created via mmap() or malloc() that
  can be accessed directly on the GPU without calling any CUDA APIs to register memory."*
* CUDA for Tegra 13.5: *"...the UVM driver can decide to enable GPU L2 caching with full coherency
  for allocations created with cudaMallocManaged() with certain hints. However, on these platforms,
  the UVM driver currently only selects IO coherency and does not provide a way to use Full
  coherency."*
* CUDA for Tegra 13.5: *"For unified memory the physical pages are not mapped after alloc. GPU and
  CPU page faults can be handled as they come ... Currently, the UVM driver only selects GPU uncached
  and IO coherent mappings, so once mapped it behaves same as Pinned memory."*
* CUDA for Tegra 13.5: *"On Tegra, using unified memory in applications requires additional coherency
  and cache maintenance operations during the kernel launch, synchronization and prefetching hint
  calls."*
* CUDA for Tegra (13.0/13.4): *"Full Coherency is supported on Tegra devices starting with Thor
  SoC."*
* NVIDIA blog, CUDA 13.0 for Jetson Thor: *"Starting with CUDA 13.0, Thor-based Jetson platforms will
  support Unified Virtual Memory (UVM) and full coherence ... On Jetson Thor platforms,
  cudaDeviceProp::pageableMemoryAccessUsesHostPageTables is set to 1 ... The GPU access to this
  CPU-cached memory is also cached on GPU, with full coherence managed by the hardware
  interconnect."*
* CUDA Programming Guide 2.6: *"cudaDevAttrPageableMemoryAccessUsesHostPageTables — Indicates the
  mechanism of CPU/GPU coherence: 1 is hardware, 0 is software."*
* NVIDIA/warp design note (third-party measurement, not a guarantee): *"On a Thor development kit
  tested with CUDA 13.0, the GPU can directly access ordinary system allocations (malloc, anonymous
  mmap, and file-backed mmap) ... but CPU direct access to cudaMalloc memory is still not
  supported."*

**Consequence for this design.** The preferred no-copy path is **plain `mmap`'d pageable host
memory read directly by the GPU**, *not* `cudaMallocManaged`: on Thor the UVM driver currently gives
managed allocations GPU-uncached IO-coherent mappings, pages are not mapped after allocation, and
the appnote says it "does not provide a way to use Full coherency" for them. Hardware coherence
removes hand-flushing of CPU caches; it does **not** remove the synchronisation point, so every
launch is bracketed by a stream synchronisation.

**Coherent is not fast.** Nothing above promises bandwidth; the caveats are about cache maintenance
at launch/sync and about page population. That is why §4.3 measures A against B.

**Unverified:** (a) the attribute values on *this* box — no CUDA program was run, so
`pageableMemoryAccess`, `pageableMemoryAccessUsesHostPageTables`, `concurrentManagedAccess`,
`hostNativeAtomicSupported`, `directManagedMemAccessFromHost` are **not measured**; (b) whether
GPU L2 caching engages for our buffer; (c) **non-temporal stores and CPU cache flush** — I searched
the appnote for "non-temporal" and "flush" and found **nothing**; (d) first-touch page-fault cost.

### 4.5 What the kernel computes, at the integer level

One thread per (program, cell). It walks that cell's event list **in trace order**, folding `mul`
with checked `u64` arithmetic, and writes `(w: u32, t: u32, r: u64, c: u64, e: u64)`; a second
pass computes the address words and the per-step remainder. No floats, no `u128`, no atomics on
the monoid (the fold is ordered), no hashing.

**Why it must equal the CPU bit for bit:** the operation set is `u32`/`u64` add, multiply,
compare, shift — exact and identical on ARM and Blackwell; no reassociation (fold order fixed by the
trace), no cross-thread reduction, no undefined behaviour, because overflow is checked rather than
wrapped. K5 tests it on every program including the overflow cell and the out-of-range case.
Precedent on this box: `shard-sum`'s CUDA port pins a vector a Thor GPU reproduced exactly against
x86. The discipline is reused; the digest is not.

### 4.6 The sweep

| axis | values |
|---|---|
| length `L` (steps) | 16, 40, 64, 256, 1,024, 4,096 |
| batch `B` (programs) | 1, 16, 64, 256, 1,024, 4,096, 16,384, 65,536 |
| cells `C` | 4 (the corpus) and 64 (stress) |

Predicted crossover (P5): the GPU starts to win at **B ~ 4,096 at L = 64**, and B* falls as L rises.
Below it, launch and sync cost dominate; above it, the GPU's per-program work is the same
fixed-size scan the CPU does, so the win is a constant factor, not a complexity change. **K3 kills
the GPU path if no crossover exists at B <= 65,536 for any L in the grid.**

---

## 5. The measurement protocol

### 5.1 Artifacts

All under `/tmp/m4/`: `attr.json` (device attributes), `equality.json` (K5), `timings.csv`
(one row per repetition, with loadavg and GPU state), `discarded.jsonl` (every discarded run and
why), `summary.md` (the numbers, in house voice).

### 5.2 Commands, in order

```
# M0  which plain variant is the fair competitor (CPU, seconds)
python3 /home/caseydigennaro/projects/mcode-steer-order-address-check.py

# M1  corpus, digest, existing five numbers (CPU)
cd /tmp/fg-holonomy && cargo test --release --test section_7_6 -- --nocapture
cd /tmp/fg-holonomy && cargo test --release --test determinism -- --nocapture
cd /tmp/fg-holonomy && cargo test --release --test label_soundness -- --nocapture

# M2  per-step remainder vs plain per-step assertion, on the 48 (CPU)
cd /tmp/fg-holonomy && cargo test --release --test m4_restored -- --nocapture

# M3  CPU timings, one core and 14 cores, four implementations, six lengths
cd /tmp/fg-holonomy && cargo run --release --bin m4-bench -- --impl all --cores 1  --lengths 16,40,64,256,1024,4096 --reps 30
cd /tmp/fg-holonomy && cargo run --release --bin m4-bench -- --impl all --cores 14 --lengths 16,40,64,256,1024,4096 --reps 30

# M4  GPU: queued, short, successor added FIRST
~/gpu-queue/gpuq add --lane geometric-turn \
  --name "M4 successor: equality check, batch 4096, length 64" \
  --cmd "cd /tmp/fg-holonomy && ./target/release/m4-gpu --mode equality --batch 4096 --length 64"
~/gpu-queue/gpuq add --lane geometric-turn \
  --name "M4: device attributes + GPU/CPU equality, batch 1024, length 64" \
  --cmd "cd /tmp/fg-holonomy && ./target/release/m4-gpu --mode attrs,equality --batch 1024 --length 64"
```

The successor is added first because a finite job starts only when another job is queued behind it.
**Open question (§8):** the queue README says *"Only work already named by an existing lane belongs
here"*; `geometric-turn` is a new lane and needs Casey's word before the first `gpuq add`.

### 5.3 The contamination rule — the critical part

A GPU timing counts **only** if all three hold, sampled immediately before and after the timed
region: (1) `~/gpu-queue/status.json` shows `running.id` equal to **my** job id; (2)
`nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv` lists **only** PIDs
that are mine or my job's children; (3) `gpu_util_pct` before launch is attributable to my own
previous work (<= 15% if nothing of mine is running).

**Right now all three fail**: `running` is `null` while `gpu_util_pct` is 97%, and four foreign
processes hold ~17 GB (R4, R5). No timing taken today would count, and none is reported. Every
discarded run goes to `/tmp/m4/discarded.jsonl` with its reason and samples; nothing is silently
dropped.

### 5.4 CPU timings

Every timing records `/proc/loadavg`. A run is discarded if 1-minute loadavg >= 8 (fleet rule) or
if another `cargo` is running (one cargo at a time).

### 5.5 Repetitions and statistics

30 repetitions per (implementation, cores, length, batch). Reported: median, min, max, IQR, and a
paired bootstrap 95% CI on the ratio to the fair plain competitor. A cell whose CI straddles 1.0 is
reported as **no difference**, never as a win. The first 3 warm-up repetitions are discarded and
recorded as such.

### 5.6 Digest and pinning discipline

`SEED = 0x5CA1_AB1E_0000_0002`, `PER_CLASS = 125`, `CORPUS_TOTAL = 1000` are pinned constants
(`src/pins.rs`) and are not changed by this design. The corpus digest is checked against an
**independent implementation** — a separate Python walk of the generator's output sharing no code
with the crate — not only against `tests/determinism.rs`. If the two disagree, every number is void.

---

## 6. What could kill this

1. **The address adds nothing a plain struct compare does not.** K1/K4: G1's ns/event is within
   noise of S1's, and 32 B/cell is not smaller than the plain tracker's at any length. The algebra
   is then decoration on a memcmp.
2. **The GPU never wins at a realistic length.** K3: no (L, B) point beats the best CPU
   configuration by 1.25x at B <= 65,536.
3. **The coherent path is slower than an explicit copy** (§4.3, A > B). That makes the no-copy
   premise wrong on this hardware whatever the kernel does.
4. **The per-step remainder does not catch the 48.** K7: fewer than 48/48 because a restored break
   lands before initialisation completes and the guard suppresses it — or leakage rises above 0.05
   once the per-step check is on. Either way the pause stands.
5. **Parallelised plain testing erases the lead.** K2: 14-core P1 matches or beats 14-core G1. The
   failure Casey named, and the most likely one.
6. **The plain tracker already matches detection with fewer false alarms** (19,805 vs 19,805 caught;
   2,854 vs 3,747 false alarms on adjacent swaps), so the idea can only live on speed or size. If
   K1–K4 fail it dies there, and the document says so.
7. **The GPU is too busy to time honestly.** If §5.3 can never be satisfied, the honest output is
   *"no GPU number could be taken"* — K3 undecided, not passed.
8. **The device attributes are not what the blog says.** If `pageableMemoryAccess` is 0 here,
   implementation A is impossible as written and the no-copy path needs registration, which changes
   the cost model.

---

## 7. Reuse map

| what exists | where | reused? | why / why not |
|---|---|---|---|
| `pi = (T,F,W,O)` + manifest | `/tmp/fg-holonomy/crates/flux-holonomy/src/quotient.rs` | **yes** | It is the address's four coordinates, laws already written |
| trace record | `/tmp/fg-holonomy/crates/flux-trace/src/` | **yes** | The workload is a recorded trace; no re-execution |
| `ever_broken` + label harness | `flux-mutate/tests/harness/machine.rs` | **yes** | The fair plain per-step baseline for the 48, and the label oracle |
| `Variant::InvariantRestored` | `flux-mutate/src/corpus.rs` | **yes** | Names the 48; the class already exists |
| `flux-fracture` blocks | `/tmp/oc/vendored/flux-fracture/src/{graph,coalesce}.rs` | **partly** | The block split shapes the CPU work partition; its OR-of-masks `Coalescer` is **not** used — the monoid join is ordered |
| `shard-sum` 0.1.1 + CUDA port | registry `shard-sum-0.1.1/` | **no** | A hash (`mix32`) and order-free by construction: it cannot see order, and hashing is forbidden in the address. `tests/thor_vector.rs` is reused as *precedent* that a bit-exact CPU/GPU integer kernel ran on this box |
| `constraint-theory-core::golden::Cell` | registry `...-0.3.4/src/golden/cell.rs` | **no** | Exact and integer, but it addresses a *direction* and `parent()` coarsens — the opposite of a linear coordinate delta |
| `eisenstein` 0.3.1 | registry | **no** | Exact 2D hex coordinates; the quotient is four independent integers |
| `seam-ledger` Hodge + judgment | `~/repertory-bridge/crates/seam-ledger/src/` | **no** | Localises a leak to a seam in a flow matrix — a different computation; `Noul` is an `f64` tolerance, excluded where exactness is the claim |
| `fleet-cell` addresses | `~/fleet-cell/src/cell.rs` | **no** | String addresses from content digests; no arithmetic |
| `quilt-raw` / `quilt-mhs` | `~/groksetup/quilt-repos/quilt-raw`, registry | **no** | `quilt-raw` has no address scheme at all (grep for "address" returns nothing); `quilt-mhs` is a device bridge |
| Penrose address paper | `~/papers-ship/white-papers/23-Penrose-Address.md` | **no** | Aperiodic 5D->2D cut-and-project space whose point is that positions are *not* translation-equivalent; this design needs the opposite |
| `pythagorean48` Trail/Spot | `/tmp/si-originals-readmes/pythagorean48/README.md` | **as a warning** | *"Trail::closed is about facing, not place"* — cited in 3.4, not imported |
| `pythagorean48-codes` | `/tmp/oc/vendored/pythagorean48-codes/src/lib.rs` | **no** | `f32` conversions break exactness; `serde` breaks the zero-dep law |
| `hnf-lattice`, `settle-tape`, `plato-address` | — | **not found** | Not on this box (R10). No API invented; the lattice idea (a remainder outside the allowed-moves lattice naming the broken law) is a candidate for a *later* design |

---

## 8. Open questions

1. **The CUDA device attributes on this box are unmeasured.** No CUDA program was run; §4.4 is
   documentation. The first queued job measures them before anything depends on them.
2. **Non-temporal stores and CPU cache flush are undocumented in what I read.** I searched the Tegra
   appnote for both and found nothing.
3. **Whether GPU L2 caching engages for our `mmap`'d buffer** — the appnote describes the platform,
   not our buffer.
4. **The queue's lane rule.** `gpuq add` needs a lane; `geometric-turn` is new and needs Casey's
   word.
5. **The restricted degeneracy figure** in the receipt was not read; M1 prints it. Nothing here
   depends on it, but K7's 48/48 does.
6. **Whether a restored break can land before initialisation completes.** This decides K7 and can
   only be answered by running M2.
7. **Whether P2 matches P1's detection.** If it does, the fair competitor is far cheaper and G1 is
   probably dead on K1. M0 answers it.
8. **The summed-address claim (0 of 20,000 swaps noticed) was accepted, not re-run** — R1's script
   does not implement it.
9. **Nothing here was measured.** Every performance statement is a prediction. The only numbers are
   R1's reproduction, the receipt's quoted figures, and the hardware and queue state in §0.

