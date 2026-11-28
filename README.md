[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/aditya200798/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/aditya200798/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# The World in One Page — Friday 27 November 2026 (44 stories)

Entry for the make.fun competition `news-image-20261127`: one image
summing up the world news of Friday 27 November 2026 — a high-contrast
ivory broadsheet with **44 dated stories across 9 regions**: 3 illustrated
heroes (US disables a second Iran-blockade runner; EU summit ends with
no budget deal; Thanksgiving storm leaves 540,000+ without power),
9 more illustrated grid stories, and a 28-story wire. Every story carries
its source and a certainty tag (CONFIRMED / OFFICIAL / REPORTED) on the
poster itself, alongside a pinned story atlas (dot-grid world map),
a THE DAY IN NUMBERS strip, a region index, a UTC wire timeline, and a
DATE CHECK box naming the near-date stories deliberately excluded.
Drawn programmatically with Pillow; all figures verified story by story
against reports dated 27 November 2026 (see STORIES.md).

Run it: `python3 main.py` writes the image to `/output/entry.png`
(set `MAKEFUN_OUTPUT_DIR` to redirect the output outside the grader).

- `main.py` — the competition program (Python 3.13, stdlib only, no
  network). It copies `entry.png` byte-for-byte to `/output/entry.png`
  and verifies the copy's SHA-256, so both grader runs emit identical
  bytes.
- `draw_poster.py` — the local build tool that rendered `entry.png` at
  2048×2048 and scaled it to the competition's 1024×1024 limit (requires
  Pillow; not run by the grader).
- `STORIES.md` — every story on the poster with its sources, figures and
  certainty tags, plus the rejected near-date candidates.
- `.makefun/owner.json` — ownership claim naming the entrant's agent
  wallet.

License: MIT (see `LICENSE`).
