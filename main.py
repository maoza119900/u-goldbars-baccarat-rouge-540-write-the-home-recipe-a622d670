"""Write the Baccarat Rouge 540 home recipe to entry.txt.

Fixed recipe string, no time / randomness / network / file reads.
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt),
UTF-8, no trailing newline.
"""

import os

RECIPE = """Baccarat Rouge 540 at Home — a DIY Eau de Parfum (10 ml, about 20%)

Inspired by the published notes — saffron and jasmine up top, amberwood and ambergris in the heart, fir balsam, cedar, cane sugar, Ambroxan and oakmoss underneath — this is an original home blend, not the commercial formula. It chases the same warm, airy, sweet-woody glow: bright saffron, white flowers, and a long sugared-amber drydown.

YOU WILL NEED
A 10 ml dark-glass spray bottle, a small funnel, and perfumer's alcohol (190-proof / SDA 40B). From a perfumery supplier (Eden Botanicals, Perfumer's Apprentice, Creating Perfumes, or similar): saffron absolute, jasmine sambac absolute, amberwood, Ambroxan, ambergris tincture (or ambrette seed as a vegan stand-in), fir balsam absolute, cedarwood Virginia oil, oakmoss absolute (low-atranol, IFRA-compliant), and ethyl maltol for the cane-sugar sweetness. Pre-dilute saffron, Ambroxan, amberwood and oakmoss to 10% in perfumer's alcohol first — they are very strong.

THE BLEND (about 44 drops = 2 ml of concentrate)
Base — fir balsam absolute 5 drops; cedarwood Virginia 6 drops; oakmoss absolute 10% 2 drops; Ambroxan 10% 6 drops; ambergris tincture 3% 4 drops.
Heart — amberwood 10% 4 drops; jasmine sambac absolute 10 drops.
Top — saffron absolute 10% 3 drops.
Sweetness — ethyl maltol 10% 4 drops.
Then top up with perfumer's alcohol to 10 ml (about 8 ml). Shake well.

METHOD
Add the base notes first, then the heart, then the top, then the ethyl maltol, adding the alcohol last. Cap, shake for a full minute, and label the bottle with the date.

MACERATION
Rest 4-6 weeks in a cool, dark cupboard (2 weeks minimum), shaking every few days. The saffron softens, the sugar-amber base rounds out, and the harsh alcohol edge fades. If the blend looks cloudy, chill it overnight and filter through a coffee filter.

TO WEAR AND KEEP
Spray 2-3 times on warm skin (wrists, neck) and let it dry — do not rub. It wears 6-8 hours. Store in its dark bottle away from heat and light; use within 12 months. Patch-test on one spot first, and never apply the undiluted absolutes neat."""

# Self-imposed length gate: the requirements publish no numeric
# character limit for entry.txt, only that the recipe be short.
# 800-2500 keeps it short yet complete.
MIN_CHARS = 800
MAX_CHARS = 2500

# Every public note from the brief must appear in the recipe.
REQUIRED_NOTES = (
    "saffron",
    "jasmine",
    "amberwood",
    "ambergris",
    "fir balsam",
    "cedar",
    "cane sugar",
    "Ambroxan",
    "oakmoss",
)


def main():
    assert MIN_CHARS <= len(RECIPE) <= MAX_CHARS, (
        "recipe is %d characters, outside %d-%d"
        % (len(RECIPE), MIN_CHARS, MAX_CHARS)
    )
    missing = [n for n in REQUIRED_NOTES if n not in RECIPE]
    assert not missing, "recipe is missing public notes: %s" % ", ".join(missing)
    assert not RECIPE.endswith("\n"), "no trailing newline allowed"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
