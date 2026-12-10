#!/usr/bin/env python3
"""Make.fun entry: "Funniest Error Message for Real Life Wins".

One error message, one file: write a single sentence of plain text to
/output/entry.txt and nothing else -- no trailing newline, no second
line, no explainer. Before writing, the line is checked against the
competition's own gate (1-180 characters, one sentence, at most 25
words, valid UTF-8); an entry that would fail the gate is never written.

The line, in the voice of a system that has run out of patience with
your browser:

    Error 0x8007000E: Out of memory, because you opened 47 tabs just to
    read one article.

0x8007000E is the real Windows HRESULT for out of memory
(E_OUTOFMEMORY), so the code is not decoration: it IS the diagnosis,
and it does double duty -- the browser is out of memory, and so, plainly,
is the person who opened 47 tabs for a single article. Everyone has met
it: the tab hoard that exists to read one thing. The punchline lands
late, where the brief wants it: "one article" is the last two words.
Self-deprecating, good-natured, no person mocked, only a tab habit.

Drafting notes and the full rubric scoring of the rejected candidates
live in NOTES.md.

First draft: the line below. Second editing pass (see the revision note
at the end of this file) tightened it for first-read landing.

Second editing pass, v1 -> v2: "opened 47 tabs to read one article"
states the absurdity, but "just" makes the disproportion the joke --
47 tabs for one article is a lot; 47 tabs for JUST one article is the
whole punchline in a single word. One word added, same punchline, faster
landing (criterion 2) and a tighter absurdity ratio. Full pass history
in NOTES.md.
"""

# Competition gate, from the bounty page and kit RULES.txt.
MAX_CHARS = 180
MAX_WORDS = 25
OUTPUT_PATH = "/output/entry.txt"

# The entry: the code, then the problem, then the punchline late.
ENTRY = "Error 0x8007000E: Out of memory, because you opened 47 tabs just to read one article."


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
    if "\n" in text or "\r" in text:
        raise GateError("entry must be a single line")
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
