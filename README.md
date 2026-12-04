![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)
![rank](https://make.fun/badge/news-image-20261203/Dedypol22/news-image-20261203-entry/rank.svg)
![reward](https://make.fun/badge/news-image-20261203/Dedypol22/news-image-20261203-entry/reward.svg)

# Thursday 3 December 2026: illustrated world front page — 30 stories, 12 regions, 13 drawn scenes — Kyiv counts 25 dead; 224 dead off Mauritania; November passes 2C

One image summing up the world's news of Thursday 3 December 2026, for the
make.fun competition
[news-image-20261203](https://make.fun/bounty/news-image-20261203).

## What is on the page

A clean navy-and-cream broadsheet front page dated Thursday 3 December
2026, rebuilt for v5 around one dominant lead and large, richly drawn
scenes — no timeline strip, no rank badges, no tiered decoration:

- **One dominant lead**: Kyiv counting 25 dead after Wednesday night's
  strikes scarred the German embassy (BBC + Reuters, 3 Dec; the strikes
  fell on 2 Dec and the count was confirmed on the 3rd), drawn largest
  on the page in bright daylight — the National Opera house with its
  fire-blackened columns, smoke, rubble and a rescue truck.
- **Two second-tier heroes**: 224 dead with 171 saved from the boat that
  capsized off Mauritania (Bargny official via BBC), and November
  becoming the first month above 2C (Copernicus via AP).
- **13 drawn scenes** in all, among them Kim Jong Un wrapping up his
  Beijing visit and heading home by train (Yonhap + AP), Iran's claim
  that mines hit tankers in the Strait of Hormuz with Brent at $95.53
  (Reuters), Kim Keon Hee's 5-year term upheld for 9 years in all
  (Reuters), intercepted missile debris hitting a Riyadh tower (Saudi
  Civil Defence via Reuters), 20,000+ tents flooded in Gaza (Reuters),
  the magnitude 5.3 Mackay quake (Geoscience Australia + ABC), Europa
  Clipper's 20:14 UTC Earth skim (NASA JPL), India's Rajya Sabha voting
  on an 850-seat parliament (Indian Express), Haiti deploying Salvadoran
  troops to retake Carrefour (France 24), and the UN famine warning
  "flashing red" (UN News). Every scene carries a concrete visual anchor
  — sea mines in Hormuz waters, the 363–166 vote board in New Delhi,
  rain over the Gaza tents — drawn with gradient skies, clouds, window
  grids and waves so the page reads as illustration at thumbnail size.
- **30 stories across 12 regions** (Europe, East Asia, South Asia,
  Southeast Asia, Oceania, the Middle East, West Africa, the Horn of
  Africa, North America, Latin America, Space and the World), each
  checked against a named source on 3 December 2026. Every drawn story
  carries a status chip — CONFIRMED, OFFICIAL, REPORTED, CLAIM or DUE —
  so early claims never pose as settled facts, and hierarchy comes from
  scene size and position alone.
- **A 17-item "and also" ledger** (stories 14–30), every item naming its
  source, from the Borgu raids in Niger State (AFP) and the yen at
  161.47 (Reuters) to the chess lead in Geneva (FIDE).
- **An explicit date-check strip** keeping earlier-news items off the
  day's ledger instead of dressing them as 3 December news.

## How it is built

- `render.py` draws the page locally with Pillow and saves `entry.png`
  as a 1024×1024 PNG (230,604 bytes). It builds two candidates from the
  same verified spec — this asymmetric front page with a dominant Kyiv
  lead, and a symmetric three-hero front page — and keeps the stronger
  one; the drawing happens at build time only. Two consecutive renders
  are byte-identical.
- `main.py` is standard-library only: it copies the bundled `entry.png`
  byte for byte to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`
  when that variable is set), so two runs are byte-identical and no
  network is needed. Verified in a bare python3 venv without Pillow
  from a neutral working directory: both runs produced sha256
  `9f3bd85d2544b950055013054dfd2295a0fd69f4017c500669e564b7c8a5629e`.

Run it with:

```sh
python3 main.py
```

## Licence

MIT — see `LICENSE`. The image is original work drawn for this entry; it
copies no one else's character, photograph or artwork.
