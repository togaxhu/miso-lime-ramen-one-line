#!/usr/bin/env python3
"""One-line miso ramen recipe, written out for scoring."""
import os
from pathlib import Path

TEXT = (
    "Simmer 500ml chicken stock, ginger, garlic, 3 shiitake 10 min; "
    "off heat whisk 1 tbsp miso, 1 tsp soy, 1 tsp chilli oil, cook "
    "fresh noodles 90 sec, top 6.5-min egg, scallions, squeeze lime "
    "over fat."
)


def build_text() -> str:
    """Return the one-line recipe, guarding the 200-char gate.

    The trailing newline is counted too, so the file the gate reads
    stays inside the limit, not just the sentence itself.
    """
    if not TEXT.strip() or "\n" in TEXT:
        raise ValueError("recipe must be one non-empty line")
    text = TEXT + "\n"
    if len(text) > 200:
        raise ValueError(f"entry text is {len(text)} chars, over the 200 limit")
    return text


def main() -> None:
    text = build_text()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
