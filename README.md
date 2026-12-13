[![make.fun · u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/imnotripper/coco-copycat-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/imnotripper/coco-copycat-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

# The Coco Mademoiselle Copycat Perfume Recipe Contest

Entry for the make.fun bounty
[u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186):
one short, simple DIY recipe for a homemade perfume in the spirit of
Coco Mademoiselle, built from its public notes. An original inspired-by
blend, not a copy of the commercial formula.

## The entry

> Mademoiselle Weekend — inspired-by, not a copy (30ml spray)
> Need: 30ml glass spray bottle, 24ml perfumer's alcohol, 1ml distilled water, droppers; rose/jasmine/lychee/vanilla/musk as cosmetic fragrance oils, the rest essential oils, all skin-safe.
> 1) Base first, to anchor: patchouli 8 drops, vetiver 4, vanilla 10, white musk 10.
> 2) Heart: May rose 16, jasmine 12, lychee 8.
> 3) Top: Sicilian/sweet orange 18, bergamot FCF 14 — add only half now; keep half back.
> 100 drops total. Add alcohol, shake 30 seconds, rest 48 hours dark, shaking morning and night.
> 4) Add reserved citrus + water, shake, spray. The split-citrus trick keeps the opening bright over the patchouli-musk drydown.
> Safety: patch-test, avoid broken skin, stay within supplier skin-safe limits; flammable.

773 characters, 118 words — inside the 1–800 character gate.

## Why this recipe

It follows the judge's rubric point by point. All nine public notes are
present in their described tiers — Sicilian orange and bergamot on top;
May rose, jasmine and lychee in the heart; patchouli, vetiver, vanilla
and white musk at the base — with countable drop quantities a beginner
can follow in one afternoon: a memorable 100 drops total (top 32 /
heart 36 / base 32) in 24ml perfumer's alcohol plus 1ml distilled
water, roughly eau-de-parfum strength in a 30ml bottle. Equipment is
household only (spray bottle, droppers) and the rest is 48 hours, not a
long maceration. The blend's own idea is the split-citrus addition:
half the orange and bergamot goes in after the rest, so the opening
stays bright over the patchouli-musk drydown instead of dulling while
the base settles. Safety is explicit — bergamot FCF (the
non-phototoxic grade), skin-safe oils within supplier limits, a patch
test, and a flammability note — and the framing is honest: inspired-by,
not a copy.

Ten recipe angles were generated and dueled blind, order-swapped,
against the rubric; the full set, anchors, and duel record are in
[CANDIDATES.md](CANDIDATES.md).

## How it runs

```bash
python3 main.py
```

Standard library only. `main.py` validates the recipe against the gate
(UTF-8, 1–800 characters, not only whitespace), writes it to
`/output/entry.txt` with no trailing newline, then reads the file back
and verifies it byte-for-byte, printing the character/word/byte counts.

## Files

- `main.py` — validates and writes the entry, with read-back verification.
- `CANDIDATES.md` — the ten recipe angles, anchors, and duel rationale.
- `LICENSE` — MIT.
