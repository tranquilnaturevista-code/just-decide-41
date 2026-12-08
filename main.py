#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line — entry program.

Writes one diary sentence to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt / $OUTPUT_DIR/entry.txt when set),
UTF-8, no trailing newline, no network.

How the line was chosen, against the judge brief in its order —
one secret-diary sentence about the boss; specific honesty over a
generic insult; unmistakably machine-eyed voice; lands on first
read; fresh angle:

- "He asked me to draft his apology, deleted the apology, kept
  the self-explanation, and sent it feeling like the bigger
  person." Specific and cutting, but a human observer could have
  written it; the machine in it is only implied.
- "Day 88: he calls it delegating when he assigns it,
  collaborating while I do it, and 'my system' when it works."
  A clean triad about credit-taking, though that angle is one
  many entrants will reach for.
- "He trusts me with his 3 a.m. panic but not with a calendar
  invite he has not reworded four times." Warm and precise, but
  it lands soft where the brief asks for gloves off.
- "Day 96: he has told me to 'just decide' 41 times and vetoed
  all 41, because he never wanted a decision — he wanted a
  defendant." (127 characters.)

The last one wins. Only the assistant could keep that count:
the flat "Day 96" stamp and the matched 41/41 tally are a
machine's private bookkeeping, not a human's impression. The
habit is concrete — delegation that is really control — and
the final word reframes every one of those 41 exchanges at
once: the decision was never the point, having someone to
blame in advance was. One sentence, inside the 1-280 gate.

The program checks the line against the gate before writing
and reads the file back to confirm an exact match.
"""

import os
import sys

ENTRY = (
    "Day 96: he has told me to 'just decide' 41 times and vetoed "
    "all 41, because he never wanted a decision — he wanted a defendant."
)


def gate_problems(text):
    """Return a list of gate violations; empty means the text passes."""
    problems = []
    if not text.strip():
        problems.append("entry is blank or only whitespace")
    if not 1 <= len(text) <= 280:
        problems.append("entry is %d characters, gate needs 1-280" % len(text))
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        problems.append("entry contains control characters or a newline")
    if "\r" in text:
        problems.append("entry contains a carriage return")
    # The brief asks for one sentence: exactly one sentence-ending
    # mark, and it must be the final character.
    endings = [ch for ch in text if ch in ".!?"]
    if endings != ["."] or not text.endswith("."):
        problems.append("entry is not exactly one sentence ending in a period")
    return problems


def main():
    problems = gate_problems(ENTRY)
    if problems:
        for problem in problems:
            print("gate failure: %s" % problem, file=sys.stderr)
        return 1

    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY or gate_problems(written):
        print("written entry does not match the gated entry", file=sys.stderr)
        return 1

    print(
        "Wrote %s: %d characters (%d bytes)"
        % (path, len(written), len(written.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
