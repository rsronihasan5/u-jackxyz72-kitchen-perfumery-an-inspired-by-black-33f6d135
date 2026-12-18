"""Kitchen Perfumery: Black Opium-inspired recipe entry.

Writes one UTF-8 text (1-1000 chars) to $OUTPUT_DIR/entry.txt,
defaulting to /output/entry.txt. Standard library only.
"""
import os
import re
import sys

ENTRY = "Black Opium-inspired perfume, 30g beginner batch (about 35ml)\nWeigh on a 0.1g kitchen scale into a clean dark glass bottle:\n24.0g perfumer's alcohol (190-proof ethanol)\n1.4g coffee CO2 extract (black coffee)\n1.4g vanilla absolute (vanilla)\n0.9g jasmine absolute\n0.7g orange blossom absolute\n0.3g ethyl 2-methylbutyrate (pear)\n0.3g pink pepper oil\n0.6g patchouli oil\n0.4g cedarwood oil\nThat is 6.0g fragrance in 30.0g total (20%).\nMix: warm thick absolutes in your hand first. Add patchouli, cedarwood, vanilla and coffee; then jasmine and orange blossom; last pear and pink pepper. Pour in the alcohol, cap tightly, label/date and shake 1 minute until clear. Macerate 3 weeks in a dark cupboard, shaking gently daily for the first week, then rest 48 hours before use; if cloudy, rest one week more, never add water.\nSafety: alcohol is flammable - no flames, keep from eyes and broken skin. Patch-test one spray inside the elbow, wait 24 hours, and stop if redness or itching appears."

NOTES = ["coffee", "vanilla", "jasmine", "orange blossom",
         "pear", "pink pepper", "patchouli", "cedarwood"]


def validate(text):
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip(), "entry must not be only whitespace"
    low = text.lower()
    for note in NOTES:
        assert note in low, f"missing note: {note}"
    grams = [float(g) for g in re.findall(r"^(\d+\.\d)g ", text, re.M)]
    assert len(grams) == 9, grams
    assert all(g >= 0.1 for g in grams), grams
    assert abs(sum(grams) - 30.0) < 1e-9, sum(grams)
    fragrance = sum(grams[1:])
    assert abs(fragrance - 6.0) < 1e-9, fragrance  # 20% load
    for required in ("0.1g", "Macerate 3 weeks", "Patch-test", "24 hours",
                     "flammable"):
        assert required in text, required


def main():
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
