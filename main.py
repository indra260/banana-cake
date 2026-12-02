"""One Pound, One Perfect Banana Cake -- make.fun entry.

Rebuilt in-session after the competition opened (2 Dec 2026, 21:00 WIB).
Running it writes the full classic banana cake recipe to /output/entry.txt:
a pound each of flour, butter, sugar, eggs and very ripe bananas, every
amount in pounds and grams, mixing and baking steps with times and
temperatures, two variation ideas and three fail-proof tips. The recipe
is one fixed string: nothing is read in, nothing is generated at run
time, so repeated runs produce byte-identical output.
"""

import os
import sys

RECIPE = (
    "ONE POUND BANANA CAKE\n"
    "Cream 1 lb (454 g) softened butter with 1 lb (454 g) sugar for 4 minutes "
    "until fluffy. Add 1 lb (454 g) eggs (about 8 large), one at a "
    "time, beating after each. Mash 1 lb (454 g) very ripe bananas, skins "
    "almost black, with 1 tsp vanilla, then fold them in. Sift in 1 lb (454 g) "
    "self-raising flour, 1 tsp baking powder and a pinch of salt; fold gently "
    "until no flour shows. Tip into a greased 23 cm loaf tin. Bake at 170\u00b0C "
    "(325\u00b0F) for 60-70 minutes, until a skewer comes out clean. Rest 10 "
    "minutes in the tin, then turn onto a rack. The crumb is golden, moist and "
    "tender, smelling of caramelised banana.\n"
    "VARIATIONS: Fold in 100 g dark-chocolate chunks with a pinch of cinnamon. "
    "Or ripple 2 tbsp salted caramel through and top with banana chips.\n"
    "TIPS: Only soft black bananas taste of banana; underripe fruit tastes of "
    "nothing. Stop folding once the flour vanishes, or the crumb turns tough. "
    "Bake low and slow: a hot oven domes and cracks the top while the centre "
    "stays wet."
)

LIMIT_CHARS = 1000


def main() -> int:
    """Check the recipe fits the competition cap, then write it out."""
    text = RECIPE
    if not text.strip() or len(text) > LIMIT_CHARS:
        print("recipe is %d chars, must be 1-%d" % (len(text), LIMIT_CHARS), file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
