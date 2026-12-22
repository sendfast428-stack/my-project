"""Builds build/index.html for the Jamal Hossain 9:16 reel. Icons (Lucide ISC / Tabler MIT) are inlined from the skill.
run: python3 -I gen.py   (from members/jamal_hossain)"""
import re, os
ICONS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../.claude/skills/sayem-reel-engine/assets/icons')

def ic(name, size, sw=1.7):
    s = open(f'{ICONS}/{name}.svg').read()
    s = re.sub(r'<!--.*?-->', '', s, flags=re.S).strip()
    s = re.sub(r'\sclass="[^"]*"', '', s)
    s = s.replace('width="24"', f'width="{size}"').replace('height="24"', f'height="{size}"')
    s = re.sub(r'stroke-width="[\d.]+"', f'stroke-width="{sw}"', s, count=1)
    return re.sub(r'\s+', ' ', s)

def tile(name, size, dark=True, color=None):
    c = color or ('#F5F9F2' if dark else '#0B5D3B')
    return f'<div class="gt {"d" if dark else "l"}" style="width:{size}px;height:{size}px;color:{c}">{ic(name, int(size*.6))}</div>'

def photo(src, w, h, cap, rot, t, x, y, extra=''):
    return f'''<div class="el" style="left:{x}px;top:{y}px" data-in="{t}" data-sfx="pop">
 <div class="frame" data-fx="card3d" data-t="{t}" data-r="{rot}"><i class="tape"></i><div style="width:{w}px;height:{h}px;overflow:hidden;border-radius:8px"><img data-fx="kb" data-t="{t}" src="img/{src}" style="width:{w}px;height:{h}px;object-fit:cover;display:block"></div><div class="cap2">{cap}</div></div>{extra}
</div>'''

BEAMS3 = '<div class="beams"><i class="beam" style="left:180px" data-fx="beam" data-a="-16"></i><i class="beam" style="left:450px" data-fx="beam" data-a="0"></i><i class="beam" style="left:720px" data-fx="beam" data-a="16"></i></div>'

def label(text, x, y, w, dark=True, t=None):
    col = '#F5F9F2' if dark else '#0B5D3B'
    return f'<div class="abs" style="left:{x}px;top:{y}px;width:{w}px;text-align:center;font:700 34px/1.25 var(--font);color:{col}">{text}</div>'

def popdisc(src, cx, cy, r, iw, ih, dx, t, fill, sheen_t, popup=300):
    """glass disc with a background-free cutout whose head pops out above the circle"""
    d=2*r; W=d; H=d+popup
    return f'''<div class="el" style="left:{cx-r}px;top:{cy-r-popup}px;width:{W}px;height:{H}px" data-in="{t}" data-sfx="0"><div data-fx="glassin" data-t="{t+0.02}" style="position:absolute;inset:0;transform-origin:50% {popup+r}px">
  <div class="gdisc" style="position:absolute;left:0;top:{popup}px;width:{d}px;height:{d}px"><i class="gfill" style="background:{fill}"></i><i class="gsheen" data-fx="sheen" data-t="{sheen_t}"></i></div>
  <div style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;border-radius:0 0 {r}px {r}px;overflow:hidden;z-index:2"><img data-fx="rise" data-t="{t+0.05}" src="img/{src}" style="position:absolute;left:{(W-iw)//2+dx}px;top:{H-ih+8}px;width:{iw}px;height:{ih}px;filter:drop-shadow(0 12px 24px rgba(0,0,0,.35))"></div>
 </div></div>'''

S = []
# S0 DARK · greeting — salam photo in a round glass disc, animated in
S.append(f'''<div class="scene dark" data-s="0">
 <div class="stage">{BEAMS3}
  <div class="el" style="left:180px;top:250px;width:720px;height:720px;border-radius:50%;background:radial-gradient(circle,rgba(245,197,66,.35),rgba(245,197,66,0) 65%)" data-in="0.05" data-a="fade" data-sfx="0"></div>
  <div class="el" style="left:190px;top:260px" data-in="0" data-a="fade" data-sfx="0"><div data-fx="orbit" data-t="0"><svg width="700" height="700" viewBox="0 0 700 700"><circle cx="350" cy="350" r="340" fill="none" stroke="rgba(245,249,242,.45)" stroke-width="3" stroke-dasharray="4 18" stroke-linecap="round"/><circle cx="350" cy="10" r="9" fill="#F5C542"/><circle cx="10" cy="350" r="6" fill="#F5F9F2"/></svg></div></div>
  <svg class="abs" style="left:215px;top:285px" width="650" height="650" viewBox="0 0 650 650"><circle data-draw="0.15,1.1" cx="325" cy="325" r="318" fill="none" stroke="#F5C542" stroke-width="6" stroke-linecap="round" transform="rotate(-90 325 325)" style="filter:drop-shadow(0 0 12px rgba(245,197,66,.85))"/></svg>
  {popdisc('cut_suit.png',540,610,300,820,727,0,0,'radial-gradient(circle at 50% 40%,#E0394F,#9E1A2C 75%)',0.55)}
  <div class="el big" style="left:0;right:0;top:1060px;font-size:96px;color:#F5F9F2" data-in="0.12" data-sfx="0">আসসালামু <span class="glow" data-gl="0.58">আলাইকুম</span></div>
 </div>
</div>''')

# S1 LIGHT · upcoming election
row = ''
for i, (n, lab, t, sfx) in enumerate([('lucide-vote', 'ব্যালট', 2.40, 'pop'), ('lucide-stamp', 'সিল', 2.90, 'thud'), ('lucide-fingerprint', 'ভোটার', 3.40, 'pop'), ('tabler-square-check', 'নির্বাচন', 4.10, 'tick')]):
    x = 100 + i * 230
    row += f'<div class="el" style="left:{x}px;top:880px" data-in="{t}" data-a="pop" data-sfx="{sfx}" data-float>{tile(n, 190, False)}{label(lab, -20, 205, 230, False)}</div>'
S.append(f'''<div class="scene light" data-s="1.62">
 <div class="stage">
  <div class="el eyebrow" style="top:360px;font-size:34px" data-in="1.8">আসন্ন</div>
  <div class="el h" style="top:460px;font-size:88px" data-in="1.8">ইউনিয়ন পরিষদ <span class="hl" data-hl="4.1">নির্বাচন</span></div>
  <div class="el" style="left:0;right:0;margin:auto;top:650px;width:max-content" data-in="2.23" data-a="pop" data-sfx="0"><span class="pill" style="background:#0B5D3B;color:#fff;font-size:44px;padding:16px 36px">১০ নং গল্লাই ইউনিয়ন</span></div>
  {row}
 </div>
</div>''')

# S2 DARK · Hossainpur village
S.append(f'''<div class="scene dark" data-s="4.9">
 <div class="stage"><div class="beams"><i class="beam" style="left:450px" data-fx="beam" data-a="0"></i></div>
  <div class="el" style="left:478px;top:250px" data-in="5.23" data-a="pop" data-sfx="chime"><svg width="124" height="160" viewBox="0 0 62 80" style="filter:drop-shadow(0 0 18px rgba(245,197,66,.7))"><path d="M31 78C14 54 4 41 4 28a27 27 0 0 1 54 0c0 13-10 26-27 50z" fill="#F5C542" stroke="#fff" stroke-width="3"/><circle cx="31" cy="28" r="10" fill="#0F5132"/></svg></div>
  <div class="el big" style="left:0;right:0;top:470px;font-size:124px;color:#F5F9F2" data-in="5.3" data-sfx="0"><span class="glow" data-gl="5.4">হোসেনপুর</span></div>
  <div class="el h" style="top:660px;font-size:54px;color:#B5D3C0" data-in="6.18">গ্রামের মানুষ তাঁকে <span class="glow" data-gl="6.84">চেনেন</span></div>
  <svg class="el" style="left:0;top:960px" width="1080" height="460" viewBox="0 0 1080 460" data-in="5.3" data-a="fade" data-sfx="0">
   <path d="M0 330 Q270 270 540 300 T1080 290 V460 H0z" fill="rgba(245,197,66,.13)"/><path d="M0 380 Q300 340 560 360 T1080 350 V460 H0z" fill="rgba(46,139,87,.35)"/>
   <g fill="rgba(245,249,242,.18)"><rect x="120" y="230" width="150" height="90" rx="6"/><path d="M105 235 L195 165 L285 235z"/><rect x="430" y="245" width="130" height="75" rx="6"/><path d="M415 250 L495 190 L575 250z"/><rect x="770" y="225" width="160" height="95" rx="6"/><path d="M755 230 L850 160 L945 230z"/></g>
   <g fill="rgba(46,139,87,.75)"><circle cx="330" cy="205" r="52"/><circle cx="640" cy="215" r="44"/><circle cx="1000" cy="200" r="56"/><circle cx="40" cy="215" r="46"/></g>
   <g stroke="rgba(46,139,87,.8)" stroke-width="10"><path d="M330 250v70M640 255v65M1000 250v70M40 255v65"/></g>
  </svg>
 </div>
</div>''')

# S3 LIGHT · four qualities
cards = ''
for i, (n, word, t) in enumerate([('lucide-shield-check', 'সৎ', 7.93), ('lucide-helping-hand', 'পরোপকারী', 8.53), ('lucide-trending-up', 'পরিশ্রমী', 9.43), ('lucide-moon-star', 'ধার্মিক', 10.40)]):
    x = 96 + (i % 2) * 456; y = 600 + (i // 2) * 250
    cards += f'<div class="el card" style="left:{x}px;top:{y}px;width:432px;height:220px;display:flex;align-items:center;gap:22px;padding:0 24px" data-in="{t}" data-a="pop" data-float>{tile(n, 110, False)}<span style="font:800 50px/1.2 var(--font);color:#0B5D3B;white-space:nowrap">{word}</span></div>'
S.append(f'''<div class="scene light" data-s="7.37">
 <div class="stage">
  <div class="el h" style="top:380px;font-size:70px" data-in="7.53">একজন <span class="hl" data-hl="10.8">মানুষ</span> হিসেবে</div>
  {cards}
 </div>
</div>''')

# S4 DARK · name reveal with lower third
S.append(f'''<div class="scene dark" data-s="11.72">
 <div class="stage">{BEAMS3}
  <div class="el" style="left:190px;top:200px" data-in="12.03" data-sfx="0">
   <div class="frame dk" data-fx="card3d" data-t="12.03" data-r="0" style="padding:12px;border-radius:26px"><div style="width:700px;height:604px;overflow:hidden;border-radius:16px"><img data-fx="kb" data-t="12.03" src="img/suit_card.jpg" style="width:700px;height:604px;object-fit:cover;display:block"></div></div>
  </div>
  <div class="el" style="left:96px;top:900px" data-in="12.55" data-a="left" data-sfx="thud"><div style="background:linear-gradient(90deg,#D7263D,#B21E33);border-radius:20px;padding:18px 40px 22px;box-shadow:0 20px 40px -12px rgba(0,0,0,.6),0 0 30px rgba(215,38,61,.4);font:800 84px/1.25 var(--font);color:#fff;width:max-content">মোঃ জামাল হোসেন</div></div>
  <div class="el" style="left:96px;top:1062px" data-in="13.0" data-a="left" data-sfx="0"><div class="glass" style="padding:14px 30px;border-radius:16px;font:700 38px/1.3 var(--font);color:#F5C542;width:max-content">হোসেনপুর · ১০ নং গল্লাই ইউনিয়ন</div></div>
 </div>
</div>''')

# S5 LIGHT · social work photos
S.append(f'''<div class="scene light" data-s="13.88">
 <div class="stage">
  <div class="el h" style="top:150px;font-size:68px" data-in="14.13">সমাজের <span class="hl" data-hl="14.63">নানা কাজে</span></div>
  {photo('w_elders.jpg', 540, 422, 'এলাকার মুরুব্বিদের সাথে', -5, 14.13, 70, 290)}
  {photo('home_document.jpg', 540, 405, 'এলাকাবাসীর সাথে', 4, 15.57, 450, 800)}
  <div class="el" style="left:0;right:0;margin:auto;top:1330px;width:max-content" data-in="16.93" data-a="pop" data-sfx="chime"><div style="display:flex;align-items:center;gap:18px;background:#0B5D3B;color:#fff;border-radius:999px;padding:14px 36px 14px 18px;box-shadow:var(--shadow);font:800 44px/1.2 var(--font)"><span style="display:flex;width:72px;height:72px;border-radius:50%;background:#D7263D;align-items:center;justify-content:center">{ic('tabler-heart-handshake', 44, 2)}</span>সুখে-দুঃখে, সবসময় পাশে</div></div>
 </div>
</div>''')

# S6 DARK · youth to elders
S.append(f'''<div class="scene dark" data-s="18.55">
 <div class="stage">{BEAMS3}
  <div class="el h" style="top:170px;font-size:76px" data-in="18.77"><span class="glow" data-gl="18.77">তরুণ</span> থেকে <span class="glow" data-gl="19.41">মুরুব্বি</span></div>
  {photo('youth_football.jpg', 520, 372, 'তরুণ খেলোয়াড়দের সাথে', -4, 18.77, 60, 320)}
  {photo('upazila_parishad.jpg', 520, 390, 'মুরুব্বিদের সাথে', 4, 19.41, 500, 780)}
  <div class="el glowcard" style="left:96px;top:1290px;width:888px;height:140px;display:flex;align-items:center;justify-content:center;gap:24px" data-in="20.1"><span style="color:#F5C542">{ic('tabler-users-group', 70, 1.8)}</span><span style="font:700 46px/1.2 var(--font);color:#F5F9F2">সবার সাথে <span class="glow" data-gl="21.07">আন্তরিক সম্পর্ক</span></span></div>
 </div>
</div>''')

# S7 LIGHT · kinetic: party-neutral, humanity
S.append(f'''<div class="scene light" data-s="22.25">
 <div class="stage">
  <div class="el" style="left:0;right:0;top:0;bottom:0" data-in="22.3" data-out="23.72" data-sfx="0">
   <div class="el" style="left:430px;top:400px" data-in="22.43" data-a="pop">{tile('tabler-users', 220, False)}</div>
   <div class="el big" style="left:0;right:0;top:700px;font-size:120px;color:#0B5D3B" data-in="22.43" data-sfx="0">দল মত</div>
   <div class="el big" style="left:0;right:0;top:860px;font-size:104px" data-in="23.05" data-sfx="0"><span class="hl" data-hl="23.1">নির্বিশেষে</span></div>
  </div>
  <div class="el" style="left:430px;top:400px" data-in="23.8" data-a="pop" data-sfx="chime">{tile('tabler-heart-handshake', 220, False, '#D7263D')}</div>
  <div class="el big" style="left:0;right:0;top:700px;font-size:120px;color:#0B5D3B" data-in="23.8" data-sfx="0">মানবতার</div>
  <div class="el big" style="left:0;right:0;top:860px;font-size:104px" data-in="24.38" data-sfx="0"><span class="hl" data-hl="24.42">কল্যাণে</span></div>
 </div>
</div>''')

# S8 DARK · values + modern ward skyline
vals = ''
for i, (n, w, t) in enumerate([('lucide-shield-check', 'দুর্নীতিমুক্ত', 25.13), ('lucide-eye', 'স্বচ্ছ', 25.52), ('lucide-landmark', 'জবাবদিহিমূলক', 26.27)]):
    x = 75 + i * 320
    vals += f'<div class="el" style="left:{x}px;top:230px;width:290px" data-in="{t}" data-a="pop" data-float><div style="display:flex;justify-content:center">{tile(n, 190)}</div>{label(w, 0, 215, 290)}</div>'
bld = ''
for i, (x, w, h, t) in enumerate([(110, 130, 240, 27.4), (260, 150, 380, 27.55), (430, 170, 470, 27.7), (620, 150, 330, 27.85), (790, 160, 280, 28.0)]):
    win = ''.join(f'<i style="position:absolute;left:{18+c*((w-36)//3)}px;top:{24+r*56}px;width:{(w-36)//3-12}px;height:30px;border-radius:4px;background:rgba(245,197,66,{.55 if (r+c+i)%3 else .18})"></i>' for r in range(int(h//56)-1) for c in range(3))
    bld += f'<div class="abs" data-fx="grow" data-t0="{t}" data-h="{h}" style="left:{x}px;bottom:0;width:{w}px;overflow:hidden;border-radius:12px 12px 0 0;background:linear-gradient(180deg,rgba(46,139,87,.95),rgba(11,93,59,.95));border:2px solid rgba(245,197,66,.5);border-bottom:0"><div class="abs" style="left:0;bottom:0;width:{w}px;height:{h}px">{win}</div></div>'
S.append(f'''<div class="scene dark" data-s="24.98">
 <div class="stage"><div class="beams"><i class="beam" style="left:240px" data-fx="beam" data-a="-14"></i><i class="beam" style="left:660px" data-fx="beam" data-a="14"></i></div>
  {vals}
  <div class="el h" style="top:560px;font-size:74px" data-in="26.87">একটি <span class="glow" data-gl="27.37">আধুনিক ওয়ার্ড</span></div>
  <div class="el h" style="top:680px;font-size:56px;color:#B5D3C0" data-in="28.57">গড়ার <span class="gpill" data-gp="29.07">প্রত্যয়ে</span></div>
  <div class="el" style="left:0;top:880px;width:1080px;height:500px" data-in="27.3" data-sfx="0">{bld}<div class="abs" style="left:60px;right:60px;bottom:0;height:6px;border-radius:3px;background:#F5C542;box-shadow:0 0 18px rgba(245,197,66,.8)"></div></div>
 </div>
</div>''')

# S9 LIGHT · candidacy: posters + stamp
S.append(f'''<div class="scene light" data-s="29.88">
 <div class="stage">
  <div class="el eyebrow" style="top:160px;font-size:34px" data-in="30.0">এবার তিনি</div>
  {photo('poster_yellow.jpg', 470, 588, '৪ নং ওয়ার্ড', -5, 30.0, 70, 270)}
  {photo('poster_square.jpg', 440, 440, 'মেম্বার পদপ্রার্থী', 5, 30.57, 560, 430)}
  <div class="el" style="left:150px;top:1080px" data-in="31.62" data-a="pop" data-sfx="thud"><div class="stamp" style="transform:rotate(-7deg)"><div style="font:800 76px/1.25 var(--font)">মেম্বার পদপ্রার্থী</div><div style="font:700 42px/1.3 var(--font)">৪ নং ওয়ার্ড</div></div></div>
 </div>
</div>''')

# S10 DARK · slogan
S.append(f'''<div class="scene dark" data-s="32.88">
 <div class="stage">{BEAMS3}
  <div class="el" style="left:465px;top:250px" data-in="33.07" data-a="pop" data-sfx="sparkle">{tile('tabler-flag', 150, True, '#F5C542')}</div>
  <div class="el big" style="left:0;right:0;top:500px;font-size:104px;color:#F5F9F2" data-in="33.07" data-sfx="0"><span class="gpill" data-gp="33.07">সততায়</span> অটল,</div>
  <div class="el big" style="left:0;right:0;top:680px;font-size:104px;color:#F5F9F2" data-in="34.3" data-sfx="0"><span class="glow" data-gl="34.3">সেবায়</span> অবিচল</div>
  <svg class="abs" style="left:240px;top:850px" width="600" height="20" viewBox="0 0 600 20"><path data-draw="34.74,0.6" d="M10 10 H590" stroke="#F5C542" stroke-width="6" stroke-linecap="round" style="filter:drop-shadow(0 0 8px rgba(245,197,66,.9))"/></svg>
  <div class="el h" style="top:920px;font-size:38px;font-style:italic;color:#B5D3C0" data-in="34.9" data-sfx="0">জনসেবা ও ন্যায়-ইনসাফ ভিত্তিক সমাজ প্রতিষ্ঠায়</div>
 </div>
</div>''')

# S11 LIGHT · end card
S.append(f'''<div class="scene light" data-s="35.45" data-origin="540,960">
 <div class="stage">
  <div class="el eyebrow" style="top:70px;font-size:32px" data-in="35.6">১০ নং গল্লাই ইউনিয়ন পরিষদ নির্বাচন</div>
  <svg class="abs" style="left:240px;top:180px" width="600" height="600" viewBox="0 0 600 600"><circle data-draw="35.8,1.0" cx="300" cy="300" r="292" fill="none" stroke="#D7263D" stroke-width="6" transform="rotate(-90 300 300)"/></svg>
  {popdisc('cut_wave.png',540,480,270,560,605,10,35.6,'radial-gradient(circle at 50% 40%,#2E8B57,#0B5D3B 75%)',36.3,220)}
  <div class="el" style="left:0;right:0;margin:auto;top:800px;width:max-content" data-in="37.15" data-a="pop"><span class="pill" style="background:#D7263D;color:#fff;font-size:40px;padding:14px 34px">মেম্বার পদপ্রার্থী · ৪ নং ওয়ার্ড</span></div>
  <div class="el big" style="left:0;right:0;top:885px;font-size:92px;color:#0B5D3B" data-in="39.54" data-sfx="thud">মোঃ <span class="hl" data-hl="39.76">জামাল হোসেন</span></div>
  <div class="el" style="left:0;right:0;top:1025px;text-align:center;font:700 40px/1.3 var(--font);color:#2E8B57;font-style:italic" data-in="40.2" data-sfx="0">“সততায় অটল, সেবায় অবিচল”</div>
  <div class="el" style="left:0;right:0;margin:auto;top:1110px;width:max-content" data-in="40.87" data-a="pop" data-sfx="sparkle"><div style="background:#0B5D3B;color:#fff;border-radius:999px;padding:16px 44px;font:800 46px/1.3 var(--font);box-shadow:0 18px 36px -12px rgba(11,93,59,.6)">আপনাদের দোয়া ও সমর্থন প্রত্যাশী</div></div>
  <div class="el" style="left:0;right:0;top:1480px;text-align:center" data-in="43.2" data-sfx="tick"><div style="font:700 30px/1.3 var(--font);color:#D7263D">প্রচারে ও সমর্থন কামনায়</div><div style="font:700 34px/1.4 var(--font);color:#0B5D3B">১০ নং গল্লাই ইউনিয়ন ও ৪ নং ওয়ার্ডের সর্বস্তরের জনগণ</div></div>
 </div>
</div>''')

# S12 DARK · creator credit
S.append(f'''<div class="scene dark" data-s="44.6" data-origin="540,960">
 <div class="stage">{BEAMS3}
  <div class="el" style="left:390px;top:470px;width:300px;height:300px;border-radius:50%;overflow:hidden;border:6px solid #F5C542;box-shadow:0 0 60px rgba(245,197,66,.55)" data-in="44.85" data-a="pop" data-sfx="sparkle"><img src="img/photo.png" style="width:100%;height:100%;object-fit:cover"></div>
  <svg class="abs" style="left:360px;top:440px" width="360" height="360" viewBox="0 0 360 360"><circle data-draw="45.0,1.0" cx="180" cy="180" r="174" fill="none" stroke="#F5C542" stroke-width="3" stroke-dasharray="1" transform="rotate(-90 180 180)" opacity=".7"/></svg>
  <div class="el" style="left:0;right:0;top:830px;text-align:center;font:600 40px/1 Montserrat;letter-spacing:.18em;color:#B5D3C0" data-in="45.2" data-sfx="0">CREATED BY</div>
  <div class="el" style="left:0;right:0;top:890px;text-align:center;font:800 104px/1.1 Montserrat;color:#F5F9F2" data-in="45.35" data-sfx="0"><span class="glow" data-gl="45.5">Sayem Jamil</span></div>
  <div class="el" style="left:0;right:0;top:1030px;text-align:center;font:600 40px/1.2 Montserrat;color:#B5D3C0" data-in="45.6" data-sfx="0">Graphic Designer &amp; Video Editor</div>
  <div class="el" style="left:0;right:0;top:1110px;display:flex;justify-content:center;gap:26px" data-in="45.8" data-sfx="0">
   <img class="el tool" src="img/tool_0.png" data-in="45.85" data-a="pop" style="position:relative;--g:#B98CFF">
   <img class="el tool" src="img/tool_1.png" data-in="45.95" data-a="pop" data-sfx="0" style="position:relative;--g:#31A8FF">
   <img class="el tool" src="img/tool_2.png" data-in="46.05" data-a="pop" data-sfx="0" style="position:relative;--g:#EA77FF">
   <img class="el tool" src="img/tool_3.png" data-in="46.15" data-a="pop" data-sfx="0" style="position:relative;--g:#FF9A00">
  </div>
  <div class="el glowcard cta" style="top:1290px;left:150px;width:780px;height:96px" data-in="46.4" data-sfx="tick"><div class="ic" style="width:58px;height:58px"><svg width="34" height="34" viewBox="0 0 26 26"><path d="M13 2a11 11 0 0 0-9.5 16.5L2 24l5.7-1.5A11 11 0 1 0 13 2z" fill="none" stroke="#F5F9F2" stroke-width="2.4" stroke-linejoin="round"/></svg></div><span class="k" style="font-size:30px;width:170px">WhatsApp</span><span class="v" style="font-size:42px">01620171960</span></div>
 </div>
</div>''')

HTML = '''<!DOCTYPE html>
<html lang="bn">
<head>
<meta charset="utf-8">
<title>Jamal_Hossain_9x16_v1</title>
<link rel="stylesheet" href="engine/engine.css">
<style>
.gdisc{position:relative;width:600px;height:600px;border-radius:50%;overflow:hidden;background:linear-gradient(145deg,rgba(255,255,255,.42),rgba(255,255,255,.10) 45%,rgba(245,197,66,.22));border:2px solid rgba(255,255,255,.7);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);box-shadow:0 30px 80px rgba(0,0,0,.45),inset 0 2px 0 rgba(255,255,255,.8),inset 0 -12px 30px rgba(0,0,0,.18)}
.gdisc::after{content:"";position:absolute;left:12%;right:12%;top:3%;height:20%;border-radius:50%;background:linear-gradient(180deg,rgba(255,255,255,.55),rgba(255,255,255,0));pointer-events:none;z-index:3}
.gfill{position:absolute;inset:26px;border-radius:50%;box-shadow:inset 0 0 40px rgba(0,0,0,.35);z-index:1}
.gphoto{position:absolute;inset:30px;border-radius:50%;overflow:hidden;box-shadow:0 0 0 2px rgba(255,255,255,.55),inset 0 0 30px rgba(0,0,0,.35);z-index:1}
.gphoto img{width:100%;height:100%;object-fit:cover;display:block;transform-origin:52% 40%}
.gsheen{position:absolute;top:-20%;left:0;width:34%;height:140%;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.55),rgba(255,255,255,0));transform:translateX(-200%) rotate(20deg);z-index:2;pointer-events:none}
#root{width:1080px;height:1920px}
#cap{left:96px;right:96px;bottom:300px;height:150px}
.h{left:96px;right:96px}
.fadeb{-webkit-mask-image:linear-gradient(180deg,#000 72%,transparent 98%);mask-image:linear-gradient(180deg,#000 72%,transparent 98%)}
.frame{position:relative;background:#fff;padding:14px 14px 62px;border-radius:16px;box-shadow:0 6px 16px rgba(40,80,60,.16),0 34px 60px -20px rgba(5,38,26,.45)}
.frame.dk{background:linear-gradient(160deg,rgba(255,255,255,.18),rgba(255,255,255,.04));border:1.5px solid rgba(245,197,66,.6);box-shadow:0 0 50px rgba(245,197,66,.25),0 40px 70px -20px rgba(0,0,0,.6)}
.frame .cap2{position:absolute;left:0;right:0;bottom:14px;text-align:center;font:700 30px/1.2 var(--font);color:#0B5D3B}
.tape{position:absolute;top:-18px;left:50%;width:150px;height:38px;margin-left:-75px;background:rgba(245,197,66,.55);border-radius:4px;transform:rotate(-3deg);z-index:2}
.stamp{border:8px solid #D7263D;border-radius:22px;padding:18px 36px;color:#D7263D;text-align:center;background:rgba(255,255,255,.6)}
.gt svg{position:relative;z-index:1}
.light .card{background:linear-gradient(160deg,#fff,#F6FAF4)}
.scene.dark::after{content:"";position:absolute;inset:0;background:radial-gradient(circle at 50% 110%,rgba(215,38,61,.18),transparent 55%);pointer-events:none}
</style>
</head>
<body>
<div id="root">
''' + '\n\n'.join(S) + '''

<div id="cap"><div class="t"></div></div>
</div>
<script>
window.VIDEO={end:49.0,origin:[540,960],revealRadius:2250,host:null,captions:{hideAt:43.1,maxWords:5},logos:{},
 extraCues:[[0.02,'whoosh'],[0.6,'sparkle'],[44.15,'riser'],[44.85,'thud'],[46.9,'bell']]};
</script>
<script src="data.js"></script>
<script src="logos.js"></script>
<script src="engine/engine.js"></script>
<script>
const _c=(x)=>Math.min(1,Math.max(0,x));
FX.card3d=(el,t)=>{const p=1-Math.pow(1-_c((t-+el.dataset.t)/.95),3);const r=+el.dataset.r;const d=Math.sin((t-+el.dataset.t)*.9)*1.2;
 el.style.transform=`perspective(1600px) rotateY(${(1-p)*-32+d}deg) rotateX(${(1-p)*12}deg) rotate(${r*(0.4+0.6*p)}deg)`;};
FX.glassin=(el,t)=>{const x=_c((t-+el.dataset.t)/.75);const c1=1.70158,c3=c1+1;const b=x<=0?0:1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2);el.style.transform=`scale(${b}) rotate(${-28*(1-x)*(1-x)}deg)`;el.style.opacity=_c(x*4);};
FX.zoomin=(el,t)=>{const x=_c((t-+el.dataset.t)/1.4);el.style.transform=`scale(${1.4-0.32*(1-Math.pow(1-x,3))}) rotate(${28*Math.pow(1-x,2)}deg)`;};
FX.sheen=(el,t)=>{const x=_c((t-+el.dataset.t)/.7);el.style.transform=`translateX(${-200+520*(1-Math.pow(1-x,2))}%) rotate(20deg)`;};
FX.rise=(el,t)=>{const x=_c((t-+el.dataset.t)/.9);const e=1-Math.pow(1-x,3);el.style.transform=`translateY(${(1-e)*260}px) scale(${1.15-0.15*e})`;el.style.transformOrigin="50% 100%";};
FX.orbit=(el,t)=>{el.style.transform=`rotate(${t*22}deg)`;};
FX.kb=(el,t)=>{const p=_c((t-+el.dataset.t)/7);el.style.transform=`scale(${1.12-0.1*p})`;};
FX.grow=(el,t)=>{const p=_c((t-+el.dataset.t0)/.75);el.style.height=(+el.dataset.h*(1-Math.pow(1-p,3)))+'px';};
</script>
</body>
</html>
'''
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build/index.html'), 'w').write(HTML)
print('ok', len(HTML))
