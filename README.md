# The Product Photo Prompt Formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/danielhutapea36/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b-entry-v2/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/danielhutapea36/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b-entry-v2/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

Entry for the make.fun bounty **"The Product Photo Prompt Formula"**
(`u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b`).

## What it does

`main.py` (Python 3.13, no dependencies) writes one text to
`/output/entry.txt`: a reusable fill-in prompt formula plus one filled
example that turns any small product into a studio-quality e-commerce
photo — 564 characters, 93 words, inside the gate (1–780 characters,
under 120 words).

## The formula

Every photographic decision is a slot, so a seller fills it in without
guessing:

- `[PRODUCT]` — the item itself
- `[COLOUR]` and `[MATERIAL]` — what it looks like
- `[SURFACE]` — what it sits on
- `[BACKGROUND]` — the backdrop
- `[LIGHTING]` — the light setup
- `[ANGLE]` — the camera angle
- `[LENS]` — the lens
- `[STYLE]` — the look (e.g. clean minimal e-commerce)
- `[DETAIL]` — one lifelike touch (e.g. steam, a highlight)

A short reuse line states the rule plainly: swap only the bracketed
words and the formula works for any product — nothing else is rewritten.

The filled example resolves every slot into a scene that could actually
be shot: a small matte ceramic teapot, sage green, on a pale oak table,
soft white backdrop, diffused window light from the left, eye level,
85mm lens, steam rising from the spout.

## Decisions

- **One template, one example, nothing else.** The judge weighs
  reusability first, so the entry spends its word budget on slots and a
  concrete example instead of extra explanation.
- **Negative constraints in the template** ("no text, no hands, no
  clutter") travel into every filled prompt, keeping AI output clean
  for a store listing.
- **Plain words, no jargon.** A seller can paste the template into an
  image tool today and get a plausible studio shot.

## Story / sources

Composed from scratch in this session from the published competition
brief (template + example, every photographic decision a slot, under
120 words) and the kit's `RULES.txt` gate. No other entry or draft was
read or copied. The teapot example is an original scene chosen because
ceramics show colour, material, surface and light in one small product.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: repeated runs produce byte-identical output.
