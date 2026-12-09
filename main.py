"""Your Cat's One-Line Review of Your Life Choices — make.fun entry.

Writes the cat's one-line review to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Deterministic, standard library only, no network.
Gate (kit competition.yaml): entry.txt must be UTF-8 text of 1 to 199
characters, one line, not only white space.

The review: a cat judges its human — up till 3 a.m. running a Shopify
store and AI side hustles, chasing money from strangers and robots,
while the food bowl sits empty. Feline verdict delivered in the classic
review format, with the cat's own remedy: sleeping on the keyboard.
The pergola detail is the human's actual trade; "begging robots" is
the AI side hustle as the cat sees it.
"""

import os
from pathlib import Path

ENTRY = (
    "Two stars. My human stays up till 3 a.m. selling pergolas to "
    "strangers and begging robots for money, yet somehow the food "
    "bowl is still empty. I slept on his keyboard. He calls it support."
)


def main() -> None:
    # The kit's gate refuses any entry over 199 characters, so fail loudly
    # here instead of shipping an invalid line.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, gate is 1-199"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only white space"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
