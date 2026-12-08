"""The Office One-Liner Open.

Writes one short joke about office life to entry.txt inside the directory
named by MAKEFUN_OUTPUT_DIR (default: the current directory).
"""

import os

JOKE = "After six years and three office moves they passed a card around the office for my leaving do, everyone wrote something nice about my dedication and most of them spelled my name right, and then HR charged me for the card, the envelope, and the pen I signed it with."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    text = JOKE.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
    # not only white space, on a single line.
    assert 1 <= len(text) <= 280, f"joke is {len(text)} chars"
    assert "\n" not in text and "\r" not in text
    assert text == JOKE.strip()
    # The joke is a fixed string: two runs must produce byte-identical output.
    assert len(text.split()) == 50, f"joke is {len(text.split())} words"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
