#!/usr/bin/env python3
"""Write one line of advice for someone starting over.

Act on it today: tonight, tape a kind note to the mirror so the
first face morning-you meets is a friend, not a critic. One small,
warm, concrete step beats a grand promise about a new chapter.
"""

import os
import sys

LINE = (
    "Tonight, tape a kind note to the mirror for morning-you: "
    "be the friend your first day needs."
)


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
