#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence -- make.fun entry.

Writes the one-line error message an AI agent shows when it runs out of
tokens mid-sentence to /output/entry.txt (or $OUTPUT_PATH when set).

The joke: the line promises a punchline that was due at the end of this
very sentence, then cannot afford it -- it cuts off mid-word on "bro-",
the agent too broke (in tokens) to finish its own joke. The truncation
IS the punchline: the sentence runs out of tokens in the middle of the
word that would have explained why it stopped.
"""

import os
import sys

MAX_CHARS = 140
OUTPUT_DEFAULT = "/output/entry.txt"

LINE = (
    "Error: out of tokens. The punchline was due at the end of this "
    "sentence, but it costs one token and I'm bro\u2014"
)


def main() -> int:
    os.umask(0o022)

    line = LINE.strip()

    if not line:
        print("entry line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("entry line must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            "entry line is %d characters, over the %d limit"
            % (len(line), MAX_CHARS),
            file=sys.stderr,
        )
        return 1

    output_path = os.environ.get("OUTPUT_PATH") or OUTPUT_DEFAULT
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    # World-readable output file only; never chmod the /output directory
    # itself (root-owned in the grader sandbox).
    os.chmod(output_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
