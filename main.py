# SPDX-License-Identifier: MIT
"""The bed's excuse: write the one-liner to /output/entry.txt.

Gate: UTF-8, exactly one line, 1-280 characters, bed's voice.
Screened from 28 variants (see VARIANTS.md): stock gravity and
five-more-minutes lines were cut; the fitted sheet is specific.
"""

import os

MAX_CHARS = 280
ENTRY = (
    "It's not me, it's the fitted sheet \u2014 it finally stayed on all "
    "four corners all night and refuses to let its only success story "
    "walk away."
)


def entry_text() -> str:
    text = " ".join(ENTRY.split())
    assert "\n" not in text, "exactly one line"
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert "fitted sheet" in text, "bed-specific detail is the joke"
    assert text.endswith("success story walk away."), "twist lands last"
    return text


def main() -> None:
    text = entry_text()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)


if __name__ == "__main__":
    main()
