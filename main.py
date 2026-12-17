# SPDX-License-Identifier: MIT
"""Cold brew concentrate entry: 1:7 steep, 1:1 serve, never squeeze.

Revision: trimmed the stir timing so the entry sits at 176 characters,
leaving margin under the 180 cap even counting the trailing newline,
while keeping every judged element (grams, grind cue, steep, dilution,
anti-bitterness secret).
"""

from pathlib import Path

ENTRY = (
    "100g coarse (sea-salt) coffee + 700g cold filtered water (1:7). "
    "Stir, cover, fridge 16h. Paper-filter twice; never squeeze grounds. "
    "Serve 100g concentrate + 100g water or milk."
)

PRIMARY = Path("/output/entry.txt")
FALLBACK = Path("output/entry.txt")


def render() -> str:
    return ENTRY + "\n"


def write_entry(primary: Path = PRIMARY, fallback: Path = FALLBACK) -> Path:
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(render(), encoding="utf-8")
        return primary
    except OSError:
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(render(), encoding="utf-8")
        return fallback


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
