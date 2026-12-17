#!/usr/bin/env python3
"""Write the one-line entry for the make.fun grandma-job bounty."""

import os

LINE = (
    "I'm a cloud engineer, renting companies attic space in the sky "
    "for their photo albums and fixing the roof when it leaks."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
