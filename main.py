"""Write the one-line sick-day excuse entry to /output/entry.txt."""

import os

ENTRY = (
    "Sorry, I can't come in — I'm so sick I put toothpaste on my toast "
    "and only noticed at the minty crunch."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
