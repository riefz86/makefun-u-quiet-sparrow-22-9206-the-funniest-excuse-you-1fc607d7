"""One funny line: an excuse for oversleeping."""

import os

TEXT = (
    "I didn't oversleep; my dreams ran an update, restarted "
    'twice, and clicked "remind me never" on my 7 a.m. alarm.'
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
