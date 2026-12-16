"""Write the fridge's 3am text to the entry file."""

import os

LINE = (
    "Maya, it's 3:04. You opened me four times hoping the leftover rice "
    "had become something else. It has not. Neither have you."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
