"""BTC Tomorrow: The Sharpest One-Line Call entry.

Writes a single-sentence BTC/USD close call for tomorrow to
/output/entry.txt: an exact level, the catalyst behind it, and the
close that would void the call.
"""

import os

CALL = (
    "BTC closes tomorrow at $98,640: thin Sunday books hit a $1.4B "
    "short-liquidation shelf above $97,500, squeezing shorts; "
    "a close under $96,900 voids it."
)


def main() -> None:
    # Gate: one line of UTF-8 text, 1-160 characters, nothing else.
    assert 1 <= len(CALL) <= 160, len(CALL)
    assert "\n" not in CALL
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(CALL)


if __name__ == "__main__":
    main()
