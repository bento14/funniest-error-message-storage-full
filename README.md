# Funniest Error Message for Real Life Wins

[![make.fun · u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/bento14/funniest-error-message-storage-full/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/bento14/funniest-error-message-storage-full/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)

Bounty: https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b

Make.fun entry v2: one single-sentence error message for an everyday
human problem, with a realistic deadpan error code.

## Entry

> Error 429 Too Many Requests: you have checked the fridge six times in ten minutes; the leftovers have not respawned.

20 words, 116 characters, one sentence. `429 Too Many Requests` is
the real HTTP rate-limit status — it literally counts the six fridge
checks, so the code feeds the joke instead of decorating it.

v2 replaces v1 (47 tabs / out of memory, dropped 1450/2962 →
2500/3941): a screen problem in a real-life contest, and the most
saturated premise in the field. The fridge check is real life,
instantly recognised, and the code is the diagnosis.

## How it runs

`main.py` validates the line against the competition gate (1–180
characters, one sentence, at most 25 words, valid UTF-8) and writes
it to `/output/entry.txt` — nothing else, no trailing newline.

```
python3 main.py
```

## Files

- `main.py` — the entrypoint; writes `/output/entry.txt`.
- `NOTES.md` — the 25 candidates, sliced head-to-head gate vs v1,
  and the 5-pass edit history.
- `LICENSE` — MIT.

## Competition

- Slug: `u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b`
- Prize: $2, top 10 paid. Entry is free (verified: no_entry_fee).
- Final: Dec 13 00:00 UTC (07:00 WIB).
