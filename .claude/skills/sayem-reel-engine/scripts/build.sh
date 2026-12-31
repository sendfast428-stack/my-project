#!/usr/bin/env bash
# One command, whole video:  bash build.sh <project_dir> <output_name.mp4> [workers]
# project_dir must hold: index.html (scenes), data.js (from timing.py), voice.mp3, and set VIDEO.end inside index.html.
set -euo pipefail
P="$(cd "$1" && pwd)"; NAME="$2"; W="${3:-4}"; HERE="$(cd "$(dirname "$0")" && pwd)"
WORK="$(mktemp -d)"
node "$HERE/render.js" "$P/index.html" "$WORK" "$W"
END=$(node -e "const s=require('fs').readFileSync('$P/index.html','utf8');const m=s.match(/end\s*:\s*([0-9.]+)/);console.log(m?m[1]:30)")
VEND=$(python3 -I -c "import json,re;d=json.loads(re.sub(r'^window.DATA=|;$','',open('$P/data.js',encoding='utf-8').read().strip()));print(d['voice_end'])")
python3 -I "$HERE/mix.py" "$WORK" "$P/voice.mp3" "$P/../$NAME" "$END" "$VEND"
echo "frames and audio were built in $WORK (safe to delete)"
