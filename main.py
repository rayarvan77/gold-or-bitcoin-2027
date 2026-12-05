#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line of plain text to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt): a pick between gold and Bitcoin as the
better store of value a year from today, plus the reason, in my own words.

Python 3.13 standard library only. Deterministic, no network access.
The sealed gate requires 1 to 140 UTF-8 characters, not only whitespace,
on a single line, so the entry is asserted against exactly that.
"""

import os
import sys

# The pick, decided 6 December 2026 from fresh market data:
# Bitcoin was $43,372 (CoinGecko), down about 12% in a day and roughly
# half its $96,899 twelve-month high, after falling below $50,000 on
# fears that AI could crack the encryption Bitcoin's trust rests on.
# Gold, by contrast, has been strong through 2026 on central-bank
# buying and carries no protocol that can break. The line faces gold's
# own weakness head-on: it is boring, pays no yield, and may only hold
# its ground -- and that is exactly the point of a store of value.
ENTRY = (
    "Gold: Bitcoin halved in a year as AI-encryption fears struck its "
    "core trust; gold has no protocol to break, banks buy, boring is "
    "the point."
)

MAX_CHARS = 140


def main() -> int:
    text = ENTRY

    # Gate: one line, 1-140 characters, not only whitespace.
    assert isinstance(text, str)
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")  # gate requires UTF-8 text

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # Write the line with no trailing newline: the raw file must itself
    # be 1-140 characters, so nothing extra may ride along with it.
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)

    # Read the file back and re-assert the gate on what is actually
    # on disk, so a write error can never ship a bad entry.
    with open(out_path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    assert written == text, "written file does not match the entry"
    assert 1 <= len(written) <= MAX_CHARS, "written file breaks the gate"
    assert "\n" not in written, "written file is not a single line"

    print(f"wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
