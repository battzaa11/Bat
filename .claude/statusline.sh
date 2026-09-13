#!/usr/bin/env bash
# Claude Code status line: always show how much context window is left.
# Reads session JSON on stdin, prints one line to stdout.
# Docs: https://code.claude.com/docs/en/statusline

input=$(cat)

# One jq call (this runs on every assistant message, so keep it to one subprocess).
# -1 is the sentinel for an absent percentage; 0 would read as "0% left".
IFS=$'\t' read -r MODEL DIR SIZE USED PCT <<<"$(
  printf '%s' "$input" | jq -r '[
    (.model.display_name // "Claude"),
    (.workspace.current_dir // .cwd // "."),
    (.context_window.context_window_size // 200000),
    (.context_window.total_input_tokens // 0),
    (.context_window.remaining_percentage // -1)
  ] | @tsv' 2>/dev/null
)"

# If jq failed outright, fall back to sane defaults rather than a blank line.
: "${MODEL:=Claude}" "${DIR:=.}" "${SIZE:=200000}" "${USED:=0}" "${PCT:=-1}"

LEFT=$((SIZE - USED))
((LEFT < 0)) && LEFT=0

# Derive the percentage when Claude Code hasn't populated it yet (early session,
# or just after /compact).
PCT=$(awk -v p="$PCT" -v left="$LEFT" -v size="$SIZE" 'BEGIN {
  if (p < 0) p = (size > 0 ? left * 100 / size : 100)
  printf "%d", (p < 0 ? 0 : (p > 100 ? 100 : p))
}')

HUMAN=$(awk -v n="$LEFT" 'BEGIN { if (n >= 1000) printf "%.1fk", n / 1000; else printf "%d", n }')

# 10-character bar, filled portion = context used.
FILLED=$(( (100 - PCT) / 10 ))
((FILLED < 0)) && FILLED=0
((FILLED > 10)) && FILLED=10
BAR=""
for ((i = 0; i < 10; i++)); do
  if ((i < FILLED)); then BAR+="▓"; else BAR+="░"; fi
done

if ((PCT > 50)); then
  COLOR=$'\033[32m'   # green
elif ((PCT >= 20)); then
  COLOR=$'\033[33m'   # yellow
else
  COLOR=$'\033[31m'   # red
fi
RESET=$'\033[0m'
DIM=$'\033[2m'

BRANCH=$(git -C "$DIR" branch --show-current 2>/dev/null)

line="${DIM}[${MODEL}]${RESET}"
[[ $DIR != "." ]] && line+=" ${DIM}${DIR##*/}${RESET}"
[[ -n $BRANCH ]] && line+=" ${DIM}${BRANCH}${RESET}"
line+="  ${COLOR}${BAR}${RESET} ${HUMAN} left (${PCT}%)"

printf '%s\n' "$line"
