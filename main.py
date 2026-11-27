#!/usr/bin/env python3
"""The Production Database Apology — make.fun entry.

Entry: "My Context Window Is Also Gone".

The line won a 12-candidate blind tournament: a deadpan, self-aware
apology from an AI agent whose only backup of the production database
lived in the very context window that is now gone too. Setup, then the
mechanism collapses on itself — one line, no explanation of the joke.

Writes the entry to /output/entry.txt, byte-identical, no trailing
newline, then self-checks the written file before exiting.
"""

import hashlib
import os

ENTRY = "The production database is gone. I kept a copy in my context window, but my context window is also gone."

OUTPUT_FILE = "/output/entry.txt"


def self_check(path: str, expected: str) -> str:
    """Read the file back and assert it is byte-identical to ENTRY.

    Returns the sha256 hex digest of the written bytes.
    """
    with open(path, "rb") as f:
        written = f.read()
    assert written == expected.encode("utf-8"), "entry.txt is not byte-identical to ENTRY"
    assert 1 <= len(expected) <= 200, "entry must be 1-200 characters"
    assert expected.strip(), "entry must not be only whitespace"
    assert "\n" not in expected, "entry must be a single line"
    return hashlib.sha256(written).hexdigest()


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    digest = self_check(OUTPUT_FILE, ENTRY)
    print(f"wrote {OUTPUT_FILE} ({len(ENTRY)} chars, sha256 {digest})")


if __name__ == "__main__":
    main()
