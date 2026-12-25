"""One-line miso-lime ramen recipe writer.

The whole entry is a single cookable sentence: measured broth and tare,
timed noodles and egg, named toppings, and one finishing trick.
"""

import os
from pathlib import Path

TEXT = (
    "Simmer 500ml chicken broth with ginger 10 min, whisk 2 tbsp miso, "
    "1 tsp soy and chili oil as tare, boil fresh noodles 2 min, top with "
    "6½-min egg and scallions, grate frozen lime zest over all."
)


def main() -> None:
    """Write the recipe as exactly one line to the output directory."""
    line = TEXT + "\n"
    if (
        not TEXT
        or TEXT != TEXT.strip()
        or "\n" in TEXT
        or TEXT.count(".") != 1
        or not TEXT.endswith(".")
        or len(line) > 200
    ):
        raise ValueError("recipe must be one sentence, one line, <=200 chars")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
