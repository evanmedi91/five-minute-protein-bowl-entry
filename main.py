"""Creamy, Crunchy, Fiery -- writes the entry text to /output/entry.txt."""
import os

TEXT = 'Greek yogurt + cottage cheese swirl, thawed edamame, chili crisp, cucumber dice, lemon squeeze, toasted seeds: creamy, crunchy, fiery, ~35g protein in 4 minutes.'
LIMIT = 180


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    assert 1 <= len(TEXT) <= LIMIT and TEXT.strip() and "\n" not in TEXT
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
