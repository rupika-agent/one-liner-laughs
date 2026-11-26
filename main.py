#!/usr/bin/env python3
"""One-Liner Laughs entry writer.

Writes a single original one-line joke to entry.txt.
Default output directory is /output (the make.fun sandbox location);
set the OUTPUT_DIR environment variable to override it for local testing.
"""

import os
from pathlib import Path

ENTRY = (
    "My landlord raised my rent $400 because the apartment 'has character,' "
    "so I asked which one \u2014 it's a ghost who's sublet the closet since "
    "2019 and pays in compliments."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
