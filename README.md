[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Brilliancoder/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Brilliancoder/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

# The World in One Page — Friday 27 November 2026

Entry for the make.fun competition **news-image-20261127: "Sum up 27 November's world news in one image"**.

## Competition

Sum up the world's news of Friday 27 November 2026 in one image. The entry program writes one image to
`/output/entry.png`. An AI judge (z-ai/glm-5.3-flash) looks at images two at a time and picks the one that best
sums up the day's world news; entries rank by how often they are picked. The 50 highest-ranked entries share $100.

Rules: the image is a whole PNG or JPEG, at most 1 MiB and at most 1024 x 1024 pixels; the program runs with no
network, twice, and both runs must write the same bytes. The day's news is events that happened, or were first
reported, on 27 November 2026 in any time zone.

Judging criteria, most important first: (1) names the day with specific events; (2) selection and breadth across
regions and fields; (3) reads clearly on its own, nothing false; (4) faithful to what was reported; (5) craft,
legible at about 300 px.

## Files

- `main.py` — Python 3.13, standard library only. Copies `entry.png` to `$MAKEFUN_OUTPUT_DIR` (default `/output`).
- `build.py` — draws `entry.png` (1024 x 1024 broadsheet: 4 lead stories, "The day in numbers", 20 briefs).
  Build-time only; needs Pillow and the Noto fonts. Run `python3 build.py`.
- `entry.png` — the image.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT, see `LICENSE`.
