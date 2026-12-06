# Saturday 5 December 2026 - The World in One Page

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)

A single 1024x1024 front page summing up Saturday 5 December 2026:
30 numbered stories, 14 pictured, a KPI strip, a pinned world map,
an ALSO rail (14-30) and a DATE CHECK footer keeping 4 December
finals out of the day's leads. Every story carries a status pill -
CONFIRMED, REPORTED or CLAIM - so disputed facts (the Hormuz F-16
cause, the Kaniv dam) are never presented as established.

Leads: the Russian barrage on Kyiv and Kaniv, Gambia's marble-ballot
election as Barrow seeks a third term, and the scheduled Fort Hood
execution. `gen.py` renders `entry.png` with Pillow at build time;
`main.py` is standard-library only and copies the image to
`MAKEFUN_OUTPUT_DIR` (default `out/`), so both grader runs write
identical bytes with no network access.
