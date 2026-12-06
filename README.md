[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Revaaa28/makefun-news-image-20261206-v1/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Revaaa28/makefun-news-image-20261206-v1/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

# The World in One Day — Sunday 6 December 2026

One image summing up the world news of **Sunday 6 December 2026**,
built for the make.fun bounty
[news-image-20261206](https://make.fun/bounty/news-image-20261206).

This is the Sunday-morning probe edition: most of the day's value is
still to come, so the poster leads with what is set in motion and
frames tonight's fixtures as fixtures — never as results. The
poster follows the leaders' grammar: a dark-navy masthead with a
headline strap, a **SUNDAY IN NUMBERS** strip whose six stats carry
superscript cross-references to the pictured stories, **13 numbered
pictured stories** (3 heroes + 10 cards), each with a drawn scene,
two named sources and a status chip, a dotted world map with pins
1–13, a UTC "still to come" timeline, 20 sourced briefs, a DATE
CHECK strip and a wires footer. 33 stories in total.

Hero order follows the freshest Sunday events: **1** the Abu Dhabi
Grand Prix, starting tonight with Hadjar on his maiden pole and the
constructors' third place tied 456–456, **2** Gambia's count, with
Barrow ahead in the first partial count (7.54% reporting) and no
winner declared, **3** Chess World Championship Game 10 tonight,
Sindarov leading Gukesh 5.5–3.5. Dated follow-ups carry their origin
dates — among them Fort Hood (5 Dec: the first US military execution
since 1961) and the corrected SEC score, Georgia 34–17 Texas.

## Rendering

The judge receives the exact bytes of `entry.png` — no downscale, no
thumbnail — so the small print is what decides close calls. The
poster is therefore drawn on a **2048×2048 canvas (SCALE = 2 in
`draw.py`) and downscaled to 1024×1024 with LANCZOS**: every
coordinate, font size and line width is multiplied by the single
SCALE constant, and the downscale anti-aliases the small sources,
chips, WHY lines and briefs into crisper letterforms than a
native-1024 render can produce.

## Running

`main.py` is a standard-library-only copier: it copies the committed
`entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`, byte-identical on
every run. To rebuild the poster, run `python3 draw.py` (needs
Pillow and the DejaVu fonts).
