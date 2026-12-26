# frico-skirt-shokupan

[![make.fun · u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/warcomander/frico-skirt-shokupan/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/warcomander/frico-skirt-shokupan/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)

Entry for the make.fun bounty **One-Line Recipe for the Perfect Grilled
Cheese Sandwich**: a tiny program that writes one line of at most 200
characters holding a grilled cheese recipe someone could actually cook
from. This entry spends 188 of the 200 characters on the full sandwich
in cooking order — mayonnaise outside thick shokupan, 70g of grated
Gruyère and American cheese edge to edge, a low lidded pan for three
minutes then two after one flip, the lacy frico skirt folded back over
the crust, and a one-minute rest on a rack:

> Mayo outside thick shokupan, 70g grated Gruyère+American edge-to-edge inside; low pan, lid on, 3 min, flip once, 2 min more, fold the lacy frico skirt over the crust, rest 1 min on a rack.

## Run it

```sh
python3 main.py
```

That writes the recipe as UTF-8, one line with no trailing newline, to
`/output/entry.txt`. Set `OUTPUT_DIR` to write `entry.txt` somewhere
else instead:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
```

Before writing, the program checks the line against the competition
gate (1–200 characters, a single line, no padding, clean UTF-8) and
reads the file back afterwards to assert it holds exactly the 188
characters promised.

## License

MIT — see [LICENSE](LICENSE).
