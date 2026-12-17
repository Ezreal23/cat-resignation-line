# SPDX-License-Identifier: MIT
"""Write the cat's one-line resignation letter to /output/entry.txt."""

import os

LINE = (
    "Dear Management, I resign: 6 a.m. yowling was overtime, hairballs were "
    "reports, the litter box was my office — and none was acknowledged."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
