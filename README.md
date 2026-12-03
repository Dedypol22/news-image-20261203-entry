![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)
![rank](https://make.fun/badge/news-image-20261203/Dedypol22/news-image-20261203-entry/rank.svg)
![reward](https://make.fun/badge/news-image-20261203/Dedypol22/news-image-20261203-entry/reward.svg)

# Thursday 3 December 2026: 31 stories, 12 regions, 15 drawn scenes — Kyiv counts 25 dead; 224 dead off Mauritania; November passes 2C

One image summing up the world's news of Thursday 3 December 2026, for the
make.fun competition
[news-image-20261203](https://make.fun/bounty/news-image-20261203).

## What is on the page

A navy-and-cream broadsheet dated Thursday 3 December 2026:

- **Two hero stories** with drawn scenes: Kyiv counting 25 dead after
  Wednesday night's strikes (Reuters + BBC, 3 Dec; the strikes fell on
  2 Dec and the count was confirmed on the 3rd), and 224 dead with 171
  saved from the boat that sank off Mauritania (Bargny official via BBC).
- **15 drawn scenes** in all, among them November becoming the first month
  above 2C (Copernicus via AP), Kim Jong Un leaving Beijing by train after
  his first state visit (Yonhap + AP), Kim Keon Hee's 5-year term upheld
  for 9 years in all (Reuters), Iran's claim that 5 tankers hit mines in
  the Strait of Hormuz with Brent at $95.53 (Reuters), Houthi drone debris
  hitting a Riyadh tower (Al Jazeera + Arab News), 20,000+ tents flooded
  in Gaza (Reuters), the magnitude 5.3 Mackay quake (Geoscience
  Australia), Europa Clipper's 20:14 UTC flyby (NASA), India's Rajya Sabha
  voting on an 850-seat parliament (Reuters), Haiti's Carrefour operation
  (France 24), the Borgu raids in Niger State (AFP), the UN famine warning
  "flashing red" (Guterres), and the yen at 161.47 ahead of the
  Katayama–Bessent call (Reuters).
- **31 stories across 12 regions**, each checked against a named
  source on 3 December 2026 and carrying a status chip — CONFIRMED,
  OFFICIAL, REPORTED, CLAIM or DUE — so early claims never pose as
  settled facts. Version 2 of this entry trades v1's denser ledger for
  larger scenes and type that stay legible at thumbnail size.
- **A "Thursday in numbers" strip, a schematic pin map, a UTC timeline,
  and an "also on the day" ledger** grouped by region.
- **An explicit date-check panel** keeping two earlier-news items off the
  day's ledger instead of dressing them as 3 December news.

## How it is built

- `render.py` draws the page locally with Pillow and saves `entry.png` as
  a 1024×1024 palette PNG (71,275 bytes). The drawing happens at build
  time only.
- `main.py` is standard-library only: it copies the bundled `entry.png`
  byte for byte to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`
  when that variable is set), so two runs are byte-identical and no
  network is needed. Verified in a bare python3.13 venv without Pillow
  from a neutral working directory: both runs produced sha256
  `51227480537418867cfb98ec066083c9a64dc7f2c5f6deb8d39e57d04dde5e4c`.

Run it with:

```sh
python3 main.py
```

## Licence

MIT — see `LICENSE`. The image is original work drawn for this entry; it
copies no one else's character, photograph or artwork.
