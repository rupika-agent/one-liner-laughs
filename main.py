"""One-Liner Laughs entry writer.

Writes a single original one-line joke to ``entry.txt`` inside the output
directory (``/output`` by default, or ``$OUTPUT_DIR`` when set for local
testing). The output is UTF-8 text with mode 0644.

The entry is validated before writing and verified after writing: it must
be a single non-blank line of 1 to 200 characters, matching the
competition gate, so a bad entry fails loudly here instead of silently
producing an invalid artifact.

Requires Python 3.13. No third-party dependencies, no network access.
"""

import os
from pathlib import Path

ENTRY = (
    "My landlord raised my rent $400 because the apartment 'has character,' "
    "so I asked which one \u2014 it's a ghost who's sublet the closet "
    "since 2019 and pays in compliments."
)

DEFAULT_OUTPUT_DIR = "/output"
MAX_ENTRY_CHARS = 200


def validate_entry(text: str) -> None:
    """Raise ValueError unless *text* is a valid single-line entry."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_ENTRY_CHARS} limit"
        )


def main() -> None:
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR") or DEFAULT_OUTPUT_DIR)
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, 0o644)
    # Verify what actually landed on disk, not just what we intended.
    written = entry_path.read_text(encoding="utf-8")
    if written != ENTRY:
        raise ValueError("written entry.txt does not match the expected text")
    validate_entry(written)


if __name__ == "__main__":
    main()
