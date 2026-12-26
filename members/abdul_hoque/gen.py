"""Builds build/index.html for the Abdul Hoque (chairman, 4 no. Narua union) 9:16 reel.
Palette: Redoan's Lavender Paper / Plum Night. Every cue is read from build/timings.json, so retiming the voice re-syncs all visuals.
Map boundaries: geoBoundaries gbOpen BGD ADM3 (CC BY 4.0) via npm bangladesh-geojson (see ../jamal_hossain/map/SOURCE.json).
run: python3 -I gen.py   (from members/abdul_hoque)"""
import json, math, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
ICONS = os.path.join(HERE, '../../.claude/skills/sayem-reel-engine/assets/icons')
TM = json.load(open(os.path.join(HERE, 'build/timings.json')))
L = {l['n']: l for l in TM['lines']}
def W(n, k): return round(L[n]['words'][k][1], 2)      # start of word k of line n
def LS(n): return round(L[n]['start'], 2)
def LE(n): return round(L[n]['end'], 2)
def SC(n): return round(max(0, L[n]['start'] - 0.22), 2)  # scene cut just before a line

P, HL, DHL, DT, DS = '#6B2FA0', '#C34DD6', '#E07BF0', '#F4F0F8', '#B9A9C6'

def ic(name, size, sw=1.7):
    s = open(f'{ICONS}/{name}.svg').read()
    s = re.sub(r'<!--.*?-->', '', s, flags=re.S).strip()
    s = re.sub(r'\sclass="[^"]*"', '', s)
    s = re.sub(r'width="24"', f'width="{size}"', s, count=1); s = re.sub(r'height="24"', f'height="{size}"', s, count=1)
    s = re.sub(r'stroke-width="[\d.]+"', f'stroke-width="{sw}"', s, count=1)
    return re.sub(r'\s+', ' ', s)

def tile(name, size, dark=True, color=None):
    c = color or (DT if dark else P)
    return f'<div class="gt {"d" if dark else "l"}" style="width:{size}px;height:{size}px;color:{c}">{ic(name, int(size*.56))}</div>'

def photo(src, w, h, cap, rot, t, x, y, dark=False):
    return f'''<div class="el" style="left:{x}px;top:{y}px" data-in="{t}" data-sfx="pop">
 <div class="frame{' dk' if dark else ''}" data-fx="card3d" data-t="{t}" data-r="{rot}"><i class="tape"></i><div style="width:{w}px;height:{h}px;overflow:hidden;border-radius:8px"><img data-fx="kb" data-t="{t}" src="img/{src}" style="width:{w}px;height:{h}px;object-fit:cover;display:block"></div><div class="cap2">{cap}</div></div>
</div>'''

def popdisc(src, cx, cy, r, iw, ih, dx, t, fill, sheen_t, popup=300):
    d = 2*r; H = d+popup
    return f'''<div class="el" style="left:{cx-r}px;top:{cy-r-popup}px;width:{d}px;height:{H}px" data-in="{t}" data-sfx="0"><div data-fx="glassin" data-t="{t+0.02}" style="position:absolute;inset:0;transform-origin:50% {popup+r}px">
  <div class="gdisc" style="position:absolute;left:0;top:{popup}px;width:{d}px;height:{d}px"><i class="gfill" style="background:{fill}"></i><i class="gsheen" data-fx="sheen" data-t="{sheen_t}"></i></div>
  <div style="position:absolute;left:0;top:0;width:{d}px;height:{H}px;border-radius:0 0 {r}px {r}px;overflow:hidden;z-index:2"><img data-fx="rise" data-t="{t+0.05}" src="img/{src}" style="position:absolute;left:{(d-iw)//2+dx}px;top:{H-ih+8}px;width:{iw}px;height:{ih}px;filter:drop-shadow(0 12px 24px rgba(0,0,0,.35))"></div>
 </div></div>'''

BEAMS3 = '<div class="beams"><i class="beam" style="left:180px" data-fx="beam" data-a="-16"></i><i class="beam" style="left:450px" data-fx="beam" data-a="0"></i><i class="beam" style="left:720px" data-fx="beam" data-a="16"></i></div>'
def ring(cx, cy, r, t, col=DHL, w=6, dur=1.1):
    s = 2*r+40
    return f'<svg class="abs" style="left:{cx-r-20}px;top:{cy-r-20}px" width="{s}" height="{s}" viewBox="0 0 {s} {s}"><circle data-draw="{t},{dur}" cx="{s/2}" cy="{s/2}" r="{r}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" transform="rotate(-90 {s/2} {s/2})" style="filter:drop-shadow(0 0 10px {col})"/></svg>'

# ---------- map geometry ----------
g = json.load(open(os.path.join(HERE, '../jamal_hossain/map/bd_upazilas.geojson')))
CL = math.cos(math.radians(23.6)); K = 1000
def Pj(lon, lat): return ((lon - 88.0) * CL * K, (26.7 - lat) * K)
def rings(geom): return geom['coordinates'] if geom['type'] == 'Polygon' else [r for p in geom['coordinates'] for r in p]
paths = []; dpts = []; upts = []; allp = []
for f in g['features']:
    p = f['properties']; d = ''
    for r in rings(f['geometry']):
        pts = [Pj(*c[:2]) for c in r]; allp += pts
        d += 'M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + 'Z'
        if p.get('district_name') == 'Rajbari': dpts += pts
        if p.get('name') == 'Baliakandi': upts += pts
    cls = 'up' if p.get('name') == 'Baliakandi' else ('di' if p.get('district_name') == 'Rajbari' else 'bd')
    paths.append(f'<path class="{cls}" d="{d}"/>')
assert upts and dpts, 'Rajbari / Baliakandi not found in map data'
def box(pts): xs = [x for x, _ in pts]; ys = [y for _, y in pts]; return min(xs), min(ys), max(xs), max(ys)
bx, db, ub = box(allp), box(dpts), box(upts)
uc = ((ub[0]+ub[2])/2, (ub[1]+ub[3])/2)
def cam(cx, cy, w, ty=820):  # put (cx,cy) at screen y=ty
    h = w*1920/1080; return cx, cy + (960-ty)/1920*h, w
M0 = LS(2)
W0 = (bx[2]-bx[0])*1.2
KEYS = [(M0, (bx[0]+bx[2])/2, (bx[1]+bx[3])/2+250, W0*1.08), (M0+0.9, (bx[0]+bx[2])/2, (bx[1]+bx[3])/2+230, W0),
        (M0+0.9,) + cam((db[0]+db[2])/2, (db[1]+db[3])/2, (db[2]-db[0])*2.2),
        (W(2, 3)-0.2,) + cam((db[0]+db[2])/2, (db[1]+db[3])/2, (db[2]-db[0])*2.2),
        (W(3, 0),) + cam(uc[0], uc[1], (ub[2]-ub[0])*2.4),
        (LE(3)+0.5,) + cam(uc[0], uc[1], (ub[2]-ub[0])*2.1)]
KEYS = [KEYS[0], KEYS[1], (M0+1.9,) + KEYS[2][1:], KEYS[3] if KEYS[3][0] > M0+1.9 else (M0+2.0,) + KEYS[3][1:], KEYS[4], KEYS[5]]
MAPT = dict(t_di=M0+1.3, t_up=W(3, 0)-0.2)

S = []
# S0 DARK · salam — suit cutout in glass disc
S.append(f'''<div class="scene dark" data-s="0">
 <div class="stage">{BEAMS3}
  <div class="el" style="left:180px;top:250px;width:720px;height:720px;border-radius:50%;background:radial-gradient(circle,rgba(224,123,240,.38),rgba(224,123,240,0) 65%)" data-in="0.05" data-a="fade" data-sfx="0"></div>
  <div class="el" style="left:190px;top:260px" data-in="0" data-a="fade" data-sfx="0"><div data-fx="orbit" data-t="0"><svg width="700" height="700" viewBox="0 0 700 700"><circle cx="350" cy="350" r="340" fill="none" stroke="rgba(244,240,248,.45)" stroke-width="3" stroke-dasharray="4 18" stroke-linecap="round"/><circle cx="350" cy="10" r="9" fill="{DHL}"/><circle cx="10" cy="350" r="6" fill="{DT}"/></svg></div></div>
  {ring(540, 610, 318, 0.15)}
  {popdisc('cut_suit.png', 540, 610, 300, 780, 742, 0, 0, 'radial-gradient(circle at 50% 40%,#C34DD6,#6B2FA0 75%)', 0.55)}
  <div class="el big" style="left:0;right:0;top:1060px;font-size:96px;color:{DT}" data-in="0.1" data-sfx="0">আসসালামু <span class="glow" data-gl="{W(1,1)}">আলাইকুম</span></div>
 </div>
</div>''')

# S1 DARK · map: Bangladesh -> Rajbari -> Baliakandi -> pin (when the union is named)
S.append(f'''<div class="scene dark" data-s="{SC(2)}">
 <div class="stage">
  <svg id="map" class="abs" style="left:0;top:0" width="1080" height="1920" data-fx="mapcam"><defs><filter id="gl"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><g id="mg">{''.join(paths)}</g></svg>
  <div class="el" style="left:0;right:0;top:200px;text-align:center" data-in="{M0+0.1}" data-out="{MAPT['t_di']}" data-sfx="tick"><span class="lab">বাংলাদেশ</span></div>
  <div class="el" style="left:0;right:0;top:200px;text-align:center" data-in="{MAPT['t_di']+0.1}" data-out="{MAPT['t_up']}" data-sfx="tick"><span class="lab hot">রাজবাড়ী জেলা</span></div>
  <div class="el" style="left:0;right:0;top:200px;text-align:center" data-in="{MAPT['t_up']+0.1}" data-sfx="tick"><span class="lab light">বালিয়াকান্দি উপজেলা</span></div>
  <div class="el" style="left:478px;top:660px" data-in="{W(3,3)-0.1}" data-a="pop" data-sfx="thud"><div data-fx="pindrop" data-t="{W(3,3)-0.1}"><svg width="124" height="160" viewBox="0 0 62 80" style="filter:drop-shadow(0 0 18px rgba(224,123,240,.9))"><path d="M31 78C14 54 4 41 4 28a27 27 0 0 1 54 0c0 13-10 26-27 50z" fill="{HL}" stroke="#fff" stroke-width="3"/><circle cx="31" cy="28" r="10" fill="#fff"/></svg></div></div>
  <div class="abs" style="left:540px;top:820px"><i class="rip" data-fx="ripple" data-t="{W(3,3)}"></i><i class="rip" data-fx="ripple" data-t="{W(3,3)+0.3}"></i></div>
  <div class="el" style="left:0;right:0;margin:auto;top:900px;width:max-content" data-in="{W(3,3)+0.15}" data-a="pop" data-sfx="chime"><span class="pill" style="background:#fff;color:{P};font-size:52px;padding:16px 40px;box-shadow:0 20px 40px -12px rgba(0,0,0,.5)">৪ নং নারুয়া ইউনিয়ন</span></div>
  <div class="el" style="left:0;right:0;margin:auto;top:1020px;width:max-content" data-in="{W(3,5)}" data-sfx="0"><span style="font:700 42px/1.3 var(--font);color:{DT}">ইউনিয়ন পরিষদ <span class="glow" data-gl="{W(3,6)}">নির্বাচন</span></span></div>
  <div class="abs" style="left:0;right:0;bottom:250px;text-align:center;font:500 20px/1 Montserrat;color:rgba(244,240,248,.45)">Map boundaries © geoBoundaries, CC BY 4.0</div>
 </div>
</div>''')

# S2 LIGHT · a union is not a few villages: union gate photo + houses lighting up
houses = ''
for i in range(12):
    x = 70 + (i % 6)*160; y = 1020 + (i//6)*140; t = round(W(5, 0) + i*0.09, 2)
    houses += f'<div class="el" style="left:{x}px;top:{y}px" data-in="{t}" data-a="pop" data-sfx="{"pop" if i % 4 == 0 else "0"}"><div class="hs">{ic("lucide-house", 70, 1.8)}</div></div>'
S.append(f'''<div class="scene light" data-s="{SC(4)}">
 <div class="stage">
  {photo('up_gate.jpg', 600, 420, '৪ নং নারুয়া ইউনিয়ন পরিষদ', -3, LS(4), 225, 150)}
  <div class="el h" style="top:740px;font-size:62px" data-in="{W(4,0)}">শুধু কয়েকটি <span class="hl" data-hl="{W(4,5)}">গ্রাম</span> নয়,</div>
  <div class="el h" style="top:850px;font-size:72px" data-in="{W(5,0)}"><span class="hl" data-hl="{W(5,0)}">হাজারো পরিবারের</span></div>
  {houses}
  <div class="el" style="left:0;right:0;margin:auto;top:1320px;width:max-content" data-in="{W(5,2)}" data-a="pop" data-sfx="chime"><div class="chipL">{ic('lucide-heart', 46, 2)}স্বপ্ন আর <span class="hl" data-hl="{W(5,4)}">ভরসা</span></div></div>
 </div>
</div>''')

# S3 DARK · candidate intro + lower third
S.append(f'''<div class="scene dark" data-s="{SC(6)}">
 <div class="stage">{BEAMS3}
  <div class="el h" style="top:170px;font-size:56px;color:{DS}" data-in="{W(6,0)}">সেই <span class="glow" data-gl="{W(6,1)}">ভরসার</span> জায়গায়</div>
  <div class="el h" style="top:260px;font-size:44px;color:{DS}" data-in="{W(6,3)}">নীরবে মানুষের জন্য কাজ করে চলেছেন</div>
  {ring(540, 760, 300, W(6,3), DHL, 5, 1.4)}
  {popdisc('cut_suit.png', 540, 760, 285, 740, 704, 0, W(6,3), 'radial-gradient(circle at 50% 40%,#4A1E5C,#22102B 80%)', W(7,0))}
  <div class="el" style="left:0;right:0;margin:auto;top:1110px;width:max-content" data-in="{W(7,1)}" data-a="pop" data-sfx="tick"><div class="glass" style="padding:12px 30px;border-radius:999px;font:700 40px/1.3 var(--font);color:{DHL}">বিশিষ্ট ব্যবসায়ী ও <span class="glow" data-gl="{W(7,4)}">সমাজসেবক</span></div></div>
  <div class="el" style="left:0;right:0;margin:auto;top:1205px;width:max-content" data-in="{W(7,5)}" data-a="up" data-sfx="thud"><div style="background:linear-gradient(90deg,#C34DD6,#8A3BC4);border-radius:22px;padding:16px 48px 22px;box-shadow:0 20px 40px -12px rgba(0,0,0,.6),0 0 34px rgba(224,123,240,.45);font:800 92px/1.25 var(--font);color:#fff">মোঃ আব্দুল হক</div></div>
 </div>
</div>''')

# S4 LIGHT · qualities + known face in every village (elder photo)
quals = ''
for i, (n, wd, t) in enumerate([('lucide-shield-check', 'সৎ', W(8,1)), ('lucide-smile', 'সহজ-সরল', W(8,2)), ('lucide-heart', 'ভালো মানুষ', W(8,4))]):
    x = 60 + i*330
    quals += f'<div class="el card" style="left:{x}px;top:230px;width:300px;height:250px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px" data-in="{t}" data-a="pop" data-float>{tile(n, 110, False)}<span style="font:800 44px/1.2 var(--font);color:{P};white-space:nowrap">{wd}</span></div>'
S.append(f'''<div class="scene light" data-s="{SC(8)}">
 <div class="stage">
  <div class="el eyebrow" style="top:140px;font-size:34px" data-in="{W(8,0)}">একজন মানুষ হিসেবে</div>
  {quals}
  {photo('elder.jpg', 760, 428, 'এলাকার মুরুব্বির সাথে', -2, W(8,7), 150, 600)}
  <div class="el h" style="top:1200px;font-size:60px" data-in="{W(8,7)}">গ্রামে গ্রামে সবার</div>
  <div class="el h" style="top:1290px;font-size:70px" data-in="{W(8,11)}"><span class="hl" data-hl="{W(8,11)}">পরিচিত মুখ</span></div>
 </div>
</div>''')

# S5 DARK · works: road repair, tubewell
S.append(f'''<div class="scene dark" data-s="{SC(9)}">
 <div class="stage">{BEAMS3}
  {photo('road_people.jpg', 640, 288, 'ভাঙা রাস্তা মেরামত', -4, W(9,0), 60, 170, True)}
  {photo('tubewell.jpg', 560, 412, 'বিশুদ্ধ পানির নলকূপ', 4, W(9,4), 440, 600, True)}
  <div class="el" style="left:96px;top:640px" data-in="{W(9,1)}" data-a="pop" data-sfx="0">{tile('tabler-road', 130)}</div>
  <div class="el" style="left:96px;top:800px" data-in="{W(9,5)}" data-a="pop" data-sfx="0">{tile('lucide-droplets', 130, True, '#9FD8FF')}</div>
  <div class="el glowcard" style="left:96px;top:1180px;width:888px;height:150px;display:flex;align-items:center;justify-content:center;gap:24px" data-in="{W(10,0)}"><span style="color:{DHL}">{ic('tabler-heart-handshake', 70, 1.8)}</span><span style="font:700 48px/1.2 var(--font);color:{DT}">প্রয়োজনে <span class="glow" data-gl="{W(10,3)}">পাশে</span>, বারবার</span></div>
 </div>
</div>''')

# S6 LIGHT · day or night, listening: day meeting + night meeting
S.append(f'''<div class="scene light" data-s="{SC(11)}">
 <div class="stage">
  {photo('meet_day.jpg', 520, 390, 'দিনের সভায়', -4, W(11,1), 60, 170)}
  {photo('meet_night.jpg', 520, 364, 'রাতের সভায়', 4, W(11,3), 500, 640)}
  <div class="el" style="left:640px;top:220px" data-in="{W(11,1)}" data-a="pop" data-sfx="0">{tile('lucide-sun', 150, False, '#E0A100')}</div>
  <div class="el" style="left:150px;top:700px" data-in="{W(11,3)}" data-a="pop" data-sfx="0">{tile('lucide-moon', 150, False, P)}</div>
  <div class="el h" style="top:1170px;font-size:58px" data-in="{W(11,4)}">সাধারণ মানুষের কথা</div>
  <div class="el h" style="top:1260px;font-size:70px" data-in="{W(11,7)}">শুনেছেন <span class="hl" data-hl="{W(11,8)}">মন দিয়ে</span></div>
 </div>
</div>''')

# S7 DARK · kinetic: development not in words but in work
S.append(f'''<div class="scene dark" data-s="{SC(12)}">
 <div class="stage">{BEAMS3}
  <div class="el h" style="top:330px;font-size:48px;color:{DS}" data-in="{W(12,0)}">তিনি বিশ্বাস করেন</div>
  <div class="el" style="left:0;right:0;top:0;bottom:0" data-in="{W(12,3)}" data-out="{W(12,7)}" data-sfx="0">
   <div class="el big" style="left:0;right:0;top:600px;font-size:120px;color:{DT}" data-in="{W(12,3)}" data-sfx="0">উন্নয়ন</div>
   <div class="el big" style="left:0;right:0;top:780px;font-size:90px;color:{DS}" data-in="{W(12,4)}" data-sfx="0">শুধু কথায় <s style="text-decoration-color:{DHL};text-decoration-thickness:8px">নয়</s></div>
  </div>
  <div class="el" style="left:465px;top:520px" data-in="{W(12,7)}" data-a="pop" data-sfx="chime">{tile('lucide-briefcase', 150, True, DHL)}</div>
  <div class="el big" style="left:0;right:0;top:730px;font-size:120px;color:{DT}" data-in="{W(12,7)}" data-sfx="0"><span class="gpill" data-gp="{W(12,7)}">কাজে</span></div>
  <div class="el big" style="left:0;right:0;top:900px;font-size:96px;color:{DT}" data-in="{W(12,8)}" data-sfx="0"><span class="glow" data-gl="{W(12,8)}">প্রমাণ</span> করতে হয়</div>
 </div>
</div>''')

# S8 LIGHT · five pledges (from his own poster)
pl = [('tabler-road', 'উন্নত রাস্তা ও যোগাযোগ', W(14,0)), ('lucide-graduation-cap', 'শিক্ষা ও তরুণদের এগিয়ে নেওয়া', W(14,4)),
      ('lucide-stethoscope', 'হাতের কাছে চিকিৎসা', W(15,0)), ('lucide-sprout', 'কৃষি ও কাজের সুযোগ', W(15,3)), ('lucide-scale', 'সবার জন্য ন্যায়বিচার', W(16,1))]
rows = ''
for i, (n, txt, t) in enumerate(pl):
    rows += f'<div class="el" style="left:96px;top:{430+i*190}px" data-in="{t}" data-a="left" data-sfx="tick"><div class="prow">{tile(n, 130, False)}<span>{txt}</span></div></div>'
S.append(f'''<div class="scene light" data-s="{SC(13)}">
 <div class="stage">
  <div class="el eyebrow" style="top:170px;font-size:36px" data-in="{W(13,0)}">তাই এবার</div>
  <div class="el h" style="top:250px;font-size:84px" data-in="{W(13,2)}">তাঁর <span class="hl" data-hl="{W(13,3)}">অঙ্গীকার</span></div>
  {rows}
 </div>
</div>''')

# S9 DARK · nine wards around Narua, then modern / peaceful / prosperous
wards = ''
bn = '১২৩৪৫৬৭৮৯'
for i in range(9):
    a = -math.pi/2 + i*2*math.pi/9; x = 540 + 330*math.cos(a); y = 640 + 330*math.sin(a); t = round(W(17,0) + i*0.12, 2)
    wards += f'<div class="el" style="left:{x-52:.0f}px;top:{y-52:.0f}px" data-in="{t}" data-a="pop" data-sfx="{"pop" if i % 3 == 0 else "0"}"><div class="wd">{bn[i]}</div></div>'
lines = ''.join(f'<path data-draw="{round(W(17,2)+i*0.06,2)},0.5" d="M540 640 L{540+330*math.cos(-math.pi/2+i*2*math.pi/9):.0f} {640+330*math.sin(-math.pi/2+i*2*math.pi/9):.0f}" stroke="rgba(224,123,240,.6)" stroke-width="3"/>' for i in range(9))
vis = ''
for i, (n, wd, t) in enumerate([('lucide-building-2', 'আধুনিক', W(18,4)), ('tabler-heart-handshake', 'শান্তিপূর্ণ', W(18,5)), ('lucide-trending-up', 'সমৃদ্ধ', W(18,7))]):
    x = 75 + i*320
    vis += f'<div class="el" style="left:{x}px;top:1110px;width:290px;text-align:center" data-in="{t}" data-a="pop" data-float><div style="display:flex;justify-content:center">{tile(n, 150)}</div><div style="font:800 46px/1.3 var(--font);color:{DT};margin-top:14px">{wd}</div></div>'
S.append(f'''<div class="scene dark" data-s="{SC(17)}">
 <div class="stage">{BEAMS3}
  <div class="el h" style="top:150px;font-size:56px" data-in="{W(17,0)}"><span class="glow" data-gl="{W(17,0)}">নয়টি ওয়ার্ড</span>, প্রতিটি গ্রাম</div>
  <svg class="abs" style="left:0;top:0" width="1080" height="1300" viewBox="0 0 1080 1300">{lines}</svg>
  {wards}
  <div class="el" style="left:430px;top:530px" data-in="{W(17,4)}" data-a="pop" data-sfx="chime"><div class="hub">নারুয়া</div></div>
  {vis}
 </div>
</div>''')

# S10 LIGHT · his slogan with poster
S.append(f'''<div class="scene light" data-s="{SC(19)}">
 <div class="stage">
  {photo('poster_slogan.jpg', 420, 630, 'তাঁর অঙ্গীকার', -4, LS(19), 330, 140)}
  <div class="el big" style="left:0;right:0;top:960px;font-size:104px;color:{P}" data-in="{W(19,0)}" data-sfx="0">ব্যক্তি নয়,</div>
  <div class="el big" style="left:0;right:0;top:1100px;font-size:96px" data-in="{W(19,2)}" data-sfx="0"><span class="hl" data-hl="{W(19,2)}">সামাজিক উন্নয়নই</span></div>
  <div class="el h" style="top:1250px;font-size:64px" data-in="{W(19,4)}">আমাদের অঙ্গীকার</div>
 </div>
</div>''')

# S11 DARK · end card
T_END = LS(20)
S.append(f'''<div class="scene dark" data-s="{SC(20)}" data-origin="540,960">
 <div class="stage">{BEAMS3}
  <div class="el eyebrow" style="top:70px;font-size:32px;color:{DS}" data-in="{T_END}">৪ নং নারুয়া ইউনিয়ন পরিষদ নির্বাচন</div>
  {ring(540, 480, 286, T_END+0.2, DHL, 6, 1.0)}
  {popdisc('cut_pink.png', 540, 480, 270, 600, 594, 0, T_END, 'radial-gradient(circle at 50% 40%,#C34DD6,#6B2FA0 75%)', T_END+0.7, 220)}
  <div class="el" style="left:0;right:0;margin:auto;top:800px;width:max-content" data-in="{W(20,5)}" data-a="pop"><span class="pill" style="background:{HL};color:#fff;font-size:44px;padding:14px 38px">চেয়ারম্যান পদপ্রার্থী</span></div>
  <div class="el big" style="left:0;right:0;top:890px;font-size:100px;color:{DT}" data-in="{W(20,7)}" data-sfx="thud">মোঃ <span class="glow" data-gl="{W(20,8)}">আব্দুল হক</span></div>
  <div class="el" style="left:0;right:0;top:1040px;text-align:center;font:700 40px/1.3 var(--font);color:{DS};font-style:italic" data-in="{W(20,9)+0.3}" data-sfx="0">“ব্যক্তি নয়, সামাজিক উন্নয়নই আমাদের অঙ্গীকার”</div>
  <div class="el" style="left:0;right:0;margin:auto;top:1130px;width:max-content" data-in="{W(21,0)}" data-a="pop" data-sfx="sparkle"><div style="background:#fff;color:{P};border-radius:999px;padding:16px 44px;font:800 46px/1.3 var(--font);box-shadow:0 18px 36px -12px rgba(0,0,0,.6)">আপনাদের দোয়া ও <span class="hl" data-hl="{W(21,3)}">সমর্থনই</span> শক্তি</div></div>
 </div>
</div>''')

# S12 DARK · creator credit
C0 = round(TM['voice_end'] + 2.4, 2)
S.append(f'''<div class="scene dark" data-s="{C0}" data-origin="540,960">
 <div class="stage">{BEAMS3}
  <div class="el" style="left:390px;top:470px;width:300px;height:300px;border-radius:50%;overflow:hidden;border:6px solid {DHL};box-shadow:0 0 60px rgba(224,123,240,.55)" data-in="{C0+0.25}" data-a="pop" data-sfx="sparkle"><img src="img/photo.png" style="width:100%;height:100%;object-fit:cover"></div>
  {ring(540, 620, 174, C0+0.4, DHL, 3, 1.0)}
  <div class="el" style="left:0;right:0;top:830px;text-align:center;font:600 40px/1 Montserrat;letter-spacing:.18em;color:{DS}" data-in="{C0+0.6}" data-sfx="0">CREATED BY</div>
  <div class="el" style="left:0;right:0;top:890px;text-align:center;font:800 104px/1.1 Montserrat;color:{DT}" data-in="{C0+0.75}" data-sfx="0"><span class="glow" data-gl="{C0+0.9}">Sayem Jamil</span></div>
  <div class="el" style="left:0;right:0;top:1030px;text-align:center;font:600 40px/1.2 Montserrat;color:{DS}" data-in="{C0+1.0}" data-sfx="0">Graphic Designer &amp; Video Editor</div>
  <div class="el" style="left:0;right:0;top:1110px;display:flex;justify-content:center;gap:26px" data-in="{C0+1.2}" data-sfx="0">
   <img class="el tool" src="img/tool_0.png" data-in="{C0+1.25}" data-a="pop" style="position:relative;--g:#B98CFF">
   <img class="el tool" src="img/tool_1.png" data-in="{C0+1.35}" data-a="pop" data-sfx="0" style="position:relative;--g:#31A8FF">
   <img class="el tool" src="img/tool_2.png" data-in="{C0+1.45}" data-a="pop" data-sfx="0" style="position:relative;--g:#EA77FF">
   <img class="el tool" src="img/tool_3.png" data-in="{C0+1.55}" data-a="pop" data-sfx="0" style="position:relative;--g:#FF9A00">
  </div>
  <div class="el glowcard cta" style="top:1290px;left:150px;width:780px;height:96px" data-in="{C0+1.8}" data-sfx="tick"><div class="ic" style="width:58px;height:58px"><svg width="34" height="34" viewBox="0 0 26 26"><path d="M13 2a11 11 0 0 0-9.5 16.5L2 24l5.7-1.5A11 11 0 1 0 13 2z" fill="none" stroke="#F4F0F8" stroke-width="2.4" stroke-linejoin="round"/></svg></div><span class="k" style="font-size:30px;width:170px">WhatsApp</span><span class="v" style="font-size:42px">01620141960</span></div>
 </div>
</div>''')
END = round(C0 + 4.4, 2)

CSS = '''
.gdisc{position:relative;width:600px;height:600px;border-radius:50%;overflow:hidden;background:linear-gradient(145deg,rgba(255,255,255,.42),rgba(255,255,255,.10) 45%,rgba(224,123,240,.22));border:2px solid rgba(255,255,255,.7);backdrop-filter:blur(16px);box-shadow:0 30px 80px rgba(0,0,0,.45),inset 0 2px 0 rgba(255,255,255,.8),inset 0 -12px 30px rgba(0,0,0,.18)}
.gdisc::after{content:"";position:absolute;left:12%;right:12%;top:3%;height:20%;border-radius:50%;background:linear-gradient(180deg,rgba(255,255,255,.55),rgba(255,255,255,0));pointer-events:none;z-index:3}
.gfill{position:absolute;inset:26px;border-radius:50%;box-shadow:inset 0 0 40px rgba(0,0,0,.35);z-index:1}
.gsheen{position:absolute;top:-20%;left:0;width:34%;height:140%;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.55),rgba(255,255,255,0));transform:translateX(-200%) rotate(20deg);z-index:2;pointer-events:none}
#root{width:1080px;height:1920px}
#cap{left:96px;right:96px;bottom:300px;height:150px}
.h{left:96px;right:96px}
.frame{position:relative;background:#fff;padding:14px 14px 62px;border-radius:16px;box-shadow:0 6px 16px rgba(110,102,128,.16),0 34px 60px -20px rgba(107,47,160,.4)}
.frame.dk{background:linear-gradient(160deg,rgba(255,255,255,.18),rgba(255,255,255,.04));border:1.5px solid rgba(224,123,240,.6);box-shadow:0 0 50px rgba(224,123,240,.25),0 40px 70px -20px rgba(0,0,0,.6)}
.frame .cap2{position:absolute;left:0;right:0;bottom:14px;text-align:center;font:700 30px/1.2 var(--font);color:#6B2FA0}
.frame.dk .cap2{color:#F4F0F8}
.tape{position:absolute;top:-18px;left:50%;width:150px;height:38px;margin-left:-75px;background:rgba(195,77,214,.32);border-radius:4px;transform:rotate(-3deg);z-index:2}
.gt svg{position:relative;z-index:1}
.chipL{display:flex;align-items:center;gap:18px;height:100px;padding:0 40px 0 30px;border-radius:50px;font:800 48px/1 var(--font);width:max-content;background:#fff;color:#6B2FA0;box-shadow:var(--shadow)}
.chipL svg{color:#C34DD6}
.hs{width:120px;height:120px;border-radius:30px;background:#fff;box-shadow:var(--shadow);display:flex;align-items:center;justify-content:center;color:#C34DD6}
.prow{display:flex;align-items:center;gap:34px;font:800 50px/1.3 var(--font);color:#6B2FA0;white-space:nowrap}
.wd{width:104px;height:104px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:800 48px/1 var(--font);color:#fff;background:linear-gradient(150deg,#C34DD6,#6B2FA0);border:3px solid rgba(255,255,255,.7);box-shadow:0 0 30px rgba(224,123,240,.5)}
.hub{width:220px;height:220px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:800 54px/1 var(--font);color:#22102B;background:radial-gradient(circle at 40% 35%,#fff,#E9D5F2);box-shadow:0 0 60px rgba(224,123,240,.7)}
.lab{display:inline-block;font:800 64px/1.3 var(--font);color:#F4F0F8;background:rgba(255,255,255,.08);border:1.5px solid rgba(255,255,255,.3);border-radius:999px;padding:10px 44px}
.lab.hot{color:#fff;background:rgba(195,77,214,.9);border-color:rgba(255,255,255,.5)}
.lab.light{color:#22102B;background:#fff;border-color:#fff}
.rip{position:absolute;left:-40px;top:-40px;width:80px;height:80px;border-radius:50%;border:4px solid #E07BF0;opacity:0}
#map path{vector-effect:non-scaling-stroke;stroke-linejoin:round}
'''

HTML = f'''<!DOCTYPE html>
<html lang="bn"><head><meta charset="utf-8"><title>Abdul_Hoque_9x16</title>
<link rel="stylesheet" href="engine/engine.css"><style>{CSS}</style></head><body>
<div id="root">
{chr(10).join(S)}
<div id="cap"><div class="t"></div></div>
</div>
<script>
window.VIDEO={{end:{END},origin:[540,960],revealRadius:2250,host:null,captions:{{hideAt:{round(TM['voice_end']+0.4,2)},maxWords:5}},logos:{{}},
 extraCues:[[0.02,'whoosh'],[0.6,'sparkle'],[{M0+0.9},'whoosh'],[{MAPT['t_up']},'whoosh'],[{C0-0.45},'riser'],[{C0+0.25},'thud'],[{C0+2.3},'bell']]}};
</script>
<script src="data.js"></script>
<script src="logos.js"></script>
<script src="engine/engine.js"></script>
<script>
const _c=x=>Math.min(1,Math.max(0,x));const io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
FX.card3d=(el,t)=>{{const p=1-Math.pow(1-_c((t-+el.dataset.t)/.95),3);const r=+el.dataset.r;const d=Math.sin((t-+el.dataset.t)*.9)*1.2;
 el.style.transform=`perspective(1600px) rotateY(${{(1-p)*-32+d}}deg) rotateX(${{(1-p)*12}}deg) rotate(${{r*(0.4+0.6*p)}}deg)`;}};
FX.kb=(el,t)=>{{const p=_c((t-+el.dataset.t)/7);el.style.transform=`scale(${{1.12-0.1*p}})`;}};
FX.glassin=(el,t)=>{{const x=_c((t-+el.dataset.t)/.75);const c1=1.70158,c3=c1+1;const b=x<=0?0:1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2);el.style.transform=`scale(${{b}}) rotate(${{-28*(1-x)*(1-x)}}deg)`;el.style.opacity=_c(x*4);}};
FX.sheen=(el,t)=>{{const x=_c((t-+el.dataset.t)/.7);el.style.transform=`translateX(${{-200+520*(1-Math.pow(1-x,2))}}%) rotate(20deg)`;}};
FX.rise=(el,t)=>{{const x=_c((t-+el.dataset.t)/.9);const e=1-Math.pow(1-x,3);el.style.transform=`translateY(${{(1-e)*260}}px) scale(${{1.15-0.15*e}})`;el.style.transformOrigin="50% 100%";}};
FX.orbit=(el,t)=>{{el.style.transform=`rotate(${{t*22}}deg)`;}};
const KEYS={json.dumps(KEYS)};const MT={json.dumps(MAPT)};const M0={M0};
const PATHS=[...document.querySelectorAll('#mg path')];
const BASE=[244,240,248,.10],DI=[195,77,214,.85],UP=[255,255,255,.95];
FX.mapcam=(el,t)=>{{let i=0;while(i<KEYS.length-2&&t>KEYS[i+1][0])i++;const a=KEYS[i],b=KEYS[i+1];
 const p=io(_c((t-a[0])/Math.max(1e-6,b[0]-a[0])));const w=Math.exp(Math.log(a[3])+(Math.log(b[3])-Math.log(a[3]))*p);
 const cx=a[1]+(b[1]-a[1])*p,cy=a[2]+(b[2]-a[2])*p,h=w*1920/1080;el.setAttribute('viewBox',`${{cx-w/2}} ${{cy-h/2}} ${{w}} ${{h}}`);
 const dr=_c((t-M0)/0.8),pc=_c((t-MT.t_di)/.4),ph=_c((t-MT.t_up)/.4);
 PATHS.forEach(pa=>{{pa.style.strokeDasharray='1 1';pa.setAttribute('pathLength','1');pa.style.strokeDashoffset=(1-io(dr))+'';
  let c=BASE.slice(),sw=1.2,sc='rgba(185,169,198,.5)';
  if(pa.classList.contains('di')||pa.classList.contains('up')){{c=BASE.map((v,k)=>v+(DI[k]-v)*pc);sc=`rgba(255,255,255,${{.45+.4*pc}})`;sw=1.2+0.8*pc;}}
  if(pa.classList.contains('up')){{c=c.map((v,k)=>v+(UP[k]-v)*ph);sw=1.2+2.3*ph;sc=ph>0?'#E07BF0':sc;pa.style.filter=ph>0?'url(#gl)':'';}}
  pa.style.fill=`rgba(${{c[0]|0}},${{c[1]|0}},${{c[2]|0}},${{c[3].toFixed(3)}})`;pa.style.stroke=sc;pa.style.strokeWidth=sw;}});
 document.getElementById('mg').style.opacity=_c((t-M0)/0.35);}};
FX.pindrop=(el,t)=>{{const x=_c((t-+el.dataset.t)/.45);const b=1-Math.pow(1-x,2);const bounce=Math.sin(_c((t-+el.dataset.t-.45)/.3)*Math.PI)*12;
 el.style.transform=`translateY(${{-260*(1-b)-bounce}}px)`;el.style.opacity=_c(x*5);}};
FX.ripple=(el,t)=>{{const x=(t-+el.dataset.t)/1.0;if(x<0||x>1){{el.style.opacity=0;return;}}el.style.transform=`scale(${{1+5*x}})`;el.style.opacity=(1-x)*.9;}};
</script>
</body></html>'''
open(os.path.join(HERE, 'build/index.html'), 'w').write(HTML)
print('ok', len(HTML), 'end', END)
