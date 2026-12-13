# paris-market-dawn-roller

[![make.fun · u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/akuntestinger/paris-market-dawn-roller/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/akuntestinger/paris-market-dawn-roller/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

Entry for The Coco Mademoiselle Copycat Perfume Recipe Contest on make.fun: Paris Market Dawn, an inspired-by 10ml roller perfume recipe using small, easy-to-buy skin-safe fragrance and essential oils — no scale, heat, or alcohol needed. The program writes the 799-character recipe to `/output/entry.txt`.

## Recipe

```
Paris Market Dawn (inspired-by, not Chanel's formula) — 10ml roller
Buy small skin-safe bottles from a cosmetic supplier: rose, jasmine, lychee, vanilla and white-musk fragrance oils; sweet orange, bergamot FCF, patchouli and vetiver essential oils.
Into an empty 10ml roller add drops — Base: patchouli 2, vetiver 1, vanilla 1, white musk 1. Heart: rose 3, jasmine 3, lychee 2. Top: sweet orange 4, bergamot FCF 3. (20 drops total.)
Top up with 9ml jojoba or fractionated coconut oil (~10% scent). Cap, roll between palms 30 seconds. Rest in a dark cupboard 7 days, rolling once daily; orange softens as rose-lychee blooms over patchouli-musk.
Patch-test inner elbow, wait 24h, then dab wrists/neck—don't rub. Too floral? Next batch swap 1 jasmine drop for orange. No scale, heat or alcohol needed.
```

## Run

```bash
python3 main.py
```

This writes the entry (792 characters) to `/output/entry.txt`.

For a local test, point the output elsewhere:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/paris-market-dawn-output python3 main.py
cat /tmp/paris-market-dawn-output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
