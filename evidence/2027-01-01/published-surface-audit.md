# generated 2027-01-01T21:00:10Z -- capture header added by scripts/fix-receipt-headers.py; the capture below is untouched
<!-- ROOT CORRECTION 2027-01-01T21:05Z: section 2.1 of this report says the valid
crates.io category list is 104 slugs. MEASURED: the API reports 58.
  curl -s -H 'User-Agent: superinstance-fleet/1.0' 'https://crates.io/api/v1/categories?per_page=100'
  -> meta: {total: 58}, 58 categories, no next_page.
The 58-slug figure (finding F-10) is correct and the 104 is not. The correction is
recorded here rather than by editing the report, because a receipt says what was
measured when it was measured. Section 2.2 of the report -- that a missing
v<version> tag does not block docs.rs -- is CORRECT and has been adopted: it
overturns the strong form of F-21, and both the amendment and the original are
kept. -->

# Published-surface audit — every crate the fleet publishes to crates.io

**Lane:** `lanes.fleet.published-surface-audit` · **Machine:** thor · **Date:** 2027-01-01 (AKST)

**Scope:** the 77 published fleet crates named in
`fleet-kb/evidence/2027-01-01/crates-published.txt` (44) and
`fleet-kb/evidence/2027-01-01/crates-published-session.txt` (33), union = 77 unique names.
Where a crate has several published versions, the **latest** version was audited and the full version list is carried in the
`all_published_versions` column of the TSV.

**Method:** every measurement below is read from the **published tarball** downloaded from crates.io, plus the crates.io API
(with `User-Agent: superinstance-fleet/1.0` on every request), plus `git ls-remote` and a shallow clone of each repository.
Nothing was published, yanked, merged, or pushed. No cargo build was run.

---

## 1. Totals

| metric | count |
|---|---:|
| crates audited | 77 |
| published versions in total | 132 |
| crates with **zero** runtime dependencies (fleet law) | 53 |
| crates **with** runtime dependencies (law violation) | 24 |
| crates whose tarball ships a LICENSE file | 56 |
| crates whose tarball ships NO LICENSE file | 21 |
| crates whose manifest declares a `license` | 77 |
| crates with **neither** a license file nor a `license` field | 0 |
| crates whose tarball ships a README | 70 |
| crates whose tarball ships NO README | 7 |
| crates with a valid category set | 77 |
| crates with an INVALID category slug | 0 |
| crates with no keywords at all | 11 |
| crates whose repository URL resolves | 76 |
| crates whose repository URL is dead | 1 |
| crates whose published source is on the default branch | 68 |
| crates whose published source is NOT on the default branch (incl. the 1 dead repo) | 9 |
| crates with a `v<latest>` tag | 73 |
| crates missing a `v<version>` tag for **some** published version | 9 |
| crates with a live docs.rs rustdoc index | 75 |
| crates with NO docs.rs rustdoc index | 2 |
| crates with a yanked version | 1 |
| crates with zero defects | 31 |
| crates with at least one defect | 46 |
| total defect instances | 111 |

### Defect counts by kind

| kind | instances | crates |
|---|---:|---:|
| D1 LICENSE-NOT-SHIPPED | 21 | 21 |
| D10 NO-RUSTDOC-INDEX | 2 | 2 |
| D11 README-HAS-NO-RUNNABLE-EXAMPLE | 17 | 17 |
| D12 PLACEHOLDER-DESCRIPTION | 1 | 1 |
| D13 PUBLISHED-MANIFEST-DRIFT | 4 | 4 |
| D2 README-NOT-SHIPPED | 7 | 7 |
| D3 RUNTIME-DEPENDENCY (zero-dep law) | 24 | 24 |
| D4 NO-CATEGORIES-AND-NO-KEYWORDS | 11 | 11 |
| D5 REPOSITORY-DOES-NOT-EXIST | 1 | 1 |
| D6 SOURCE-NOT-ON-DEFAULT-BRANCH | 8 | 8 |
| D7 MISSING-V-TAG-FOR-A-PUBLISHED-VERSION | 9 | 9 |
| D8 V-TAG-DOES-NOT-CONTAIN-THIS-CRATE | 5 | 5 |
| D9 YANKED-VERSIONS | 1 | 1 |

---

## 2. Two corrections to the fleet's existing model

Both are load-bearing for the rest of this report and both contradict a belief recorded in
`fleet-kb/evidence/2027-01-01/`. They are stated here because acting on the old belief would have
produced 7 false-positive defect reports and 9 false-positive "undocumented" reports.

### 2.1 The valid category list is 104 slugs, not 58

The brief (and `evidence/2027-01-01/cratesio-categories.txt`) treat `GET /api/v1/categories?per_page=100` (58 entries)
as the complete list of accepted slugs. **It is not.** That endpoint returns only the 58 *top-level* categories.
crates.io also accepts 38 *subcategory* slugs of the form `parent::sub`, and it **hard-rejects** a publish that uses any
slug outside the full set: `crates.io/src/controllers/krate/publish.rs:663-669` returns
`400 The following category slugs are not currently supported on crates.io: <slug>`.

The authoritative list is `GET /api/v1/category_slugs` — **104 slugs** (58 top-level + 38 subcategory + 8 nested).
A second, independent authority is `crates.io/src/boot/categories.toml` in the registry source (96 top+sub; the live
registry has since added 8 deeper `science::*::*` slugs).

Consequence: `development-tools::profiling`, `development-tools::testing`, `cryptography::cryptocurrencies` and
`no-std::no-alloc` are **valid**. Judged against the 58-list they look invalid; they are not. All 77 fleet crates
pass against the correct 104-slug list. **Zero category defects.**

### 2.2 A missing `v<version>` tag does not block docs.rs

`evidence/2027-01-01/docsrs-receipt.txt` states: *"a crate's docs.rs build needs the git tag v<version> in its
repository ... so every one of these crates had NO documentation until the tags were pushed by hand."*
**That is not what docs.rs does.** docs.rs builds a crates.io crate from the **registry tarball**, not from git.
Proof from this audit: `eval-seal` 0.1.0 has **zero tags in total** (`git ls-remote` returns only `HEAD` and
`refs/heads/main`), and `traj-divergence`'s repository **does not exist at all** — yet both serve a complete rustdoc
index on docs.rs with a populated "Crate Items" section.

> **CORRECTION (2027-01-02T00:0xZ, root).** The claim that `traj-divergence`'s repository *does not exist at all* is
> **wrong**. The repository exists — `SuperInstance/traj-divergence`, `refs/heads/main` =
> `d773203c3e28c73031646a39c43fa842b793b9f4` — and it carries **no tags**, which is why the tag read above saw
> nothing. Its published 0.1.0 bytes match that commit **35/35** with PROOF-A holding
> (see [`tag-pin-search.md`](tag-pin-search.md)). The rest of this section stands: docs.rs still builds from the
> registry tarball, and `eval-seal` still has zero tags while serving a complete rustdoc index.
>
> **A NOTE ON TIMING, ADDED AFTER THE FACT.** The repository was **created at 2027-01-01T21:54:32Z
> (12:54:32 AKST)** — GitHub's own `created_at` for `SuperInstance/traj-divergence` says so — and it carries
> no tags and no earlier history. **That is AFTER the 11:57 and 12:15 AKST reports** that made the claim
> above. So the claim was **true when it was written**, and this correction is not the correction of a
> false statement: it is a statement about a repository that came into existence afterwards. Claude Code's
> correction, in his words: *"I was wrong about traj-divergence: its repo was created at 12:54 AKST today,
> after your 11:57 and 12:15 reports, so your claim was true when written."* **Nothing above was
> rewritten.**

Consequence: the 9 crates listed in **D7** are *not* undocumented. The tags are still worth pushing (they are the only
git-side provenance for older versions and they are what the "Source" link on docs.rs resolves through), but the
severity of D7 is provenance, not documentation.

---

## 3. Per-crate table

`lic` = LICENSE file present in the published tarball · `lic#` = `license` field declared in the published manifest ·
`readme` = README present in the published tarball · `cat` = categories valid against the 104-slug list ·
`kw` = keyword count · `repo` = repository URL resolves · `v-tag` = `v<latest>` present · `deps` = runtime dependency count ·
`docs` = docs.rs rustdoc index live · `yank` = any published version yanked

| crate | ver | lic | lic# | readme | cat | kw | repo | v-tag | deps | docs | yank | description |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| act-replay | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 3 | yes | yes | 0 | YES | - | Refuse actuation unless the caller-supplied fact lift, query, and hold checks all passed. |
| attempt-complete | 0.1.0 | yes | MIT OR Apache-2.0 | yes (PROSE) | yes | 5 | yes | yes | 0 | YES | - | Zero-dep attempt-completeness packer: emits a pack manifest only if the post-prereg log range contains every attempt, fail, and abort — refuses chain  |
| axis-echogram | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 4 | yes | yes | 0 | YES | - | Draw a 1-axis-over-time echogram from an already materialized 2-axis slice. |
| axis-sheet | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 4 | yes | yes | 0 | YES | - | Draw a 2-axis spreadsheet and PPM heatmap from an already materialized slice. |
| box-state | 0.3.0 | yes | MIT OR Apache-2.0 | yes (CLI) | yes | 5 | yes | yes | 0 | YES | - | Honest machine-state telemetry for benchmarks: SoC power rails, thermals with trip points, clocks, load, memory — one-line labels, JSON snapshots, ene |
| call-card | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 3 | yes | yes | 0 | YES | - | Match documented calls in docs/agents.md to source. A documented call absent from source refuses. |
| cell-shift | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 3 | yes | yes | 0 | YES | - | Count occupancy cell-index changes after NVFP4 decode-plus-origin, and count reconstructed rows outside the named grid. |
| claim-kind | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 0 | yes | yes | 0 | YES | - | Admit a claim only when the evidence class can support that claim. |
| consensus-watch | 0.3.0 | yes | MIT | yes (API) | yes | 5 | yes | yes | 0 | YES | - | Cross-respondent consensus fragility detector: majority consensus is NOT truth. Ports experiment #7 (5,063 claims, 100% flip detection, 0/3,899 false  |
| conservation-enforcer-rs | 0.1.0 | NO | MIT OR Apache-2.0 | yes (API) | yes | 5 | yes | yes | 6 async-trait,fluxvm,serde,serde_json,thiserror,tokio | YES | - | Conservation-law enforcement for LLM outputs, backed by a FLUX bytecode policy VM |
| csfl-sync | 0.3.1 | yes | MIT OR Apache-2.0 | yes (API) | yes | 5 | yes | NO | 0 | YES | - | Causal Semantic Fountain & Lattice Sync — radio-agnostic state convergence for extreme-range, lossy, low-bandwidth links |
| determinism-cert | 0.2.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 5 | yes | NO | 1 dyadic-exact | YES | - | Rust issuer/verifier for cert-envelope v2 determinism certificates (in-toto Statement v1 + DSSE): claim-classed cross-device consistency with re-deriv |
| devils-seat | 0.1.0 | yes | MIT | yes (CLI) | yes | 5 | yes | yes | 0 | YES | - | Zero-dep contest ledger: no claim ships without its strongest sealed attack; hash-chained counter-records (attack, excluded_evidence, resolution, diss |
| disagree-keep | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 0 | yes | yes | 0 | YES | - | Keep disagreeing integer readings. Do not publish a blended value. |
| dual-surprise | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 0 | yes | yes | 0 | YES | - | Name whether surprise came from perception, prediction, or the mapping between two stores. |
| e-process | 0.1.4 | yes | MIT | yes (API) | yes | 5 | yes | yes | 0 | YES | - | Anytime-valid inference: e-values, betting e-processes, and confidence sequences for bounded means that stay valid under continuous peeking and option |
| erised-exocortex | 0.1.0 | NO | MIT | yes (PROSE) | yes | 5 | yes | yes | 1 erised-seq | YES | - | Autopilot layer over erised-seq: divergence, deadband verdicts, ExoJ compiler, token economics, HMAC checkpoints (zero deps; erised-seq path dep). JS  |
| erised-seq | 0.1.0 | NO | MIT | yes (PROSE) | yes | 5 | yes | yes | 0 | YES | - | Rewindable sha256-chained TTRPG ledger: erised-sequencer semantics in Rust (vendored sha256 + mulberry32, zero deps). JS oracle: SuperInstance/erised- |
| error-demand | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 3 | yes | yes | 0 | YES | - | Name cells by NVFP4 decode error and keep that set distinct from occupancy-boundary demand. |
| eval-seal | 0.1.0 | yes | MIT OR Apache-2.0 | yes (PROSE) | yes | 5 | yes | NO | 0 | YES | - | Zero-dep attempt sealing + workdir-currency receipts: seal a workdir at attempt-end, verify later, attribute drift (straggler/flush/second-writer) wit |
| exoj | 0.2.0 | NO | MIT | yes (CLI) | yes | 5 | yes | yes | 1 exoj-core | YES | - | ExoJ Rust rebuild: field + receipts chain (EXOJ-RECEIPTS-GENESIS), the wave-66 atlas gate sweep kit with an injectable clock, the wave-69 unit-table G |
| exoj-core | 0.1.0 | NO | MIT | yes (PROSE) | yes | 5 | yes | yes | 0 | YES | - | Shared substrate for the exoj family: canonical JSON in the ECMAScript dialect (Number::toString, Math.round half-up), SHA-256 (FIPS 180-4, vendored), |
| expert-forge | 0.3.0 | yes | MIT OR Apache-2.0 | yes (CLI) | yes | 5 | yes | yes | 2 fleet-cell,gguf-mmap | YES | - | Witnessed MoE expert-surgery CLI over GGUF: inventory, extract, prune and glue experts on top of the gguf-mmap writer/repack, emitting expert-forge/v1 |
| fleet-cell | 0.3.0 | yes | MIT OR Apache-2.0 | yes (PROSE) | yes | 5 | yes | yes | 0 | YES | - | Zero-dep adapter turning fleet /v1 JSON outputs (box-state, weight-diff, gguf-inspect, nvfp4-codec, uma-guard, fleet-evidence, fleet-cert) into quilt- |
| fleet-evidence | 0.1.2 | yes | MIT | yes (API) | yes | 5 | yes | yes | 0 | YES | - | Anytime-valid inference with a witnessed decision tape: e-values, betting e-processes, confidence sequences, and fleet-evidence/v1 JSON reports. Zero  |
| flux-exec-sheaf | 0.1.0 | yes | MIT OR Apache-2.0 | yes (PROSE) | yes | 5 | yes | yes | 0 | YES | - | Cellular sheaf on a FLUX execution graph: coboundary, sheaf Laplacian, and the integer Dirichlet energy H_coh of an observed section. Spectral analysi |
| flux-trace | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 5 | yes | yes | 0 | YES | - | Dialect-tagged FLUX execution-trace records: a neutral step format plus an opcode-to-semantic-class map, so geometry can be measured across runtimes t |
| fluxvm | 0.1.1 | yes | MIT | yes (API) | yes | 5 | yes | yes | 1 regex | YES | - | FLUX bytecode runtime — Fluid Language Universal eXecution: a zero-dependency register-based VM with assembler, disassembler, A2A agent protocol, and  |
| gguf-mmap | 0.3.1 | yes | MIT OR Apache-2.0 | yes (API) | yes | 5 | yes | yes | 0 | YES | - | Zero-dependency GGUF reader + validated repack writer, witnessed in-place tensor patcher with undo journal, and /proc/pid/mem live-edit locator for ru |
| gsa-void | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 3 | yes | yes | 0 | YES | - | Map lifted gsa_fix to a void or live decision without inventing a no_fix fact. |
| gsv-group | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 3 | yes | yes | 0 | YES | - | Assemble lifted GSV fragments into one group and refuse an incomplete or disagreeing group. |
| heading-kind | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 3 | yes | yes | 0 | YES | - | Keep true heading and magnetic heading as separate kinds and refuse a mix. |
| jcs-float | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 5 | yes | yes | 0 | YES | - | RFC 8785 (JCS) NUMBER serialization for f64: ECMAScript Number::toString semantics, shortest round-trip digits with the exact-midpoint even-tie rule,  |
| jev-garden | 0.1.0 | NO | MIT | yes (CLI) | yes | 5 | yes | yes | 0 | YES | - | Rust rebuild of the jev-garden judgment garden (rhizome field, weave compiler, systemone serve) — bit-exact against the JS oracle |
| kat-coverage | 0.1.0 | yes | MIT OR Apache-2.0 | yes (PROSE) | yes | 5 | yes | yes | 0 | YES | - | Zero-dep golden-suite shape-class auditor: given a KAT manifest, report which input shape classes (congruence mod k, size edges, magnitude, alignment, |
| key-lines | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 3 | yes | yes | 0 | YES | - | Parse dianoia first-space stdout lines and refuse JSON. |
| kv-tier | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 5 | yes | yes | 0 | YES | - | Zero-dep park/restore tier for large binary blobs (LLM KV caches first): 4KiB-grain io_uring block store on raw aarch64 syscalls, sha256-per-block rec |
| lau-sheaf-cohomology | 0.1.1 | yes | MIT | yes (PROSE) | yes | 0 | yes | yes | 2 serde,serde_json | YES | - | Cellular sheaf cohomology: coboundary operators, sheaf Laplacians, and cohomology computation |
| lau-sheaf-spectrum | 0.1.0 | NO | MIT | yes (API) | yes | 5 | yes | yes | 3 nalgebra,serde,serde_json | YES | - | Spectral sheaf theory: sheaf Laplacians, Hodge decomposition, sheaf diffusion, connection Laplacians, sheaf neural networks, synchronization, and pers |
| layout-receipt | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 3 | yes | yes | 0 | YES | - | Hash a pack-layout arrange and refuse a later quantize or decode that names a different layout. |
| mean-refuse | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 0 | yes | yes | 0 | YES | - | Refuse a reported mean that falls outside the sample range or disagrees with a wider recompute. |
| nmea-hdm | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 3 | yes | yes | 0 | YES | - | Lift NMEA 0183 HDM magnetic-heading sentences into integer facts with source identity. |
| nmea-rot | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 3 | yes | yes | 0 | YES | - | Lift NMEA 0183 ROT rate-of-turn sentences into integer facts with source identity. |
| nmea-rsa | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 3 | yes | yes | 0 | YES | - | Lift NMEA 0183 RSA rudder-angle sentences into integer facts with source identity. |
| nmea-vbw | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 3 | yes | yes | 0 | YES | - | Lift NMEA 0183 VBW water and ground speed sentences into integer facts with source identity. |
| pass-scope | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 3 | yes | yes | 0 | YES | - | Refuse a pass record that names no limit and keep a shared-GPU pass from becoming a rate. |
| perspect | 0.3.0 | NO | MIT | yes (API) | yes | 5 | yes | yes | 0 | YES | - | Perspectives as measurable values: grade an observation encoding before you train on it — the E5 legibility battery as a library. |
| perspect-lab | 0.3.0 | NO | MIT | NO (MISSING) | yes | 4 | yes | yes | 2 perspect,spasim | YES | - | The perspect experiment lab: real spasim fields, noise sweeps, geometry sweeps, contact sheets. |
| perspect-runtime | 0.3.0 | NO | MIT | yes (CLI) | yes | 5 | yes | yes | 2 fleet-cell,perspect | YES | - | The perspect runtime: tail ground-truth streams, append united ticks to a hash-chained tape, serve shaped taps, and render frames only for present obs |
| prereg | 0.1.2 | yes | MIT OR Apache-2.0 | yes (PROSE) | yes | 5 | yes | yes | 0 | YES | 0.1.0,0.1.1 | Zero-dep commit-before-reveal ledger: hash-chained pre-registrations, reveal-gate verification, void-on-post-hoc detection, and a fleet-cell-compatibl |
| qroom-core | 0.1.0 | NO | MIT | NO (MISSING) | yes | 0 | yes | yes | 0 | YES | - | QRoom room kernel — qroom-core |
| qroom-forge | 0.1.0 | NO | MIT | NO (MISSING) | yes | 0 | yes | yes | 2 qroom-core,qroom-hal | YES | - | QRoom room kernel — the kernel itself: sessions, app supervisor, watchdog, forge loop, experience |
| qroom-hal | 0.1.0 | NO | MIT | NO (MISSING) | yes | 0 | yes | yes | 1 qroom-core | YES | - | QRoom room kernel — typed bridge to the MCU, the sketch compiler, and the simulated STM32 |
| qroom-mcp | 0.1.0 | NO | MIT | NO (MISSING) | yes | 0 | yes | yes | 2 qroom-core,qroom-net | YES | - | QRoom room kernel — the MCP surface: the room's actions as tools for a model that lives elsewhere |
| qroom-net | 0.1.0 | NO | MIT | NO (MISSING) | yes | 0 | yes | yes | 2 qroom-core,qroom-forge | YES | - | QRoom room kernel — the LAN surface: HTTP/1.1, WebSocket, mDNS discovery and an HTTP model client |
| qroomd | 0.1.0 | NO | MIT | NO (MISSING) | yes | 0 | yes | yes | 5 qroom-core,qroom-forge,qroom-hal,qroom-mcp,qroom-net | NO | - | QRoom — the resident room kernel for Arduino UNO Q and VENTUNO Q (daemon, CLI, LAN page) |
| quilt-mhs | 0.2.0 | yes | Apache-2.0 | yes (API) | yes | 5 | yes | yes | 4 schemars,serde,serde_json,sha2 | YES | - | Bridge the quilt ecosystem to the Model Hardware Standard (MHS): quilt drives MHS devices, and quilt runtimes expose themselves as MHS devices. |
| quilt-mhs-cli | 0.2.0 | yes | Apache-2.0 | yes (CLI) | yes | 5 | yes | yes | 4 clap,quilt-mhs,serde,serde_json | NO | - | Command-line interface for quilt-mhs: read and write MHS channels, run code files and scenarios, check a transport against the conformance suite, and  |
| relam-capacity | 0.1.0 | NO | MIT | yes (PROSE) | yes | 5 | yes | yes | 1 relam-numeric | YES | - | Discrete channel capacity of the empirical channel, by the Arimoto-Blahut iteration: the capacity layer of the relam-rs port. |
| relam-entropy | 0.1.0 | NO | MIT | yes (PROSE) | yes | 5 | yes | yes | 1 relam-numeric | YES | - | Plug-in Shannon, Renyi and Tsallis entropy over fixed-width robust bins: the estimator layer of the relam-rs port. |
| relam-ks | 0.1.0 | NO | MIT | yes (PROSE) | yes | 5 | yes | yes | 1 relam-numeric | YES | - | The 1D Kuramoto-Sivashinsky integrator (dealiased ETDRK4) and a coupled map lattice, with a zero-dependency complex FFT. |
| relam-numeric | 0.1.0 | NO | MIT | yes (PROSE) | yes | 5 | yes | yes | 0 | YES | - | The NumPy-parity numeric core behind the relam-rs port: pairwise reductions, binning primitives, and a bit-exact PCG64/ziggurat stream. |
| relam-transfer | 0.1.0 | NO | MIT | yes (PROSE) | yes | 5 | yes | yes | 2 relam-entropy,relam-numeric | YES | - | Bidirectional transfer entropy over ordinal (Bandt-Pompe) symbols with circular-shift surrogate nulls: the arrow-of-time layer of the relam-rs port. |
| scale-sense | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 3 | yes | yes | 0 | YES | - | Name whether a per-tensor f32 NVFP4 scale is a multiplier or a divisor and refuse a mix. |
| sheaf-cohomology | 0.4.1 | yes | MIT | yes (API) | yes | 4 | yes | yes | 2 serde,serde_json | YES | - | Cellular sheaves on finite graphs and simplicial complexes: Betti numbers, H0 and H1, sheaf Laplacians |
| si-conservation-enforcer | 0.2.0 | yes | MIT | yes (API) | yes | 5 | yes | yes | 0 | YES | - | FLUX bytecode conservation-law enforcement for LLM outputs (Rust) |
| snap-receipt | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 3 | yes | yes | 0 | YES | - | Hash a canonical occupancy-snap snapshot and refuse a later exclusive or rate claim whose digest does not match. |
| spasim-gpu | 0.1.1 | yes | MIT OR Apache-2.0 | yes (API) | yes | 5 | yes | yes | 0 | YES | - | Digest-defined simulation: the frozen spasim-gpu-spec/v1, its zero-dep CPU reference, and the golden-KAT harness (10/10 bit-exact, CUDA sm_110a existe |
| speed-kind | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 3 | yes | yes | 0 | YES | - | Keep water speed and speed over ground as separate kinds and refuse a mix. |
| strip-check | 0.1.1 | yes | MIT | yes (API) | yes | 5 | yes | yes | 2 honest-core,tick-tape | YES | - | Typed scripts whose expected outcomes can never drive the engine: every line is an ORDER (an input), an OUTCOME (an assertion with a window) or a GLOS |
| tminus-refine | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 3 | yes | yes | 0 | YES | - | Score named tiles as Met, Late, or Missed on logical ticks and receipt that demand set. |
| traj-divergence | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 5 | NO | NO | 0 | YES | - | Zero-dep lossy-vs-exact trajectory divergence: first-divergence ticks (digest/event/observation), divergence growth curves, faithful-but-not-bit-faith |
| verdict-bind | 0.1.0 | yes | MIT OR Apache-2.0 | yes (PROSE) | yes | 5 | yes | yes | 0 | YES | - | Zero-dep verdict binder: binds a verdict to its evidence chain (preregistered claim, eval-seal window, write-witness tape head, executor receipt, gate |
| view-axes | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 4 | yes | yes | 0 | YES | - | Record a slice view as named axes, with every unused axis held at a named fixed coordinate. A slice is not the tensor. |
| weight-diff | 0.3.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 5 | yes | yes | 1 gguf-mmap | YES | - | Tensor-by-tensor diff of two GGUF model files: streaming SHA-256, exact numeric stats for f32/f16/bf16, quantized numeric census (dequantized per-bloc |
| wire-letter | 0.1.0 | yes | MIT OR Apache-2.0 | yes (API) | yes | 3 | yes | yes | 0 | YES | - | Name NMEA wire letters C, K, and N and refuse looking them up as coulomb, kelvin, or newton. |
| write-witness | 0.1.0 | yes | MIT OR Apache-2.0 | yes (PROSE) | yes | 5 | yes | yes | 0 | YES | - | Zero-dep witnessed filesystem writes: fsync + read-back receipts, unprivileged inotify/poll watch mode journaling into a fleet-cell-compatible hash ch |

Full machine-readable rows, including the runtime dependency lists, the tag sets, the docs.rs URLs and the
published-vs-repository manifest diffs, are in the companion file
`/home/caseydigennaro/fleet-handoff/reports/published-surface-audit.tsv` (77 lines + header, tab-separated).

---

## 4. Defects

Every line below names an owner and a next action. Nothing here is a note-to-self.

Owner key:

- family-publish lane (source root /home/caseydigennaro/groksetup)
- flux-exec-publish lane (source root /home/caseydigennaro/flux-geometry)
- flux-publish lane (source root /home/caseydigennaro/flux-geometry)
- relam-publish lane (source root /home/caseydigennaro/relam-rs)
- repo owner SuperInstance/attempt-complete (Casey Digennaro) - no 2027-01-01 lane log
- repo owner SuperInstance/conservation-enforcer-rs (Casey Digennaro) - no 2027-01-01 lane log
- repo owner SuperInstance/csfl-sync (Casey Digennaro) - no 2027-01-01 lane log
- repo owner SuperInstance/determinism-cert (Casey Digennaro) - no 2027-01-01 lane log
- repo owner SuperInstance/erised-exocortex (Casey Digennaro) - no 2027-01-01 lane log
- repo owner SuperInstance/eval-seal (Casey Digennaro) - no 2027-01-01 lane log
- repo owner SuperInstance/exoj (Casey Digennaro) - no 2027-01-01 lane log
- repo owner SuperInstance/expert-forge (Casey Digennaro) - no 2027-01-01 lane log
- repo owner SuperInstance/fleet-cell (Casey Digennaro) - no 2027-01-01 lane log
- repo owner SuperInstance/flux-core (Casey Digennaro) - no 2027-01-01 lane log
- repo owner SuperInstance/jev-garden (Casey Digennaro) - no 2027-01-01 lane log
- repo owner SuperInstance/kat-coverage (Casey Digennaro) - no 2027-01-01 lane log
- repo owner SuperInstance/lau-sheaf-cohomology (Casey Digennaro) - no 2027-01-01 lane log
- repo owner SuperInstance/lau-sheaf-spectrum (Casey Digennaro) - no 2027-01-01 lane log
- repo owner SuperInstance/perspect (Casey Digennaro) - no 2027-01-01 lane log
- repo owner SuperInstance/prereg (Casey Digennaro) - no 2027-01-01 lane log
- repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log
- repo owner SuperInstance/quilt-mhs (Casey Digennaro) - no 2027-01-01 lane log
- repo owner SuperInstance/sheaf-cohomology (Casey Digennaro) - no 2027-01-01 lane log
- repo owner SuperInstance/strip-check (Casey Digennaro) - no 2027-01-01 lane log
- repo owner SuperInstance/traj-divergence (Casey Digennaro) - no 2027-01-01 lane log
- repo owner SuperInstance/verdict-bind (Casey Digennaro) - no 2027-01-01 lane log
- repo owner SuperInstance/weight-diff (Casey Digennaro) - no 2027-01-01 lane log
- repo owner SuperInstance/write-witness (Casey Digennaro) - no 2027-01-01 lane log

### D5 REPOSITORY-DOES-NOT-EXIST — 1 crate(s)

- **`traj-divergence`** — Push the source to https://github.com/SuperInstance/traj-divergence (git ls-remote says "Repository not found") or repoint repository = to a live URL.
  - Owner: repo owner SuperInstance/traj-divergence (Casey Digennaro) - no 2027-01-01 lane log

### D6 SOURCE-NOT-ON-DEFAULT-BRANCH — 8 crate(s)

- **`flux-exec-sheaf`** — Merge the crate branch (branch:feat/flux-exec-sheaf) into the default branch (branch:main); a user cloning https://github.com/SuperInstance/flux-geometry gets no crate today.
  - Owner: flux-exec-publish lane (source root /home/caseydigennaro/flux-geometry)
- **`flux-trace`** — Merge the crate branch (branch:feat/flux-exec-sheaf, branch:feat/flux-trace) into the default branch (branch:main); a user cloning https://github.com/SuperInstance/flux-geometry gets no crate today.
  - Owner: flux-publish lane (source root /home/caseydigennaro/flux-geometry)
- **`relam-capacity`** — Merge the crate branch (branch:feat/relam-rs-port) into the default branch (branch:main); a user cloning https://github.com/SuperInstance/relam-rs gets no crate today.
  - Owner: relam-publish lane (source root /home/caseydigennaro/relam-rs)
- **`relam-entropy`** — Merge the crate branch (branch:feat/relam-rs-port) into the default branch (branch:main); a user cloning https://github.com/SuperInstance/relam-rs gets no crate today.
  - Owner: relam-publish lane (source root /home/caseydigennaro/relam-rs)
- **`relam-ks`** — Merge the crate branch (branch:feat/relam-rs-port) into the default branch (branch:main); a user cloning https://github.com/SuperInstance/relam-rs gets no crate today.
  - Owner: relam-publish lane (source root /home/caseydigennaro/relam-rs)
- **`relam-numeric`** — Merge the crate branch (branch:feat/relam-rs-port) into the default branch (branch:main); a user cloning https://github.com/SuperInstance/relam-rs gets no crate today.
  - Owner: relam-publish lane (source root /home/caseydigennaro/relam-rs)
- **`relam-transfer`** — Merge the crate branch (branch:feat/relam-rs-port) into the default branch (branch:main); a user cloning https://github.com/SuperInstance/relam-rs gets no crate today.
  - Owner: relam-publish lane (source root /home/caseydigennaro/relam-rs)
- **`si-conservation-enforcer`** — Merge the crate branch (branch:fix/production-grade, branch:local-backup-2026-08-20) into the default branch (branch:main); a user cloning https://github.com/SuperInstance/conservation-enforcer-rs gets no crate today.
  - Owner: repo owner SuperInstance/conservation-enforcer-rs (Casey Digennaro) - no 2027-01-01 lane log

### D8 V-TAG-DOES-NOT-CONTAIN-THIS-CRATE — 5 crate(s)

- **`conservation-enforcer-rs`** — The tag v0.1.0 exists but does not contain this crate. That tag contains package "si-conservation-enforcer" 0.1.0, not this crate. Push a tag that names the published crate.
  - Owner: repo owner SuperInstance/conservation-enforcer-rs (Casey Digennaro) - no 2027-01-01 lane log
- **`exoj-core`** — The tag v0.1.0 exists but does not contain this crate. That tag is the JS package release (@superinstance/exoj 0.1.0), not the Rust crate. Push a tag that names the published crate.
  - Owner: repo owner SuperInstance/exoj (Casey Digennaro) - no 2027-01-01 lane log
- **`flux-exec-sheaf`** — The tag v0.1.0 exists but does not contain this crate. That tag contains crates/flux-trace, not this crate. Push a tag that names the published crate.
  - Owner: flux-exec-publish lane (source root /home/caseydigennaro/flux-geometry)
- **`perspect-lab`** — Tag v0.3.0 contains manifest version 0.2.0, not the published 0.3.0. The published crate is reachable only from the default branch; the tag points at an older manifest.
  - Owner: repo owner SuperInstance/perspect (Casey Digennaro) - no 2027-01-01 lane log
- **`perspect-runtime`** — Tag v0.3.0 contains manifest version 0.2.0, not the published 0.3.0. The published crate is reachable only from the default branch; the tag points at an older manifest.
  - Owner: repo owner SuperInstance/perspect (Casey Digennaro) - no 2027-01-01 lane log

### D3 RUNTIME-DEPENDENCY (zero-dep law) — 24 crate(s)

- **`conservation-enforcer-rs`** — Zero-dep law violation: async-trait, fluxvm, serde, serde_json, thiserror, tokio. Vendor or drop, then publish a patch release.
  - Owner: repo owner SuperInstance/conservation-enforcer-rs (Casey Digennaro) - no 2027-01-01 lane log
- **`determinism-cert`** — Zero-dep law violation: dyadic-exact. Vendor or drop, then publish a patch release.
  - Owner: repo owner SuperInstance/determinism-cert (Casey Digennaro) - no 2027-01-01 lane log
- **`erised-exocortex`** — Zero-dep law violation: erised-seq. Vendor or drop, then publish a patch release.
  - Owner: repo owner SuperInstance/erised-exocortex (Casey Digennaro) - no 2027-01-01 lane log
- **`exoj`** — Zero-dep law violation: exoj-core. Vendor or drop, then publish a patch release.
  - Owner: repo owner SuperInstance/exoj (Casey Digennaro) - no 2027-01-01 lane log
- **`expert-forge`** — Zero-dep law violation: fleet-cell, gguf-mmap. Vendor or drop, then publish a patch release.
  - Owner: repo owner SuperInstance/expert-forge (Casey Digennaro) - no 2027-01-01 lane log
- **`fluxvm`** — Zero-dep law violation: regex. Vendor or drop, then publish a patch release.
  - Owner: repo owner SuperInstance/flux-core (Casey Digennaro) - no 2027-01-01 lane log
- **`lau-sheaf-cohomology`** — Zero-dep law violation: serde, serde_json. Vendor or drop, then publish a patch release.
  - Owner: repo owner SuperInstance/lau-sheaf-cohomology (Casey Digennaro) - no 2027-01-01 lane log
- **`lau-sheaf-spectrum`** — Zero-dep law violation: nalgebra, serde, serde_json. Vendor or drop, then publish a patch release.
  - Owner: repo owner SuperInstance/lau-sheaf-spectrum (Casey Digennaro) - no 2027-01-01 lane log
- **`perspect-lab`** — Zero-dep law violation: perspect, spasim. Vendor or drop, then publish a patch release.
  - Owner: repo owner SuperInstance/perspect (Casey Digennaro) - no 2027-01-01 lane log
- **`perspect-runtime`** — Zero-dep law violation: fleet-cell, perspect. Vendor or drop, then publish a patch release.
  - Owner: repo owner SuperInstance/perspect (Casey Digennaro) - no 2027-01-01 lane log
- **`qroom-forge`** — Zero-dep law violation: qroom-core, qroom-hal. Vendor or drop, then publish a patch release.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log
- **`qroom-hal`** — Zero-dep law violation: qroom-core. Vendor or drop, then publish a patch release.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log
- **`qroom-mcp`** — Zero-dep law violation: qroom-core, qroom-net. Vendor or drop, then publish a patch release.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log
- **`qroom-net`** — Zero-dep law violation: qroom-core, qroom-forge. Vendor or drop, then publish a patch release.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log
- **`qroomd`** — Zero-dep law violation: qroom-core, qroom-forge, qroom-hal, qroom-mcp, qroom-net. Vendor or drop, then publish a patch release.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log
- **`quilt-mhs`** — Zero-dep law violation: schemars, serde, serde_json, sha2. Vendor or drop, then publish a patch release.
  - Owner: repo owner SuperInstance/quilt-mhs (Casey Digennaro) - no 2027-01-01 lane log
- **`quilt-mhs-cli`** — Zero-dep law violation: clap, quilt-mhs, serde, serde_json. Vendor or drop, then publish a patch release.
  - Owner: repo owner SuperInstance/quilt-mhs (Casey Digennaro) - no 2027-01-01 lane log
- **`relam-capacity`** — Zero-dep law violation: relam-numeric. Vendor or drop, then publish a patch release.
  - Owner: relam-publish lane (source root /home/caseydigennaro/relam-rs)
- **`relam-entropy`** — Zero-dep law violation: relam-numeric. Vendor or drop, then publish a patch release.
  - Owner: relam-publish lane (source root /home/caseydigennaro/relam-rs)
- **`relam-ks`** — Zero-dep law violation: relam-numeric. Vendor or drop, then publish a patch release.
  - Owner: relam-publish lane (source root /home/caseydigennaro/relam-rs)
- **`relam-transfer`** — Zero-dep law violation: relam-entropy, relam-numeric. Vendor or drop, then publish a patch release.
  - Owner: relam-publish lane (source root /home/caseydigennaro/relam-rs)
- **`sheaf-cohomology`** — Zero-dep law violation: serde, serde_json. Vendor or drop, then publish a patch release.
  - Owner: repo owner SuperInstance/sheaf-cohomology (Casey Digennaro) - no 2027-01-01 lane log
- **`strip-check`** — Zero-dep law violation: honest-core, tick-tape. Vendor or drop, then publish a patch release.
  - Owner: repo owner SuperInstance/strip-check (Casey Digennaro) - no 2027-01-01 lane log
- **`weight-diff`** — Zero-dep law violation: gguf-mmap. Vendor or drop, then publish a patch release.
  - Owner: repo owner SuperInstance/weight-diff (Casey Digennaro) - no 2027-01-01 lane log

### D1 LICENSE-NOT-SHIPPED — 21 crate(s)

- **`conservation-enforcer-rs`** — Add LICENSE-MIT + LICENSE-APACHE inside . (the crate directory, not the workspace root) and publish a patch release; cargo only auto-includes LICENSE*/COPYING* from the package root.
  - Owner: repo owner SuperInstance/conservation-enforcer-rs (Casey Digennaro) - no 2027-01-01 lane log
- **`erised-exocortex`** — Add LICENSE-MIT + LICENSE-APACHE inside crates/erised-exocortex/ (the crate directory, not the workspace root) and publish a patch release; cargo only auto-includes LICENSE*/COPYING* from the package root.
  - Owner: repo owner SuperInstance/erised-exocortex (Casey Digennaro) - no 2027-01-01 lane log
- **`erised-seq`** — Add LICENSE-MIT + LICENSE-APACHE inside crates/erised-seq/ (the crate directory, not the workspace root) and publish a patch release; cargo only auto-includes LICENSE*/COPYING* from the package root.
  - Owner: repo owner SuperInstance/erised-exocortex (Casey Digennaro) - no 2027-01-01 lane log
- **`exoj`** — Add LICENSE-MIT + LICENSE-APACHE inside crates/exoj/ (the crate directory, not the workspace root) and publish a patch release; cargo only auto-includes LICENSE*/COPYING* from the package root.
  - Owner: repo owner SuperInstance/exoj (Casey Digennaro) - no 2027-01-01 lane log
- **`exoj-core`** — Add LICENSE-MIT + LICENSE-APACHE inside . (the crate directory, not the workspace root) and publish a patch release; cargo only auto-includes LICENSE*/COPYING* from the package root.
  - Owner: repo owner SuperInstance/exoj (Casey Digennaro) - no 2027-01-01 lane log
- **`jev-garden`** — Add LICENSE-MIT + LICENSE-APACHE inside crates/jev-garden/ (the crate directory, not the workspace root) and publish a patch release; cargo only auto-includes LICENSE*/COPYING* from the package root.
  - Owner: repo owner SuperInstance/jev-garden (Casey Digennaro) - no 2027-01-01 lane log
- **`lau-sheaf-spectrum`** — Add LICENSE-MIT + LICENSE-APACHE inside . (the crate directory, not the workspace root) and publish a patch release; cargo only auto-includes LICENSE*/COPYING* from the package root.
  - Owner: repo owner SuperInstance/lau-sheaf-spectrum (Casey Digennaro) - no 2027-01-01 lane log
- **`perspect`** — Add LICENSE-MIT + LICENSE-APACHE inside crates/perspect/ (the crate directory, not the workspace root) and publish a patch release; cargo only auto-includes LICENSE*/COPYING* from the package root.
  - Owner: repo owner SuperInstance/perspect (Casey Digennaro) - no 2027-01-01 lane log
- **`perspect-lab`** — Add LICENSE-MIT + LICENSE-APACHE inside crates/perspect-lab/ (the crate directory, not the workspace root) and publish a patch release; cargo only auto-includes LICENSE*/COPYING* from the package root.
  - Owner: repo owner SuperInstance/perspect (Casey Digennaro) - no 2027-01-01 lane log
- **`perspect-runtime`** — Add LICENSE-MIT + LICENSE-APACHE inside crates/perspect-runtime/ (the crate directory, not the workspace root) and publish a patch release; cargo only auto-includes LICENSE*/COPYING* from the package root.
  - Owner: repo owner SuperInstance/perspect (Casey Digennaro) - no 2027-01-01 lane log
- **`qroom-core`** — Add LICENSE-MIT + LICENSE-APACHE inside crates/qroom-core/ (the crate directory, not the workspace root) and publish a patch release; cargo only auto-includes LICENSE*/COPYING* from the package root.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log
- **`qroom-forge`** — Add LICENSE-MIT + LICENSE-APACHE inside crates/qroom-forge/ (the crate directory, not the workspace root) and publish a patch release; cargo only auto-includes LICENSE*/COPYING* from the package root.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log
- **`qroom-hal`** — Add LICENSE-MIT + LICENSE-APACHE inside crates/qroom-hal/ (the crate directory, not the workspace root) and publish a patch release; cargo only auto-includes LICENSE*/COPYING* from the package root.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log
- **`qroom-mcp`** — Add LICENSE-MIT + LICENSE-APACHE inside crates/qroom-mcp/ (the crate directory, not the workspace root) and publish a patch release; cargo only auto-includes LICENSE*/COPYING* from the package root.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log
- **`qroom-net`** — Add LICENSE-MIT + LICENSE-APACHE inside crates/qroom-net/ (the crate directory, not the workspace root) and publish a patch release; cargo only auto-includes LICENSE*/COPYING* from the package root.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log
- **`qroomd`** — Add LICENSE-MIT + LICENSE-APACHE inside crates/qroomd/ (the crate directory, not the workspace root) and publish a patch release; cargo only auto-includes LICENSE*/COPYING* from the package root.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log
- **`relam-capacity`** — Add LICENSE-MIT + LICENSE-APACHE inside crates/relam-capacity/ (the crate directory, not the workspace root) and publish a patch release; cargo only auto-includes LICENSE*/COPYING* from the package root.
  - Owner: relam-publish lane (source root /home/caseydigennaro/relam-rs)
- **`relam-entropy`** — Add LICENSE-MIT + LICENSE-APACHE inside crates/relam-entropy/ (the crate directory, not the workspace root) and publish a patch release; cargo only auto-includes LICENSE*/COPYING* from the package root.
  - Owner: relam-publish lane (source root /home/caseydigennaro/relam-rs)
- **`relam-ks`** — Add LICENSE-MIT + LICENSE-APACHE inside crates/relam-ks/ (the crate directory, not the workspace root) and publish a patch release; cargo only auto-includes LICENSE*/COPYING* from the package root.
  - Owner: relam-publish lane (source root /home/caseydigennaro/relam-rs)
- **`relam-numeric`** — Add LICENSE-MIT + LICENSE-APACHE inside crates/relam-numeric/ (the crate directory, not the workspace root) and publish a patch release; cargo only auto-includes LICENSE*/COPYING* from the package root.
  - Owner: relam-publish lane (source root /home/caseydigennaro/relam-rs)
- **`relam-transfer`** — Add LICENSE-MIT + LICENSE-APACHE inside crates/relam-transfer/ (the crate directory, not the workspace root) and publish a patch release; cargo only auto-includes LICENSE*/COPYING* from the package root.
  - Owner: relam-publish lane (source root /home/caseydigennaro/relam-rs)

### D2 README-NOT-SHIPPED — 7 crate(s)

- **`perspect-lab`** — Add README.md inside the crate directory and set readme = "README.md" (published manifest currently says readme = false), then publish a patch release.
  - Owner: repo owner SuperInstance/perspect (Casey Digennaro) - no 2027-01-01 lane log
- **`qroom-core`** — Add README.md inside the crate directory and set readme = "README.md" (published manifest currently says readme = false), then publish a patch release.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log
- **`qroom-forge`** — Add README.md inside the crate directory and set readme = "README.md" (published manifest currently says readme = false), then publish a patch release.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log
- **`qroom-hal`** — Add README.md inside the crate directory and set readme = "README.md" (published manifest currently says readme = false), then publish a patch release.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log
- **`qroom-mcp`** — Add README.md inside the crate directory and set readme = "README.md" (published manifest currently says readme = false), then publish a patch release.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log
- **`qroom-net`** — Add README.md inside the crate directory and set readme = "README.md" (published manifest currently says readme = false), then publish a patch release.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log
- **`qroomd`** — Add README.md inside the crate directory and set readme = "README.md" (published manifest currently says readme = false), then publish a patch release.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log

### D4 NO-CATEGORIES-AND-NO-KEYWORDS — 11 crate(s)

- **`claim-kind`** — Add categories and keywords to the manifest; crates.io browse and search will not surface this crate.
  - Owner: family-publish lane (source root /home/caseydigennaro/groksetup)
- **`disagree-keep`** — Add categories and keywords to the manifest; crates.io browse and search will not surface this crate.
  - Owner: family-publish lane (source root /home/caseydigennaro/groksetup)
- **`dual-surprise`** — Add categories and keywords to the manifest; crates.io browse and search will not surface this crate.
  - Owner: family-publish lane (source root /home/caseydigennaro/groksetup)
- **`lau-sheaf-cohomology`** — Add categories and keywords to the manifest; crates.io browse and search will not surface this crate.
  - Owner: repo owner SuperInstance/lau-sheaf-cohomology (Casey Digennaro) - no 2027-01-01 lane log
- **`mean-refuse`** — Add categories and keywords to the manifest; crates.io browse and search will not surface this crate.
  - Owner: family-publish lane (source root /home/caseydigennaro/groksetup)
- **`qroom-core`** — Add categories and keywords to the manifest; crates.io browse and search will not surface this crate.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log
- **`qroom-forge`** — Add categories and keywords to the manifest; crates.io browse and search will not surface this crate.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log
- **`qroom-hal`** — Add categories and keywords to the manifest; crates.io browse and search will not surface this crate.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log
- **`qroom-mcp`** — Add categories and keywords to the manifest; crates.io browse and search will not surface this crate.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log
- **`qroom-net`** — Add categories and keywords to the manifest; crates.io browse and search will not surface this crate.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log
- **`qroomd`** — Add categories and keywords to the manifest; crates.io browse and search will not surface this crate.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log

### D7 MISSING-V-TAG-FOR-A-PUBLISHED-VERSION — 9 crate(s)

- **`csfl-sync`** — Push the missing tag(s): v0.1.0, v0.1.1, v0.1.2, v0.1.3, v0.3.1. Older published versions have no git provenance.
  - Owner: repo owner SuperInstance/csfl-sync (Casey Digennaro) - no 2027-01-01 lane log
- **`determinism-cert`** — Push the missing tag(s): v0.1.4, v0.2.0. Older published versions have no git provenance.
  - Owner: repo owner SuperInstance/determinism-cert (Casey Digennaro) - no 2027-01-01 lane log
- **`eval-seal`** — Push the missing tag(s): v0.1.0. Older published versions have no git provenance.
  - Owner: repo owner SuperInstance/eval-seal (Casey Digennaro) - no 2027-01-01 lane log
- **`lau-sheaf-cohomology`** — Push the missing tag(s): v0.1.0. Older published versions have no git provenance.
  - Owner: repo owner SuperInstance/lau-sheaf-cohomology (Casey Digennaro) - no 2027-01-01 lane log
- **`prereg`** — Push the missing tag(s): v0.1.0, v0.1.1. Older published versions have no git provenance.
  - Owner: repo owner SuperInstance/prereg (Casey Digennaro) - no 2027-01-01 lane log
- **`sheaf-cohomology`** — Push the missing tag(s): v0.2.0. Older published versions have no git provenance.
  - Owner: repo owner SuperInstance/sheaf-cohomology (Casey Digennaro) - no 2027-01-01 lane log
- **`si-conservation-enforcer`** — Push the missing tag(s): v0.1.1. Older published versions have no git provenance.
  - Owner: repo owner SuperInstance/conservation-enforcer-rs (Casey Digennaro) - no 2027-01-01 lane log
- **`strip-check`** — Push the missing tag(s): v0.1.0. Older published versions have no git provenance.
  - Owner: repo owner SuperInstance/strip-check (Casey Digennaro) - no 2027-01-01 lane log
- **`traj-divergence`** — Push the missing tag(s): v0.1.0. Older published versions have no git provenance.
  - Owner: repo owner SuperInstance/traj-divergence (Casey Digennaro) - no 2027-01-01 lane log

### D13 PUBLISHED-MANIFEST-DRIFT — 4 crate(s)

- **`conservation-enforcer-rs`** — Published manifest disagrees with the default branch: version pub='0.1.0' repo='0.2.0'; license pub='MIT OR Apache-2.0' repo='MIT'; description pub='Conservation-law enforcement for LLM outputs, backed by a FLUX bytecode policy VM' repo='Passes LLM output through only if a FLUX bytecode policy halts within a cycle limit. Does not inspect the text.'. Decide which is the source of truth and republish.
  - Owner: repo owner SuperInstance/conservation-enforcer-rs (Casey Digennaro) - no 2027-01-01 lane log
- **`fluxvm`** — Published manifest disagrees with the default branch: version pub='0.1.1' repo='0.1.2'. Decide which is the source of truth and republish.
  - Owner: repo owner SuperInstance/flux-core (Casey Digennaro) - no 2027-01-01 lane log
- **`lau-sheaf-cohomology`** — Published manifest disagrees with the default branch: version pub='0.1.1' repo='0.2.0'. Decide which is the source of truth and republish.
  - Owner: repo owner SuperInstance/lau-sheaf-cohomology (Casey Digennaro) - no 2027-01-01 lane log
- **`lau-sheaf-spectrum`** — Published manifest disagrees with the default branch: version pub='0.1.0' repo='0.2.0'. Decide which is the source of truth and republish.
  - Owner: repo owner SuperInstance/lau-sheaf-spectrum (Casey Digennaro) - no 2027-01-01 lane log

### D10 NO-RUSTDOC-INDEX — 2 crate(s)

- **`qroomd`** — docs.rs serves the crate page but no rustdoc index - the page says the crate "is not a library" (no [lib] target, bin only). If it is meant to be a library, add a [lib] target and publish a patch release; otherwise accept that docs.rs will never show an API index.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log
- **`quilt-mhs-cli`** — docs.rs serves the crate page but no rustdoc index - the page says the crate "is not a library" (no [lib] target, bin only). If it is meant to be a library, add a [lib] target and publish a patch release; otherwise accept that docs.rs will never show an API index.
  - Owner: repo owner SuperInstance/quilt-mhs (Casey Digennaro) - no 2027-01-01 lane log

### D12 PLACEHOLDER-DESCRIPTION — 1 crate(s)

- **`qroom-core`** — Description 'QRoom room kernel — qroom-core' just restates the crate name. Write a real one-line description.
  - Owner: repo owner SuperInstance/qroom (Casey Digennaro) - no 2027-01-01 lane log

### D9 YANKED-VERSIONS — 1 crate(s)

- **`prereg`** — Versions 0.1.0, 0.1.1 are yanked on crates.io. Confirm that is intended; a yanked version still resolves for existing lockfiles.
  - Owner: repo owner SuperInstance/prereg (Casey Digennaro) - no 2027-01-01 lane log

### D11 README-HAS-NO-RUNNABLE-EXAMPLE — 17 crate(s)

- **`attempt-complete`** — README has no runnable example block (no ```rust use and no shell invocation). Add one.
  - Owner: repo owner SuperInstance/attempt-complete (Casey Digennaro) - no 2027-01-01 lane log
- **`erised-exocortex`** — README has no runnable example block (no ```rust use and no shell invocation). Add one.
  - Owner: repo owner SuperInstance/erised-exocortex (Casey Digennaro) - no 2027-01-01 lane log
- **`erised-seq`** — README has no runnable example block (no ```rust use and no shell invocation). Add one.
  - Owner: repo owner SuperInstance/erised-exocortex (Casey Digennaro) - no 2027-01-01 lane log
- **`eval-seal`** — README has no runnable example block (no ```rust use and no shell invocation). Add one.
  - Owner: repo owner SuperInstance/eval-seal (Casey Digennaro) - no 2027-01-01 lane log
- **`exoj-core`** — README has no runnable example block (no ```rust use and no shell invocation). Add one.
  - Owner: repo owner SuperInstance/exoj (Casey Digennaro) - no 2027-01-01 lane log
- **`fleet-cell`** — README has no runnable example block (no ```rust use and no shell invocation). Add one.
  - Owner: repo owner SuperInstance/fleet-cell (Casey Digennaro) - no 2027-01-01 lane log
- **`flux-exec-sheaf`** — README has no runnable example block (no ```rust use and no shell invocation). Add one.
  - Owner: flux-exec-publish lane (source root /home/caseydigennaro/flux-geometry)
- **`kat-coverage`** — README has no runnable example block (no ```rust use and no shell invocation). Add one.
  - Owner: repo owner SuperInstance/kat-coverage (Casey Digennaro) - no 2027-01-01 lane log
- **`lau-sheaf-cohomology`** — README has no runnable example block (no ```rust use and no shell invocation). Add one.
  - Owner: repo owner SuperInstance/lau-sheaf-cohomology (Casey Digennaro) - no 2027-01-01 lane log
- **`prereg`** — README has no runnable example block (no ```rust use and no shell invocation). Add one.
  - Owner: repo owner SuperInstance/prereg (Casey Digennaro) - no 2027-01-01 lane log
- **`relam-capacity`** — README has no runnable example block (no ```rust use and no shell invocation). Add one.
  - Owner: relam-publish lane (source root /home/caseydigennaro/relam-rs)
- **`relam-entropy`** — README has no runnable example block (no ```rust use and no shell invocation). Add one.
  - Owner: relam-publish lane (source root /home/caseydigennaro/relam-rs)
- **`relam-ks`** — README has no runnable example block (no ```rust use and no shell invocation). Add one.
  - Owner: relam-publish lane (source root /home/caseydigennaro/relam-rs)
- **`relam-numeric`** — README has no runnable example block (no ```rust use and no shell invocation). Add one.
  - Owner: relam-publish lane (source root /home/caseydigennaro/relam-rs)
- **`relam-transfer`** — README has no runnable example block (no ```rust use and no shell invocation). Add one.
  - Owner: relam-publish lane (source root /home/caseydigennaro/relam-rs)
- **`verdict-bind`** — README has no runnable example block (no ```rust use and no shell invocation). Add one.
  - Owner: repo owner SuperInstance/verdict-bind (Casey Digennaro) - no 2027-01-01 lane log
- **`write-witness`** — README has no runnable example block (no ```rust use and no shell invocation). Add one.
  - Owner: repo owner SuperInstance/write-witness (Casey Digennaro) - no 2027-01-01 lane log

---

## 5. Crates with zero defects

`act-replay`, `axis-echogram`, `axis-sheet`, `box-state`, `call-card`, `cell-shift`, `consensus-watch`, `devils-seat`, `e-process`, `error-demand`, `fleet-evidence`, `gguf-mmap`, `gsa-void`, `gsv-group`, `heading-kind`, `jcs-float`, `key-lines`, `kv-tier`, `layout-receipt`, `nmea-hdm`, `nmea-rot`, `nmea-rsa`, `nmea-vbw`, `pass-scope`, `scale-sense`, `snap-receipt`, `spasim-gpu`, `speed-kind`, `tminus-refine`, `view-axes`, `wire-letter`

---

## 6. Reproduction

Raw receipts from this audit are under `/tmp/psa/` (tarballs, API JSON, `ls-remote` output, docs.rs HTML, repo clones):

| file | contents |
|---|---|
| `/tmp/psa/roster.json` | the 77 crate/version pairs as parsed from the two roster files |
| `/tmp/psa/api_summary.json` | crates.io `/api/v1/crates/<name>` for all 77 |
| `/tmp/psa/tarball.json` | the published manifest of every crate, parsed from the downloaded tarball |
| `/tmp/psa/raw/tar/*.crate` | the 77 published tarballs as downloaded |
| `/tmp/psa/raw/lsremote/*.txt` | `git ls-remote` output per repository |
| `/tmp/psa/raw/docsrs/*.html` | the docs.rs page fetched for every crate |
| `/tmp/psa/valid_slugs_final.json` | the 104 slugs from `GET /api/v1/category_slugs` |
| `/tmp/psa/final.json` | the rows and defect list behind this report |

Every crates.io request carried `User-Agent: superinstance-fleet/1.0`. Every git read went through `git ls-remote`
and the git protocol; the GitHub REST API was not used. No request returned an unparseable body: the 77 crate API
records, the 77 dependency records and the 77 docs.rs pages all parsed, so no result in this report is "unknown".

