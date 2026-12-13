# Your Game Character's One-Line Yelp Review of How You Play

[![make.fun · u-azazex-your-game-character-s-one-line-yelp-review-d1c01153](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/artezzy969-eth/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

A deterministic, standard-library-only Python program that writes one
Yelp-style review — a kingdom-saving hero rating the player who
bunny-hopped them through every solemn occasion — to `entry.txt` in
the output directory.

> ★☆☆☆☆ I saved the kingdom, but he bunny-hopped me 9,412 times—through a funeral, two weddings and my coronation—because walking felt slow. Ambience: airborne, dignity unavailable. Would not return.

The review is a single English line of 197 characters. `main.py`
validates that it is 1–199 characters, not only whitespace, and
contains no line breaks before writing it with a trailing newline.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

If `MAKEFUN_OUTPUT_DIR` is not set, the program writes to
`/output/entry.txt`. It creates the output directory if needed and
sets the output file mode to `0644`. No network, randomness, or
third-party packages are used, so repeated runs are byte-identical.

## License

MIT — see [LICENSE](LICENSE).
