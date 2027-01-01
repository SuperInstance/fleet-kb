# 07 — REPERTORY: the architecture guide, and what the fleet actually has

*Session 2027-01-01 · status: current*

Casey supplied an architecture + developer's guide for **REPERTORY**, the SuperInstance swarm
runtime for Jetson AGX Thor. It is a good document. It is also partly wrong about this fleet,
and reconciling the two is the work.

The guide itself is versioned in this repo: [`designs/repertory-architecture-and-developers-guide.md`](designs/repertory-architecture-and-developers-guide.md)
(398 lines). The lane brief that will execute the reconciliation is at `/tmp/lane-repertory.md`.

---

## The guide in one paragraph

A three-tier cognitive stack: **System Three** (frontier models, MCP proposals not commands),
**System Two** (Repertory: `pincher_guard → jacquard_kernel → stage_manager → wardrobe →
director_loop → seam_jevs → quorum → rehearse_and_verify → EARNED`), **System One** (reflexes:
pincher <50ms, ExoJ autoplay at 0 tokens, garden weaves at 0.056 ms/judgment, FLUX fuel-gated
scripts). Six layers L0-L5, a ten-step scene lifecycle, a five-tool MCP surface, a role-manifest
format, and a six-phase build order. The doctrine line: *the model is the shell, the code is the
rigging, the data is alive.*

---

## The claim map — what root verified on 2027-01-01

### The headline correction: **"Phase 0 (done)" is not true**

`CONTRADICTED` · *Evidence:* `gh repo list SuperInstance` shows **no `repertory` repo**; there is
no `superinstance-thor/` tree and no `repertory/` crate directory on the box.

The guide's build-order table says:

> | Phase | Deliverable | Acceptance |
> | 0 (done) | Scaffold: compose, crate, playbill, wardrobe, tape, MCP | `run-scene` green end-to-end |

The scaffold is not on GitHub and not on the box. It may be unpushed, may live under another
name, or may never have been written. **The first job of the lane is to establish which.**

### The ecosystem the guide integrates — 17 repos, all verified to exist

`jacquard` · `adoption-gate` · `forgemaster` · `bordercollie` · `agent-dream-cycle` ·
`sunset-ecosystem` · `jev-garden` · `exocortex` · `erised-exocortex` · `pincher` ·
`quilt-pincher` · `flux-runtime` · `tripartite-lfm` · `cocapn` · `actor-clocks` ·
`lau-spectral-zeta` · `exoj` · `swarm`

**But the guide's NAMES do not always match the repo names**, and a reader would not know:

| The guide calls it | The repo is |
|---|---|
| "pincher" | `quilt-pincher` |
| "exocortex" | `erised-exocortex` |
| "garden" | `jev-garden` |
| "conservation-law-v2" (the valve) | **no such repo** |

Note `exocortex` IS also a real repo — but it is a different, older thing (a persistent cognitive
substrate), and the guide's `exocortex.rs` module is `erised-exocortex`'s territory.

### Five named components that DO NOT EXIST

| Guide name | Where | Reality |
|---|---|---|
| `heat` | L4 "heat (warm/cooling/cold)" | **No repo.** crates.io `heat` 0.0.1 is *"Placeholder package for heat"* |
| `yoke` | L5 "yoke+Claw CBI"; glossary "The yoke" | **No repo, no crate** |
| `a2a` family | L5 "a2a family (A2A-R robotics)" | **No repo** under that name |
| `quthe` | L1 `quorum.rs` (quthe cells) | **No repo.** crates.io `quthe` is **FREE** |
| `si-renyi` | L2 "wardrobe entropy (si-renyi)" | **No repo.** crates.io `si-renyi` is **FREE** |

### A crates.io name collision the guide never mentions

**`repertory` is TAKEN on crates.io** — 0.0.0, *"Actor system built around `std::future` and
async/aw…"*, an unrelated project. `repertory-rs` and `superinstance-repertory` are free.

### The runtime the guide assumes — absent

| Guide assumes | Reality |
|---|---|
| vLLM at `127.0.0.1:8001` | **DOWN** (000); **vLLM not installed** |
| jacquard service at `:8730` | **DOWN** (000) |
| repertory MCP at `:9000` | **DOWN** (000) |
| `torch` | **ABSENT** |
| `docker` | present |
| `~/models` with base + `loras/` | `~/models` exists; **no `loras/` directory** |

**Consequence:** the guide's Phase-0 acceptance (*`run-scene` green end-to-end*) is blocked on a
model server that does not exist here, and torch/vLLM/weights installs are Casey-gated. The
slice that is **not** blocked is the L2 bridge — pure math over recorded data, with the guide's
own named acceptance tests.

### What the L2 bridge can reuse

`lau-sheaf-cohomology` 0.1.1 (published) · `lau-spectral-zeta` 0.1.0 (published) ·
`lau-spectral-graph-agent` · `spectral-fingerprint`. And the crates.io names **`scene-thermo`** and
**`seam-ledger`** are both **FREE**.

---

## What the lane will do

**Deliverable A — the corrected claim map** (`~/fleet-handoff/reports/repertory-claim-map.md`), in
the house method: every load-bearing claim mapped to PROVEN / MEASURED / REPORTED / INFERRED /
SPECULATIVE / CONTRADICTED / STALE with a locator; where Phase 0 actually is; the corrected
phase plan; the decisions that must be made before code; and the negative space — what the guide
asserts that the fleet has never measured.

**Deliverable B — the L2 bridge**, the guide's *"← the missing build"*:

- `scene-thermo` — `T_field` = exploration T × load T × residency heat; the three temperatures
  **independently settable and logged** (acceptance test (a)).
- `seam-ledger` — Hodge decomposition per scene (gradient, curl, harmonic); a judgment logged by
  two judges on the same key surfaces as **disagreement, not corruption** (acceptance test (c));
  harmonic energy of a whisper leak **reproduced by a fixture** (acceptance test (b)).

Zero-dep, no model, no GPU, no Casey's word needed. The guide's own testing discipline applies
(§12): pre-registered predictions sealed by sha256+mtime, paired arms on identical worlds,
determinism, fail-closed.

---

*Amend rather than rewrite. If the lane finds the scaffold somewhere, that is a major amendment to
this document and it goes at the top of it.*

---

> AMENDED 2027-01-01T12:10Z — **the REPERTORY lane ran and this page is now
> out of date in three places.** Kept as a dated note; nothing above was
> rewritten.
>
> 1. **Phase 0 does not exist.** Not unpushed, not renamed, not written: no
>    `SuperInstance/repertory` repo (GitHub API 404), no `superinstance-thor/`
>    tree, and none of the eight L1 module filenames (`playbill.rs`,
>    `wardrobe.rs`, `stage_manager.rs`, `director_loop.rs`,
>    `exocortex.rs`, `mcp_bridge.rs`, `quorum.rs`, `scene_thermo.rs`)
>    anywhere on the box, across an owner census of 5742 repositories. The
>    corrected claim map is at `~/fleet-handoff/reports/repertory-claim-map.md`
>    (55 claims, every one labelled with a locator).
> 2. **Two of the five "does not exist" names above are wrong in the other
>    direction.** The **a2a family exists** (`a2a-r-protocol` plus five
>    `a2a-*` repositories plus a fleet-side cluster) — the guide was right and
>    the brief was wrong. **`conservation-law-v2` exists**, as a repository
>    and as crate 0.1.0 — it is the glossary's "valve". And the "quthe" cells
>    live in **`qthe` 2.0.0**; the guide's own L1 line already spells it
>    "qthe", so "quthe" was a transcription slip, and searching crates.io for
>    it returns a 404 that reads like proof of absence.
> 3. **The L2 bridge is built**, not missing: `scene-thermo` 0.1.0 and
>    `seam-ledger` 0.1.0, zero runtime dependencies, acceptance tests
>    (a)/(b)/(c) green, open as **SuperInstance/repertory-bridge PR #1**
>    (CI run 53134202900, all five jobs success). Not merged, not published.
>    The build report, the reuse decision, the crates.io plan and the
>    corrected Phases 0–5 plan are at
>    `~/fleet-handoff/reports/repertory-bridge.md`.
>
> Two measurements worth keeping: the published `entropy-conservation-rs`
> 0.1.0 reports harmonic energy **4.242640687119285** for a *perfectly
> balanced* transfer where 0 is required, and its harmonic mass does not
> localise to the leaking seam; and `lau-sheaf-cohomology` 0.1.1's
> **published** artifact depends on `serde` and `serde_json`, so the
> zero-dependency law forbids it. Raw evidence:
> `~/fleet-kb/evidence/2027-01-01/repertory-lane-2027-01-01.txt`.

