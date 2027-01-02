# 01 — The tasklist: everything on the plate

*Session 2027-01-01 · status: current · this is the product*

Every line has a state and a next action. States:

- **DONE** — merged or published, and independently re-verified on disk.
- **IN FLIGHT** — work exists, a lane or a PR is live, and the next action is to finish it.
- **BLOCKED** — waiting on a decision or a credential that only Casey can supply.
- **QUEUED** — a brief exists and is ready; it needs a slot.
- **DESIGNED** — the thinking is done and written; the building is not started.

---

## A. qroom — the room kernel and its zoo

| Item | State | Next action |
|---|---|---|
| L1 — five sim profiles as pinned data | DONE | — (main `e6270dc`) |
| L2 — `web/qroom-chain.js` chain walker, 13 goldens | DONE | — (main `bcf909e`) |
| L3 — `web/sim/` page shell, spreadsheet + room | DONE | — (main `bfd56f3`) |
| L4 — seven visual tutorials T1–T7 | DONE | — (PR #10 merged, main `2af2d0d3`) |
| L5 — public Pages deploy + receipts | DONE | — (live at `https://qroom-zoo.pages.dev/`) |
| L6 — arduino-router bridge client | IN FLIGHT → **BUILT, PR #1 open, CI green** | brief at `/tmp/lane-qroom-bridge.md`; lane `bg_e032ee1b` finished — see the amendment below |
| LAN live tier on Thor (qroomd on 127.0.0.1) | **BUILT — service installed, running on loopback** | lane `bg_f3c5d107`; **PR #15 OPEN, NOT merged** (CI 53135082171 success); daemon live at `127.0.0.1:8787` |
| CI action pins → v7 | DONE | — (PR #11 merged, main `aca8215b`) |

> **AMENDED 2027-01-01T11:52Z — L6 IS BUILT. Root verified it independently.**
> Repo `SuperInstance/qroom-bridge`; **PR #1 OPEN, NOT merged**, branch `feat/bridge-client-pr`,
> head `f93fb3ec`; **CI run `53133491877` = success**. Zero runtime dependencies, **67/67 tests**
> green locally and on MSRV 1.75. Report: `~/fleet-handoff/reports/qroom-bridge.md` (14,898
> bytes). Tape: 242 records, verified, head `e752fca98ec8d513e463fb3b672219b8a9351ad2d2eb145ac2f718f1f4f0b00b`.
>
> The gate is **load-bearing, and was proven so by mutation**: a 254-byte request is sent, a
> 255-byte request is refused locally, and disabling the cap check **fails 4 of the 7 oversize
> tests**. That is the difference between a test that exists and a test that holds the line.
>
> The lane also recovered from its own bad branch shape: its scaffold commit had been layered
> *on top of* the crate commit as a revert, so the feature branch was an **ancestor** of main
> and GitHub refused with "No commits between main and feat/bridge-client". It rebuilt the
> branch by cherry-pick (tree hash byte-identical to the green commit), pushed it as a new
> branch, deleted the stale one **without a force-push**, and opened the PR from the rebuilt
> branch.
>
> Hardware honesty: **nothing was flashed, no serial port was opened, no pin was driven, and
> ADB was not used** — the router socket `/var/run/arduino-router.sock` does not exist on this
> box, so the scope was the fake socket, the 254-byte cap and the codec. That is the whole scope,
> not a compromise.
>
> **AMENDED 2027-01-01T12:05Z — THE LAN TIER IS BUILT AND RUNNING.** Lane bg_f3c5d107 finished;
> root verified it independently: **PR #15 OPEN, NOT merged** (branch feat/qroom-lan-tier, head
> 8db7292f, **CI run 53135082171 = success**, all six jobs green); /usr/local/bin/qroomd installed;
> the daemon is **live as a systemd service** on 127.0.0.1:8787 with --state /var/lib/qroom.
>
> **THE UNIT AS WRITTEN DID NOT START, AND THE FIX IS IN THE PR.** The error was
> "cannot open the room in state: Read-only file system" — ExecStart had no --state, so the
> daemon's default **relative** state directory resolved to /state, which is read-only under
> ProtectSystem=strict. The fix pins --state /var/lib/qroom (the directory the unit already
> declares) and writes the loopback --listen out explicitly, **so a LAN bind stays a visible
> edit**. The installed unit's md5 equals the repo unit's.
>
> **THE TIER SEPARATION WAS PROVEN WITH TEETH, not asserted.** The public-build scan passes on the
> current tree (61 files, "no write-capable construct: this build cannot write"), and on a temp
> copy it **fails** on a live/ file in the published tree and on an injected method: "POST".
> The LAN write path stays outside web/, and the repo's own live smoke drove it end to end on
> loopback (24 checks, 23 ok — owner grants land, the agent's own grant is refused 403).
>
> **Two honest limits the lane recorded:** the install is **workshop-host state** — no packaging,
> no upgrade path, nothing survives a reimage — and the **public tier was not re-fetched** from
> https://qroom-zoo.pages.dev/ for a byte comparison. The bind stayed on loopback, because the
> pairing-code trust root makes that Casey's call, not a lane's.

**L6 note — why it is not simply "build it":** the router socket `/var/run/arduino-router.sock`
**does not exist on this box** and `arduino-reset` is not installed. The assignment is therefore
the fake socket, the 254-byte cap, and the codec — not a compromise, the whole scope. Hardware
work is Casey-gated.

---

## B. CI repair lanes — four lanes died on a quota, with work on disk

All four lanes died with the same error: `Token Plan usage limit reached ... (2056)`. **A lane dying
is not a lane finishing.** Their PRs survived; their reports did not.

| Repo | PR | State | Next action |
|---|---|---|---|
| synesis | #1 | IN FLIGHT, MERGEABLE, red CI | finish the PR, land a report |
| quilt-k3s | #14 | IN FLIGHT, MERGEABLE | re-run the chaos job, land a report |
| quilt-pincher | #43 | IN FLIGHT, MERGEABLE, green | land a report; verify the dependabot-branch reasoning |
| quilt-core-os | #5 | IN FLIGHT, MERGEABLE, `build-snap` still red | decide: is it a code fix or a signing/toolchain blocker? |
| AI-Writings | #98 | IN FLIGHT, mergeability UNKNOWN | re-check; the generator may need a secret only Casey has |
| plato-deploy-policy | #2 | IN FLIGHT, **CONFLICTING** | rebase onto main, then finish |
| gguf-mmap | — | **no PR** | the lane died before opening one; the diagnosis is known (rustfmt drift) |
| triplet-miner-rs | — | **no PR** | the lane died before opening one; red since 2026-05-27, log 410-gone |

> **AMENDED 2027-01-01T12:08Z — BOTH RESUMED LANES HAVE LANDED, AND THE REPORTS ARE NOW ON DISK.**
> The **quintet** (lane bg_5a6c5931) finished: **gguf-mmap #1** opened and green on both runs
> (the failure was **220 rustfmt hunks across 17 files** — a whole-tree reformat, not the
> one-line diff the old brief blamed); **triplet-miner-rs** needed no PR because the cause was
> fixed upstream and **main is already green** (run 53062208929, push); **quilt-pincher #43**
> verified green; **quilt-core-os #5** extended with two real fixes, including the documented
> **iptables FORWARD policy** that Docker on the runner image sets to DROP, which breaks LXD
> bridge NAT (the lane pulled the upstream issue rather than guessing); **AI-Writings #98** is
> **BLOCKED on an Actions permission setting only the owner can flip** — that one is Casey's.
> Report: `~/fleet-handoff/reports/ci-repair-quintet.md` (20,740 bytes).
>
> The **trio and quartet** (lane bg_972d4d43) finished with all eight PRs open and unmerged —
> synesis #1, quilt-k3s #14, plato-deploy-policy #2, DMLogn8n #1, conservation-action #1,
> hybrid-lab #1, sunset-ecosystem #38, hermes-construct #4 — **but it left no report file**, so
> a follow-up lane is writing it from the GitHub evidence. Root verified each PR's head sha.
>
> **The substantive finding underneath all eight:** a fleet CI action invoked
> `npx -y superinstance-mcp`, and the **published npm tarball for `superinstance-mcp` 0.1.2
> ships NO `dist/` at all** — it ships `src/index.ts`, while `package.json` points `main` and
> `bin` at `dist/index.js`. So the command dies with **exit code 127**, and the step piped the
> failure into `/dev/null`, which is why the log said nothing but "exit code 127". Root
> confirmed this by downloading the registry tarball. A follow-up lane is fixing the source
> and adding a guard test that fails if the tarball would ship without the file `bin` points at.
>
> **AMENDED 2027-01-01T12:19Z — THE TRIO/QUARTET REPORT IS NOW ON DISK (721 lines), AND ITS
> VERDICT IS SEVERAL ROOT CAUSES, NOT ONE.** `~/fleet-handoff/reports/ci-repair-trio-quartet.md`,
> re-derived from the GitHub job logs rather than from the PR titles. **Green now:** synesis #1
> (CI `53133792305` success), plato-deploy-policy #2 (`53129109087` success). **Still red, and
> why:** quilt-k3s #14 (chaos CI `53134219978` — the image `ghcr.io/superinstance/quilt-agent:0.1.0`
> is not in GHCR), DMLogn8n #1 (CodeQL v1/v2 deprecated, cache path unresolved, three test legs),
> conservation-action #1 (exit 127 — the npm defect), hybrid-lab #1 (SQLAlchemy UUID on SQLite,
> 89 flake8 findings), hermes-construct #4 (a real assertion failure plus a CRLF bug in
> `fix-lockfiles`), sunset-ecosystem #38 (run `53134534641` still running — **conclusion
> UNKNOWN**, recorded as unknown rather than guessed).
>
> **The highest-value single fix: declare `permissions:` explicitly in every workflow.** It is
> mechanical, safe, and it is a latent bomb fleet-wide. **Second: publish `superinstance-mcp`
> 0.1.3** — that is the only thing that turns `conservation-action` green; no CI configuration
> can fix it.
>
> **AND A CORRECTION TO FIVE PR BODIES:** they blame "the organisation's" token scopes. **There
> is no organisation** — `users/SuperInstance` is `type: User` and `orgs/SuperInstance` 404s — so
> the mechanism is **per-repository**, and the fix belongs in each workflow's own `permissions:`
> block. The conclusion was right; the mechanism was wrong. See finding F-19.

> **AMENDED 2027-01-01T09:45Z — the quota returned and all four lanes were RE-DISPATCHED,**
> resuming from the artifacts on disk rather than from the briefs:
> `bg_5a6c5931` (the quintet, with the diagnoses root already pulled from the job logs),
> `bg_5beee768` (CI inception — verify the five open PRs, build the five missing ones),
> `bg_972d4d43` (the trio and the quartet — including the CONFLICTING plato-deploy-policy#2
> and the synesis#1 token-permissions failure), and `bg_88baed8b` (**relam-rs**, the Rust port,
> fresh from its brief). Each lane was told to push its branch FIRST, then write the PR body,
> then the report, then the tape cell — the push-early law (D-06), because a quota death has
> already taken one set of reports with it.
>

---

## C. CI inception — ten repos that have never been gated

Root's fleet-wide sweep (all 201 repos, 983 workflow runs) found ten repos with **no
`.github/workflows` directory at all** — the contents API 404s, so their code has never been gated
by anything. The lane got through five before it died.

| Repo | State | Next action |
|---|---|---|
| fleet-cell | IN FLIGHT, PR #1 open, green | land a report; note this is the tool that verifies the tape |
| verdict-bind | IN FLIGHT, PR #1 open, green | land a report |
| kv-tier | IN FLIGHT, PR #1 open | land a report |
| attempt-complete | IN FLIGHT, PR #2 open | land a report |
| consensus-watch | IN FLIGHT, PR #1 open | land a report |
| devils-seat | **not started** | needs a slot |
| jcs-rb | **not started** | needs a slot (Ruby) |
| receipt-rail | **not started** | needs a slot (Ruby) |
| fleet-tape | **not started** | needs a slot (Ruby) |
| qroom-client-ruby | **not started** | needs a slot (Ruby) |

> **AMENDED 2027-01-01T10:15Z — SECTION C IS DONE: TEN OF TEN GATED, ALL GREEN, NOTHING
> MERGED.** The resumed lane `bg_5beee768` closed it. All ten now carry a CI workflow and a green
> run: fleet-cell #1, verdict-bind #1, kv-tier #1, attempt-complete #2, consensus-watch #1,
> devils-seat #1, fleet-tape #1, receipt-rail #1, jcs-rb #1, qroom-client-ruby #1 — **all OPEN, all
> NOT MERGED**, verified independently by root after the lane reported (each PR's checks read
> `pass`). Report: `~/fleet-handoff/reports/ci-inception.md` (610 lines). Tape: ten cells at
> `lanes.ci-inception.<repo>`, 234 records, verified.
>
> **The lane caught the dead lane smuggling a semantic change into a CI PR.** The earlier
> revision of consensus-watch had added `rust-version = "1.75"` plus a v4→v3 lockfile rewrite
> — a crate change wearing a CI PR's clothes. The crate declares no `rust-version` on main, so
> the house rule applies (skip the msrv job and say so); the lane **reverted it**, and root
> confirmed the PR is now CI-only (`.github/workflows/ci.yml` is its sole file) and the Cargo.toml
> still declares no `rust-version`. It still measured the floor — **43/43 on rustc 1.75.0** — so
> declaring it is the owner's call, and the PR body says so.
>
> **Two more corrections it made to the dead lane's work.** devils-seat was not "not started" —
> PR #1 was already open and green, so the dead lane got through six, not five. And all five of
> the dead lane's PR bodies still carried the placeholder *"run ids and conclusions: recorded here
> once the runs finish"* — the runs had finished. The lane filled in the real run ids and
> conclusions.
>
> **A defect found by RUNNING the chain, not reading it:** a scratch `GEM_HOME` hides the
> runner's system gems, so the Ruby suites died on `cannot load such file -- minitest/autorun`
> before any assertion ran. minitest is now installed into the scratch home. That is the whole
> argument for running gates rather than reasoning about them.
>
> **Honest limits the lane recorded rather than papered over:** Ruby here is 3.2.3 (not 3.12.3 as
> the brief said — still satisfies `>= 3.0`); the box's `1.74.0` toolchain carries a cargo but no
> rustc, so the local 1.74 floors ran on 1.74.1 while CI installs the true 1.74.0; devils-seat's
> three on-box checks use absolute `/home/caseydigennaro` paths and skip loudly on a runner, so
> **CI proves only the committed-fixture half** of that suite — a pre-existing suite-design issue,
> untouched, and flagged for root.

---

## D. Ruby portfolio

| Gem | State |
|---|---|
| flux-asm 0.2.0 | DONE (live) |
| fleet-tape 0.1.1 | DONE (live) |
| receipt-rail 0.1.0 | DONE (live) |
| jcs-rb 0.1.0 | DONE (live) |
| flux-conformance 0.1.2 | DONE (live) |
| qroom-client 0.1.0 | DONE (live) — root-verified: registry sha == downloaded sha |

---

## E. crates.io publishing

- 31 crates live. `PROVEN` — see `evidence/2027-01-01/crates-published.txt`.
- A **stale retry loop** is running: `~/groksetup/tools/crates-publish-retry.sh`, started 2026-12-31
  20:11Z, still alive after ~3h. It is waiting out a crates.io 429 on `axis-echogram` (next slot
  2027-01-01T02:30:39Z). It publishes from `~/groksetup/qroom` (a **different clone** than
  `~/qroom-build`) — check that the tree it publishes from is the tree we want published.
- **Action:** confirm the loop's target list and whether it should keep running.

> **AMENDED 2027-01-01T11:40Z — a second, *controlled* publisher now exists:**
> `~/crates-family/publish-crates.py`. It implements the rate law as written (rolling ~600s
> window; prewarm dry-run at B−45s; fire at B+0..1; a 429 re-fires at the next **stated** B, never
> sooner; a 400 counts as an event but stops the run for a human; never concurrent publishes) and
> adds two things the ad-hoc loop lacked: it **waits for registry dependencies to become
> visible** before firing, and it **reads the crate back from the crates.io API** after every
> publish — `cargo publish` exiting 0 is not proof the crate is live. It is now publishing the
> five `relam-*` crates.
>
> **Two fail-open traps found while doing it, both worth keeping:** (1) the crates.io
> `/api/v1/categories` endpoint **paginates** — the default page is 10 of 58, so a slug lookup on
> page one reports `mathematics` and `science` as ABSENT; an invalid category slug is a
> publish-time 400. All 58 slugs are now captured in `evidence/2027-01-01/cratesio-categories.json`.
> (2) `GET /api/v1/me` returns **403 "this action can only be performed on the crates.io website"**
> for a *perfectly valid* token — it is a web-only endpoint, so it cannot be used to validate a
> publish credential at all, and its error reads exactly like a revoked token. The only honest
> test of that credential is the publish itself.
>
> **AMENDED 2027-01-01T11:58Z — THE STALE LOOP WAS DEAD, AND IT WAS CARRYING 26 CRATES.**
> The loop died silently (no process, no further log lines, `axis-echogram` still unpublished),
> so root enumerated what it had been carrying: **`~/groksetup` holds 59 staged crates — 27
> already live, 29 staged and never published, 3 workspace roots.** Root gated the 29:
> `cargo publish --dry-run` → 27 pass (the 2 failures are `publish = false` **by design**),
> `cargo test` → **27/27 green**, all 27 ship license files + README + tests, **26 are
> zero-dependency**. The one exception (`plato-jepa-dual`, with `serde`/`serde_json`/`uuid`
> **and a 700-line uncommitted rewrite**) was **excluded** and is a follow-up for a human.
>
> **24 of those crates had no GitHub repo at all** — their `repository` field pointed at a 404,
> and no tag would exist for docs.rs. Their 27 published siblings each have their own repo, so
> the family pattern is one-crate-one-repo; root built the missing 24 rather than publishing
> crates that point at dead links. The prep script verifies each one by **repo id + remote sha
> == local sha**.
>
> **The publish run is in flight**: one crate per ~610s, receipts in
> `evidence/2027-01-01/family-publish/`, log at `~/fleet-handoff/reports/family-publish.log`.
> Live so far: `axis-echogram` 0.1.0, `relam-numeric` 0.1.0, `relam-entropy` 0.1.0.
> Record: `09-family-publish.md`.
>
> **AMENDED 2027-01-01T19:00Z — THE PUBLISH SWEEP IS COMPLETE: 32 CRATES LIVE.** The family run
> finished at 16:43:49Z and **all 26 family crates are published at 0.1.0**, every one verified by
> a crates.io API read-back, plus the five `relam-*` crates and **`flux-trace` 0.1.0** (published
> 18:53:44Z from the `feat/flux-trace` branch, with the crate's PR still open — the tag points at
> the PR head, and that is recorded rather than glossed). **Total published and
> registry-verified this session: 32.** Receipt:
> `evidence/2027-01-01/crates-published-session.txt`.
>
> **Root spot-checked the ARTIFACTS, not the summaries** (the F-13 lesson): `axis-sheet`,
> `call-card` and `nmea-hdm` each ship **two license files, a README, the source and 9 files**
> with `license = "MIT OR Apache-2.0"` in the normalized Cargo.toml, and `flux-trace` ships
> `LICENSE-MIT`, `LICENSE-APACHE`, `README.md`, `CHANGELOG.md`, `src/` and `tests/`.
>
> **The crates.io rate window is now free** — the last publish was 16:43:49Z. `flux-exec-sheaf`
> is being built now and publishes next.
>
> **AMENDED 2027-01-01T19:03Z — NONE OF THE 32 HAD DOCUMENTATION, AND NOW ALL OF THEM DO.**
> `cargo publish` (>= 1.66) **no longer creates or pushes the git tag**, and docs.rs builds
> documentation from the **tag `v<version>` in the crate's repository** — so every crate
> published this session was permanently undocumented, and nothing in the publish output said so.
> Root found it by checking the repositories rather than the registry: `matching-refs/tags/`
> returned `[]` for flux-geometry, relam-rs, axis-sheet, nmea-hdm and call-card, while
> **fleet-cell carried five tags** — proving the registry never adds one. `~/crates-family/
> tag-published-crates.sh` pushed **28 tags** (26 family crates + one each for relam-rs and
> flux-geometry, the latter covering their five and one crates), and **28 of 28 landed with
> zero failures**. The tags point at **exactly the published commits** — relam-rs `v0.1.0` →
> `966445c1…`, flux-geometry `v0.1.0` → `59125811…`, axis-sheet `v0.1.0` → `44592fd…` — and that
> is exact by construction, because `cargo publish` refuses to publish from a dirty tree, so the
> published bytes ARE the HEAD commit.
> **Now: 32 of 32 crates serve a live docs.rs page** (receipt:
> `evidence/2027-01-01/docsrs-receipt.txt`). **This is not new to the session** —
> `quilt-pincher`, `attempt-complete` and `lau-sheaf-cohomology` carry no tags either, so their
> docs are missing for the same reason; the sweep over the older crates is **QUEUED** (the
> published commit must be established by matching the crate's packaged file list against the
> commit's tree, skipping any non-unique match). See finding F-21.
>
> **AMENDED 2027-01-01T19:06Z — THE SWEEP LIST IS MEASURED AND READY: 31 OF 76.** Root
> swept every published fleet crate: **76 in scope, 45 have the tag, 31 do not.** The list, with
> each crate's published version, its repository and the tags that repository does have, is in
> `evidence/2027-01-01/tag-census.txt`. **The shapes differ and the fix differs with them:**
> some repos tag every release **except the last** (box-state, consensus-watch, csfl-sync,
> gguf-mmap, exoj); **one uses a different convention** (determinism-cert: `rust-v0.1.0`…);
> **one repo publishes six crates from one tree** (qroom) and another publishes two
> (erised-exocortex); and **one is entangled with an open question** (si-conservation-enforcer,
> whose provenance is unresolved — Q-08 — so its published commit cannot be assumed). For
> the older crates the published commit must be **reconstructed by matching the published
> tarball's file list against each candidate commit's tree**, and **any non-unique match must be
> skipped, not guessed**. **QUEUED for a lane** — it needs clones of ~25 repositories, which is
> the wrong thing for root to do inline while four lanes are running.>
> **AMENDED 2027-01-01T11:56Z — THE THREE WORKSPACE ROOTS ARE A CLEAN NEGATIVE RESULT.**
> `dianoia` (4 crates) and `qroom` (6 crates) are **already published** — 0.3.1 and 0.1.0 — and
> `si-chromium` (4 crates) is **deliberately private** (`publish = false` in
> `[workspace.package]`, inherited by every member). Nothing to publish from any of them.
> Two details kept: the local `dianoia` tree is at **0.3.0 while crates.io serves 0.3.1**, and
> `~/groksetup` is **not a git repository** — it is a snapshot, not a source of truth. And this
> **settles the D-07 worry in fact**: the stale loop was aimed at `~/groksetup/qroom`, and those
> crates are already live at 0.1.0 — the crate it was actually carrying was `axis-echogram`.

---

## F. npm family — blocked on Casey, but the tool is ready

- **BLOCKED** on the npm E403 (2FA disabled + a granular token that cannot bypass it).
- **READY:** `~/npm-family/publish-npm.py` pre-flights all six staged packages and prints the
  registry state, the version, and the tarball inventory. `--dry-run` publishes nothing.
- Six packages: `@superinstance/erised-exocortex` 0.1.0, `@superinstance/exoj` 0.1.3,
  `@superinstance/jev-garden` 0.1.0, and three unscoped name reservations at 0.0.1.
- **Next action (Casey):** fix the 2FA. Then one command: `python3 ~/npm-family/publish-npm.py`.

> **AMENDED 2027-01-01T12:18Z — THE PUBLISHED npm PACKAGES WERE BROKEN, AND THE FIX IS STAGED.**
> The staged six are **all sound** (every `main` present, LICENSE present, README present, and
> the three stubs now ship a LICENSE). But the **published** fleet was not: a sweep of **144
> published fleet packages** found **SEVEN whose `main` (or `bin`) does not exist inside its own
> tarball** — `superinstance-mcp@0.1.2`, `@superinstance/equipment-consensus-engine@1.0.1`,
> `@superinstance/equipment-swarm-coordinator@1.0.1`, `@superinstance/polyvocoder@0.1.2`,
> `@superinstance/cocapn-vessel@0.1.3`, `@superinstance/quilt-canon-cli@0.1.1`,
> `@superinstance/starter-shell@0.1.3`. Root spot-checked four of them by downloading the
> registry tarballs: **the declared `main` is missing in every one**. Separately, **90 of the 144
> ship no LICENSE**.
>
> **THE CAUSE IS THE SAME IN EVERY CASE: THE BUILD NEVER RAN BEFORE PACKING.** The `files`
> array was always right; the `prepack` hook was missing and `.gitignore` excludes the build
> output, so a clean clone packs an empty output directory. The package publishes happily and
> is then **unusable by anyone who installs it**.
>
> **THE FIX IS STAGED AND GUARDED.** `SuperInstance/superinstance-mcp` **PR #3 OPEN, NOT
> merged**, branch `fix/guard-tarball-ships-bin`, head `7eaab37a`, **CI run `53136439784` =
> success**. It adds `test/publish.test.mjs`, which packs from a **pristine copy** (no `dist/`,
> no `.git`) and asserts every `bin`/`main` target, the LICENSE and the README actually ship,
> and `node --check`s the shipped bin — **plus the same guard before `npm publish`**. Root
> confirmed the guard **has teeth**: with `prepack` removed it fails (tests 4, pass 1, fail 3).
> The fix is **already on `main` as 0.1.3** from an earlier merged PR — it was simply never
> published, which is why `latest` is still broken.
>
> **SO THE ONE COMMAND THAT TURNS `conservation-action` GREEN IS THE 2FA, THEN
> `npm publish` AT 0.1.3.** Risk of publishing 0.1.3 is low: 114 downloads/month, the only
> fleet consumer is the `conservation-action` action itself, and npm publishes no dependents
> graph — so the **public dependents count is UNKNOWN, not zero**.
>
> **A NEAR-MISS WORTH RECORDING:** a lane's commit message contained backticks inside a
> double-quoted shell string, and the shell **executed the text between them** — `npm publish`.
> It was stopped by **E403 (2FA required)**, not by a control. Root re-read the registry
> independently: versions are still 0.1.0 / 0.1.1 / 0.1.2 and `latest` is still **0.1.2** —
> **nothing was published.** The fix for the process is structural: stage the message in a file
> and use `git commit -F`. See finding F-18.

---

## G. The Geometric Turn — designed, not built

- **DESIGNED.** `~/fleet-handoff/designs/geometric-turn-plan.md` (1,089 lines) plus
  `geometric-turn-review.md`, the review that supersedes it.

> **AMENDED 2027-01-01T12:10Z — THE M4 DESIGN LANE REWROTE THE PLAN, AND IT IS NOW BUILD-READY.**
> An off-slot `mcode exec --model minimax/MiniMax-M4` lane (Casey's standing instruction: M4 for
> planning and the tough parts) produced a **new 1,085-line plan** at
> `~/fleet-handoff/designs/geometric-turn-plan.md` (81,823 bytes); the previous lane's version is
> preserved at `/tmp/geometric-turn-plan.prior-lane.md`. Tape cell `lanes.geometric-turn-plan`.
>
> **What the plan settles:** one repo `SuperInstance/flux-geometry` with **six crates** (five
> publishable, one gated), publish order `flux-trace` → `flux-exec-sheaf` → `flux-holonomy` →
> `flux-obstruction` → `flux-mutate` at 610s windows, `flux-ring` gated. All zero-dep, MSRV 1.75,
> categories drawn from the verified 58-slug list. It answers the review's four redesigns point by
> point, and it **rejects three of the documents' own framings**: "zero drift" is rejected (the
> φ-lattice gets an integer ULP drift audit instead), "cocycle" is rejected (obstruction becomes
> a 1-minimal violated-invariant cut), and n-gram KL is replaced by behavioural restriction maps.
>
> **THE FINDING THAT DECIDES THE ARCHITECTURE:** the Rust and Python FLUX VMs **disagree on what
> a byte means** — they differ on 0x00/0x01/0x08 and on where HALT lives. So the crates consume
> **semantic classes, never opcode bytes**, and a trace carries a dialect tag. That is why
> `flux-trace` goes first: **if its record shape is wrong, the other four are wrong.**
>
> **The biggest decorative risk it names, worth keeping:** `R_conservation` — **nothing in this
> fleet implements γ+η=C** (the only "conservation" crate enforces halt-within-cycle-limit and
> its own manifest says "Does not inspect the text"), so without a per-program manifest `H_coh`
> is a rescaled `R_halt`. The `nondegenerate` test is the cheap kill.
>
> **0 crates are publishable tonight** — none is written yet, and all five are buildable
> zero-GPU. **The Rust verifier goes first** (zero gates, produces the five falsification
> numbers, and decides the bridge's shape); the bridge interface is fixed now as a **64-byte
> integer record in a file** (no PyO3, no ring buffer) so it needs no rework later. A lane is
> building the first crate now: `flux-trace`.
>
> **AMENDED 2027-01-01T12:35Z — `flux-trace` IS BUILT, AND ROOT WROTE THE REPORT THE LANE DID NOT.**
> `SuperInstance/flux-geometry` created; **PR #1 OPEN, NOT merged**, branch `feat/flux-trace`,
> head `59125811`, **CI run `53137704919`** — `lint`, `msrv`, `test` and `zero-dep-law` all
> **success**. **Zero runtime dependencies**, **33 tests** across five files, categories
> `compilers` / `data-structures` / `development-tools` all valid against the captured 58-slug
> list. The **class map is generated from both upstream ISA files, not written from memory**, and
> the source carries the **blob sha256 of each upstream file** it was generated from (flux-core
> Rust, 40 opcodes, `b59a0a32…`; flux-runtime System B, 256 slots — 247 defined, 9 explicitly
> reserved, `c262d4d0…`) — that receipt is the staleness trigger. `ClassStatus::Unmapped` with
> **counted warnings** means no byte can silently become `Other`, and a dialect mismatch is
> **rejected**, not reinterpreted.
>
> **THE LANE FINISHED WITHOUT WRITING ITS REPORT**, so root wrote it from the artifacts:
> `~/fleet-handoff/reports/flux-geometry.md`. **The limit worth knowing: no test parses a REAL
> captured trace** — the FluxTracer tests feed a hand-written JSON fixture that mirrors the
> tracer's schema. The schema is right (it was written against the tracer's source), but a
> first real capture from a live FLUX runtime is the next piece of work and may find field
> mismatches the fixture cannot. `flux-trace` is still **FREE** on crates.io — root owns the
> window, and publishing it is what unblocks `flux-exec-sheaf`.
- Proposed: repo `SuperInstance/flux-geometry`, five zero-dep crates
  (`flux-trace` → `flux-exec-sheaf` → `flux-holonomy` → `flux-obstruction` → `flux-mutate`),
  published at ~610-second spacing.
- **Two blocking facts the plan surfaced, both Casey-gated:**
  - **There are no MiniCPM weights on Thor.** Only llama.cpp *conversion* code and a chat
    template. The plan substitutes Dory2.0-4B-NVFP4 + Qwen3-0.6B-BF16.
  - **torch / trl / unsloth / transformers / peft are all absent.** The review's Steps 2 and 3
    cannot start without an install lane and Casey's word.
- **Step 1 (pure Rust, zero GPU) is the buildable slice.**

---

## H. `relam-rs` — a Rust port of `SuperInstance/relam`

- **QUEUED.** Brief at `/tmp/lane-relam-rs.md`, 14 KB, written and ready.
- The hard part is spelled out in the brief: the estimators can match numpy to ~1e-15 or
  bit-exactly, but **the KS trajectory cannot be bit-exact, because the system is chaotic** — the
  gate has to be statistical, with the trajectory labelled "same algorithm, different rounding".
- **DISPATCHED** 2027-01-01T09:45Z as `bg_88baed8b`.
- Proposed crates: `relam-entropy`, `relam-transfer`, `relam-ks`, `relam-capacity`,

  `relam-control`; repo `SuperInstance/relam-rs`. All names verified FREE on crates.io.

> **AMENDED 2027-01-01T11:35Z — SHIPPED. The port is built, gated, and being published.**
> The lane `bg_88baed8b` finished: repo `SuperInstance/relam-rs` created, **PR #1 open (NOT
> merged)**, branch `feat/relam-rs-port` at `966445c`, **CI run `53132220484` = success**
> (fmt, clippy, tests, msrv 1.74, parity — including the ignored headline tests). Five crates,
> **33 tests, zero runtime dependencies**, only within-family edges. Root verified every one of
> those claims independently (repo API, PR API, Actions API, local clone, crates.io API) — none
> of it was taken on the lane's word.
>
> **Two results are reproduced and one is not, and the one that is not is the interesting one.**
> The dTE ladder reproduces in all four regimes (every value inside the Python's own 12-seed
> band) and the L=8π capacity reproduces to six decimals (1.736878 vs 1.736878410802493). The
> **L=16π capacity does NOT reproduce** — Rust 1.021900 vs published 0.045030 — but **the Python
> original does not reproduce it either** on this box (0.3527 at the same commit and seed), and 4
> of 6 published regimes move on re-run. The estimator is proven exact on the oracle's own field
> (2.4e-15); the *orbit* is what differs, because a chaotic system turns any bit-level
> difference into a different trajectory. The port pins that divergence in its own test so it
> cannot rot silently. `relam-control` was deliberately **not** ported (`forecast.py` is the
> least-validated layer) — the name is still free.
>
> **Now publishing, under the rate law, one crate at a time.**
> `relam-numeric` 0.1.0 is **live and registry-verified**. The rest are queued at ~610s spacing,
> order fixed by the dependency graph (`relam-ks` carries dev-dependencies on `relam-capacity`
> and `relam-transfer`, so it must go last). The publisher is
> `~/crates-family/publish-crates.py` — the crates.io sibling of `~/npm-family/publish-npm.py` —
> and it verifies every publish **against the registry API**, not against the publish command's
> exit code. Receipts: `evidence/2027-01-01/relam-publish/`.
>
> **Record: `08-relam-rs.md`** — the root document, with the full parity table and three
> tooling findings this stretch produced.
>
> **AMENDED 2027-01-01T11:59Z — PUBLISH STATUS.** `relam-numeric` 0.1.0 and `relam-entropy`
> 0.1.0 are **live and registry-verified** (the uploaded tarball's normalized `Cargo.toml`
> carries `license = "MIT"` and `[dependencies.relam-numeric] version = "0.1.0"`).
> `relam-transfer`, `relam-capacity` and `relam-ks` are queued behind the family run, in the
> order the dependency graph forces: **`relam-ks` carries dev-dependencies on `relam-capacity`
> and `relam-transfer`, so it must be published last.** The publisher skips a crate that is
> already live without consuming a window slot, so a resumed run is safe.

---

## H-bis. REPERTORY — the swarm runtime

| Item | State | Next action |
|---|---|---|
| the architecture guide | DESIGNED | versioned at `fleet-kb/designs/`; the claim map is `07-repertory.md` |
| **the claim map** | QUEUED | brief at `/tmp/lane-repertory.md`; **"Phase 0 (done)" is FALSE** — no `repertory` repo, no `superinstance-thor/` tree |
| the L2 bridge (`scene-thermo` + `seam-ledger`) | QUEUED | the one slice not blocked on a model server; both crate names verified FREE |
| `heat`, `yoke`, `a2a` family, `quthe`, `si-renyi` | GAPS | five named components with no repo; `heat` has only a placeholder crate |
| the crates.io name `repertory` | COLLIDED | TAKEN by an unrelated crate (0.0.0); `repertory-rs` is free |

> **AMENDED 2027-01-01T10:40Z — Casey supplied the REPERTORY guide** ("for when another lane
> opens"). Root verified its claims against the fleet BEFORE writing the brief: 17 of the named
> repos exist, **five named components do not exist at all** (`heat`, `yoke`, `a2a`, `quthe`,
> `si-renyi`), **the `repertory` crates.io name is taken** by an unrelated crate, **every
> endpoint the guide names is down** (8001/8730/9000 all answer 000), **vLLM and torch are not
> installed**, and the guide's **"Phase 0 (done)" is not true** — there is no `repertory` repo
> and no `superinstance-thor/` tree. The brief is built on that map rather than on the guide's
> own claims. It will dispatch into the first free slot.
>
> **AMENDED 2027-01-01T11:37Z — DISPATCHED as `bg_d05be475`** into the slot the relam-rs lane
> freed. The brief asks for two deliverables: **the corrected claim map** (every load-bearing
> claim in the guide mapped to PROVEN/MEASURED/REPORTED/INFERRED/SPECULATIVE/CONTRADICTED/STALE
> with a locator, where Phase 0 actually is, the corrected phase plan, the decisions needed
> before code, and the negative space) and **the L2 bridge** — `scene-thermo` (exploration T ×
> load T × residency heat, the three temperatures independently settable and logged) and
> `seam-ledger` (Hodge decomposition per scene: gradient / curl / harmonic, with two judges on
> the same key surfacing as *disagreement, not corruption*, and the harmonic energy of a whisper
> leak reproduced by a fixture). Both crate names verified FREE. The lane is told explicitly:
> **do not merge, do not publish to crates.io** (root owns the rate law — a concurrent publish
> would break it), do not install torch/vLLM/rustup, and label anything unverified as unverified.
>
> **AMENDED 2027-01-01T12:02Z — THE LANE RAN, AND IT CORRECTED THREE OF ROOT'S OWN CLAIMS.**
> `SuperInstance/repertory-bridge` created; **PR #1 OPEN, NOT merged**, branch `feat/l2-bridge`,
> head `f9e22149`, **CI run `53134202900` = success** (fmt, clippy, tests, msrv 1.74, oracle).
> **19 integration + 2 doc tests**, and all three of the guide's acceptance tests are **asserting**
> tests, not smoke: (a) the three temperatures are independently settable and logged, and a refused
> temperature is **neither applied nor logged**; (b) the harmonic energy of a whisper leak is
> reproduced by a fixture — gradient 3.5029749261639505, curl 0.7144345083117604, harmonic
> 0.5303300858899106, **bit-exact against an independent oracle**, leak localised to cell
> **[1][2]**, imbalance 0.75; (c) two judges on one key surface as **\`Disagreement\` with
> \`is_corruption() == false\`**, both readings kept.
>
> **THREE OF ROOT'S CLAIMS WERE WRONG, AND ROOT RE-VERIFIED THE CORRECTIONS INDEPENDENTLY:**
> the **a2a family exists** (\`a2a-r-protocol\`, id 1206710508 — root had said it did not);
> **\`conservation-law-v2\` exists** as a repo (id 1254516684) **and** as crate 0.1.0 — it is the
> glossary's "valve", which root had listed as "no such repo"; and the "quthe" cells live in
> **\`qthe\` 2.0.0** — the guide's own L1 line spells it "qthe", so "quthe" was a transcription
> slip whose 404 reads like proof of absence. Also: \`si-renyi-entropy\` 0.1.0 exists, and
> **\`lau-sheaf-cohomology\` 0.1.1's published artifact depends on \`serde\` + \`serde_json\`**
> (confirmed against the crates.io per-version dependencies endpoint), so the zero-dep law
> forbids it.
>
> **THE REUSE DECISION CAME WITH A MEASUREMENT:** the published \`entropy-conservation-rs\` 0.1.0
> reports harmonic energy **4.242640687119285** for a *perfectly balanced* transfer where 0 is
> required, and its harmonic mass does not localise to the leaking seam — so the Hodge split was
> **reimplemented** rather than reused, and the reuse decision is recorded with its evidence.
>
> **Phase 0 does not exist at all** — not unpushed, not renamed, not written: no
> \`SuperInstance/repertory\` repo, no \`superinstance-thor/\` tree, and none of the eight L1
> module filenames anywhere on the box, across an owner census of 5,742 repositories. The
> corrected claim map is at \`~/fleet-handoff/reports/repertory-claim-map.md\` (55 claims, each
> labelled with a locator) and the build report at \`~/fleet-handoff/reports/repertory-bridge.md\`.
> **Neither crate is published** — root owns the crates.io rate law and the window is busy.

---

## I. Sites

| Site | State |
|---|---|
| `superinstance.ai` | DONE — live, remote == local byte-verified, 31 crates + 2 pypi + 5 gems listed |
| `qroom-zoo` (Pages) | DONE — live, 61 files byte-verified against receipts |

---

## J. Casey-gated — nothing here can be done by an agent

| Item | What is needed |
|---|---|
| npm publish | fix 2FA / a token that can bypass it; then one command |
| `.dev` apex/www DNS flip | wrangler OAuth lacks DNS rights; the token in `/etc/environment` is invalid |
| P2 apply | the packet at `~/fleet-handoff/reports/p2-decision-packet.md`; needs "SET A, go" |
| GPU-hours | a word on GPU time — gates Geometric Turn Steps 2 and 3 |
| video cutscene | a window word |
| pixel review of the qroom page | the in-app browser is dead on this box; the page needs Casey's eyes |
| qoder | logged in and credential-fresh, but inference returns 403 with a pricing URL — a plan/entitlement gate |
| MiniCPM weights | absent; either download them or accept the substitute |
| hardware | the arduino-router socket is not on this box; `arduino-reset` is not installed |

---

## K. Housekeeping

- `~/session-2027-01-01-task-orchestration-optimization/` — **DISCARDED.** Built from a misreading of
  a historical task list as if it were this session's work. Its *verification report certifies two
  scripts that do not exist* and its sample config is invalid JSON. Kept only as evidence of the
  failure mode; the audit is in `03-findings.md` and the salvageable content is in
  `casting-call/docs/M3_1_FLASH_CAPABILITIES.md`.
- ~200 unread background-task records accumulate in the runtime. They are mostly historical
  failures and are not a work queue; treat `task_query` as the queue, not the transcript.

---

*Maintained as an append-with-notes document. Each row gets an AMENDED note rather than being
silently rewritten.*