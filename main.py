# SPDX-License-Identifier: MIT
"""Write the one-line excuse this entry ships for the make.fun bounty."""

import os
from pathlib import Path

EXCUSE = (
    "It works on my machine, where 9 undocumented fixes, "
    "4 lucky environment variables and 1 file I am afraid to open "
    "hold it together; anything else in the README would be superstition."
)


def output_path() -> Path:
    """Resolve the artifact path from the harness environment."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    base = Path(configured) if configured else Path("/output")
    return base / "entry.txt"


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
