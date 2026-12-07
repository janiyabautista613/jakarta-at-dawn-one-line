#!/usr/bin/env python3
"""Jakarta at Dawn: One Line.

Writes a single line about Jakarta at dawn to entry.txt.
SPDX-License-Identifier: MIT
"""

import os

LINE = (
    "The call to prayer threads the kampung rooftops as ojek headlights "
    "stitch the harbour haze, and Jakarta wakes one kettle, one engine at a time."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
