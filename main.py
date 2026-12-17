#!/usr/bin/env python3
"""Write the router's one-line confession to /output/entry.txt."""

import os

# Revised after pairwise re-check: "mid-movie" makes the worst-moment /
# survived-your-movie-nights grudge explicit (criterion 2) without
# slowing the two-second read; "memorial" stays the strongest last word.
LINE = (
    "I die at 11:47 every night, mid-movie, right when your ex texts "
    "'u up?' — my password is still her birthday, and I am done being "
    "the memorial."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
