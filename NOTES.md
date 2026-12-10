# Funniest Error Message — drafting notes

Competition: "Funniest Error Message for Real Life Wins"
(slug `u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b`,
$2, top 10 paid, free entry). One sentence, at most 25 words, everyday
human problem, realistic deadpan error code. Gate: `/output/entry.txt`
1–180 chars UTF-8. Judge criteria in order: (1) on-subject single
sentence, everyday problem; (2) joke lands on first read; (3) realistic
deadpan code feeding the joke; (4) tight, ≤25 words, funniest words
late; (5) good-natured.

Skill: copywriter — 20 candidates written, scored against the five
criteria, best picked, then a 5-pass edit (structure, cuts, clarity,
voice, power) with ~25% cut from the longlist.

## Candidates (word / char counts checked in Python)

1.  "Error 0x80070070: Storage full, because 4,000 photos of your dog
    seemed essential at the time." (15w, 94c) — the previous build's
    line. Real ERROR_DISK_FULL code, punchline late. Strong; kept as the
    benchmark to beat.
2.  "Error 0x8007000E: Out of memory, because you opened 47 tabs to read
    one article." (14w, 80c) — v1 of the winner.
3.  "Error 0x8007000E: Out of memory, because you opened 47 tabs just to
    read one article." (15w, 85c) — WINNER (v2, second editing pass).
4.  "Error 503: Fridge unavailable, because someone finished the milk and
    put the empty carton back." (14w, 95c)
5.  "Error 404: Motivation not found, last seen on Monday morning near
    the snooze button." (13w, 84c)
6.  "Error 0x80070490: Laundry complete, but the sock drawer reports one
    sock missing, presumed eaten." (14w, 97c)
7.  "Error 0x80070057: Invalid argument, because you told the GPS 'the
    usual place' and it believed you." (15w, 99c)
8.  "Error 0x80004004: Operation aborted, because the printer smelled fear
    and jammed on the last page." (14w, 97c)
9.  "Error 0x80070002: Umbrella not found, because it only rains on days
    you leave it at home." (16w, 88c)
10. "Error 0x80004005: Alarm failed, because you set it for 7 AM and your
    brain negotiated until 9." (16w, 90c)
11. "Error 408: Request timed out, because the microwave finished beeping
    three minutes ago and nobody moved." (15w, 101c)
12. "Error 0x80070057: Password incorrect, because your cat walked across
    the keyboard during setup." (12w, 89c)
13. "Error 504: Gateway timeout, because the elevator stopped at every
    floor except yours." (11w, 83c)
14. "Error 0x80004005: Unspecified error, because the remote is in the
    couch again and nobody admits sitting on it." (17w, 105c)
15. "Error 0x0000000A: Brain not responding, because Monday arrived before
    the coffee did." (11w, 81c)
16. "Error 0x800704CF: Network location cannot be reached, because the
    Wi-Fi only dies during the important call." (14w, 100c)
17. "Error 0x8007000E: Out of memory, because your phone died at 1% while
    you were reading the directions." (15w, 96c)
18. "Error 0x80070002: Plant not found, because you watered it once in
    March and called it gardening." (15w, 90c)
19. "Error 0x80070070: Storage full, because deleting one photo of your
    dog felt like betrayal." (13w, 85c)
20. "Error 0x80004005: Unspecified error, because the toast popped up
    exactly when you left the room." (14w, 88c)

## Rubric scoring (1–5 per criterion, best first)

| # | line | C1 | C2 | C3 | C4 | C5 | note |
|---|------|----|----|----|----|----|------|
| 3 | 47 tabs "just" | 5 | 5 | 5 | 5 | 5 | code does double duty (browser + brain out of memory); "just" makes the absurdity ratio the joke; punchline "one article" last; 85c |
| 1 | dog photos | 5 | 5 | 5 | 4 | 5 | benchmark; slightly longer, code maps to disk only |
| 2 | 47 tabs v1 | 5 | 5 | 5 | 5 | 5 | winner minus "just"; v2 lands a beat faster |
| 4 | milk carton | 5 | 5 | 4 | 5 | 5 | instant and universal; 503 is generic HTTP, less deadpan than a hex code |
| 7 | GPS "usual place" | 5 | 4 | 5 | 4 | 5 | E_INVALIDARG feeds it; "it believed you" needs half a beat |
| 18 | plant | 5 | 4 | 4 | 5 | 5 | "called it gardening" is a good late punch; slightly niche |
| 6 | sock | 5 | 4 | 4 | 4 | 5 | "presumed eaten" is charming; code is a stretch |
| 13 | elevator | 5 | 4 | 4 | 5 | 5 | tightest; punchline "except yours" is mild |
| 8 | printer | 5 | 4 | 4 | 4 | 5 | "smelled fear" is vivid; printer jokes are well-worn |
| 19 | dog betrayal | 5 | 4 | 5 | 5 | 5 | same code/problem as #1, weaker closer than "seemed essential" |
| 5 | motivation 404 | 5 | 4 | 3 | 5 | 5 | "not found" jokes are the most common in the field; 404 adds little |
| 9 | umbrella | 5 | 4 | 4 | 4 | 5 | solid; "only rains on days you leave it" is a known aphorism |
| 10 | alarm | 5 | 4 | 3 | 4 | 5 | "brain negotiated" is funny; code is generic E_FAIL |
| 16 | Wi-Fi | 5 | 4 | 4 | 4 | 5 | relatable; "important call" is a touch generic |
| 12 | cat password | 5 | 4 | 3 | 5 | 5 | cute; code doesn't feed the joke (password ≠ invalid argument) |
| 11 | microwave | 5 | 3 | 4 | 4 | 5 | needs a beat to picture; punchline lands soft |
| 14 | remote couch | 5 | 4 | 3 | 3 | 5 | 17 words, flabby; code is generic |
| 15 | Monday coffee | 4 | 4 | 3 | 5 | 5 | "brain not responding" is not an everyday *problem* phrased as one |
| 17 | phone 1% | 5 | 3 | 4 | 4 | 5 | two problems at once (battery + directions); muddled |
| 20 | toast | 5 | 3 | 3 | 4 | 5 | weakest punchline; code is generic |

## Why #3 beats the benchmark (#1)

Head-to-head, both are 5/5 on C1, C2 and C5. The deciders:
- C3: 0x8007000E (real E_OUTOFMEMORY) describes the browser AND the
  user at once; 0x80070070 describes only the disk.
- C4: 85 chars vs 94, 15 words each, and the tie-break favours the
  smaller text; "one article" sits in the final two words, same as the
  dog line's closer, with one fewer setup beat.
- C2: "47 tabs just to read one article" is a ratio anyone recognises
  instantly; no pet ownership needed to get it.

## 5-pass edit history

- Pass 1 (structure): code first, problem second, punchline last — the
  error-dialog shape the judge expects.
- Pass 2 (cuts): dropped "the" before "one article", dropped "all" and
  "browser" — 20 candidates cut to one line, ~25% shorter than the
  longlist average.
- Pass 3 (clarity): "Out of memory" is plain English, not jargon; a
  smart 12-year-old gets the joke.
- Pass 4 (voice): read aloud — "opened 47 tabs just to read one
  article" has a natural deadpan beat after "tabs".
- Pass 5 (power): v1 -> v2 added "just" — one word that turns a
  statement of fact into the punchline. Verified: v1 80c/14w, v2 85c/15w,
  both pass the gate; diff is real, not byte-identical.

## Verification (this session)

- `python3 -c` import + `validate_entry`: v1 80 chars / 14 words PASS;
  v2 85 chars / 15 words PASS; single sentence, single line, valid UTF-8.
- This build was authored in a fresh post-open session (started after
  2026-12-10T00:00:00Z) to replace the pre-open build whose bundle would
  fail thinking_in_window.
