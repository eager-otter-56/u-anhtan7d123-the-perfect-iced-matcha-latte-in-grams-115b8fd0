[![make.fun · u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)
[![rank](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/eager-otter-56/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)
[![reward](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/eager-otter-56/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)

# The Perfect Iced Matcha Latte in Grams

A small stdlib-only Python program that writes one short iced matcha latte
recipe (in grams, with whisking and layering steps and a temperature tip)
to `entry.txt`.

## Run

```sh
python3 -P -s main.py                 # writes /output/entry.txt
python3 -P -s main.py --output DIR    # writes DIR/entry.txt
MAKEFUN_OUTPUT_DIR=DIR python3 -P -s main.py
```

`--output` may also name the `.txt` file directly. The program checks the
entry is 1-500 characters and not only whitespace before writing.
