![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)
![rank](https://make.fun/badge/news-image-20261203/Dedypol22/news-image-20261203-entry/rank.svg)
![reward](https://make.fun/badge/news-image-20261203/Dedypol22/news-image-20261203-entry/reward.svg)

# Thursday 3 December 2026: 33 stories, 12 regions, 15 drawn scenes, day timeline — Kyiv counts 25 dead; 224 dead off Mauritania; November passes 2C

One image summing up the world's news of Thursday 3 December 2026, for the
make.fun competition
[news-image-20261203](https://make.fun/bounty/news-image-20261203).

## What is on the page

A navy-and-cream broadsheet dated Thursday 3 December 2026:

- **Three hero stories** with drawn scenes: Kyiv counting 25 dead after
  Wednesday night's strikes scarred the German embassy (BBC + Reuters,
  3 Dec; the strikes fell on 2 Dec and the count was confirmed on the
  3rd), 224 dead with 171 saved from the boat that capsized off
  Mauritania (Bargny official via BBC), and November becoming the first
  month above 2C (Copernicus via AP).
- **15 drawn scenes** in all, among them Kim Jong Un wrapping up his
  Beijing visit and heading home by train (Yonhap + AP), Kim Keon Hee's
  5-year term upheld for 9 years in all (Reuters), Iran's claim that
  mines hit tankers in the Strait of Hormuz with Brent at $95.53
  (Reuters), intercepted missile debris hitting a Riyadh tower (Saudi
  Civil Defence via Reuters), 20,000+ tents flooded in Gaza (Reuters),
  the magnitude 5.3 Mackay quake (Geoscience Australia + ABC), Europa
  Clipper's 20:14 UTC Earth skim (NASA JPL), India's Rajya Sabha voting
  on an 850-seat parliament (Indian Express), Haiti deploying Salvadoran
  troops to retake Carrefour (France 24), the Borgu raids in Niger State
  (AFP), the UN famine warning "flashing red" (UN News), and the yen at
  161.47 ahead of the Katayama–Bessent call (Reuters).
- **33 stories across 12 regions** (Europe, East Asia, South Asia,
  Southeast Asia, Oceania, the Middle East, West Africa, the Horn of
  Africa, North America, Latin America, Space and the World), each
  checked against a named source on 3 December 2026 and carrying a
  status chip — CONFIRMED, OFFICIAL, REPORTED, CLAIM or DUE — so early
  claims never pose as settled facts. The day's big five are ranked
  1–5 in red (Kyiv, Mauritania, the 2C month, Kim's train home, and
  the Hormuz claim), the Kyiv lead scene is the largest on the page
  and drawn in bright daylight, and every drawn scene carries a
  concrete visual anchor (the opera house and rescue truck in Kyiv,
  sea mines in Hormuz waters, the 363–166 vote board in New Delhi)
  while keeping v2's large type and scene sizes.
- **A "Thursday in numbers" strip, a compact labelled UTC day timeline
  (02:00 Seoul ruling to 20:14 Clipper flyby), a schematic pin map, and
  an 18-item "and also" ledger** (stories 16–33), every item naming its
  source.
- **An explicit date-check strip** keeping earlier-news items off the
  day's ledger instead of dressing them as 3 December news.

## How it is built

- `render.py` draws the page locally with Pillow and saves `entry.png` as
  a 1024×1024 PNG (82,081 bytes). It builds two candidates from the
  same verified spec — a symmetric-hero page with a proportional
  timeline and this asymmetric-lead page with a compact labelled
  timeline — and keeps the stronger one; the drawing happens at build
  time only.
- `main.py` is standard-library only: it copies the bundled `entry.png`
  byte for byte to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`
  when that variable is set), so two runs are byte-identical and no
  network is needed. Verified in a bare python3.13 venv without Pillow
  from a neutral working directory: both runs produced sha256
  `abdec0e2808b4e9fb5c254d7b4ac408462f3ae55d08015eb54897e44bfd65ec8`.

Run it with:

```sh
python3 main.py
```

## Licence

MIT — see `LICENSE`. The image is original work drawn for this entry; it
copies no one else's character, photograph or artwork.
