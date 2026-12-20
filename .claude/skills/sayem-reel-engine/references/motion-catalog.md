# Motion catalogue

Every motion is data in the HTML; `engine/engine.js` turns it into frames. Times are seconds on the voice timeline.

## Transitions
| Name | How | Notes |
|---|---|---|
| Circle reveal | every `.scene` after the first, at `data-s` | 0.9 s ease-in-out, from `VIDEO.origin` (the host bubble) or `data-origin="x,y"`. Put `data-s` in a voice pause. Whoosh SFX automatic. |
| Push-in | automatic per scene | stage scales 1 → 1.025 over the scene's life |
| In-scene swap | `data-out` on the old element, `data-in` on the new one | old blurs up and fades (0.45 s), new rises in (0.8 s). Use for headline/visual changes inside one scene. |
| Host glide | `VIDEO.host.keys` | photo moves on an arc between keyframes `[t,cx,cy,diameter]`; e.g. big centre → bottom-left bubble → back to centre for the outro |

## Element entrances (`.el` + `data-in`, optional `data-out`, `data-a`)
| `data-a` | Motion | Use for |
|---|---|---|
| `rise` (default) | fade, +26 px rise, 0.97→1 scale, blur 6→0, 0.8 s | cards, headlines, text |
| `pop` | 0.6→1 with soft overshoot, 0.55 s | logos, icons, badges, checks, sparkles |
| `left` | slide in from −40 px with unblur | list rows, steps |
| `fade` | opacity only | overlays |
| `data-float` | slow hover ±8 px after entering | icons in a row, the "?" bubble |
| `data-sfx` | `0` silent · `pop` (default) · `tick` · `chime` · `sparkle` · `bell` · `whoosh` · `riser` · `key` · `thud` (stamp/impact) | sound on that element's entrance |

Nested `.el` inside `.el` work (a row appears, then its icons pop one by one).

## Text
| Markup | Motion |
|---|---|
| `<span class="hl" data-hl="t">word</span>` (light scenes) | pink pill swipes in left→right (0.4 s), text turns white at the end |
| `<span class="glow" data-gl="t">word</span>` (dark scenes) | text turns `#E07BF0` and gains a soft glow |
| `<span class="gpill" data-gp="t">word</span>` (dark, big words) | glowing outlined pill |
| class `h` / `big` / `eyebrow` | headline (60 px, balanced lines) / huge title (92 px) / small pill label |
| Captions (`#cap`) | automatic from `data.js`: pages of ≤ 5 words, word appears when spoken, current word in a pink box; hide with `VIDEO.captions.hideAt` |

## Living effects (`data-fx="name"` on any element)
| fx | Attributes | What it does |
|---|---|---|
| `type` | `data-seq='[[t,"text"],[t2,""],[t3,"text2"]]'` `data-dt` `data-ph` | types Bangla correctly (grapheme by grapheme) with caret; `""` clears to placeholder; key SFX automatic |
| `press` | `data-t="t1,t2"` | button squish on click; tick SFX |
| `cursor` | `data-path='[[t,x,y,click],...]'` on `.cursor` | arcing pointer, click ring when `click=1`; tick SFX |
| `progress` | `data-t0` `data-d` `data-w` | bar fills to width |
| `glide` | `data-t` | clip slides in from the right (timeline clips) |
| `playhead` | `data-t0` `data-w` | playhead sweeps |
| `check` | `data-t` on `.chk` | ring fills, check draws, row brightens; tick SFX |
| `toggle` | `data-t` | switch flips on with glow |
| `sel` | `data-t` | row gets a soft highlight (file selected) |
| `selbox` | `data-t0` `data-t1` | dashed designer selection frame shows then hides |
| `erase` | `data-t` | object blurs, shrinks and disappears (object removal) |
| `reveal` / `shimmer` | `data-t` / — | generated result fades in / loading shimmer |
| `slot` | `data-t0` `data-t1` | dashed empty slot pulses, then fills |
| `wave` | `data-n` `data-big` | small/large bouncing bars |
| `envbars` | `data-n` `data-h` | bars that follow the **real voice** loudness |
| `mixwave` / `track` / `split` | svg / `data-k` / `data-i data-t data-gap` | tangled audio → three clean tracks sliding apart |
| `scan` | `data-t` `data-h` | glowing scan line over a video |
| `hand` | `data-r` (deg/s) `data-c` | clock hand on an SVG line |
| `beam` | `data-a` | soft spotlight beams swaying (dark scenes) |
| `spin` / `rot` / `bob` | — / — / `data-p` | spinner / slow rotation / gentle up-down |
| `ball` / `field` / `waves` | — | small illustrative loops (ball arc, rotating 3D field, sea waves) |
| `data-draw="t,d"` on SVG path/circle | — | line or ring draws itself |

Add your own: `FX.myEffect=(el,t)=>{...}` in a `<script>` after engine.js, then `data-fx="myEffect"`.

## Host bubble (his photo)
`#host` stays on top of every scene. Ring and glow grow with the voice loudness (`data.js` env), a dashed ring turns slowly,
name tag "Sayem Jamil" under it. Typical keys (1:1): `[0,540,330,300] → [3.6,…] → [4.4,190,915,170]` (bottom-left while he talks)
`→ [outro, 540,350,250]` (back to centre for the outro), `fadeOutAt` when the Follow card takes over.

## Sound (scripts/mix.py)
Soft synthesized cues, all under a −16 LUFS voice: pop −31, tick −30, key −40, chime −29, whoosh −31, sparkle −24, riser −27, bell −23 dBFS.
After the voice ends they are raised (+6…10 dB) so the outro is heard. Add timed cues with `VIDEO.extraCues=[[t,'riser'],...]`.
