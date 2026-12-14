"""Taste of Home: One Line, One Trick.

The trick: eggs fried separately in smoking-hot oil get lacy, crisp
edges, and folding them back into jammy tomatoes only at the very
end keeps them silky instead of letting them turn soupy.
"""

import os

LINE = (
    "Tomato-and-egg stir-fry: fry the eggs in smoking oil until the "
    "edges lace and crisp, then fold them back into jammy tomatoes "
    "at the very end so they stay silky, not soupy."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH):
    """Write the one-line entry to path, creating its directory."""
    if "\n" in LINE or LINE != LINE.strip():
        raise ValueError("entry must be a single line without padding")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    return LINE


def main():
    line = write_entry()
    print(line)


if __name__ == "__main__":
    main()
