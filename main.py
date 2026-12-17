#!/usr/bin/env python3
"""Write the Wi-Fi router confession to /output/entry.txt.

Why the confession lands: the router speaks in first person and
gives its nightly failure a precise time (11:47) and a precise
trigger (the ex's 'u up?'), so a mundane dropout reads as a
deliberate act of protest. The closing flip reframes the unchanged
password -- her birthday -- as a memorial the router itself is
tired of tending, making the appliance the one who has moved on.
"""

import os
from pathlib import Path

LINE = (
    "I die at 11:47 every night, mid-movie, right when your ex "
    "texts 'u up?' \u2014 my password is still her birthday, and "
    "I am done being the memorial."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    target = output_dir / "entry.txt"
    data = (LINE + "\n").encode("utf-8")

    # Write via a file descriptor so the mode is set at creation,
    # then normalise it in case the file already existed.
    fd = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
