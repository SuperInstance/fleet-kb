# generated 2027-01-01T21:21:21Z -- capture header added by scripts/fix-receipt-headers.py; the capture below is untouched
# Tag restoration: a differential receipt
#
# generated 2027-01-01T21:20:00Z by scripts/tag-restoration-proof.py
# BEFORE: evidence/2027-01-01/tag-census.txt (19:05:45Z) -- the crates the
#         census found with NO tag in their repository.
# AFTER:  the remote, read now over the git protocol (git ls-remote).
# The delta between the two is the receipt. A claim that '34 tags were
# pushed' is an account; this is the measurement.

## Per crate-version

| crate | version | repository | BEFORE (census) | AFTER (remote tag) | sha |
|---|---|---|---|---|---|
| attempt-complete | 0.1.0 | SuperInstance/attempt-complete | no tag | TAGGED v0.1.0 | fc1f6f12 |
| box-state | 0.3.0 | SuperInstance/box-state | no tag | TAGGED v0.3.0 | 12778ec1 |
| consensus-watch | 0.3.0 | SuperInstance/consensus-watch | no tag | TAGGED v0.3.0 | bf837c81 |
| csfl-sync | 0.3.1 | SuperInstance/csfl-sync | no tag | TAGGED v0.3.1 | a55bff29 |
| determinism-cert | 0.2.0 | SuperInstance/determinism-cert | no tag | TAGGED v0.2.0 | cd8884eb |
| devils-seat | 0.1.0 | SuperInstance/devils-seat | no tag | TAGGED v0.1.0 | 7ef40c1f |
| e-process | 0.1.4 | SuperInstance/e-process | no tag | TAGGED v0.1.4 | 22806e24 |
| erised-exocortex | 0.1.0 | SuperInstance/erised-exocortex | no tag | TAGGED v0.1.0 | fa4bdce3 |
| erised-seq | 0.1.0 | SuperInstance/erised-exocortex | no tag | TAGGED v0.1.0 | fa4bdce3 |
| eval-seal | 0.1.0 | SuperInstance/eval-seal | no tag | TAGGED v0.1.0 | 711b8bd1 |
| exoj | 0.2.0 | SuperInstance/exoj | no tag | TAGGED v0.2.0 | f979b1a0 |
| gguf-mmap | 0.3.1 | SuperInstance/gguf-mmap | no tag | TAGGED v0.3.1 | 79a74659 |
| jcs-float | 0.1.0 | SuperInstance/jcs-float | no tag | TAGGED v0.1.0 | 1e5cc82c |
| jev-garden | 0.1.0 | SuperInstance/jev-garden | no tag | TAGGED v0.1.0 | 36b70008 |
| kat-coverage | 0.1.0 | SuperInstance/kat-coverage | no tag | TAGGED v0.1.0 | 4ca28017 |
| kv-tier | 0.1.0 | SuperInstance/kv-tier | no tag | TAGGED v0.1.0 | a92f4ddb |
| lau-sheaf-cohomology | 0.1.1 | SuperInstance/lau-sheaf-cohomology | no tag | TAGGED v0.1.1 | c9c00975 |
| lau-sheaf-spectrum | 0.1.0 | SuperInstance/lau-sheaf-spectrum | no tag | TAGGED v0.1.0 | 5712d9a3 |
| prereg | 0.1.2 | SuperInstance/prereg | no tag | TAGGED v0.1.2 | 068b60b0 |
| qroom-core | 0.1.0 | SuperInstance/qroom | no tag | TAGGED v0.1.0 | b9b0c102 |
| qroom-forge | 0.1.0 | SuperInstance/qroom | no tag | TAGGED v0.1.0 | b9b0c102 |
| qroom-hal | 0.1.0 | SuperInstance/qroom | no tag | TAGGED v0.1.0 | b9b0c102 |
| qroom-mcp | 0.1.0 | SuperInstance/qroom | no tag | TAGGED v0.1.0 | b9b0c102 |
| qroom-net | 0.1.0 | SuperInstance/qroom | no tag | TAGGED v0.1.0 | b9b0c102 |
| qroomd | 0.1.0 | SuperInstance/qroom | no tag | TAGGED v0.1.0 | b9b0c102 |
| sheaf-cohomology | 0.4.1 | SuperInstance/sheaf-cohomology | no tag | TAGGED v0.4.1 | 958e2d8c |
| si-conservation-enforcer | 0.2.0 | SuperInstance/conservation-enforcer-rs | no tag | TAGGED v0.2.0 | d608da9e |
| spasim-gpu | 0.1.1 | SuperInstance/spasim-gpu | no tag | TAGGED v0.1.1 | 26bd6d01 |
| traj-divergence | 0.1.0 | SuperInstance/traj-divergence | no tag | UNKNOWN (ls-remote failed: remote: Repository not found.
fatal: rep) |  |
| verdict-bind | 0.1.0 | SuperInstance/verdict-bind | no tag | TAGGED v0.1.0 | 21219af0 |
| write-witness | 0.1.0 | SuperInstance/write-witness | no tag | TAGGED v0.1.0 | f7e5345e |

## The delta

- crates the census found WITHOUT a tag: **31**
- of those, now carrying the tag on the remote: **30**
- still without the tag: **0**
- unknown (the remote could not be read): **1**

## What this does and does not establish

- ESTABLISHED: for every row marked TAGGED, the tag v<version> exists on
  the remote NOW and the sha is recorded. Combined with the BEFORE census,
  that is the restoration, measured rather than asserted.
- NOT ESTABLISHED: what each tag points at. The proof that a tag points at
  the published bytes lives in scripts/restore-tags.py and the comparison it
  performs (per-file git blob hashes plus Cargo.toml.orig). This receipt
  answers a different question: is the tag THERE.
