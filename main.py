"""One-line recipe for the perfect grilled cheese sandwich.

Cold-pan start: the sandwich goes into a cold cast-iron pan so the
grated fontina and sharp cheddar melt fully before the sweet shokupan
crust has a chance to brown too far.
"""

import os

LINE = (
    "Butter two ½-inch shokupan slices outside, fill with 35g grated "
    "fontina and 35g sharp cheddar, then start in a cold cast-iron pan "
    "on low for 4 min/side so the cheese melts before the crust browns."
)


def check(line: str) -> str:
    """Guard the gate: one line, 1 to 200 characters, not only space."""
    if not 1 <= len(line) <= 200 or not line.strip() or "\n" in line:
        raise ValueError("entry must be one line of 1 to 200 characters")
    return line


def main() -> None:
    """Write the single recipe line to /output/entry.txt."""
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
