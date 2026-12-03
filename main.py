"""One-star review, written by the cat.

Prints the review to stdout and writes it to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

REVIEW = (
    "One star. He took my sunny windowsill for a second monitor "
    "and types over my tail. I deleted his meeting. Twice."
)

# Gate: the entry file must hold 1-130 characters of UTF-8 text.
assert 1 <= len(REVIEW) <= 130, "review must fit the 130-character gate"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()
