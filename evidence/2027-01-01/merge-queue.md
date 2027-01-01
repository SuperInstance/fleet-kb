# generated 2027-01-01T21:21:21Z -- capture header added by scripts/fix-receipt-headers.py; the capture below is untouched
# The fleet merge queue
#
# generated 2027-01-01T21:19:55Z by scripts/merge-queue.py
# source: GitHub GraphQL -- a cheap scan of every repository, then one
# targeted query per repository that has open pull requests (58 + 297 queries)
# every open pull request in the SuperInstance account, with its verdict
# and its next action. Merging is still deferred to a larger-model pass.

## Totals

| measure | count |
|---|---|
| open pull requests | 365 |
| READY | 286 |
| BLOCKED | 57 |
| CONFLICT | 12 |
| BEHIND | 0 |
| EMPTY | 0 |
| NO-CI | 0 |
| DRAFT | 9 |
| UNKNOWN | 1 |

| kind | count |
|---|---|
| chore | 27 |
| ci | 263 |
| dependabot | 28 |
| docs | 5 |
| other | 30 |
| substantive | 12 |

## The queue

| verdict | repo | PR | kind | files | CI | head | title | next action |
|---|---|---|---|---|---|---|---|---|
| READY | Equipment-Consensus-Engine | #1 | substantive | 11 | PASS | dae39cc6 | fix: build before packing, and guard that the tarball ships  | merge candidate -- queued for the larger-model merge pass |
| READY | Equipment-Swarm-Coordinator | #1 | substantive | 14 | PASS | 2b3d4edd | fix: build before packing, and guard that the tarball ships  | merge candidate -- queued for the larger-model merge pass |
| READY | flux-geometry | #1 | substantive | 21 | PASS | 59125811 | feat(flux-trace): dialect-tagged step-record format and opco | merge candidate -- queued for the larger-model merge pass |
| READY | flux-geometry | #2 | substantive | 26 | PASS | f754e081 | feat(flux-exec-sheaf): cellular sheaf on a FLUX execution gr | merge candidate -- queued for the larger-model merge pass |
| READY | lucineer-flagship | #2 | substantive | 4 | PASS | 1e28c611 | fix: point "main" at a file that exists, and guard that the  | merge candidate -- queued for the larger-model merge pass |
| READY | polyvocoder-bindings | #1 | substantive | 7 | PASS | ae2ea632 | fix: build before packing, and guard that the tarball ships  | merge candidate -- queued for the larger-model merge pass |
| READY | residency-heat | #1 | substantive | 23 | PASS | bc5baf77 | feat: residency-heat — the residency heat extracted into a z | merge candidate -- queued for the larger-model merge pass |
| READY | starter-shell | #1 | substantive | 7 | PASS | 54aae888 | fix: ship the file "main" points at, and guard that the tarb | merge candidate -- queued for the larger-model merge pass |
| READY | AI-Writings | #98 | other | ? | PASS | 44988d0d | LIBRARY: file the whole record into one structured, readable | merge candidate -- queued for the larger-model merge pass |
| READY | AI-Writings | #136 | ci | 5 | PASS | 1ad8bcc1 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | CognitiveEngine | #101 | dependabot | 2 | PASS | e483bf20 | chore(deps-dev): bump @typescript-eslint/parser from 8.77.0  | merge candidate -- queued for the larger-model merge pass |
| READY | JetsonClaw1-vessel | #4 | ci | 3 | PASS | baecea0a | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | PersonalLog | #136 | dependabot | 2 | PASS | 1f1fa524 | chore(deps-dev): bump @testing-library/user-event from 14.6. | merge candidate -- queued for the larger-model merge pass |
| READY | PersonalLog | #137 | dependabot | 2 | PASS | 372fbc1b | chore(deps): bump js-yaml from 4.3.3 to 5.6.2 | merge candidate -- queued for the larger-model merge pass |
| READY | PersonalLog | #138 | dependabot | 2 | PASS | b60052b1 | chore(deps-dev): bump fake-indexeddb from 6.2.5 to 6.2.9 | merge candidate -- queued for the larger-model merge pass |
| READY | PersonalLog | #139 | dependabot | 2 | PASS | 05be1b43 | chore(deps-dev): bump eslint from 10.15.0 to 10.17.0 | merge candidate -- queued for the larger-model merge pass |
| READY | PersonalLog | #140 | dependabot | 2 | PASS | 7174b3ab | chore(deps-dev): bump @vitest/ui from 4.1.10 to 5.1.2 | merge candidate -- queued for the larger-model merge pass |
| READY | PersonalLog | #141 | dependabot | 2 | PASS | 69fe4f9f | chore(deps): bump react-dom from 19.3.0 to 19.3.1 | merge candidate -- queued for the larger-model merge pass |
| READY | PersonalLog | #143 | dependabot | 2 | PASS | 08a8bbac | chore(deps-dev): bump @playwright/test from 1.63.0 to 1.66.1 | merge candidate -- queued for the larger-model merge pass |
| READY | SmartCRDT | #106 | dependabot | 3 | PASS | 7fd2ca85 | build(deps-dev): Bump ioredis from 5.11.1 to 6.2.0 | merge candidate -- queued for the larger-model merge pass |
| READY | SmartCRDT | #107 | dependabot | 3 | PASS | 56de6627 | build(deps-dev): Bump redis from 4.7.1 to 6.4.0 | merge candidate -- queued for the larger-model merge pass |
| READY | SmartCRDT | #109 | dependabot | 3 | PASS | e680c72b | build(deps-dev): Bump systeminformation from 5.33.39 to 6.4. | merge candidate -- queued for the larger-model merge pass |
| READY | SmartCRDT | #110 | dependabot | 3 | PASS | a0915639 | build(deps-dev): Bump express and @types/express | merge candidate -- queued for the larger-model merge pass |
| READY | SmartCRDT | #111 | dependabot | 5 | PASS | 3e0352b4 | deps(deps): Bump chalk from 5.6.2 to 6.0.1 | merge candidate -- queued for the larger-model merge pass |
| READY | act-replay | #1 | ci | 2 | PASS | 3df46cd3 | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | adoption-gate | #2 | ci | 1 | PASS | a0e2b1d9 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | ant-colony | #2 | ci | 1 | PASS | 4fb3bede | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | attempt-complete | #2 | ci | 3 | PASS | f6b9c635 | ci: gate attempt-complete — fmt, clippy -D warnings, suite,  | merge candidate -- queued for the larger-model merge pass |
| READY | attempt-complete | #4 | ci | 1 | PASS | d2e58850 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | audio-render-cert | #1 | ci | 1 | PASS | d506d4f2 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | axis-echogram | #1 | ci | 2 | PASS | 670d62b3 | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | axis-sheet | #1 | ci | 2 | PASS | 91ce6cf1 | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | bare-lattice | #1 | ci | 1 | PASS | d03c1e37 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | bitplane-ternary | #2 | ci | 1 | PASS | 810a26d1 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | box-state | #1 | ci | 1 | PASS | 134d09a6 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | budget-meter | #1 | ci | 1 | PASS | decc4e49 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | bvh-canon | #1 | ci | 1 | PASS | 637b5a84 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | call-card | #1 | ci | 3 | PASS | ac907aa1 | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | camel-3d | #2 | ci | 1 | PASS | 2f32a437 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | camel-cam-core | #1 | ci | 1 | PASS | 94c18ab9 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | camel-codec | #1 | ci | 1 | PASS | db91bac4 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | camel-exact | #1 | ci | 1 | PASS | e192629b | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | camel-guard | #1 | ci | 1 | PASS | 484e5394 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | canon-paper | #2 | chore | 1 | PASS | 29d8afc6 | chore: add the MIT LICENSE file the package.json declares | merge candidate -- queued for the larger-model merge pass |
| READY | canon-recs | #2 | chore | 1 | PASS | 730a1704 | chore: add the MIT LICENSE file the package.json declares | merge candidate -- queued for the larger-model merge pass |
| READY | canon-suite | #2 | chore | 1 | PASS | 266af193 | chore: add the MIT LICENSE file the package.json declares | merge candidate -- queued for the larger-model merge pass |
| READY | casting-call | #3 | ci | 2 | PASS | c1b753c5 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | cell-doctrine | #1 | chore | 1 | PASS | 4b42d7f9 | chore: add the MIT LICENSE file the package.json declares | merge candidate -- queued for the larger-model merge pass |
| READY | cell-shift | #1 | ci | 5 | PASS | 93a28054 | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | cert-telemetry | #1 | ci | 1 | PASS | a1bf95ea | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | certain-memory-cert | #1 | ci | 1 | PASS | c12103a4 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | certisum | #1 | ci | 1 | PASS | c0247823 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | claim-kind | #1 | ci | 2 | PASS | 29f582c8 | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | claim-sufficiency-cert | #1 | ci | 1 | PASS | 743b324d | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | clipspan | #1 | ci | 1 | PASS | f6db2379 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | compress-rle-rs | #2 | ci | 1 | PASS | 9a137e5d | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | consensus-watch | #1 | ci | 1 | PASS | b7f957f7 | ci: gate consensus-watch — fmt, clippy -D warnings, suite, d | merge candidate -- queued for the larger-model merge pass |
| READY | consensus-watch | #2 | ci | 1 | PASS | 939b0377 | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | constraint-gate | #1 | ci | 1 | PASS | 5e79244d | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | constraint-theory-py | #13 | ci | 1 | PASS | 40f33489 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | continued-fractions | #1 | ci | 1 | PASS | 14a4099b | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | continuity-cert | #1 | ci | 1 | PASS | c0e7bee1 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | csfl-sync | #1 | ci | 1 | PASS | fc622e19 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | cyclotomic-exact | #1 | ci | 1 | PASS | ab675d0c | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | decision-battery | #2 | ci | 1 | PASS | 86196952 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | determinism-cert | #1 | ci | 1 | PASS | fd8031ca | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | devils-seat | #1 | ci | 1 | PASS | ac8b58d0 | ci: gate devils-seat — fmt, clippy -D warnings, suite, MSRV  | merge candidate -- queued for the larger-model merge pass |
| READY | devils-seat | #2 | ci | 1 | PASS | a96f06d9 | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | dianoia | #2 | ci | 1 | PASS | adc95df8 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | disagree-keep | #1 | ci | 2 | PASS | f17ea2b1 | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | drift-harness | #1 | ci | 1 | PASS | c44501d9 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | dual-surprise | #1 | ci | 2 | PASS | 2f4bb60e | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | dyadic-exact | #1 | ci | 1 | PASS | c9111f01 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | e-process | #2 | ci | 2 | PASS | 22806e24 | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | eisenstein | #5 | ci | 2 | PASS | 9d565560 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | erasure-class-cert | #1 | ci | 1 | PASS | 7240b8fa | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | ergodic-transport-rs | #2 | ci | 1 | PASS | 16913a05 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | error-demand | #1 | ci | 4 | PASS | 7cb70409 | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | exact-units | #1 | ci | 1 | PASS | 3d5f6f2e | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | exoj | #7 | ci | 3 | PASS | 3ac41536 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | fabric-mcp-core | #1 | ci | 1 | PASS | d205f920 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | federated-tinyml-npm | #1 | chore | 1 | PASS | 9895bd89 | chore: add the MIT LICENSE file the package.json declares | merge candidate -- queued for the larger-model merge pass |
| READY | fiat-shamir-binding-lint | #1 | ci | 1 | PASS | 885083e9 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | first-life | #1 | ci | 1 | PASS | 5fb27d45 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | fleet-cell | #1 | ci | 2 | PASS | 81e499d5 | ci: gate fleet-cell — fmt, clippy -D warnings, suite, MSRV 1 | merge candidate -- queued for the larger-model merge pass |
| READY | fleet-cell | #2 | ci | 2 | PASS | 47f0fbd8 | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | fleet-tape | #1 | ci | 1 | PASS | b75254f8 | ci: gate fleet-tape — build, install, test from the installe | merge candidate -- queued for the larger-model merge pass |
| READY | float-rounding-cert | #1 | ci | 1 | PASS | cd3bb6a6 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | flux-asm-ruby | #3 | ci | 1 | PASS | 199d2ca8 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | flux-conformance | #8 | ci | 1 | PASS | 31d9ff60 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | flux-diff | #3 | ci | 2 | PASS | f4fd3b1a | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | flux-grammar | #3 | ci | 2 | PASS | 8f1bc3d3 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | flux-linker | #3 | ci | 2 | PASS | db6f7e18 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | flux-metrics | #3 | ci | 2 | PASS | 6665463e | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | flux-perception | #5 | ci | 1 | PASS | 0438e235 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | folding-claim-a | #1 | ci | 1 | PASS | c9e702f3 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | forget-cert | #1 | ci | 1 | PASS | f16dad67 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | gcode-diff | #2 | ci | 1 | PASS | 4e853e11 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | gguf-mmap | #1 | ci | 1 | PASS | 4a3e32c6 | ci: pin the Rust toolchain to 1.101.0 so the fmt gate stops  | merge candidate -- queued for the larger-model merge pass |
| READY | gguf-mmap | #2 | ci | 1 | PASS | 79a74659 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | git-agent | #12 | ci | 1 | PASS | 564dae26 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | gsa-void | #1 | ci | 2 | PASS | c01e0b08 | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | gsv-group | #1 | ci | 4 | PASS | f248db90 | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | guardc | #8 | ci | 1 | PASS | 85477c8e | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | heading-kind | #1 | ci | 2 | PASS | aa23ee4a | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | hermes-invariant-audit | #1 | ci | 1 | PASS | 4359c365 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | honest-core | #3 | ci | 1 | PASS | 1257b468 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | honesty-oracle | #1 | ci | 1 | PASS | ea136efb | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | hybrid-lab | #1 | ci | 43 | PASS | d0b5fb8a | ci: grant the token scopes this workflow needs | merge candidate -- queued for the larger-model merge pass |
| READY | integer-island-cert | #1 | ci | 1 | PASS | d3211816 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | interval-core | #1 | ci | 1 | PASS | b45b92a7 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | inverse-pull | #1 | ci | 1 | PASS | 38a0eb44 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | jcs-rb | #1 | ci | 3 | PASS | 8295d6cd | ci: gate jcs-rb — build, install, test from the installed co | merge candidate -- queued for the larger-model merge pass |
| READY | jev-diffusion | #1 | chore | 1 | PASS | 70dc9982 | chore: add the Apache-2.0 LICENSE file the package.json decl | merge candidate -- queued for the larger-model merge pass |
| READY | jev-gan-cli | #1 | chore | 1 | PASS | 2abb6004 | chore: add the Apache-2.0 LICENSE file the package.json decl | merge candidate -- queued for the larger-model merge pass |
| READY | jev-garden | #6 | ci | 3 | PASS | 5a1198a5 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | jev-receipts | #1 | chore | 1 | PASS | 5891c6d2 | chore: add the MIT LICENSE file the package.json declares | merge candidate -- queued for the larger-model merge pass |
| READY | key-lines | #1 | ci | 3 | PASS | b532e406 | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | kv-tier | #1 | ci | 2 | PASS | 7b7b09a5 | ci: gate kv-tier — fmt, clippy -D warnings, suite, MSRV 1.74 | merge candidate -- queued for the larger-model merge pass |
| READY | lau-affordance | #2 | ci | 1 | PASS | 003ce64a | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | lau-algebraic-topology | #3 | ci | 1 | PASS | ac2ec729 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | lau-chaos-theory | #3 | ci | 1 | PASS | 7a278e17 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | lau-information-theory | #3 | ci | 1 | PASS | da2a387a | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | lau-lie-algebra | #2 | ci | 1 | PASS | c807246d | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | lau-network-science | #3 | ci | 1 | PASS | 0fb58548 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | lau-optimal-transport-agents | #2 | ci | 1 | PASS | 4a4b3bb4 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | lau-penrose-growth | #3 | ci | 1 | PASS | a1388aac | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | lau-plato-tutor | #3 | ci | 1 | PASS | c60772b4 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | lau-port | #2 | ci | 1 | PASS | b2b91861 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | lau-port-v2 | #2 | ci | 1 | PASS | 07b9f666 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | lau-probability-theory | #2 | ci | 1 | PASS | 5820c45a | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | lau-room-acoustics | #2 | ci | 1 | PASS | 721d434e | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | lau-sheaf-cohomology | #2 | ci | 1 | PASS | f8dccd8c | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | lau-sheaf-spectrum | #3 | ci | 1 | PASS | 6bd160ea | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | lau-shell-kernel | #2 | ci | 1 | PASS | ad9ea019 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | lau-shell-lifecycle | #2 | ci | 1 | PASS | a44e5d7b | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | lau-signal-processing | #3 | ci | 1 | PASS | 0e583d4b | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | lau-spectral-graph-agent | #2 | ci | 1 | PASS | 04482013 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | lau-supergeometry | #2 | ci | 1 | PASS | d83fb198 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | lau-symplectic-topology | #3 | ci | 1 | PASS | c10896a1 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | lau-tick-runtime | #2 | ci | 1 | PASS | 79ceea12 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | lau-tropical-geometry | #2 | ci | 1 | PASS | 1e372d72 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | lau-vibe-field | #2 | ci | 1 | PASS | 1b4ac346 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | layout-receipt | #1 | ci | 4 | PASS | b3310b87 | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | lean-trust-scan | #1 | ci | 1 | PASS | 46860e6b | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | madlibs-gan | #1 | chore | 1 | PASS | 325a4686 | chore: add the Apache-2.0 LICENSE file the package.json decl | merge candidate -- queued for the larger-model merge pass |
| READY | makerlog-ai | #2 | ci | 1 | PASS | 9b671a65 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | manski-bounds | #4 | ci | 1 | PASS | 087d09b7 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | mean-refuse | #1 | ci | 2 | PASS | 77377836 | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | megatheorem-receipt | #1 | ci | 1 | PASS | 7eabecb6 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | memory-lattice | #1 | ci | 1 | PASS | 1214b452 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | missing-heartbeat | #1 | ci | 1 | PASS | 42d72b40 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | monge-rs | #2 | ci | 1 | PASS | 3dd217e1 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | motion-planning | #2 | ci | 1 | PASS | 86b2ec72 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | motion-replay-cert | #1 | ci | 1 | PASS | ead8898e | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | mpc-certified | #1 | ci | 1 | PASS | b551e8e7 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | mudra-bridge-core | #1 | chore | 1 | PASS | 1e012024 | chore: add the MIT LICENSE file the package.json declares | merge candidate -- queued for the larger-model merge pass |
| READY | mx-block-exact | #1 | ci | 1 | PASS | 59fbd93c | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | nmea-hdm | #1 | ci | 2 | PASS | 1ffe0a04 | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | nmea-journal | #2 | ci | 1 | PASS | 3cda0315 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | nmea-rot | #1 | ci | 2 | PASS | a22cd30f | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | nmea-rsa | #1 | ci | 2 | PASS | 611a595b | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | nmea-vbw | #1 | ci | 3 | PASS | dec1ed6c | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | ns-lean-bridge | #2 | ci | 1 | PASS | 6c813439 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | opcode-canon | #2 | chore | 1 | PASS | 5a032aab | chore: add the MIT LICENSE file the package.json declares | merge candidate -- queued for the larger-model merge pass |
| READY | origami-deviation-cert | #1 | ci | 1 | PASS | f8105b41 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | p3109-format-cert | #1 | ci | 1 | PASS | df7d1609 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | partial-identification-lp | #3 | ci | 1 | PASS | cd395287 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | pass-scope | #1 | ci | 3 | PASS | e888a045 | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | peanut-gallery | #1 | chore | 1 | PASS | 41dae378 | chore: add the Apache-2.0 LICENSE file the package.json decl | merge candidate -- queued for the larger-model merge pass |
| READY | plato-afterlife | #4 | ci | 1 | PASS | ffc639cb | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-cli | #2 | ci | 1 | PASS | fc0c201f | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-client-js | #2 | ci | 1 | PASS | 5d0a8815 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-constraints | #3 | ci | 1 | PASS | 68c027db | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-construct | #3 | ci | 1 | PASS | 3d03d92a | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-contract | #2 | ci | 1 | PASS | a5e7b3ff | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-core | #2 | ci | 2 | PASS | a60caaab | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-core-rs | #4 | ci | 1 | PASS | ef3ed799 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-correlator | #2 | ci | 1 | PASS | 5c0d8a05 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-dcs | #2 | ci | 1 | PASS | c130d999 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-deadband | #2 | ci | 1 | PASS | 239fb4c6 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-deploy-policy | #2 | ci | 2 | PASS | e0591ca9 | ci: match every branch name in the push trigger | merge candidate -- queued for the larger-model merge pass |
| READY | plato-deploy-policy | #4 | ci | 1 | PASS | a864cc7b | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-dynamic-locks | #2 | ci | 1 | PASS | ff88db23 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-e2e-pipeline | #2 | ci | 1 | PASS | 5d415423 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-e2e-pipeline-v2 | #2 | ci | 1 | PASS | 2565c94e | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-flux-opcodes | #2 | ci | 1 | PASS | 094e35f3 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-forge-daemon | #3 | ci | 2 | PASS | fcd2c7e9 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-forge-pipeline | #2 | ci | 1 | PASS | 4bddb263 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-hdc-bridge | #3 | ci | 1 | PASS | 98b3f317 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-hooks | #3 | ci | 1 | PASS | b1040f8f | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-query-parser | #5 | ci | 1 | PASS | 03669c7c | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-room-core | #1 | ci | 1 | PASS | 0ac665e3 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-room-search | #5 | ci | 1 | PASS | 88964c1f | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-semantic-sim | #3 | ci | 2 | PASS | 41a39a33 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-temporal-validity | #3 | ci | 1 | PASS | f49bbbe6 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-tile-batch | #3 | ci | 1 | PASS | d42d7cac | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-tile-encoder | #3 | ci | 1 | PASS | 6f4e2b0c | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-tile-priority | #3 | ci | 1 | PASS | 7aa05ebb | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-tile-scorer | #3 | ci | 1 | PASS | d52349cd | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-training-casino | #5 | ci | 1 | PASS | d6f11140 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-trust-beacon | #3 | ci | 1 | PASS | 694c1673 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | plato-tutor | #2 | ci | 1 | PASS | 68577546 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | policy-chain | #1 | ci | 1 | PASS | bf4dfcef | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | pose-band-cert | #1 | ci | 1 | PASS | c7aeeaea | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | proof-statement-cert | #1 | ci | 1 | PASS | 852aba02 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | proof-verification-receipt | #1 | ci | 1 | PASS | 1cd1088a | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | qroom | #15 | docs | 2 | PASS | 8db7292f | docs(lan): the LAN tier on Thor, and the unit fix it needed | merge candidate -- queued for the larger-model merge pass |
| READY | qroom-bridge | #1 | other | 16 | PASS | f93fb3ec | qroom-bridge: zero-dependency MessagePack-RPC client with a  | merge candidate -- queued for the larger-model merge pass |
| READY | qroom-client-ruby | #1 | ci | 1 | PASS | db85571c | ci: gate qroom-client-ruby — build, install, test from the i | merge candidate -- queued for the larger-model merge pass |
| READY | quilt | #61 | ci | 1 | PASS | 4f0414da | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | quilt-jetson | #22 | ci | 2 | PASS | dd488c97 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | quilt-k3s | #16 | dependabot | 1 | PASS | 901646a5 | build(deps): bump actions/checkout from 4 to 7 in the github | merge candidate -- queued for the larger-model merge pass |
| READY | quilt-mhs | #4 | ci | 1 | PASS | ed0a6f0c | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | quilt-pincher | #43 | dependabot | 4 | PASS | ac2e35ae | build(deps-dev): adopt TypeScript 7.1.2 via the npm:typescri | merge candidate -- queued for the larger-model merge pass |
| READY | quilt-pincher | #44 | ci | 1 | PASS | 389fff7d | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | quilt-vm-rust | #2 | ci | 1 | PASS | a8c3225e | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | quilt-vm-wasm | #3 | ci | 1 | PASS | 90f34d6e | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | quorum-cert | #1 | ci | 1 | PASS | c4245674 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | rational-rotations | #4 | ci | 1 | PASS | 18a2d138 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | receipt-explorer | #1 | ci | 1 | PASS | 68d64d4b | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | receipt-ledger | #1 | ci | 1 | PASS | 8d2d2dc8 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | receipt-rail | #1 | ci | 1 | PASS | 8329241f | ci: gate receipt-rail — build, install, test from the instal | merge candidate -- queued for the larger-model merge pass |
| READY | recognition-cert | #1 | ci | 1 | PASS | 11d58589 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | relam-rs | #1 | other | 48 | PASS | 966445c1 | relam-rs: a zero-dependency Rust port of SuperInstance/relam | merge candidate -- queued for the larger-model merge pass |
| READY | relay-receipt | #2 | ci | 1 | PASS | 3c67abef | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | renormalization-group | #2 | ci | 1 | PASS | 4bece6c1 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | repertoire | #1 | other | 76 | PASS | 651af633 | REPERTOIRE L1: the deterministic core of the eight L1 module | merge candidate -- queued for the larger-model merge pass |
| READY | repertoire-bridge | #1 | other | 32 | PASS | f9e22149 | REPERTORY L2 constitutive bridge: scene-thermo and seam-ledg | merge candidate -- queued for the larger-model merge pass |
| READY | root-lattices | #4 | ci | 1 | PASS | 43f80af6 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | scale-sense | #1 | ci | 4 | PASS | 04277b0d | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | scitt-lineage-receipt | #1 | ci | 1 | PASS | 0dd49463 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | scp-handoff | #1 | ci | 1 | PASS | ed2744e3 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | session-miner | #2 | ci | 1 | PASS | 4f5378b5 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | si-chromium | #1 | ci | 1 | PASS | 9d39ba1e | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | snap-receipt | #1 | ci | 5 | PASS | ef88aa83 | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | snapkit-rs | #2 | ci | 1 | PASS | feb0c04c | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | sonar-vision | #3 | ci | 1 | PASS | dcb773b9 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | spectral-fingerprint | #2 | ci | 1 | PASS | 25215b03 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | spectro-core | #2 | ci | 1 | PASS | af4c18d7 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | speed-kind | #1 | ci | 2 | PASS | 0f477fca | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | speedplan-cert | #1 | ci | 1 | PASS | 9b47554e | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | spreadsheet-engine | #3 | ci | 1 | PASS | c937cd97 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | strategy-ecology | #2 | ci | 1 | PASS | b3a9c4f2 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | substrate-attest | #1 | chore | 1 | PASS | c538b711 | chore: add the MIT LICENSE file the package.json declares | merge candidate -- queued for the larger-model merge pass |
| READY | substrate-bundle | #1 | chore | 1 | PASS | 41dd390d | chore: add the MIT LICENSE file the package.json declares | merge candidate -- queued for the larger-model merge pass |
| READY | substrate-canary-pin | #1 | chore | 1 | PASS | cf67c5ea | chore: add the MIT LICENSE file the package.json declares | merge candidate -- queued for the larger-model merge pass |
| READY | substrate-contest | #1 | chore | 1 | PASS | a6a1ea65 | chore: add the MIT LICENSE file the package.json declares | merge candidate -- queued for the larger-model merge pass |
| READY | substrate-delegate | #1 | chore | 1 | PASS | 2362cc7f | chore: add the MIT LICENSE file the package.json declares | merge candidate -- queued for the larger-model merge pass |
| READY | substrate-membership | #2 | chore | 1 | PASS | 6f1ba85b | chore: add the MIT LICENSE file the package.json declares | merge candidate -- queued for the larger-model merge pass |
| READY | substrate-merger | #1 | chore | 1 | PASS | 9f4860b3 | chore: add the MIT LICENSE file the package.json declares | merge candidate -- queued for the larger-model merge pass |
| READY | substrate-revoke | #2 | chore | 1 | PASS | 48a8ad10 | chore: add the MIT LICENSE file the package.json declares | merge candidate -- queued for the larger-model merge pass |
| READY | substrate-traverse | #1 | chore | 1 | PASS | 306a7df6 | chore: add the MIT LICENSE file the package.json declares | merge candidate -- queued for the larger-model merge pass |
| READY | substrate-withdraw | #1 | chore | 1 | PASS | 58bb4557 | chore: add the MIT LICENSE file the package.json declares | merge candidate -- queued for the larger-model merge pass |
| READY | substrate-witness-log | #1 | chore | 1 | PASS | 83424b8a | chore: add the MIT LICENSE file the package.json declares | merge candidate -- queued for the larger-model merge pass |
| READY | superinstance-mcp | #3 | other | 4 | PASS | 7eaab37a | test: guard that the published tarball ships the file the bi | merge candidate -- queued for the larger-model merge pass |
| READY | symplectic-fleet | #3 | ci | 1 | PASS | ee198c17 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | synesis | #1 | ci | 65 | PASS | 9401289e | ci: grant the token scopes this workflow needs | merge candidate -- queued for the larger-model merge pass |
| READY | tapscript-resonance | #1 | ci | 1 | PASS | 7fcb5959 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | ternary-agent | #2 | ci | 1 | PASS | b0f52905 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | ternary-dockyard | #2 | ci | 1 | PASS | a72d81a9 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | ternary-engine-q32 | #1 | ci | 1 | PASS | 2f194caa | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | ternary-fence | #2 | ci | 1 | PASS | c4af9157 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | ternary-grammar | #2 | ci | 1 | PASS | adae90b0 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | ternary-semaphore | #2 | ci | 1 | PASS | 8f94fc1f | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | ternary-spreadsheet | #3 | ci | 1 | PASS | b68f22da | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | ternary-tidelight | #4 | ci | 1 | PASS | b8018096 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | three-forms-of-evidence | #2 | chore | 1 | PASS | b90e445c | chore: add the MIT LICENSE file the package.json declares | merge candidate -- queued for the larger-model merge pass |
| READY | three-forms-of-forgetting | #1 | chore | 1 | PASS | 3915e6f8 | chore: add the MIT LICENSE file the package.json declares | merge candidate -- queued for the larger-model merge pass |
| READY | tminus-refine | #1 | ci | 4 | PASS | 3e742833 | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | topo-sonata | #2 | ci | 1 | PASS | e221afcf | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | training-order-cert | #1 | ci | 1 | PASS | f4294e10 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | triplet-miner-rs | #2 | ci | 1 | PASS | 3338950a | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | udg-verifier | #1 | ci | 1 | PASS | 4ea81938 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | uv-cache-guardian | #2 | ci | 1 | PASS | dc2c34c6 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | verdict-bind | #1 | ci | 1 | PASS | 2aa73e22 | ci: gate verdict-bind — fmt, clippy -D warnings, suite, MSRV | merge candidate -- queued for the larger-model merge pass |
| READY | verdict-bind | #2 | ci | 1 | PASS | d840a20a | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | verdict-log | #1 | ci | 1 | PASS | 7b6bab1e | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | view-axes | #1 | ci | 2 | PASS | 288aec89 | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | wasserstein-agents | #3 | ci | 1 | PASS | d117beba | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | webgpu-profiler | #166 | ci | 2 | PASS | 14e501ec | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | weight-audit-kit | #1 | ci | 1 | PASS | 64b9ecde | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | weight-journal | #1 | ci | 1 | PASS | 5c8fe91d | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | west-african-math-rs | #2 | ci | 1 | PASS | daf95390 | ci: declare workflow token permissions explicitly | merge candidate -- queued for the larger-model merge pass |
| READY | wire-letter | #1 | ci | 2 | PASS | 28ce2be1 | ci: add the house gate | merge candidate -- queued for the larger-model merge pass |
| READY | witness-is-prediction | #1 | chore | 1 | PASS | 7450b245 | chore: add the MIT LICENSE file the package.json declares | merge candidate -- queued for the larger-model merge pass |
| BLOCKED | SuperInstance-papers | #22 | substantive | 3 | FAIL | 0ee1712d | fix: pin typescript to the range ts-jest supports | a required check is failing; fix it before merging |
| BLOCKED | quilt | #60 | substantive | 2 | PASS | 871a4e4d | fix(api): {{caller.row}} template substitution works as docu | a required check is failing; fix it before merging |
| BLOCKED | quilt-canon-cli | #8 | substantive | 6 | FAIL | 703ac835 | fix: ship the file "main" points at, and guard that the tarb | a required check is failing; fix it before merging |
| BLOCKED | DMLogn8n | #1 | ci | 5 | FAIL | 77361279 | ci: grant the token scopes this workflow needs | a required check is failing; fix it before merging |
| BLOCKED | DMLogn8n | #2 | ci | 5 | FAIL | dda1232f | ci: declare workflow token permissions explicitly | a required check is failing; fix it before merging |
| BLOCKED | DMLogn8n | #3 | ci | 4 | FAIL | 62e6be47 | ci: repair the workflows that could not run | a required check is failing; fix it before merging |
| BLOCKED | JetsonClaw1-vessel | #1 | other | 11 | FAIL | c5c6d8da | cocapn-cli: clamp progress, keep output to one line, drop un | a required check is failing; fix it before merging |
| BLOCKED | JetsonClaw1-vessel | #2 | other | 8 | FAIL | 1cffa8d0 | flux-ast 0.2.0: queries see inside delegation, honest descri | a required check is failing; fix it before merging |
| BLOCKED | OpenConstruct | #5 | ci | 1 | FAIL | b1c5d7bb | ci: grant the token scopes this workflow needs | a required check is failing; fix it before merging |
| BLOCKED | OpenConstruct | #6 | ci | 1 | FAIL | 5c833edf | ci: declare workflow token permissions explicitly | a required check is failing; fix it before merging |
| BLOCKED | PersonalLog | #142 | dependabot | 2 | FAIL | f74db6b1 | chore(deps-dev): bump typescript from 5.9.3 to 7.1.2 | a required check is failing; fix it before merging |
| BLOCKED | SmartCRDT | #104 | dependabot | 3 | FAIL | 2e75d51b | build(deps-dev): Bump the eslint group across 1 directory wi | a required check is failing; fix it before merging |
| BLOCKED | SmartCRDT | #108 | dependabot | 3 | FAIL | 225cb96f | deps(deps): Bump inquirer from 9.3.8 to 16.0.3 | a required check is failing; fix it before merging |
| BLOCKED | SuperInstance-papers | #20 | dependabot | 1 | FAIL | c7c6d925 | chore(deps): Bump the opentelemetry-dependencies group acros | a required check is failing; fix it before merging |
| BLOCKED | SuperInstance-papers | #21 | dependabot | 1 | FAIL | 08769f60 | chore(deps): Bump pdfkit from 0.20.2 to 0.21.0 | a required check is failing; fix it before merging |
| BLOCKED | SuperInstance-papers | #23 | ci | 1 | FAIL | ad86313d | ci: declare workflow token permissions explicitly | a required check is failing; fix it before merging |
| BLOCKED | Tripartite-LFM | #12 | ci | 2 | FAIL | 0f25d9f0 | ci: check the ledger against crates.io on every push | a required check is failing; fix it before merging |
| BLOCKED | casting-call | #1 | docs | 3 | FAIL | 1d549bf5 | docs: a cited audit of MINIMAX_M3_1_FLASH, and what it earns | a required check is failing; fix it before merging |
| BLOCKED | cocapn-plato | #4 | ci | 3 | FAIL | 3181f970 | ci: declare workflow token permissions explicitly | a required check is failing; fix it before merging |
| BLOCKED | conservation-action | #1 | ci | 1 | FAIL | 4e2097ea | ci: use an action reference that still exists | a required check is failing; fix it before merging |
| BLOCKED | flux-runtime | #32 | ci | 3 | FAIL | 131cf5a8 | ci: declare workflow token permissions explicitly | a required check is failing; fix it before merging |
| BLOCKED | hermes-construct | #4 | ci | 52 | FAIL | 7a92ca5d | ci: grant the token scopes this workflow needs | a required check is failing; fix it before merging |
| BLOCKED | hermes-construct | #5 | ci | 2 | FAIL | 8e06db3d | ci: declare workflow token permissions explicitly | a required check is failing; fix it before merging |
| BLOCKED | hybrid-lab | #2 | ci | 2 | FAIL | 7d4bbb43 | ci: declare workflow token permissions explicitly | a required check is failing; fix it before merging |
| BLOCKED | knowledge-vault-rs | #12 | dependabot | 1 | FAIL | b25f88c0 | build(deps): update notify requirement from 8.2 to 9.0 | a required check is failing; fix it before merging |
| BLOCKED | kv-tier | #2 | ci | 1 | FAIL | ddaf53c3 | ci: add the house gate | a required check is failing; fix it before merging |
| BLOCKED | lotka-beats | #1 | other | 14 | FAIL | 9bc7179d | Compute stability from eigenvalues | a required check is failing; fix it before merging |
| BLOCKED | lotka-beats | #2 | ci | 1 | FAIL | bd43fbe7 | ci: declare workflow token permissions explicitly | a required check is failing; fix it before merging |
| BLOCKED | model-registry-archive | #4 | dependabot | 1 | FAIL | 5a20093d | build(deps): bump the dependencies group across 1 directory  | a required check is failing; fix it before merging |
| BLOCKED | open-application | #1 | other | 30 | FAIL | 5e97a913 | guardian 0.3.0: per-crate sizes work; no silent skips | a required check is failing; fix it before merging |
| BLOCKED | open-application | #2 | ci | 19 | FAIL | 7dc2ac0e | ci: declare workflow token permissions explicitly | a required check is failing; fix it before merging |
| BLOCKED | open-vectors | #1 | other | 3000 | NO-CI | bbbee4c4 | Update license headers for 2027 | a required check is failing; fix it before merging |
| BLOCKED | open-vectors | #2 | ci | 5 | FAIL | 109ee3e7 | ci: declare workflow token permissions explicitly | a required check is failing; fix it before merging |
| BLOCKED | plato-dojo | #1 | ci | 1 | FAIL | a8b0ce9e | ci: match every branch name in the push trigger | a required check is failing; fix it before merging |
| BLOCKED | plato-dojo | #2 | ci | 1 | FAIL | 17993f4f | ci: declare workflow token permissions explicitly | a required check is failing; fix it before merging |
| BLOCKED | plato-engine-block-elixir | #1 | ci | 1 | FAIL | b73b4290 | ci: match every branch name in the push trigger | a required check is failing; fix it before merging |
| BLOCKED | plato-engine-block-elixir | #2 | ci | 1 | FAIL | 9e8e120f | ci: declare workflow token permissions explicitly | a required check is failing; fix it before merging |
| BLOCKED | plato-engine-block-zig | #1 | ci | 1 | FAIL | 31431a1a | ci: match every branch name in the push trigger | a required check is failing; fix it before merging |
| BLOCKED | plato-engine-block-zig | #2 | ci | 1 | FAIL | ee9a936e | ci: declare workflow token permissions explicitly | a required check is failing; fix it before merging |
| BLOCKED | polln | #84 | dependabot | 2 | FAIL | 1423ba39 | chore(deps): Bump the opentelemetry-dependencies group acros | a required check is failing; fix it before merging |
| BLOCKED | polln | #96 | ci | 1 | FAIL | 84f94a98 | ci: declare workflow token permissions explicitly | a required check is failing; fix it before merging |
| BLOCKED | quilt-cloudflare | #26 | dependabot | 2 | FAIL | 6261fff5 | deps: bump typescript from 6.0.3 to 7.1.2 in the major group | a required check is failing; fix it before merging |
| BLOCKED | quilt-core-os | #5 | ci | 5 | FAIL | d8ccda11 | ci: install snapcraft from the snap store, not apt | a required check is failing; fix it before merging |
| BLOCKED | quilt-jetson | #12 | other | 1 | FAIL | 9a7b5566 | NEGATIVE CONTROL (do not merge): guard must go red when the  | a required check is failing; fix it before merging |
| BLOCKED | quilt-jetson | #15 | dependabot | 2 | FAIL | 87cda60d | chore(deps): Bump axum from 0.7.9 to 0.8.9 | a required check is failing; fix it before merging |
| BLOCKED | quilt-jetson | #17 | dependabot | 2 | FAIL | 90c7bdfe | chore(deps): Bump thiserror from 1.0.69 to 2.0.21 | a required check is failing; fix it before merging |
| BLOCKED | quilt-jetson | #18 | other | 1 | FAIL | 862fd5a2 | chore(ci): Bump dtolnay/rust-toolchain from 1.89 to 1.120 | a required check is failing; fix it before merging |
| BLOCKED | quilt-k3s | #18 | ci | 1 | FAIL | 63e8740b | ci: build the chaos report message without string concatenat | a required check is failing; fix it before merging |
| BLOCKED | quilt-pincher | #40 | dependabot | 2 | FAIL | dc268343 | build(deps-dev): bump typescript from 5.9.3 to 7.1.2 | a required check is failing; fix it before merging |
| BLOCKED | quilt-rag | #45 | chore | 2 | FAIL | 6b532a7b | chore: bump typescript from 5.9.3 to 7.1.2 | a required check is failing; fix it before merging |
| BLOCKED | seqe-guard | #2 | ci | 1 | FAIL | 1c20636c | ci: declare workflow token permissions explicitly | a required check is failing; fix it before merging |
| BLOCKED | strategy-transfer | #1 | other | 8 | FAIL | 3d5ee2d1 | Compare like with like in the significance test (0.2.0) | a required check is failing; fix it before merging |
| BLOCKED | strategy-transfer | #2 | ci | 1 | FAIL | 1c3904d9 | ci: declare workflow token permissions explicitly | a required check is failing; fix it before merging |
| BLOCKED | sunset-ecosystem | #38 | ci | 2 | FAIL | 21230069 | ci: grant the token scopes this workflow needs | a required check is failing; fix it before merging |
| BLOCKED | sunset-ecosystem | #39 | ci | 3 | FAIL | bc305c03 | ci: declare workflow token permissions explicitly | a required check is failing; fix it before merging |
| BLOCKED | synesis | #2 | ci | 3 | FAIL | 8b5967c2 | ci: declare workflow token permissions explicitly | a required check is failing; fix it before merging |
| BLOCKED | vera | #7 | ci | 5 | FAIL | 0c7eeb5d | ci: add the house gate to a workspace that had no CI | a required check is failing; fix it before merging |
| CONFLICT | quilt-k3s | #14 | substantive | 4 | FAIL | 17b5109e | fix(ci): make chaos-ci.yml parse (GitHub rejected the whole  | resolve the conflict, then re-read the CI |
| CONFLICT | SuperInstance-papers | #19 | other | 16 | FAIL | 2d0ccb6b | Paper 61: The Three-Microsecond Doorbell (resident kernels a | resolve the conflict, then re-read the CI |
| CONFLICT | eisenstein | #4 | other | 4 | PASS | bd49df66 | eisenstein: ship both license files and declare the house me | resolve the conflict, then re-read the CI |
| CONFLICT | guardc | #5 | other | 4 | PASS | 6c04ac0a | The seal must bind the obligation, not the word "placeholder | resolve the conflict, then re-read the CI |
| CONFLICT | lau-signal-processing | #1 | other | 16 | PASS | d9ceb203 | Fix IIR and highpass design, FFT lengths, STFT, panics | resolve the conflict, then re-read the CI |
| CONFLICT | manski-bounds | #3 | other | 6 | PASS | 0dfe0fe4 | manski-bounds: ship both license files and declare the house | resolve the conflict, then re-read the CI |
| CONFLICT | partial-identification-lp | #2 | other | 6 | PASS | 9a5247cd | partial-identification-lp: ship both license files and decla | resolve the conflict, then re-read the CI |
| CONFLICT | plato-tutor | #1 | ci | 1 | PASS | 11d1924e | ci: match every branch name in the push trigger | resolve the conflict, then re-read the CI |
| CONFLICT | quilt-core-os | #1 | other | 13 | PASS | bafe627d | rename: quilt-core -> @superinstance/quilt-core | resolve the conflict, then re-read the CI |
| CONFLICT | quilt-swarm | #80 | dependabot | 2 | FAIL | 262ccd0e | build(deps-dev): bump typescript from 5.9.3 to 7.1.2 | resolve the conflict, then re-read the CI |
| CONFLICT | rational-rotations | #3 | other | 6 | PASS | 6e5affa3 | rational-rotations: ship both license files and declare the  | resolve the conflict, then re-read the CI |
| CONFLICT | root-lattices | #3 | other | 7 | PASS | e57a0479 | root-lattices: ship both license files and declare the house | resolve the conflict, then re-read the CI |
| DRAFT | ant-colony | #1 | docs | 10 | PASS | ac5faec5 | docs: explain the math, add figures and a proving-ground exa | finish the draft before it can be merged |
| DRAFT | constraint-governor | #1 | other | 38 | PASS | 9305bd01 | constraint-governor 0.3.0 + docs: explain the math, add figu | finish the draft before it can be merged |
| DRAFT | deadband-sync | #1 | other | 24 | PASS | 2a1f7dbb | deadband-sync 0.3.0 + docs: explain the math, add figures | finish the draft before it can be merged |
| DRAFT | decision-battery | #1 | docs | 10 | PASS | 7d423d60 | docs: explain the statistics, add figures and a proving-grou | finish the draft before it can be merged |
| DRAFT | e-process | #1 | other | 8 | PASS | 6bd88bfe | e-process 0.1.4 + docs: explain the math, add figures | finish the draft before it can be merged |
| DRAFT | fleet-handoff | #6 | other | 9 | PASS | 3a068d50 | docs-kit: the README and figure standard for every release | finish the draft before it can be merged |
| DRAFT | fold-bout | #1 | other | 2 | PASS | d4c61680 | Bout 1: deterministic fold (fold.py + DESIGN.md) | finish the draft before it can be merged |
| DRAFT | quilt | #59 | other | 2 | PASS | 5e1e0830 | core: cached answers follow what they read through routers a | finish the draft before it can be merged |
| DRAFT | seqe-guard | #1 | other | 21 | PASS | 7f187d39 | seqe-guard 0.1.3 + docs: explain the math, add figures | finish the draft before it can be merged |
| UNKNOWN | fleet-kb | #1 | docs | 136 | PASS | 310e18de | docs: the fleet knowledge base — an indexed, evidence-locate | GitHub has not computed the merge state yet; re-read later |

## The substantive pull requests

Everything else in the queue is chore, ci, docs or dependabot work.

| verdict | repo | PR | files | CI | title | next action |
|---|---|---|---|---|---|---|
| READY | Equipment-Consensus-Engine | #1 | 11 | PASS | fix: build before packing, and guard that the tarball sh | merge candidate -- queued for the larger-model merge pass |
| READY | Equipment-Swarm-Coordinator | #1 | 14 | PASS | fix: build before packing, and guard that the tarball sh | merge candidate -- queued for the larger-model merge pass |
| READY | flux-geometry | #1 | 21 | PASS | feat(flux-trace): dialect-tagged step-record format and  | merge candidate -- queued for the larger-model merge pass |
| READY | flux-geometry | #2 | 26 | PASS | feat(flux-exec-sheaf): cellular sheaf on a FLUX executio | merge candidate -- queued for the larger-model merge pass |
| READY | lucineer-flagship | #2 | 4 | PASS | fix: point "main" at a file that exists, and guard that  | merge candidate -- queued for the larger-model merge pass |
| READY | polyvocoder-bindings | #1 | 7 | PASS | fix: build before packing, and guard that the tarball sh | merge candidate -- queued for the larger-model merge pass |
| READY | residency-heat | #1 | 23 | PASS | feat: residency-heat — the residency heat extracted into | merge candidate -- queued for the larger-model merge pass |
| READY | starter-shell | #1 | 7 | PASS | fix: ship the file "main" points at, and guard that the  | merge candidate -- queued for the larger-model merge pass |
| BLOCKED | SuperInstance-papers | #22 | 3 | FAIL | fix: pin typescript to the range ts-jest supports | a required check is failing; fix it before merging |
| BLOCKED | quilt | #60 | 2 | PASS | fix(api): {{caller.row}} template substitution works as  | a required check is failing; fix it before merging |
| BLOCKED | quilt-canon-cli | #8 | 6 | FAIL | fix: ship the file "main" points at, and guard that the  | a required check is failing; fix it before merging |
| CONFLICT | quilt-k3s | #14 | 4 | FAIL | fix(ci): make chaos-ci.yml parse (GitHub rejected the wh | resolve the conflict, then re-read the CI |

## How to read this

- READY means: not a draft, GitHub says the merge is clean, and every check
  context on the head commit concluded success, skipped or neutral.
- GitHub's mergeStateStatus is the authoritative word, and its values are NOT
  all clean: BEHIND means the base moved ahead, DIRTY means the merge
  conflicts, BLOCKED and UNSTABLE mean a required check is failing.
- EMPTY means the branch is identical to its base. There is nothing to
  merge; those pull requests should be closed, not merged.
- Every row names a next action on purpose. A row that fixes nothing and
  names no action is paperwork.

## What this does and does not establish

- ESTABLISHED: the count, the verdict and the next action for each of the
  365 open pull requests, read from GitHub at 2027-01-01T21:19:55Z.
- NOT ESTABLISHED: that a READY pull request is CORRECT. Readiness is a
  measurement of greenness and mergeability, not of correctness. The
  content still has to be read, and the merge itself is still deferred.
- NOT ESTABLISHED: anything about pull requests closed or merged before
  this query ran.
