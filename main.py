#!/usr/bin/env python3
"""The umbrella's excuse for vanishing in the rain, in its own voice.

The joke stacks three concrete umbrella grievances -- opened indoors
(bad luck), three ribs bent by the wind, and being blamed for wet shoes
anyway -- before the retirement punchline: it did not vanish, it quit
and moved into a taxi trunk, the classic place umbrellas are left.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I didn't vanish — I retired to a taxi trunk after you opened me "
    "indoors, let the wind bend three of my ribs, and still blamed me "
    "for the puddle in your shoes."
)


def self_check(text: str) -> None:
    """Fail closed unless the entry passes the bounty gate."""
    text.encode("utf-8", errors="strict")
    if not text.strip():
        raise ValueError("entry must be non-blank")
    if len(text) < 1 or len(text) > 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "http://" in text or "https://" in text:
        raise ValueError("entry must not contain a link")
    if text.lstrip().startswith(("- ", "* ", "1. ")):
        raise ValueError("entry must not be a list item")
    # One excuse, one breath: a single terminal period, no extra
    # sentence-ending punctuation that would split it in two.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be one sentence ending in a period")
    if any(mark in text for mark in "!?"):
        raise ValueError("entry must not contain '!' or '?'")


def main() -> int:
    self_check(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
