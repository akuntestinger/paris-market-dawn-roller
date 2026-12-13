#!/usr/bin/env python3
"""Paris Market Dawn — inspired-by roller perfume recipe entry.

Writes the contest entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
for local testing). Standard library only.
"""
import os
from pathlib import Path

ENTRY = "Paris Market Dawn (inspired-by, not Chanel's formula) — 10ml roller\nBuy small skin-safe bottles from a cosmetic supplier: rose, jasmine, lychee, vanilla and white-musk fragrance oils; sweet orange, bergamot FCF, patchouli and vetiver essential oils.\nInto an empty 10ml roller add drops — Base: patchouli 2, vetiver 1, vanilla 1, white musk 1. Heart: rose 3, jasmine 3, lychee 2. Top: sweet orange 4, bergamot FCF 3. (20 drops total.)\nTop up with 9ml jojoba or fractionated coconut oil (~10% scent). Cap, roll between palms 30 seconds. Rest in a dark cupboard 7 days, rolling once daily; orange softens as rose-lychee blooms over patchouli-musk.\nPatch-test inner elbow, wait 24h, then dab wrists/neck—don't rub. Too floral? Next batch swap 1 jasmine drop for orange. No scale, heat or alcohol needed."


def main() -> None:
    if not 1 <= len(ENTRY) <= 800:
        raise ValueError(f"entry must be 1-800 characters, got {len(ENTRY)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
