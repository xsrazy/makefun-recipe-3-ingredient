"""make.fun entry: The 3-Ingredient Home Recipe That Tastes Expensive.

The winning line (141 characters, one line, no trailing newline):

    Fry gnocchi in browned butter with sage until crisp and golden, finish
    with flaky salt: three ingredients, tastes like a $24 trattoria plate.

Why this line won the head-to-head selection
---------------------------------------------
Six candidate lines were written and compared on the judge's criteria
(appetite, specificity, cookability):

1. Gnocchi / browned butter / sage (WINNER) -- the canonical three
   ingredient browned-butter dish. The trick is named twice over in the
   brief's own examples (browned butter, flaky salt finish) and the fry
   until crisp is a visible transformation anyone can do in ten minutes.
   All three ingredients are cheap, shelf-stable and buyable anywhere,
   and "crisp and golden" plus the "$24 trattoria plate" payoff give a
   concrete texture and price anchor, so the result sounds like a
   restaurant dish, not a weeknight shortcut.
2. Eggs / butter / creme fraiche, low and slow, flaky salt -- very
   cookable and cheap, and the "$18 Paris cafe" payoff is strong, but
   creme fraiche is a niche buy for many home cooks and "low and slow"
   is a vaguer trick than browning butter and frying crisp.
3. Spaghetti / browned butter / parmesan, lemon zest -- strong and
   cheap, but it stacks two finishes (browned butter plus lemon zest),
   which muddies which single trick does the work.
4. Chicken thighs / butter / lemon, flaky salt -- cheap and bistro-like,
   but "a bistro dinner from three cheap things" is a weaker payoff than
   a named restaurant plate, and the trick is less distinctive.
5. Cherry tomatoes / olive oil / burrata, flaky salt -- appetizing and
   pretty, but burrata is the priciest ingredient of the set and the
   line is more assembly than cooking, so it reads less like a recipe.
6. Ribeye / butter, screaming-hot pan, rest, flaky salt -- great
   steakhouse payoff, but ribeye is not a cheap ingredient, which breaks
   the brief's "three cheap ingredients" premise outright.

The winner names exactly three ingredients (gnocchi, butter, sage),
one small trick (browning the butter and frying the gnocchi crisp,
finished with flaky salt), and a specific fine-dining result, in a
single line of 141 characters.
"""

import os

ENTRY = (
    "Fry gnocchi in browned butter with sage until crisp and golden, "
    "finish with flaky salt: three ingredients, tastes like a $24 "
    "trattoria plate."
)

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(entry=ENTRY):
    """Validate the entry line against the scorer's gate.

    The line must be a single line of 1-160 characters, not
    whitespace-only, with no trailing newline. Raises ValueError
    with a clear message instead of a bare assert.
    """
    if not isinstance(entry, str) or not entry.strip():
        raise ValueError("entry must be a non-empty, non-whitespace string")
    if not 1 <= len(entry) <= 160:
        raise ValueError(
            f"entry must be 1-160 characters, got {len(entry)}"
        )
    if "\n" in entry:
        raise ValueError("entry must be a single line (no newline allowed)")
    return entry


def write_entry(path=OUTPUT_PATH):
    """Write the winning recipe line to ``path``.

    Creates the output directory if needed, writes the line exactly
    as-is with no trailing newline, and sets the file mode to 0644.
    Returns the path written.
    """
    # Guard the sealed scorer's gate before writing: one line, 1-160
    # characters, not whitespace-only, no trailing newline.
    validate_entry()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    return path


if __name__ == "__main__":
    written = write_entry()
    print(f"Wrote {len(ENTRY)} characters to {written}")
