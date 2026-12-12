"""One-line entry: a 3-ingredient home recipe that tastes expensive.

Candidate field considered on appetite, specificity and cookability:
smashed Parmesan potatoes, caramel bananas with cinnamon, crackling
chickpeas over whipped tahini, charred cauliflower with dates, and
charred corn with Parmesan. The chicken line won the internal
tournament: a cheap cut, an exact cold-pan rendering trick, a timed
honey-soy glaze, and a lacquered, crackling result that reads as
fine dining while needing no oil or salt beyond the three named
ingredients (the skin supplies the fat, the soy the seasoning).
"""

import os

LINE = (
    "Skin-on chicken thighs, honey, soy sauce: skin-down in cold pan, "
    "12 min untouched, flip, honey-soy glaze 2 min to mahogany "
    "lacquer\u2014crackling skin, juicy meat."
)

INGREDIENTS = ("chicken thighs", "honey", "soy sauce")


def validate(line):
    """Enforce the sealed gate: one line, 1-160 characters, 3 ingredients."""
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 160, f"entry is {len(line)} characters"
    lowered = line.lower()
    for ingredient in INGREDIENTS:
        assert ingredient in lowered, f"missing ingredient: {ingredient}"
    return line


def main():
    line = validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)
    print(f"characters: {len(line)}")


if __name__ == "__main__":
    main()
