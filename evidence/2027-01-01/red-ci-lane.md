# generated 2027-01-01T20:33:48Z -- capture header added by scripts/fix-receipt-headers.py; the capture below is untouched
# Red-CI lane report — SuperInstance fleet

**Lane:** red-ci · **Machine:** thor (Jetson AGX Thor, Linux arm64) · **Date:** 2027-01-01
**Lane data root:** `/home/caseydigennaro/fleet-handoff/data/red-ci-2027-01-01/`
**Tape:** `/home/caseydigennaro/fleet-handoff/fleet-state/state.tape.jsonl`

**No PR was merged. Nothing was published to crates.io, npm or rubygems.**
Merging stayed paused (Casey, D-08); merging `main` *into* a PR branch is not merging the PR and was done once, on AI-Writings #98.

---

## 1. Result

| repo | PR | branch | head sha | rollup | mergeable | state |
|---|---|---|---|---|---|---|
| hybrid-lab | #1 | `fix/ci-token-permissions` | `d0b5fb8aa8b48a4d850dcaaf06e33e71509a886f` | **SUCCESS** | MERGEABLE | **CLEAN — fully green** |
| AI-Writings | #98 | `library/v1` | `44988d0df39ac141f3bd5ea48d31dddac623217e` | **SUCCESS** | MERGEABLE | **CLEAN — fully green** |
| hermes-construct | #4 | `fix/ci-token-permissions` | `7a92ca5debb03c61270d3fc435cd9ff80ebe8b76` | FAILURE | MERGEABLE | UNSTABLE — 1 red check out of 30; one owner decision left |
| DMLogn8n | #1 | `fix/ci-token-permissions` | `773612796c946765bf846e75ff2696c109662557` | FAILURE | MERGEABLE | UNSTABLE — four owner-scale items left |

Every conclusion above was read back from the GitHub API after the run finished, not from a build log. The four heads that were pushed this lane:

- hermes-construct: `9140dae04` (stale nix hash) then `7a92ca5de` (README + pgroup race)
- hybrid-lab: `d0b5fb8a` (SQLAlchemy 2.0 `text()`)
- DMLogn8n: `773612796` (Python 3.9 runner + CodeQL v4)
- AI-Writings: `44988d0d` (merge of `main`, 43 file-location conflicts resolved)

---

## 2. Per repo — real cause, change, runs, conclusion

### 2.1 hermes-construct — PR #4

**Cause (from the job logs, not from the repair lane's report).** The repair lane reported one cause; the logs showed seven distinct ones.

1. **CRLF in every committed `.nix` file** (4206 of 4308 tracked files were CRLF). The `''` strings in `nix/` embed shell scripts, so every embedded script was generated with CRs: `fix-lockfiles: line 5: syntax error near unexpected token $'in\r''` and `/build/.attr-0l2nk...: line 1: $'\r': command not found`.
2. **`extract_media`** in `gateway/platforms/base.py` had lost `_mask_protected_spans(cleaned)` from its deletion pass. Regression by `c32e58d5a` (2026-06-01 14:23:09), 47 seconds after `eadf32e80` (14:22:26) had it right. `MEDIA_TAG_CLEANUP_RE`'s bare-path branch spans whitespace, so `"See MEDIA:/r/a.png and \`MEDIA:/ex/b.png\` inline"` matched as one span and left `"See  inline"`.
3. **Stale `fetchNpmDeps` hash** — first `nix/tui.nix:7`, then `nix/web.nix:7` (see 3.1 below).
4. **CRLF in `setup-hermes.sh`**.
5. **xAI provider label** — `get_label("xai")` returns models.dev's live `"SpaceXSI"`, not a stable string.
6. **Curated-floor truncation** — `list_authenticated_providers` caps at 50 models, and opencode-go publishes 56, so the curated floor `_merge_with_models_dev` appends was cut.
7. **`NameError: name 'repo_root' is not defined`** in `tests/test_auto_deploy.py`; the generator path `Path(sys.argv[0]).parent.parent` resolved to site-packages under pytest; the deploy script was invoked with `sys.executable` and Windows path separators; `test_opencode_go_flat_namespace.py` was not hermetic (it auto-corrected from the live catalog).

**Changes pushed** (to the existing PR branch `fix/ci-token-permissions`):

- CRLF → LF for 12 `.nix` and 29 `.sh` files; `.gitattributes` gains `*.nix text eol=lf` and `*.sh text eol=lf` so it cannot regress.
- `_mask_protected_spans(cleaned)` restored in `extract_media`.
- `nix/tui.nix` hash corrected, then `nix/web.nix` hash corrected.
- `tests/test_auto_deploy.py` mechanical fixes (`repo_root` → `_REPO_ROOT`, generator path via `__file__`, deploy invocation).
- `test_opencode_go_flat_namespace.py` made hermetic.
- xAI assertion rewritten to assert the *property* (API-key label ≠ OAuth label) rather than upstream's live registry name.
- **README.md**: added an "Install on Windows" section pointing at `scripts/install.ps1`.
- **`tests/tools/test_mcp_stability.py`**: the pgroup-reaping test now waits for the pid file to hold a value instead of only to exist.

**3.1 The two nix hashes — what the logs actually said.** After the first push, the nix job still failed, and the step list was misleading: "Check flake" and "Build package" report `conclusion: success` because both carry `continue-on-error: true`, while their *outcome* was failure. The job's own diagnostic step is the real evidence — it ran `prefetch-npm-deps` against the committed lockfiles:

- `nix/tui.nix` → `sha256-h/BaP8mn/94Pk9wphtZn6HploCNvhP2ZrPzGMnb6edI=` — **ok** (my fix had landed).
- `nix/web.nix:7` → `sha256-HV0aISBVjwbGqDj8qQynSxGFrrZDzuYAW3D3lB/x3zo=` **→** `sha256-G+IBC+V33AaR8sNpRDrStVnA/KzKkqUVLCnzlL2FIqM=` — still stale.
- The whole build log carried exactly one error: `hermes-web> ERROR: npmDepsHash is out of date`, and `hermes-agent` failed only as a downstream dependency of `hermes-web`. Everything else in the flake built.

The repository also posted a sticky PR comment (`nix-lockfile-check`) carrying the same report, which is how the second stale file was found without a log download.

**Runs.** Round 1 (head `95338aa4`): `53188052293`, `53188052298`, `53188052272`, `53188052273`, `53188052304` (nix), `53188052312`, `53188052341`, `53188052359`, `53188052363`, `53188052496` — nix failed.
Round 2 (head `9140dae04`): `53191241344`, `53191241385`, `53191241387`, `53191241400`, `53191241402`, `53191241416`, `53191241417` (nix), `53191241456`, `53191241462`, `53191241509` — `nix (ubuntu-latest)` **SUCCESS**.
Round 3 (head `7a92ca5de`): `53192952278`, `53192952288`, `53192952292`, `53192952311`, `53192952331`, `53192952338`, `53192952341`, `53192952351`, `53192952376`, `53192952502` — the nix pair is in `53192952502` (both legs SUCCESS), the test matrix in `53192952338` and `53192952292`. Final reading of the head `7a92ca5de`: **29 job checks — 22 SUCCESS, 6 SKIPPED, 1 FAILURE** — plus GitGuardian SUCCESS, so exactly one check is red out of 30. `nix (ubuntu-latest)` SUCCESS, `nix (macos-latest)` SUCCESS, `test (3.10)/(3.11)/(3.12)` SUCCESS, `test (1)`–`test (6)` green except `test (3)`, `e2e` SUCCESS, `ruff enforcement (blocking)` SUCCESS, `Windows footguns (blocking)` SUCCESS, `check-attribution` SUCCESS, `Lint Dockerfile (hadolint)` SUCCESS, `Lint docker/ shell scripts (shellcheck)` SUCCESS, `uv lock --check` SUCCESS, `Scan PR for critical supply chain risks` SUCCESS, `Check PyPI dependency upper bounds` SUCCESS.

**3.2 The one remaining failure — `test (3)`.** `tests/test_auto_deploy.py` asserts that `.hermes/scripts/gen_hermes_sub.py` and `.hermes/scripts/auto_deploy.sh` exist. They do not: `git ls-files .hermes` returns **0 files**, `.gitignore` line 94 ignores `.hermes/`, and neither script appears at any path in the repository history. The test asserts on artifacts that are deliberately outside version control, so it cannot pass in CI as the tree stands. Deleting or skipping the test is not this lane's call — see section 4.

**Local verification** (on disk, not from build logs): `tests/gateway/test_platform_base.py` 139 passed 2 skipped; `test_opencode_go_in_model_list.py` 2 passed; the extracted `fix-lockfiles` script fails `bash -n` at the CRLF head with the CI's exact CR error and passes on the LF tree, the two byte-identical once CR is stripped; `cross-eval` script `bash -n` exit 0; `TestReadmeNoLongerSaysWindowsUnsupported` 2 passed; `TestStdioPgroupReaping` 4 passed; `ruff check .` passes.

### 2.2 hybrid-lab — PR #1

**Cause.** `backend/orchestrator/app/models.py` used `postgresql.UUID(as_uuid=True)`, and `backend/orchestrator/tests/test_api.py` creates tables on `sqlite:///./test.db` at import — `CompileError: (in table 'sessions', column 'id'): SQLiteTypeCompiler ... can't render element of type UUID`, collection aborted (exit 2). Behind it: exactly 89 flake8 findings (33 F401, 32 F541, 9 E402, 8 F841, 4 C901, 2 E226, 1 E129), and `black --check` would also have failed on 40 files, never reached because flake8 failed first.

**Changes pushed.** `sqlalchemy.Uuid` replaces `postgresql.UUID`; all 89 flake8 findings cleared; black-clean. E402 fixes use a short `# noqa: E402` with the reason on the line above (long noqa comments were relocated by black onto a closing paren, where flake8 could not see them); the same applies to `# noqa: C901`, which must sit on the `def` line flake8 reports. C901 was split: `RefinementWorker.process_session` was genuinely over the limit and was extracted into `_refinement_blocked_reason()` with identical messages; the three `backend/orchestrator/test_*_flow.py` files are standalone scenario scripts that pytest does not collect, so they carry `# noqa: C901`.

**Second defect, found only after the first push.** With the lint gate green the run got further and `Orchestrator Integration Test` failed:

```
Traceback (most recent call last):
  File "<string>", line 6, in <module>
AssertionError
Database connection failed: Not an executable object: 'SELECT 1'
```

`check_db_connection()` in `backend/orchestrator/app/db.py` called `conn.execute("SELECT 1")`. SQLAlchemy 2.0 removed the implicit coercion of a bare string into an executable statement and `backend/orchestrator/requirements.txt` pins `sqlalchemy==2.0.23`, so every call raises `ObjectNotExecutableError`. Fixed by wrapping the statement in `sqlalchemy.text()` — the product code was wrong, not the gate.

**Runs.** Round 1 (head `f75dfda7`): `53188055824`, `53188055849` — `Orchestrator Integration Test` FAILURE, `CI Summary` FAILURE.
Round 2 (head `d0b5fb8a`): `53191500600`, `53191500658` — **all eight legs SUCCESS**, including `Orchestrator Integration Test` (job `164718219440`) and `CI Summary` (job `164718938953`). Rollup **SUCCESS**, mergeable **CLEAN**.

**Local verification:** flake8 → **0**; `black --check` → 54 files unchanged; `pytest tests/` → **261 passed 7 skipped**; `pytest backend/orchestrator/tests/` → **12 passed**; `check_db_connection()` returns **True** under SQLAlchemy 2.0.23 (it previously raised).

### 2.3 DMLogn8n — PR #1

**Cause.** The failing run `51922134704` is `.github/workflows/ci-cd.yml` ("CI/CD Pipeline"). Three legs died at `pip install -r requirements.txt` — there is no requirements file at the root of this monorepo. The matrix `[3.9, 3.10, 3.11]` was unquoted, so YAML read them as floats: `yaml.safe_load` gives `[3.9, 3.1, 3.11]`, the leg was named "test (3.1)" and there was no "test (3.10)". `github/codeql-action/upload-sarif@v2` and `init@v2`/`analyze@v2` were deprecated. `frontend/player-dashboard/package-lock.json` was never committed, so setup-node reported "Some specified paths were not resolved".

**Changes pushed.** CodeQL v2 → v3 (then v4, below); matrix quoted; install step → `multi-portal-gateway/requirements.txt` plus numpy/python-socketio/pytest/pytest-cov/mypy; `frontend/player-dashboard/package-lock.json` committed (724 KB, lockfileVersion 3).

**Third round (head `773612796`).** Two more defects surfaced, both found by re-reading the new logs:

- `test (3.9)` died in `Set up Python 3.9`: *"The version '3.9' with architecture 'x64' was not found for Ubuntu 26.04."* `ubuntu-latest` now resolves to Ubuntu 26.04, which no longer publishes Python 3.9, so `actions/setup-python@v4` failed before installing anything. **Fix:** the 3.9 leg is pinned to `ubuntu-22.04`, which still ships 3.9, so the version keeps being tested rather than being dropped. Verified in the new run: `Image: ubuntu-22.04`, Python 3.9.25 downloaded, dependencies installed. The leg now fails at the same shared lint gate as 3.10 and 3.11 instead of dying at setup-python. `fail-fast: false` was also set: one unusable Python version was cancelling the other two legs (both were CANCELLED, not passed or failed), so the run said nothing about versions it could have tested. Every leg now reports; the job still fails if any leg fails.
- CodeQL **v3 is itself deprecated**: the upload-sarif step prints GitHub's own notice — *"CodeQL Action v3 will be deprecated in December 2026. Please update all occurrences of the CodeQL Action in your workflow files to v4."* `init`, `analyze` and `upload-sarif` are now **v4** (latest tag `v4.39.7`).

**Runs.** Round 1 (head `0c5ad942`): `53188057016`. Round 2 (head `773612796`): `53191373609` — `test (3.9)`, `test (3.10)`, `test (3.11)`, `security`, `test-frontend` FAILURE, `Trivy` FAILURE, `docs`/`build`/`deploy-*`/`performance-test`/`e2e-test` SKIPPED.

**Local verification:** `npm ci --dry-run` exit 0, 1446 packages; `flake8 . --count --select=E9,F63,F7,F82` reproduces the CI's 478 findings on the PR head; Bandit reproduces 1365 findings (saved to `evidence/measure/dmlogn8n-bandit.json`).

### 2.4 AI-Writings — PR #98

**Cause.** Not an Actions setting. `mergeable: false`, `mergeable_state: dirty` — a merge conflict. Both required checks (`corpus-guard` 40244320776, `CI` 40244320722) were **success** on head `c4397a40`. Cause: the branch renamed five top-level directories; main added 43 new writings under the old paths → 43 file-location conflicts, each with only a stage-3 entry and no content conflict.

**Change.** `main` merged **into** the branch (not a rebase), accepting each new file at its renamed location. New head `44988d0d`. API now reports `mergeable: true`, `mergeable_state: blocked` (blocked only on the merge pause). Runs `53188113494` (`corpus-guard`) and `53188113502` (`Writings gate`) both SUCCESS; rollup **SUCCESS**, mergeable **CLEAN**.

---

## 3. Lane corrections — four statements in the repair lane's report that the logs contradict

1. **DMLogn8n's `security` job fails at Bandit, not CodeQL.** The Trivy scan step succeeds, the upload-sarif step succeeds ("Successfully uploaded results"), and the **Bandit** step exits 1. CodeQL was a real problem, but a separate one, and fixing it did not move the job.
2. **DMLogn8n's three test legs died at `pip install`, and the matrix was YAML-float-mangled.** They died at `pip install -r requirements.txt` (no such file at the root of the monorepo), and the matrix `[3.9, 3.10, 3.11]` parsed as `[3.9, 3.1, 3.11]` — the leg was named "test (3.1)" and no "test (3.10)" ever existed. A third cause the report did not mention: one unusable Python version cancelled the other two legs, so 3.10 and 3.11 never reported anything.
3. **hermes-construct's five legs have seven causes, not one.** CRLF was one of them, and a necessary one, but it was never the whole story: the `extract_media` regression, two separate stale nix hashes in two different files, the xAI live-label assertion, the curated-floor truncation, and the `test_auto_deploy.py` `NameError` were all independent. Fixing CRLF alone left the nix job red on `nix/web.nix`.
4. **hybrid-lab's 89 count is correct, but black would also have failed on 40 files.** The 89 flake8 findings were right; the claim that fixing them would make the gate pass was not — `black --check` was the next gate and would have failed on 40 files. Both are now clear (`flake8` → 0, `black` → 54 unchanged), and a fifth defect (the SQLAlchemy 2.0 `text()` call) only appeared once the lint gate was green.

**One more correction to the repair lane's framing of DMLogn8n's `security` job.** The report treated CodeQL as the failing step. Separately, the Trivy SARIF upload creates a *second*, independent red check: GitHub's code-scanning check run named "Trivy", titled *"59 new alerts including 1 critical severity security vulnerability"* (1 critical, 22 high, 33 medium, 3 low). Fixing Bandit alone will not make this repo green.

---

## 4. Still red — the requirement, the owner, and the exact command

Nothing in this list was changed by this lane. Each item is owner-scale: they require writing code or artifacts, not fixing CI plumbing.

### 4.1 hermes-construct PR #4 — one test, one decision
**Requirement:** `tests/test_auto_deploy.py` drives `.hermes/scripts/gen_hermes_sub.py` and `.hermes/scripts/auto_deploy.sh`. Neither has ever been committed; `.gitignore` line 94 ignores `.hermes/` and `git ls-files .hermes` returns 0 files.
**Owner:** Casey (repo owner) — this is a decision about whether the `.hermes/` tree belongs in version control, not a CI fix.
**Exactly what they would run:** either commit the two scripts and un-ignore the paths (`git add -f .hermes/scripts/gen_hermes_sub.py .hermes/scripts/auto_deploy.sh` plus a `.gitignore` negation), or retire the test (`git rm tests/test_auto_deploy.py`). This lane did neither, because deleting a test is not a CI-lane call.
**After that**, the PR is green: every check but that one already passes.

### 4.2 DMLogn8n PR #1 — four items
**(a) The lint gate: 483 findings.** CI reports 49 E999, 433 F821, 1 F823; a local recount on the PR head gives 478 (44 E999, 433 F821, 1 F823) over **157 distinct files** and 103 distinct undefined names — 311 of them under `multi-portal-gateway/`, the rest scattered over ~60 other sub-projects of a ~100-project monorepo. 44 files do not parse at all (e.g. `tests/unit/test_combat_service.py` has `def_test_attack_against_blinded_target`, `tests/run_comprehensive_tests.py` has a stray `n` before a dict literal). Most F821s are missing imports (`logger` 96, `random` 54, `np` 29, `uuid` 20, `User` 18, `os` 15).
**Owner:** Casey.
**Exactly what they would run:** `cd DMLogn8n && flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics` and work the 157 files. (Note the gate's scope — `flake8 .` over a monorepo of ~100 sub-projects — is itself an owner decision. Narrowing it to the project the job installs would clear most of these findings, and that would be a gate change, so this lane did not make it.)

**(b) Bandit: 174 findings.** Bandit reported 1365 findings, of which **174 are MEDIUM or HIGH** across 76 files and are the ones that fail the gate: B324 53 HIGH, B202 6 HIGH, B701 2 HIGH, B108 29, B608 24, B104 22, B301 12, B615 7, B307 6, B113 4, B614 3, B314 3, B102 2, B318 1. The other 1191 are LOW and do not fail it.
**Owner:** Casey (security posture decision — the B608 SQL-injection and B202 unsafe-tar findings are real).
**Exactly what they would run:** `cd DMLogn8n && pip install bandit && bandit -r multi-portal-gateway/ -f json -o bandit-report.json`, then triage the 174 MEDIUM/HIGH findings. **This lane deliberately did not add a severity threshold**, because a threshold would weaken the gate to make it green.

**(c) The frontend app: 16 missing modules.** `frontend/player-dashboard/src` contains only `App.tsx` and `pages/Dashboard.tsx`. `App.tsx` imports `./store`, `./contexts/AuthContext`, `./contexts/SocketContext`, `./components/LoadingScreen`, `./components/Layout`, `./components/ProtectedRoute` and lazily imports `./pages/{Characters,Games,Chat,Profile,Login,Register}`; `Dashboard.tsx` imports `../services/api`, `../contexts/AuthContext`, `../components/{StatCard,ActivityFeed,QuickActions}`. **16 of the 18 referenced source files do not exist.** `npm ci` now works (1447 packages, my committed lockfile), and the job then fails at *"No tests found, exiting with code 1"* because there are no test files either.
**Owner:** Casey.
**Exactly what they would run:** write the 16 modules and the test suite, then `cd frontend/player-dashboard && npm test -- --coverage --watchAll=false`. Note the `npm run build` step in the same job fails for the same reason.

**(d) The 59 Trivy code-scanning alerts** (1 critical, 22 high, 33 medium, 3 low), reported by GitHub's own code-scanning check for the SARIF this workflow uploads. **Owner:** Casey. **Exactly what they would run:** open the check (`https://github.com/SuperInstance/DMLogn8n/runs/164717946677`) or `gh api /repos/SuperInstance/DMLogn8n/code-scanning/alerts`, triage the 1 critical and 22 high first.

**(e) Also open:** the `source_code` submodule. The index carries a gitlink for `source_code` but **`.gitmodules` was never committed** — every checkout prints `fatal: No url found for submodule path 'source_code' in .gitmodules`. **Owner:** Casey — restore `.gitmodules` and the submodule, or drop the gitlink. Also note `returntocorp/semgrep-action@v1` was last pushed 2024-01-22.

### 4.3 conservation-action — npm publish blocked on 2FA
**Requirement:** publish `superinstance-mcp@0.1.3`, staged on PR #3 (head `7eaab37a`).
**Owner:** Casey for the npm 2FA; root owns the publish law (a publish run is in flight, and crates.io/npm/rubygems publishes were not touched by this lane).
**Exactly what they would run:** `npm publish` from the PR #3 branch after completing npm 2FA, or `npm publish --otp=<6-digit code>`.

### 4.4 quilt-k3s — the image does not exist and nothing can build it
**Requirement:** the chaos job fails on the runner's kubelet with `ImagePullBackOff` for `ghcr.io/superinstance/quilt-agent:0.1.0`. Probed: the manifest returns **401 UNAUTHORIZED**, the token endpoint returns **403 DENIED**, `GET /user/packages` returns 403 (no `read:packages`). **Image existence is UNKNOWN, not ABSENT** — the probe could not read it. quilt-k3s has only 2 workflows (`chaos-ci.yml`, `code-review.yml`), **no Dockerfile anywhere**, zero Actions secrets, and no `packages: write`. A code search for `quilt-agent user:SuperInstance` returns exactly one hit — `lanes/make-valuable/census.json` in `SuperInstance/research` — so no repo in the fleet builds this image.
**Owner:** Casey / root.
**Exactly what they would run:** write a `Dockerfile` that builds the agent, add a build-and-push workflow with `permissions: { contents: read, packages: write }` (or use a PAT with `write:packages`), then `docker build -t ghcr.io/superinstance/quilt-agent:0.1.0 . && docker push ghcr.io/superinstance/quilt-agent:0.1.0`. Until then the chaos leg cannot pass, and no amount of CI plumbing changes it.

### 4.5 sunset-ecosystem — the job hit GitHub's 6-hour limit
**Requirement:** run `53134534641` did conclude — `cancelled`. `ci / test` ran 11:51:53Z → 17:52:09Z = **6h00m16s** and was killed at 82% of pytest. There is **no `timeout-minutes` anywhere** in the repo, so GitHub's 6-hour job limit applied.
**Owner:** Casey.
**Exactly what they would run:** add `timeout-minutes: 60` under the `test:` job in `.github/workflows/ci.yml`, then re-run and find the slow test with `pytest --durations=20` (or `--durations-min`). Setting the timeout makes the job fail fast and legibly instead of being cancelled at 6 hours.

### 4.6 AI-Writings PR #98 — done, waiting only on the merge pause
Green and mergeable CLEAN. Root's merge when merging resumes.

---

## 5. Fleet CI health receipt

**Population:** all **5739** repositories of the account (`gh api users/SuperInstance/repos?per_page=100&affiliation=owner --paginate`). Nothing sampled.

**Coverage:**
- **3502** repos have `.github/workflows`; **2 are archived** → **3500 live**.
- **5098** workflow files in total.

**Default-branch rollup, over the 3500 live repos:**

| state | repos |
|---|---|
| SUCCESS | 2007 |
| **FAILURE** | **1074 (30.7%)** |
| no rollup | 418 |
| PENDING | 1 |

**Redness detail:** 3340 check contexts were recorded on the 1074 red repos; **1847 are red** (1569 FAILURE + 278 CANCELLED) across **327 distinct red check names**. (The stored summary `fleet-red-summary.json` lists 326 entries summing to 1847; the raw recount gives 327 distinct names — one name is counted differently between the two. The 1847 total is identical in both.)

**Biggest single source of redness — Rust CI:** `test` 404, `fmt` 381, `clippy` 283, `Check & Test` 132 = **1200 of 1847 (65.0%)**. Next: Python matrix legs — `test (20)` 40, `test (18)` 39, `test (3.11)` 36, `test (3.10)` 35, `test (3.12)` 35, `test (22)` 34.

**Workflow token permissions (measured only — this lane edited no `permissions:` block):**
- **3926 of 5098 workflow files (77.0%)** have no `permissions:` block.
- **3394 of 3502 repos (96.9%)** are affected.
- Cross-reference with the parallel permissions lane: at measurement time **203 PRs over 200 unique repos** titled *"ci: declare workflow token permissions explicitly"*; **all 200 are inside the gap list and none are outside it** → no duplicated and no wasted work. (Re-measured at hand-off: **205 PRs** — the lane is still adding.) **3194 gap repos still have no such PR.**
- The 200-repo list is saved at `evidence/measure/perm-prs.txt`.

**Measurement path:** `/home/caseydigennaro/fleet-handoff/data/red-ci-2027-01-01/evidence/measure/`
- `fleet-workflow-sweep.jsonl` (5739 rows) · `fleet-workflow-permissions.jsonl` (3502 rows) · `fleet-red-checks.jsonl` (1074 rows)
- `fleet-red-summary.json` · `fleet-perms-summary.json` · `fleet-perms-gap.json` · `perm-prs.txt` · `owner-repos.txt`
- `dmlogn8n-bandit.json` (1365 findings) · `hybrid-lab-flake8-findings.txt`
- Three GraphQL passes at 1 point per 40–50 repos: **664s** (sweep, 5739), **278s** (permissions, 3502), **92s** (red detail, 1074).

**Job logs** (verbatim failing job logs, and the run-level zips they came from) are in `/home/caseydigennaro/fleet-handoff/data/red-ci-2027-01-01/evidence/ci-logs/`, unzipped under `unz/`.

---

## 6. What was NOT verified, and what was not done, and why

- **The hermes nix build itself is unverified locally** — `nix` is not installed on this machine. The corrected `web.nix` hash was taken verbatim from the CI's own `prefetch-npm-deps` diagnostic (a computation over the committed `web/package-lock.json`, not a guess) rather than re-derived. The CI run is the proof: `nix (ubuntu-latest)` and `nix (macos-latest)` both SUCCESS on head `7a92ca5de`.
- **DMLogn8n's four residual items were not fixed** (483-finding lint debt, 174 Bandit findings, 16 missing frontend modules, 59 Trivy alerts) — owner-scale code/artifact work, and narrowing either gate would have been a gate change.
- **hermes-construct's `tests/test_auto_deploy.py` was not deleted or skipped** — its subject has never been committed and un-ignoring `.hermes/` is the owner's call.
- **The Bandit gate was not weakened** — no severity threshold was added despite 1365 findings. The severity split is reported instead.
- **No `permissions:` block was added anywhere** — that is the parallel lane's work; this lane measured only.
- **quilt-k3s's image existence is UNKNOWN, not ABSENT** — the registry probe returned 401/403, so no conclusion was drawn.
- **No PR was merged**, and nothing was published to crates.io, npm or rubygems.
- **64 modules under `tests/gateway/` fail to *collect* locally** in hermes-construct (missing `dotenv` and similar) — an environment gap on this machine, not a code failure; the affected tests were re-run in a venv with the needed extras.
- **Some local failures in the two hermes test files I touched are environment gaps** (`prompt_toolkit` missing) — the specific tests changed were run in `/tmp/hvenv` and pass.
- **The DMLogn8n local flake8 count (478) is 5 lower than CI's (483)** because CI lints the merge ref, which also carries main's files. Both numbers are reported.
- **Tape head hashes move**: the tape is shared with other lanes, so the head hash below is a snapshot at hand-off time.

---

## 7. Tape

Tape: `/home/caseydigennaro/fleet-handoff/fleet-state/state.tape.jsonl`

Cells written by this lane:

| cell | seq | content |
|---|---|---|
| `lanes.red-ci.fixes` | 271 | the three code fixes pushed to hermes / hybrid-lab / DMLogn8n |
| `lanes.red-ci.notes` | 272 | the owner requirements for the non-fixable repos |
| `lanes.red-ci.fleet-health` | 277 | the fleet CI health receipt |
| `lanes.red-ci.conclusions` | 279, 280 | the re-read conclusions and every correction (seq 279 and 280 are the same payload ingested twice — the cell was submitted twice; the chain verifies and nothing was rewritten) |

Hermes round-3 job-check census on head `7a92ca5de`: 22 SUCCESS, 6 SKIPPED, 1 FAILURE (`test (3)`), 29 job checks in total; plus the external GitGuardian check, 30 contexts.

Final verification:

```
fleet-cell verify --tape ~/fleet-handoff/fleet-state/state.tape.jsonl --json
{
  "schema": "fleet-cell-verify/v1",
  "tape": "/home/caseydigennaro/fleet-handoff/fleet-state/state.tape.jsonl",
  "records": 281,
  "verified": true,
  "head_hash": "16dda4c5dcd3533e169452338a99ae1bc854c837ce297ef4121dc162c32e7060",
  "errors": []
}
```

**Final tape head hash: `16dda4c5dcd3533e169452338a99ae1bc854c837ce297ef4121dc162c32e7060`** (seq 280).
(The previous head, before this lane's last cell, was `4ed1779551554ad0a6ca3abeaf644b12534ee24554f665b7e28e731583c55f7f` at seq 279; before that `33843bc5c84c8a88b63b184fe83fc9384486beab14919a8f8ee6da84d747a5a5` at seq 278.)

---

## 8. Paths

| what | path |
|---|---|
| this report | `/home/caseydigennaro/fleet-handoff/reports/red-ci-lane-2027-01-01.md` |
| lane data root | `/home/caseydigennaro/fleet-handoff/data/red-ci-2027-01-01/` |
| failing job logs | `.../evidence/ci-logs/` (zips + `unz/`) |
| fleet measurements | `.../evidence/measure/` |
| clones at PR heads | `.../work/{hermes-construct,hybrid-lab,DMLogn8n,sunset-ecosystem,quilt-k3s,AI-Writings}` |
| tape | `/home/caseydigennaro/fleet-handoff/fleet-state/state.tape.jsonl` |
