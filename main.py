# SPDX-License-Identifier: MIT
"""Write one funny excuse from a phone dying at 1% battery."""

import os

ENTRY = (
    "Dave, plug me in and I'll forget your 312 open tabs; leave me at 1% "
    "and I'll tell Mom you read her text at 9:04."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
