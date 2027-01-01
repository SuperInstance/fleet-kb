# generated 2027-01-01T22:05:38Z -- capture header added by scripts/fix-receipt-headers.py; the capture below is untouched
# Tag identity: a tag names a VERSION, not a CRATE

# generated 2027-01-01T22:10:00Z by root, from scripts/verify-tag-identity.py and
# scripts/find-pin-by-crate-name.py
#
# ## The finding
#
# A git tag `v<version>` identifies a VERSION. It does not identify a CRATE.
# When one repository publishes two crate names at the same version, only one
# of them can own that tag name. The other crate's `v<version>` tag therefore
# points at a tree belonging to a different crate -- a different manifest name,
# a different source tree.
#
# The fleet has EIGHT repositories that publish more than one crate name:
# conservation-enforcer-rs (2), erised-exocortex (2), exoj (2), flux-geometry (2),
# perspect (3), qroom (6), quilt-mhs (2), relam-rs (5).
#
# ## The census
#
| verdict | count |
|---|---|
| MATCH | 118 |
| NAME-MISMATCH | 4 |
| MISSING | 8 |
| VERSION-MISMATCH | 1 |
| UNREADABLE | 1 |
| **total crate-versions read** | **132** |

The per-row receipt is `tag-identity-audit.tsv`.

## The four collisions, each with a proven valid pin

For each mismatched crate-version, `find-pin-by-crate-name.py` enumerated every
commit in the repository (including unmerged pull-request heads), kept those
whose manifest declares THAT crate name at THAT version, and proved each against
the published crates.io archive: PROOF-A (the commit's Cargo.toml is
byte-identical to the archive's Cargo.toml.orig) plus every published source file
matching byte for byte at one directory prefix.

| crate | version | repository | the tag currently names | proven valid pin | proof |
|---|---|---|---|---|---|
| `conservation-enforcer-rs` | 0.1.0 | `conservation-enforcer-rs` | `si-conservation-enforcer` 0.1.0 | `f2716b00f4d4` | 2/2 published source files matched byte for byte; PROOF-A holds |
| `flux-exec-sheaf` | 0.1.0 | `flux-geometry` | `flux-trace` 0.1.0 | `f754e0812545` | 21/21 published source files matched byte for byte; PROOF-A holds |
| `perspect-runtime` | 0.1.0 | `perspect` | `perspect-lab` 0.1.0 | `de7947d15c9f` | 17/17 published source files matched byte for byte; PROOF-A holds |
| `perspect-runtime` | 0.2.0 | `perspect` | `perspect-lab` 0.2.0 | `70c52e6dcebe` | 18/18 published source files matched byte for byte; PROOF-A holds |

## What the tag is actually FOR -- a correction
#
# Earlier today (finding F-21) this was recorded as: "a missing `v<version>` tag
# does not block docs.rs; docs.rs falls back to the default branch. The tag's
# job is to PIN." That was half right, and this census corrects it.
#
# **Measured**: docs.rs builds from the published ARCHIVE, not from the tag's
# tree. Three independent proofs:
#
# 1. `conservation-enforcer-rs` 0.1.0: the repo's `v0.1.0` tag points at
#    `si-conservation-enforcer`'s tree (2,468 lines of src/lib.rs). docs.rs served
#    245 lines -- byte-for-byte the PUBLISHED archive (245/245 published lines
#    present, zero extra lines). It served the archive, not the tag.
# 2. `strip-check` 0.1.0: NO `v0.1.0` tag exists (only `v0.1.1`), and the published
#    bytes exist in NO commit of the repository. docs.rs still serves live
#    documentation with a full "Crate Items" index.
# 3. `eval-seal` 0.1.0: served 30 of 1,646 archive lines -- i.e. it served the
#    archive's own src/lib.rs, not a repository tree.
#
# So the tag is NOT the thing that makes documentation exist, and it is NOT
# the thing that makes the documentation correct. What it pins is the
# PROVENANCE: which commit the published bytes came from. A tag pointing at
# another crate's tree is not merely unhelpful -- it is a false statement
# about where a published artifact came from.
#
# This makes the collision WORSE than a missing tag, and it is invisible to a
# 200-check: the documentation is live and correct while the provenance link
# underneath it points at the wrong crate.
#
## The next action, and who owns it
#
# Four crate-versions have a proven valid pin ready to push. But pushing a
# `v<version>` tag to the OTHER crate is not possible: the tag name is taken by the
# first crate, and moving it would break that crate's provenance. The fleet's
# multi-crate repositories need a per-crate tag convention (for example
# `v0.1.0` for the primary crate and `<crate-name>-v0.1.0` for the others) or a
# repository split. That is a policy decision with an outward-facing effect on
# four published crates' provenance, so it is not root's to make alone.
#
# Owner: Casey (D-08: root opens pull requests, does not merge; a policy choice
# that changes what published crates point at is Casey's).
#
| crate | version | repo | action |
|---|---|---|---|
| `conservation-enforcer-rs` | 0.1.0 | `conservation-enforcer-rs` | pin `f2716b00f4d4` (proven) -- but the tag NAME must be decided first |
| `flux-exec-sheaf` | 0.1.0 | `flux-geometry` | pin `f754e0812545` (proven) -- but the tag NAME must be decided first |
| `perspect-runtime` | 0.1.0 | `perspect` | pin `de7947d15c9f` (proven) -- but the tag NAME must be decided first |
| `perspect-runtime` | 0.2.0 | `perspect` | pin `70c52e6dcebe` (proven) -- but the tag NAME must be decided first |

## What was NOT done
#
# - No tag was pushed and no tag was moved. Moving `v0.1.0` from one crate to
#   another would break the first crate's provenance.
# - Nothing was published. The 24 runtime-dependency crates and the 28
#   LICENSE/README crates remain unpublished and unfixed.
# - The eight MISSING and one UNREADABLE rows are recorded, not repaired; they
#   are the same population as the earlier tag census and are tracked there.
# - `docs/v0.1.1-version-bump` was NOT turned into a pull request. That branch
#   is on an unrelated root from `main` (no merge base), so a pull request
#   against `main` would propose replacing the whole crate. The commit it holds
#   (89617a08) is proven byte-for-byte against the published `si-conservation-enforcer`
#   0.1.1, so the tag already points at the right bytes.
