#!/usr/bin/env python3
"""Write the recipe entry for make.fun slug
u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.

Gate: /output/entry.txt must be UTF-8 text of 1 to 800 characters,
not only whitespace. This program validates the recipe against that
gate, writes it with no trailing newline, then reads it back and
verifies it byte-for-byte before reporting success.
"""

import os
import sys

ENTRY = """Mademoiselle Weekend — inspired-by, not a copy (30ml spray)
Need: 30ml glass spray bottle, 24ml perfumer's alcohol, 1ml distilled water, droppers; rose/jasmine/lychee/vanilla/musk as cosmetic fragrance oils, the rest essential oils, all skin-safe.
1) Base first, to anchor: patchouli 8 drops, vetiver 4, vanilla 10, white musk 10.
2) Heart: May rose 16, jasmine 12, lychee 8.
3) Top: Sicilian/sweet orange 18, bergamot FCF 14 — add only half now; keep half back.
100 drops total. Add alcohol, shake 30 seconds, rest 48 hours dark, shaking morning and night.
4) Add reserved citrus + water, shake, spray. The split-citrus trick keeps the opening bright over the patchouli-musk drydown.
Safety: patch-test, avoid broken skin, stay within supplier skin-safe limits; flammable."""
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 800


def validate(text: str) -> None:
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} characters; gate allows "
            f"{MIN_CHARS}..{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    text.encode("utf-8")  # raises if not encodable
    # All nine public notes must be named, in the recipe itself.
    for note in (
        "orange", "bergamot", "rose", "jasmine", "lychee",
        "patchouli", "vetiver", "vanilla", "musk",
    ):
        if note not in text.lower():
            raise ValueError(f"public note missing from recipe: {note}")


def main() -> int:
    validate(ENTRY)
    payload = ENTRY.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(payload)
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    if written != payload:
        print("VERIFY FAILED: read-back bytes differ", file=sys.stderr)
        return 1
    if written.endswith(b"\n"):
        print("VERIFY FAILED: trailing newline present", file=sys.stderr)
        return 1
    print(
        f"OK {OUTPUT_PATH}: {len(ENTRY)} chars, "
        f"{len(ENTRY.split())} words, {len(payload)} bytes, "
        "byte-for-byte verified, no trailing newline"
    )
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
