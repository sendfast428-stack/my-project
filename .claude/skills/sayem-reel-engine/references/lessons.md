# Lessons (newest last)

- 2026-12-19 · First frame must already show the hook (start the first elements slightly before 0), never a blank frame.
- 2026-12-19 · Headlines: `text-wrap: balance` and highlighted phrases `white-space: nowrap`, or a single word hangs on line 2.
- 2026-12-19 · Highlight pill: switch the text to white only when the swipe is complete, otherwise half the word vanishes.
- 2026-12-19 · Outro SFX at voice-level were inaudible once the voice stopped (Sayem noticed). Raise pops/ticks/whooshes after the voice ends; add riser → sparkle → bell.
- 2026-12-19 · Sayem wants his photo highlighted: big in the hook, a voice-reactive bubble while he talks, centred in the outro.
- 2026-12-20 · Logos go in premium glass tiles (his request). Ask him for logos; cut them out with scripts/logos.py.
- 2026-12-20 · CSS masks cannot load from file:// pages — embed mask logos as data URIs (logos.py --embed).
- 2026-12-20 · Voice script: keep the language natural and relatable (hook with the viewer's problem); avoid stiff words (খসড়া → প্রথম ভার্সন).
- 2026-12-20 · Pause detection on RMS needs −45 dB; at −35 dB soft line endings were cut off.
- 2026-12-20 · 9:16 member reel: render.js/stills.js now read the frame size from #root. When the narrator is not the person shown, drop the host bubble (a voice-reactive ring on his photo would look like he is speaking).
- 2026-12-20 · timing.py puts a whole comma-less line into one chunk even when --map gives it several; redistribute its words across those chunks by hand (or merge two lines spoken in one breath).
- 2026-12-20 · Fast ElevenLabs reads can run 2–3 lines in one breath: count syllable peaks per chunk against the script's syllables to map lines → chunks, then set word times by hand.
- 2026-12-20 · Recolouring the engine: glowC in engine.js uses rgb numbers, not hex — change it too. Election look = green #0B5D3B / red #D7263D / gold #F5C542.
- 2026-12-20 · Election icons: use the bundled Lucide (ISC) / Tabler (MIT) SVGs in assets/icons, inlined so they take currentColor. New `thud` SFX for stamps and name reveals; closing sparkle/riser/bell/thud are boosted after the voice.
- 2026-12-20 · Creator credit (Created by Sayem Jamil · Graphic Designer & Video Editor · WhatsApp, photo on top) goes after the candidate's end card, ~4 s, never mid-video.
- 2026-12-23: Sayem's election landing page lives at landing/ (published to main:election/ → GitHub Pages). After every finished candidate video, add it to the page's samples and republish — see landing/README.md.
- 2026-12-26: Word times: openai-whisper medium (weights from openaipublic.azureedge.net) gives poor Bangla text but usable onsets; snap timing.py's proportional word starts to the nearest whisper onset (±0.3 s). Chairman reel used a map scene inside the voice (Bangladesh > district > upazila > pin when the union is named) instead of a pre-roll.
- 2026-12-30: For every election reel, use the explainer moves in references/style-card-election-explainer.md (own vector versions, better than the reference, never a copy, no 3D).
