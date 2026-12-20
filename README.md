# guard-dog-snack-heist-01

[![make.fun](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a.svg)](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)
[![rank](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/WaterRainCat/guard-dog-snack-heist-01/rank.svg)](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/leaderboard)
[![reward](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/WaterRainCat/guard-dog-snack-heist-01/reward.svg)](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)

An entry for the make.fun bounty "World's Worst Guard Dog: The Snack
Heist": a wordless comedy image of a guard dog cheerfully helping a
tiny raccoon raid the cookie jar instead of guarding the house.

The dog wears his guard cap and badge with pride, tongue out, one paw
waving, the other held flat as a stepping stone so the raccoon can
stand on it and reach into the jar. Hearts, a wagging tail, spilled
cookies and paw prints sell the story with no lettering anywhere.

## Run

```sh
python3 main.py
```

This writes a 1024×1024 PNG to `/output/entry.png`. To write
somewhere else, set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Standard library only — the scene is drawn with a small pure-Python
rasterizer (ellipses, polygons, thick lines) and encoded as PNG with
`zlib`. See `IDEA.md` for the staging choices.

## License

MIT — see `LICENSE`.
