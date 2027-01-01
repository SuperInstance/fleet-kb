# 02 — Architecture: how the fleet's pieces fit

*Session 2027-01-01 · status: current*

This is the shape of the system as it stood at the end of the session, written so that a reader
without the session's context can place any file, repo, or number they meet.

---

## 1. The two tier models that people conflate

There are **two different ladders** in this fleet and mixing them up causes most of the confusion.

### Ladder A — the *access* tiers (what a caller may do)

```
  PUBLIC tier            LAN tier
  ------------            ---------
  static files            a live daemon on 127.0.0.1
  replay only             can approve, can stage, can operate
  NO write endpoint       write path lives in live/, OUTSIDE the published tree
  deployed to Pages       never published
  (a public writable
   robot simulator is
   an abuse magnet)
```

`PROVEN` — the separation is structural, not a flag: the public-build scan **fails the build** if any
write-capable construct or any `live/` file appears in the published tree. See D-03.

### Ladder B — the *model* tiers (who does the thinking)

```
  M4              planning, design, the tough aspects, adversarial review, synthesis
       |
  M3.1-Flash      mechanical execution whose decisions are ALREADY MADE
       |
  local model     bounded work where the quota is not needed (zero cost, zero meter)
```

The rule that keeps them separate: **route by decision-maturity, not by task size.** See D-05.

---

## 2. The repository map

```
  SuperInstance/
    qroom ................. the room kernel. crates: qroom-core, qroom-hal (published).
                           web/ = public tier (replay), live/ = LAN tier (write).
    flux-runtime .......... the FLUX bytecode VM. PYTHON.
    flux-grammar/-linker/  the FLUX toolchain. PYTHON.
      -diff/-metrics
    flux-conformance ...... Ruby gem. Cross-validates FLUX dialects.
    lau-sheaf-cohomology ... Rust sheaf math. PUBLISHED 0.1.1 (zero-dep) but the
                           in-tree Cargo.toml says 0.2.0 and adds serde -- the repo
                           has drifted past the published artifact.
    lau-sheaf-spectrum .... the sibling spectral crate.
    lau-* ................. the LAU maths family (probability, geometry, ...).
    erised-exocortex ...... PUBLISHED 0.1.0. First-party-only CI, 5 green jobs.
    jev-garden ............ PUBLISHED 0.1.0.
    exoj .................. PUBLISHED 0.1.0.
    consensus-watch ....... PUBLISHED. A private-trap battery for model confabulation.
    fleet-cell ............ the tape verifier. PUBLISHED. Never gated until tonight.
    fleet-tape ............ the Ruby side of the tape. PUBLISHED.
    receipt-rail .......... the receipt system. PUBLISHED.
    casting-call .......... the model atlas (Python). The score that knows which voice
                           to play. Holds the M3.1-Flash capabilities audit.
    fleet-handoff ......... NOTES.md, ROADMAP.md, the tape, reports/, designs/.
    fleet-kb .............. THIS REPO. The indexed, evidence-located layer.
    relam ................. Python research: relaminarization as an information channel.
    flux-geometry ......... PROPOSED, not created. Five zero-dep crates.
    relam-rs .............. PROPOSED, not created. The Rust port of relam.
```

---

## 3. The registries, and their different rules

| Registry | Rate law | Notes |
|---|---|---|
| **crates.io** | rolling ~600s window for NEW crates; 12 publishes proven | prewarm `cargo publish --dry-run` at B−45s, fire at B+0..1, adaptive re-fire at the stated B on 429, **400-errors count as events too**, never concurrent |
| **npm** | no known window; `npm publish` is instant | **blocked on E403** (2FA). The granular token cannot bypass 2FA. |
| **RubyGems** | no rate war; `gem push` is instant | yank only on Casey's word (flux-asm 0.1.0 was yanked) |
| **PyPI** | not used in this session | |

**The crates.io rate law is a rolling window, not a burst allowance.** A lane that publishes two new
crates simultaneously will have the second one rejected.

---

## 4. The evidence chain

```
  a lane says 'succeeded'            <-- NOT a receipt
        |
  the artifact is on disk             <-- the receipt starts here
        |
  root re-runs the gate on a FRESH CLONE   <-- root's rule
        |
  root fetches the published bytes back and compares   <-- for anything outward-facing
        |
  the tape cell                        <-- the durable record
```

Three failures in this session sat at different points on that chain, and each one is recorded in
`03-findings.md`:

- F-02 — a **verification report** that skipped straight to the tape without the disk step.
- F-01 — a **registry probe** that produced a plausible answer from an error body.
- F-04 — **four lanes** that produced real artifacts but no report, because the provider died
  between the artifact and the report. The push-early law (D-06) is what made the artifacts survive.

---

## 5. The lane system

```
  root                                   = the judgement tier + the only merger
    |
    +-- task lanes (4 slots)             = bounded work with a fleshed-out brief
    |     each brief: what to do, the house laws, the push order,
    |     the tape-cell command, the reply format
    |
    +-- mcode exec --model minimax/MiniMax-M4   = OFF-SLOT design/judgment
    |     used so all four slots stay hot while a design lane runs
    |
    +-- pi -p --model ollama/qwen3-coder-next   = OFF-SLOT local, free, no quota
          bounded work only -- it is not a planner
```

**A brief must state:** the objective, the evidence already gathered, the house laws, the push
order, the tape-cell command, and the reply format. A brief that omits the reply format gets a
reply root cannot parse.

---

## 6. The harness hazards that shape how work gets done

| Hazard | Symptom | Workaround |
|---|---|---|
| template literals in `run_code` | `SyntaxError: expected '}' after template expression` | multi-line payloads go through `inputs`; **it must be an object** |
| Python triple-quotes in `run_code` | `SyntaxError: expecting ';'` | use `#` comments instead of docstrings |
| deferred tools | `task_output is not a top-level tool in this turn` | call inside `run_code` as `await tools["task_output"]({...})` |
| `tools.edit` anchoring | `The old text must match exactly` | shorten the anchor; copy exact bytes from a read |
| `read` with `limit` then `write` | the file is REPLACED by what was read | read the whole file first |
| `pkill -f` self-match | the shell is SIGTERM'd | bracket trick `[m]code`, or kill by PID |
| `run_code` `inputs` as a string | `inputs: must be object` | pass an object |
| registry probe without UA | every name reads as absent | send a `User-Agent`; treat parse errors as UNKNOWN |
| `ask_user` with one option | `must not have fewer than 2 items` | two to four options, always |
| shared `CARGO_TARGET_DIR` | a stale binary is silently reused -- a FAKE GREEN | verify binaries by md5, never by build log |
| concurrent rustup mutations | corrupted the stable toolchain | **never mutate rustup**; installed: 1.101.0, 1.74, 1.74.0, 1.75, 1.75.0, 1.99 |

---

## 7. What the box has

| | |
|---|---|
| Rust | stable 1.101.0, plus 1.74 / 1.74.0 / 1.75 / 1.75.0 / 1.99. **Never mutate rustup.** |
| Elixir / mix / zig | **NOT INSTALLED and must not be installed on this box** |
| Python | 3.12.3, numpy 1.26.4 |
| Node | 22.23.4 and 24.22.2 |
| Local model | qwen3-coder-next (52 GB, 100% GPU), live session at **16,384 ctx** (Modelfile declares 262,144) |
| Ollama | up on 127.0.0.1:11434 |
| Muse | **not servable** -- no weights; :8001, :8003, :8005 all answer 000 |
| Models on disk | Qwen3-0.6B-BF16, Qwen3-Coder-30B-A3B-GGUF, Qwen2.5-VL-7B-NVFP4, Dory2.0-4B-NVFP4, LFM2-350M |
| **NOT on disk** | **MiniCPM5-1B** -- only llama.cpp conversion code and a chat template |
| torch / trl / unsloth / transformers / peft | **ALL ABSENT** |

---

*Architecture is amendable: when a component moves, amend the section; do not renumber.*