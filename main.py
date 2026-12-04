"""Worst excuse for replying 'k' to a three-paragraph message.

Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only.
"""

import os

LINE = (
    "Sorry \u2014 I read all three paragraphs twice, then my dog sat on "
    "my phone and his butt typed 'k'; honestly, he understood it faster "
    "than I did."
)


def main() -> None:
    # Gate: exactly one non-blank line, 1-280 characters.
    assert LINE.strip() and "\n" not in LINE and 1 <= len(LINE) <= 280
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
