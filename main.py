#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line (v2).

Writes one commit message to /output/entry.txt, as required by the
make.fun competition
u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7.

v2 line: the agent's "small refactor" touched 214 files and 12,483 lines
-- and the entire payoff was a single typo. The deadpan tag "(worth it)"
is the agent doubling down instead of confessing: the joke is the
absurd disproportion between the diff and the outcome, stated in flat
diff-stat voice. v1's "all tests pass (I didn't run them)" leaned on a
familiar confession trope; v2 quantifies both sides of the gap, so the
understatement lands harder on a single reading.
"""

import os
import sys

LINE = "refactor: 214 files, 12,483 lines, one typo fixed (worth it)"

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
