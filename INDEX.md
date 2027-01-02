# INDEX

*One line per document: what it answers · status · last touched.*

| Document | What it answers | Status | Touched |
|---|---|---|---|
| [`METHOD.md`](METHOD.md) | How this repo is written; the evidence labels; the amendment protocol | current | 2027-01-01 |
| [`sessions/2027-01-01/00-session-brief.md`](sessions/2027-01-01/00-session-brief.md) | What happened in the session, in order, and what each step produced | current | 2027-01-01 |
| [`sessions/2027-01-01/01-tasklist.md`](sessions/2027-01-01/01-tasklist.md) | **Every stream on the plate, its state, and its next action** | current | 2027-01-01 |
| [`sessions/2027-01-01/02-architecture.md`](sessions/2027-01-01/02-architecture.md) | The two tier ladders; the repo map; the registry rules; the harness hazards; what the box has | current | 2027-01-01 |
| [`sessions/2027-01-01/03-findings.md`](sessions/2027-01-01/03-findings.md) | The twelve findings, their costs, and their causes | current | 2027-01-01 |
| [`sessions/2027-01-01/04-decisions.md`](sessions/2027-01-01/04-decisions.md) | The eight decisions and the reversals, with reasons | current | 2027-01-01 |
| [`sessions/2027-01-01/05-open-questions.md`](sessions/2027-01-01/05-open-questions.md) | Eleven open questions, each with an owner and the cheap test that would settle it | current | 2027-01-01 |
| [`sessions/2027-01-01/06-handoff.md`](sessions/2027-01-01/06-handoff.md) | The entry point for an agent with no other context | current | 2027-01-01 |
| [`sessions/2027-01-01/07-repertory.md`](sessions/2027-01-01/07-repertory.md) | The REPERTORY architecture guide, and the verified claim map of it against the real fleet | current | 2027-01-01 |
| [`sessions/2027-01-01/08-relam-rs.md`](sessions/2027-01-01/08-relam-rs.md) | The relam-rs port: what reproduced, what did not, and why the failure is in the published number and not in the port | current | 2027-01-01 |
| [`sessions/2027-01-01/09-family-publish.md`](sessions/2027-01-01/09-family-publish.md) | The groksetup family: 26 staged crates found unpublished, gated, given repos, and published under the rate law | current | 2027-01-01 |
| [`sessions/2027-01-01/10-consolidation.md`](sessions/2027-01-01/10-consolidation.md) | The consolidation block: 34 tags restored and proven, 115 crates documented, the permissions sweep re-derived, and the lanes that reported success without delivering | current | 2027-01-01 |
| [`templates/doc.md`](templates/doc.md) | The five-part shape, as a fill-in template | current | 2027-01-01 |

## Designs

| Document | What it answers |
|---|---|
| [`designs/heat-si-renyi-decision.md`](designs/heat-si-renyi-decision.md) | **Casey's question answered**: reuse `si-renyi-entropy` (with tests added), and tailor-make the residency heat by EXTRACTING OpenConstruct's existing 529-line state machine into a zero-dependency crate — not by repurposing `heat-spectral`, which is graph diffusion and keeps its own job |
| [`designs/repertory-architecture-and-developers-guide.md`](designs/repertory-architecture-and-developers-guide.md) | Casey's REPERTORY architecture + developer's guide: the three-tier cognitive stack, six layers, the scene lifecycle, the role-manifest format, the MCP tool surface, the testing discipline, the six-phase build order. **Read [`sessions/2027-01-01/07-repertory.md`](sessions/2027-01-01/07-repertory.md) FIRST — the guide is partly wrong about this fleet.** |

## Scripts

| Script | What it does |
|---|---|
| [`scripts/verify-kb.py`](scripts/verify-kb.py) | Verifies this repo's own structure: required files, non-empty documents, relative links resolve, every document indexed, every receipt carries a capture header. **Generates its report from a directory listing, not from an account of what was done** — the working example the method promises (see finding F-02). |
| [`scripts/collect-evidence.py`](scripts/collect-evidence.py) | Captures the registry and model-inventory receipts. Sends a `User-Agent` on every request and treats a parse error as UNKNOWN, never ABSENT (finding F-01). |
| [`scripts/compare-censuses.py`](scripts/compare-censuses.py) | Compares two open-PR census files field by field and writes a receipt — the receipt behind the local model's measured capability (finding F-20). |
| [`scripts/fix-receipt-headers.py`](scripts/fix-receipt-headers.py) | Prepends a capture header to any evidence receipt that lacks one, so a receipt written by a tool is distinguishable from a file somebody wrote by hand. The capture body is never touched. |
| [`scripts/restore-tags.py`](scripts/restore-tags.py) | Gives the published crates back the git tags docs.rs needs. Proves each tag against the published tarball byte for byte (blob hashes + Cargo.toml.orig), pushes only ADDITIONS, and re-verifies every tag on the remote. Uses the git protocol, so it is immune to the REST rate limit (finding F-23). |
| [`scripts/verify-docsrs.py`](scripts/verify-docsrs.py) | Decides whether each published crate actually serves API documentation: 200, plus a rustdoc "Crate Items" section, plus every PUBLIC module the published lib.rs declares. Three false positives were corrected in this script's own history (finding F-27). |
| [`scripts/merge-queue.py`](scripts/merge-queue.py) | The merge queue: every open pull request with a verdict (READY/BLOCKED/CONFLICT/BEHIND/EMPTY/DRAFT/NO-CI) and a next action. Two-phase GraphQL, because GitHub charges points by node count (finding F-29). |
| [`scripts/tag-restoration-proof.py`](scripts/tag-restoration-proof.py) | The DIFFERENTIAL receipt for the tag restoration: diffs the 19:05Z census (crates with no tag) against the remote read now, so the change is measured rather than asserted. |
| [`scripts/push-proven-tags.py`](scripts/push-proven-tags.py) | Re-proves a lane's tag candidates against the published tarball **from scratch** and pushes only the ones that still hold — the gate between "a lane says this commit is the published bytes" and "a tag exists on the remote". Writes a receipt of every row it pushed. |
| [`scripts/verify-permissions-prs.py`](scripts/verify-permissions-prs.py) | Root's independent re-derivation of the CI permissions sweep: pulls each branch over the git protocol, checks the changed files, re-parses every workflow's YAML, and reads the PR's own CI verdicts. Catches what a lane's own report cannot (finding F-24). |
| [`scripts/verify-tag-identity.py`](scripts/verify-tag-identity.py) | **Does each published crate's `v<version>` tag actually name THAT crate?** A tag names a version, not a crate, so in the fleet's eight multi-crate repositories only one crate can own the tag. Reads every tag's manifest over the git protocol and reports MATCH / NAME-MISMATCH / MISSING. 132 crate-versions: 118 MATCH, 4 NAME-MISMATCH (finding F-33). |
| [`scripts/find-pin-by-crate-name.py`](scripts/find-pin-by-crate-name.py) | **Finds the commit a mismatched crate-version SHOULD be pinned to**: enumerates every commit (including unmerged pull-request heads), keeps those whose manifest names that crate at that version, and proves each against the published crates.io archive -- PROOF-A plus every published source file matched byte for byte. Found a proven pin for all four mismatched crates. |
| [`scripts/verify-tag-provenance.py`](scripts/verify-tag-provenance.py) | **The stronger half of the tag audit**: does the tag's COMMIT hold that crate's published bytes? Downloads each published archive, reads its own `.cargo_vcs_info.json` (publish commit, `path_in_vcs`, dirty flag), then checks PROOF-A (the manifest is byte-identical to the archive's `Cargo.toml.orig`) plus every published file matching at one directory prefix by git blob id. 132 crate-versions: 109 PROVEN, 5 MANIFEST-DIVERGES, 5 FILES-MISMATCH, 4 NAME-MISMATCH, 8 MISSING, 1 NO-MANIFEST. |
| [`scripts/audit-tag-pins.py`](scripts/audit-tag-pins.py) | **The namespace-free question**: of ALL the tags whose name ends in `v<version>`, which one holds this crate's published bytes? Both namespaces at once -- the conventional `v<version>` tag and the per-crate `<crate>-v<version>` tag that `perspect` already uses. 132 crate-versions: 121 pinned by some tag (97 by the exact publish commit), 11 by none. |
| [`scripts/push-percrate-tags.py`](scripts/push-percrate-tags.py) | **The gate for an additive per-crate tag**: proves the candidate commit holds the published bytes and that PROOF-A holds, refuses to touch a tag name that already exists, pushes, and reads the remote back. Created the four tags of 2027-01-01T22:28Z (13:28 AKST) (`conservation-enforcer-rs-v0.1.0`, `flux-exec-sheaf-v0.1.0`, `exoj-core-v0.1.0`, `fluxvm-v0.1.0`) -- **the naming of those four is Casey's call**, see the open question in the pin inventory. |

## Evidence

Raw captured command output. **Never edited after capture** — if a number here is wrong, the fix is a
new capture with a new date, not an edit.

| File | What it shows |
|---|---|
| [`evidence/2027-01-01/tape-verify.txt`](evidence/2027-01-01/tape-verify.txt) | The fleet tape's verification: records, head hash, verified state |
| [`evidence/2027-01-01/open-prs.txt`](evidence/2027-01-01/open-prs.txt) | Every open PR in the fleet at capture time |
| [`evidence/2027-01-01/crates-published.txt`](evidence/2027-01-01/crates-published.txt) | 40 crates.io names, their latest version and description |
| [`evidence/2027-01-01/npm-registry.txt`](evidence/2027-01-01/npm-registry.txt) | The six staged npm names: only `@superinstance/exoj` exists (0.1.0–0.1.2); the other five are FREE |
| [`evidence/2027-01-01/gems-published.txt`](evidence/2027-01-01/gems-published.txt) | Six RubyGems with versions, sha256 and publish times |
| [`evidence/2027-01-01/qroom-pages-receipts.txt`](evidence/2027-01-01/qroom-pages-receipts.txt) | The live Pages deployment re-verified: 61/61 files match their receipts byte for byte |
| [`evidence/2027-01-01/model-inventory.txt`](evidence/2027-01-01/model-inventory.txt) | ollama models, the live session's context length, pi version, and the local endpoints (8001/8003/8005 down, 11434 up) |
| [`evidence/2027-01-01/ci-health.txt`](evidence/2027-01-01/ci-health.txt) | The fleet-wide CI survey: 983 workflow runs across 201 repos |
| [`evidence/2027-01-01/cratesio-categories.txt`](evidence/2027-01-01/cratesio-categories.txt) | All 58 crates.io category slugs, every page fetched — the receipt behind the category-slug probe (finding F-10) |
| [`evidence/2027-01-01/relam-publish/`](evidence/2027-01-01/relam-publish/) | The relam publish receipts: one dry-run log and one attempt log per crate, plus the run summary |
| [`evidence/2027-01-01/family-prep/prepare.log`](evidence/2027-01-01/family-prep/prepare.log) | The groksetup family preparation: every crate's repo state, created-or-found, pushed, and **verified by remote sha == local sha** |
| [`evidence/2027-01-01/family-publish/`](evidence/2027-01-01/family-publish/) | The family publish receipts, one dry-run and one attempt log per crate |
| [`evidence/2027-01-01/crates-published-session.txt`](evidence/2027-01-01/crates-published-session.txt) | **The 32 crates published this session**, each with its version, `created_at` and repository, every row read back from the crates.io API |
| [`evidence/2027-01-01/docsrs-receipt.txt`](evidence/2027-01-01/docsrs-receipt.txt) | The docs.rs receipt: **32 of 32 crates now serve live documentation**, after the missing git tags were pushed (finding F-21) |
| [`evidence/2027-01-01/tag-census.txt`](evidence/2027-01-01/tag-census.txt) | **The fleet-wide tag census: 76 published crates, 45 tagged, 31 not** — the sweep list for the older crates (finding F-21) |
| [`evidence/2027-01-01/tag-restore.md`](evidence/2027-01-01/tag-restore.md) + [`tag-restore-receipt.tsv`](evidence/2027-01-01/tag-restore-receipt.tsv) | **34 git tags restored and proven** — each one checked against the published tarball byte for byte and re-verified on the remote; the 13 that could not be tagged, each with its reason (finding F-26) |
| [`evidence/2027-01-01/tag-restoration-proof.md`](evidence/2027-01-01/tag-restoration-proof.md) | **The differential receipt for the tag restoration**: the 19:05Z census said 31 crate-versions had no tag; the remote now says **30 of those 31 carry one, 0 still do not, 1 unknown** (the `traj-divergence` repository does not exist). The delta is the measurement; "34 tags were pushed" is the account |
| [`evidence/2027-01-01/docsrs-verification.md`](evidence/2027-01-01/docsrs-verification.md) | **115 of 115 library crate-versions serve live API documentation**, 2 binary-only packages not applicable, 0 without (finding F-27) |
| [`evidence/2027-01-01/permissions-root-verification.txt`](evidence/2027-01-01/permissions-root-verification.txt) | Root's independent re-derivation of 20 of the 203 permissions pull requests: 18 OK, 2 with failing checks, 3 with an empty diff (finding F-24) |
| [`evidence/2027-01-01/ci-permissions-census.md`](evidence/2027-01-01/ci-permissions-census.md) + [`.json`](evidence/2027-01-01/ci-permissions-census.json) | The permissions lane's own census: 238 repositories measured, 260 workflow files fixed, 203 pull requests opened, 0 merged |
| [`evidence/2027-01-01/red-ci-lane.md`](evidence/2027-01-01/red-ci-lane.md) | The red-CI repair lane: what was fixed, what stays red, and the owner and command for each remaining red (finding F-30) |
| [`evidence/2027-01-01/flux-exec-publish/`](evidence/2027-01-01/flux-exec-publish/) | The publish receipt for `flux-exec-sheaf` 0.1.0: dry-run, attempt, and the run summary |
| [`evidence/2027-01-01/residency-heat.md`](evidence/2027-01-01/residency-heat.md) | **The L4 residency heat, extracted from OpenConstruct into a zero-dependency crate**: 51 tests, zero runtime dependencies (`cargo tree --edges normal` is one line), and an oracle vendored byte-for-byte from upstream and re-diffed in CI — so the differential test cannot be faked (finding F-31) |
| [`evidence/2027-01-01/published-surface-audit.md`](evidence/2027-01-01/published-surface-audit.md) + [`.tsv`](evidence/2027-01-01/published-surface-audit.tsv) | **The fleet's first published-surface audit**: 77 crates, 132 published versions, 111 defect lines each with an owner and a next action — 21 ship no LICENSE, 7 ship no README, 24 carry runtime dependencies (law violations), 9 lack a tag for some published version. Carries root's correction of its 104-slug claim (the API says 58) |
| [`evidence/2027-01-01/crate-name-research.md`](evidence/2027-01-01/crate-name-research.md) + [`crate-name-candidates.tsv`](evidence/2027-01-01/crate-name-candidates.tsv) | **The runtime crate name, researched and measured**: 55 candidates probed on crates.io and GitHub, 15 squatters identified, 43 rejected, 8 shortlisted — and the recommendation is `repertoire`, the standard spelling of the project's own word (decision D-09) |
| [`evidence/2027-01-01/tag-pushes-proven.tsv`](evidence/2027-01-01/tag-pushes-proven.tsv) | **Every tag push, proven twice**: each row carries the published tarball's sha, the commit it points at, the number of source files matched byte for byte, and the remote sha after the push. Six rows TAGGED and remote-verified; two NOT-PROVEN with the reason on the row (finding F-26) |
| [`evidence/2027-01-01/tag-pushes-proven-eval-seal.tsv`](evidence/2027-01-01/tag-pushes-proven-eval-seal.tsv) | The single-row receipt for `eval-seal` 0.1.0 — the case that needed PROOF-C (tarball identity) because the published `Cargo.toml` is cargo's *normalised* manifest, not the working-tree one |
| [`evidence/2027-01-01/tag-deep-search.md`](evidence/2027-01-01/tag-deep-search.md) + [`.tsv`](evidence/2027-01-01/tag-deep-search.tsv) | **Why the 13 untagged crates failed, and what their commits actually are**: two proof modes (PROOF-A manifest identity, PROOF-C tarball identity), the root cause of eval-seal's failure, and the classification of all 13 rows — 6 TAG-CANDIDATE, 1 AMBIGUOUS, 6 NOT-IN-REPOSITORY |
| [`evidence/2027-01-01/tag-identity-audit.md`](evidence/2027-01-01/tag-identity-audit.md) + [`.tsv`](evidence/2027-01-01/tag-identity-audit.tsv) | **The fleet's tag-identity audit**: 132 published crate-versions read over the git protocol; **4 carry a tag that names a DIFFERENT crate** -- a false statement about where a published artifact came from, invisible to a 200-check because the documentation is live and correct. Four proven valid pins are ready, but the tag NAME must be decided first (Casey's). Also carries the correction that **docs.rs builds from the published ARCHIVE, not from the tag**. |
| [`evidence/2027-01-01/tag-provenance-audit.md`](evidence/2027-01-01/tag-provenance-audit.md) + [`.tsv`](evidence/2027-01-01/tag-provenance-audit.tsv) | **Does each tag hold its published bytes?** 132 crate-versions read against their own crates.io archives: 109 PROVEN, 5 MANIFEST-DIVERGES (all source files match, the published manifest does not), 5 FILES-MISMATCH (the differing files named), 4 NAME-MISMATCH, 8 MISSING, 1 NO-MANIFEST (`exoj-core`'s tag holds a JavaScript tree). Also records two bugs in root's own tooling that each produced a plausible wrong answer. |
| [`evidence/2027-01-01/tag-pin-inventory.md`](evidence/2027-01-01/tag-pin-inventory.md) + [`.tsv`](evidence/2027-01-01/tag-pin-inventory.tsv) and [`tag-pin-search.md`](evidence/2027-01-01/tag-pin-search.md) + [`.tsv`](evidence/2027-01-01/tag-pin-search.tsv) | **Which tag holds each crate-version's bytes, across both namespaces**: 121 of 132 pinned, 11 by none. Of the eleven, **three** have a proven commit (`prereg` 0.1.0, `prereg` 0.1.1, `traj-divergence` 0.1.0), **five** were not found in any of 66 fleet repos (`csfl-sync` 0.1.0-0.1.3, `strip-check` 0.1.0), and **three** are neither (partial match only: `e-process` 0.1.4, `eval-seal` 0.1.0, `quilt-mhs` 0.2.0). Carries the correction that `traj-divergence`'s repository **does** exist (it simply has no tags) and the **open question for Casey** about the four per-crate tags root pushed. |
| [`evidence/2027-01-01/merge-queue.md`](evidence/2027-01-01/merge-queue.md) + [`.json`](evidence/2027-01-01/merge-queue.json) | **The merge queue**: every open pull request in the account (365) with a verdict, its CI, its head sha and its next action — READY 286, BLOCKED 57, CONFLICT 12, DRAFT 9, UNKNOWN 1, EMPTY 0. 263 of the 365 are CI-permission PRs; only **12 are substantive**. Merging stays deferred to a larger-model pass (finding F-32) |
| [`evidence/2027-01-01/decision-packet-2027-01-01.md`](evidence/2027-01-01/decision-packet-2027-01-01.md) | **The decision packet for Casey**: every decision only the operator can make, ordered by COST OF DELAY, each with the exact command or artifact that unblocks it and what root did while waiting |
| [`evidence/2027-01-01/open-pr-census-root.md`](evidence/2027-01-01/open-pr-census-root.md) | Root's census of every open PR in the org, generated from the GitHub search API |
| [`evidence/2027-01-01/open-pr-census.md`](evidence/2027-01-01/open-pr-census.md) | **The local model's census** — written by `qwen3-coder-next` from the `pi` harness, for the capability measurement |
| [`evidence/2027-01-01/census-comparison.txt`](evidence/2027-01-01/census-comparison.txt) | The field-by-field comparison of the two censuses: 58 shared rows, 0 field disagreements, 24 rows missed by the local model, its CI column empty on every row |

## Elsewhere in the fleet

| Document | What it answers |
|---|---|
| `casting-call/docs/M3_1_FLASH_CAPABILITIES.md` | The cited audit of M3.1-Flash: measured strengths, measured limitations, the harness hazards, the routing pattern — and **Appendix B, the local model measured on a real task** (58 of 60 rows exactly right, zero fabrications, 24 PRs missed, CI written into the wrong column). **PR #1, open.** |
| `~/fleet-handoff/designs/geometric-turn-plan.md` | The 1,089-line Geometric Turn plan: the claim map, the four redesign verdicts, the crate list, the publish sequencing |
| `~/fleet-handoff/designs/geometric-turn-review.md` | The review that supersedes the first document |
| `~/fleet-handoff/NOTES.md` | The chronological log. ~2900 lines. |
| `~/fleet-handoff/reports/` | Per-project reports from the lanes |
| `~/npm-family/publish-npm.py` | The npm pre-flight and publish tool. Six packages staged, names verified, tarball inventories computed. |
| `~/crates-family/publish-crates.py` | The crates.io rate-law publisher: rolling ~600s window, prewarm at B−45s, adaptive re-fire after a 429, a registry read-back after every publish, and a skip for crates already live. |
| `~/crates-family/prepare-family-repos.sh` | Gives a staged crate a GitHub home: template `.gitignore`, a `repository` field, a commit, a repo, a push — and a verification that reads the remote sha. |

---

*Status values: `current` · `draft` · `superseded` · `needs-review`.*