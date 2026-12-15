"""One-line entry for make.fun: The Fridge Texts at 3AM."""
import os

LINE = '3:00 AM — Fridge: you opened me twice, took nothing, and left the light on like I work here. The cheese saw everything. Shut the door, go to bed.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
