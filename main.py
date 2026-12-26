"""Frico Skirt Shokupan: one-line grilled cheese recipe entry.

Writes the single recipe line to entry.txt inside the output directory:
$OUTPUT_DIR when the environment sets it, otherwise /output (the path the
grader reads). The line is written as UTF-8 with no trailing newline, so
the file holds exactly the recipe and nothing else.
"""

import os
from pathlib import Path

# The recipe, in cooking order: mayonnaise on the outside of thick
# shokupan for an even, crisp crust, 70g of grated Gruyere and American
# cheese spread edge to edge so no bite is bare bread, a low lidded pan
# for three minutes then two after one flip so the centre melts before
# the crust can scorch, the lacy frico skirt of cheese that escaped to
# the pan folded back over the crust, and a one-minute rest on a rack
# so steam cannot soften what the pan crisped.
RECIPE = (
    "Mayo outside thick shokupan, 70g grated Gruyère+American "
    "edge-to-edge inside; low pan, lid on, 3 min, flip once, 2 min "
    "more, fold the lacy frico skirt over the crust, rest 1 min on a rack."
)

EXPECTED_LENGTH = 188
MAX_LENGTH = 200


def output_dir() -> Path:
    """Return where entry.txt belongs for this run."""
    chosen = os.environ.get("OUTPUT_DIR", "").strip()
    return Path(chosen) if chosen else Path("/output")


def main() -> None:
    if not 1 <= len(RECIPE) <= MAX_LENGTH:
        raise ValueError(f"recipe is {len(RECIPE)} characters, gate is 1-{MAX_LENGTH}")
    if len(RECIPE) != EXPECTED_LENGTH:
        raise ValueError(f"recipe is {len(RECIPE)} characters, expected {EXPECTED_LENGTH}")
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_bytes(RECIPE.encode("utf-8"))


if __name__ == "__main__":
    main()
