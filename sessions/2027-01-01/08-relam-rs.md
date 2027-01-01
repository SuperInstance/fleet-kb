# 08 — relam-rs: a NumPy-parity Rust port of the relam research code

*Session 2027-01-01 · status: current*

Casey's ask: **"Rust version of https://github.com/SuperInstance/relam"** — to be started "when
lanes clear". A lane cleared; the port was built, reviewed by root, and published.

This document is the root record. The lane's own 385-line report is at
`~/fleet-handoff/reports/relam-rs.md`; where the two disagree, root's independent check wins.

---

## 1. The port exists, is gated, and is on crates.io

### CLAIM
`SuperInstance/relam-rs` is a five-crate, zero-runtime-dependency Rust port of the Python
`relam` research code. Its PR #1 is open and unmerged, its CI is green, and its crates are
published on crates.io at 0.1.0.

### EVIDENCE
Root-verified on 2027-01-01 (commands in `evidence/2027-01-01/relam-publish/` and the session
log for this stretch):

- `gh api repos/SuperInstance/relam-rs` → `SuperInstance/relam-rs | pushed=2027-01-01T11:29:50Z | default=main`
- `gh pr list --repo SuperInstance/relam-rs` → `#1 OPEN feat/relam-rs-port 966445c1`
- `gh api repos/SuperInstance/relam-rs/actions/runs` → `run 53132220484 completed success 966445c1 CI`
- crates.io API (with `User-Agent`) for each of the five names, listed in §3
- local clone `~/relam-rs` at `966445c`, working tree clean
- report: `~/fleet-handoff/reports/relam-rs.md` — 21,925 bytes
- tape cells: `lanes.relam-rs` plus one per crate (6 cells, `grep -c relam` on the tape = 6)

### REASONING
The port is not a sketch. It ships **33 tests** across five crates, and the interesting property
is not the API surface but the **parity measurement**: each crate reports the *deviation* it
measured against the Python original, with the cause named where it is not zero.

### COUNTER
The headline risk with a "port" is that it is a *re-implementation* wearing the original's
numbers. That is checkable, and it was checked: the port's own harness runs the Python original
as the oracle and asserts deviations. Where a deviation is nonzero the crate names the cause
(BLAS accumulation order for `p @ P`; radix-2 FFT vs pocketfft for ETDRK4) and gates it.

### NEXT
Nothing to fix. Merge is deferred to a larger-model pass (D-08). Docs.rs builds are the next
external check — they are triggered by the publish tag and are outside the lane's control.

---

## 2. What reproduced, and what did not — the part that matters

### CLAIM
The Rust reproduces the published `relam` results on the quantities that are deterministic, and
**does not** reproduce one published number — which the **Python original does not reproduce
either** on this box.

### EVIDENCE
Lane report §"Headline reproduction" (path above), cross-checked by root against the registry
and the CI run. The measured numbers:

| Published result | Published | Rust | Verdict |
|---|---|---|---|
| dTE at L=4π | `-0.4422184767906798` | `-0.442218` (to published digits) | **REPRODUCED** |
| dTE ladder, 4 regimes | −0.451…−0.401 band (sd 0.017) | −0.442218 / −0.417091 / −0.405802 / −0.422465 | **REPRODUCED** (all inside the Python's own 12-seed band) |
| capacity at L=8π | `1.736878410802493` | `1.736878` | **REPRODUCED** to six decimals |
| capacity at L=16π | `0.045030` | `1.021900` | **NOT REPRODUCED** |
| `exp01`/`exp07` (incl. |dH/dq| = 1.22) | — | not re-run | **UNVERIFIED** |

The decisive comparison, from the lane: re-running the **Python original, unchanged, same seed**,
gives **0.3527** at L=16π — neither the published 0.045030 nor the Rust's 1.021900. 4 of 6
published regimes move on re-run.

### REASONING
Capacity of a chaotic trajectory is a property of a *trajectory*, not of an estimator. A chaotic
system amplifies any bit-level difference (different FFT, different summation order, different
libm) into a different orbit, and the capacity of a different orbit is a different number. The
estimator pipeline itself was proven sound separately: run on **the Python's own L=16π field**,
the Rust matches to **2.4e-15**. So the pipeline is right and the *field* is what differs.

This is the **vessel differential-gate pattern** applied to a numerical claim: pin the known
divergence, fail only on NEW ones. The port asserts the divergence in its own headline test, so
it cannot rot silently.

### COUNTER
The alternative reading — "the port is wrong" — is not supported: a wrong port would not agree
with the Python to 2.4e-15 on the same field, and the Python does not agree with its own
published JSON. The number that fails to reproduce is a **property of the published artifact**,
not of the port.

What remains genuinely open: the *cause* of the published 0.045030 is not established — it was
not reproduced by the oracle, so we do not know what produced it. That is a question about the
past, and it is cheap to leave open.

### NEXT
Record the L=16π divergence as a **known, pinned divergence** in the fleet's divergence register
whenever one exists. If a future lane re-runs the Python with the original seed and gets 0.045030,
that closes the loop; until then the honest label is "the published number is not reproducible by
its own oracle".

---

## 3. The publish — and the crates.io rate law applied to a five-crate run

### CLAIM
All five crates are published on crates.io at 0.1.0, one at a time, under the rolling ~600s
window, each verified against the registry rather than against the publish command's exit code.

### EVIDENCE
`evidence/2027-01-01/relam-publish/` — one dry-run log and one attempt log per crate, plus
`publish-summary.json`. The publisher is `~/crates-family/publish-crates.py`
(source in the fleet tree; it is the crates.io sibling of `~/npm-family/publish-npm.py`).

The rate law as implemented: rolling ~600s window; prewarm `cargo publish --dry-run` at B−45s;
fire at B+0..1; **a 429 is retried at the next *stated* B**, never sooner; **a 400 counts as an
event** (it consumes the window) but stops the run for a human; never two concurrent publishes.

Publish order was fixed by the dependency graph, not by convenience: `relam-numeric` has no
dependencies, `relam-entropy` depends on it, `relam-transfer` depends on both, `relam-capacity`
depends on `relam-numeric`, and `relam-ks` has **dev-dependencies** on `relam-capacity` and
`relam-transfer` — so `relam-ks` cannot be published before them, because cargo resolves
dev-dependencies against the registry at publish time.

### REASONING
The publisher checks the **registry** after every publish and stops if the version is not visible
there. That is the receipts-or-decorative rule applied to publishing: `cargo publish` exiting 0
is not proof the crate is live; the crates.io API returning 0.1.0 for that name is.

### COUNTER
The obvious cheap failure would have been to publish all five back-to-back and see what happens.
crates.io would have returned 429s, and the retries — if any — would have been ad hoc. The
publisher also **waits for registry deps to become visible** before firing, because the crates.io
index lags a publish by a short while; a publish that fired too early would fail on a dependency
that existed but had not propagated.

### NEXT
After the run: confirm all five in the crates.io API, copy the receipts into this KB, and write
the tape cells. Keep the publisher for the next multi-crate run.

---

## 4. Three tooling findings this stretch produced — all three are fail-open traps

### 4.1 The crates.io **categories endpoint paginates**, and the default page is 10

#### CLAIM
`mathematics`, `science` and `simulation` are valid crates.io category slugs.

#### EVIDENCE
`evidence/2027-01-01/cratesio-categories.json` — all **58** top-level slugs, fetched with
`?per_page=100`, confirming all three. The first probe, without pagination, returned **10**
categories and reported all three as absent.

#### REASONING
`/api/v1/categories` returns a **page** of categories (default 10, alphabetically), with
`meta.total` giving the real count. A slug lookup against the first page is exactly the same
failure shape as the missing-User-Agent bug: the probe returns a **valid-looking answer that is
wrong**, and an invalid category slug is a **publish-time 400**. This one was caught because the
publish run was about to use those exact slugs.

#### COUNTER
The alternative was to trust the first probe and publish five crates into a rejection. The check
that caught it was cheap: fetch every page, then look the slug up in the complete set.

> AMENDED 2027-01-01T11:35Z — root's first categories probe reported `mathematics` and `science`
> as ABSENT. The cause was pagination, not a bad slug: the endpoint's default page is 10 of 58.
> A probe that fails OPEN is worse than no probe — this is the third instance of that shape
> (F-01 User-Agent, the fabricated verification report, this one).

#### NEXT
`collect-evidence.py` should capture the full slug set, not a page. Until then, use the captured
`cratesio-categories.json`.

### 4.2 The crates.io `/api/v1/me` endpoint is **web-only** — it 403s a perfectly good token

#### CLAIM
The crates.io API token in `~/.cargo/credentials.toml` is valid.

#### EVIDENCE
`GET https://crates.io/api/v1/me` with `Authorization: <token>` → **403** with body
`{"errors":[{"detail":"this action can only be performed on the crates.io website"}]}`. The
token's format is correct (`cio` prefix, 35 chars) and **the publish that followed it succeeded**
— `relam-numeric` 0.1.0 is live on the registry.

#### REASONING
The 403 is **not** an authentication failure. crates.io restricts that endpoint to browser
sessions; API tokens are for the publish API. So the endpoint cannot be used to validate a token
at all — and its error message reads exactly like a revoked token to anyone expecting one.

#### COUNTER
The tempting move on seeing a 403 on a token check is to declare the credential dead and stop
publishing, or to go hunting for a new token. Both would have been wrong, and one of them would
have cost Casey a credential request. **The only honest test of a publish credential is the
publish itself** — and the dry-run does not use the token, so the first real publish is the test.

#### NEXT
Do not use `/api/v1/me` to check the crates.io token again. The publish + registry read-back is
the check. Note also `GET /api/v1/owners/me` → 404 (wrong path, no such endpoint).

### 4.3 A published number that its own oracle cannot reproduce

#### CLAIM
The relam published `exp05_capacity.json` L=16π value (`0.045030`) is not reproducible on this
box by the Python original that produced it.

#### EVIDENCE
Python re-run at the same commit and seed → `0.3527`; Rust → `1.021900`; published → `0.045030`.
4 of 6 published regimes move on re-run. The lane restored the oracle's `results/` afterwards
(`git status` clean at `2a095f2`).

#### REASONING
See §2. The estimator is proven exact on the oracle's own field (2.4e-15); the orbit is not
reproducible.

#### COUNTER
The counter-reading — "the lane changed the Python and broke it" — is excluded by the restore and
the clean git state, and by the fact that the Rust's number is also *different* (1.02), i.e. the
disagreement is not a single bad value.

#### NEXT
If a future lane can recover the exact environment (BLAS library, numpy build, thread count),
that would explain it. Cheap to try, nothing depends on it.

---

## 5. What was NOT done here, and why

- **`relam-control` was not ported.** `forecast.py` is the policy-search layer and the
  least-validated part of the original. It was left out and *said so*, rather than shipped
  untested. The name is still free on crates.io for a future lane.
- **No merge.** PR #1 stays open (D-08).
- **No `superinstance-thor`/`repertory` work** — that is the REPERTORY lane's brief, and the
  two lanes are kept apart so that one repo's failure cannot take the other's evidence with it.
