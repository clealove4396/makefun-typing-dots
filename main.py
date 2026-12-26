"""Entry for: Typing Dots, Then Nothing: The One-Liner Contest

Writes the one-line entry to /output/entry.txt (113 of at most 140 characters).
Falls back to ./output/entry.txt only where /output cannot be created (local runs).
"""

import os

# One personal detail carries the scene: two fortune cookies saved for
# good news that never arrives, so eating both is the surrender.
# The punchline then shrinks the rejection to tiny print, twice over.
ENTRY = (
    "I watched the dots quit, then ate both fortune cookies I'd saved "
    "for our good news—rejected twice, in tiny print."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = os.path.join("/output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
