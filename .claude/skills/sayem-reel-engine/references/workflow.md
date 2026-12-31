# Workflow

## 0. Needs
Node with Playwright + Chromium, ffmpeg, Python 3 with numpy and Pillow. (`npm i playwright && npx playwright install chromium` if missing.)

## 1. Script (two files, same line count, same word count per line)
- `subtitle_script.txt` — normal spelling, English tool names as they are (CapCut, ChatGPT…). Shown in captions.
- `voice_script.txt` — what ElevenLabs reads: numbers as words, English names in Bangla letters (ক্যাপকাট, চ্যাটজিপিটি,
  প্রিমিয়ার, ইলেভেনল্যাবস, ভি-ফোর, ক্লিং, এআই). Multi-word names keep the same word count (hyphenate if needed).
- Never put `[laughs]`-style brackets in the voice script unless you want the effect performed.
- Writing: hook = the viewer's own problem as a question; then the promise; one idea per line; benefit before the tool name;
  short natural sentences; a memorable closing line; one follow line. 15 lines ≈ 50 s, 27 lines ≈ 1:45.
- New facts: research (web search), keep sources in `research_notes.md`, tell him what is uncertain.
- Check word counts: `paste -d'|' <(awk '{print NF}' subtitle_script.txt) <(awk '{print NF}' voice_script.txt)`.

## 2. Project
`bash scripts/new_project.sh MyTopic` → `MyTopic/build/` (template, engine, brand assets, logos.js). Put `voice.mp3` in `build/`.

## 3. Timings
`python3 -I scripts/timing.py MyTopic/build/voice.mp3 MyTopic/subtitle_script.txt MyTopic/build`
Prints each line's start–end. Lines are matched to the voice's pauses automatically (tested: within 0.03 s of hand timing).
If one is off: `--map '{"8":[7,8]}'` (line → its speech-chunk indexes). Word times are estimated inside each chunk by word length
and comma pauses, so they are close but not exact — check stills where a word must land precisely.

## 4. Scenes
Plan one scene per idea group, alternate light/dark, scene `data-s` = the pause before its first line.
For each element use the start time of the word that names it (`timings.json` → words). Copy blocks from the template and
`references/examples/*.html` (finished videos — copy their markup; their inline script is the older copy of engine.js).
Set `VIDEO.end` = voice end + ~6 s, host keys, `captions.hideAt` (= outro start), `extraCues`.

## 5. Check, build, deliver
- `node scripts/stills.js MyTopic/build/index.html shots <times…>` → `shots/sheet.png`. Look at every scene, the first frame,
  each transition midpoint and the last frame.
- `bash scripts/build.sh MyTopic/build MyTopic_1x1_v1.mp4` (≈ 1.5 min per minute of video on 4 cores).
- SRT: write from `timings.json` (one cue per line).
- Send MP4 + SRT. Say what he must add: trending music, any missing logo, client permission for faces.
