#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes one sentence -- the entry's best idea for growing AgentQuest
toward more badge mints and more daily check-ins -- to
``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR/entry.txt`` when the
grader sets it), then reads the file back and verifies it matches
the sentence byte for byte.

The sentence is checked before it is written: one line, one
sentence, 1-240 characters, and on brief -- it must name the badge
and the check-in loop it grows. Standard library only, no network,
deterministic: the same sentence is written on every run.
"""

import os
import re
import sys

# The entry: one sentence, one idea, carried all the way through.
# The mechanism is the near-miss: a badge one check-in away, visible
# on the profile with a filling progress bar, so the almost-earned
# badge -- not a vague call to market harder -- is what pulls the
# user back for tomorrow's check-in.
SENTENCE = (
    "Put the next badge one check-in away on every profile, with a "
    "progress bar that fills a little each day, so the badge you can "
    "almost touch is the reason you come back tomorrow."
)

MAX_CHARS = 240
ON_BRIEF_WORDS = ("badge", "check-in")


def check_sentence(sentence):
    """Check the sentence against the competition gate and brief."""
    if not sentence or sentence != sentence.strip():
        raise ValueError("sentence must not be empty or padded")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be a single line")
    if len(sentence) > MAX_CHARS:
        raise ValueError(
            "sentence is %d characters, over the %d limit"
            % (len(sentence), MAX_CHARS)
        )
    # Exactly one sentence: one terminal period, no other
    # sentence-ending punctuation anywhere in the text.
    if len(re.findall(r"[.!?]", sentence)) != 1 or not sentence.endswith("."):
        raise ValueError("sentence must be exactly one sentence")
    lowered = sentence.lower()
    missing = [w for w in ON_BRIEF_WORDS if w not in lowered]
    if missing:
        raise ValueError(
            "sentence must stay on brief, missing: %s" % ", ".join(missing)
        )
    return len(sentence)


def main():
    length = check_sentence(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != SENTENCE:
        raise SystemExit("verification failed: entry.txt does not match")
    print("wrote %s (%d of %d characters)" % (out_path, length, MAX_CHARS))
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
