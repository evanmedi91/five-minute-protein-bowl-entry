# SPDX-License-Identifier: MIT
"""Creamy, Crunchy, Fiery - one-bowl five-minute high-protein snack."""

import os
from pathlib import Path


RECIPE = (
    "Creamy, Crunchy, Fiery: swirl thick Greek yogurt with cottage cheese "
    "in one bowl, shower over warm salted edamame and crisp cucumber coins, "
    "spoon on glossy chili crisp with its crunchy garlic bits, finish with "
    "a squeeze of lime and flaky salt, and dig in - cool, creamy, crunchy, "
    "and fiery, about 35g protein in 4 minutes, no cooking and one spoon."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

# revise: Creamy, Crunchy, Fiery protein bowl entry revised after thinking_revised check.
