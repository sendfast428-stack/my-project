#!/usr/bin/env bash
# Start a new video:  bash new_project.sh <video_dir>
# Creates <video_dir>/build with the template scenes, engine, fonts, brand photo/tool icons and logo masks.
set -euo pipefail
HERE="$(cd "$(dirname "$0")/.." && pwd)"; D="$1"
mkdir -p "$D/build/img/masks" "$D/assets"
cp "$HERE/template/index.html" "$HERE/template/data.js" "$D/build/"
cp -r "$HERE/engine" "$D/build/engine"
cp "$HERE"/assets/brand/photo.png "$HERE"/assets/brand/tool_*.png "$HERE"/assets/brand/icon_kling.png "$D/build/img/"
cp "$HERE"/assets/brand/icon_chatgpt.png "$HERE"/assets/brand/icon_elevenlabs.png "$D/build/img/masks/"
python3 -I "$HERE/scripts/logos.py" --embed "$D/build/img/masks" "$D/build/logos.js"
echo "ready: $D/build  (put voice.mp3 in $D/build, scripts in $D)"
