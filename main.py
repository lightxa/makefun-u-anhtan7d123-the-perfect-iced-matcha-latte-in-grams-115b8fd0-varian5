#!/usr/bin/env python3
"""Write one iced matcha latte recipe in grams to /output/entry.txt."""

ENTRY = (
    "One glass, scale out: sift 4g ceremonial matcha into a bowl. "
    "Add 45g water at 75\u00b0C and whisk in fast W strokes for 20 seconds "
    "until glossy foam forms, no clumps. Fill a glass with 100g ice, "
    "pour in 140g cold milk and 12g sugar syrup, stir once. Slowly pour "
    "the matcha over the back of a spoon so it layers green on white. "
    "Tip: keep water at 70-80\u00b0C; hotter scorches matcha bitter, "
    "colder leaves it gritty. Stir before drinking."
)


import os


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 500
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
