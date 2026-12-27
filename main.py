"""First Day Off in 47 Drizzles — one-sentence umbrella excuse entry.

Writes the single entry sentence to /output/entry.txt (falling back to
./entry.txt when /output is not writable, for local runs) and prints it.
"""

import os

ENTRY = (
    "After 47 drizzles, a winter left dripping in your trunk, and being lent "
    "to your cousin as 'the cheap one,' I saw that sideways gust outside "
    "your interview and took my first day off."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
