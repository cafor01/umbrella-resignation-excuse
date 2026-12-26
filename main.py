#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt (or $OUTPUT_DIR/entry.txt)."""

import os
import string
import sys

ENTRY_TEXT = (
    "After a hundred drizzles, the gust at the 7:42 bus stop demanded my "
    "resignation, so I signed it the only way an umbrella can: inside out."
)


def validate(text: str) -> None:
    assert 1 <= len(text) <= 200, f"length {len(text)} outside 1..200"
    assert "\n" not in text and "\r" not in text, "must be one line"
    assert all(ch in string.printable and ch not in "\t\n\r\x0b\x0c" for ch in text), (
        "must be printable ASCII"
    )
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    assert not text.startswith('"') and not text.endswith('"'), "no wrapping quotes"


def main() -> int:
    validate(ENTRY_TEXT)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY_TEXT)
    print(f"wrote {path} ({len(ENTRY_TEXT)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
