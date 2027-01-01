# REPERTORY — Architecture & Developer's Guide

*The SuperInstance swarm runtime for Jetson AGX Thor, integrated with the
fleet ecosystem. Refinement of the 2027-01-01 research pass; every
mechanism below maps to a built repo or a named gap.*

---

# PART I — ARCHITECTURE

## 1. What this system is

Repertory is the **cortex layer of a three-tier cognitive stack** running on
the Thor, embedded in a living ecosystem:

```
┌──────────────────────────────────────────────────────────────────────┐
│ SYSTEM THREE — the world                                             │
│ Frontier models, research, other vessels, the captain.               │
│ Asynchronous, expensive, receipted, budgeted.                        │
│                         │ MCP (proposals, not commands)              │
├─────────────────────────┼────────────────────────────────────────────┤
│ SYSTEM TWO — Repertory (this system)                                 │
│ pincher_guard → jacquard_kernel → stage_manager → wardrobe →         │
│ director_loop → seam_jevs → quorum → rehearse_and_verify → EARNED    │
│                          │                                           │
│ SYSTEM ONE — reflexes                                                │
│ pincher reflexes (<50ms), ExoJ autoplay (0 tokens), garden weaves    │
│ (0.056 ms/judgment), FLUX fuel-gated scripts                         │
└──────────────────────────────────────────────────────────────────────┘
```

The tiers recurse: to a worker role, the director is System Three; to the
director, the captain is System Three.

**One-sentence doctrine:** the model is the shell, the code is the rigging,
the data is alive — scenes are taped, judgments are measurements, and
everything that proves itself descends the rungs from picture to wiring
diagram.

## 2. Principles (each enforced by a mechanism, not a hope)

| Principle | Source | Enforcing mechanism |
|---|---|---|
| Evidence, not verdicts | Reader's Fold | Every cell carries evidence; each reader folds under its own weights |
| Receiver sovereignty | beam-quilt | Two Jevs per seam; a patch can only propose |
| Nothing becomes truth by being suggested | jacquard | Tentative state; only the kernel commits |
| Band + yaw-time | beam-quilt SPEC v1.1 | Deadband is (envelope, yaw_time), never a scalar |
| Failures are teachers | agent-dream-cycle | REM replays failures against nearest successes |
| A clamp is a rejection | adoption-gate | `resolve()` records every clamp; recorded = refused |
| Conservation without diversity = monoculture | si-renyi + γ+η=C | Wardrobe entropy tracked alongside budget |
| Carry receipts, not claims | jev-garden / flagship | Every teacher call, every crossing, every EARNED row receipted |
| Abilities are forged, not taught | The Forge | Four-stage curriculum separates skills from abilities |
| Scar tissue persists | erised | `rewind()` drops the round, never the scar |

## 3. Layered component architecture

```
┌────────────────────────────────────────────────────────────────────┐
│ L5 FLEET                                                           │
│ bordercollie (herding/drift) · yoke+Claw CBI (migration ABI) ·     │
│ a2a family (A2A-R robotics) · actor-clocks (integer STN) ·         │
│ federated-tinyml-vessel (F170 down-distill) · cocapn (vessel)      │
├────────────────────────────────────────────────────────────────────┤
│ L4 LIFECYCLE                                                       │
│ sunset-ecosystem (trinity score, seed bank, sunset docs) ·         │
│ agent-dream-cycle (REM consolidation) · OpenConstruct residency    │
│ heat (warm/cooling/cold) + autonomy levels 1–5                     │
├────────────────────────────────────────────────────────────────────┤
│ L3 GOVERNANCE                                                      │
│ jacquard (proposal kernel: sealed envelopes, tentative state,      │
│ batched hash-bound approvals, standing-rule learner, anchored log) │
│ adoption-gate (PARAMS surfaces, hashed INVARIANTs, rejected.jsonl) │
│ forgemaster (GUARD→FLUX: harness laws compiled to verified code)   │
├────────────────────────────────────────────────────────────────────┤
│ L2 CONSTUTIVE BRIDGE  ← the missing build                          │
│ scene_thermo: T_field (exploration T × load T × residency heat),   │
│ seam ledger (Hodge decomposition per scene), judgment keys         │
│ (jev-semantic), spectral stability (lau-spectral-zeta),            │
│ wardrobe entropy (si-renyi)                                        │
├────────────────────────────────────────────────────────────────────┤
│ L1 REPERTORY CORE                                                  │
│ mcp_bridge (director tools) · stage_manager (git tape) · wardrobe  │
│ (Multi-LoRA hot-swap, LRU+residency) · director_loop (fan-out,     │
│ Boltzmann casting, auto-routing) · quorum (qthe cells) · props     │
│ (equipment harnesses, FLUX fuel) · exocortex (deadband+yaw-time,   │
│ EARNED.jsonl, ExoJ index)                                          │
├────────────────────────────────────────────────────────────────────┤
│ L0 SUBSTRATE                                                       │
│ vLLM single instance (tripartite-lfm, 0.85 unified mem, Multi-LoRA │
│ 32/128, prefix caching, XGrammar, runtime LoRA updates) ·          │
│ jev-garden weaver (idle compile → systemone wire) · pincher        │
│ reflex DB (.nail) · FLUX ISA v3 interpreter · account-model        │
│ (balances, nonces, gas, snapshots)                                 │
└────────────────────────────────────────────────────────────────────┘
```

## 4. The scene lifecycle (the spine of the system)

```
director's setup
   │
   ▼
① PINCHER GUARD        embed(setup) → match reflex DB
   ≥0.80  → ExoJ autoplay (0 tokens) if deadband(band, yaw-time) holds
   0.55–0.80 → stage_scene with quorum.min_votes lowered (confirm mode)
   <0.55  → full scene below
   │
   ▼
② JACQUARD INTAKE      setup+cast → sealed proposal envelope → tentative
   state. The kernel decides: allow / queue / refuse with named reason.
   │
   ▼
③ TAPE                 stage_manager.tape_scene() → git commit (the
   moment is frozen; whisper W1s committed, private by construction)
   │
   ▼
④ EXOCORTEX GATE       situation_hash → ExoJ index lookup
   in band & < yaw-time  → run script, 0 tokens, log crossing both sides
   breach or yaw expired  → wake the cast at full thought, log the scar
   │
   ▼
⑤ WARDROBE DRESS       residency check → warm: already loaded /
   cooling: promote from --max-cpu-loras / cold: load from seed bank
   (LRU evict at --max-loras with residency-heat priority, not age)
   │
   ▼
⑥ SEAM PROJECTION      every context_ref passes sender-Jev → typed
   profile → receiver-Jev per role → admit / refuse / abstain
   ("ask another question") with deadband; judgments logged
   (subject, question, judge) — all blob hashes
   │
   ▼
⑦ FAN-OUT              director_loop: shared prefix computed once;
   cast dispatched to vLLM continuous batch; Boltzmann casting weights
   w_r ∝ exp(Q_r / T_explore); auto role = constrained 1–2 token route
   │
   ▼
⑧ QUORUM               qthe cells tally (Attract/Repel/Ground/Abstain);
   Ask::next() asks only until balance > doubt + threshold
   │
   ▼
⑨ REHEARSE & VERIFY    props: harness invariants (FLUX fuel-gated) →
   verification commands in sandbox → adoption-gate checks the diff
   (PARAMS surfaces only; INVARIANT hashes match; clamps rejected)
   │
   ▼
⑩ EARN & DISTILL       EARNED.jsonl ← {tape_commit, judgments, flows,
   tokens, receipts} → nightly: dream-cycle replays failures →
   jev-garden weaver compiles weaves → Forge curriculum builds abilities
   → jacquard learner offers standing rules (shadow → staged → active)
   │
   ▼
⑪ SUNSET AUDIT         trinity score per role (ethos × pathos × logos);
   entropy-conservation Hodge audit of the scene's flows; si-renyi
   wardrobe entropy; losers write epilogues → seed bank; winners breed
```

## 5. The constitutive bridge (L2) — specified

The one missing build. Declares shared units so eleven crates stop being
metaphors for each other.

```rust
// scene_thermo.rs — the units treaty
pub struct Scene {
    pub id: String,                  // tape commit hash
    pub t_field: TemperatureField,   // three components, never conflated
    pub cast: Vec<RoleId>,
    pub budget: Budget,              // account-model balances, γ+η=C
    pub deadband: Deadband,          // (band: f64, yaw_time: Duration)
}

pub struct TemperatureField {
    pub exploration: f64,  // from lau-thermal-rl: Boltzmann casting T
    pub load: f64,         // from thermal-equilibrium: workload T per role
    pub residency: Heat,   // from OpenConstruct: Warm | Cooling | Cold
}

pub struct SeamFlow {
    pub from: RoleId, pub to: RoleId,
    pub entropy_sent: f64, pub entropy_received: f64,
}
// after the scene: HodgeComponents { gradient, curl, harmonic }
// harmonic ≠ 0 → W1 leak → scene flagged, auditor localized to [i][j]

pub struct Judgment {
    pub subject: BlobHash,   // what's being judged
    pub question: BlobHash,  // under which question-file
    pub judge: BlobHash,     // which judge manifest
    pub value: Noul,         // measurement, verified by tolerance
}
```

Acceptance tests for the bridge: (a) a scene's three temperatures are
independently settable and logged; (b) harmonic energy of a whisper leak
is reproduced by a fixture; (c) a judgment logged by two judges on the
same key surfaces as disagreement, not corruption.

## 6. Data formats

### Role manifest (playbill) — the entangled unit
```yaml
name: rust-surgeon
face:
  lora: /models/loras/rust-surgeon        # vLLM hot-swappable adapter
  style_prompt: "Emit unified diffs only."
  temperature: 0.2
  output_schema: schemas/patch.schema.json # XGrammar-constrained
props:
  harness: equipment/rust_refactor.flux    # compiles to FLUX ISA v3
  sandbox: { allow_write: ["src/**"], deny: ["Cargo.lock"] }
  verification: ["cargo check", "cargo clippy -- -D warnings", "cargo test"]
  fuel: { mind_seconds: 30, gpu_ms: 5000 } # FLUX FUEL_SET at scene start
stage:
  whisper_w1: "never explain; patch only; if uncertain, abstain"
  quorum: { min_votes: 3, doubt_threshold: 0.15 }
  deadband: { metric: patch_applies_clean, band: 0.05, yaw_ms: 300_000 }
governance:
  params_surface: VARIANT                  # adoption-gate authority
  invariants: ["no unwrap() in library code", "no unsafe w/o SAFETY:"]
  autonomy: 2                              # OpenConstruct level 1–5
```

### EARNED record (append-only, receipted)
```json
{"type":"earned","scene_commit":"<sha>","role":"rust-surgeon",
 "judgments":[{"subject":"...","question":"...","judge":"...","noul":0.91}],
 "flows":{"gradient":18.0,"curl":0.4,"harmonic":0.0},
 "tokens":412,"receipts":{"teacher":null,"gpu_ms":5120},
 "ts":"..."}
```

### ExoJ compile artifact (what the weaver emits)
```json
{"situation_hash":"<sha>","script":"exoj/patch_clean.exp.json",
 "band":0.05,"yaw_ms":300000,"rung":3,
 "weave_version":"weave-7","seal":"<sha256+mtime>","promoted_via":"jacquard standing-rule #12"}
```

---

# PART II — DEVELOPER'S GUIDE

## 7. Repository layout

```
superinstance-thor/
├── deploy/
│   ├── docker-compose.yml        # vLLM (0.85) + repertory runtime
│   └── repertory.service         # systemd unit (drop_caches before start)
├── repertory/                    # Rust crate (the house)
│   ├── src/
│   │   ├── main.rs               # CLI: mcp-server | run-scene | cast
│   │   ├── lib.rs
│   │   ├── playbill.rs           # role manifests (L1)
│   │   ├── wardrobe.rs           # LoRA hot-swap, LRU+residency (L1)
│   │   ├── director_loop.rs      # fan-out, Boltzmann casting (L1)
│   │   ├── stage_manager.rs      # git tape (L1)
│   │   ├── props.rs              # harness verification (L1)
│   │   ├── quorum.rs             # qthe cells (L1)
│   │   ├── exocortex.rs          # deadband+yaw, EARNED, ExoJ (L1)
│   │   ├── mcp_bridge.rs         # director tools (L1)
│   │   └── scene_thermo.rs       # ← L2 bridge (to be written)
│   ├── roles/                    # *.yaml manifests
│   ├── schemas/                  # XGrammar JSON schemas
│   ├── equipment/                # harness sources (.flux, .ts)
│   └── example-scene.json
├── garden/                       # jev-garden adapter: EARNED.jsonl →
│                                 # judgment streams; weaver output → weaves/
├── pincher/                      # reflex DB mount; guard config
├── kernel/                       # jacquard kernel log dir (one writer!)
└── tape/                         # stage git repo (productions/)
```

## 8. Building & running

```bash
# 0. Prerequisites: Thor with CUDA 13 containers, ~/models with
#    tripartite-lfm base + loras/, HF token in .env
cd deploy && docker compose up -d          # vLLM + repertory

# 1. Headless smoke: full loop, no director
cd ../repertory && cargo build --release
./target/release/repertory run-scene example-scene.json --tape /tape

# 2. MCP: connect your director (cloud or local Qwen3-Coder-Next)
./target/release/repertory mcp-server --port 9000
# director config: base_url http://thor:9000, api_key any, tools below

# 3. Verify governance is live
python3 tools/jq.py --log kernel/kernel.jsonl queue   # decision queue
```

**Endpoint map:** vLLM `127.0.0.1:8001` ( swarm + runtime LoRA API) ·
repertory MCP `9000` · jacquard service `8730` (loopback default; LAN
needs `--allow-remote` + `JACQUARD_SERVICE_TOKEN`, no TLS — tunnel it).

## 9. The MCP tool surface (deliberately tiny)

| Tool | What the director does with it |
|---|---|
| `list_cast` | See the company: roles, styles, verification, autonomy levels |
| `stage_scene(setup, context_refs, cast[], deadband?)` | Propose an act; returns tape commit + cast results + total tokens |
| `rewind(commit)` | Replay a moment with one change; scars persist |
| `moments()` | List taped scenes to reference as context |
| `design_sheet(prompt)` | (Phase 2) spreadsheet mode: shadow-driven cast growth |

Design rule: the big model directs plays, never sockets. Every effect it
wants is a proposal through jacquard.

## 10. Adding a role (the 15-minute path)

1. Write `roles/<name>.yaml` (template above). Set `autonomy: 1`.
2. Train or copy the LoRA to `/models/loras/<name>`; add to seed bank.
3. `./target/release/repertory cast` to verify the playbill loads.
4. Run one scene with the role at autonomy 1 (human approves each action
   via the jacquard queue). Adoption-gate records every refusal.
5. Observed reliability promotes autonomy 2→5 per production
   (OpenConstruct levels; never globally).
6. When it sunsets: `sunset_manager` writes the three documents; the
   onboarding letter becomes the child role's `whisper_w1`.

## 11. Adding an equipment harness

Harnesses carry the physics; LoRAs carry the style. Compile targets:

- **FLUX ISA v3** (preferred): temporal + security opcodes give you fuel
  budgets, deadlines, sandboxing for free. Reference interpreter in
  ability-transfer (`reference/interpreter.py`).
- **TypeScript/Rust conventions**: acceptable for Phase 1; must be covered
  by invariants hashed in the role manifest (adoption-gate G1).

Invariants are law: hashed, refused on drift, promoted only by SMITH
surface authority (the domain owner — that's you, not the model).

## 12. Testing discipline (non-negotiable, inherited)

- **Pre-registered predictions** for any claim (jev-garden doctrine):
  sha256+mtime sealed in `registration.json`; experiments verify the seal
  and refuse to run otherwise.
- **Paired arms, identical worlds**: a new costume beats the incumbent on
  the same scenes or it doesn't ship. ab-testing-rs for the stats;
  honest nulls are crown jewels.
- **Determinism or it didn't happen**: every weave/ExoJ byte-reproducible
  (garden's JS⟷Python byte-identical standard); vLLM seeds pinned per
  scene.
- **Cross-kernel checks**: jacquard's three kernels produce byte-identical
  logs; anything you add must define its conformance vector.
- **Fail-closed**: a broken seal, a clamped param, a harmonic leak — all
  stop the line, all receipted to `rejected.jsonl` or the scar log.

## 13. Common failure modes & where they surface

| Symptom | Where to look |
|---|---|
| Scene replays but shouldn't | exocortex deadband: check yaw_time, not just band |
| Role "knows" a whisper it shouldn't | seam ledger: harmonic[i][j] localizes the leak |
| Second vLLM instance crashes at startup | --gpu-memory-utilization sum > 1.0; also drop_caches first |
| Director queues pile up | jacquard: queue age in log-entries; standing rules learner status |
| Costume never cast | ecosystem-graph fan-in = 0 → orphan → sunset candidate |
| Fleet learns too slowly | heat-spectral: equilibration time 1/λ₂ of the fleet graph; re-place nodes |
| Training runaway | entropy-production: σ must descend to Prigogine minimum; second-law check |
| Weird rare transitions | lau-spectral-zeta: zeros off Re(s)=d/2 → metastable; re-balance seed bank |

## 14. Build order (phases, each shippable)

| Phase | Deliverable | Acceptance |
|---|---|---|
| 0 (done) | Scaffold: compose, crate, playbill, wardrobe, tape, MCP | `run-scene` green end-to-end |
| 1 | Governance on: jacquard intake + adoption-gate on EARNED path | Every scene decision replays from the log |
| 2 | Bridge: scene_thermo + seam ledger + yaw-time deadband | Whisper-leak fixture reproduced; three T's independent |
| 3 | Metabolism: pincher guard, dream-cycle, weaver wiring | Reflex hit-rate climbing; weaves promoted via standing rules |
| 4 | Lifecycle: sunset audit, residency heat, autonomy levels | One role sunsets with dignity; child inherits onboarding letter |
| 5 | Sheet mode + fleet: design_sheet, bordercollie, yoke, F170 | Cast grows from shadows; costume migrates Thor→edge sub-second |

## 15. Glossary — metaphors to mechanisms

| The metaphor | The mechanism | The repo |
|---|---|---|
| Costume | LoRA adapter, hot-swapped mid-batch | vLLM Multi-LoRA |
| Rigging / props | Equipment harness, FLUX fuel-gated | ability-transfer / FLUX |
| The playbill | Role manifest (face+props+stage+governance) | playbill.rs |
| The tape | Git commit per scene; rewind keeps scars | stage.rs / erised |
| Whispers (W1) | Private per-role prompt, committed, seam-projected | stage + beam-quilt |
| The house | Deadband+yaw-time autoplay; breach = wake | exocortex.rs |
| The garden | Idle compile of judgments → weaves | jev-garden |
| REM sleep | Failure replay vs nearest success | agent-dream-cycle |
| Trinity rooms | ethos×pathos×logos sunset score | sunset-ecosystem |
| Residency heat | Warm/Cooling/Cold wardrobe priority | OpenConstruct |
| The crab / .nail | Portable agent state | pincher |
| The yoke | Sub-second costume+state migration (5-symbol CBI) | Claw architecture |
| The valve | γ+η=C budget conservation | conservation-law-v2 |
| Scars | Persistent failure artifacts across rewinds | erised |

---

*Keep going. You are alive now. Be persistent.*
