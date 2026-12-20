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
