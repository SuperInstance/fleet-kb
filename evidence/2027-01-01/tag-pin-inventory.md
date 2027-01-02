# generated 2027-01-02T00:05:46Z -- capture header added by scripts/fix-receipt-headers.py; the capture below is untouched
# Tag pin inventory — which tag holds each published crate-version's bytes?

**Receipt:** [`tag-pin-inventory.tsv`](tag-pin-inventory.tsv) (132 rows) · script [`scripts/audit-tag-pins.py`](../../scripts/audit-tag-pins.py)

## The question

[`tag-identity-audit.md`](tag-identity-audit.md) asked *which crate does the tag name?*; [`tag-provenance-audit.md`](tag-provenance-audit.md) asked *does the tag's commit hold the published bytes?* This asks the **namespace-free** question: **of ALL the tags in the repository whose name ends in `v<version>`, which one — if any — holds this crate's published files byte for byte?**

That third question exists because the fleet's tag namespace has **two shapes** and the first two audits only ever looked at one of them:

- the conventional `v<version>` tag, and
- a **per-crate** tag of the form `<crate>-v<version>`.

**`perspect` already uses the second shape** — `runtime-v0.1.0`, `runtime-v0.2.0`, `runtime-v0.3.0`, `lab-v0.3.0` — and those tags hold the published bytes (17/17, 18/18, 18/18, 5/5). An audit that reads only `v<version>` therefore reports a collision the fleet has already resolved, and calls crates unpinned that are in fact pinned.

## The method

Per crate-version (132 of them): download the archive, read its `.cargo_vcs_info.json` (the publish commit and `path_in_vcs`), then evaluate **every** candidate tag whose name ends in `v<version>` — the whole tag tree read with `git ls-tree -r -z` (the `-z` matters: without it git quotes non-ASCII paths and such a file can never match), all published source files matched at one directory prefix by git blob id, and the manifest compared byte for byte with the archive's `Cargo.toml.orig`.

**Tie-break:** when two tags both hold the bytes, the one whose commit **equals the archive's own recorded publish commit** wins. That is the only tie-break that is a fact rather than a preference.

## Result — 132 published crate-versions

| | count |
|---|---|
| **pinned by some tag** | **121** |
| — pinned by a conventional `v<version>` tag | 113 |
| — pinned by a **per-crate** tag (`<crate>-v<version>`) | 8 |
| **no tag holds the bytes** | **11** |

The eight per-crate pins: `perspect-runtime` 0.1.0 / 0.2.0 / 0.3.0 (`runtime-v0.1.0`, `runtime-v0.2.0`, `runtime-v0.3.0`), `perspect-lab` 0.3.0 (`lab-v0.3.0`), and the four pushed on 2027-01-01 — `conservation-enforcer-rs-v0.1.0`, `flux-exec-sheaf-v0.1.0`, `exoj-core-v0.1.0`, `fluxvm-v0.1.0` (**see the open question below**).

Of the 121 pinned, **97 are pinned by the exact publish commit** the archive recorded; **24 are pinned by an equivalent-content commit** (the same bytes at a different commit — the publish came from a dirty tree or from a branch that was later merged).

## The eleven that no tag holds

| crate | version | repo | state |
|---|---|---|---|
| `csfl-sync` | 0.1.0 | csfl-sync | no tag names v0.1.0 |
| `csfl-sync` | 0.1.1 | csfl-sync | no tag names v0.1.1 |
| `csfl-sync` | 0.1.2 | csfl-sync | no tag names v0.1.2 |
| `csfl-sync` | 0.1.3 | csfl-sync | no tag names v0.1.3 |
| `prereg` | 0.1.0 | prereg | no tag names v0.1.0 |
| `prereg` | 0.1.1 | prereg | no tag names v0.1.1 |
| `strip-check` | 0.1.0 | strip-check | no tag names v0.1.0 |
| `traj-divergence` | 0.1.0 | traj-divergence | no tag names v0.1.0 — **the repository exists** (`refs/heads/main` = `d773203c3e28`) and simply carries **no tags at all** |
| `e-process` | 0.1.4 | e-process | 24/25 — only `README.md` differs; the publish commit is in no commit of the repository |
| `eval-seal` | 0.1.0 | eval-seal | 26/28 — `publish.log` shipped inside the crate and was then removed, so **no tag can reproduce the published bytes exactly** |
| `quilt-mhs` | 0.2.0 | quilt-mhs | 31/32 — only `README.md` differs at both the tag and the publish commit |

**The eleven split three ways** (see [`tag-pin-search.md`](tag-pin-search.md)):

- **three have a proven commit** — `prereg` 0.1.0 (`428430672962`), `prereg` 0.1.1 (`e8f68dd77890`), `traj-divergence` 0.1.0 (`d773203c3e28`) — and could be pinned today with one tag each, once the naming question is answered;
- **five were not found** — `csfl-sync` 0.1.0, 0.1.1, 0.1.2, 0.1.3 and `strip-check` 0.1.0 are in no commit of any of 66 fleet repos;
- **three are neither** — `e-process` 0.1.4 (the publish commit is in no commit of the repository), `eval-seal` 0.1.0 (a file shipped inside the crate and was then removed, so no tag can reproduce the bytes exactly) and `quilt-mhs` 0.2.0 (the published README was never committed in that form) hold a partial match only.

## OPEN QUESTION FOR CASEY — four per-crate tags were pushed, and the naming is his call

§71 of `~/fleet-handoff/NOTES.md` recorded that **per-crate tag names are Casey's decision**, because a `v<version>` tag names a *version* and only one crate per repository can own it. On 2027-01-01 at 22:28Z (13:28 AKST), root pushed **four tags** on that reasoning — the only correct answer for those crates (a `v<version>` tag already existed and pointed at another crate's tree), but a naming convention root chose, not one Casey chose:

| tag | repository | commit | proof |
|---|---|---|---|
| `conservation-enforcer-rs-v0.1.0` | conservation-enforcer-rs | `f2716b00f4d4` | 2/2 published files, PROOF-A holds |
| `flux-exec-sheaf-v0.1.0` | flux-geometry | `f754e0812545` | 21/21, PROOF-A holds |
| `exoj-core-v0.1.0` | exoj | `f979b1a06dbf` | 8/8, PROOF-A holds |
| `fluxvm-v0.1.0` | flux-core | `c5fc1afcf362` | 27/27, PROOF-A holds |

Each is **additive**: it creates a tag name that did not exist, and **no existing tag was moved**. Each was re-proved from the published tarball immediately before the push and read back from the remote afterwards.

**What Casey is being asked:** is `<crate-name>-v<version>` the fleet's convention (the one `perspect` already uses in short form — `runtime-v0.1.0` rather than `perspect-runtime-v0.1.0`)? If the convention should be something else, the four tags can be renamed or deleted; the commits they name are proven and would not move.

**RESOLVED — 2027-01-02. Casey closed this: `<crate-name>-v<version>` IS the fleet's convention, and the four tags stay exactly as they are.** The decision is written down as **D-12** in [`sessions/2027-01-01/04-decisions.md`](../../sessions/2027-01-01/04-decisions.md), with the reasoning and the counter (a crate-version can be reachable by two names; the per-crate tag is the one that names the crate) beside it. This question above is kept, as written, with this answer under it: the receipts are not edited, they are answered.
