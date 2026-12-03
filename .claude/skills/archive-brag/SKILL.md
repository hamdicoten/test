---
name: archive-brag
description: Move the current brag-output/ folder to a timestamped brag-output-YYYY-MM-DD-HHMMSS/ folder so a new /brag run doesn't overwrite it.
disable-model-invocation: true
---

# Archive brag-output

1. Check that `brag-output/` exists. If it doesn't, say there's nothing to archive and stop.
2. Take the timestamp from the last commit that touched it, so the name reflects when that run was made:
   ```bash
   ts=$(git log -1 --format=%cd --date=format:%Y-%m-%d-%H%M%S -- brag-output)
   ```
   If the folder was never committed, use the current UTC time: `date -u +%Y-%m-%d-%H%M%S`.
3. If `brag-output-$ts/` already exists, stop and ask the user what to do. Never overwrite it.
4. Move the folder with `git mv brag-output "brag-output-$ts"`. If it's untracked, use plain `mv`.
5. Update the folder list in `CLAUDE.md` to the new name.
6. Report the new path. Don't commit unless the user asks.
