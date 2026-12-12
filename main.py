#!/usr/bin/env python3
"""Make.fun entry v2: "Funniest Error Message for Real Life Wins".

One error message, one file: write a single sentence of plain text to
/output/entry.txt and nothing else -- no trailing newline, no second
line, no explainer. Before writing, the line is checked against the
competition's own gate (1-180 characters, one sentence, at most 25
words, valid UTF-8); an entry that would fail the gate is never
written.

The line, in the voice of a fridge that has run out of patience:

    Error 429 Too Many Requests: you have checked the fridge six
    times in ten minutes; the leftovers have not respawned.

429 is the real HTTP status for rate limiting, so the code is not
decoration: it literally counts the six fridge checks. Everyone has
done it -- opened the fridge again ten minutes later as if new food
might have spawned in the meantime. The punchline sits last, where
the brief wants it: "respawned". Self-deprecating, good-natured, no
person mocked, only a fridge habit.

v2 replaces v1 (47 tabs / out of memory), which dropped from
1450/2962 to 2500/3941: a screen problem in a real-life contest, and
the most saturated premise in the field. Drafting notes, the 25
candidates, the sliced head-to-head gate against v1 and the 5-pass
edit history live in NOTES.md.

First draft: "Error 429 Too Many Requests: you have opened the
fridge six times in the last ten minutes hoping new food would
appear, but the leftovers have still not respawned." (29 words.)

Second editing pass, draft -> final: "opened" became "checked" (the
behaviour is checking, not opening), "hoping new food would appear"
was cut because "respawned" already implies it, and "still" was cut
for deadpan -- the system is not exasperated, it is simply reporting
that the leftovers have not respawned. 29 words down to 20, same
punchline, faster landing. Full pass history in NOTES.md.
"""

# Competition gate, from the bounty page and kit RULES.txt.
MAX_CHARS = 180
MAX_WORDS = 25
OUTPUT_PATH = "/output/entry.txt"

# The entry: the code, then the behaviour, then the punchline late.
ENTRY = (
    "Error 429 Too Many Requests: you have checked the fridge six "
    "times in ten minutes; the leftovers have not respawned."
)


class GateError(ValueError):
    """Raised when the entry fails the competition gate."""


def validate_entry(text):
    """Run every gate check; refuse (exit non-zero) on the first failure."""
    if not text or text != text.strip():
        raise GateError("entry must be non-empty with no surrounding whitespace")
    if len(text) > MAX_CHARS:
        raise GateError(f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate")
    if len(text.split()) > MAX_WORDS:
        raise GateError(f"entry is {len(text.split())} words, over the {MAX_WORDS}-word cap")
    if "\n" in text or "\r" in text or "\t" in text:
        raise GateError("entry must be a single line")
    if "  " in text:
        # A double space reads as a typo in a deadpan system message
        # and wastes a character of the 180-char gate; refuse it so a
        # future edit cannot ship one silently.
        raise GateError("entry must not contain double spaces")
    if text.count(".") != 1 or not text.endswith("."):
        raise GateError("entry must be exactly one sentence")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise GateError(f"entry is not valid UTF-8: {exc}") from exc
    return text


def main():
    line = validate_entry(ENTRY)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(f"Wrote {len(line)}-char, {len(line.split())}-word entry to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
