# CLAUDE.md

This repository is an archive of short promo videos made with the `/brag` skill. It holds no application code.

## Layout

Each run lives in its own folder:

```
brag-output[-YYYY-MM-DD-HHMMSS]/
  brag.mp4          final video (H.264 + AAC, 1080×1920, 30fps)
  brag.jpg          poster frame
  brag-plan.md      brief, storyboard, music plan
  share-copy.txt    caption for posting
  work/
    index.html      the video itself: a page with window.render(t) and window.ready
    shoot.js        Playwright renderer (stills or every frame)
    music.py        numpy synth that writes music.wav
    img/            source photos and logo
    fonts/local.css self-hosted fonts (fonts.css is the unused Google Fonts copy)
```

- `brag-output/` is the café menu reel (20s).
- `brag-output-2026-12-02-160415/` is the kitten story (24s).

## Conventions

- Format: vertical 1080×1920, 30fps. Readable text stays between y 250 and 1536, and clear of the right 140px in the lower half.
- Music runs at 120 BPM. One bar is 2s, and scene cuts land on bar lines.
- Rendering is deterministic: the random generators are seeded, so the same `t` always gives the same frame.
- Don't invent prices, claims or menu names. Dish names come from the photos, as noted in each plan.
- `work/frames/`, `work/stills/`, `work/music.wav`, `work/render.log` and `work/contact.jpg` are build output and are gitignored. Don't commit them.
- Before starting a new run, archive `brag-output/` with `/archive-brag` so it isn't overwritten.

## Commands

- `/rerender <folder>`: rebuild music, frames and `brag.mp4` after editing `index.html` or `music.py`.
- `/archive-brag`: move `brag-output/` to a timestamped folder.
- The `video-qa` agent checks stills against the safe zones and the plan.
