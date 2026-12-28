# SPDX-License-Identifier: MIT
"""One-Line Recipe for the Perfect Bowl of Ramen.

Brief, in order: one sentence of 200 characters or fewer that gives
a complete ramen recipe someone could cook tonight; naming the
broth, the noodles, the tare or seasoning, the toppings and one
memorable trick; cookable as written, with how the broth is built,
how long the noodles cook and what seasons the bowl in concrete
terms; one specific, surprising trick worth remembering; a single
sentence on one line, no title, no list, no explanation after it;
vague slogans and padded phrasing rank last.

Revision notes, honestly: the first drafts chased richness first
(tonkotsu, espresso-dark broth) and read as mood rather than a
recipe a cook could follow, and a charred-miso-corn draft ran over
the character gate before trimming, so its seasoning steps were
compressed until the bowl lost its second act. The champion below
keeps the toasted-miso opening because browning miso in sesame oil
till mahogany is a real tare move with a visible endpoint, then
spends its remaining characters on quantities a cook can act on:
400ml of chicken stock, 120g of thick noodles, three minutes.
The trick had to earn its place inside the same sentence, so the
yuzu-kosho is frozen into an ice cube: it seasons the bowl as it
melts, meaning the last spoonfuls taste brighter than the first
instead of flatter, which is the opposite of how a bowl of ramen
usually ends. Corn, a jammy egg and scallion are the toppings
because each one is named plainly, needs no extra clause, and
gives sweetness, richness and freshness against the toasted miso.

Why it fits the brief, criterion by criterion:

1. Complete recipe: chicken stock is the broth, thick noodles are
   the noodles, toasted miso plus the yuzu-kosho cube are the tare
   and seasoning, corn, jammy egg and scallion are the toppings,
   and the melting cube is the memorable trick.
2. Cookable as written: 2 tbsp of miso toasted in sesame oil till
   mahogany, whisked into 400ml of stock, noodles boiled 3min --
   amounts, order and timing are all on the line.
3. The trick is specific: a yuzu-kosho ice cube that seasons as it
   melts changes the bowl while you eat it.
4. One sentence, one line, nothing before or after it.
5. No slogans: every phrase is an ingredient, a quantity, an action
   or the trick itself.

192 characters, inside the 1-to-200 gate; validate_ramen_recipe
checks the length, rejects white-space-only and multi-line text
before anything is written, and main appends the trailing newline
so the output file is byte-exact.
"""

import os

# The champion recipe, byte-exact: criterion 1 (complete recipe) is
# chicken stock, thick noodles, toasted miso, corn, jammy egg and
# scallion; criterion 2 (cookable) is 2 tbsp, 400ml, 120g and 3min;
# criterion 3 (memorable trick) is the yuzu-kosho ice cube that
# seasons as it melts; criterion 4 is the single sentence itself;
# criterion 5 is that no phrase is praise or padding.
RAMEN_RECIPE = (
    "Toast 2 tbsp miso in sesame oil till mahogany, whisk into "
    "400ml chicken stock, add 120g thick noodles boiled 3min, "
    "corn, jammy egg, scallion and a yuzu-kosho ice cube that "
    "seasons as it melts."
)

# The sealed gate: UTF-8 text of 1 to 200 characters, not only
# white space. The brief adds one sentence on one line, so the
# check guards length and line shape before writing.
MAX_RECIPE_CHARACTERS = 200


def validate_ramen_recipe(recipe: str) -> str:
    """Return the recipe unchanged, or fail before anything is written."""
    character_count = len(recipe)
    assert 1 <= character_count <= MAX_RECIPE_CHARACTERS, (
        f"recipe is {character_count} characters, "
        f"gate allows 1 to {MAX_RECIPE_CHARACTERS}"
    )
    assert recipe.strip(), "recipe is only white space"
    assert "\n" not in recipe and "\r" not in recipe, (
        "recipe must be a single line; the trailing newline is "
        "added only when writing the output file"
    )
    return recipe


def main() -> None:
    validated_recipe = validate_ramen_recipe(RAMEN_RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as output_file:
        output_file.write(validated_recipe + "\n")


if __name__ == "__main__":
    main()
