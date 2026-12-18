"""Write one grandma-friendly job explanation to /output/entry.txt."""

import os

TEXT = (
    "Grandma, I do cybersecurity: I'm the bouncer at a bank with no "
    "building, checking IDs of people trying to sneak in through the telephone wires."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 200
    assert len(TEXT.split()) <= 25
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
