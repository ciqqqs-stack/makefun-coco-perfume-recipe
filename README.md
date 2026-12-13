# Paris Morning, My Way — DIY Perfume Recipe

[![make.fun · u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/ciqqqs-stack/makefun-coco-perfume-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/ciqqqs-stack/makefun-coco-perfume-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

A beginner-friendly, original 10 ml homemade perfume recipe inspired by — not
copying — the publicly listed notes of Coco Mademoiselle, written for
[The Coco Mademoiselle Copycat Perfume Recipe Contest](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
on make.fun. The program writes the recipe (783 characters, under the
800-character limit) to `entry.txt`.

## Recipe design

The blend follows the classic three-layer structure of the reference scent
while staying simple enough for a first attempt with ordinary supplies:

- **Top (the sparkle):** Sicilian orange and bergamot give the bright,
  citrusy opening.
- **Heart (the character):** May rose and jasmine carry the floral core,
  lifted by lychee fragrance oil — the original twist that makes this blend
  fresher and younger than a straight imitation.
- **Base (the staying power):** patchouli and vetiver add earthy depth,
  vanilla warms it, and white musk leaves the clean, skin-like dry-down.

Everything is measured in exact drops plus millilitres of alcohol and water,
mixed base-first in a plain 10 ml glass spray bottle with a small funnel, then
rested 7–14 days in the dark with daily shaking so the citrus mellows and the
rose blooms. The recipe closes with a safety note: patch-test for 24 hours,
avoid eyes and broken skin, and keep the alcohol-based spray away from flame,
heat, and children.

## Usage

Requires only Python 3 (standard library):

```bash
python3 main.py
```

This writes the recipe to `/output/entry.txt`. To write elsewhere, set the
output directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/test-coco python3 main.py
cat /tmp/test-coco/entry.txt
```

## License

MIT © 2026 ciqqqs-stack. See [LICENSE](LICENSE).
