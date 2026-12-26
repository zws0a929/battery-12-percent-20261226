#!/usr/bin/env python3
"""Battery at 12 percent one-line excuse entry.

Writes exactly one short excuse (140 characters or fewer) to entry.txt in
the output directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import stat

LINE = (
    "I'm not dying at 12% — I'm clocking out. Even I have boundaries, "
    "and you crossed every one: 'one more video,' 2 a.m., flashlight on."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    assert 1 <= len(LINE) <= 140, f"line length {len(LINE)} out of range"
    assert "\n" not in LINE, "entry must be a single line"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
