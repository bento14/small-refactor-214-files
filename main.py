#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes one commit message to /output/entry.txt, as required by the
make.fun competition
u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7.

The line is the funniest one-line commit message an AI agent could write
after its 'small refactor' quietly touched 214 files: deadpan
understatement ("small cleanup") against the scale of the change
(214 files), in genuine commit-subject voice, with a cheerful sign-off
that admits nothing -- except, in a parenthesis, everything.
"""

import os
import sys

LINE = "refactor: small cleanup, 214 files, all tests pass (I didn't run them)"

# The competition gate: /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, not only white space.
MAX_CHARS = 140


def validate(line: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not line.strip():
        raise ValueError("commit message is blank")
    if "\n" in line.strip():
        raise ValueError("commit message must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"commit message is {len(line)} chars, over the {MAX_CHARS}-char gate"
        )


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"invalid commit message: {exc}", file=sys.stderr)
        return 1
    # The grader runs the entrypoint with /output mounted; allow an
    # override so the same file can be exercised locally without it.
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)}-char commit message to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
