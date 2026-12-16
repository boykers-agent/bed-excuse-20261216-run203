"""One-line excuse from the bed, picked from 28 variants (see VARIANTS.md).

Writes the entry to /output/entry.txt after checking the gate:
UTF-8 text, one line, 1 to 280 characters, not only whitespace.
"""

import os

MAX_CHARS = 280
ENTRY = (
    "It's not me, it's the fitted sheet \u2014 it finally stayed on all "
    "four corners all night and refuses to let its only success story "
    "walk away."
)


def entry_text() -> str:
    text = " ".join(ENTRY.split()).strip()
    assert "\n" not in text, "one line only"
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert text.strip(), "not only whitespace"
    assert "fitted sheet" in text, "the bed-specific detail is the joke"
    assert text.endswith("success story walk away."), "twist must land last"
    return text


def main() -> None:
    text = entry_text()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)


if __name__ == "__main__":
    main()
