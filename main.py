#!/usr/bin/env python3
"""One Funny Line — writes the entry line to /output/entry.txt.

Deterministic: the entry is a fixed string; the program only validates it
(1-200 characters per the bounty gate, not whitespace-only, UTF-8, single
line) and writes it with no trailing newline.
"""
import os

ENTRY = "My divorce lawyer billed me for 4 hours of silence during which he sat across from my wife and watched her eat 12 consecutive shrimp cocktails."

MAX_CHARS = 200


def validate_entry(text):
    """Fail loudly locally if the entry would fail the bounty gate."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry length {len(text)} out of gate range 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry is whitespace only")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    text = validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
