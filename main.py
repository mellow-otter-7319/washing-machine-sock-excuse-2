# SPDX-License-Identifier: MIT
"""Write one funny line, spoken by the washing machine, to /output/entry.txt."""

import os

LINE = (
    "I kept your left grey sock, the one with the loose elastic, because "
    "after six years of your 2 a.m. quick-wash gym-clothes marinades, "
    "I finally charged rent."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
