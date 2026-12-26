"""Frico Skirt Shokupan: one-line grilled cheese recipe entry.

Writes the single recipe line to entry.txt inside the output directory:
$OUTPUT_DIR when the environment sets it, otherwise /output (the path the
grader reads). The line is written as UTF-8 with no trailing newline, so
the file holds exactly the recipe and nothing else.

Before anything is written the line is checked against the gate the
competition publishes -- UTF-8 text of 1 to 200 characters on one line --
plus the stricter shape this entry promises: no carriage return, line
feed or tab anywhere, no leading or trailing padding, and a UTF-8
round-trip that returns the identical string. After writing, the file
is read back and asserted byte-for-byte, so a short or padded write can
never slip through silently.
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
FORBIDDEN = ("\r", "\n", "\t")


def check_gate(line: str) -> bytes:
    """Validate the recipe line and return its exact UTF-8 payload."""
    if not 1 <= len(line) <= MAX_LENGTH:
        raise ValueError(f"recipe is {len(line)} characters, gate is 1-{MAX_LENGTH}")
    if len(line) != EXPECTED_LENGTH:
        raise ValueError(f"recipe is {len(line)} characters, expected {EXPECTED_LENGTH}")
    for mark in FORBIDDEN:
        if mark in line:
            raise ValueError(f"recipe contains forbidden character {mark!r}")
    if line != line.strip():
        raise ValueError("recipe has leading or trailing padding")
    if not line.strip():
        raise ValueError("recipe is only white space")
    payload = line.encode("utf-8")
    if payload.decode("utf-8") != line:
        raise ValueError("recipe does not survive a UTF-8 round-trip")
    return payload


def output_dir() -> Path:
    """Return where entry.txt belongs for this run."""
    chosen = os.environ.get("OUTPUT_DIR", "").strip()
    return Path(chosen) if chosen else Path("/output")


def main() -> None:
    payload = check_gate(RECIPE)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_bytes(payload)
    written = target.read_bytes()
    if written != payload:
        raise IOError(f"read-back mismatch: wrote {len(payload)} bytes, read {len(written)}")
    if len(written.decode("utf-8")) != EXPECTED_LENGTH:
        raise IOError("read-back is not exactly 188 characters")


if __name__ == "__main__":
    main()
