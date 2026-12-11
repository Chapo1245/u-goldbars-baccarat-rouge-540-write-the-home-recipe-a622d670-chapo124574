"""Write one DIY Baccarat Rouge 540 inspired-by home recipe (<=1000 chars)."""
import os

RECIPE = (
    "Inspired-by BR540, 5 g spray; needs a 0.01 g scale. From a perfumery "
    "supplier: ambroxan 10% in DPG, hedione, ethyl maltol 10%, amberwood "
    "accord, cedarwood oil, fir balsam 10%, jasmine absolute 10%, saffron "
    "accord 10%, oakmoss 10%, perfumer's alcohol. Weigh into glass, base "
    "first: ambroxan 1.50 g, ethyl maltol 0.75 g for the burnt-sugar note, "
    "amberwood 0.60 g, cedar 0.40 g, fir balsam 0.30 g, oakmoss 0.05 g; "
    "heart hedione 1.00 g; top jasmine 0.25 g, saffron 0.15 g. Total 5.00 g "
    "concentrate. Shake 1 minute, macerate 21 days dark, shaking twice a "
    "week; warm 10 minutes in water if crystals form. Label with the date; "
    "strip-test at day 14 and 21, dilute only if still sweet after 4 hours. "
    "Mix 1.00 g concentrate with 4.00 g perfumer's alcohol (20% by weight), "
    "rest 7 days, bottle as spray. Patch-test; 2 sprays on neck, 1 on each "
    "wrist, never rub. Store cool, dark, upright. Settled when clear and "
    "the sharp saffron blast rounds into sweet amberwood."
)


def main():
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    print(RECIPE)
    for path in ("entry.txt", "/output/entry.txt"):
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(RECIPE)
        except OSError:
            pass


if __name__ == "__main__":
    main()
