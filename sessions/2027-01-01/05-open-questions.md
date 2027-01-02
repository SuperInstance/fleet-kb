# 05 — Open questions

*Session 2027-01-01 · status: current*

Questions with an owner and, where possible, the cheap test that would settle them. A question with
no settleable test is a wish; it is here anyway, labelled as one.

---

## Q-01. Which model authors this session's KB documents?

**Owner:** root (answerable from the runtime ledger) · **Settle by:** querying
`.minimax/v2/sqlite/runtime-state.sqlite` → `local_runtime_message_rows` for the parent session
`mvs_1222ecd58df84a359ecf6ce17e86a185`, and reading the `model` column per turn.

**Why it matters:** the casting-call audit found that the discarded project was authored by the
**local** model, not by Flash. The same question applies to these documents, and the KB's own
honesty rule says the answer should be recorded rather than assumed.

---

## Q-02. Does the crates.io `lau-sheaf-cohomology` drift matter to a consumer?

**Owner:** root · **Settle by:** `cargo add lau-sheaf-cohomology` in a scratch crate and reading the
resolved dependency tree.

**The problem:** the published 0.1.1 is zero-dep, but the in-tree `Cargo.toml` is 0.2.0 and adds
`serde` + `serde_json`. A consumer pinning `0.1.1` gets different code from the repo's HEAD, and a
consumer pinning `0.2.0` gets a crate that does not exist. **Which one is the artifact we meant to
ship?**

**Why it matters:** the Geometric Turn plan proposes to *reuse* `lau-sheaf-cohomology` rather than
reimplement sheaf math. If the published artifact and the repo disagree, that reuse is built on
something unstable.

---

## Q-03. Is the stale publish loop publishing the right tree?

**Owner:** root · **Settle by:** `git -C ~/groksetup/qroom diff origin/main --stat` against
`~/qroom-build`, for each crate on the loop's target list.

**The problem:** the loop publishes from `~/groksetup/qroom` at `b9b0c10`, a different clone from
the fleet's `~/qroom-build`. See D-07 and F-09.

---

## Q-04. What is the actual crates.io category for the flux-geometry crates?

**Owner:** the flux-geometry build lane · **Settle by:**
`curl -s -H 'User-Agent: superinstance-fleet/1.0' https://crates.io/api/v1/categories` and matching
each candidate slug against the live list.

**The problem:** a nested slug like `cryptography::cryptographic-hashes` is INVALID while
`cryptography` is valid. Getting this wrong is a publish failure, and a publish failure inside the
rolling window **counts as an event**.

---

## Q-05. Can the KS trajectory be made bit-exact after all?

**Owner:** the relam-rs lane · **Settle by:** attempt PCG64 + numpy's ziggurat tables, then compare
the IC byte-for-byte against `np.random.default_rng(seed).standard_normal(N)`.

**The problem:** even with an identical IC, FFT rounding differs and **the system is chaotic** — so
long-run bit agreement is not a property it has. The port's gate is therefore statistical. But the
*first few steps* might be bit-comparable, which would make the divergence curve informative.

---

## Q-06. Does the observation tape sampling an app trial's pins need changing?

**Owner:** Casey / a design decision · **Settle by:** reading `docs/PROTOCOL.md` for the tape
contract and deciding whether the deploy frame is written before or after the board is restored.

**The problem:** the L4 tutorial lane reported this honestly rather than working around it. T4 proves
pin behaviour from the kernel's HIL report and says so in its own text. Fixing it would change the
L1 tape contract, which is a bigger change than it looks.

---

## Q-07. Should `board.profile` carry a room id?

**Owner:** the qroom design lane · **Settle by:** the same read as Q-06.

**The problem:** T1 compares the header against the log's `room.open` because `board.profile` has no
room id. Not a bug on its own, but it means a board profile cannot be checked against a room.

---

## Q-08. Is the `si-conservation-enforcer` provenance contradiction real?

**Owner:** root · **Settle by:** reading the crates.io 0.2.0 manifest, the `SuperInstance/conservation-enforcer-rs`
repo, and the published README.

**The problem:** crates.io says `si-conservation-enforcer` 0.2.0 has zero dependencies. The repo
builds a package named `conservation-enforcer-rs` with six dependencies, and its README explicitly says
*"This crate is not `si-conservation-enforcer`, which is a different crate with its own policies."* So
there are **two** crates and only one of them owns the name. The M4 design lane's verdict was
**do not build on it**; root accepted that without resolving who published what. That is still true.

---

## Q-09. What is the MiniCPM path?

**Owner:** Casey · **Settle by:** a word, not a test.

**The options:** download the weights (MiniCPM5-1B is ~2 GB), substitute Dory2.0-4B-NVFP4 (already
on the box, already in the target format), or defer. The Geometric Turn plan argues the geometric
reward is model-agnostic, so the substitute is defensible — but it is Casey's call, not the lane's.

---

## Q-10. What does the qroom page actually look like?

**Owner:** Casey · **Settle by:** looking at it. The in-app browser is dead on this box.

**What has been verified:** every route returns 200, and all 61 published files match their receipts
byte for byte. **What has not:** a single pixel. The HTML was reviewed as source, not as a render.

---

## Q-11. Are the two name-reservation npm stubs worth publishing?

**Owner:** Casey · **Settle by:** a word.

The three unscoped stubs (`erised-exocortex`, `exoj`, `jev-garden` at 0.0.1) exist to reserve the
unscoped names for SuperInstance. All three names are free on the registry today. Publishing them is
cheap and irreversible in practice (an npm name cannot be re-registered once taken). The pre-flight
tool is ready and verified.

---

*Each question should get a `RESOLVED` note with the answer and the evidence, rather than being
deleted.*