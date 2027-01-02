# generated 2027-01-01T21:07:03Z -- capture header added by scripts/fix-receipt-headers.py; the capture below is untouched
# residency-heat — the residency heat, extracted into a zero-dependency crate

*2027-01-01 · lane `lanes.repertory.residency-heat` · machine `thor` · status: **PR open, unpublished***

---

## CLAIM

**The residency heat is now a zero-dependency Rust crate with an open pull
request, and it is proved equivalent to OpenConstruct's original
implementation on the original's own fixtures, on every window length over
them, over 4,000 generated traces, and over a non-finite quality — and it
serves a second substrate, the wardrobe.**

`PROVEN` · *Evidence:* `SuperInstance/residency-heat` PR
<https://github.com/SuperInstance/residency-heat/pull/1>, CI run 53199293330
(all five jobs `pass`), local log
`/home/caseydigennaro/fleet-handoff/reports/residency-heat-verification.txt`.

The deliverables:

| what | where |
|---|---|
| repository (public) | <https://github.com/SuperInstance/residency-heat> |
| branch | `feat/extract-residency-heat` @ `bc5baf7` |
| pull request (**open**, not merged) | <https://github.com/SuperInstance/residency-heat/pull/1> |
| CI | `.github/workflows/ci.yml` — 5 jobs, all `pass` |
| crate | `residency-heat` v0.1.0, Apache-2.0, **zero runtime dependencies** |
| report | this file |
| tape cell | `lanes.repertory.residency-heat` (ingested into the fleet tape) |

---

## EVIDENCE

### The crate

`SuperInstance/residency-heat`, created public at
<https://github.com/SuperInstance/residency-heat> (initially a README stub
on `main`, so the pull request has a base to open against).

```
$ cargo tree --edges normal
residency-heat v0.1.0 (/home/caseydigennaro/residency-heat)

$ bash scripts/check-zero-deps.sh
RESULT: ok=zero_runtime_dependencies          # exit 0
```

**Zero-dependency failure proof** (the gate is worthless if it cannot fail):

```
$ # with `serde = "1"` added to [dependencies]
$ bash scripts/check-zero-deps.sh
FAIL: runtime dependencies appeared in the dependency graph:
residency-heat v0.1.0
serde v1.0.230
serde_core v1.0.230
FAIL: [dependencies] declares serde = "1"
RESULT: fail=runtime_dependencies             # exit 1
$ # manifest restored
$ bash scripts/check-zero-deps.sh
RESULT: ok=zero_runtime_dependencies          # exit 0
```

The three dev-dependencies (`serde`, `serde_json`, `sha2`) exist only so that
the vendored oracle file compiles unchanged; they are never runtime
dependencies, and the gate above proves it.

### The tests — 50 passed, 0 failed

`cargo test --locked`:

| binary | tests | whose |
|---|---|---|
| `src/lib.rs` (unit) | 3 | ours — the window rule, the NaN-propagating minimum, the margin helpers |
| `tests/differential.rs` | 14 | **3 ours** (the oracle comparison) + **11 the oracle's own**, run inside this suite |
| `tests/discrimination.rs` | 12 | ours — one per state transition, each of which fails if the classifier is broken |
| `tests/ported_fixtures.rs` | 7 | ours — the original's fixtures, ported |
| `tests/properties.rs` | 7 | ours — determinism, totality, bounded confidence, no `unsafe`, oracle provenance |
| `tests/wardrobe.rs` | 7 | ours — the second substrate |
| doctests | 1 | ours |

**39 tests are this repository's own; 11 are the oracle's own tests, running
unmodified inside this suite; 1 is a doctest.** 50 in the binaries, 51 with
the doctest.

```
$ cargo test --locked
   test result: ok. 3 passed; 0 failed  (src/lib.rs)
   test result: ok. 14 passed; 0 failed (tests/differential.rs)
   test result: ok. 12 passed; 0 failed (tests/discrimination.rs)
   test result: ok. 7 passed; 0 failed  (tests/ported_fixtures.rs)
   test result: ok. 7 passed; 0 failed  (tests/properties.rs)
   test result: ok. 7 passed; 0 failed  (tests/wardrobe.rs)
   test result: ok. 1 passed; 0 failed  (doc-tests)
```

### The oracle — and how it was used

The oracle is OpenConstruct's own implementation, at
`crates/openshell-construct/src/residency.rs`, revision
`b47ef7966134c80b48bf34b06918ca82b1943d1c` of
<https://github.com/SuperInstance/OpenConstruct> (read from a fresh shallow
clone at `/tmp/oc-oracle`; **the repository was not modified**).

It is **vendored byte-for-byte** as `tests/oracle/residency.rs`:

```
$ sha256sum tests/oracle/residency.rs
ee7da81b9a4333130e6697d5bcea9b8f299ac01a6886e9cdaefa1a7a88c643b2
$ wc -l tests/oracle/residency.rs
529
$ curl -sSfL https://raw.githubusercontent.com/SuperInstance/OpenConstruct/b47ef79.../crates/openshell-construct/src/residency.rs | cmp - tests/oracle/residency.rs
   # (no output: identical)
```

**Why vendored rather than depended on.** Cargo rejects a single dependency
that names both `git` and `path`:

```
error: failed to parse manifest at `Cargo.toml`
Caused by:
  dependency (openshell-construct) specification is ambiguous. Only one of `git` or `path` is allowed.
```

and the upstream package is *not* at the root of its repository (it is
`crates/openshell-construct` inside a virtual workspace), so a git dependency
cannot name it either. The alternatives were a path dependency — which would
make this repository unbuildable for anyone who has not cloned OpenConstruct
next to it — or vendoring.

**Vendoring is therefore proved, not trusted, twice:**

1. `tests/properties.rs::the_vendored_oracle_is_the_pinned_upstream_file`
   checks the sha256, the 529-line count and the SPDX header of the vendored
   file; and
2. the CI job **`oracle-is-upstream`** re-downloads the file from the pinned
   upstream revision and **diffs it byte-for-byte**. It passed in CI
   (6s).

**How the oracle was used.** `tests/differential.rs` builds the oracle's own
`WalkRecord` type from the same fixtures and calls the oracle's own `heat()`,
then compares **state and anomaly flag** with the extracted crate's reading:

- `the_ported_fixtures_agree_with_the_oracle` — the original's warm /
  cooling / cold / anomaly / known-road / empty fixtures, at **every** window
  length from 0 to `len + 2` and at `usize::MAX`.
- `a_non_finite_quality_agrees_with_the_oracle` — a NaN link quality. The
  oracle propagates it into the variance and reads the room `Cooling`; the
  extraction does the same.
- `a_generated_sweep_agrees_with_the_oracle` — **4,000 generated traces**
  (cold rooms, warm rooms, random rooms) read at every window length:
  tens of thousands of comparisons, all agreeing. The test asserts the sweep
  was **not vacuous** — it requires at least one warm, one cooling, one cold
  reading and at least one anomaly, or "the two agree" would be a statement
  about one state only.

### The discriminating tests

`tests/discrimination.rs` holds one test per state transition, each of which
**fails if the classifier is broken** — it removes or bends exactly one
ingredient and asserts the reading moves:

| test | breaks if |
|---|---|
| `warm_reading_depends_on_the_quality_variance_criterion` | the variance criterion is ignored |
| `warm_reading_depends_on_the_default_label_criterion` | the default-label fraction is ignored |
| `warm_reading_depends_on_the_rhythm_criterion` | the rhythm criterion is ignored |
| `cold_reading_depends_on_the_quality_variance_criterion` | the variance criterion is ignored (cold side) |
| `cold_reading_depends_on_the_default_label_criterion` | the default-label fraction is ignored (cold side) |
| `cold_reading_depends_on_the_rhythm_criterion` | the rhythm criterion is ignored (cold side) |
| `the_anomaly_needs_a_label_the_prefix_has_not_seen` | the novelty test is dropped |
| `the_anomaly_needs_a_sustained_cold_prefix` | the sustained-cold rule is dropped |
| `the_window_selects_the_tail` | the window is ignored |
| `the_thresholds_are_overridable_at_the_call_site` | the thresholds are hard-coded |
| `the_default_label_is_the_callers_word` | the default label is hard-coded |
| `the_confidence_is_zero_on_a_threshold_and_rises_past_it` | the confidence margin is wrong |

### The second substrate

`tests/wardrobe.rs` proves the crate is not a room-shaped mechanism wearing
a generic name: a cold wardrobe (one costume, one fit, one interval) reads
cold; a cooling wardrobe (mostly the pinned costume, the fit barely moving)
reads cooling; a warm wardrobe (many costumes, swinging fit, worn against
need) reads warm; a novel costume against sustained cold is the anomaly; a
known costume is not; and the signal carries the gap since the previous use.

### CI

<https://github.com/SuperInstance/residency-heat/actions/runs/53199293330> —
`completed / success`, 32s. Jobs:

| job | result |
|---|---|
| `fmt + clippy` (`cargo fmt --all --check`, `cargo clippy --all-targets --locked -- -D warnings`) | **pass** (13s) |
| `build` (`cargo build --locked --all-targets`) | **pass** (21s) |
| `test` (`cargo test --locked`) | **pass** (24s) |
| `zero runtime dependencies` (`bash scripts/check-zero-deps.sh`) | **pass** (6s) |
| `the oracle is upstream, byte for byte` (download the pinned upstream file, `diff -u`) | **pass** (6s) |

(GitGuardian Security Checks also ran and passed; that is the repository's
pre-existing app, not a job in this workflow.)

---

## REASONING

### The public API, in one paragraph

`residency-heat` exposes a small, honest surface: **`HeatState { Warm,
Cooling, Cold }`** with a `label()`; **`Observation { label: String,
quality: f64, interval: Option<u64> }`** — one observation of a substrate's
trace, carrying which channel it arrived on, how good it was, and how long
since the previous one — with a checked constructor `Observation::new(..)`
that refuses a non-finite quality with the error enum
`SignalError::NonFiniteQuality`; **`HeatReading { state: HeatState,
confidence: f64, novel_label_detected: bool }`** — a *reading*, not a verdict:
the temperature, how decisively it was read (a relative margin in `[0.0,
1.0]`, never a probability), and whether a novel label arrived against flat
sediment; **`HeatThresholds`** — the eight RFC 0004 thresholds, each named
for what it means, with `Default` = the original's values and every one
overridable; **`HeatConfig { default_label: String, thresholds:
HeatThresholds }`** — which channel is "the default one" (the caller's own
word) and on which thresholds, built with `with_default_label` and
`with_thresholds`; and the pure, deterministic, panic-free classification
itself, **`heat(observations: &[Observation], window: usize, config:
&HeatConfig) -> HeatReading`**. Two **substrate adapters** ship with it:
`substrates::room_walks` (a room's `walks/2` arrivals) and
`substrates::wardrobe` (a wardrobe's costume uses). Nothing else is public,
and nothing in the core knows about rooms, walks, LoRAs, costumes or
timeouts.

### Design question 1 — what is the signal?

**One signal, three fields: `label`, `quality`, `interval`. Not two signals
and a trait.**

The original classifier reads three things from a window of walks: the
variance of the link quality, the fraction of arrivals on the default road,
and the rhythm (the coefficient of variation of the inter-arrival gaps). The
anomaly rule reads a fourth: whether the last road was ever seen.

Those four questions are substrate-independent. "Which channel did this
arrive on" is a road in one substrate and a costume in the other. "How good
was it" is a link quality in one and a fit in the other. "How long since the
last one" is a timestamp gap in both. The *labels* differ; the *questions*
do not. A trait would have added a layer of indirection without adding a
single fact, and a generic trait object would have cost the caller the
ability to see the numbers.

The one genuinely substrate-specific thing — the name of the default channel
— is a **caller-supplied string**, not a type: `HeatConfig::default_label`.
The room says `"local"`; the wardrobe says whatever its pinned costume is
called. `HeatConfig` deliberately has **no `Default` impl**, because there is
no honest universal default label; the absence is documented in the type.

The wardrobe's own vocabulary is recency, use frequency and budget pressure.
Recency and use frequency *are* in the trace (the interval, the density).
Budget pressure is **not** a field, on purpose: the RFC's rule is that
"subtext is observed, not declared", so a pressured wardrobe must show up as
a **metronomic** rhythm, which the core reads as the cold rhythm it is. A
caller who wants pressure to move the reading harder supplies tighter
thresholds; nobody may declare the pressure itself.

### Design question 2 — what does the OpenConstruct code lose in extraction?

Line by line, `crates/openshell-construct/src/residency.rs` (529 lines):

| upstream | fate |
|---|---|
| `HeatState`, `HeatReading`, `heat()`, `classify()`, `novel_road_against_cold()`, `windowed()` | **mechanism** — comes out whole, arithmetic identical |
| the eight threshold constants | **mechanism** — kept verbatim, now named, documented, overridable |
| `WalkLog`, `GENESIS_CHAIN`, `append`, `verify`, `expect_chain_head`, `chain_links`, `record_bytes` | **room plumbing** — stays behind. The hash chain is the room's tamper-evidence, not the heat's business |
| `WalkRecord`'s serde derives, `arrival_meta` | **room plumbing** — stays behind |
| `LOCAL_ROAD = "local"` | becomes `HeatConfig::default_label` — the caller's word, not the crate's |
| `road`, `link_quality`, `ts` | become `label`, `quality`, `interval` |
| "walk", "road", "local", "Ensign", "room", "keeper" | neutral vocabulary: observation, label, default label, keeper |
| the RFC's `{state, confidence}` | the oracle never implemented `confidence`; the extraction does, as a documented margin |

Two deliberate widenings, both about not panicking: the oracle truncates an
inter-arrival gap to `u32` and `expect`s it to fit (it would panic on a gap
larger than ~136 years) — the extraction keeps the gap as `u64`; and the
oracle's `expect("window fits u32")` becomes a widening cast.

### Design question 3 — hysteresis and thresholds

**There is no hysteresis, and adding one would be wrong.** RFC 0004 defines
residency heat as "a pure function over a walks window", and the original
implementation is stateless: `heat(walks, window)` reads the window and
nothing else. A previous-state parameter would (a) change the mechanism,
(b) break the equivalence with the oracle that this lane's whole
verification rests on, and (c) quietly turn a *reading* into a *verdict* —
which the RFC explicitly refuses ("hold it without verdict"). Smoothing, if a
caller wants it, is the caller's to do, holding the previous reading.

The thresholds are **kept, not re-derived**: the eight RFC 0004 numbers are
the `Default` of `HeatThresholds`, each named for what it means and
documented with its upstream origin (`COLD_LQ_VARIANCE_MAX = 1e-4` →
`cold_quality_variance_max`, and so on). Every one is overridable at the
call site through `HeatConfig::with_thresholds`, and there is not one magic
number left in the middle of the function. The **boundary semantics were
preserved exactly**, including the strictness asymmetry the original had:
the warm rhythm comparison is `cv > 0.10` (strict) while every other
comparison is inclusive — `tests/discrimination.rs` pins that strictness.

### The confidence, since it is new

The oracle has no `confidence`; the RFC's implementation sketch names one.
The extraction supplies it as a **relative margin**, defined once and
documented in the type:

- each criterion gets a normalized margin against the threshold that decides
  the state — variance, default-label fraction and rhythm each have a warm
  side and a cold side, and the margin is the distance past the deciding
  threshold, scaled by that criterion's own natural range;
- a `Warm` or `Cold` reading reports the **smallest** of those margins —
  the weakest link decides how decisive the reading is;
- a `Cooling` reading reports how far the binding criterion falls short of
  warm *and* of cold, so a reading a hair from either state reports a low
  confidence;
- a window with fewer than two observations, or one carrying a non-finite
  quality, reports `0.0` — no margin evidence is not a guess.

It is a self-assessed margin, explicitly **not** a probability, **not** a
metric of productivity, and **not** a verdict: the cold-cell anomaly still
holds the state cold on purpose.

---

## COUNTER

**"The oracle is vendored, not depended on — a copy can drift."** Cargo
forbids one dependency from naming both `git` and `path` (the exact error is
quoted above), and the upstream package is not at its repository's root. The
alternatives were a path dependency — which would make the repository
unbuildable standalone — or vendoring. Vendoring is therefore *proved*:
a test checks the sha256, line count and SPDX header, and the CI job
`oracle-is-upstream` re-downloads the pinned upstream revision and diffs it
byte-for-byte. Drift fails CI, not a reviewer's memory.

**"Extracting splits a coherent crate and creates a second place to look."**
True, and the strongest argument against. The mitigation is that the
extraction is a pure function plus an enum — small enough that OpenConstruct
can depend on it and delete its copy, so there is one implementation, not
two. **This lane did not touch OpenConstruct**: it remains the oracle, and
modifying it would have moved the goalposts.

**"A confidence number is a made-up metric."** It is, and it is labelled as
one: a relative margin in `[0.0, 1.0]`, zero on a threshold, zero without
evidence, never a probability and never a score of worth. The alternative —
shipping the RFC's `{state, confidence}` with no confidence — would have
been a lie of omission.

**"The wardrobe adapter belongs in REPERTORY, not in the library."** The
*policy* mapping — which reading means "evict this first", what budget
pressure is worth, the seam-flow semantics — stays in REPERTORY. What ships
here is the signal adapter and its fixtures, because the brief requires the
crate to be *proved* to serve both uses rather than being a room-shaped
mechanism wearing a generic name. This is a conscious narrowing of the
decision document's NEXT item 3, and it is recorded here rather than buried.

**"`heat-spectral` should have been reused."** It should not. It is graph
heat diffusion and already has the fleet-graph equilibration job in the
guide's failure-mode table; giving one word two meanings would make that
table wrong.

**"Three dev-dependencies is a smell."** They exist for exactly one reason:
so that the upstream oracle file compiles *unchanged*. A hand-transcribed
oracle would have been fewer dependencies and a weaker proof. The
zero-dependency law is about **runtime** dependencies, and the gate enforces
that boundary in CI.

---

## NEXT

1. **Review, then decide about merging.** The PR is deliberately left
   **open**; merging is paused by standing instruction.
2. **Publishing is a separate decision.** Nothing was published to crates.io,
   npm or rubygems. `residency-heat` was measured free on crates.io during
   the design, but the name-collision surface has not been cleared.
3. **OpenConstruct may adopt the crate** and delete its own copy, turning
   the extraction into a move rather than a fork. Not done here.
4. **REPERTORY keeps the mapping** — wardrobe-to-distribution, seam-flow
   semantics, and the eviction-priority rule.
5. **A KB entry** for the extraction could be added under
   `~/fleet-kb/designs/` next to `heat-si-renyi-decision.md`; not done by
   this lane, which owned the code, the PR and this report.

---

## What I did NOT verify

- **The crate has never been published.** Nothing about crates.io, docs.rs, a
  release build of the published artifact, or downstream consumption is
  measured.
- **No MSRV job, and the MSRV floor was never exercised.** The manifest
  declares `rust-version = "1.85"` (the oracle's file and the dev-dependency
  tree need a modern toolchain), but `rustup` is forbidden on this machine,
  so `cargo +1.85.0 test` was never run and the floor is unproven.
- **The CI run is the only second-machine execution** of the
  `oracle-is-upstream` diff and of the zero-dependency gate. Everything else
  was verified on `thor`.
- **The wardrobe adapter has never seen a real REPERTORY trace.** Its
  fixtures were written for this crate; the mapping from an actual wardrobe
  event stream to `Observation` is unproven against production data.
- **`confidence` has no oracle.** It is new by construction; only its
  *definition*, its bounds, its monotonic behaviour and its determinism were
  tested, not its usefulness.
- **The generated sweep is not a proof of equivalence in general.** It is a
  strong finite check (4,000 traces × every window, ~60k comparisons) over a
  deliberately coarse ingredient space; it is not a formal argument.
- **The window's `usize::MAX` path and the oracle's `u32` gap truncation**
  diverge only for gaps above ~136 years; that divergence was reasoned about,
  not executed against the oracle.
- **No performance measurement** was taken; the crate is O(window) per read
  and was never benchmarked.
- **The `GitGuardian Security Checks` job** in the CI listing is the
  repository's pre-existing app, not something this lane configured or
  verified.