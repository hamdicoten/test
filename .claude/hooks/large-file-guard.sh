#!/usr/bin/env bash
# PreToolUse hook for Bash: before a `git commit`, ask for confirmation if any
# staged file is larger than LIMIT_MB. Videos are meant to be committed, but
# every rerender adds ~10 MB to history forever, so make it a deliberate choice.
set -euo pipefail
LIMIT_MB=${LARGE_FILE_LIMIT_MB:-5}

cmd=$(jq -r '.tool_input.command // ""')
re_commit='(^|[^[:alnum:]_-])git[[:space:]]+([^|;&]*[[:space:]])?commit([[:space:]]|$)'
re_all='commit[^|;&]*[[:space:]](-[[:alnum:]]*a[[:alnum:]]*|--all)([[:space:]]|$)'
[[ "$cmd" =~ $re_commit ]] || exit 0

cd "${CLAUDE_PROJECT_DIR:-.}"
big=()
while IFS= read -r -d '' f; do
  [[ -f "$f" ]] || continue
  size=$(stat -c %s "$f")
  if (( size > LIMIT_MB * 1024 * 1024 )); then
    big+=("$f ($(( size / 1024 / 1024 )) MB)")
  fi
done < <(git diff --cached --name-only -z --diff-filter=AM)

# `git commit -a` also commits modified tracked files that aren't staged yet.
if [[ "$cmd" =~ $re_all ]]; then
  while IFS= read -r -d '' f; do
    [[ -f "$f" ]] || continue
    size=$(stat -c %s "$f")
    (( size > LIMIT_MB * 1024 * 1024 )) && big+=("$f ($(( size / 1024 / 1024 )) MB)")
  done < <(git diff --name-only -z --diff-filter=M)
fi

(( ${#big[@]} == 0 )) && exit 0

list=$(printf '%s, ' "${big[@]}"); list=${list%, }
jq -n --arg r "Large files in this commit (> ${LIMIT_MB} MB): ${list}. They stay in git history permanently; consider Git LFS." \
  '{hookSpecificOutput:{hookEventName:"PreToolUse",permissionDecision:"ask",permissionDecisionReason:$r}}'
