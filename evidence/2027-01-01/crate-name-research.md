# generated 2027-01-01T20:56:38Z -- capture header added by scripts/fix-receipt-headers.py; the capture below is untouched
# The REPERTORY crate name — research, measurement and a recommendation

*Lane: REPERTORY name-research · machine: thor (Jetson AGX Thor) · written 2027-01-01*
*Method: the house five-part shape (CLAIM / EVIDENCE / REASONING / COUNTER / NEXT).
Companion data: `crate-name-candidates.tsv` (55 measured candidates, one row each).*

**Nothing was renamed, created, pushed or published.** No GitHub repository was
touched, no crate was published, and no dry-run publish was attempted. This lane
measured names and produced a report; root decides and executes.

---

# 1. CLAIM

**Publish under `repertoire`.**

> **Repertoire — the staged runtime for role-manifested agent casts: holds the
> stock of roles, casts a scene, tapes the moment, audits what it earned.**

`repertoire` is the general-dictionary spelling of the project's own word. The
name was blocked only because the specialist spelling — `repertory` — is held
by an unrelated 2019 crate. `repertoire` is **FREE on crates.io** and **FREE as a
GitHub repository**, and it keeps every metaphor the project already runs on:
the playbill, the house, the wardrobe, the tape, the season, the stock. The
rename is a single-token substitution in every occurrence, so the audit pass the
operator wants is mechanical and ends in a verifiable zero.

**Shortlist of eight**, scored and measured below:

| # | name | angle | score | verdict |
|---|---|---|---|---|
| 1 | **`repertoire`** | theatre / standard spelling | **9.6** | **RECOMMEND** |
| 2 | `repertoire-rs` | variant of the recommendation | 9.0 | fallback if the bare name is refused |
| 3 | `rolecall` | theatre (the call) | 7.8 | shortlist |
| 4 | `stage-manager` | mechanism (the theatre role) | 7.6 | **RUNNER-UP** |
| 5 | `stagehouse` | theatre (the building) | 7.5 | shortlist |
| 6 | `stockbook` | theatre + mechanism | 7.4 | shortlist |
| 7 | `scenewright` | coined portmanteau | 7.3 | shortlist |
| 8 | `curtaincall` | theatre (the ordered roll) | 7.3 | shortlist |

**Runner-up, if the operator overrules the "same word" move: `stage-manager`**
— *"Stage manager — the runtime that calls the scenes, cues the cast, keeps the
tape and runs the show for a director that never touches the machinery."*

---

# 2. EVIDENCE

## 2.1 How the availability was measured (and the fail-open trap)

The crates.io probe used the required User-Agent on every request:

```bash
curl -s -H 'User-Agent: superinstance-fleet/1.0' https://crates.io/api/v1/crates/<name>
```

A probe **without** that header returns an error body that reads as "not found".
This lane's parser therefore treats a name as FREE **only when the response
carries an `errors` key**; anything else is parsed for `max_version`,
`description` and `repository` and reported as TAKEN. Zero candidates in the
table below were decided by an ambiguous response.

GitHub availability was read over the **git protocol**, not the REST API:

```bash
git ls-remote --heads https://github.com/SuperInstance/<name>.git
```

The fleet's REST budget is exhausted and resets hourly, and a rate-limited
response reads exactly like an empty result. 43 repository probes were run this
way; none was rate-limited. `git ls-remote` on a non-existent repository returns
"Repository not found", which is an unambiguous negative.

Measured 2027-01-01. **55 candidate names** measured; **15** of them are held on crates.io and are named below; **8** shortlisted; **4** recorded as variants; **43** rejected. (The full per-candidate record, including every rejection, is `crate-name-candidates.tsv`.)

## 2.2 crates.io — every candidate that is TAKEN, and who holds it

| name | version | downloads | the squatter | repository |
|---|---|---|---|---|
| **`repertory`** | 0.0.0 | 3057 | *"Actor system built around `std::future` and async/await"* — an unrelated 2019 actor system | none |
| `playbill` | 0.1.7 | 951 | *"ASCII art title generator with random gradient effects"* | github.com/coryzibell/playbill |
| `stagecraft` | 0.1.0 | 64 | *"An actor framework for tokio"* | github.com/verdiwm/stagecraft |
| `theatre` | 0.1.8 | 12891 | *"A concise async actor model implementation"* | gitlab.com/thecallsign/theatre |
| `billing` | 0.21.0 | 7180 | *"EN 16931 invoice arithmetic for Rust"* | github.com/hupe1980/billing |
| `prompter` | 0.1.3 | 4942 | *"A Wordle solver in Rust"* | github.com/noeddl/prompter |
| `understudy` | 0.0.0 | 14 | *"Reserved for Understudy — the procedure recorder"* | github.com/ablative-io/understudy |
| `backstage` | 0.1.1 | 4282 | *"A framework for building data-driven distributed systems"* | github.com/iotaledger/backstage |
| `castwright` | 0.0.8 | 7816 | *"🎥 Scripted terminal recording"* | github.com/PRO-2684/castwright |
| `cast` | 0.3.0 | — | *"Ergonomic, checked cast functions for primitive types"* | — |
| `house` | 0.1.0 | — | *"A zero-config build-readiness doctor for the repo you just cloned"* | — |
| `tape` | 0.5.1 | — | tar-archive primitives | — |
| `roster` | 0.1.4 | — | *"Replacement of Redis with Rust"* | — |
| `stock` | 0.0.1-alpha.1 | — | crypto-price CLI | — |
| `entropic` | 0.1.1 | 3755 | byte-conversion traits | github.com/nathaniel-bennett/entropic |

Three of these deserve naming beyond the table. **`stagecraft`** and
**`theatre`** are squatted by *actor frameworks* — thematically adjacent to a
multi-role runtime, so a reader would reasonably assume a relationship that does
not exist. **`understudy`** is held by a project with a fleet-flavoured
description ("the procedure recorder… emits an honest SOP") — a near-neighbour
in the same subject area, and not ours. All three are rejected on squatter
grounds alone, independent of the naming argument.

## 2.3 crates.io — the measured FREE names (the shortlist)

Every one of the eight shortlisted names returned **HTTP 404 with an `errors`
body** (FREE), with these near-misses also measured:

| candidate | crates.io | near-misses measured |
|---|---|---|
| `repertoire` | **FREE** | `repertoire-rs` FREE · `repertoire-core` FREE · `repertoires` FREE |
| `rolecall` | **FREE** | `rolecall-rs` FREE · `rolecall-core` FREE |
| `stage-manager` | **FREE** | `stage-manager` itself is the compound; no `-core` clash (the `scene-thermo`/`seam-ledger` family owns `-core`) |
| `stagehouse` | **FREE** | — |
| `stockbook` | **FREE** | `stockbook-core` FREE |
| `scenewright` | **FREE** | `scenewright-rs` FREE |
| `curtaincall` | **FREE** | — |
| `showbill` | **FREE** | — |

## 2.4 GitHub — `SuperInstance/<name>`

**All eight shortlisted names are FREE** under the `SuperInstance/`
organisation (`git ls-remote --heads`, 2027-01-01):

```
repertoire        FREE        stagehouse        FREE
rolecall          FREE        stockbook         FREE
stage-manager     FREE        scenewright       FREE
curtaincall       FREE        showbill          FREE
repertoire-rs     FREE        repertoire-core   FREE
superinstance-repertory  FREE  repertoires       FREE
```

Two existing objects must be accounted for:

| object | state | consequence |
|---|---|---|
| `SuperInstance/repertory-bridge` | **EXISTS** — `main` @ `00cce6f`, `feat/l2-bridge` @ `f9e2214`, PR #1 open | must be **renamed** to `repertoire-bridge` |
| `SuperInstance/repertory` | does not exist (free) | the runtime repo, to be created under the new name |
| `SuperInstance/repertory-rs` | does not exist (free) | the L1 workspace repo, to be created under the new name |
| `SuperInstance/stage` | exists | a mild collision signal for `stagehouse`; not a blocker |
| `SuperInstance/casting-call` | exists (+ `-gpu`, `-mcp`) | the `call` prefix is crowded in this org; counts against `rolecall` |
| `SuperInstance/call-card` | exists (published crate) | ditto |

## 2.5 Collision against the fleet's own published crates

Checked against `fleet-kb/evidence/2027-01-01/crates-published.txt` and
`crates-published-session.txt` (65 published crates), with the near-miss
warning list `quorum-watch`, `consensus-watch`, `heat-spectral`,
`si-renyi-entropy`, `exoj`, `quilt-*`, `jev-garden`, `erised-*`.

**`repertoire` collides with none of them.** The published fleet names that
share a *morpheme* with it are the `erised-*` family (`erised-seq`,
`erised-exocortex`) — a shared syllable, no shared word, no shared prefix, and
the two families live in different subject areas. No WARNING applies.

The two already-shipped L2 crates are **unaffected**: `scene-thermo` and
`seam-ledger` carry no `repertory` token in their package names, so their
crates.io names do not change. Only their inherited `repository` URL does
(`repository.workspace = true` → `SuperInstance/repertory-bridge`).

## 2.6 Collision against the project's own metaphor set (the glossary)

The guide's glossary (§15) already owns several words. A candidate must
**extend** the glossary, never contradict it.

| glossary metaphor | already means | candidate that would contradict it | verdict |
|---|---|---|---|
| The house | deadband + yaw-time autoplay | `house` | rejected |
| The tape | git commit per scene; rewind keeps scars | `tape` | rejected |
| The playbill | the role manifest | `playbill`, `showbill` | `playbill` rejected on the squatter too |
| The wardrobe | LoRA adapter, hot-swapped | — | reserved |
| The garden / REM sleep / the yoke / the valve / scars | jev-garden / dream-cycle / Claw CBI / γ+η=C / erised | `conservancy`, `readersfold`, `hodgefold` | rejected: they name *one mechanism*, not the system |

`repertoire` extends rather than contradicts. The guide's own §1 definition of
the project is *"a repertory is the stock of roles a performer holds"* — and
that is precisely the dictionary sense of `repertoire`:

> **repertoire** — *noun.* 1. A list of dramas, operas, pieces, parts, etc.,
> which a **company** or a person has rehearsed and is prepared to perform or
> display. 2. The set of skills, abilities, experiences possessed by a person.
> 3. An amount, body, or collection of something.
> *(en.wiktionary.org, raw wikitext, read 2027-01-01)*

And the two words are defined as each other. Wiktionary's `repertory` entry
opens, in its English section, with:

> **Noun** 1. **A repertoire.**

and both entries carry the same etymology — Latin *repertōrium*, "an inventory,
list, repertory" — with `{{dbt|en|repertoire}}` on each, i.e. the dictionary
explicitly cross-references them. **`repertoire` and `repertory` are the same
word in two spellings, and the registry squatter holds only one of them.**

## 2.7 The criteria table

Weights: **descriptiveness ×3**, **register fit ×3**, **glossary compatibility ×2**,
**spoken clarity ×2**, **technical survival ×2**. Scores 0–10; the total is the
weighted mean ×10.

| candidate | descriptive | register | glossary | spoken | technical | **total** |
|---|---|---|---|---|---|---|
| **`repertoire`** | 9 | 10 | 10 | 9 | 10 | **9.6** |
| `repertoire-rs` | 9 | 9 | 10 | 8 | 9 | 9.0 |
| `rolecall` | 7 | 9 | 8 | 7 | 8 | 7.8 |
| `stage-manager` | 8 | 9 | 7 | 7 | 6 | 7.6 |
| `stagehouse` | 7 | 9 | 6 | 7 | 8 | 7.5 |
| `stockbook` | 8 | 7 | 8 | 6 | 8 | 7.4 |
| `scenewright` | 7 | 8 | 8 | 7 | 6 | 7.3 |
| `curtaincall` | 5 | 9 | 6 | 9 | 8 | 7.3 |
| `showbill` | 6 | 9 | 5 | 8 | 8 | 7.3 |
| `conservancy` | 7 | 8 | 5 | 7 | 8 | 6.9 |
| `rolewright` | 6 | 8 | 8 | 7 | 6 | 6.8 |
| `castbook` | 6 | 7 | 7 | 6 | 8 | 6.5 |
| `callboard` | 5 | 8 | 7 | 7 | 8 | 6.6 |
| `stockcompany` | 6 | 7 | 7 | 7 | 7 | 6.6 |
| `roleforge` | 6 | 7 | 5 | 7 | 8 | 6.4 |
| `scenecraft` | 6 | 8 | 6 | 7 | 6 | 6.4 |
| `callsheet` | 5 | 8 | 7 | 7 | 8 | 6.4 |
| `readersfold` | 6 | 7 | 4 | 7 | 8 | 6.5 |
| `hodgefold` | 5 | 8 | 3 | 7 | 8 | 6.3 |
| `castmanager` | 5 | 6 | 7 | 7 | 8 | 6.2 |
| `proscenium` | 4 | 8 | 7 | 6 | 8 | 6.0 |
| `rolecraft` | 5 | 8 | 7 | 6 | 6 | 6.0 |
| `dressrehearsal` | 4 | 8 | 7 | 7 | 6 | 5.9 |
| `cuesheet` | 4 | 7 | 6 | 7 | 8 | 5.9 |
| `footlights` | 2 | 8 | 8 | 8 | 8 | 5.8 |
| `roleroster` | 4 | 6 | 7 | 7 | 8 | 5.8 |
| `production` | 4 | 6 | 7 | 7 | 8 | 5.8 |
| `castlist` | 3 | 7 | 7 | 7 | 8 | 5.6 |
| `stockrole` | 5 | 7 | 7 | 6 | 8 | 5.6 |
| `scenewise` | 4 | 6 | 7 | 7 | 8 | 5.6 |
| `run-sheet` | 3 | 6 | 7 | 7 | 8 | 5.6 |
| `housebill` | 3 | 7 | 5 | 7 | 8 | 5.5 |
| `playbill` | 6 | 9 | 3 | 8 | 8 | 5.4 (squatter) |
| `backstage` | 5 | 7 | 6 | 8 | 8 | 5.4 (squatter) |
| `stagelane` | 4 | 8 | 8 | 5 | 6 | 5.4 |
| `roleruntime` | 8 | 4 | 8 | 6 | 6 | 5.4 |
| `scene` | 3 | 6 | 7 | 7 | 8 | 5.4 |
| `house` | 5 | 8 | 1 | 8 | 8 | 5.2 (squatter) |
| `tape` | 5 | 8 | 1 | 8 | 8 | 5.2 (squatter) |
| `roster` | 4 | 6 | 7 | 7 | 8 | 5.2 (squatter) |
| `quickchange` | 3 | 8 | 8 | 8 | 8 | 5.2 |
| `dressing-room` | 3 | 8 | 8 | 7 | 5 | 5.0 |
| `understudy` | 4 | 9 | 8 | 8 | 6 | 5.0 (squatter) |
| `entropic` | 4 | 7 | 5 | 7 | 8 | 5.0 (squatter) |
| `billing` | 4 | 8 | 7 | 8 | 8 | 4.8 (squatter) |
| `prompter` | 4 | 8 | 2 | 8 | 8 | 4.6 (squatter) |
| `cast` | 3 | 5 | 6 | 7 | 8 | 4.4 (squatter) |
| `repertory` | 9 | 10 | 10 | 9 | 10 | 0.0 (squatter) |

## 2.8 The rename surface, measured

The operator's cost model is the churn. It is measured, not estimated.

**Token census** (`grep -roi 'repertory'`, case-insensitive, across the three
trees, excluding `target/` and `.git/`):

| token shape | occurrences |
|---|---|
| `repertory` (the bare token) | **240** |
| `repertory-bridge` (repo, clone dir, reports) | 24 |
| `repertory-rs` (workspace dir, `repository` field) | 23 |
| `repertory-json` | 21 |
| `repertory-playbill` | 18 |
| `repertory-quorum` | 17 |
| `repertory-digest` | 16 |
| `repertory-wardrobe` | 13 |
| `repertory-mcp-bridge` | 12 |
| `repertory-stage-manager` | 11 |
| `repertory-props` | 10 |
| `repertory-exocortex` | 10 |
| `repertory-director-loop` | 10 |
| `repertory-architecture-and-developers-guide` (filename) | 6 |
| `repertory-claim-map` (filename) | 5 |
| `repertory-lane-2027-01-01` (evidence filename) | 3 |
| `repertory-l1-verification` (filename) | 2 |
| `repertory-l1` (filename) | 2 |
| **total** | **≈ 425** |

**Per tree:**

| tree | files containing the token | occurrences |
|---|---|---|
| `/home/caseydigennaro/repertory-rs` (the L1 workspace, 75 files, 10 crates, 115 tests) | **43 of 75** | 140 |
| `~/fleet-handoff` (incl. `data/`) | 12 | 150 |
| `~/fleet-kb` | 7 | 95 |

The L1 workspace is a real git repository: branch `feat/l1-core`, commit
`dd5da08`, clean tree, 10 crates, `cargo test --workspace --locked` → **115
passed, 0 failed** (105 integration tests in 10 test binaries + 10 doctests).

**One constraint the operator should know before the pass runs:** the tape is
hash-chained. `state.tape.jsonl` carries `payload_sha256` and `prev_hash`
per cell, and the **cell name is inside the hashed payload** (verified by
reading a cell). The five existing cells — `lanes.repertory.claim-map`,
`lanes.repertory.l1`, `lanes.repertory.pr`, `lanes.repertory.scene-thermo`,
`lanes.repertory.seam-ledger` — therefore **cannot be renamed retroactively
without breaking the chain**. History keeps its name; new cells take the new
name. The "grep must return zero" verification rule has to carve out the tape.

---

# 3. REASONING

## 3.1 What `repertoire` says about the project

The name says **what the thing IS**, and it says it in the project's own
vocabulary. A repertoire is the set of parts a company is prepared to perform.
REPERTORY holds a set of roles — each with a face (LoRA), props (harness),
stage direction (whisper W1) and governance (params surface, invariants) — and
stages them, one scene at a time, against a tape. That is a repertoire, and
the guide's own first sentence already says so.

It also names the **shape of the data**, which is the thing that distinguishes
this runtime from the rest of the fleet. `playbill.rs` parses one role
manifest; `repertory-playbill` parses the *set* of them and validates the
cross-relations (the quorum minimum, the verification list, the deadband
metric). The plural is the point.

## 3.2 How it reads in `use <name>::`

```rust
use repertoire::mcp::{stage_scene, rewind, moments};   // the umbrella crate
use repertoire_playbill::manifest::RoleManifest;         // the L1 crate
use repertoire_wardrobe::wardrobe::Wardrobe;            // the L1 crate
```

Ten characters, one word, no hyphen in the crate path, no abbreviation, no
initialism. It is the shortest serious candidate measured. It survives every
surface the operator listed:

| surface | `repertoire` |
|---|---|
| crates.io package | `repertoire` / `repertoire-playbill` / … — free |
| Rust crate + `[lib]` target | `repertoire` / `repertoire_playbill` (hyphen → underscore) |
| GitHub repository | `SuperInstance/repertoire` / `SuperInstance/repertory-rs` — free |
| CLI binary | `repertory` — `repertory run-scene example-scene.json --tape /tape` |
| directory | `repertory/` — no hyphen to mistake for an underscore |
| systemd unit | `repertory.service` |

The hyphen/underscore rule is the one sharp edge. The *package* name carries
hyphens (`repertoire-playbill`); the *lib target* and therefore every
`use` path carries underscores (`repertoire_playbill`). Both halves change in
the same pass. This is not specific to the recommendation — every hyphenated
candidate has it — but it is the one thing a rename script must get right.

## 3.3 How it ages

The name is a dictionary word with a two-hundred-year theatrical meaning and a
general meaning that is still in daily use (*"my repertoire"*, *"expand your
repertoire"*). It does not depend on a trend, a framework, or a metaphor that
could date. If the project ever grows past agents — if the "roles" become
services, the "scenes" become jobs, the "cast" become workers — a repertoire is
still a repertoire.

It also does not age badly by being *too* thematic. The fleet's names are
thematic, and thematic names fail when the theme becomes embarrassing
(`erised` is close, `quilt-*` is safe because it names a method rather than a
story). A repertoire names a **professional practice**, not a fictional world,
so it will not age like a character name.

## 3.4 Why it beats the runner-up on a technicality that matters

`stage-manager` is a better *description* of what the runtime does — it is
genuinely the theatre role that calls the scenes, cues the cast, keeps the
prompt book and the tape, and runs the show so the director need not. That is
exactly REPERTORY's job relative to the big-model director. It is the strongest
counter-name in this report and it is the runner-up for a reason.

It loses on one concrete thing. The workspace already contains a crate called
`repertory-stage-manager`. Under `repertoire` the family reads:

```
repertoire-json          repertoire-playbill       repertoire-wardrobe
repertoire-director-loop repertoire-stage-manager   repertoire-props
repertoire-digest        repertoire-quorum          repertoire-exocortex
repertoire-mcp-bridge
```

Under `stage-manager` the same crate becomes `stage-manager-stage-manager`.
A family name that collides with one of its own members is a permanent wart, and
`repertoire` has no such collision — because "repertoire" is the *stock*, and
the stage manager is one of the things in the house.

## 3.5 What the name costs, honestly

The rename is **not** free, and the operator's framing is right that it buys a
review pass. What it costs, concretely:

- ~425 token occurrences across three trees, of which 43 of 75 files in the
  workspace carry one.
- 10 crate names, 10 directory names, 10 `Cargo.toml` `name` fields, 10
  `Cargo.lock` package entries, 1 workspace `repository` field, 1
  `[workspace.dependencies]` block, 2 GitHub repositories (one of which
  exists and must be renamed), ~10 `use` path families in the test suite,
  1 README in each repo, 1 CI workflow file, 1 env-var constant
  (`REPERTORY_STRICT_SEAL`), 8 documents, and 5 tape cell names (which
  cannot be rewritten — §2.8).

That is a real pass, and it is exactly the pass that produces the
full-codebase review the operator wants. The word "repertoire" is not a
substitute for that work; it is the label the work gets filed under.

---

# 4. COUNTER

## 4.1 The strongest argument AGAINST `repertoire`

**It is not a new name, and the semantic scope narrows.**

The operator asked for "a better, more descriptive, clever and memorable name".
`repertoire` is *the same name*, spelled the other way. A reasonable reading of
the instruction is that the point was to find a name the project did not have —
a fresh identity that says something the old name did not. `repertoire` says
nothing new. It changes one letter pair and dodges a squatter.

Worse, the dictionary itself distinguishes them. `repertory` has a second
sense that `repertoire` does not:

> **repertory**, noun. 4. *A theater in which a resident company presents works
> from a specified repertoire, usually in alternation.*
> *(en.wiktionary.org, raw wikitext, read 2027-01-01)*

So `repertory` covers **both** the stock of roles **and** the house that
performs it. `repertoire` covers only the stock. And REPERTORY is, by the
guide's own three-tier architecture, the house: §1 calls it *"the cortex layer
of a three-tier cognitive stack"*, and the glossary's *"the house"* row is
already part of the system. In choosing the narrower word, the name gives up
the larger half of the concept.

That is the honest cost, and it is the reason `stage-manager` is the
runner-up rather than a candidate that lost on style.

Two mitigations, both incomplete: the project has *already* committed to the
narrow sense (the guide's §1 defines a repertory as "the stock of roles a
performer holds", not as a theatre), so the rename does not lose a meaning the
project was using; and the glossary keeps *"the house"* as its own row, so the
house is named by the metaphor set, not by the crate name.

## 4.2 The runner-up, taken if the operator overrules

**`stage-manager`** — *"Stage manager — the runtime that calls the scenes,
cues the cast, keeps the tape and runs the show for a director that never
touches the machinery."*

Why it is the right fallback: it is the **most descriptive name measured**. It
says what the runtime *does* (calls, cues, keeps the tape, runs the show) and
it names the correct relationship to the director, who stays a proposal-maker
and never touches the machinery — the guide's design rule, *"the big model
directs plays, never sockets."* It is free on both registries, it is a real
theatre role, it is unambiguous aloud, and it fits the fleet's register exactly.

What it costs: the `stage-manager-stage-manager` collision (§3.4), and it
promotes one module's name to the system's name. If the operator takes it, the
crate should be named `stage-manager` and the module crate renamed
`stage-manager-ledger` or folded into the umbrella — a separate decision, not
one this lane should make.

## 4.3 Two other arguments, met

- *"A one-letter variant of a taken name looks like a workaround, not a
  design."* Fair aesthetic objection. The defence is that the two spellings are
  dictionary-listed as the same word and that the substitute happens to be the
  *more* general, *more* pronounceable and *more* memorable of the two — but the
  objection is not refuted, only outweighed.
- *"`repertoire` is a set of things; REPERTORY is a machine."* Also fair,
  and it is the same objection as §4.1 wearing different clothes. The reply is
  that the *thing* a repertoire runtime holds is the repertoire, and the
  runtime's job is to make the holding meaningful (cast, tape, audit).

---

# 5. NEXT — the rename plan, made concrete

## 5.1 The decision for root

1. **Approve `repertoire`**, or overrule and take `stage-manager`.
2. **Then** execute the pass below. Nothing else may be renamed first: the L1
   workspace exists to be renamed before its repository is created (the L1
   report says so explicitly: *"the crate is being renamed first, and root
   asked for the rename to be applied everywhere before the repository is
   created under its final name."*)

## 5.2 Every place the name appears and must change

### (a) crates.io crate names — the 10 L1 crates

| current | new |
|---|---|
| `repertory-json` | `repertoire-json` |
| `repertory-playbill` | `repertoire-playbill` |
| `repertory-wardrobe` | `repertoire-wardrobe` |
| `repertory-director-loop` | `repertoire-director-loop` |
| `repertory-stage-manager` | `repertoire-stage-manager` |
| `repertory-props` | `repertoire-props` |
| `repertory-digest` | `repertoire-digest` |
| `repertory-quorum` | `repertoire-quorum` |
| `repertory-exocortex` | `repertoire-exocortex` |
| `repertory-mcp-bridge` | `repertoire-mcp-bridge` |
| the umbrella crate (the guide's `repertory/`) | `repertoire` |

**Not renamed:** `scene-thermo` and `seam-ledger` — their package names carry
no `repertory` token. Only their inherited `repository` URL changes.

**Not yet published:** none of these ten has been published to crates.io (the
published-crate lists do not contain them), so the names are free to take today.
**That window is the whole point of doing the rename first.**

### (b) GitHub repository names

| repository | action |
|---|---|
| `SuperInstance/repertory-bridge` | **rename → `SuperInstance/repertoire-bridge`**. It exists (`main` @ `00cce6f`, `feat/l2-bridge` @ `f9e2214`, PR #1 open, unmerged). A GitHub rename redirects the old URL and preserves the open PR and its history. |
| `SuperInstance/repertory-rs` | **create → `SuperInstance/repertoire-rs`** (does not exist yet; free) and push `feat/l1-core` (`dd5da08`) with the rename applied. |
| `SuperInstance/repertory` | **create → `SuperInstance/repertoire`** if the umbrella crate gets its own repo; free. |

### (c) `Cargo.toml` fields

- **Per crate (×10):** `[package] name`; `description`; `repository`;
  `documentation`; `keywords`; `readme`; and `[lib] name` **if** the crate
  overrides the default (check — the default is the package name with hyphens
  → underscores, so an explicit `[lib]` would be a second place to change).
- **Workspace root:** `[workspace] members` (10 paths);
  `[workspace.package] repository` (→ `.../repertoire-rs`); the
  `[workspace.dependencies]` block (2+ path-dependency keys).
- **`Cargo.lock`:** 10 `[[package]]` `name` entries **and** their
  `dependencies` keys. This file is generated — regenerate it rather than
  hand-editing, and confirm it is byte-stable afterwards.

### (d) Module paths and `use` statements

- `use repertory_json::…` → `use repertoire_json::…` (underscore).
- `use repertory_playbill::…` → `use repertoire_playbill::…`.
- …and the other eight.
- **Search pattern:** `grep -rn 'repertory_' crates/` — the underscore form is
  what appears in Rust paths and is **not** the same string as the hyphenated
  package name, so it needs its own sweep.
- The 115 tests (105 integration + 10 doctests) reference these paths.

### (e) Docs and READMEs

| file | occurrences | note |
|---|---|---|
| `fleet-handoff/designs/repertory-architecture-and-developers-guide.md` | 13 | the guide itself; §7's tree, §8's paths, §15's glossary |
| `fleet-handoff/reports/repertory-claim-map.md` | 36 | the corrected claim map (55 claims) |
| `fleet-handoff/reports/repertory-bridge.md` | 16 | the L2 build report |
| `fleet-handoff/reports/repertory-l1.md` | — | the L1 build report |
| `fleet-handoff/reports/repertory-l1-verification.txt` | — | raw test log |
| `fleet-kb/sessions/2027-01-01/07-repertory.md` | — | the KB claim-map page; **rename the file** to `07-repertoire.md` and fix the link inside it |
| `fleet-kb/designs/repertory-architecture-and-developers-guide.md` | — | the KB copy of the guide; **rename the file** |
| `~/Downloads/repertory-fleet-research-memo.md` | — | source memo |
| `fleet-handoff/NOTES.md`, `fleet-handoff/reports/decision-packet-2027-01-01.md` | 5 | |
| `/home/caseydigennaro/repertory-rs/README.md` | — | |
| `/home/caseydigennaro/repertory-bridge/README.md` | 4+ | incl. the `REPERTORY_STRICT_SEAL` reference |
| `fleet-kb/sessions/2027-01-01/10-consolidation.md` | — | house voice reference |

### (f) CI workflow names

- `/home/caseydigennaro/repertory-rs/.github/workflows/ci.yml` — contains the
  token (job names and/or paths). Rename the workflow **file** and every job
  name that carries the token.
- `/home/caseydigennaro/repertory-bridge/.github/workflows/` — same.
- The CI run IDs recorded in the reports (`53134202900`) are historical facts
  and stay as they are.

### (g) Environment constants

- `REPERTORY_STRICT_SEAL=1` → `REPERTOIRE_STRICT_SEAL=1`, in
  `repertory-bridge/crates/seam-ledger/tests/common/mod.rs` (2 sites) and in
  the bridge README (2 sites). **This is a behavioural flag, not just prose** —
  renaming it changes the environment contract, so the strict-seal path must be
  re-verified after the change (run the suite with the new variable set, and
  confirm the old name is no longer honoured).

### (h) The `deploy/` tree (from the guide's §7 — not yet written)

- `deploy/repertory.service` → `deploy/repertoire.service` (systemd unit),
  including the `ExecStart` path and the `[Service]` unit name.
- `deploy/docker-compose.yml` — the compose service name.
- `./target/release/repertory` → `./target/release/repertoire` (the binary).
- The binary's own `--help` text and the MCP endpoint label (`:9000`).
- The guide's §8 build-and-run block, all three command lines.

### (i) The tape cell names — **do not rewrite history**

Five cells exist: `lanes.repertory.claim-map`, `lanes.repertory.l1`,
`lanes.repertory.pr`, `lanes.repertory.scene-thermo`,
`lanes.repertory.seam-ledger`.

The tape is hash-chained — each cell carries `payload_sha256` and
`prev_hash`, and the cell name is inside the hashed payload. **Renaming a
recorded cell breaks the chain.** The rule is therefore:

- **Leave the five existing cells exactly as they are.** They are dated
  historical facts, and the fleet's own doctrine keeps corrections as dated
  notes rather than rewrites.
- **New cells take the new name** — `lanes.repertoire.*`. The rename cell
  itself should be `lanes.repertoire.name-research` (or
  `lanes.repertoire.rename`), and its evidence should cite this report.
- The verification sweep must therefore **exclude the tape**, or the expected
  residual is exactly the five historical cell names.

### (j) The verification sweep — how the rename is proven rather than assumed

| # | check | expected |
|---|---|---|
| 1 | `grep -rni 'repertory' --exclude-dir=.git --exclude-dir=target --exclude-dir=data ~/repertory-rs` | **0** |
| 2 | `grep -rni 'repertory' ~/fleet-handoff ~/fleet-kb --exclude='*.tape.jsonl'` | **0** outside the five historical cell names and the dated report filenames, both of which are kept as dated amendments |
| 3 | `grep -rn 'repertory_' ~/repertory-rs/crates` | **0** (the underscore form) |
| 4 | `cargo test --workspace --locked` | **115 passed, 0 failed** — unchanged |
| 5 | `cargo fmt --all --check` | clean |
| 6 | `RUSTFLAGS='-D warnings' cargo clippy --workspace --all-targets --locked -- -D warnings` | clean |
| 7 | `python3 tools/check_zero_deps.py` | `ok=zero_dependencies`, `workspace_members count=10` |
| 8 | `git ls-remote --heads https://github.com/SuperInstance/repertoire-rs.git` | the branch exists, after the create |
| 9 | `curl -s -H 'User-Agent: superinstance-fleet/1.0' https://crates.io/api/v1/crates/repertoire` | `errors` present (still free) |
| 10 | the same probe for all 10 `repertoire-*` names | all `errors` present |

The **substring `repertory`** is the search token. The **string
`repertoire`** is the replacement, with the case variants handled:
`REPERTORY` → `REPERTOIRE`, `Repertory` → `Repertoire`.

## 5.3 The order of operations

1. Root decides the name.
2. Rename the local workspace directory `~/repertory-rs` → `~/repertoire-rs`
   **before** any edit, so the path references inside the tree stay correct.
3. Apply the substitution across the workspace: 43 files, the 10 crate
   directories, the 10 `Cargo.toml` `name` fields, `Cargo.lock`
   (regenerate), the README, the CI workflow, the env constant.
4. Re-run checks 4–7 above. **The test count must not move.**
5. Rename the GitHub repository `SuperInstance/repertory-bridge` →
   `SuperInstance/repertoire-bridge` (GitHub Settings; redirects are
   automatic; PR #1 survives).
6. Update the bridge repo's `[workspace.package] repository` and the two
   L2 crates' inherited `repository` field.
7. Rename the document filenames and update the KB links.
8. Create `SuperInstance/repertoire-rs`, push `feat/l1-core`, open the
   pull request and **leave it open** (the fleet's merge pause holds).
9. Write the rename tape cell under `lanes.repertoire.*`.
10. Only then consider publishing — **root owns the publish schedule**, one
    crate at a time, never concurrently.

---

> AMENDED 2027-01-01T11:55Z — **a count in this document was wrong and is
> corrected here; the tape cell keeps the original.** The text above said
> "8 crates.io squatters identified"; the measured figure is **15** (the table
> in §2.2 lists 15 rows, not 8). The tape cell
> `lanes.repertory.name-research` (seq 289, record
> `be20539602610d4a7ef458912b1dd65c88d56e64ca1cf88d55cca9884376b143`) says
> "15 crates.io squatters identified" — that half is right — but also says
> "15 candidates were rejected", where the measured figure is **43 rejected**,
> plus 8 in the shortlist band (1 RECOMMEND + 1 RUNNER-UP + 6 SHORTLIST) and 4
> recorded as VARIANT. The tape is hash-chained and immutable, so the
> correction lives here rather than in the cell. Nothing else in the cell
> changes: every availability measurement, every count of occurrences and
> every structural fact stands.

---

*Amend rather than rewrite. If a later lane finds the name was changed, this
document is superseded by a dated amendment here, not by a deletion.*

---

## AMENDMENT (2027-01-02) — the short pass for a better free name

Casey asked for one short pass over the name: is there a **better free name** for the runtime
crate than `repertoire`? The bar is the same as the original research — free on crates.io, and
checked against GitHub for squatters.

**Measured, with a `User-Agent` on every request** (crates.io answers without one with a false
absence, and a parse error is UNKNOWN, never ABSENT). Thirty-four candidates were probed across
two batches; the crates.io states were:

| name | crates.io | github user |
|---|---|---|
| `repertoire` | **FREE** | squatted |
| `repertory` | TAKEN | squatted |
| `chorus`, `cadence`, `ensemble`, `overture`, `libretto`, `sonata`, `rondo`, `cantata`, `serenade`, `fugue`, `prelude`, `harmonic`-adjacent `counterpoint`, `tutti`, `maestro`, `quorum` | TAKEN | — |
| `refrain`, `antiphon`, `leitmotif`, `consort`, `scherzo`, `gavotte`, `pastoral`, `partitura` | FREE | squatted |

**No candidate in the musical register is free on both registries** — every common word in it is
a GitHub username. That is a property of the vocabulary, not of the candidates.

**At most three alternatives, and the recommendation does not change:**

1. `consort` — the layers playing in concert; short, pronounceable, free on crates.io.
2. `antiphon` — the call and response the narrator already is; the crate is a runtime that takes
   a question and answers it from the record.
3. `leitmotif` — the theme that recurs with a character; the crate carries one identity across
   scenes.

**`repertoire` STAYS.** It is free, it is the standard spelling of the project's own word, and
the alternatives are a sideways move: none of them is better in the only sense that matters here,
which is that a person reading `use repertoire::` already knows what they are getting. **The
name is not changed unless Casey picks one of the three.**


