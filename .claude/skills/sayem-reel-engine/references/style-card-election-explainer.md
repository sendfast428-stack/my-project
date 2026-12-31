# Style card: election "explainer" motion (reference studied 2026-12-30)

Copied from: a 154 s chairman campaign reel Sayem sent (1000014724.mp4, 360×480, 3:4, 30 fps), whole video studied as 1 fps sheets + 6–12 fps close sheets.
Only the MOTION ideas are taken. Colours stay Sayem's (Lavender Paper / Plum Night, or the candidate's poster colours when asked). No frames, footage, people, script lines or graphics of the reference go into our videos.

## Sayem's rule for this card (2026-12-30)
Use these kinds of animations in every upcoming election reel, matched to what the script says (road → road transformation, union/wards → map dive + ward network, projects → gears, etc.).
Not a copy of the reference and no 3D needed: our own vector versions, cleaner and more professional than the reference, in Sayem's colours.

## In one sentence
Every spoken idea gets its own small illustrated "explainer" object (map, road, gears, shield, umbrella, key, checklist, ballot box) that builds itself piece by piece exactly on the word, with soft dissolves between them and a two-line caption under it.

## Rhythm
- About 40 scenes in 154 s → ~16 scenes/min, average hold ≈ 3.7 s, longest ≈ 7 s (road scene).
- Hardly any hard cuts (scene detect at 0.3 found 1): scenes change by soft dissolve / blur, 0.3–0.5 s.
- Inside a scene a new part arrives every 0.5–1.0 s, each one on a keyword.

## Layout
- Object/illustration in the top ~65 % of the frame, centred.
- Caption block at ~80–88 % height: small grey/white lead line + big keyword line in accent colour, words appear as spoken.
- A small persistent candidate chip (photo + name) top-right on every scene; tiny credit text bottom-left.

## Moves (what triggers each, and how we rebuild it in the HTML engine)
1. **Map dive → ward network** (union named / "নয়টি ওয়ার্ড"): satellite-style zoom, gold road line draws across (≈1.2 s), union outline fades in, ward pills pop one by one (~0.15 s apart), then curved lines draw from a centre to every ward.
   → Ours: geoBoundaries map (CC BY) with soft texture, `data-draw` road path, ward pills popping, curved `data-draw` lines from the hub. No satellite photos (licence).
2. **Village road transformation** ("রাস্তা সংস্কার / কাঁচা রাস্তা পাকা"): top-down village — houses, trees, muddy road with puddles; puddles shrink and dry ("জলাবদ্ধতা নিরসন"), then the paved road wipes in step by step along the road ("ধাপে ধাপে পাকা"); a 3-segment progress bar under the caption fills one step per phrase.
   → Ours: flat/isometric SVG village (houses, trees, road), puddle ellipses scale to 0, asphalt path revealed with `data-draw`/clip-wipe in 3 steps, white dashed centre line draws last, step bar fills.
3. **Project gears** ("প্রকল্প / বরাদ্দ / সমন্বয়"): 3 labelled gears roll in one per keyword (0.3 s pop + spin-in), then all turn together, meshing (opposite directions).
   → Ours: SVG gear with icon + label, FX rotate with alternating direction, pop on the word.
4. Also seen (use when the script fits): checklist board where items tick green one by one; maze with citizen → office; key with the union map in its bow; shield split into শিক্ষা/স্বাস্থ্য/ক্রীড়া; umbrella over people (সামাজিক নিরাপত্তা); ballot paper + seal; 5-step stair growing ("পাঁচ বছর"); isometric union "island" with houses (final vision); share card; end card with sponsor and call buttons.

## What it never does
No big talking-head footage, no fast flashy transitions, no heavy text walls — one idea, one object.

## Could not copy
- The 3D-rendered village/road/island look (needs 3D renders). We rebuild in flat/isometric vector style.
- Satellite imagery (licensed). We use our CC BY boundary map.
- The music/sound feel (cannot hear it). We keep our soft synthesized SFX.

## Update 2026-12-30: Sayem wants these scenes in REAL 3D, better than the reference
- Proven: Three.js (npm `three`, MIT, local copy in members/_3d_test/) renders WebGL in our headless Chromium (~0.25 s per 1080×1920 frame with shadows).
- Prototype: members/_3d_test/road.html — low-poly diorama village (houses with plum/lavender/coral roofs, trees, palms, pond with brick ghat), muddy road with puddles → puddles dry → asphalt laid in 3 steps → dashed centre line; slow camera dolly. Deterministic `window.setT(t)`; serve over http (module import), capture frame by frame.
- Next: make 3D scenes embeddable in the reel (a canvas scene inside index.html driven by the engine clock), plus 3D gears, extruded union map (geojson → ExtrudeGeometry), ballot box, umbrella, stairs.
