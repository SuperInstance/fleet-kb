# generated 2027-01-02T03:12:00Z -- written by the root session from the worker's own receipts; every number below was measured, not estimated
# narrator-rate-limit -- the /ask caps, the counter, and what it costs

## What was wrong

The narrator Worker's `POST /ask` had **no limit of any kind**. It calls
Workers AI, which is billed per Neuron, and the visitor id it counted was the
`visitor` field in the request body -- a string the caller chooses and can
change at will. Any caller could run up a bill and, by changing one field,
look like a different visitor each time. The endpoint was live from
2026-12-31 until this was fixed.

## The caps

| setting | value | what it limits |
|---|---|---|
| `VISITOR_ASK_LIMIT` | 8 | questions per client ADDRESS per day |
| `DAILY_ASK_LIMIT` | 25 | questions per day across every address |
| `MAX_QUESTION_CHARS` | 2000 | the longest question the narrator takes |
| `USAGE_TTL_MS` | 259200000 | how long a day's counts live (three days) |

All four are **settings**, read on every request, and all four **fail closed**: a
missing, zero or non-numeric limit is not "no limit", it is a refusal. A
counter that cannot answer is not a counter that says yes.

## How the visitor is counted

By ADDRESS, not by the body field. The address is salted with
`IP_HASH_SALT` (a secret, never in the tree) and hashed with SHA-256; only
the hash is stored, and it expires. **IPv6 is counted by its /64 block**, so
one visitor with a hundred addresses is one visitor. The raw address is never
written to storage, a log, or a receipt.

## Why a Durable Object and not KV

The check and the increment have to be ONE atomic step. KV is eventually
consistent, so a KV counter lets a burst of concurrent requests sail past the
cap. Inside a Durable Object the read and the write are synchronous SQL, so
nothing can interleave. SQLite-backed Durable Objects are **available on the
Workers Free plan**, so this needs no paid plan. One object per UTC day, and
the object's **ALARM** deletes everything it holds when its time is up, so the
hashes really expire rather than waiting for a sweep that would only run if
the day were addressed again.

## The cost, measured rather than guessed

The longest question the narrator accepts (2,000 characters) with the three
longest context packs and a full canon is a prompt of **5,892 characters**.
Cloudflare's own usage report for that prompt: **1,415 tokens, 37.94
Neurons**. A full 700-token answer adds 700 x 204.805 per million = 143.36
Neurons, so the worst case is **181.1 Neurons** an answer.

    25 answers a day    = 4,527 Neurons   (inside the 10,000 free a day)
    8 answers a visitor = 1,449 Neurons

**A correction worth keeping:** the first version of this comment said a
typical answer cost about 835 Neurons, taken from 835 *tokens*. At
Cloudflare's listed rates (26,668 per million input tokens, 204,805 per
million output tokens) that is about **48 Neurons**; the number was wrong by
roughly seventeen times and was caught by **Claude Code**, who went to the
pricing page rather than trusting it. The measured worst case above replaced
it.

## The receipts

| what | where | result |
|---|---|---|
| the /64 rule, the salted hashing, the fail-closed limits | `~/gettysburg-web/worker/tools/test-usage-unit.mjs` | **17 passed, 0 failed** |
| the end-to-end behaviour, with a FAKE AI binding (a model id that does not exist, so no model runs and nothing is billed) | `~/gettysburg-web/worker/tools/test-ratelimit.sh` | **21 passed, 0 failed** |

The 21 cover: under the caps the model IS attempted; past the per-address
cap, past the daily cap, over the length cap, an unreachable counter, and a
missing / zero / non-numeric limit, the model is **not** attempted and the
reply says why; the Durable Object's **alarm** really deletes the counters;
and `/health` reads the counters without calling a model.

## Live, after the deploy (no model call)

Version **73648f4f-8960-4f49-9214-a8788734d896** at 100%, 2027-01-02T03:00:31Z.

    "limits": { "visitor_ask_limit": 8, "daily_ask_limit": 25,
                "max_question_chars": 2000, "usage_ttl_ms": 259200000,
                "counter": "durable-object" },
    "usage":  { "reachable": true, "daily_used": 0, "your_used": 0 }

`usage.reachable: true` is the proof that the Durable Object is live **and**
that the salt is present: the probe hashes the caller's address with the salt
before it reads anything. A live 2,790-character question was refused with
`limit.reason: "question_length"`, `ai_call_made: false`, seat
`scripted-fallback`, and the reason inside the answer text the visitor
reads.

## The way back

**A rollback cannot go past a Durable Object change**, so the way back is a new
deploy, not a rollback. The pre-rate-limit source is kept at
`~/gettysburg-web/worker/rollback/62e97bed/` with `ROLLBACK.md` giving the
exact command. That copy ships **without the Workers AI binding**, so a
rollback answers from the bundled context packs and costs nothing.

## One honest note

The salt was first put on with `wrangler versions secret bulk`, which builds
its version from the **deployed** code, not from the working tree. That
version carried the old code with the new secret and changed nothing except
adding the secret; the working tree's code went out in the next deployment.
Both versions are in the version list.
