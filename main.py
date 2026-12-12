"""Write the one-line recipe entry to /output/entry.txt.

The dish is cacio e pepe: black pepper, pecorino romano, spaghetti.
The trick is order and heat control -- toast the pepper first, then
whisk the cheese with starchy spaghetti water off the heat so it
melts into a silk cream instead of clumping, and fold the hot
spaghetti through it. Quantities are exact so the line is cookable
as written: 2 tsp pepper, 100g cheese, 1/2 cup water, 200g pasta.
"""

import os

ENTRY = (
    "Toast 2 tsp black pepper 60 seconds, off heat whisk 100g "
    "pecorino romano with 1/2 cup starchy spaghetti water into a "
    "silk cream, fold in 200g hot spaghetti."
)

MAX_CHARS = 160  # hard gate from the bounty rules
MIN_CHARS = 1


def main() -> None:
    if not MIN_CHARS <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} characters")
    if not ENTRY.strip():
        raise ValueError("entry must not be only white space")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
