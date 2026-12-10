#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe (make.fun bounty).

Writes one DIY inspired-by recipe (from the scent's public notes) to
/output/entry.txt. The recipe is a fixed text: a 25% parfum-oil blend in a
10 ml roller bottle, 50 drops of concentrate (2.5 ml) topped up with 7.5 ml
of fractionated coconut oil, macerated 28 days. All amounts add up:
50 drops x 0.05 ml = 2.5 ml; 2.5 ml / 10 ml = 25%. The output is
deterministic: the same recipe text on every run.
"""

import os

RECIPE = """Baccarat Rouge 540 — Home Parfum Oil (inspired-by blend from the public notes, not the commercial formula)

Blend in a 10 ml dark-glass roller bottle, base notes first: fir balsam absolute 7 drops, cedarwood oil 8, sugar cane absolute 4, ambroxan 10% dilution 5, oakmoss absolute 2. Then the heart: amberwood 8 drops, ambergris tincture 5. Finish with the top: saffron absolute 3 drops — saffron is potent, more turns medicinal — and jasmine absolute 8. That is 50 drops = 2.5 ml of concentrate (1 drop ≈ 0.05 ml). Top up with 7.5 ml fractionated coconut oil: 10 ml at 25% strength, no alcohol. Cap, roll to mix, and macerate 28 days in the dark, rolling the bottle every few days. It is ready when a dab on skin smells warm and rounded, the balsam sweetness settled into the amberwood. Roll 1–2 drops on pulse points; oil sits close to skin and lasts longer. Store cool and dark; use within 12 months. Materials from perfumery suppliers online (Perfumer's Apprentice, Eden Botanicals)."""


def main() -> None:
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, must be 1-1000"
    for out_dir in ("/output", "output"):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            print(f"wrote {path} ({len(text)} chars)")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
