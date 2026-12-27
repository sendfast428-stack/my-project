// node render.js <outdir> <from> <to> | node render.js <outdir> t1,t2,...
const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const[,,o,x,y]=process.argv;
const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log(e.message));await p.goto('file://'+__dirname+'/welcome.html');
await p.evaluate(async()=>{for(const w of[500,800])for(const[f,c]of[['B','ক'],['L','a?']])await document.fonts.load(w+' 50px '+f,c);await Promise.all([...document.images].map(i=>i.decode()));fit()});
const fs=y?[...Array(y-x).keys()].map(i=>i+ +x):x.split(',').map(v=>Math.round(v*30));
for(const i of fs){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:`${o}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:93})}await b.close()})()
