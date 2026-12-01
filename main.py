#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl (variant 3).

A Thai tom yum upgrade of a single pack of instant noodles: sour, hot
and fragrant. The one sharp idea, beyond the usual cheese slice and soy
sauce, is acid and aroma instead of more salt: lemongrass perfumes the
broth while it simmers, lime juice goes in off the heat so the sour
stays bright, and chilli paste gives the broth body. The egg is fried
Thai style, lacy crisp edges with a runny yolk, so it tops the bowl
instead of disappearing into it. Prawns, cherry tomatoes and bean
sprouts keep the bowl light and crunchy; nothing goes soggy.

Writes the recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt). Pure standard library, deterministic, no network
at runtime, no clock, no randomness.
"""

import os


# The entry: one concrete bowl, every amount exact, every step timed.
ENTRY = (
    "Tom yum: one pack, sour, hot. Acid and aroma, not salt: "
    "lemongrass scents the broth, lime wakes it up, chilli paste adds "
    "body.\n"
    "\n"
    "BROTH BOOST: 1 lemongrass stalk; 1 tbsp Thai chilli paste; "
    "1 tbsp fish sauce; half a lime, juiced; 1 tsp sugar. PROTEIN: 60 g "
    "prawns, peeled. VEG: 4 cherry tomatoes; 30 g bean sprouts. EGG: "
    "1 egg. TOPPINGS: 1 tsp chilli flakes, a lime wedge, coriander.\n"
    "\n"
    "METHOD: boil 500 ml water, lemongrass in, simmer 2 min. Noodles "
    "and sachet in, 2 min. Prawns, tomatoes in, 90 sec until pink. "
    "Bean sprouts, last 30 sec. Off heat, stir in chilli paste, "
    "fish sauce, lime juice, sugar. Fry the egg, 1 tbsp hot oil, "
    "2 min, edges crisp, yolk runny. Top: egg, chilli flakes, "
    "coriander, lime wedge.\n"
    "\n"
    "SWAPS: vegetarian, 60 g tofu cubes for the prawns, plus 1 tsp "
    "soy sauce. Creamy, halve chilli paste, add 2 tbsp coconut milk.\n"
    "\n"
    "TIPS: lime juice off the heat, sour stays bright. Noodles 30 sec "
    "under packet time, they finish in the broth. Bean sprouts last, "
    "crunch stays."
)


def entry_is_valid(text: str) -> bool:
    """Kit gate: UTF-8 text of 1 to 1000 characters, not only whitespace."""
    if not text or text.strip() == "":
        return False
    if not 1 <= len(text) <= 1000:
        return False
    text.encode("utf-8")
    return True


def write_entry() -> str:
    """Write ENTRY to <output dir>/entry.txt and return the path."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    return path


def main() -> None:
    if not entry_is_valid(ENTRY):
        raise SystemExit("entry fails the 1-1000 character gate")
    path = write_entry()
    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
