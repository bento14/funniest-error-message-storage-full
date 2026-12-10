#!/usr/bin/env python3
"""Make.fun entry: "Funniest Error Message for Real Life Wins".

One error message, one file: write a single sentence of plain text to
/output/entry.txt and nothing else -- no trailing newline, no second
line, no explainer. Before writing, the line is checked against the
competition's own gate (1-180 characters, one sentence, at most 25
words, valid UTF-8); an entry that would fail the gate is never written.

The line, in the voice of a system that has run out of patience with
your camera roll:

    Error 0x80070070: Storage full, because 4,000 photos of your dog
    seemed essential at the time.

0x80070070 is the real Windows error code for a full disk
(ERROR_DISK_FULL), so the code is not decoration: it IS the diagnosis.
Everyone has met it -- the phone that cannot take one more photo --
and the punchline lands late, where the brief wants it: the 4,000 dog
photos seemed essential at the time. Self-deprecating, good-natured,
no person mocked, only a camera roll.

Drafting notes and the full rubric scoring of the rejected candidates
live in NOTES.md.

First draft: the em-dash version below. Second editing pass (see the
revision note at the end of this file) tightened it for first-read
landing.

Second editing pass, v1 -> v2: the em dash ("Storage full -- 4,000
photos ...") made the reader infer the link between the full disk and
the photos; "because" states it, so the joke lands on the first read
(criterion 2) instead of half a beat later. The comma keeps the
deadpan system-voice pause. Same 15 words, same punchline, faster
landing. Full pass history in NOTES.md.
"""

# Competition gate, from the bounty page and kit RULES.txt.
MAX_CHARS = 180
MAX_WORDS = 25
OUTPUT_PATH = "/output/entry.txt"

# The entry: the code, then the problem, then the punchline late.
ENTRY = "Error 0x80070070: Storage full, because 4,000 photos of your dog seemed essential at the time."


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
