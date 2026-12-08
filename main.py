"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest -- one sentence, aimed at more
badge mints and more daily check-ins -- to /output/entry.txt.

The idea: turn the daily check-in into visible progress toward a weekly
badge that only a perfect 7-day streak can mint. Every kept streak mints a
new badge, and every missed day visibly costs the mint, so the check-in loop
itself becomes the reason to come back tomorrow.
"""

import os
import sys

SENTENCE = (
    "Turn each daily check-in into progress toward a weekly badge that can "
    "only be minted with a perfect 7-day streak, so every missed day visibly "
    "costs the mint and every kept streak mints a new badge."
)

# The sealed gate: 1 to 240 characters of UTF-8 text, not only whitespace.
MAX_CHARS = 240


def main() -> int:
    text = SENTENCE.strip()
    if not text:
        print("error: sentence is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: sentence is {len(text)} chars, over {MAX_CHARS}",
              file=sys.stderr)
        return 1
    if text != SENTENCE:
        print("error: sentence was altered", file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read it back: the graded file must be exactly the sentence.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("error: written file differs from sentence", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {out_path} (verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
