"""Map intro (Bangladesh -> Cumilla -> Chandina -> pin) rendered as its own short clip, then joined in front of the main reel.
Boundaries: geoBoundaries gbOpen BGD ADM3 (CC BY 4.0), via the npm package bangladesh-geojson. See map/SOURCE.json.
run: python3 -I gen_intro.py   (from members/jamal_hossain) -> build_intro/index.html"""
import json, math, os, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'build_intro')
DUR = 3.4
g = json.load(open(os.path.join(HERE, 'map/bd_upazilas.geojson')))
LAT0 = 23.6; K = 1000; CL = math.cos(math.radians(LAT0))
def P(lon, lat): return ((lon - 88.0) * CL * K, (26.7 - lat) * K)

def rings(geom):
    if geom['type'] == 'Polygon': return geom['coordinates']
    return [r for poly in geom['coordinates'] for r in poly]

paths = []; cum_pts = []; ch_pts = []; allx = []; ally = []
for f in g['features']:
    p = f['properties']; d = ''
    for r in rings(f['geometry']):
        pts = [P(*c[:2]) for c in r]
        allx += [x for x, _ in pts]; ally += [y for _, y in pts]
        d += 'M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + 'Z'
        if p.get('district_name') == 'Cumilla': cum_pts += pts
        if p.get('name') == 'Chandina': ch_pts += pts
    cls = 'ch' if p.get('name') == 'Chandina' else ('cu' if p.get('district_name') == 'Cumilla' else 'bd')
    paths.append(f'<path class="{cls}" d="{d}" pathLength="1"/>')

def box(pts):
    xs = [x for x, _ in pts]; ys = [y for _, y in pts]
    return min(xs), min(ys), max(xs), max(ys)
bx = (min(allx), min(ally), max(allx), max(ally)); cb = box(cum_pts); hb = box(ch_pts)
chc = ((hb[0] + hb[2]) / 2, (hb[1] + hb[3]) / 2)
# camera keyframes: (time, centre x, centre y, view width). Screen is 1080x1920; target point sits at screen y=820.
def cam(cx, cy_screen_target, w):
    h = w * 1920 / 1080; return cx, cy_screen_target + (960 - 820) / 1920 * h, w
W0 = (bx[2] - bx[0]) * 1.18
k0 = (0.0, (bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2 + 300, W0 * 1.08)
k1 = (0.85, (bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2 + 250, W0)
k2 = (1.7,) + cam((cb[0] + cb[2]) / 2, (cb[1] + cb[3]) / 2, (cb[2] - cb[0]) * 1.9)
k3 = (2.5,) + cam(chc[0], chc[1], (hb[2] - hb[0]) * 2.6)
k4 = (DUR,) + cam(chc[0], chc[1], (hb[2] - hb[0]) * 2.35)
KEYS = [k0, k1, k1, k2, k3, k4]

SCENE = f'''<div class="scene dark" data-s="0">
 <div class="stage">
  <svg id="map" class="abs" style="left:0;top:0" width="1080" height="1920" data-fx="mapcam">
   <defs><filter id="gl"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
   <g id="mg">{''.join(paths)}</g>
  </svg>
  <div class="el" style="left:0;right:0;top:250px;text-align:center" data-in="0.15" data-out="0.9" data-sfx="tick"><span class="lab">বাংলাদেশ</span></div>
  <div class="el" style="left:0;right:0;top:250px;text-align:center" data-in="1.05" data-out="1.65" data-sfx="tick"><span class="lab red">কুমিল্লা জেলা</span></div>
  <div class="el" style="left:0;right:0;top:250px;text-align:center" data-in="2.0" data-sfx="tick"><span class="lab gold">চান্দিনা উপজেলা</span></div>
  <div class="el" style="left:478px;top:660px" data-in="2.45" data-a="pop" data-sfx="thud"><div data-fx="pindrop" data-t="2.45"><svg width="124" height="160" viewBox="0 0 62 80" style="filter:drop-shadow(0 0 18px rgba(245,197,66,.8))"><path d="M31 78C14 54 4 41 4 28a27 27 0 0 1 54 0c0 13-10 26-27 50z" fill="#D7263D" stroke="#fff" stroke-width="3"/><circle cx="31" cy="28" r="10" fill="#fff"/></svg></div></div>
  <div class="abs" style="left:540px;top:820px"><i class="rip" data-fx="ripple" data-t="2.55"></i><i class="rip" data-fx="ripple" data-t="2.8"></i></div>
  <div class="el" style="left:0;right:0;margin:auto;top:900px;width:max-content" data-in="2.7" data-a="pop" data-sfx="chime"><span class="pill" style="background:#F5C542;color:#05261A;font-size:50px;padding:16px 40px;box-shadow:0 20px 40px -12px rgba(0,0,0,.5)">১০ নং গল্লাই ইউনিয়ন</span></div>
  <div class="el" style="left:0;right:0;margin:auto;top:1010px;width:max-content" data-in="2.9" data-sfx="0"><span style="font:700 40px/1.3 var(--font);color:#F5F9F2">৪ নং ওয়ার্ড · হোসেনপুর</span></div>
  <div class="abs" style="left:0;right:0;bottom:60px;text-align:center;font:500 20px/1 sans-serif;color:rgba(245,249,242,.45)">Map boundaries © geoBoundaries, CC BY 4.0</div>
 </div>
</div>'''

HTML = f'''<!DOCTYPE html>
<html lang="bn"><head><meta charset="utf-8"><title>Jamal_Hossain_intro</title>
<link rel="stylesheet" href="engine/engine.css">
<style>
#root{{width:1080px;height:1920px}}
#cap{{display:none}}
#map path{{vector-effect:non-scaling-stroke;stroke-linejoin:round}}
#map .bd{{fill:rgba(181,211,192,.16);stroke:rgba(181,211,192,.45);stroke-width:1.2}}
#map .cu{{fill:rgba(181,211,192,.16);stroke:rgba(181,211,192,.45);stroke-width:1.2}}
#map .ch{{fill:rgba(181,211,192,.16);stroke:rgba(181,211,192,.45);stroke-width:1.2}}
.lab{{display:inline-block;font:800 64px/1.3 var(--font);color:#F5F9F2;background:rgba(255,255,255,.08);border:1.5px solid rgba(255,255,255,.3);border-radius:999px;padding:10px 44px;backdrop-filter:blur(10px)}}
.lab.red{{color:#fff;background:rgba(215,38,61,.85);border-color:rgba(255,255,255,.5)}}
.lab.gold{{color:#05261A;background:#F5C542;border-color:#fff}}
.rip{{position:absolute;left:-40px;top:-40px;width:80px;height:80px;border-radius:50%;border:4px solid #F5C542;opacity:0}}
</style></head><body><div id="root">
{SCENE}
<div id="cap"><div class="t"></div></div>
</div>
<script>
window.VIDEO={{end:{DUR},origin:[540,960],revealRadius:2250,host:null,captions:{{hideAt:0,maxWords:5}},logos:{{}},
 extraCues:[[0.0,'riser'],[0.9,'whoosh'],[1.7,'whoosh']]}};
</script>
<script src="data.js"></script>
<script src="logos.js"></script>
<script src="engine/engine.js"></script>
<script>
const _c=x=>Math.min(1,Math.max(0,x));const io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const KEYS={json.dumps(KEYS)};
const PATHS=[...document.querySelectorAll('#mg path')];
const mix=(a,b,p)=>a.map((v,i)=>Math.round(v+(b[i]-v)*p));
const BASE=[181,211,192,.16],RED=[215,38,61,.85],GOLD=[245,197,66,1];
FX.mapcam=(el,t)=>{{let i=0;while(i<KEYS.length-2&&t>KEYS[i+1][0])i++;const a=KEYS[i],b=KEYS[i+1];
 const p=io(_c((t-a[0])/Math.max(1e-6,b[0]-a[0])));const w=Math.exp(Math.log(a[3])+(Math.log(b[3])-Math.log(a[3]))*p);
 const cx=a[1]+(b[1]-a[1])*p,cy=a[2]+(b[2]-a[2])*p,h=w*1920/1080;el.setAttribute('viewBox',`${{cx-w/2}} ${{cy-h/2}} ${{w}} ${{h}}`);
 const dr=_c(t/0.8);const pc=_c((t-1.05)/.4),ph=_c((t-1.9)/.4);
 PATHS.forEach((pa,j)=>{{pa.style.strokeDasharray='1 1';pa.style.strokeDashoffset=(1-io(dr))+'';
  let c=BASE.slice(),sw=1.2,sc='rgba(181,211,192,.45)';
  if(pa.classList.contains('cu')||pa.classList.contains('ch')){{c=BASE.map((v,k)=>v+(RED[k]-v)*pc);sc=`rgba(255,255,255,${{.45+.4*pc}})`;sw=1.2+0.8*pc;}}
  if(pa.classList.contains('ch')){{c=c.map((v,k)=>v+(GOLD[k]-v)*ph);sw=1.2+2.3*ph;pa.style.filter=ph>0?'url(#gl)':'';}}
  pa.style.fill=`rgba(${{c[0]|0}},${{c[1]|0}},${{c[2]|0}},${{c[3].toFixed(3)}})`;pa.style.stroke=sc;pa.style.strokeWidth=sw;}});
 document.getElementById('mg').style.opacity=_c(t/0.35);}};
FX.pindrop=(el,t)=>{{const x=_c((t-+el.dataset.t)/.45);const b=x<1?(1-Math.pow(1-x,2)):1;const bounce=Math.sin(_c((t-+el.dataset.t-.45)/.3)*Math.PI)*12;
 el.style.transform=`translateY(${{-260*(1-b)-bounce}}px)`;el.style.opacity=_c(x*5);}};
FX.ripple=(el,t)=>{{const x=(t-+el.dataset.t)/1.0;if(x<0||x>1){{el.style.opacity=0;return;}}el.style.transform=`scale(${{1+5*x}})`;el.style.opacity=(1-x)*.9;}};
</script>
</body></html>'''

os.makedirs(OUT, exist_ok=True)
for d in ['engine']:
    if not os.path.exists(f'{OUT}/{d}'): shutil.copytree(f'{HERE}/build/{d}', f'{OUT}/{d}')
shutil.copy(f'{HERE}/build/logos.js', f'{OUT}/logos.js')
open(f'{OUT}/data.js', 'w').write('window.DATA=' + json.dumps({'lines': [], 'env': [], 'voice_end': 0.0}) + ';')
if not os.path.exists(f'{OUT}/voice.mp3'):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=mono', '-t', str(DUR), '-q:a', '4', f'{OUT}/voice.mp3'], check=True)
open(f'{OUT}/index.html', 'w').write(HTML)
print('ok', len(HTML), 'chandina centre', chc)
