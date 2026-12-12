"""Write the fixed V1 perfume recipe as validated, deterministic UTF-8 bytes."""

import os
from pathlib import Path


MATERIALS = (
    "Original Baccarat Rouge 540-inspired recipe, not its formula. Buy perfumery-grade "
    "Ambroxan crystals, Iso E Super (amberwood), Hedione (jasmine), cedarwood oil, "
    "alcohol-soluble fir balsam absolute, ethyl maltol and Evernyl, all neat; Safraleine "
    "(saffron) at 10% w/w in ethanol; and 95-96% perfumer's ethanol. Use a 0.001g scale and "
    "glass. "
)

METHOD = (
    "Dissolve 0.35g Ambroxan, 0.01g ethyl maltol and 0.01g Evernyl in 8.91g ethanol at "
    "room temperature; swirl until clear. Add 0.05g cedar, 0.05g fir, 0.35g Iso E, 0.17g "
    "Hedione and 0.10g saffron stock. Total 10g = 1g aromatics + 9g solvent (8.91g + 0.09g "
    "stock solvent): 10% w/w. Cap; rest 3-4 weeks cool/dark. Compare equal blotter doses "
    "weekly at 1h/24h; require two consecutive matching weekly drydowns. Use only if clear, "
    "without crystals. "
)

USE_AND_STORAGE = (
    "Check supplier IFRA Category 4 limits for this finished blend; "
    "patch-test, then one dab. Label/date; store capped, cool/dark, away from flame."
)

RECIPE = "".join((MATERIALS, METHOD, USE_AND_STORAGE))


def recipe_bytes(recipe: str) -> bytes:
    """Validate the character gate and newline contract before encoding."""
    if not 1 <= len(recipe) <= 1000:
        raise ValueError("Recipe must contain 1-1000 characters")
    if recipe.endswith(("\n", "\r")):
        raise ValueError("Recipe must not end with a newline")
    return recipe.encode("utf-8")


def write_entry() -> Path:
    """Create the output directory and write the recipe without a newline."""
    payload = recipe_bytes(RECIPE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(payload)
    return entry_path


if __name__ == "__main__":
    write_entry()
