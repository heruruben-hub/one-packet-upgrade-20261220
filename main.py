#!/usr/bin/env python3
"""Write the one-sentence instant-noodle upgrade entry."""

import os

ENTRY = (
    "Bloom sliced garlic and chili flakes in hot oil in your bowl, pour over "
    "the noodles and broth, and the smoky, fragrant heat turns every slick "
    "strand restaurant-rich."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry must be 1-180 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"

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
