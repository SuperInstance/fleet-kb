# generated 2027-01-02T00:05:46Z -- capture header added by scripts/fix-receipt-headers.py; the capture below is untouched
# Tag pin search — proven commits for the crate-versions no tag holds

**Receipt:** [`tag-pin-search.tsv`](tag-pin-search.tsv) (14 rows) · lane report at `~/fleet-handoff/reports/tag-missing-pin-search.tsv`

## What this is

The pin inventory ([`tag-pin-inventory.md`](tag-pin-inventory.md)) found **eleven** published crate-versions that **no tag holds**. This is the search for the commits that *should* hold them: enumerate every commit in the crate's repository — **including unmerged pull-request heads** — and prove each candidate against the published crates.io archive.

**The proof, per candidate:** PROOF-A (the commit's `Cargo.toml` is byte-identical to the archive's `Cargo.toml.orig`) plus every published file matching byte for byte at one directory prefix, compared by git blob id.

**Verdict counts (read from the TSV, not from prose): 9 PROVEN, 5 NOT-FOUND, 14 rows.** The **nine** is this receipt's own total — it covers a wider set than the eleven unpinned crate-versions, and it is **not** a share of them. Of the eleven, **three** have a proven commit (`prereg` 0.1.0, `prereg` 0.1.1, `traj-divergence` 0.1.0), **five** were not found (`csfl-sync` 0.1.0–0.1.3, `strip-check` 0.1.0), and **three** are neither (partial match only): `e-process` 0.1.4, `eval-seal` 0.1.0, `quilt-mhs` 0.2.0.

**File-count convention:** this receipt counts `Cargo.toml.orig` **as a published file** — hence `22/22` where the pin inventory counts 22 *source* files, and `22/23` where the one non-matching file **is** the published `Cargo.toml.orig`. The two receipts agree; the denominators differ by that one file.

## Proven — nine crate-versions have a commit that holds their bytes

| crate | version | repository | commit | proof |
|---|---|---|---|---|
| `prereg` | 0.1.0 | prereg | `428430672962` | PROOF-A holds; 22/22 published files match |
| `prereg` | 0.1.1 | prereg | `e8f68dd77890` | PROOF-A holds; 22/22 published files match |
| `traj-divergence` | 0.1.0 | traj-divergence | `d773203c3e28` | PROOF-A holds; 35/35 published files match |
| `exoj-core` | 0.1.0 | exoj | `f979b1a06dbf` | PROOF-A holds; 9/9 match at `rust/crates/exoj-core` |
| `perspect-runtime` | 0.3.0 | perspect | `e7198fda0876` | PROOF-A holds; 19/19 match at `crates/perspect-runtime` |
| `determinism-cert` | 0.1.4 | determinism-cert | `9d090e863eb6` | PROOF-C: 22/22 source files match; the published `Cargo.toml.orig` is the one non-matching file |
| `determinism-cert` | 0.2.0 | determinism-cert | `cd8884eb606e` | PROOF-C: 39/39 source files match; the published `Cargo.toml.orig` is the one non-matching file |
| `csfl-sync` | 0.3.1 | csfl-sync | `a55bff29fb5c` | PROOF-C: 29/29 source files match; the published `Cargo.toml.orig` is the one non-matching file |
| `lau-sheaf-cohomology` | 0.1.0 | lau-sheaf-cohomology | `c0126a770c14` | PROOF-C: 4/4 source files match; the published `Cargo.toml.orig` is the one non-matching file |

**`traj-divergence`'s repository DOES exist** — `refs/heads/main` = `d773203c3e28c73031646a39c43fa842b793b9f4`, and **35 of 35** published files match there with PROOF-A holding. The earlier claim, in the published-surface audit and in the tag-deep-search receipt, that its repository "does not exist at all", is **wrong**; the repository exists and simply carries **no tags**. That correction is recorded rather than deleted.

**A NOTE ON TIMING, ADDED AFTER THE FACT.** The repository was **created at 2027-01-01T21:54:32Z (12:54:32 AKST)** — GitHub's own created_at for it — and it carries no tags and no earlier history. **That is AFTER the 11:57 and 12:15 AKST reports** that made the claim above, so the claim **was true when it was written**; the correction above is a statement about a repository that came into existence afterwards, not a retraction of a false statement. Claude Code's correction, in his words: *"I was wrong about traj-divergence: its repo was created at 12:54 AKST today, after your 11:57 and 12:15 reports, so your claim was true when written."* **Nothing above was rewritten.**

**Six of these nine commits already carry a tag** -- `exoj-core` 0.1.0 (`exoj-core-v0.1.0`), `perspect-runtime` 0.3.0 (`runtime-v0.3.0`), `determinism-cert` 0.1.4 and 0.2.0 (`v0.1.4`, `v0.2.0`), `csfl-sync` 0.3.1 (`v0.3.1`) and `lau-sheaf-cohomology` 0.1.0 (`v0.1.0`). **Only three carry none**: `prereg` 0.1.0, `prereg` 0.1.1 and `traj-divergence` 0.1.0 -- the three crate-versions that could be pinned today with one tag each. Per the open question in the pin inventory, **the naming convention is Casey's**, and root pushed no further tags.

## Not found — the bytes are in no commit of any fleet repository

| crate | version | verdict | search |
|---|---|---|---|
| `csfl-sync` | 0.1.0 | NOT-FOUND | no commit in **66 fleet repos** holds the published bytes; best partial 0/15 |
| `csfl-sync` | 0.1.1 | NOT-FOUND | best partial 0/18 |
| `csfl-sync` | 0.1.2 | NOT-FOUND | best partial 0/18 |
| `csfl-sync` | 0.1.3 | NOT-FOUND | best partial 0/18 |
| `strip-check` | 0.1.0 | NOT-FOUND | best partial **9/11** at `strip-check@a3056efcde2af` |

`strip-check` 0.1.0 is the closest: **9 of 11** published files match commit `a3056efcde2af` in its own repository. The two that do not are the ones that would have to be identical for a proof.

## Lane note

The lane wrote the TSV and then hit a **token-plan limit** before it could write its Markdown report; the receipt above is root's reading of the lane's own TSV, re-read from disk and recounted (9 PROVEN, 5 NOT-FOUND). The lane's own last act was a consolidated correction pass over its own blob ids, run programmatically.
