"""One-sentence excuse from a houseplant that died during the owner's holiday.

Candidate selection: about ten excuses were drafted in build-log.md. The
first coded draft (died on day three, then enjoyed six days of the owner
misting the corpse) tested clean at 140 bytes, but its laugh needed the
timeline arithmetic unpacked and the cause of death was only implied.
Revised to the sharper mechanism from recent heats: the plant quotes the
owner's exact phrase to the sitter, "low maintenance," and acts on it
literally, maintaining itself at zero for an exact nine days. The second
actor has already reacted, replacing it with the one household object that
is genuinely lower maintenance, a candle, so the consequence has happened
and the five-word closing lands the excuse in a single arc with no second
gag tacked on.
"""

import os
import sys

ENTRY = (
    'You told the sitter I was "low maintenance," so I maintained myself '
    "at zero for nine days, and she has already replaced me with a candle."
)


def validate(text):
    """Gate guard: 1-200 characters, non-blank, a single line."""
    if not text.strip():
        return False
    if not 1 <= len(text) <= 200:
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def main():
    if not validate(ENTRY):
        print("entry violates the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
