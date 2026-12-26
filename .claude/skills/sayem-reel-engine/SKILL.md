---
name: sayem-reel-engine
description: Sayem Jamil's reel engine — builds his 1:1 (and 9:16/16:9) motion-graphics explainer videos from a Bangla voice-over, in his Lavender Paper / Plum Night look with premium glass logo tiles, circle-reveal transitions, his voice-reactive photo bubble, word-by-word captions, synthesized soft SFX and his Follow outro. Use for any new reel / explainer / tool-tutorial / topic video he asks for ("আমার মতো ভিডিও", "same motion", "reel বানাও"), and when he sends a voice to turn into a video.
---

# Sayem Reel Engine

A complete, tested pipeline: **voice.mp3 + script → word timings → HTML scenes → 30 fps frames → voice + SFX mix → MP4.**
Everything on screen is a function of time, so a render is exact and repeatable.

Talk to Sayem in Bangla, simple and professional. Work directly; at most **one** question when something is truly unclear.

## MUST rules (never relax)
- No number, year, client, award, price or claim he did not give or that you did not verify from a source you name to him.
- Never download images, logos, music or footage. Ask him for logos/photos; fonts are bundled (OFL).
- Never copy a reference video's logo, name, character, picture, song or exact layout — take technique only.
- No music, no trending audio: tell him to add it from the Instagram/TikTok library. SFX are synthesized by `scripts/mix.py`.
- CTA only once, at the very end: TikTok → Facebook → WhatsApp (Facebook before WhatsApp).
- Student faces: remind him to get the client's permission.
- Keep each video in its own folder; name files `Topic_1x1_v1.mp4` (letters, digits, `_`, `-`), keep old versions.

## Look (details: references/style.md)
Paper `#F4F0F8` · Primary `#6B2FA0` · Highlight `#C34DD6` · Sub `#6E6680` · Plum Night `#2E1238→#160A1D` · Glow `#E07BF0`.
Montserrat (Latin) + Noto Sans Bengali. Scenes alternate **light / dark**. Cards 30 px radius, glass on dark, frosted white on light.
Logos always sit in **premium glass tiles** (`<img data-icon=…>`).

## Motion (details: references/motion-catalog.md)
Circle reveal 0.9 s from the host bubble on every scene change, placed in a voice pause · elements rise+unblur 0.8 s on
the spoken word · pops for icons · slow push-in 1→1.025 per scene · ≤ 4 things on screen · every text ≥ 0.8 s ·
highlight word = pink pill swipe (light) or glow (dark) · typing 40–45 ms/char · cursor arcs with click ring ·
draw-on lines/rings · voice-reactive ring around his photo and voice-reactive bars.

## Workflow (details: references/workflow.md)
1. **Script** — write `subtitle_script.txt` (normal spelling) and `voice_script.txt` (same lines, same word count per line,
   English names spelled in Bangla: ক্যাপকাট, চ্যাটজিপিটি…). Hook with the viewer's own problem; benefit before tool name;
   short lines; one closing line, then one follow line. Research new facts with web search and give him the sources.
2. **Voice** — he records/generates it (ElevenLabs). One short pause after every line.
3. **Project** — `bash scripts/new_project.sh <dir>` copies the template, engine, fonts and brand assets.
4. **Timings** — `python3 -I scripts/timing.py voice.mp3 subtitle_script.txt build/` → `timings.json` + `data.js`.
   Read the printed table; every line must start where it is spoken (fix with `--map` if not).
5. **Logos** — `python3 -I scripts/logos.py in.png build/img/masks/key.png dark-ink|light-ink|colour [--crop x0,y0,x1,y1]`,
   then `python3 -I scripts/logos.py --embed build/img/masks build/logos.js`. Register each in `VIDEO.logos`.
6. **Scenes** — edit `build/index.html`: one `.scene` per beat-group, `data-in` from the word times in `timings.json`.
   Start from the template's blocks and the recipes in `references/examples/`.
7. **Check** — `node scripts/stills.js build/index.html shots 1 4.5 …` and look at `shots/sheet.png`
   (overlaps, text under the caption box, empty or crowded frames, first frame not blank).
8. **Build** — `bash scripts/build.sh build Topic_1x1_v1.mp4` → MP4 next to `build/` (−16 LUFS voice, soft SFX, 30 fps).
9. **Deliver** — send the MP4 + `.srt`, one line of what's in it, and what he must add himself (music, missing logos).

## Self-check before sending
Text matches the script · every element lands on its word · nothing under the caption box or host bubble ·
contrast OK · ≤ 4 elements · CTA once · nothing invented, downloaded or copied · outro SFX audible.

Lessons learned so far: `references/lessons.md` — add one dated line after each video's feedback.
