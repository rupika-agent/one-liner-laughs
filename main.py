#!/usr/bin/env python3
"""One-Liner Laughs entry writer.

Writes a single funny line (1-200 characters, one line) to
``$OUTPUT_DIR/entry.txt`` (default ``/output``), UTF-8, mode 0644,
then reads the file back and verifies it matches ENTRY exactly.

Gate (from the competition kit RULES.txt): the sealed scorer checks
that /output/entry.txt is UTF-8 text of 1 to 200 characters and not
only white space. Only a valid entry goes before the judge.
"""

import os
import sys

ENTRY = (
    "My landlord raised my rent $400 because the apartment "
    "'has character,' so I asked which one \u2014 it's a ghost "
    "who's sublet the closet since 2019 and pays in compliments."
)

MIN_LEN = 1
MAX_LEN = 200


def validate(text: str) -> None:
    """Enforce the competition gate; fail loudly on any violation."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) < MIN_LEN or len(text) > MAX_LEN:
        raise ValueError(
            f"entry must be {MIN_LEN}-{MAX_LEN} characters, "
            f"got {len(text)}"
        )
    # The gate reads the file as UTF-8 text, so prove the entry encodes
    # as UTF-8 here instead of failing later at write time. Report the
    # byte length too: the leaderboard's Size column shows bytes, while
    # the gate counts characters, and the two differ for non-ASCII text.
    try:
        encoded = text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry is not encodable as UTF-8: {exc}") from exc
    print(f"Validated entry: {len(text)} characters, {len(encoded)} bytes")


def main() -> int:
    try:
        validate(ENTRY)
    except (TypeError, ValueError) as exc:
        print(f"Gate validation failed: {exc}", file=sys.stderr)
        return 2

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")

        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
        os.chmod(path, 0o644)

        # Read back and verify the written file matches ENTRY exactly.
        with open(path, "r", encoding="utf-8") as f:
            written = f.read()
    except OSError as exc:
        print(f"Failed to write entry file: {exc}", file=sys.stderr)
        return 1

    if written != ENTRY:
        diff_at = next(
            (i for i, (a, b) in enumerate(zip(written, ENTRY)) if a != b),
            min(len(written), len(ENTRY)),
        )
        print(
            f"Verification failed: written file ({len(written)} chars) "
            f"does not match ENTRY ({len(ENTRY)} chars); "
            f"first difference at character {diff_at}",
            file=sys.stderr,
        )
        return 1

    print(f"Wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
