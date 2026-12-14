"""Entry: phone battery at 3% sums up your choices, 25 words max.

One specific ordinary detail does the work: the sunset video
nobody will ever watch again.
"""
import os

TEXT = (
    "Three percent left, and you spent me on the flashlight, "
    "the maps, and filming a sunset you'll never watch again."
)


def main():
    # Word cap, not character cap: 25 words or fewer.
    assert "\n" not in TEXT and len(TEXT.split()) <= 25, len(TEXT.split())
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
