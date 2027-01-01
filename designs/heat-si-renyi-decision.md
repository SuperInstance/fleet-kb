# The heat / si-renyi verdict

*2027-01-01 · Casey: "you decide. if the fit is perfect, reuse, but if it's not
just-right, then we need to tailor make" · status: current*

The question as it reached root: the guide names two components with no repo of
their own — `heat` (the L4 residency heat, "Warm/Cooling/Cold wardrobe
priority") and `si-renyi` (the L2 wardrobe entropy). `si-renyi-entropy` 0.1.0
is already published and `heat-spectral` 0.2.1 exists. Reuse, or tailor?

---

## CLAIM

**Reuse `si-renyi-entropy`. Tailor-make the residency heat — by EXTRACTION from
OpenConstruct, not from `heat-spectral`.**

| component | verdict | what ships |
|---|---|---|
| `si-renyi` (L2 wardrobe entropy) | **REUSE** | the published `si-renyi-entropy` 0.1.0, with tests added and the wardrobe mapping kept in REPERTORY |
| `heat` (L4 residency heat) | **TAILOR-MAKE (extract)** | a new zero-dependency crate `residency-heat`, carrying OpenConstruct's state machine with the activity signal injected |
| `heat-spectral` | **LEAVE ALONE** | it already has a correct job — the fleet-graph equilibration diagnostic in the guide's failure-mode table |

`PROVEN` by reading the published sources and the implementing repository, not
the descriptions.

---

## EVIDENCE

### `si-renyi-entropy` 0.1.0 — read from the published tarball

```
src/lib.rs   209 lines, the whole crate
pub fn renyi_entropy(probs: &[f64], alpha: f64) -> f64
pub fn shannon_entropy / renyi_spectrum / standard_alphas / min_entropy
pub fn renyi_divergence(p: &[f64], q: &[f64], alpha: f64) -> f64
pub fn kl_divergence / jensen_renyi_divergence / spectrum_slope
pub struct AgentProfile { pub id: usize, pub capabilities: Vec<f64> }
pub struct FleetDiversity { pub agents: Vec<AgentProfile> }
dependencies: []          license: MIT
```

That is exactly the guide's principle — *"Conservation without diversity =
monoculture | si-renyi + γ+η=C | Wardrobe entropy tracked alongside budget"* —
plus the machinery for the bridge's `SeamFlow { entropy_sent, entropy_received }`
(the divergences between what left and what arrived).

### `heat-spectral` 0.2.1 — read from the published tarball

```
src/: diffusion.rs eigen.rs error.rs fiedler.rs filter.rs graph.rs kernel.rs laplacian.rs
pub fn build_laplacian / build_normalized_laplacian / mat_vec
pub fn fiedler(graph) -> Result<(f64, Vec<f64>)> / algebraic_connectivity
pub fn spectral_filter / multiscale_filter
pub struct HeatKernel / DiffusionSimulator / Graph / HeatError
description: "Heat diffusion on graphs — equilibration time, spectral filtering, Fiedler value"
```

This is **graph heat diffusion**. The guide's `Heat` is a **residency
priority**. They share a word and nothing else — and the guide already puts
`heat-spectral` to work where it belongs: *"Fleet learns too slowly |
heat-spectral: equilibration time 1/λ₂ of the fleet graph; re-place nodes"*.

### The residency heat already exists, inside OpenConstruct

```
crates/openshell-construct/src/residency.rs   529 lines
pub enum HeatState { Warm, Cooling, Cold }
pub struct HeatReading { ... }
pub fn heat(walks: &[WalkRecord], window: usize) -> HeatReading     // pure, deterministic
pub struct WalkRecord / WalkLog (append-only, hash-chained)
fixtures: warm_walks / cooling_walks / cold_walks
tests:    warm_room_reads_warm / cooling_room_reads_cooling / cold_room_reads_cold
          cold_cell_anomaly_holds_without_verdict / known_road_spike_is_not_the_anomaly
```

The RFC that specifies it (`rfc/0004-the-room-grows-a-mask/README.md`) says the
mechanism is *"a per-room state in {warm, cooling, cold} derived from walk
records alone"*, and names it a **temperature sense, not a metric of
productivity**. The glossary of the REPERTORY guide points at this same repo:
*"Residency heat | Warm/Cooling/Cold wardrobe priority | OpenConstruct"*.

The problem is not that the mechanism is missing. It is that it is **buried**:
`openshell-construct` is unpublished (`openshell-construct`, `openshell-sandbox`
and `openshell` are all free on crates.io) and it also carries `serde`,
`serde_json`, `sha2`, `uuid` and `thiserror`, none of which the state machine
needs.

### Name availability (crates.io, with the User-Agent)

`residency-heat`, `heat-residency`, `residency-warmth`, `warmth-state` and
`residence-heat` are all free. `residency-heat` is the one the RFC and the
glossary already use, so the new crate would need no new vocabulary.

### A correction, in the F-13 spirit

The crates.io API summary reported `license: None` for `si-renyi-entropy`. The
**artifact** says `license = "MIT"` and ships a LICENSE file. The registry
summary is empty; the crate is licensed. **Read the artifact.**

---

## REASONING

**The entropy fits; reuse it.** It is the same mathematics the guide already
names, it is zero-dependency, it is published, and its API is the shape the
bridge needs. Writing a second Rényi implementation would be duplication for
its own sake — the fleet's law is not to re-derive what exists.

**The heat does not fit; but the right answer is not "write a new one from
nothing".** The mechanism is already written, already tested against warm /
cooling / cold / cold-cell-anomaly fixtures, and already named in the fleet's
own vocabulary. The guide's problem is that it cannot reach it: the code sits
inside an unpublished crate with five dependencies it does not need.

So the tailor-made crate is an **extraction with a seam**: the state machine
comes out whole — the variance thresholds, the cold-cell anomaly, the
confidence — while the **activity signal is injected by the caller**. OpenShell's
rooms feed walk telemetry. REPERTORY's wardrobe feeds costume-residency
events (the L4 rule the guide actually wants: *"LRU evict at --max-loras with
residency-heat priority, not age"*). One mechanism, two substrates — which is
the meshing Casey asked for, and it is why the wardrobe's heat is *the same
heat* rather than a lookalike.

**`heat-spectral` keeps its job.** Repurposing a graph-diffusion crate to mean
"residency priority" would give one word two meanings, and the guide's failure-
mode table already needs the diffusion one for a different purpose.

---

## COUNTER

**"Extracting from OpenConstruct splits a coherent crate and creates a second
place to look."** True, and it is the strongest argument against. The
mitigation is that the extraction is a *pure function plus an enum* — small
enough that OpenConstruct can depend on it and delete its copy, so there is one
implementation, not two. If OpenConstruct later decides not to adopt it, the
crate still stands alone and the duplication is bounded to a few hundred lines.

**"si-renyi-entropy ships no tests at all."** Also true, and it is a condition
attached to the reuse, not an argument against it. A law crate the fleet leans
on must carry its own tests. That work is small and is queued.

**"Perhaps the whole L2/L4 heat-and-entropy story should be one crate."**
Rejected: the entropy is a measurement library with no policy, and the
residency heat is a policy with a measurement-shaped input. Merging them would
couple a law to a scheduler.

---

## NEXT

1. **Add tests to `si-renyi-entropy`** (it publishes zero) and keep the MIT
   license as it is. The fleet owns that repository.
2. **Extract `residency-heat`**: a zero-dependency crate with `HeatState`,
   `HeatReading`, the pure classification, and the cold-cell anomaly. The
   activity signal is a caller-supplied slice; OpenConstruct's walk telemetry
   is the first implementation, REPERTORY's wardrobe the second.
3. **REPERTORY keeps the mapping.** The wardrobe-to-distribution mapping, the
   seam-flow semantics (`entropy_sent` / `entropy_received`), and the
   eviction-priority rule live in REPERTORY, not in either library.
4. **Do not repurpose `heat-spectral`.** It stays the fleet-graph
   equilibration diagnostic the guide already calls for.

### Measured and not measured

- **Measured**: every API surface above, read from the published tarballs; the
  OpenConstruct implementation, read from a fresh clone; the name availability,
  read from the crates.io API with the User-Agent.
- **Not measured**: whether OpenConstruct's `WalkRecord` shape can be reduced
  to a common signal with the wardrobe's without losing the cold-cell anomaly —
  that is the extraction's first design question, and it is answered by writing
  the two adapters and the shared fixtures, not by reading further.