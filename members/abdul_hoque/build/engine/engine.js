/* Sayem Reel Engine — deterministic, frame-by-frame motion for HTML reels.
   Everything visible is a function of time t (seconds). render.js calls window.seek(t) for every frame.
   Needs, loaded before this file:  data.js  (window.DATA = {lines:[{n,start,end,words:[[w,s,e]]}], env:[0..1 @30fps]})
                                     logos.js (window.LOGO_DATA = {key: dataURI})       – optional
                                     window.VIDEO = {...} config (see template/index.html)                       */
(function(){
const V=Object.assign({end:30,fps:30,origin:[540,560],host:null,captions:{hideAt:1e9,maxWords:5},logos:{},extraCues:[],revealRadius:1290},window.VIDEO||{});
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const prog=(t,a,d)=>clamp((t-a)/d);
const out3=p=>1-Math.pow(1-p,3);
const inout=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;
const back=p=>{const c=1.5;return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2)};
const lerp=(a,b,p)=>a+(b-a)*p;
const seg=new Intl.Segmenter('bn',{granularity:'grapheme'});
const DATA=window.DATA||{lines:[],env:[]};
const ENV=DATA.env||[], LINES=DATA.lines||[];
const env=t=>{const i=Math.floor(t*V.fps);return i>=0&&i<ENV.length?ENV[i]:0;};
const LOGO_DATA=window.LOGO_DATA||{};

/* ---------- glass icon tiles ----------
   <img data-icon="key" style="width:120px;height:120px">   → replaced by a premium glass tile.
   VIDEO.logos[key] = {mask:'key in LOGO_DATA'} (one-colour logo, recoloured per scene)
                    | {img:'path.png', tile:true}            (full-colour logo; tile:true = it already has its own rounded square)
                    | {text:'CapCut'}                         (placeholder until the real logo arrives)                */
function glassIcon(k,size,dark){const L=V.logos[k]||{text:k};let inner;
 if(L.mask)inner=`<i class="lg" style="--m:url(${LOGO_DATA[L.mask]||L.mask})"></i>`;
 else if(L.img)inner=`<img class="${L.tile?'tile':''}" src="${L.img}">`;
 else inner=`<span class="tx" style="font-size:${size*.2}px">${L.text||k}</span>`;
 return `<div class="gt ${dark?'d':'l'}" style="width:${size}px;height:${size}px">${inner}</div>`;}
document.querySelectorAll('img[data-icon]').forEach(im=>{const k=im.dataset.icon;const size=parseFloat(im.style.width)||100;const dark=!!im.closest('.scene.dark');
 const w=document.createElement('div');w.innerHTML=glassIcon(k,size,dark);const g=w.firstElementChild;
 im.classList.forEach(c=>{if(c!=='ico')g.classList.add(c);});
 for(const a of im.attributes)if(a.name.startsWith('data-')&&a.name!=='data-icon')g.setAttribute(a.name,a.value);
 if(im.classList.contains('abs')){g.style.position='absolute';g.style.left=im.style.left;g.style.top=im.style.top;}
 if(im.style.position)g.style.position=im.style.position;im.replaceWith(g);});

/* ---------- scenes (+ optional top bar: data-tag="logoKey|Name" data-prog="2/4") ---------- */
const scenes=[...document.querySelectorAll('.scene')];
scenes.forEach((s,i)=>{s.s=+s.dataset.s;s.e=i<scenes.length-1?+scenes[i+1].dataset.s:V.end;s.style.zIndex=i;
 if(s.dataset.tag){const [k,name]=s.dataset.tag.split('|');const [n,tot]=(s.dataset.prog||'1/4').split('/').map(Number);
  const tb=document.createElement('div');tb.className='el topbar';tb.dataset.in=s.s+0.25;tb.dataset.sfx='0';
  tb.innerHTML=`<div class="tag">${glassIcon(k,48,s.classList.contains('dark'))}${name}</div><div class="prog">${Array.from({length:tot},(_,j)=>`<i class="${j<n?'on':''}"></i>`).join('')}</div>`;
  s.querySelector('.stage').appendChild(tb);}});

/* ---------- host bubble (presenter photo, ring reacts to the voice) ----------
   VIDEO.host = {keys:[[t,cx,cy,diameter],...], fadeOutAt:51.2, nameHideAt:47.9}                                  */
const host=document.getElementById('host');let drawHost=()=>{};
if(host&&V.host){const HK=V.host.keys;const hph=host.querySelector('.ph'),hgl=host.querySelector('.glowr'),hds=host.querySelector('.dash'),hnm=host.querySelector('.name');
 const at=t=>{for(let i=0;i<HK.length-1;i++){const a=HK[i],b=HK[i+1];if(t>=a[0]&&t<b[0]){const p=inout((t-a[0])/(b[0]-a[0]));return [lerp(a[1],b[1],p),lerp(a[2],b[2],p)-Math.sin(p*Math.PI)*(Math.abs(a[3]-b[3])>40?60:0),lerp(a[3],b[3],p)];}}
  const l=t<HK[0][0]?HK[0]:HK[HK.length-1];return [l[1],l[2],l[3]];};
 drawHost=t=>{const [x,y,d]=at(t);const e=env(t);const pin=back(prog(t,HK[0][0]-0.35,.6)),pout=out3(prog(t,V.host.fadeOutAt??1e9,.45));
  host.style.opacity=clamp(prog(t,HK[0][0]-0.35,.3))*(1-pout);host.style.transform=`translate(${x}px,${y}px) scale(${(t<HK[0][0]+0.25?pin:1)*(1-.1*pout)})`;
  Object.assign(hph.style,{left:(-d/2)+'px',top:(-d/2)+'px',width:d+'px',height:d+'px',boxShadow:`0 0 ${30+40*e}px rgba(224,123,240,${.35+.4*e})`});
  const g=d*(1.08+.10*e);Object.assign(hgl.style,{left:(-g/2)+'px',top:(-g/2)+'px',width:g+'px',height:g+'px',opacity:.25+.75*e});
  const s=d*1.22;Object.assign(hds.style,{left:(-s/2)+'px',top:(-s/2)+'px',width:s+'px',height:s+'px',transform:`rotate(${t*16}deg)`});
  Object.assign(hnm.style,{left:'0px',top:(d/2-14)+'px',transform:`translateX(-50%) scale(${clamp(d/200,.85,1.1)})`,opacity:1-clamp((t-(V.host.nameHideAt??1e9))/.4)});};}

/* ---------- word-by-word captions ---------- */
const cap=document.getElementById('cap');let drawCap=()=>{};
if(cap){const capt=cap.querySelector('.t');const MW=V.captions.maxWords||5,HIDE=V.captions.hideAt??1e9;
 const PAGES=[];LINES.forEach(L=>{let cur=[];L.words.forEach((w,i)=>{cur.push(w);const brk=/[,?।!]$/.test(w[0]);if(cur.length>=MW||(brk&&cur.length>=2)||i===L.words.length-1){PAGES.push(cur);cur=[];}});});
 PAGES.forEach((p,i)=>{p.s=p[0][1]-0.08;const nx=PAGES[i+1];p.e=nx?Math.min(nx[0][1]-0.08,p[p.length-1][2]+0.6):p[p.length-1][2]+0.6;});
 drawCap=t=>{const p=t<HIDE?PAGES.find(p=>t>=p.s&&t<p.e):null;cap.style.opacity=p?1:0;if(!p){capt.innerHTML='';return;}
  let cur=-1;p.forEach((w,i)=>{if(t>=w[1]-0.03)cur=i;});
  capt.innerHTML=p.map((w,i)=>`<span class="w${i===cur?' on':''}" style="opacity:${i<=cur?1:0}">${w[0]}</span>`).join(' ');};}

/* ---------- effect library (data-fx="name") — catalogue in references/motion-catalog.md ---------- */
const FX={
 beam(el,t){const a=+el.dataset.a;el.style.transform=`rotate(${a+Math.sin(t*.6+a)*4}deg)`;el.style.opacity=.75+.25*Math.sin(t*.9+a);},
 hand(el,t){const c=el.dataset.c||125;el.setAttribute('transform',`rotate(${t*+el.dataset.r} ${c} ${c})`);},
 progress(el,t){el.style.width=(+(el.dataset.w||400)*inout(clamp((t-+el.dataset.t0)/+el.dataset.d)))+'px';},
 press(el,t){let s=1;for(const c of el.dataset.t.split(',').map(Number)){const p=(t-c)/.3;if(p>0&&p<1)s=Math.min(s,1-.12*Math.sin(p*Math.PI));}el.style.transform=`scale(${s})`;},
 glide(el,t){const p=out3(prog(t,+el.dataset.t,.6));el.style.opacity=p;el.style.transform=`translateX(${(1-p)*60}px)`;},
 type(el,t){const seq=JSON.parse(el.dataset.seq);const dt=+(el.dataset.dt||0.045);let cur=null;for(const s of seq)if(t>=s[0])cur=s;
   if(!cur||cur[1]===''){el.innerHTML=`<span style="color:#B9A9C6">${el.dataset.ph||''}</span>`;return;}
   const g=[...seg.segment(cur[1])].map(x=>x.segment);const n=clamp(Math.floor((t-cur[0])/dt)+1,0,g.length);
   const blink=n<g.length||Math.floor(t*2.2)%2===0;el.innerHTML=g.slice(0,n).join('')+`<i class="caret" style="opacity:${blink?1:0}"></i>`;},
 cursor(el,t){const P=JSON.parse(el.dataset.path);let x=P[0][1],y=P[0][2];for(let i=0;i<P.length-1;i++){const a=P[i],b=P[i+1];if(t>=a[0]&&t<b[0]){const p=inout((t-a[0])/(b[0]-a[0]));x=lerp(a[1],b[1],p);y=lerp(a[2],b[2],p)-Math.sin(p*Math.PI)*30;break;}if(t>=b[0]){x=b[1];y=b[2];}}
   el.style.transform=`translate(${x}px,${y}px)`;const r=el.querySelector('.ring');let o=0,s=.4;for(const k of P)if(k[3]){const p=(t-k[0])/.4;if(p>=0&&p<1){o=.9*(1-p);s=.4+p*1.1;}}r.style.opacity=o;r.style.transform=`scale(${s})`;},
 wave(el,t){if(!el._b){const n=+el.dataset.n;for(let i=0;i<n;i++){const b=document.createElement('i');b.style.cssText=`display:block;width:${el.dataset.big?14:5}px;border-radius:4px;background:${i%3?'#C34DD6':'#6B2FA0'}`;el.appendChild(b);}el._b=[...el.children];}
   const H=el.dataset.big?150:30;el._b.forEach((b,i)=>{const v=.25+.75*Math.abs(Math.sin(t*5.2+i*1.3)*Math.sin(t*2.1+i*.7));b.style.height=(H*v)+'px';});},
 envbars(el,t){const n=+(el.dataset.n||46),H=+(el.dataset.h||180);if(!el._b){for(let i=0;i<n;i++){const b=document.createElement('i');b.style.cssText='display:block;flex:1;border-radius:6px;background:linear-gradient(180deg,#E07BF0,#9B6BC4)';el.appendChild(b);}el._b=[...el.children];}
   el._b.forEach((b,i)=>{const v=.08+.92*env(t-i*0.012)*(.55+.45*Math.abs(Math.sin(i*.7+t*6)));b.style.height=(H*v)+'px';});},
 mixwave(el,t){const W=+(el.getAttribute('width')||760),H=+(el.getAttribute('height')||260),cols=['#E07BF0','#9B6BC4','#B9A9C6'];let s='';
   for(let k=0;k<3;k++){let d='';for(let x=0;x<=W;x+=6){const y=H/2+Math.sin(x*.035*(k+1)+t*(3+k))*40*Math.sin(x*.01+k)+Math.sin(x*.11+t*5+k*2)*18;d+=(x?'L':'M')+x+' '+y.toFixed(1);}
    s+=`<path d="${d}" fill="none" stroke="${cols[k]}" stroke-width="4" opacity=".85" stroke-linecap="round"/>`;}el.innerHTML=s;},
 split(el,t){const i=+el.dataset.i,gap=+(el.dataset.gap||140);const p=out3(prog(t,+el.dataset.t,.8));el.style.transform=`translateY(${(1-p)*(gap-i*gap)}px)`;el.style.opacity=.3+.7*p;},
 track(el,t){const k=+el.dataset.k;const cols=['#E07BF0','#9B6BC4','#B9A9C6'];const W=+(el.getAttribute('width')||560);let d='';
   for(let x=0;x<=W;x+=5){const a=k===0?28*Math.abs(Math.sin(x*.05+t*4))*Math.abs(Math.sin(x*.013)):k===1?22*Math.sin(x*.06+t*3):9*Math.sin(x*.21+t*7);d+=(x?'L':'M')+x+' '+(40+a*(k===0?Math.sign(Math.sin(x*.9)):1)).toFixed(1);}
   el.innerHTML=`<path d="${d}" fill="none" stroke="${cols[k%3]}" stroke-width="4" stroke-linecap="round"/>`;},
 erase(el,t){const p=inout(prog(t,+el.dataset.t,.6));el.style.opacity=1-p;el.style.filter=`blur(${10*p}px)`;el.style.transform=`scale(${1-.1*p})`;},
 selbox(el,t){const a=+el.dataset.t0,b=+el.dataset.t1;el.style.opacity=clamp((t-a)/.3)*(1-clamp((t-b)/.3));},
 slot(el,t){const a=+el.dataset.t0,b=+el.dataset.t1;const p=.5+.5*Math.sin((t-a)*6);const on=t>=a&&t<b;
   el.style.boxShadow=on?`0 0 ${10+16*p}px rgba(195,77,214,${.3+.4*p})`:'none';
   const f=inout(prog(t,b,.4));el.style.background=f>0?`linear-gradient(180deg,rgba(247,184,200,${f}),rgba(123,79,176,${f}))`:'transparent';el.style.color=f>.5?'#fff':'#C34DD6';},
 shimmer(el,t){el.style.backgroundPosition=`${(-(t*120)%300)}% 0`;},
 reveal(el,t){el.style.opacity=inout(prog(t,+el.dataset.t,.5));},
 waves(el,t){const W=+(el.getAttribute('width')||468);let s='';for(let k=0;k<3;k++){let d='';for(let x=0;x<=W;x+=6){d+=(x?'L':'M')+x+' '+(18+k*26+Math.sin(x*.04+t*2+k)*6).toFixed(1);}s+=`<path d="${d}" fill="none" stroke="rgba(255,230,201,${.6-k*.15})" stroke-width="3"/>`;}el.innerHTML=s;},
 scan(el,t){const t0=+el.dataset.t,h=+(el.dataset.h||286);if(t<t0){el.style.opacity=0;return;}el.style.opacity=clamp((t-t0)/.2)*.95;el.style.top=(((t-t0)/1.1)%1*h)+'px';},
 spin(el,t){el.style.transform=`rotate(${t*400}deg)`;},
 rot(el,t){el.style.transform=`rotate(${t*14}deg)`;},
 bob(el,t){el.style.transform=`translateY(${Math.sin(t*1.6+ +(el.dataset.p||0))*10}px)`;},
 toggle(el,t){const p=inout(prog(t,+el.dataset.t,.35));el.firstElementChild.style.left=(4+40*p)+'px';el.style.background=p>.5?'#C34DD6':'rgba(185,169,198,.3)';el.style.boxShadow=p>.5?`0 0 ${20*p}px rgba(224,123,240,.7)`:'none';},
 check(el,t){const p=out3(prog(t,+el.dataset.t,.35));if(!el._s){el.innerHTML='<svg width="24" height="24" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>';el._s=el.querySelector('path');}
   el._s.style.strokeDashoffset=1-p;el.style.background=p>0?`rgba(195,77,214,${p})`:'transparent';el.style.borderColor=p>0?'#E07BF0':'rgba(185,169,198,.4)';el.style.boxShadow=p>0?`0 0 ${16*p}px rgba(224,123,240,.7)`:'none';el.parentElement.style.opacity=.55+.45*p;},
 sel(el,t){el.style.background=`rgba(195,77,214,${.14*prog(t,+el.dataset.t,.25)})`;},
 playhead(el,t){el.style.left=(clamp((t-+el.dataset.t0)/1.3)*+(el.dataset.w||560))+'px';},
 ball(el,t){const w=+el.dataset.w,h=+el.dataset.h;const p=((t*0.45)%1);el.style.left=(40+p*(w-120))+'px';el.style.top=(h*.62-Math.sin(p*Math.PI)*h*.42)+'px';},
 field(el,t){el.style.transform=`rotateX(58deg) rotateZ(${-10+t*9}deg)`;},
};
window.FX=FX; /* add your own: FX.myEffect=(el,t)=>{...} in the page, before the first seek */

const els=[...document.querySelectorAll('.el')];
const draws=[...document.querySelectorAll('[data-draw]')];draws.forEach(p=>{p.setAttribute('pathLength','1');p.style.strokeDasharray='1';});
const hls=[...document.querySelectorAll('[data-hl]')],gls=[...document.querySelectorAll('[data-gl]')],gps=[...document.querySelectorAll('[data-gp]')];
const glowC=p=>`rgb(${lerp(244,224,p)},${lerp(240,123,p)},${lerp(248,240,p)})`;
function seek(t){
 scenes.forEach((s,i)=>{const nxt=scenes[i+1];const vis=t>=s.s&&(!nxt||t<nxt.s+0.95);s.style.visibility=vis?'visible':'hidden';if(!vis)return;
   if(i>0){const p=inout(prog(t,s.s,0.9));const o=(s.dataset.origin||'').split(',').map(Number);const [ox,oy]=o.length===2?o:V.origin;
     s.style.clipPath=p>=1?'none':`circle(${p*V.revealRadius}px at ${ox}px ${oy}px)`;}
   s.querySelector('.stage').style.transform=`scale(${1+0.025*clamp((t-s.s)/(s.e-s.s+1))})`;});
 els.forEach(el=>{const a=+el.dataset.in,o=el.dataset.out!==undefined?+el.dataset.out:1e9,ty=el.dataset.a||'rise';let op,tr,bl;
   if(ty==='pop'){const p=prog(t,a,.55);op=clamp(p*2.5);tr=`scale(${t<a?.6:lerp(.6,1,back(p))})`;bl=0;}
   else if(ty==='left'){const p=out3(prog(t,a,.8));op=p;tr=`translateX(${(1-p)*-40}px)`;bl=6*(1-p);}
   else if(ty==='fade'){const p=out3(prog(t,a,.8));op=p;tr='';bl=0;}
   else{const p=out3(prog(t,a,.8));op=p;tr=`translateY(${(1-p)*26}px) scale(${.97+.03*p})`;bl=6*(1-p);}
   const q=out3(prog(t,o,.45));if(q>0){op*=1-q;bl+=8*q;tr+=` translateY(${-14*q}px)`;}
   if(el.dataset.float!==undefined&&t>a)tr+=` translateY(${Math.sin((t-a)*1.4+a)*8}px)`;
   el.style.opacity=op;el.style.transform=tr;el.style.filter=bl>.05?`blur(${bl}px)`:'none';});
 document.querySelectorAll('[data-fx]').forEach(el=>FX[el.dataset.fx](el,t));
 draws.forEach(p=>{const [a,d]=p.dataset.draw.split(',').map(Number);p.style.strokeDashoffset=1-inout(prog(t,a,d));});
 hls.forEach(s=>{const p=inout(prog(t,+s.dataset.hl,.4));s.style.backgroundSize=`${p*100}% 100%`;s.style.color=p>=.98?'#fff':'';});
 gls.forEach(s=>{const p=out3(prog(t,+s.dataset.gl,.5));s.style.color=p>0?glowC(p):'';s.style.textShadow=`0 0 ${22*p}px rgba(195,77,214,${.75*p})`;});
 gps.forEach(s=>{const p=out3(prog(t,+s.dataset.gp,.5));Object.assign(s.style,{borderColor:`rgba(224,123,240,${.85*p})`,background:`rgba(224,123,240,${.16*p})`,color:p>0?glowC(p):'',boxShadow:`0 0 ${40*p}px rgba(195,77,214,${.5*p})`});});
 drawHost(t);drawCap(t);
}
/* sound cues for scripts/mix.py: whoosh on every scene reveal, pop on every .el (data-sfx="0" to mute, or a name:
   pop tick key chime whoosh sparkle riser bell), tick on presses, keys while typing, plus VIDEO.extraCues            */
function cues(){const c=[];scenes.forEach((s,i)=>{if(i>0)c.push([s.s,'whoosh']);});
 els.forEach(el=>{const k=el.dataset.sfx;if(k==='0'||el.dataset.in===undefined)return;c.push([+el.dataset.in,k||'pop']);});
 document.querySelectorAll('[data-fx=press]').forEach(el=>el.dataset.t.split(',').forEach(x=>c.push([+x,'tick'])));
 document.querySelectorAll('[data-fx=check],[data-fx=toggle]').forEach(el=>c.push([+el.dataset.t,'tick']));
 document.querySelectorAll('[data-fx=cursor]').forEach(el=>JSON.parse(el.dataset.path).forEach(k=>{if(k[3])c.push([k[0],'tick']);}));
 document.querySelectorAll('[data-fx=type]').forEach(el=>{for(const s of JSON.parse(el.dataset.seq)){const g=[...seg.segment(s[1])].length;const dt=+(el.dataset.dt||0.045);for(let i=0;i<g;i+=2)c.push([s[0]+i*dt,'key']);}});
 (V.extraCues||[]).forEach(x=>c.push(x));
 return c.filter(x=>x[0]>=0&&x[0]<V.end).sort((a,b)=>a[0]-b[0]);}
window.seek=seek;window.cues=cues;window.END=V.end;
const q=new URLSearchParams(location.search).get('t');if(q!==null)document.fonts.ready.then(()=>seek(+q));
})();
