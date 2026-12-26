// Check stills: node stills.js <index.html> <outdir> t1 t2 ...   -> outdir/s_<t>.png and outdir/sheet.png (needs ffmpeg)
const { chromium } = require('playwright'); const path = require('path'); const { execFileSync } = require('child_process');
(async () => {
  const [html, out, ...ts] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1080 } }); const errs = [];
  p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto('file://' + path.resolve(html)); await p.evaluate(() => document.fonts.ready);
  await p.setViewportSize(await p.evaluate(() => { const r = document.getElementById('root'); return { width: r.offsetWidth, height: r.offsetHeight }; }));
  for (const t of ts) { await p.evaluate(t => seek(t), +t); await p.screenshot({ path: `${out}/s_${(+t).toFixed(2).padStart(6,'0')}.png` }); }
  await b.close(); if (errs.length) console.log('PAGE ERRORS\n' + errs.join('\n'));
  const cols = Math.min(ts.length, 4);
  execFileSync('ffmpeg', ['-v','error','-y','-pattern_type','glob','-i',`${out}/s_*.png`,'-vf',`scale=400:-2,tile=${cols}x${Math.ceil(ts.length/cols)}:padding=4`,'-frames:v','1',`${out}/sheet.png`]);
  console.log('sheet:', `${out}/sheet.png`);
})();
