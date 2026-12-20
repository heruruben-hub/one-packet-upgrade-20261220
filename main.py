#!/usr/bin/env python3
"""Write the one-sentence instant-noodle upgrade entry.

The competition allows at most 180 characters, so the entry is validated
before writing: it must be non-empty, within the limit, and a single
sentence (no line breaks) so the output file stays exactly one line.
"""

import os

ENTRY = (
    "Bloom sliced garlic and chili flakes in hot oil in your bowl, pour over "
    "the noodles and broth, and the smoky, fragrant heat turns every slick "
    "strand restaurant-rich."
)


def validate_entry(entry: str) -> None:
    """Raise AssertionError if *entry* breaks the competition rules."""
    assert entry.strip(), "entry must not be empty or only whitespace"
    assert 1 <= len(entry) <= 180, f"entry must be 1-180 chars, got {len(entry)}"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"


def main() -> None:
    validate_entry(ENTRY)

    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        fallback = os.path.join(os.getcwd(), "out", "entry.txt")
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        with open(fallback, "w", encoding="utf-8") as f:
            f.write(ENTRY)
        output_path = fallback

    print(f"Wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()
