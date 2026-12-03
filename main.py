#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth -- entry writer.

Writes exactly one sentence -- a brutally honest, slightly unpopular
truth about everyday life -- to entry.txt in the output directory
the grader provides through MAKEFUN_OUTPUT_DIR.
"""

import os
import sys

ENTRY = "You don't lack time, you just keep choosing comfort and calling it being busy."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
