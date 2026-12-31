"""Jamal Hossain v2 (member candidate, ward 4, 10 no. Gollai union): builds build/index.html.
Long voice (30 lines, 141 s). Election palette (green / red / gold), split media + text layouts,
real 3D scenes (build/scenes3d.js, Three.js MIT), steady footage as frame sequences (build/seq/*), persistent candidate
and creator badges, soft tick on every highlight. Every cue comes from build/timings.json.
run: python3 -I gen.py   (from members/jamal_hossain/v2)"""
import json, math, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
ICONS = os.path.join(HERE, '../../../.claude/skills/sayem-reel-engine/assets/icons')
TM = json.load(open(os.path.join(HERE, 'build/timings.json')))
L = {l['n']: l for l in TM['lines']}
def W(n, k): return round(L[n]['words'][k][1], 2)
def LS(n): return round(L[n]['start'], 2)
def LE(n): return round(L[n]['end'], 2)
def SC(n): return round(max(0, L[n]['start'] - 0.25), 2)
VEND = TM['voice_end']
P, HL, GD, DT, DS = '#0B5D3B', '#D7263D', '#F5C542', '#F5F9F2', '#B5D3C0'
NSEQ = {d: len(os.listdir(os.path.join(HERE, 'build/seq', d))) for d in os.listdir(os.path.join(HERE, 'build/seq'))}

def ic(name, size, sw=1.8):
    s = open(f'{ICONS}/{name}.svg').read()
    s = re.sub(r'<!--.*?-->', '', s, flags=re.S).strip(); s = re.sub(r'\sclass="[^"]*"', '', s)
    s = re.sub(r'width="24"', f'width="{size}"', s, count=1); s = re.sub(r'height="24"', f'height="{size}"', s, count=1)
    s = re.sub(r'stroke-width="[\d.]+"', f'stroke-width="{sw}"', s, count=1)
    return re.sub(r'\s+', ' ', s)
def tile(name, size, dark=True, color=None):
    c = color or (DT if dark else P)
    return f'<div class="gt {"d" if dark else "l"}" style="width:{size}px;height:{size}px;color:{c}">{ic(name, int(size*.56))}</div>'
def ring(cx, cy, r, t, col=GD, w=6, dur=1.1):
    s = 2*r+40
    return f'<svg class="abs" style="left:{cx-r-20}px;top:{cy-r-20}px" width="{s}" height="{s}" viewBox="0 0 {s} {s}"><circle data-draw="{t},{dur}" cx="{s/2}" cy="{s/2}" r="{r}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" transform="rotate(-90 {s/2} {s/2})" style="filter:drop-shadow(0 0 10px {col})"/></svg>'
def popdisc(src, cx, cy, r, iw, ih, dx, t, fill, sheen_t, popup=300):
    d = 2*r; H = d+popup
    return f'''<div class="el" style="left:{cx-r}px;top:{cy-r-popup}px;width:{d}px;height:{H}px" data-in="{t}" data-sfx="0"><div data-fx="glassin" data-t="{t+0.02}" style="position:absolute;inset:0;transform-origin:50% {popup+r}px">
  <div class="gdisc" style="position:absolute;left:0;top:{popup}px;width:{d}px;height:{d}px"><i class="gfill" style="background:{fill}"></i><i class="gsheen" data-fx="sheen" data-t="{sheen_t}"></i></div>
  <div style="position:absolute;left:0;top:0;width:{d}px;height:{H}px;border-radius:0 0 {r}px {r}px;overflow:hidden;z-index:2"><img data-fx="rise" data-t="{t+0.05}" src="img/{src}" style="position:absolute;left:{(d-iw)//2+dx}px;top:{H-ih+8}px;width:{iw}px;height:{ih}px;filter:drop-shadow(0 12px 24px rgba(0,0,0,.35))"></div>
 </div></div>'''
def footage(k, x, y, w, h, t, rate=0.9, tag='', side='l'):
    n = NSEQ[k]
    tg = f'<div class="vtag">{ic("lucide-map-pin", 26, 2.2)}{tag}</div>' if tag else ''
    return f'''<div class="el" style="left:{x}px;top:{y}px" data-in="{t}" data-a="{'left' if side=='l' else 'rise'}" data-sfx="whoosh"><div class="vcard" data-fx="card3d" data-t="{t}" data-r="{-2 if side=='l' else 2}" style="width:{w}px;height:{h}px">
 <img data-fx="seq" data-k="{k}" data-n="{n}" data-t="{t}" data-rate="{rate}" src="seq/{k}/001.jpg" style="width:{w}px;height:{h}px;object-fit:cover;display:block">{tg}<i class="vsheen" data-fx="sheen" data-t="{t+0.4}"></i></div></div>'''
def photo(src, x, y, w, h, t, cap='', rot=0, dark=False, sfx='pop', pos='50% 50%'):
    c = f'<div class="cap2">{cap}</div>' if cap else ''
    return f'''<div class="el" style="left:{x}px;top:{y}px" data-in="{t}" data-sfx="{sfx}"><div class="frame{' dk' if dark else ''}{'' if cap else ' nocap'}" data-fx="card3d" data-t="{t}" data-r="{rot}"><div style="width:{w}px;height:{h}px;overflow:hidden;border-radius:10px"><img data-fx="kb" data-t="{t}" src="img/{src}" style="width:{w}px;height:{h}px;object-fit:cover;object-position:{pos};display:block"></div>{c}</div></div>'''
def canvas3d(k, t0, t1, y=200, h=1120, final=0):
    return f'<canvas id="c3_{k}{final}_{int(t0*10)}" class="abs" data-fx="three" data-k="{k}" data-t0="{t0}" data-t1="{t1}" data-final="{final}" width="1080" height="{h}" style="left:0;top:{y}px;width:1080px;height:{h}px"></canvas>'
def pledge_head(n, title, t, dark=False):
    dots = ''.join(f'<i class="{"on" if j < n else ""}"></i>' for j in range(5))
    return f'''<div class="el" style="left:0;right:0;margin:auto;top:200px;width:max-content" data-in="{t}" data-a="pop" data-sfx="chime"><div class="phead{' dk' if dark else ''}"><span class="pnum">{"১২৩৪৫"[n-1]}</span><span>অঙ্গীকার</span><span class="pdots">{dots}</span></div></div>
  <div class="el h" style="top:300px;font-size:58px;{'color:'+DT if dark else ''}" data-in="{t+0.15}">{title}</div>'''
BEAMS = '<div class="beams"><i class="beam" style="left:180px" data-fx="beam" data-a="-16"></i><i class="beam" style="left:450px" data-fx="beam" data-a="0"></i><i class="beam" style="left:720px" data-fx="beam" data-a="16"></i></div>'

S = []
# S0 DARK · Bismillah + salam (suit cutout)
S.append(f'''<div class="scene dark" data-s="0">
 <div class="stage">{BEAMS}
  <div class="el" style="left:180px;top:290px;width:720px;height:720px;border-radius:50%;background:radial-gradient(circle,rgba(245,197,66,.30),rgba(245,197,66,0) 65%)" data-in="0.05" data-a="fade" data-sfx="0"></div>
  <div class="el" style="left:190px;top:300px" data-in="0" data-a="fade" data-sfx="0"><div data-fx="orbit" data-t="0"><svg width="700" height="700" viewBox="0 0 700 700"><circle cx="350" cy="350" r="340" fill="none" stroke="rgba(245,249,242,.4)" stroke-width="3" stroke-dasharray="4 18" stroke-linecap="round"/><circle cx="350" cy="10" r="9" fill="{GD}"/></svg></div></div>
  {ring(540, 650, 318, 0.15)}
  {popdisc('cut_suit.png', 540, 650, 300, 820, 727, 0, 0, 'radial-gradient(circle at 50% 40%,#2E8B57,#0B5D3B 75%)', 0.6)}
  <div class="el" style="left:0;right:0;top:1035px;text-align:center;font:700 46px/1.3 var(--font);color:{GD};letter-spacing:.02em" data-in="0.1" data-sfx="0">বিসমিল্লাহির রাহমানির রাহিম</div>
  <div class="el big" style="left:0;right:0;top:1110px;font-size:84px;color:{DT}" data-in="{W(2,0)}" data-sfx="0">আসসালামু <span class="glow" data-gl="{W(2,1)}">আলাইকুম</span></div>
  <div class="el" style="left:0;right:0;top:1230px;text-align:center;font:600 44px/1.3 var(--font);color:{DS}" data-in="{W(2,2)}" data-sfx="0">ওয়া রহমাতুল্লাহ</div>
 </div>
</div>''')

# S1 LIGHT · greeting: footage left, audience chips right
chips = ''
for i, (n, w, t) in enumerate([('lucide-house', 'হোসেনপুরবাসী', W(3,1)), ('lucide-user-round', 'মুরব্বিগণ', W(3,3)), ('lucide-users', 'ভাই-বোন', W(3,4)), ('lucide-sparkles', 'যুবসমাজ', W(3,7))]):
    chips += f'<div class="el" style="left:600px;top:{430+i*150}px" data-in="{t}" data-a="left" data-sfx="tick"><div class="chipR">{tile(n, 96, False)}<span>{w}</span></div></div>'
S.append(f'''<div class="scene light" data-s="{SC(3)}">
 <div class="stage">
  {footage('green', 50, 230, 500, 900, LS(3), 0.95, 'হোসেনপুর')}
  <div class="el" style="left:600px;top:250px;width:430px;font:800 54px/1.25 var(--font);color:{P}" data-in="{W(3,0)}">প্রিয় <span class="hl" data-hl="{W(3,1)}">এলাকাবাসী</span></div>
  {chips}
  <div class="el" style="left:0;right:0;margin:auto;top:1180px;width:max-content" data-in="{W(4,0)}" data-sfx="chime"><div class="greet">{ic('tabler-heart-handshake', 56, 2)}<span>আন্তরিক <b class="hl" data-hl="{W(4,3)}">সালাম ও শুভেচ্ছা</b></span></div></div>
 </div>
</div>''')

# S2 DARK · "someone you know" -> name reveal (waving cutout)
S.append(f'''<div class="scene dark" data-s="{SC(5)}">
 <div class="stage">{BEAMS}
  <div class="el h" style="top:200px;font-size:50px;color:{DS}" data-in="{W(5,0)}">আজ এমন একজন মানুষের কথা</div>
  <div class="el" style="left:0;right:0;margin:auto;top:290px;width:max-content;display:flex;gap:20px" data-in="{W(5,9)}" data-a="pop" data-sfx="tick"><span class="pillD">আপনাদেরই <b class="glow" data-gl="{W(5,9)}">পরিচিত</b></span><span class="pillD" style="opacity:1">আপনজন</span></div>
  {ring(540, 760, 300, W(5,7), GD, 5, 1.3)}
  {popdisc('cut_wave.png', 540, 760, 285, 580, 610, 10, W(5,7), 'radial-gradient(circle at 50% 40%,#2E8B57,#0B5D3B 75%)', W(6,0), 230)}
  <div class="el" style="left:0;right:0;margin:auto;top:1100px;width:max-content" data-in="{W(6,0)}" data-a="up" data-sfx="thud"><div class="namebar">মোঃ জামাল হোসেন</div></div>
 </div>
</div>''')

# S3 DARK · 3D map of Cumilla, Chandina rises, pin -> labels; then nomination photo
S.append(f'''<div class="scene dark" data-s="{SC(7)}">
 <div class="stage">
  {canvas3d('map', LS(7), W(7,10), 180, 1180)}
  <div class="el" style="left:0;right:0;margin:auto;top:210px;width:max-content" data-in="{W(7,0)}" data-sfx="tick"><span class="lab">কুমিল্লা · চান্দিনা</span></div>
  <div class="el" style="left:0;right:0;margin:auto;top:1060px;width:max-content" data-in="{W(7,1)}" data-a="pop" data-sfx="chime" data-out="{W(7,10)-0.1}"><span class="lab hot">১০ নং গল্লাই ইউনিয়ন</span></div>
  <div class="el" style="left:0;right:0;margin:auto;top:1170px;width:max-content" data-in="{W(7,7)}" data-a="pop" data-sfx="pop" data-out="{W(7,10)-0.1}"><span class="lab gold">৪ নং ওয়ার্ড</span></div>
  <div class="el" style="left:0;right:0;top:0;bottom:0" data-in="{W(7,10)}" data-a="fade" data-sfx="0"><div style="position:absolute;inset:0;background:rgba(10,30,20,.55)"></div></div>
  {photo('nomination.jpg', 80, 420, 920, 552, W(7,10), 'মনোনয়নপত্র জমা', -2, True, 'thud', '50% 40%')}
  <div class="el" style="left:0;right:0;margin:auto;top:1110px;width:max-content" data-in="{W(7,11)}" data-a="pop" data-sfx="sparkle"><div class="namebar sm">মেম্বার পদপ্রার্থী · ৪ নং ওয়ার্ড</div></div>
  <div class="abs" style="left:0;right:0;bottom:250px;text-align:center;font:500 20px/1 Montserrat;color:rgba(245,249,242,.45)">Map boundaries © geoBoundaries, CC BY 4.0</div>
 </div>
</div>''')

# S4 LIGHT · not post or power, but work, behaviour, standing by
cards = ''
for i, (n, w, t) in enumerate([('lucide-briefcase', 'কাজে', W(9,1)), ('lucide-smile', 'ব্যবহারে', W(9,2)), ('tabler-heart-handshake', 'বিপদে পাশে', W(9,6))]):
    cards += f'<div class="el" style="left:{70+i*320}px;top:760px" data-in="{t}" data-a="pop" data-float><div class="flip" data-fx="flipin" data-t="{t}"><div class="card3">{tile(n, 130, False, HL if i==2 else None)}<span>{w}</span></div></div></div>'
S.append(f'''<div class="scene light" data-s="{SC(8)}">
 <div class="stage">
  <div class="el h" style="top:240px;font-size:54px" data-in="{W(8,0)}">মানুষের আসল পরিচয়</div>
  <div class="el" style="left:0;right:0;margin:auto;top:360px;width:max-content;display:flex;gap:30px" data-in="{W(8,3)}" data-sfx="0" data-out="{W(9,0)-0.1}"><span class="strike" data-fx="strike" data-t="{W(8,5)}">পদ</span><span class="strike" data-fx="strike" data-t="{W(8,6)}">ক্ষমতা</span></div>
  <div class="el" style="left:0;right:0;margin:auto;top:520px;width:max-content" data-in="{W(8,6)}" data-a="pop" data-sfx="0" data-out="{W(9,0)-0.1}"><span class="xbadge">{ic('lucide-x', 64, 3)}</span></div>
  <div class="el big" style="left:0;right:0;top:420px;font-size:92px" data-in="{W(9,0)}" data-sfx="0"><span class="hl" data-hl="{W(9,1)}">তার কাজে</span></div>
  {cards}
 </div>
</div>''')

# S5 DARK · people of Hossainpur know him: footage right + photos
S.append(f'''<div class="scene dark" data-s="{SC(10)}">
 <div class="stage">{BEAMS}
  {footage('proc', 530, 220, 500, 880, LS(10), 0.85, 'জনসংযোগে', 'r')}
  <div class="el" style="left:60px;top:260px;width:450px;font:800 50px/1.3 var(--font);color:{DT}" data-in="{W(10,2)}">এই পরিচয়েই<br><span class="glow" data-gl="{W(10,3)}">হোসেনপুরের</span><br>মানুষ তাঁকে চেনেন</div>
  {photo('courtyard.jpg', 40, 600, 420, 290, W(11,0), 'এলাকাবাসীর সাথে', -4, True)}
  {photo('football.jpg', 60, 960, 410, 290, W(11,3), 'তরুণদের পাশে', 3, True)}
  <div class="el" style="left:0;right:0;margin:auto;top:1330px;width:max-content" data-in="{W(11,5)}" data-a="pop" data-sfx="chime"><div class="greet dk">{ic('lucide-hand-heart', 52, 2)}<span>সুখে-দুঃখে <b class="gpill" data-gp="{W(11,7)}">আগেও পাশে</b></span></div></div>
 </div>
</div>''')

# S6 LIGHT · not only election time: 3D-ish calendar flips to 365 days
S.append(f'''<div class="scene light" data-s="{SC(12)}">
 <div class="stage">
  <div class="el h" style="top:220px;font-size:52px" data-in="{W(12,1)}">শুধু নির্বাচনের সময় <s class="redx">নয়</s></div>
  <div class="el" style="left:290px;top:400px" data-in="{W(12,5)}" data-a="pop" data-sfx="whoosh"><div class="cal"><div class="calh">{ic('lucide-calendar-days', 52, 2)}<span>প্রতিদিন</span></div><div class="calb"><div class="calpg" data-fx="calflip" data-t="{W(12,6)}"></div><span class="calnum" data-fx="count" data-t="{W(12,6)}" data-to="365" data-d="1.8">১</span><span class="calsub">দিন</span></div></div></div>
  <div class="el big" style="left:0;right:0;top:1060px;font-size:74px" data-in="{W(12,6)}" data-sfx="0"><span class="hl" data-hl="{W(12,7)}">বছরের প্রতিটি দিন</span></div>
  <div class="el h" style="top:1200px;font-size:54px" data-in="{W(12,9)}">আপনাদের পাশে</div>
 </div>
</div>''')

# S7 DARK · last election, no personal wish, only service
S.append(f'''<div class="scene dark" data-s="{SC(13)}">
 <div class="stage">{BEAMS}
  {photo('elders.jpg', 140, 210, 800, 600, LS(13), '', -1, True, 'pop', '50% 45%')}
  <div class="el h" style="top:880px;font-size:46px;color:{DS}" data-in="{W(13,0)}">জীবনের এই পর্যায়ে এসে</div>
  <div class="el big" style="left:0;right:0;top:960px;font-size:90px;color:{DT}" data-in="{W(13,4)}" data-sfx="thud">এটাই <span class="gpill" data-gp="{W(13,7)}">শেষ নির্বাচন</span></div>
  <div class="el" style="left:0;right:0;margin:auto;top:1130px;width:max-content" data-in="{W(14,3)}" data-a="pop" data-sfx="0" data-out="{W(15,0)-0.1}"><span class="pillD">ব্যক্তিগত চাওয়া-পাওয়া <b style="color:{HL}">নেই</b></span></div>
  <div class="el" style="left:0;right:0;margin:auto;top:1130px;width:max-content" data-in="{W(15,0)}" data-a="pop" data-sfx="chime"><div class="greet dk">{ic('lucide-heart', 52, 2.2)}<span>একটাই চাওয়া: <b class="glow" data-gl="{W(15,6)}">মানুষের সেবা</b></span></div></div>
 </div>
</div>''')

# S8 LIGHT · five pledges intro
toks = ''.join(f'<div class="el" style="left:{90+i*185}px;top:760px" data-in="{round(W(16,4)+i*0.12,2)}" data-a="pop" data-sfx="{"pop" if i%2==0 else "0"}"><div class="tok" data-fx="spinin" data-t="{round(W(16,4)+i*0.12,2)}">{"১২৩৪৫"[i]}</div></div>' for i in range(5))
S.append(f'''<div class="scene light" data-s="{SC(16)}">
 <div class="stage">
  <div class="el eyebrow" style="top:330px;font-size:36px" data-in="{W(16,1)}">আপনাদের সামনে</div>
  <div class="el big" style="left:0;right:0;top:430px;font-size:104px" data-in="{W(16,3)}" data-sfx="0">তাঁর <span class="hl" data-hl="{W(16,4)}">পাঁচটি অঙ্গীকার</span></div>
  {toks}
 </div>
</div>''')

# S9..S13 pledges with 3D
S.append(f'''<div class="scene light" data-s="{SC(17)}">
 <div class="stage">
  {pledge_head(1, 'পরিষদের সেবায় <span class="hl" data-hl="'+str(W(17,6))+'">সরকারি ফি-ই যথেষ্ট</span>', W(17,0))}
  {canvas3d('fee', W(17,1), LE(17), 380, 1000)}
  <div class="el" style="left:0;right:0;margin:auto;top:395px;width:max-content" data-in="{W(17,1)}" data-a="pop" data-sfx="tick"><span class="tagS">{ic('lucide-baby', 34, 2.2)}জন্মনিবন্ধনসহ সব সেবা</span></div>
  <div class="el" style="left:0;right:0;margin:auto;top:1330px;width:max-content" data-in="{W(17,8)}" data-a="pop" data-sfx="thud"><div class="nomore">{ic('lucide-x', 40, 3)}বাড়তি টাকা নয় · <b>কড়া নজর</b></div></div>
 </div>
</div>''')
S.append(f'''<div class="scene light" data-s="{SC(18)}">
 <div class="stage">
  {pledge_head(2, 'সরকারি সহায়তা <span class="hl" data-hl="'+str(W(18,7))+'">স্বচ্ছভাবে</span>', W(18,0))}
  {canvas3d('sacks', W(18,1), LE(18), 380, 1000)}
  <div class="el" style="left:0;right:0;margin:auto;top:1330px;width:max-content" data-in="{W(18,10)}" data-a="pop" data-sfx="chime"><div class="greet">{ic('tabler-heart-handshake', 52, 2)}<span>প্রকৃত <b class="hl" data-hl="{W(18,11)}">অসহায় মানুষের</b> হাতে</span></div></div>
 </div>
</div>''')
S.append(f'''<div class="scene dark" data-s="{SC(19)}">
 <div class="stage">
  {canvas3d('road', W(19,0), LE(19), 160, 1760)}
  <div class="abs" style="left:0;right:0;bottom:0;height:1000px;background:linear-gradient(180deg,rgba(6,30,20,0),rgba(6,30,20,.92) 45%)"></div>
  {pledge_head(3, '', W(19,0), True)}
  <div class="el" style="left:640px;top:1090px" data-in="{W(19,1)}" data-sfx="0">{footage('road', 0, 0, 370, 300, W(19,1), 1.0, '৪ নং ওয়ার্ড')}</div>
  <div class="el" style="left:60px;top:1110px;width:560px;font:800 50px/1.3 var(--font);color:{DT}" data-in="{W(19,4)}"><span class="gpill" data-gp="{W(19,4)}">রাস্তাঘাট</span> আর<br>অসমাপ্ত কাজ শেষ করতে</div>
  <div class="el" style="left:60px;top:1290px" data-in="{W(19,10)}" data-a="left" data-sfx="tick"><span class="tagS dk">{ic('lucide-landmark', 34, 2.2)}সংশ্লিষ্ট দপ্তরে লেগে থাকা</span></div>
 </div>
</div>''')
S.append(f'''<div class="scene light" data-s="{SC(20)}">
 <div class="stage">
  {pledge_head(4, 'অসহায়, গৃহহীন ও <span class="hl" data-hl="'+str(W(20,4))+'">অসুস্থদের</span> জন্য', W(20,0))}
  {canvas3d('fund', W(20,1), LE(20), 380, 1000)}
  <div class="el" style="left:0;right:0;margin:auto;top:1330px;width:max-content" data-in="{W(20,7)}" data-a="pop" data-sfx="sparkle"><div class="greet">{ic('lucide-hand-coins', 52, 2)}<span>নিজের উদ্যোগে <b class="hl" data-hl="{W(20,10)}">সহায়তা তহবিল</b></span></div></div>
 </div>
</div>''')
S.append(f'''<div class="scene light" data-s="{SC(21)}">
 <div class="stage">
  {pledge_head(5, '<span class="hl" data-hl="'+str(W(21,1))+'">দিন</span> কিংবা <span class="hl" data-hl="'+str(W(21,3))+'">রাতে</span>, সবার পাশে', W(21,0))}
  {canvas3d('umbrella', W(21,0), LE(21), 380, 1000)}
  <div class="el" style="left:70px;top:560px" data-in="{W(21,4)}" data-a="left" data-sfx="tick"><span class="tagS">ধর্ম-বর্ণ</span></div>
  <div class="el" style="right:70px;top:560px" data-in="{W(21,5)}" data-a="pop" data-sfx="tick"><span class="tagS">দল-মত</span></div>
  <div class="el" style="left:0;right:0;margin:auto;top:1330px;width:max-content" data-in="{W(21,6)}" data-a="pop" data-sfx="chime"><div class="greet">{ic('tabler-users-group', 52, 2)}<span><b class="hl" data-hl="{W(21,6)}">নির্বিশেষে</b> সবার পাশে</span></div></div>
 </div>
</div>''')

# S14 DARK · people first, humanity first (footage left)
S.append(f'''<div class="scene dark" data-s="{SC(22)}">
 <div class="stage">{BEAMS}
  {footage('lane', 50, 230, 500, 900, LS(22), 0.9, 'হোসেনপুর')}
  <div class="el" style="left:590px;top:330px;width:440px;font:700 44px/1.3 var(--font);color:{DS}" data-in="{W(22,0)}">কারণ তাঁর কাছে</div>
  <div class="el" style="left:590px;top:430px" data-in="{W(22,3)}" data-a="pop" data-sfx="0"><div class="firstc">{ic('lucide-users', 60, 2)}<span>সবার আগে<br><b class="glow" data-gl="{W(22,5)}">মানুষ</b></span></div></div>
  <div class="el" style="left:590px;top:720px" data-in="{W(22,6)}" data-a="pop" data-sfx="0"><div class="firstc red">{ic('lucide-heart', 60, 2)}<span>সবার আগে<br><b class="glow" data-gl="{W(22,8)}">মানবতা</b></span></div></div>
 </div>
</div>''')

# S15 LIGHT · anyone can come and speak freely (photo + speech bubbles)
S.append(f'''<div class="scene light" data-s="{SC(23)}">
 <div class="stage">
  {photo('leaflets.jpg', 90, 220, 900, 620, LS(23), 'এলাকাবাসীর মাঝে', -1)}
  <div class="el" style="left:120px;top:960px" data-in="{W(23,3)}" data-a="pop" data-sfx="pop"><div class="bub">{ic('lucide-message-circle', 46, 2.2)}<span>আমার কথা…</span></div></div>
  <div class="el" style="left:560px;top:1010px" data-in="{W(23,8)}" data-a="pop" data-sfx="pop"><div class="bub r">{ic('lucide-message-circle', 46, 2.2)}<span>আমাদের সমস্যা…</span></div></div>
  <div class="el big" style="left:0;right:0;top:1170px;font-size:72px" data-in="{W(23,4)}" data-sfx="0"><span class="hl" data-hl="{W(23,4)}">নির্দ্বিধায়</span> বলুন</div>
 </div>
</div>''')

# S16 DARK · election = not a contest, a duty of service
S.append(f'''<div class="scene dark" data-s="{SC(24)}">
 <div class="stage">{BEAMS}
  <div class="el h" style="top:250px;font-size:56px;color:{DS}" data-in="{W(24,0)}">নির্বাচন মানে</div>
  <div class="el" style="left:0;right:0;top:0;bottom:0" data-in="{W(24,2)}" data-out="{W(24,6)}" data-sfx="0">
   <div class="el" style="left:445px;top:420px" data-in="{W(24,2)}" data-a="pop" data-sfx="pop">{tile('lucide-trophy', 190, True, GD)}</div>
   <div class="el big" style="left:0;right:0;top:680px;font-size:86px;color:{DT}" data-in="{W(24,3)}" data-sfx="0">পদের প্রতিযোগিতা <s class="redx">নয়</s></div>
  </div>
  <div class="el" style="left:445px;top:420px" data-in="{W(24,6)}" data-a="pop" data-sfx="chime">{tile('tabler-heart-handshake', 190, True, HL)}</div>
  <div class="el big" style="left:0;right:0;top:680px;font-size:96px;color:{DT}" data-in="{W(24,7)}" data-sfx="0">মানুষের <span class="gpill" data-gp="{W(24,8)}">সেবার দায়িত্ব</span></div>
 </div>
</div>''')

# S17 LIGHT · think about the pledges, decide by conscience (recap checklist)
items = ['সরকারি ফি-এর বাইরে বাড়তি টাকা নয়', 'সহায়তা স্বচ্ছভাবে প্রকৃত অসহায়ের হাতে', 'রাস্তাঘাট ও অসমাপ্ত কাজ', 'নিজ উদ্যোগে সহায়তা তহবিল', 'দিন-রাত, সবার পাশে']
rec = ''.join(f'<div class="el" style="left:110px;top:{400+i*120}px" data-in="{round(W(25,1)+i*0.22,2)}" data-a="left" data-sfx="0"><div class="rrow"><i class="ck" data-fx="check" data-t="{round(W(25,1)+i*0.22+0.2,2)}"></i><span class="rn">{"১২৩৪৫"[i]}</span>{t}</div></div>' for i, t in enumerate(items))
S.append(f'''<div class="scene light" data-s="{SC(25)}">
 <div class="stage">
  <div class="el h" style="top:240px;font-size:58px" data-in="{W(25,0)}">তাঁর অঙ্গীকারগুলো <span class="hl" data-hl="{W(25,2)}">বিবেচনা করুন</span></div>
  {rec}
  <div class="el" style="left:0;right:0;margin:auto;top:1060px;width:max-content" data-in="{W(25,5)}" data-a="pop" data-sfx="chime"><div class="greet">{ic('lucide-scale', 52, 2)}<span>নিজের <b class="hl" data-hl="{W(25,6)}">বিবেক দিয়ে</b> সিদ্ধান্ত নিন</span></div></div>
 </div>
</div>''')

# S18 DARK · together: peaceful, beautiful, developed ward (3D village, finished)
S.append(f'''<div class="scene dark" data-s="{SC(26)}">
 <div class="stage">
  {canvas3d('road', LS(26), LE(26), 160, 1760, 1)}
  <div class="abs" style="left:0;right:0;bottom:0;height:1000px;background:linear-gradient(180deg,rgba(6,30,20,0),rgba(6,30,20,.92) 45%)"></div>
  <div class="el h" style="top:220px;font-size:56px;color:{DT}" data-in="{W(26,0)}">আসুন, সবাই মিলে গড়ে তুলি</div>
  <div class="el" style="left:0;right:0;margin:auto;top:1130px;width:max-content;display:flex;gap:18px" data-in="{W(26,6)}" data-sfx="0">
   <span class="el pillD" data-in="{W(26,6)}" data-a="pop" data-sfx="pop" style="position:relative">শান্তিপূর্ণ</span><span class="el pillD" data-in="{W(26,7)}" data-a="pop" data-sfx="pop" style="position:relative">সুন্দর</span><span class="el pillD" data-in="{W(26,9)}" data-a="pop" data-sfx="pop" style="position:relative">উন্নত</span></div>
  <div class="el big" style="left:0;right:0;top:1250px;font-size:90px;color:{DT}" data-in="{W(26,10)}" data-sfx="thud"><span class="gpill" data-gp="{W(26,10)}">৪ নং ওয়ার্ড</span></div>
 </div>
</div>''')

# S19 DARK · dua over a group photo
S.append(f'''<div class="scene dark" data-s="{SC(27)}">
 <div class="stage">{BEAMS}
  {photo('group_wide.jpg', 60, 330, 960, 425, LS(27), '', 0, True, 'pop', '50% 40%')}
  <div class="el" style="left:465px;top:860px" data-in="{W(27,0)}" data-a="pop" data-sfx="sparkle">{tile('lucide-moon-star', 150, True, GD)}</div>
  <div class="el" style="left:90px;right:90px;top:1060px;text-align:center;font:italic 700 50px/1.45 var(--font);color:{DT}" data-in="{W(27,0)}" data-sfx="0">আল্লাহ তায়ালা প্রিয় <span class="glow" data-gl="{W(27,4)}">হোসেনপুরকে</span> শান্তি ও <span class="glow" data-gl="{W(27,7)}">সম্প্রীতির</span> জনপদ হিসেবে গড়ে তোলার তাওফিক দান করুন</div>
 </div>
</div>''')

# S20 LIGHT · end card
E0 = SC(28)
S.append(f'''<div class="scene light" data-s="{E0}" data-origin="540,960">
 <div class="stage">
  <div class="el eyebrow" style="top:90px;font-size:32px" data-in="{E0+0.15}">১০ নং গল্লাই ইউনিয়ন পরিষদ নির্বাচন</div>
  {ring(540, 520, 286, E0+0.3, HL, 6, 1.0)}
  {popdisc('cut_suit.png', 540, 520, 270, 740, 656, 0, E0+0.05, 'radial-gradient(circle at 50% 40%,#2E8B57,#0B5D3B 75%)', E0+0.8, 220)}
  <div class="el" style="left:0;right:0;margin:auto;top:840px;width:max-content" data-in="{W(28,0)}" data-a="pop" data-sfx="pop"><span class="pill" style="background:{HL};color:#fff;font-size:42px;padding:14px 36px">মেম্বার পদপ্রার্থী · ৪ নং ওয়ার্ড</span></div>
  <div class="el big" style="left:0;right:0;top:930px;font-size:100px;color:{P}" data-in="{W(28,5)}" data-sfx="thud">মোঃ <span class="hl" data-hl="{W(28,6)}">জামাল হোসেন</span></div>
  <div class="el" style="left:0;right:0;top:1080px;text-align:center;font:700 40px/1.3 var(--font);color:#2E8B57;font-style:italic" data-in="{W(28,7)+0.2}" data-sfx="0">“সবার আগে মানুষ, সবার আগে মানবতা”</div>
  <div class="el" style="left:0;right:0;margin:auto;top:1170px;width:max-content" data-in="{W(29,0)}" data-a="pop" data-sfx="sparkle"><div style="background:{P};color:#fff;border-radius:999px;padding:16px 44px;font:800 44px/1.3 var(--font);box-shadow:0 18px 36px -12px rgba(11,93,59,.6)">দোয়া, ভালোবাসা ও <span style="color:{GD}">সহযোগিতা</span> কামনা করছি</div></div>
  <div class="el" style="left:0;right:0;top:1300px;text-align:center;font:700 44px/1.3 var(--font);color:{P}" data-in="{W(30,0)}" data-sfx="0">আসসালামু আলাইকুম</div>
 </div>
</div>''')

# S21 DARK · creator credit
C0 = round(VEND + 1.6, 2)
S.append(f'''<div class="scene dark" data-s="{C0}" data-origin="540,960">
 <div class="stage">{BEAMS}
  <div class="el" style="left:390px;top:470px;width:300px;height:300px;border-radius:50%;overflow:hidden;border:6px solid {GD};box-shadow:0 0 60px rgba(245,197,66,.55)" data-in="{C0+0.25}" data-a="pop" data-sfx="sparkle"><img src="img/photo.png" style="width:100%;height:100%;object-fit:cover"></div>
  {ring(540, 620, 174, C0+0.4, GD, 3, 1.0)}
  <div class="el" style="left:0;right:0;top:830px;text-align:center;font:600 40px/1 Montserrat;letter-spacing:.18em;color:{DS}" data-in="{C0+0.6}" data-sfx="0">CREATED BY</div>
  <div class="el" style="left:0;right:0;top:890px;text-align:center;font:800 104px/1.1 Montserrat;color:{DT}" data-in="{C0+0.75}" data-sfx="0"><span class="glow" data-gl="{C0+0.9}">Sayem Jamil</span></div>
  <div class="el" style="left:0;right:0;top:1030px;text-align:center;font:600 40px/1.2 Montserrat;color:{DS}" data-in="{C0+1.0}" data-sfx="0">Graphic Designer &amp; Video Editor</div>
  <div class="el" style="left:0;right:0;top:1110px;display:flex;justify-content:center;gap:26px" data-in="{C0+1.2}" data-sfx="0">
   <img class="el tool" src="img/tool_0.png" data-in="{C0+1.25}" data-a="pop" style="position:relative;--g:#B98CFF"><img class="el tool" src="img/tool_1.png" data-in="{C0+1.35}" data-a="pop" data-sfx="0" style="position:relative;--g:#31A8FF"><img class="el tool" src="img/tool_2.png" data-in="{C0+1.45}" data-a="pop" data-sfx="0" style="position:relative;--g:#EA77FF"><img class="el tool" src="img/tool_3.png" data-in="{C0+1.55}" data-a="pop" data-sfx="0" style="position:relative;--g:#FF9A00">
  </div>
  <div class="el glowcard cta" style="top:1290px;left:150px;width:780px;height:96px" data-in="{C0+1.8}" data-sfx="tick"><div class="ic" style="width:58px;height:58px"><svg width="34" height="34" viewBox="0 0 26 26"><path d="M13 2a11 11 0 0 0-9.5 16.5L2 24l5.7-1.5A11 11 0 1 0 13 2z" fill="none" stroke="#F5F9F2" stroke-width="2.4" stroke-linejoin="round"/></svg></div><span class="k" style="font-size:30px;width:170px">WhatsApp</span><span class="v" style="font-size:42px">01620141960</span></div>
 </div>
</div>''')
END = round(C0 + 4.4, 2)

# persistent badges (candidate top-left, creator top-right) while the story runs
B_IN, B_OUT = round(LE(6) + 0.4, 2), round(E0 - 0.2, 2)
BADGES = f'''<div class="el badge" style="left:36px;top:44px" data-in="{B_IN}" data-out="{B_OUT}" data-a="left" data-sfx="0"><div class="bph"><img src="img/cut_wave.png"><i class="bring" data-fx="orbit" data-t="0"></i></div><div><b>মোঃ জামাল হোসেন</b><span>মেম্বার পদপ্রার্থী · ৪ নং ওয়ার্ড</span></div></div>
<div class="el badge cr" style="right:36px;top:52px" data-in="{round(LS(3),2)}" data-out="{B_OUT}" data-a="fade" data-sfx="0"><div class="bph sm"><img src="img/photo.png" data-fx="spinph" data-t="0"></div><div><span>Created by</span><b>Sayem Jamil</b></div></div>'''

CSS = '''
#root{width:1080px;height:1920px}
#cap{left:96px;right:96px;bottom:300px;height:150px;z-index:950}
.h{left:96px;right:96px}
.gdisc{position:relative;border-radius:50%;overflow:hidden;background:linear-gradient(145deg,rgba(255,255,255,.42),rgba(255,255,255,.10) 45%,rgba(245,197,66,.22));border:2px solid rgba(255,255,255,.7);box-shadow:0 30px 80px rgba(0,0,0,.45),inset 0 2px 0 rgba(255,255,255,.8),inset 0 -12px 30px rgba(0,0,0,.18)}
.gdisc::after{content:"";position:absolute;left:12%;right:12%;top:3%;height:20%;border-radius:50%;background:linear-gradient(180deg,rgba(255,255,255,.55),rgba(255,255,255,0));z-index:3}
.gfill{position:absolute;inset:26px;border-radius:50%;box-shadow:inset 0 0 40px rgba(0,0,0,.35);z-index:1}
.gsheen,.vsheen{position:absolute;top:-20%;left:0;width:34%;height:140%;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.45),rgba(255,255,255,0));transform:translateX(-200%) rotate(20deg);z-index:2;pointer-events:none}
.vcard{position:relative;border-radius:34px;overflow:hidden;border:5px solid #fff;box-shadow:0 10px 24px rgba(5,38,26,.25),0 40px 80px -24px rgba(5,38,26,.6)}
.dark .vcard{border-color:rgba(245,197,66,.85);box-shadow:0 0 50px rgba(245,197,66,.25),0 40px 80px -24px rgba(0,0,0,.7)}
.vtag{position:absolute;left:22px;bottom:22px;display:flex;align-items:center;gap:8px;padding:10px 20px 10px 14px;border-radius:999px;background:rgba(11,93,59,.88);color:#fff;font:700 30px/1 var(--font);z-index:3}
.vtag svg{color:#F5C542}
.frame{position:relative;background:#fff;padding:14px 14px 62px;border-radius:18px;box-shadow:0 6px 16px rgba(40,80,60,.16),0 34px 60px -20px rgba(5,38,26,.45)}
.frame.nocap{padding:14px}
.frame.dk{background:linear-gradient(160deg,rgba(255,255,255,.18),rgba(255,255,255,.05));border:1.5px solid rgba(245,197,66,.6);box-shadow:0 0 50px rgba(245,197,66,.22),0 40px 70px -20px rgba(0,0,0,.6)}
.frame .cap2{position:absolute;left:0;right:0;bottom:14px;text-align:center;font:700 30px/1.2 var(--font);color:#0B5D3B}
.frame.dk .cap2{color:#F5F9F2}
.gt svg{position:relative;z-index:1}
.chipR{display:flex;align-items:center;gap:20px;font:800 44px/1.2 var(--font);color:#0B5D3B;white-space:nowrap}
.greet{display:flex;align-items:center;gap:16px;padding:20px 36px 20px 26px;border-radius:999px;background:#fff;box-shadow:var(--shadow);font:700 42px/1.3 var(--font);color:#0B5D3B;width:max-content}
.greet svg{color:#D7263D;flex:none}.greet b{font-weight:800}
.greet.dk{background:rgba(255,255,255,.08);border:1.5px solid rgba(245,197,66,.6);color:#F5F9F2}.greet.dk svg{color:#F5C542}
.pillD{display:inline-block;padding:12px 32px;border-radius:999px;background:rgba(255,255,255,.08);border:1.5px solid rgba(245,249,242,.3);font:700 42px/1.3 var(--font);color:#F5F9F2}
.namebar{background:linear-gradient(90deg,#D7263D,#B21E33);border-radius:22px;padding:16px 48px 22px;box-shadow:0 20px 40px -12px rgba(0,0,0,.6),0 0 34px rgba(215,38,61,.45);font:800 92px/1.25 var(--font);color:#fff}
.namebar.sm{font-size:50px;padding:12px 36px 16px;border-radius:18px}
.lab{display:inline-block;font:800 54px/1.3 var(--font);color:#F5F9F2;background:rgba(255,255,255,.1);border:1.5px solid rgba(255,255,255,.3);border-radius:999px;padding:10px 40px}
.lab.hot{color:#fff;background:#D7263D;border-color:rgba(255,255,255,.5)}.lab.gold{color:#0B3D27;background:#F5C542;border-color:#F5C542}
.card3{width:290px;height:300px;border-radius:30px;background:linear-gradient(160deg,#fff,#F2F8F0);box-shadow:var(--shadow);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;font:800 48px/1.2 var(--font);color:#0B5D3B}
.flip{transform-style:preserve-3d}
.strike{position:relative;font:800 96px/1.2 var(--font);color:#4E6157;padding:0 10px}
.strike::after{content:"";position:absolute;left:0;top:52%;height:10px;width:var(--w,0%);background:#D7263D;border-radius:5px}
.xbadge{display:flex;width:110px;height:110px;border-radius:50%;background:#D7263D;color:#fff;align-items:center;justify-content:center;box-shadow:0 0 40px rgba(215,38,61,.5)}
s.redx{text-decoration-color:#D7263D;text-decoration-thickness:8px}
.cal{width:500px;height:560px;border-radius:40px;background:#fff;box-shadow:var(--shadow),0 40px 80px -30px rgba(5,38,26,.5);overflow:hidden;perspective:1400px}
.calh{height:130px;background:linear-gradient(90deg,#0B5D3B,#2E8B57);display:flex;align-items:center;justify-content:center;gap:16px;color:#fff;font:800 50px/1 var(--font)}.calh svg{color:#F5C542}
.calb{position:relative;height:430px;display:flex;flex-direction:column;align-items:center;justify-content:center}
.calpg{position:absolute;inset:0;background:linear-gradient(180deg,#F5F9F2,#E6F0E3);transform-origin:50% 0;backface-visibility:hidden}
.calnum{position:relative;font:800 190px/1 var(--font);color:#D7263D}.calsub{position:relative;font:800 56px/1.2 var(--font);color:#0B5D3B}
.tok{width:150px;height:150px;border-radius:40px;background:linear-gradient(150deg,#2E8B57,#0B5D3B);color:#F5C542;font:800 90px/150px var(--font);text-align:center;box-shadow:0 20px 40px -12px rgba(11,93,59,.6),inset 0 2px 0 rgba(255,255,255,.4)}
.phead{display:flex;align-items:center;gap:18px;padding:12px 28px 12px 12px;border-radius:999px;background:#0B5D3B;color:#fff;font:800 40px/1 var(--font);box-shadow:0 14px 30px -10px rgba(11,93,59,.6)}
.phead.dk{background:rgba(245,197,66,.95);color:#0B3D27}
.pnum{display:flex;width:68px;height:68px;border-radius:50%;background:#D7263D;color:#fff;align-items:center;justify-content:center;font-size:42px}
.pdots{display:flex;gap:8px;margin-left:6px}.pdots i{width:14px;height:14px;border-radius:50%;background:rgba(255,255,255,.3)}.pdots i.on{background:#F5C542}
.phead.dk .pdots i{background:rgba(11,61,39,.25)}.phead.dk .pdots i.on{background:#D7263D}
.tagS{display:inline-flex;align-items:center;gap:12px;padding:12px 26px;border-radius:999px;background:#fff;box-shadow:var(--shadow);font:700 36px/1.2 var(--font);color:#0B5D3B}
.tagS svg{color:#D7263D}.tagS.dk{background:rgba(255,255,255,.1);border:1.5px solid rgba(245,249,242,.35);color:#F5F9F2}.tagS.dk svg{color:#F5C542}
.nomore{display:flex;align-items:center;gap:14px;padding:18px 36px;border-radius:999px;background:#D7263D;color:#fff;font:700 44px/1.2 var(--font);box-shadow:0 18px 36px -12px rgba(215,38,61,.6)}.nomore b{color:#F5C542}
.firstc{display:flex;align-items:center;gap:24px;width:440px;padding:30px 30px;border-radius:30px;background:rgba(255,255,255,.07);border:1.5px solid rgba(245,197,66,.55);font:700 44px/1.3 var(--font);color:#B5D3C0}
.firstc svg{color:#F5C542;flex:none}.firstc b{font-size:70px;color:#F5F9F2}.firstc.red{border-color:rgba(215,38,61,.7)}.firstc.red svg{color:#D7263D}
.bub{display:flex;align-items:center;gap:14px;padding:22px 34px;border-radius:40px 40px 40px 8px;background:#fff;box-shadow:var(--shadow);font:700 40px/1.2 var(--font);color:#0B5D3B}.bub svg{color:#2E8B57}
.bub.r{border-radius:40px 40px 8px 40px;background:#0B5D3B;color:#fff}.bub.r svg{color:#F5C542}
.rrow{display:flex;align-items:center;gap:20px;font:700 42px/1.2 var(--font);color:#0B5D3B;white-space:nowrap}
.rn{display:flex;width:62px;height:62px;border-radius:50%;background:#0B5D3B;color:#F5C542;align-items:center;justify-content:center;font:800 36px/1 var(--font)}
.ck{width:46px;height:46px;border-radius:14px;border:3px solid rgba(46,139,87,.4);display:flex;align-items:center;justify-content:center}
.badge{z-index:900;display:flex;align-items:center;gap:16px;padding:10px 26px 10px 10px;border-radius:999px;background:rgba(8,38,26,.78);border:1.5px solid rgba(245,197,66,.55);box-shadow:0 12px 30px -10px rgba(0,0,0,.5);color:#F5F9F2}
.badge b{display:block;font:800 30px/1.2 var(--font)}.badge span{display:block;font:600 21px/1.25 var(--font);color:#F5C542}
.bph{position:relative;width:86px;height:86px;border-radius:50%;background:radial-gradient(circle at 50% 40%,#2E8B57,#0B5D3B);overflow:hidden;flex:none}
.bph img{position:absolute;left:-6px;top:4px;width:98px}
.bring{position:absolute;inset:0;border-radius:50%;border:3px dashed rgba(245,197,66,.9)}
.badge.cr{padding:8px 22px 8px 8px;background:rgba(8,38,26,.6)}.badge.cr b{font:700 24px/1.2 Montserrat}.badge.cr span{font:600 15px/1.2 Montserrat;letter-spacing:.12em;text-transform:uppercase;color:#B5D3C0}
.bph.sm{width:60px;height:60px;border:2.5px solid #F5C542;background:#222}.bph.sm img{left:0;top:0;width:100%;height:100%;object-fit:cover}
.scene.dark::before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 50% 110%,rgba(215,38,61,.16),transparent 55%);pointer-events:none}
'''

JS = '''
const _c=x=>Math.min(1,Math.max(0,x));
FX.card3d=(el,t)=>{const p=1-Math.pow(1-_c((t-+el.dataset.t)/.95),3);const r=+el.dataset.r;const d=Math.sin((t-+el.dataset.t)*.9)*1.2;
 el.style.transform=`perspective(1600px) rotateY(${(1-p)*-32+d}deg) rotateX(${(1-p)*12}deg) rotate(${r*(0.4+0.6*p)}deg)`;};
FX.kb=(el,t)=>{const p=_c((t-+el.dataset.t)/7);el.style.transform=`scale(${1.12-0.1*p})`;};
FX.glassin=(el,t)=>{const x=_c((t-+el.dataset.t)/.75);const c1=1.70158,c3=c1+1;const b=x<=0?0:1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2);el.style.transform=`scale(${b}) rotate(${-28*(1-x)*(1-x)}deg)`;el.style.opacity=_c(x*4);};
FX.sheen=(el,t)=>{const x=_c((t-+el.dataset.t)/.7);el.style.transform=`translateX(${-200+520*(1-Math.pow(1-x,2))}%) rotate(20deg)`;};
FX.rise=(el,t)=>{const x=_c((t-+el.dataset.t)/.9);const e=1-Math.pow(1-x,3);el.style.transform=`translateY(${(1-e)*260}px) scale(${1.15-0.15*e})`;el.style.transformOrigin="50% 100%";};
FX.orbit=(el,t)=>{el.style.transform=`rotate(${t*22}deg)`;};
FX.spinph=(el,t)=>{el.style.transform=`rotateY(${Math.sin(t*0.9)*28}deg)`;};
FX.flipin=(el,t)=>{const x=_c((t-+el.dataset.t)/.7);const e=1-Math.pow(1-x,3);el.style.transform=`perspective(1200px) rotateY(${(1-e)*-90}deg) translateZ(${(1-e)*-120}px)`;};
FX.spinin=(el,t)=>{const x=_c((t-+el.dataset.t)/.8);const e=1-Math.pow(1-x,3);el.style.transform=`perspective(900px) rotateY(${(1-e)*360}deg) rotateX(${Math.sin(t*1.3+ +el.dataset.t)*10}deg)`;};
FX.strike=(el,t)=>{el.style.setProperty('--w',(100*_c((t-+el.dataset.t)/.35))+'%');el.style.color=t>+el.dataset.t?'#9AA79F':'';};
FX.calflip=(el,t)=>{const x=_c((t-+el.dataset.t)/1.8);const k=(x*12)%1;el.style.transform=`rotateX(${x>=1?0:-k*180}deg)`;el.style.opacity=x>=1?0:1;};
const BN=n=>String(n).replace(/[0-9]/g,d=>'০১২৩৪৫৬৭৮৯'[d]);
FX.count=(el,t)=>{const x=_c((t-+el.dataset.t)/+el.dataset.d);const e=1-Math.pow(1-x,2);el.textContent=BN(Math.max(1,Math.round(e*+el.dataset.to)));};
const SEQP=[];
FX.seq=(el,t)=>{const n=+el.dataset.n;const i=Math.min(n,Math.max(1,1+Math.floor((t-+el.dataset.t)*30*+el.dataset.rate)));const src=`seq/${el.dataset.k}/${String(i).padStart(3,'0')}.jpg`;
 if(el._src!==src){el._src=src;el.src=src;SEQP.push(el.decode().catch(()=>{}));}};
'''

HTML = f'''<!DOCTYPE html>
<html lang="bn"><head><meta charset="utf-8"><title>Jamal_Hossain_v2</title>
<link rel="stylesheet" href="engine/engine.css"><style>{CSS}</style></head><body>
<div id="root">
{chr(10).join(S)}
{BADGES}
<div id="cap"><div class="t"></div></div>
</div>
<script>
window.VIDEO={{end:{END},origin:[540,960],revealRadius:2250,host:null,captions:{{hideAt:{round(E0-0.1,2)},maxWords:5}},logos:{{}},
 extraCues:[[0.02,'whoosh'],[0.6,'sparkle'],[{C0-0.45},'riser'],[{C0+0.25},'thud'],[{C0+2.3},'bell']]}};
</script>
<script src="data.js"></script>
<script src="logos.js"></script>
<script src="engine/engine.js"></script>
<script>{JS}</script>
<script src="three.iife.js"></script>
<script src="mapdata.js"></script>
<script src="scenes3d.js"></script>
<script>
// soft tick on every word highlight / gold pill
document.querySelectorAll('[data-hl],[data-gp]').forEach(s=>VIDEO.extraCues.push([+(s.dataset.hl||s.dataset.gp),'tick']));
// wait for footage frames to decode before each frame is captured
const _seek=window.seek;window.seek=t=>{{_seek(t);const p=Promise.all(SEQP.splice(0));return p;}};
</script>
</body></html>'''
open(os.path.join(HERE, 'build/index.html'), 'w').write(HTML)
print('ok', len(HTML), 'end', END, 'voice end', VEND)
