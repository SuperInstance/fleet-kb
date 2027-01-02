# generated 2027-01-01T21:21:21Z -- capture header added by scripts/fix-receipt-headers.py; the capture below is untouched
# fleet.tags-deep-search — which commits were the 13 untagged crates published from?

**Lane:** `lanes.fleet.tags-deep-search` · **Machine:** thor · **Date:** 2027-01-01
**Scope:** the 13 crate-version rows that `restore-tags.py` could not prove, from
`/home/caseydigennaro/fleet-kb/evidence/2027-01-01/tag-restore-receipt.tsv`.

**No tag was pushed and nothing was published.** This lane produces the commit identification
and the byte-level proof; the root lane decides and pushes.

---

## 1. Verdict summary

| crate | version | verdict | recommended tag target |
|---|---|---|---|
| eval-seal | 0.1.0 | **TAG-CANDIDATE** | `66d29cc91eea7a7d15bba5b1aa3f675fa5ea92a4` |
| determinism-cert | 0.2.0 | **TAG-CANDIDATE** | `cd8884eb606e427652e14f6c668e77c05103e80c` |
| determinism-cert | 0.1.4 | **TAG-CANDIDATE** | `9d090e863eb6428d52e45dcff2cedc2e58f7f53f` |
| csfl-sync | 0.3.1 | **TAG-CANDIDATE** | `a55bff29fb5cef533d7b3bc19a85d19aa383236e` |
| lau-sheaf-cohomology | 0.1.0 | **TAG-CANDIDATE** (1-line manifest caveat) | `c0126a770c14cf9abb81e810778829d98ae188dd` |
| sheaf-cohomology | 0.2.0 | **TAG-CANDIDATE** | `d61ac1997f7797ff7bb424291baaea9d7a12c084` |
| si-conservation-enforcer | 0.1.1 | **AMBIGUOUS** | `62b1e619ce692772ba7e7b37f6a278f05a24e86c` (version mismatch — see 3.12) |
| csfl-sync | 0.1.3 | **NOT-IN-REPOSITORY** | — |
| csfl-sync | 0.1.2 | **NOT-IN-REPOSITORY** | — |
| csfl-sync | 0.1.1 | **NOT-IN-REPOSITORY** | — |
| csfl-sync | 0.1.0 | **NOT-IN-REPOSITORY** | — |
| strip-check | 0.1.0 | **NOT-IN-REPOSITORY** | — |
| traj-divergence | 0.1.0 | **NOT-IN-REPOSITORY** | — |

Counts: **6 TAG-CANDIDATE · 1 AMBIGUOUS · 6 NOT-IN-REPOSITORY** (13 rows, matching the receipt).

Machine-readable form: `/home/caseydigennaro/fleet-handoff/reports/tag-deep-search.tsv`.

---

## 2. Method, and the root cause of the 13 failures

### 2.1 Two proof modes

`restore-tags.py` proves a commit by: the commit holds **every published source file byte-for-byte at
one single directory prefix**, and the published `Cargo.toml.orig` **equals the commit's
`Cargo.toml`**. `Cargo.lock` and cargo's *normalised* `Cargo.toml` are excluded, because cargo
rewrites both when it builds a tarball.

Two real-world shapes break that test in opposite ways, so both are reported per crate:

* **PROOF-A (root's test, as written).** commit `Cargo.toml` == published `Cargo.toml.orig`.
  Passes for commits made from the working tree *before* cargo normalised the manifest.
* **PROOF-C (tarball identity).** every published file except the three cargo-generated ones
  (`Cargo.toml.orig`, `Cargo.lock`, `.cargo_vcs_info.json`) is byte-identical at one prefix, and the
  commit's `Cargo.toml` equals the published **normalised** `Cargo.toml`. This passes for the
  "snapshot from published tarball" commits, which commit cargo's *normalised* manifest and therefore
  can never satisfy PROOF-A.

A commit is accepted here when **either** proof holds and the committed manifest carries the
**published version number**. Both are reported below so the root lane can apply whichever policy it
holds.

### 2.2 Root cause of eval-seal's failure (and of the other "no commit holds the published bytes")

`restore-tags.py` builds its file map from `git ls-tree -r` **without `-z`**. Git quotes any path
containing non-ASCII bytes, e.g.

    "tests/fixtures/tree/unicode/caf\303\251-\343\203\206\343\203\210.txt"

The quoted key never equals the real UTF-8 path, so **any crate with a non-ASCII filename can never
match** — regardless of how correct the commit is. eval-seal is exactly that case: its published
tarball contains `tests/fixtures/tree/unicode/café-テスト.txt`, and the published commit *does* hold
that file byte-for-byte. Using `git ls-tree -r -z` fixes it and eval-seal passes with zero diff lines.
Every comparison in this report was made with NUL-separated tree output.

### 2.3 Search protocol

Per crate: clone, then fetch **every advertised ref** — `refs/heads/*`, `refs/tags/*`,
`refs/pull/*/head`, `refs/pull/*/merge` — into `refs/si/all/*`, plus the published sha into
`refs/si/published`. Commits are enumerated with `git rev-list --all` (no cap). Commits searched:
eval-seal 2 · determinism-cert 12 · csfl-sync 9 · strip-check 2 · lau-sheaf-cohomology 16 ·
sheaf-cohomology 19 · conservation-enforcer-rs 37 · traj-divergence 0 (no repository).

> **CORRECTION (2027-01-02T00:0xZ, root).** `traj-divergence` is not *"no repository"* — the repository exists
> (`SuperInstance/traj-divergence`, `refs/heads/main` = `d773203c3e28c73031646a39c43fa842b793b9f4`) but carries
> **no tags**, so this search counted **0 commits** because it read the tag namespace, not because the repository
> was absent. The published 0.1.0 bytes match that commit **35/35** with PROOF-A holding
> (see [`tag-pin-search.md`](tag-pin-search.md)).

Crates were downloaded from crates.io with `User-Agent: superinstance-fleet/1.0`. The GitHub REST API
was **not** used (its budget is exhausted and a rate-limited response is indistinguishable from
"absent"). Absence is established only by `git ls-remote` / `git fetch` / `git rev-list` results.

---

## 3. Per-crate findings

### 3.1 eval-seal 0.1.0 — **TAG-CANDIDATE**

* repo `SuperInstance/eval-seal` (default `main`) · published sha
  `66d29cc91eea7a7d15bba5b1aa3f675fa5ea92a4` (from `.cargo_vcs_info.json`, `dirty = true`)
* refs searched: `heads/main` (no other advertised ref) · **2 commits**
* candidates:
  * **`66d29cc91eea7a7d15bba5b1aa3f675fa5ea92a4`** — "eval-seal 0.1.0: attempt sealing + workdir-currency
    receipts (zero-dep)" — **recommended**; it *is* the published sha and sits on `main`.
  * `711b8bd1543ca32502c108419dd7c8af50430424` — "DEVLOG 7b: publish.log accidentally shipped in
    0.1.0 crate" — alternate; also 21/21 on source, but its `DEVLOG.md` differs from the published one.
* per-file comparison at the recommended commit (prefix `""`): **21/21** source and test files
  byte-identical, including the non-ASCII fixture `tests/fixtures/tree/unicode/café-テスト.txt`;
  `Cargo.toml.orig` == commit `Cargo.toml` with **0 differing lines** (PROOF-A); `Cargo.lock` equal
  (153 B, byte-identical); `.gitignore`, `CHANGELOG.md`, `DEVLOG.md`, `LICENSE-APACHE`,
  `LICENSE-MIT`, `README.md` identical. Only `publish.log` is in the tarball but uncommitted.
* **VERDICT: TAG-CANDIDATE** — the published sha itself is the tag target; the earlier failure was
  the `-z` quoting bug in `restore-tags.py`, not a missing commit.

### 3.2 determinism-cert 0.2.0 — **TAG-CANDIDATE**

* repo `SuperInstance/determinism-cert` (default `main`) · published sha
  `408881f65ae87491180e7e4ae1861941045193ff` — **not in this repo** (absent from all 61 fleet repos, section 4)
* the crate was published from the monorepo path `breakthroughs/rnd/determinism-cert` (per
  `.cargo_vcs_info.json`); in this repo the crate sits at the **root** of the snapshot commit
* refs searched: `heads/main`, `heads/ci/declare-workflow-permissions`, `pull/1/head`,
  `pull/1/merge`, tags `v0.1.0`–`v0.1.3` and `rust-v0.1.0`–`rust-v0.1.3` · **12 commits**
* candidates (all three differ only in `.github/workflows/ci.yml`):
  * **`cd8884eb606e427652e14f6c668e77c05103e80c`** — "determinism-cert 0.2.0: snapshot from published
    tarball" — **recommended**; on `main`.
  * `fd8031cae2c496f46d90015bb9e75449614c97e0` — "ci: declare workflow token permissions explicitly"
  * `49fa5b3f10d43f4841d999cf27142e1b26db146e` — merge of the two above
* per-file comparison at the recommended commit (prefix `""`): **31/31** source files byte-identical and
  **40/40** non-cargo-generated published files identical; commit `Cargo.toml` == published **normalised**
  `Cargo.toml` with **0 differing lines** (PROOF-C), and the committed version is `0.2.0`;
  `Cargo.lock` equal (392 B, byte-identical). The published `Cargo.toml.orig` differs by 47 lines from
  the commit (cargo normalisation) — so this commit **cannot** satisfy root's PROOF-A, only PROOF-C.
  `cargo metadata --no-deps --offline` on the commit yields `determinism-cert 0.2.0`.
* **VERDICT: TAG-CANDIDATE** — tag `v0.2.0` at `cd8884eb606e427652e14f6c668e77c05103e80c`.

### 3.3 determinism-cert 0.1.4 — **TAG-CANDIDATE**

* repo `SuperInstance/determinism-cert` · **no published sha**: the 0.1.4 tarball has no
  `.cargo_vcs_info.json`, so the commit can only be found by content
* refs searched: same set as 3.2 · **12 commits**
* candidate: **`9d090e863eb6428d52e45dcff2cedc2e58f7f53f`** — "determinism-cert 0.1.4: snapshot from
  published tarball" — **the only** commit holding the published bytes; an ancestor of `main`.
* per-file comparison (prefix `""`): **18/18** source files byte-identical, **23/23**
  non-cargo-generated published files identical; commit `Cargo.toml` == published normalised
  `Cargo.toml` (**0** differing lines, PROOF-C); committed version `0.1.4`; `Cargo.lock` equal
  (160 B, byte-identical). `Cargo.toml.orig` differs by 11 lines (cargo normalisation).
* **VERDICT: TAG-CANDIDATE** — tag `v0.1.4` at `9d090e863eb6428d52e45dcff2cedc2e58f7f53f`.

### 3.4 csfl-sync 0.3.1 — **TAG-CANDIDATE**

* repo `SuperInstance/csfl-sync` (default `main`) · **no published sha** (no `.cargo_vcs_info.json`
  in the 0.3.1 tarball)
* refs searched: `heads/main`, `heads/ci/declare-workflow-permissions`, `pull/1/head`,
  `pull/1/merge`, tags `v0.2.0`, `v0.3.0` · **9 commits**
* candidates (all three differ only in `.github/workflows/ci.yml`):
  * **`a55bff29fb5cef533d7b3bc19a85d19aa383236e`** — "csfl-sync 0.3.1: snapshot from published tarball,
    CI (harden …)" — **recommended**; tip of `main`.
  * `fc622e19f0543fa3f15fd123cfc2e590d47bb233` — "ci: declare workflow token permissions explicitly"
  * `77b5f8d0f1cee8fac401d5adf73fb39cd8808bb3` — merge of the two above
* per-file comparison at the recommended commit (prefix `""`): **24/24** source files byte-identical and
  **30/30** non-cargo-generated published files identical; commit `Cargo.toml` == published normalised
  `Cargo.toml` (**0** differing lines, PROOF-C); committed version `0.3.1`; `Cargo.lock` equal
  (153 B, byte-identical); `Cargo.toml.orig` differs by 74 lines (cargo normalisation).
* **VERDICT: TAG-CANDIDATE** — tag `v0.3.1` at `a55bff29fb5cef533d7b3bc19a85d19aa383236e`.

### 3.5 csfl-sync 0.1.3 / 0.1.2 / 0.1.1 / 0.1.0 — **NOT-IN-REPOSITORY**

* repo `SuperInstance/csfl-sync` · 9 commits (refs as in 3.4) · the four tarballs carry **no**
  `.cargo_vcs_info.json`, so there is no published sha to look for
* per-file comparison at every one of the 9 commits, at prefix `""` **and** the `csfl-sync/`
  subdirectory prefix (the crate lived in a subdirectory in earlier releases):
  **0 of 17** (0.1.3), **0 of 20** (0.1.2), **0 of 20** (0.1.1), **0 of 17** (0.1.0) published files are
  present — not one published blob exists anywhere in this repository's history. The `Cargo.toml.orig`
  blob of these versions is absent from all 16 distinct `Cargo.toml` blobs in the history.
* the repo's earliest commit is "csfl-sync v0.1.2: crates.io release snapshot sync", i.e. the 0.1.x
  sources pre-date the surviving history
* **VERDICT: NOT-IN-REPOSITORY** for all four versions — the published bytes are absent from every
  reachable commit of every searched ref. Recovering them needs the original publishing workspace,
  not this repository.

### 3.6 strip-check 0.1.0 — **NOT-IN-REPOSITORY**

* repo `SuperInstance/strip-check` (default `main`) · published sha
  `d5eb720e9320be46816c00d7fe45b63adbc4e120` — **not in this repo**, and absent from all 61 fleet
  repos (section 4), including `SuperInstance/honest-core` and `SuperInstance/tick-tape`
* refs searched: `heads/main`, tag `v0.1.1` · **2 commits**:
  `a3056efcde2af2706aed8958778d56a5fb96b49d` ("Add CI: fmt + tests") and
  `ed0f50574d89db811f5368f4a9ee31bcba5b356f` ("strip-check 0.1.1: standalone repository + repository metadata")
* per-file comparison: both commits match the published **source** files **6/6** byte-for-byte, but
  their `Cargo.toml` differs from the published `Cargo.toml.orig` by **7 lines**:
  * `version = "0.1.1"` vs published `version = "0.1.0"`
  * an added `repository = "https://github.com/SuperInstance/strip-check"` key
  * registry dependencies instead of the published path dependencies
    `honest-core = { version = "0.1.0", path = "../honest-core" }` and `tick-tape = { path = "../tick-tape" }`
  * `Cargo.lock` differs (same length, different bytes)
* `cargo metadata --no-deps --offline` on both commits yields **`strip-check 0.1.1`** — a `v0.1.0`
  tag there would make docs.rs publish the wrong version.
* **VERDICT: NOT-IN-REPOSITORY** — the published 0.1.0 crate, *including the manifest that identifies
  it as 0.1.0*, exists in no commit of any fleet repository. The 6/6 source match is a near-miss only:
  the 0.1.0 release was cut from a workspace containing `../honest-core` and `../tick-tape`, and that
  workspace commit is not in any fleet repo.

### 3.7 traj-divergence 0.1.0 — **NOT-IN-REPOSITORY**

* repo `SuperInstance/traj-divergence` — `git ls-remote` returns
  `remote: Repository not found.`; the variants `traj-divergence-rs` and `traj_divergence` are absent too
* **0 commits searched** — there is no repository to search
* published sha `d773203c3e28c73031646a39c43fa842b793b9f4` (from `.cargo_vcs_info.json`) is absent
  from all 61 fleet repos (section 4); **0 of 29** published source files are recoverable
* **VERDICT: NOT-IN-REPOSITORY** — the publishing repository does not exist under the fleet's GitHub
  organisation; the crate's source is only obtainable from the crates.io tarball.

### 3.8 lau-sheaf-cohomology 0.1.0 — **TAG-CANDIDATE** (one-line manifest caveat)

* repo `SuperInstance/lau-sheaf-cohomology` (default `master`) · published sha
  `c0126a770c14cf9abb81e810778829d98ae188dd` — **is in the repo**, on `master`, `repair-last-3`,
  `ci/declare-workflow-permissions`, `pull/1`, `pull/2`, `pull/2/merge` and tag `v0.1.1`
  (`dirty = true`)
* refs searched: `heads/master`, `heads/repair-last-3`, `heads/ci/declare-workflow-permissions`,
  `pull/1/head`, `pull/2/head`, `pull/2/merge`, tag `v0.1.1` · **16 commits**
* candidates:
  * **`c0126a770c14cf9abb81e810778829d98ae188dd`** — "Cellular sheaf cohomology: coboundary operators,
    sheaf Laplacians …" — **recommended**; it *is* the published sha.
  * `d237c09f46ed65d636b511414a9d1707e6b7a08e` — "Add license + repository metadata for crates.io"
* per-file comparison (prefix `""`): **2/2** source files byte-identical at both candidates;
  `.gitignore` and `README.md` identical; the committed version is `0.1.0`, equal to the published
  version. The commit's `Cargo.toml` differs from the published `Cargo.toml.orig` by **exactly one
  line** — the commit lacks
  `repository = "https://github.com/SuperInstance/lau-sheaf-cohomology"` (the alternate candidate
  carries that key but in a different position, so it differs by two lines). The commit has no
  `Cargo.lock`; the tarball's one is cargo-generated and excluded.
* **VERDICT: TAG-CANDIDATE** — source and version are exact, and the single differing manifest line is
  a non-functional `repository` metadata field that docs.rs does not use. Root's strict
  `Cargo.toml.orig == commit Cargo.toml` equality will not pass here (it cannot: the published
  `Cargo.toml.orig` came from a dirty working tree), but the artifact docs.rs would build is identical
  in name, version and sources.

### 3.9 sheaf-cohomology 0.2.0 — **TAG-CANDIDATE**

* repo `SuperInstance/sheaf-cohomology` (default `master`) · published sha
  `2be303a52a57afa5ea7f68542d3bf75a1e509cd5` — **is in the repo**, but only on
  `main` / `hodge-api` / `feature/ecosystem-integration` / tag `v0.1.0`, **not on `master`**;
  its committed manifest says `version = "0.1.0"` (`dirty = true` — the 0.2.0 release was cut from a
  dirty working tree at that commit)
* refs searched: `heads/master`, `heads/main`, `heads/hodge-api`, `heads/feature/ecosystem-integration`,
  `heads/fix/repair`, `pull/1/head`, tags `v0.1.0`, `v0.3.0`, `v0.4.0`, `v0.4.1` · **19 commits**
* candidates — **ten** commits hold the published bytes *and* the published manifest exactly; they
  differ only in documentation files (README / AGENT.md / ARCHITECTURE / CONTRIBUTING /
  GETTING_STARTED / PLUG_AND_PLAY / LICENSE / `examples/tutorial.rs`):
  * **`d61ac1997f7797ff7bb424291baaea9d7a12c084`** — "Bump to v0.2.0 with integration tests" —
    **recommended**; on `main` / `hodge-api` / `feature/ecosystem-integration` (**not** on `master`).
  * `dc73c5a7bb130d261a4732550cdb4063a73fd0c0`, `b2fd7fc170a4df09280482682ea98a196d4a0f61`,
    `48268920d9526e0038c863b4b819981c547ebacb`, `53117c5c6ad9d0da1af2a9402819b45faa7699f8`,
    `64669868b7cd8f390ab81b9f1a9c8af77e253356`, `cf9a5c64cbcd18177eba72d957abb74dd9fdb0ce`,
    `500454f5ca8f17f7c1526f337ff79fd4cf232c10`, `4b966b061292078fc38ee60cf998feb1b08e7c1b`,
    `b4cf73c1b9a9949cac8abb9dffb78146ec45c7af`
* per-file comparison at the recommended commit (prefix `""`): **3/3** source files byte-identical
  (`src/lib.rs`, `src/main.rs`, `tests/integration.rs`); `Cargo.toml.orig` == commit `Cargo.toml`
  with **0 differing lines** (PROOF-A); committed version `0.2.0` = published version; `Cargo.lock`
  equal (160 B, byte-identical); `.gitignore` identical.
* **VERDICT: TAG-CANDIDATE** — tag `v0.2.0` at `d61ac1997f7797ff7bb424291baaea9d7a12c084`
  (on `main`; note it is not an ancestor of `master`).

### 3.10 si-conservation-enforcer 0.1.1 — **AMBIGUOUS**

* repo `SuperInstance/conservation-enforcer-rs` (default `main`) · published sha
  `62b1e619ce692772ba7e7b37f6a278f05a24e86c` — **is in the repo**, but only on
  `fix/production-grade`, `local-backup-2026-08-20`, `pull/1`, `pull/3` and tags `v0.1.0` /
  `v0.2.0` — **not on `main`**; `dirty = true`
* refs searched: `heads/main`, `heads/fix/production-grade`, `heads/fix/fail-closed`,
  `heads/local-backup-2026-08-20`, `pull/1/head`, `pull/2/head`, `pull/3/head`, tags `v0.1.0`,
  `v0.2.0` · **37 commits**
* candidates (all eight match the published source bytes 2/2):
  * **`62b1e619ce692772ba7e7b37f6a278f05a24e86c`** — "Add tests/integration.rs" — **recommended**;
    it *is* the published sha.
  * `4304cc03bb1a5555bf98c0dd4066cbc054a010c7` — "Add CI workflow: cargo test + clippy on stable and beta"
    (the current `v0.1.0` tag target) — nearest alternate, same one-line manifest delta.
  * six older commits (`70e62cb20e8a`, `eeba6177f8d7`, `52bd4e3dd501`, `1d8e64433f59`,
    `992e503299a1`, `81c927c39e29`) also match the source but have larger manifest/README deltas.
* per-file comparison at the recommended commit (prefix `""`): **2/2** source files byte-identical
  (`src/lib.rs`, `tests/integration.rs`); `.gitignore`, `LICENSE`, `README.md` identical; the
  commit's `Cargo.toml` differs from the published `Cargo.toml.orig` by **exactly one line**:
  `version = "0.1.0"` where the published manifest says `version = "0.1.1"`.
* consequence: `cargo metadata --no-deps --offline` at that commit yields
  **`si-conservation-enforcer 0.1.0`**, so a `v0.1.1` tag there makes docs.rs publish a crate
  labelled 0.1.0 under the `v0.1.1` tag. The commit that *does* bump the version
  (`0f2313c59b27`, "Bump to v0.1.1: CHANGELOG.md + empty-policy-zero-budget regression") has a
  different `src/lib.rs` and `README.md` and no `LICENSE`/`tests/integration.rs` — it does not hold
  the published bytes.
* **VERDICT: AMBIGUOUS** — the published *source* is exactly at the published sha, but that commit's
  manifest says 0.1.0. To tag `v0.1.1` correctly the root lane needs a new commit that bumps the
  version on top of the published code (that commit does not exist yet), or an explicit decision to
  accept a version mismatch. Tagging `v0.1.1` at the published sha as-is would publish the wrong
  version.

---

## 4. Cross-repository sweep for the three absent published shas

Three published shas could not be found in their own repository. Each was fetched from **all 61
fleet repositories** listed in the receipt:

| sha | crate-version | result |
|---|---|---|
| `408881f65ae87491180e7e4ae1861941045193ff` | determinism-cert 0.2.0 | absent from 61/61 repos |
| `d5eb720e9320be46816c00d7fe45b63adbc4e120` | strip-check 0.1.0 | absent from 61/61 repos |
| `d773203c3e28c73031646a39c43fa842b793b9f4` | traj-divergence 0.1.0 | absent from 61/61 repos |
| `9d090e863eb6428d52e45dcff2cedc2e58f7f53f` (control) | determinism-cert 0.1.4 candidate | **found in 61/61** |

Method validation: fetching a sha that exists nowhere
(`1111111111111111111111111111111111111111`) fails with
`fatal: remote error: upload-pack: not our ref`, so "not our ref" is a true absence, and the
control's success confirms the sweep could find a present sha.

---

## 5. docs.rs status — cannot be confirmed per crate

* `https://docs.rs/api/v1/crates/<name>` returns **HTTP 400 for every crate, including `serde`** —
  an endpoint/behaviour artefact, not per-crate evidence. It is why the receipt's `docsrs` column
  reads `UNKNOWN(HTTP Error 400: )` on every row.
* `https://docs.rs/<name>/<ver>/<name>/index.html` returns **404 for every fleet crate**, including
  crates root already tagged (box-state 0.3.0, fleet-cell 0.3.0), while the same path returns 200 for
  `serde` 1.0.0 — so no fleet crate has a built rustdoc yet, and the word "Documentation" in a
  page's sidebar is not evidence of a build.
* consequence: this lane can state *which commit* to tag, but cannot assert that a given tag will
  produce a rustdoc build. That needs a re-run of root's builder after the tags are pushed.

---

## 6. What root needs to decide

1. **Pushable now (6 crates).** Suggested tag targets:
   `eval-seal v0.1.0 → 66d29cc91eea7a7d15bba5b1aa3f675fa5ea92a4` ·
   `determinism-cert v0.2.0 → cd8884eb606e427652e14f6c668e77c05103e80c` ·
   `determinism-cert v0.1.4 → 9d090e863eb6428d52e45dcff2cedc2e58f7f53f` ·
   `csfl-sync v0.3.1 → a55bff29fb5cef533d7b3bc19a85d19aa383236e` ·
   `lau-sheaf-cohomology v0.1.0 → c0126a770c14cf9abb81e810778829d98ae188dd` (caveat: one manifest line) ·
   `sheaf-cohomology v0.2.0 → d61ac1997f7797ff7bb424291baaea9d7a12c084` (not on `master`).
2. **Needs a decision (1 crate).** `si-conservation-enforcer 0.1.1` — publish a version-bump commit
   on top of the published code, or accept the 0.1.0/0.1.1 mismatch.
3. **Not taggable from any fleet repo (6 rows).** `csfl-sync 0.1.0`–`0.1.3`, `strip-check 0.1.0`,
   `traj-divergence 0.1.0` — the publishing sources are not in the fleet's repositories.
4. **Fix before the next run.** `restore-tags.py` must use `git ls-tree -r -z`; without `-z`
   non-ASCII paths can never match, which alone accounts for eval-seal's failure.

---

## 7. Artifacts

| artifact | path |
|---|---|
| this report | `/home/caseydigennaro/fleet-handoff/reports/tag-deep-search.md` |
| machine-readable rows | `/home/caseydigennaro/fleet-handoff/reports/tag-deep-search.tsv` |
| raw comparison results | `/tmp/tagdeep3-results.json`, `/tmp/tagdeep4-results.json` |
| clones and extracted tarballs | `/tmp/tagdeep-work/<crate>-git`, `/tmp/tagdeep-work/<crate>-<ver>/` |
| cross-repo sweep output | `/tmp/shasweep/sweep-result.txt` |

`files_matched` / `files_total` in the TSV = published **source** files byte-identical at the
recommended candidate / published source file count.
