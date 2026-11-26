"""The Robot Vacuum's Funniest Excuse — entry program (program/v1).

Writes the entry line to /output/entry.txt and prints it.
"""

ENTRY = "My sensors logged that dust as load-bearing, so I backed away slowly. I am a vacuum, not a demolition crew."

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    import os

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


def main() -> None:
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
