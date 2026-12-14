"""Write the prompt-formula entry for the make.fun bounty."""

import os

ENTRY = (
    "Template: Studio product photo of [PRODUCT], [COLOR/FINISH], centered on "
    "[BACKGROUND: seamless matte white/pastel], [ANGLE: 45° three-quarter/front/top-down], "
    "[LENS: 85mm, f/8], [LIGHTING: large softbox left, white bounce right, soft shadow], "
    "[STYLE: clean e-commerce, true color, sharp label, no props/text/hands], "
    "square crop, generous margin.\n"
    "Example: Studio product photo of a matte sage ceramic mug, centered on a seamless "
    "warm-white background, 45° three-quarter angle, 85mm f/8, large softbox left with "
    "white bounce right and soft shadow, clean e-commerce style, true color, sharp "
    "detail, no props or text, square crop."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 780, f"entry must be 1-780 characters, got {len(ENTRY)}"
    assert len(ENTRY.split()) < 120, f"entry must be under 120 words, got {len(ENTRY.split())}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
