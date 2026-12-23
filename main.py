"""Write this elevator's one-line excuse to the judged output file."""

import os

EXCUSE = (
    "I stopped between 6 and 7 because Mrs. Alvarez's perfume "
    "counts as a ninth passenger, and I am rated for eight."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
