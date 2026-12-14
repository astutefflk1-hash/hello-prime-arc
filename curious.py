"""Print a random strange-but-true fact."""

import random

FACTS = [
    "Honey found in ancient Egyptian tombs was still edible.",
    "Octopuses have three hearts and blue blood.",
    "A day on Venus is longer than a year on Venus.",
    "Bananas are berries, but strawberries are not.",
    "Some fireflies flash in sync across a whole forest.",
    "Sharks existed before trees did.",
    "Wombat poop is cube-shaped.",
]


def main() -> None:
    print(random.choice(FACTS))


if __name__ == "__main__":
    main()
