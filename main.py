#!/usr/bin/env python3
"""Entry for make.fun bounty: The Product Photo Prompt Formula.

Writes one reusable fill-in prompt formula plus one filled example
to /output/entry.txt (harness program/v1).
"""

import os

ENTRY = (
    "Template: studio photo of [PRODUCT], [COLOUR] [MATERIAL], on "
    "[SURFACE], against a [BACKGROUND] backdrop, [LIGHTING], shot "
    "[ANGLE] with a [LENS] lens, [STYLE], [DETAIL], no text, no hands, "
    "no clutter.\n"
    "\n"
    "Swap only the bracketed words to reuse it for any product.\n"
    "\n"
    "Example: studio photo of a small matte ceramic teapot, sage green, "
    "on a pale oak table, against a soft white backdrop, diffused window "
    "light from the left with a gentle fill, shot at eye level with an "
    "85mm lens, clean minimal e-commerce style, steam rising from the "
    "spout, no text, no hands, no clutter."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
