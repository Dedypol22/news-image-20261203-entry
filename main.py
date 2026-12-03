#!/usr/bin/env python3
"""news-image-20261203 entry: "Thursday 3 December 2026: 54 audited stories,
14 regions, 16 drawn scenes -- Kyiv counts 25 dead; 224 dead off Mauritania;
November passes 2C".

The image sums up the world's news of Thursday 3 December 2026, following
the competition rule that the day's news is what happened, or was first
reported, on that date in any time zone. Every one of the 54 stories was
checked against a named source on 3 December 2026 before it was drawn or
listed, and each carries a status chip on the page (CONFIRMED, OFFICIAL,
REPORTED, CLAIM or DUE) so that early claims never pose as settled facts.

The page is a navy-and-cream broadsheet: a date masthead, two hero stories
with drawn scenes, a 16-scene grid, a "Thursday in numbers" strip, a
schematic pin map, a UTC timeline, and an "also on the day" ledger grouped
by region. An explicit date-check panel keeps two earlier-news items off the
day's ledger rather than dressing them as 3 December news.

The 16 drawn scenes, with the sources checked for each:

  1. Kyiv counts 25 dead after Wednesday night's strikes
     (Reuters + BBC, 3 Dec: 25 dead, 90+ injured; 10 in Kyiv, 6 at a
     Kharkiv bus station; strikes fell on 2 Dec, count confirmed 3 Dec).
  2. 224 dead, 171 saved off Mauritania (Bargny official via BBC, 3 Dec:
     395 aboard the boat bound for Spain).
  3. November was the first month above 2C (Copernicus via AP, 3 Dec:
     +2.05C against pre-industrial).
  4. Kim Jong Un leaves Beijing by train after his first state visit to
     China (Yonhap + AP, 3 Dec).
  5. Kim Keon Hee's 5-year term upheld; 9 years in all (Reuters, 3 Dec).
  6. Iran claims 5 tankers hit mines in the Strait of Hormuz; Brent crude
     $95.53 (Iranian claim + Reuters market report, 3 Dec).
  7. Houthi drone debris hits a Riyadh tower, 4 injured (Al Jazeera +
     Arab News, 3 Dec: Olaya district, 01:59 local).
  8. 20,000+ tents flooded in Gaza (Gaza media office via Reuters, 3 Dec).
  9. Magnitude 5.3 quake near Mackay, Queensland (Geoscience Australia,
     3 Dec: 12:21 AEST, 5 km deep, no damage).
 10. Europa Clipper flies by Europa at 20:14 UTC (NASA, 3 Dec).
 11. India's Rajya Sabha votes on expanding parliament to 850 seats
     (Reuters, 3 Dec; Lok Sabha passed it 363-166 on 1 Dec).
 12. Haiti's security forces raid Carrefour (France 24, 3 Dec).
 13. Borgu raids kill 50+ in Niger State, Nigeria (AFP, 3 Dec).
 14. UN famine warning "flashing red" for 2027 (Guterres, 2 Dec, carried
     into 3 Dec coverage; marked as dated 2 Dec on the page).
 15. Sheikh Hasina postpones her 16 December return to Bangladesh
     (Reuters, 3 Dec).
 16. Yen slides to 161.47; Katayama-Bessent call at 14:00 UTC
     (Reuters, 3 Dec).

The remaining 38 stories in the ledger were checked the same way, among
them: Ukraine's overnight drone wave (Kyiv Independent, 3 Dec), the
German embassy facade and National Opera hit in Kyiv (BBC, 3 Dec), the
80-year-old musician killed in the strikes (BBC, 3 Dec), and the Senate
hearing on Nvidia's Huang scheduled for 15:00 UTC (Reuters, 3 Dec; his
closed-door 1 Dec briefing is kept off the ledger by the date-check).

Design notes: the image is rendered locally by render.py with Pillow
(drawing only happens at build time) and saved as a 1024x1024 palette PNG.
The kit rules bless this shape of entry: "the simplest entry is a
repository holding the image and a one-line program that copies it there".
This program is that copy step, kept standard-library only so it runs in
the bare python3.13 grader image with no network: it reads entry.png next
to this file and writes it, byte for byte, to /output/entry.png (or to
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
