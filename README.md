# THE WORLD IN ONE DAY — Sunday 6 December 2026

A make.fun `news-image-20261206` entry: one image summing up the world's
news of Sunday 6 December 2026, as a flat-illustration newspaper front page
(1024×1024 PNG).

## The seven stories

Hero — **Firing squad at Fort Hood** (Texas, USA). The Army executed
Nidal Hasan by firing squad on Saturday; he was pronounced dead at
1:17 p.m. CT, less than an hour after the Supreme Court refused a final
stay, 17 years after the 2009 rampage in which he killed 13 people.
Sources: CNN.

1. **China — 26 killed in tunnel fire.** A semi-trailer truck caught fire
   in the Jikeng Tunnel on the Shenyang–Haikou Expressway in Fujian late
   on Friday; most of the dead were passengers on a bus trapped behind
   it. Sources: CCTV, Reuters, AFP.
2. **Pakistan — 8 hostages killed at gold mine.** Separatist militants
   seized Barrick's Reko Diq copper-gold mine, taking about 30 hostages;
   eight hostages were killed (one Australian, two South African, five
   Pakistani) and troops killed all seven gunmen. Sources: CNN, AP.
3. **Middle East — Riyadh under fire.** A Houthi ballistic missile aimed
   at Riyadh was intercepted on Saturday; the Saudi-led coalition
   launched a "decisive military response" as the Houthis threatened
   Riyadh towers and warned airlines. Sources: Reuters.
4. **Washington — Waltz to take the podium.** President Trump named UN
   ambassador Mike Waltz his next White House press secretary, starting
   1 January 2027. Sources: CNN, WSJ.
5. **Ukraine war — 600,000 Russian dead, MI6 says.** MI6 chief Blaise
   Metreweli gave the toll in a speech at the Doha Forum on Saturday:
   more than 600,000 Russian troops killed, over 1.6 million casualties.
   Sources: CNN, AP.
6. **Markets — Wall St never sleeps.** US stock trading expands to
   23 hours a day, five days a week, from 9 p.m. ET on Sunday
   (Nasdaq, NYSE Arca, Cboe EDGX, MEMX, 24X). Sources: WSJ, Fast Company.

Events are dated as reported on 5–6 December 2026; the footer says so.
Nothing in the image is invented: every number and date above comes from
the cited reporting.

## Files

- `main.py` — the graded program (Python 3.13, standard library only).
  Copies the committed `entry.png` to `$MAKEFUN_OUTPUT_DIR`
  (default `/output`), verifies its sha256, and refuses if it is over
  1 MiB.
- `render.py` — build-time only. Draws `entry.png` with Pillow from
  fixed coordinates and hard-coded text (no clock, no randomness, no
  network), using the system DejaVu fonts.
- `entry.png` — the image, 1024×1024, 113,210 bytes.
- `prompt.txt` — the competition task text.
- `LICENSE` — MIT.

## Run it

```sh
python3 render.py            # rebuild entry.png (needs Pillow, build machine only)
mkdir -p out1 out2
MAKEFUN_OUTPUT_DIR=out1 python3 main.py
MAKEFUN_OUTPUT_DIR=out2 python3 main.py
cmp out1/entry.png out2/entry.png   # identical bytes
```

`main.py` runs with no network and writes the same bytes on every run.
