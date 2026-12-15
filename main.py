"""The Fridge Texts at 3AM — make.fun entry.

Writes the one line a fridge would text its owner at 3am to
/output/entry.txt (UTF-8, 1-160 chars, stdlib only).
"""

import os

TEXT = (
    "3am. You opened me, stared at the light like it owed you "
    "answers, and left with nothing. The pickles are still there."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
