"""The Best Meal You Ever Had — make.fun entry.

Writes exactly one sentence (at most 200 characters) about the best
meal the entrant ever had to /output/entry.txt, then validates its
own output: a single line, 1-200 characters, not only whitespace.
Deterministic: the same sentence every run, no randomness, no clock,
no network.
"""

import os
import sys

SENTENCE = (
    "My wife's rawon at dawn in Probolinggo - black broth, beef falling "
    "apart, steam fogging my glasses - and for one spoonful the whole "
    "noisy world went quiet."
)

MAX_CHARS = 200


def main() -> int:
    sentence = SENTENCE.strip()

    # Self-validation before writing anything.
    if not sentence:
        print("error: sentence is empty", file=sys.stderr)
        return 1
    if len(sentence) > MAX_CHARS:
        print(
            f"error: sentence is {len(sentence)} chars, over the "
            f"{MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in sentence or "\r" in sentence:
        print("error: sentence must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(sentence + "\n")

    # Read back and validate what was actually written.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    lines = written.splitlines()
    if len(lines) != 1 or lines[0] != sentence:
        print("error: read-back check failed", file=sys.stderr)
        return 1
    if not (1 <= len(lines[0]) <= MAX_CHARS):
        print("error: written line fails the length gate", file=sys.stderr)
        return 1

    print(f"wrote {len(sentence)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
