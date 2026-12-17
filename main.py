#!/usr/bin/env python3
"""Entry point for the router-confession submission.

Running this script produces the single required output file.
"""

from pathlib import Path

CONFESSION = "I die at 11:47 every night, mid-movie, right when your ex texts 'u up?' — my password is still her birthday, and I am done being the memorial."


def emit() -> Path:
    destination_dir = Path("/output")
    destination_dir.mkdir(parents=True, exist_ok=True)

    destination = destination_dir / "entry.txt"
    payload = CONFESSION.encode("utf-8") + b"\n"
    destination.write_bytes(payload)
    destination.chmod(0o644)
    return destination


if __name__ == "__main__":
    emit()
