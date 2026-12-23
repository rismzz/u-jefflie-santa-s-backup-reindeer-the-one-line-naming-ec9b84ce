#!/usr/bin/env python3
"""Santa's Backup Reindeer: The One-Line Naming Contest.

program/v1 gate: UTF-8 text of 1 to 160 characters written to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic, stdlib only.
The name inverts Rudolph's famous nose: Randolph is regular-nosed,
second-string, and compensates with night vision and a headlamp.
"""

import os

LINE = (
    "Randolph the Regular-Nosed Reindeer: Rudolph's backup, "
    "no glow, just night vision and a headlamp."
)

assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
assert "\n" not in LINE
assert "Randolph" in LINE and "backup" in LINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
