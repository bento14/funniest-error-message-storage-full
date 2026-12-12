# v2 candidates — Funniest Error Message for Real Life Wins

Skill: copywriter (25 candidates, winners hide in 15–25, clarity over
cleverness, 5-pass edit, cut 25%) + eval-frameworks (sliced head-to-head
gate vs v1, never aggregate-only).
Why: one-liner judged pairwise on 5 ordered criteria; gate prevents a
v2 destroying v1 (Force_Last is irreversible).

## Criteria (RULES.txt judge brief, in order)
1. Single-sentence error message, everyday human problem.
2. Joke lands first read — instant recognition, no explaining.
3. Realistic deadpan error code that feeds the joke.
4. Tight: one sentence, ≤25 words, funniest words late.
5. Good-natured.
Gate: /output/entry.txt UTF-8, 1–180 chars. Free entry (fee show:
no_entry_fee). Max 5 submissions/UTC day. Final 2026-12-13T00:00Z.

## v1 (submitted 01a25d86, r1 1450/2962 -> r2 2500/3941, score flat)
> Error 0x8007000E: Out of memory, because you opened 47 tabs just to read one article.
Weakness: a screen problem in a "real life" contest; 47-tabs is the
most saturated premise in the field (our own sibling entries use it);
the code diagnoses but the punchline ("one article") is mild and the
absurdity needs the ratio spelled out. It fell ~1050 places as the
field grew — the joke does not separate from the pack.

## 25 candidates (copywriter pass 1: draft fast, no self-editing)
1. Error 429 Too Many Requests: you have checked the fridge six times in ten minutes; the leftovers have not respawned.
2. Error 401 Unauthorized: the cat is screaming at a closed door it demanded you close.
3. Error 410 Gone: the fries you were saving for last were eaten by someone who only wanted one.
4. Error 413 Payload Too Large: your suitcase closes only if you sit on it and apologise to the zip.
5. Error 422 Unprocessable Entity: the flat-pack wardrobe is built, with three screws left over and no explanation.
6. Error 504 Gateway Timeout: "I don't mind, you choose" has entered its second hour outside the restaurant.
7. Error 409 Conflict: one of you is freezing while the other has opened every window in the house.
8. Error 429 Too Many Requests: the snooze button has filed a restraining order.
9. Error 408 Request Timeout: you stopped the microwave at one second to avoid the beep, then forgot the food.
10. Error 413 Payload Too Large: your holiday jeans have rejected your application to sit down.
11. Error 507 Insufficient Storage: dinner stomach reports full; dessert stomach still has vacancies.
12. Error 403 Forbidden: Mum's good fabric scissors have been used to open a parcel again.
13. Error 404 Not Found: motivation, last seen Friday at five, returning Monday under protest.
14. Error 401 Unauthorized: the toddler has entered the bathroom because privacy was not approved.
15. Error 429 Too Many Requests: the group chat has 847 unread messages, all "haha" plus one crucial address.
16. Error 502 Bad Gateway: Dad's sneeze has reset every conversation in the house.
17. Error 409 Conflict: both earbuds found, case missing; case found, earbuds missing.
18. Error ERR_NAME_NOT_RESOLVED: you have called your child by the dog's name again.
19. Error 403 Forbidden: white sofa, red wine, guests arriving in five minutes.
20. Error 422 Unprocessable Entity: the recipe said "season to taste" and nobody knows what taste is.
21. Error 451 Unavailable For Legal Reasons: in all 27 group photos, someone blinked.
22. Error 507 Insufficient Storage: 4,000 photos of the same sunset, none of them the good one.
23. Error 503 Service Unavailable: brain resumes after coffee; please enjoy this blank stare meanwhile.
24. Error 408 Request Timeout: "five minutes" was forty minutes ago and the earrings are still being chosen.
25. Error 429 Too Many Requests: sixth fridge check in ten minutes, and the leftovers still have not respawned.

## Sliced scoring of finalists (eval-frameworks: slice, don't aggregate)
Scale per criterion: strong / ok / weak, vs v1.

- #1 fridge 429: C1 strong (kitchen, real life, not a screen) >
  v1. C2 strong (everyone re-checks the fridge hoping food appeared).
  C3 strong (429 literally means too many requests — the code IS the
  repeated checking; feeds joke, deadpan HTTP). C4 ok→strong after
  cut (20 words, "respawned" last). C5 strong (self-deprecating).
- #2 cat 401: C1 strong, C2 strong, C3 ok (401 fits door, less exact
  than 429/fridge), C4 strong (15 words), C5 strong. Cat-door is a
  heavily memed premise — field saturation risk like tabs.
- #3 fries 410: C1/C2 strong, C3 ok (410 Gone fits but generic),
  C4 ok, C5 ok (blames the fry thief, mild).
- #5 flat-pack 422: C2 ok (needs a beat), C3 weak-ok (422 is jargon
  many readers don't know — clarity rule cuts it).
- #6 restaurant 504: C2 strong, C3 ok, C4 ok, C5 ok (partner joke).
- #8 snooze 429: C4 strong, C2 ok, premise very common.
- #25 fridge variant: same joke as #1, fragment opening slightly
  less clear on first read than #1's "you have checked".

Winner: #1. It is the only finalist that beats v1 on C1 (real-life
kitchen vs screen), C2 (fresher recognition than 47-tabs cliché) and
C3 (code semantically identical to the behaviour) at once, ties C5,
and after the cut pass is tight with the funniest word last (C4).

## 5-pass edit (copywriter: never combine passes)
Draft: "Error 429 Too Many Requests: you have opened the fridge six
times in the last ten minutes hoping new food would appear, but the
leftovers have still not respawned." (29 words — over cap)
1. Structure: code → behaviour → punchline last. Kept.
2. Cuts (−25%+): "opened"→"checked" (the behaviour is checking, not
   opening), drop "in the last", drop "hoping new food would appear"
   (respawned implies it), drop "still". 29→20 words.
3. Clarity: "you have checked the fridge six times" — a smart
   12-year-old follows instantly; 429 needs no decoding because
   "Too Many Requests" is spelled out.
4. Voice (read aloud): semicolon gives the deadpan pause before the
   punchline; no awkward cluster.
5. Power: "respawned" is the strongest verb and sits last; "six
   times in ten minutes" is specific, not "again and again".

Second editing pass (genuine revision, after gate re-read):
considered "still have not respawned" (exasperation) vs "have not
respawned" (deadpan). Deadpan wins criterion 3's tone and tightens
C4; "still" cut. Also tested swapping "leftovers"→"food": leftovers
is funnier because it is the exact sad thing waiting in there.

## Final v2 line
> Error 429 Too Many Requests: you have checked the fridge six times in ten minutes; the leftovers have not respawned.
20 words, 116 characters, one sentence, gate-clean (1–180 chars).

## Head-to-head gate vs v1 (sliced, criterion order)
1. Everyday problem: v2 kitchen/fridge = real life; v1 browser tabs
   = screen. v2 wins.
2. First-read landing: fridge re-checking is instantly recognised
   and far less saturated than 47-tabs. v2 wins.
3. Code feeds joke: 429 Too Many Requests literally counts the six
   checks; 0x8007000E is realistic but opaque hex most readers skip.
   v2 wins clearly.
4. Tightness: v1 15 words vs v2 20 — v1 tighter, but both ≤25 and
   v2's funniest word is last; small v1 edge, not decisive.
5. Good-natured: tie (both self-deprecating).
Verdict: v2 wins criteria 1–3 (the top of the brief), loses 4
narrowly, ties 5. Decisive under the brief's own rule ("first
difference decides unless a later one differs by much more" — here
the first three differences all favour v2). GATE PASS — submit.
