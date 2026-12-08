#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single warm, witty sentence (max 280 characters) to
/output/entry.txt for make.fun's "One sentence that makes a stranger
smile" bounty.
"""

import os
from pathlib import Path

ENTRY = "If smiles were currency, the one you just gave a stranger would buy the whole street lunch \u2014 keep the change."


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert ENTRY.count(".") + ENTRY.count("!") + ENTRY.count("?") <= 1, (
        "entry must be a single sentence"
    )
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
