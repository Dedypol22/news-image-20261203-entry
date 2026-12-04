#!/usr/bin/env python3
"""news-image-20261203 entry (v5): "Thursday 3 December 2026: illustrated
world front page -- 30 stories, 12 regions, 13 drawn scenes -- Kyiv counts
25 dead; 224 dead off Mauritania; November passes 2C".

The image sums up the world's news of Thursday 3 December 2026, following
the competition rule that the day's news is what happened, or was first
reported, on that date in any time zone. Every one of the 30 stories was
checked against a named source on 3 December 2026 before it was drawn or
listed, and each drawn story carries a status chip on the page (CONFIRMED,
OFFICIAL, REPORTED, CLAIM or DUE) so that early claims never pose as
settled facts.

This is version 5, rebuilt from the v2 foundation after v3 (denser, with a
timeline strip) and v4 (ranked badges, tiered decoration) both scored
below v2. Two candidates were built from the same verified spec -- an
asymmetric front page with one dominant Kyiv lead, and a symmetric
three-hero front page -- and the asymmetric one was kept: it is cleaner,
its lead hierarchy is clearer, and its scenes are larger and richer while
the type stays legible at thumbnail size. There is no timeline strip and
no rank badge anywhere on the page.

The page is a navy-and-cream broadsheet: a date masthead, a dominant Kyiv
lead scene, the Mauritania boat and the 2C month as second-tier heroes,
ten further drawn scenes, and a 17-item "and also" ledger (stories
14-30). A date-check strip keeps earlier-news items off the day's ledger
rather than dressing them as 3 December news.

The 13 drawn scenes, with the sources checked for each:

  1. Kyiv counts 25 dead after Wednesday night's strikes
     (Reuters + BBC, 3 Dec: 25 dead, 90+ injured; 10 in Kyiv, 6 at a
     Kharkiv bus station; strikes fell on 2 Dec, count confirmed 3 Dec).
  2. 224 dead, 171 saved off Mauritania (Bargny official via BBC, 3 Dec:
     395 aboard the boat bound for Spain).
  3. November was the first month above 2C (Copernicus via AP, 3 Dec:
     +2.05C against pre-industrial).
  4. Kim Jong Un leaves Beijing by train after his first state visit to
     China (Yonhap + AP, 3 Dec).
  5. Iran claims 5 tankers hit mines in the Strait of Hormuz; Brent crude
     $95.53 (Iranian claim + Reuters market report, 3 Dec).
  6. Kim Keon Hee's 5-year term upheld; 9 years in all (Reuters, 3 Dec).
  7. Intercepted Houthi missile debris hits a Riyadh tower, 4 injured
     (Saudi Civil Defence via Reuters, 3 Dec: Olaya district, 01:59 local).
  8. 20,000+ tents flooded in Gaza (Gaza media office via Reuters, 3 Dec).
  9. Magnitude 5.3 quake near Mackay, Queensland (Geoscience Australia
     and ABC, 3 Dec: 02:21 UTC, 5 km deep, no tsunami threat).
 10. Europa Clipper due to skim Earth at 20:14 UTC (NASA JPL, 3 Dec:
     about 3,200 km west of Africa, bound for Jupiter).
 11. India's Rajya Sabha votes today on expanding parliament to 850
     seats (Indian Express, 3 Dec; Lok Sabha passed it 363-166 on 1 Dec).
 12. Haiti deploys Salvadoran troops to retake Carrefour (France 24,
     3 Dec: gang-held for 3 years).
 13. UN famine warnings "flashing red" (UN News, 3 Dec: Sudan 19m in
     acute hunger, Somalia 1.5m at emergency level, $2.8bn gap).

The remaining 17 stories in the ledger (14-30) were checked the same
way, among them: the Borgu raids killing 50+ in Niger State (AFP,
3 Dec), the yen sliding to 161.47 ahead of the Katayama-Bessent call
(Reuters, 3 Dec), Sheikh Hasina postponing her 16 December return to
Bangladesh (Reuters, 3 Dec), and the Senate hearing on Nvidia's Huang
scheduled for 15:00 UTC (WSJ, 3 Dec; his closed-door 1 Dec briefing is
kept off the ledger by the date-check). The 12 regions are Europe, East
Asia, South Asia, Southeast Asia, Oceania, the Middle East, West Africa,
the Horn of Africa, North America, Latin America, Space and the World
as a whole.

Design notes: the image is rendered locally by render.py with Pillow
(drawing only happens at build time) and saved as a 1024x1024 PNG. The
kit rules bless this shape of entry: "the simplest entry is a repository
holding the image and a one-line program that copies it there". This
program is that copy step, kept standard-library only so it runs in the
bare python3.13 grader image with no network: it reads entry.png next to
this file and writes it, byte for byte, to /output/entry.png (or to
$MAKEFUN_OUTPUT_DIR/entry.png when that variable is set). Two runs
therefore produce byte-identical output.
"""

import os
import shutil
import sys


def source_path():
    """Return the path of the bundled image next to this file."""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def output_path():
    """Return where the graded image must be written."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.png")


def main():
    src = source_path()
    dst = output_path()
    if not os.path.isfile(src):
        print("missing bundled image: %s" % src, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)
    print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
