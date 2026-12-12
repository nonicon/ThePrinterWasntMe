#!/usr/bin/env python3
"""The Printer Wasn't Me - a one-line Wi-Fi excuse.

Writes the entry line to entry.txt in the output directory. The grader
mounts that directory at /output; MAKEFUN_OUTPUT_DIR (or OUTPUT_DIR)
stands in for it when running locally:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py

Built on the standard library alone, with no network access and fully deterministic output.
"""

import os
from pathlib import Path

# The excuse, in the router's own voice: long uptime, too many devices,
# a blinking amber light, and the final injustice of being rebooted
# for the printer's sins.
LINE = (
    "I kept 38 devices online for 412 days, amber light blinking, "
    "and you rebooted me because the printer wouldn't print. "
    "The printer. Wasn't. Me."
)


def output_dir() -> Path:
    """Return the directory the entry file belongs in."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR"
    )
    return Path(configured) if configured else Path("/output")


def main() -> None:
    """Validate the line against the gate and write it out."""
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    assert "\n" not in LINE, "entry must be a single line"
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
