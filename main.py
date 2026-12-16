"""Write one inspired-by Mahogany Teakwood candle recipe card."""

import os

RECIPE = (
    "Mahogany Teakwood inspired-by, my original blend from its public "
    "notes only: one 200g kitchen candle.\n"
    "Weigh: 180g soy-coconut wax; 20g fragrance, a 10% load: 7g mahogany, "
    "6g black teakwood, 4g dark oak, 3g frosted lavender oils. "
    "One CD-12 cotton wick (about 1g) for a 75mm, 240ml jar.\n"
    "1) Stick the wick centred in the clean jar and warm the jar, "
    "so the pour does not pull away in wet spots.\n"
    "2) Melt the wax in a bain-marie to 82°C, never direct heat. "
    "Off heat at 71°C, stir in the three wood oils for 2 full minutes.\n"
    "3) At 63°C stir in the lavender last: the frosted top note flashes "
    "off hottest, so it goes in coolest. Pour slowly at 60°C down the "
    "wick, tap out bubbles, centre the wick with a clothespin.\n"
    "4) Cool undisturbed 24 hours, trim, lid, and cure 14 days; "
    "soy needs the wait or the scent throw stays thin.\n"
    "First burn, let the melt pool reach the glass (about 3h) or it "
    "tunnels. Safety: trim to 6mm before every burn; never burn past "
    "4h or below 12mm of wax left."
)


def main():
    assert 1 <= len(RECIPE) <= 1000, "recipe must fit the 1000-char gate"
    assert RECIPE.strip(), "recipe must not be blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
