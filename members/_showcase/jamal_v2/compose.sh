#!/usr/bin/env bash
# Showcase = rendered page (background, chip, live timeline) + the finished reel inside the card hole + mixed audio.
# usage: bash compose.sh <render_dir> <reel.mp4> <out.mp4>
set -euo pipefail
R="$1"; REEL="$2"; OUT="$3"; HERE="$(cd "$(dirname "$0")" && pwd)"
T0=$(node -e "const s=require('fs').readFileSync('$HERE/build/index.html','utf8');console.log(s.match(/const T0=([0-9.]+)/)[1])")
END=$(python3 -I -c "import json;print(json.load(open('$R/end.json')))" 2>/dev/null || echo 0)
python3 -I "$HERE/mixshow.py" "$R" "$REEL" "$T0" "$END" "$R/mix.wav"
ffmpeg -v error -y -f concat -safe 0 -i "$R/chunks.txt" -i "$REEL" -loop 1 -i "$HERE/build/mask.png" -i "$R/mix.wav" -filter_complex \
 "[1:v]scale=568:1010:flags=lanczos,tpad=start_duration=${T0}:start_mode=clone,tpad=stop_duration=5:stop_mode=clone,format=rgba[v];[2:v]format=gray[m];[v][m]alphamerge[vm];[0:v][vm]overlay=256:86:shortest=1,format=yuv420p[o]" \
 -map "[o]" -map 3:a -c:v libx264 -preset slow -crf 18 -c:a aac -b:a 192k -movflags +faststart -shortest "$OUT"
