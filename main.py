#!/usr/bin/env python3
"""One-line warning label for the box of a human being.

Writes exactly one line of plain text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Stdlib only, no arguments, no network, no randomness,
no wall-clock time.
"""

import os

# The joke's angle: the universal self-sabotaging sleep loop — humans fuel
# themselves with caffeine, complain all day about being exhausted, and
# then voluntarily stay up far too late consuming content about the very
# rest they are avoiding. True for almost everyone, and it reads exactly
# like a warning you would print on the box.
LABEL = (
    "WARNING: Runs on coffee, complains about being tired, then stays up "
    "until 2 a.m. watching videos about sleeping better."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LABEL + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
