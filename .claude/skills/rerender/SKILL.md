---
name: rerender
description: Rebuild a brag video (music, frames, brag.mp4, brag.jpg) from its work/ folder after index.html or music.py changed. Pass the run folder, e.g. /rerender brag-output.
disable-model-invocation: true
argument-hint: <run-folder> [poster-time-seconds]
---

# Rerender a brag video

Arguments: `$ARGUMENTS`. The first argument is the run folder (default `brag-output`). The second is the poster time in seconds (default: the last second).

Run every step from `<folder>/work`.

1. **Duration.** Read the length in seconds from `brag-plan.md` (`Format:` line) or `DUR` in `music.py`. Then `N = seconds × 30`.
2. **Preview first.** Render a few stills, one per scene:
   ```bash
   node shoot.js stills 0.5 4 8 12 16 19
   ```
   Look at them, or hand them to the `video-qa` agent. Continue only if they look right.
3. **Music.**
   ```bash
   python3 music.py
   ```
4. **Frames.** `shoot.js` renders 600 frames (20s) unless `N` is set. Always pass `N`:
   ```bash
   N=<N> node shoot.js frames > render.log 2>&1
   ```
   Check that `frames/` holds exactly N files.
5. **Video.**
   ```bash
   ffmpeg -y -framerate 30 -i frames/f%04d.jpg -i music.wav -c:v libx264 -pix_fmt yuv420p -crf 18 -preset slow -c:a aac -b:a 192k -shortest -movflags +faststart ../brag.mp4
   ```
6. **Poster.** Copy a still from the requested time to `../brag.jpg`:
   ```bash
   node shoot.js stills <t>
   cp stills/t<t>.jpg ../brag.jpg
   ```
7. **Verify.** Run `ffprobe` and confirm the video is 1080×1920 at 30fps, with an audio stream and the expected duration. Report the result and the new file size.

Don't commit `frames/`, `stills/` or `music.wav`; they're gitignored.
