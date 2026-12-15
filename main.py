"""Sage-mug studio recipe: a reusable product-photo prompt in two lines."""

from pathlib import Path

SAGE_MUG_FORMULA_LINES = (
    "FORMULA: [product], [material/color], centered on [seamless background], "
    "[surface], lit by [key light] + [fill], shot at [angle] with [lens], "
    "[aperture], [white balance], [style], soft shadow, true color, "
    "no props/hands/text, square crop, ultra-detailed.",
    "EXAMPLE: matte sage ceramic mug, centered on warm ivory seamless backdrop, "
    "pale oak surface, large softbox camera-left + white bounce fill, "
    "45° three-quarter view, 85mm lens, f/8, 5500K, calm Scandinavian "
    "e-commerce style, soft shadow, true color, no props, hands or text, "
    "square crop, ultra-detailed.",
)
STUDIO_WORD_CEILING = 119


def joined_studio_text() -> str:
    return "\n".join(SAGE_MUG_FORMULA_LINES)


def validate_studio_recipe(text: str) -> None:
    if len(text.split()) > STUDIO_WORD_CEILING:
        raise ValueError("studio recipe exceeds its word ceiling")
    if "FORMULA:" not in text or "EXAMPLE:" not in text:
        raise ValueError("studio recipe lost a required label")
    if "soft shadow, true color" not in text or "square crop" not in text:
        raise ValueError("studio recipe lost a finishing instruction")
    if "\t" in text or any(ord(ch) < 32 and ch != "\n" for ch in text):
        raise ValueError("studio recipe contains a tab or control character")


def emit_studio_recipe() -> None:
    text = joined_studio_text()
    validate_studio_recipe(text)
    output_dir = Path("/output")
    if output_dir.is_dir():
        (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    else:
        print(text)


if __name__ == "__main__":
    emit_studio_recipe()
