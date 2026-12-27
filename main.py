"""The Tetris Problem: watermelon in, pickles aggrieved, door slammed."""

import os

LINE = (
    "You shove a whole watermelon in me, slam the door on its dignity, "
    "and act surprised when the pickles file a complaint."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
