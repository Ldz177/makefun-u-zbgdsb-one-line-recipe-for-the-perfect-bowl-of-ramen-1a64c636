"""One-line ramen recipe entry: writes the final line to /output/entry.txt.

The trick is 1/2 tsp yuzu kosho hidden under the noodles: the rich
tonkotsu turns bright in the last bites. 190 chars, single sentence.
"""

import os

ENTRY = (
    "Pressure-cook pork bones and ginger 90 minutes for milky tonkotsu, "
    "add 2 tbsp shoyu tare, hide 1/2 tsp yuzu kosho under 90-second "
    "noodles, chashu, ajitama, scallions, last bites turn bright."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
