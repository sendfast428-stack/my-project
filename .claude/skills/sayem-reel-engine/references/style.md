# Style

## Palette (contrast checked)
| Role | Light scene (Lavender Paper) | Dark scene (Plum Night) |
|---|---|---|
| Background | radial `#F4F0F8` → `#E2D6E8` + faint speckle | radial `#2E1238` → `#160A1D` + soft pink spotlight beams |
| Main text | `#6B2FA0` | `#F4F0F8` |
| Highlight | `#C34DD6` pill with white text (large/bold only) | `#E07BF0` glow text |
| Sub text | `#6E6680` | `#B9A9C6` |
| Cards | frosted white, 30 px radius, white rim, soft violet shadow | glass (white 7%→2%, rim `rgba(185,169,198,.22)`) and one **glow card** (pink rim + glow) for the key point |

Alternate light ↔ dark on every scene change. Outro is always dark.

## Type
Montserrat 500–800 for English, Noto Sans Bengali 500–800 for Bangla (bundled, SIL OFL). Headline 56–60 px, title 92 px,
body ≥ 32 px, captions 44 px bold, small labels ≥ 22 px. Bangla needs line-height ≥ 1.35. Keep highlighted phrases on one line.

## Glass logo tiles
`<img data-icon="key" style="width:Npx;height:Npx">` → rounded square (26%), glass gradient, white rim, top-left light sheen,
inner pink glow. One-colour logos become white on dark tiles and plum on light tiles; colour logos keep their colours.
Logos come only from Sayem. Until one arrives, `{text:'Name'}` shows the name in the tile.

## Layout (1:1, 1080×1080)
- Safe area: key text inside 108 px margins; nothing important in the bottom 240 px (caption box + host bubble live there).
- Top bar (tool scenes): glass logo + tool name at top-left, progress segments at top-right (`data-tag`, `data-prog="n/total"`).
- Stage: y 170–820 for the scene's visual. ≤ 4 things on screen.
- Captions: dark glass box right of the host bubble, bottom 84 px.
- Host bubble: 170 px at (190, 915) while he talks; 300 px centred in the hook; 250 px centred in the outro.
- 9:16: keep the same blocks, move the caption box up to ~y 1500 and leave the bottom 15% and top 10% free for platform UI.

## Outro (fixed)
Phase A: headline "follow" line from the voice, photo centred with glow, name, role, Ae/Ps/Pr/Ai tiles, tagline.
Phase B (after the voice): small profile badge top-left, **Follow / For More**, heart-comment-share, SAVE FOR LATER, then
TikTok @sayemjamil · Facebook sayemjamil.p (glass rows) · WhatsApp 01620171960 (glow row). Hold ~3 s. Riser → sparkle → ticks → bell.
