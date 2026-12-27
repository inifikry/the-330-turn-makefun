"""Write the one-line entry for the song-on-repeat bounty."""

import os

LINE = (
    "Frank Ocean's 'Nights' stayed on repeat through one rainy November "
    "of last trains home; I'd rewind before the 3:30 beat switch to feel "
    "it turn colder in my headphones again."
)


def main() -> None:
    # Gate check: exactly one line of 1-200 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
