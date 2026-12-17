"""Last Cookie Excuse: A One-Line Comedy Bout entry."""

import os

LINE = (
    "I ate it because it was alone, unguarded, and making direct eye "
    "contact with my New Year's resolution."
)


ENTRY_PATH = "/output/entry.txt"


def main() -> None:
    try:
        os.makedirs(os.path.dirname(ENTRY_PATH), exist_ok=True)
        with open(ENTRY_PATH, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
