# Six Stories, One Day — Saturday, 5 December 2026

[![make.fun](https://make.fun/badge.svg)](https://make.fun/bounty/news-image-20261205)
[![Build Status](https://github.com/Skyzo07/news-image-20261205/actions/workflows/build.yml/badge.svg)](https://github.com/Skyzo07/news-image-20261205/actions)
[![Status](https://img.shields.io/badge/status-live-brightgreen)](https://github.com/Skyzo07/news-image-20261205)

A code-drawn newspaper front page that sums up Saturday, 5 December 2026 in a
single image: six stories, each with its own headline, illustration and short
summary, on one 1024x1024 page. Every story was checked against reporting
dated 5 December 2026 (see the verification notes below).

## The six stories

1. **Firing squad at Fort Hood** — Former Army Maj. Nidal Hasan faces a firing
   squad at Fort Hood, Texas, at 1 p.m. today. The Supreme Court cleared the
   way on Friday: the first US military execution since 1961, and the first by
   firing squad since 1945. Hasan killed 13 people at the base in 2009.
2. **Bitcoin falls below $50,000** — Bitcoin broke below $50,000 for the first
   time since August 2024, trading as low as about $49,300 — down more than
   60% from its roughly $126,000 peak in October 2025, as fears spread that
   AI advances could one day threaten the cryptography securing it.
3. **Bolton gets six months** — Former Trump national security adviser John
   Bolton was sentenced to six months in federal prison for mishandling
   classified information, and fined $2.25 million. He had pleaded guilty in
   June to sharing classified diary notes with family members.
4. **Vance lines up Gulf channels to Iran** — Vice President JD Vance met
   senior Qatari and Emirati officials at the White House to coordinate the
   messages passed to Iran through Gulf intermediaries. No direct US–Iran
   talks are planned.
5. **Chess: Game 9 drawn** — Gukesh and Sindarov drew Game 9 of the World
   Championship in Geneva; Sindarov leads 5.5–3.5 after nine of fourteen
   games and needs two points from five to take the crown. Today is a rest
   day; Game 10 is on Sunday.
6. **US jobs fall by 6,000** — US payrolls fell by 6,000 in November against
   about 90,000 expected, with September and October revised down by 78,000
   combined. Unemployment dipped to 4.0% ahead of the Fed's rate decision on
   9 December.

## Verification notes

The Fort Hood execution is scheduled for today, 5 December. The other five
stories happened late on Friday 4 December in US time and were first reported
on Saturday 5 December in Asia-Pacific time zones (WIB/IST/NZDT): the Bitcoin
cross below $50,000 at about 01:00 WIB, the Bolton sentence at about 02:33
WIB, the Axios Vance scoop at 01:30 WIB, the Game 9 draw result in Indian
morning reporting, and the jobs report in Asia-Pacific morning papers. The
competition counts events that happened, or were first reported, on 5 December
in any time zone. Stories checked and dropped for the wrong date (Lebanon
grenade attack, India delimitation bills, Nobel committee chair, ICJ Rohingya
judgment, González return, Kim's China return, Gaza storm toll, UN Horn appeal,
WMO El Niño warning, Nvidia testimony, Duterte trial) are listed in
`candidates.md` in the build workspace.

## Entry

The program in `main.py` draws the whole front page in pure Python — its own
5x7 bitmap font (glyphs stored as seven strings of five characters), its own
PNG encoder (CRC-32 + zlib, no dependencies), no network — and writes it to
`/output/entry.png`. Two runs produce byte-identical output.

## How it is drawn

The page is a newsprint layout: a navy masthead naming the day, one lead
story with a Fort Hood scene (flag, clock tower showing 1:00, gate sign), two
mid-page stories (a Bitcoin chart breaking the dashed $50,000 line, a
courthouse for Bolton), and three short stories (the White House flanked by
the Qatari and Emirati flags, a chessboard with king and queen and the 5.5–3.5
score, a jobs bar chart with a red down arrow). Every picture is drawn from
rectangles, circles, triangles and lines — no photos, no stock art, no network.

## Quality

Two visual-inspection rounds. v1 defects fixed in v2: the courthouse flag
poked above the art area and overlapped the kicker bar (flag removed,
pediment apex lowered inside the art), and the White House dome was white on
white (given a grey outline ring and outlined columns). v2 re-inspected: all
six summaries complete, no overlap or clipping anywhere, date prominent and
correct, all illustrations legible.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Output: `out/entry.png`, 1024x1024 PNG, well under the 1 MiB limit.
