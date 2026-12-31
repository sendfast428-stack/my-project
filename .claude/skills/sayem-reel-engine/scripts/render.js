// Frame renderer: node render.js <index.html> <outdir> [workers=4]
// Writes outdir/chunk_N.mp4 (1080x1080 @30, H.264 CRF16), outdir/chunks.txt and outdir/cues.json (sound cues).
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs'), path = require('path');
(async () => {
  const [html, out, Wn] = process.argv.slice(2); const W = +(Wn || 4), FPS = 30;
  const url = 'file://' + path.resolve(html);
  const b = await chromium.launch();
  let vp = { width: 1080, height: 1080 };
  const p0 = await b.newPage({ viewport: vp }); const errs = [];
  p0.on('pageerror', e => errs.push(e.message)); p0.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p0.goto(url); await p0.evaluate(() => document.fonts.ready);
  vp = await p0.evaluate(() => { const r = document.getElementById('root'); return { width: r.offsetWidth, height: r.offsetHeight }; }); // 1:1, 9:16 or 16:9 from #root
  if (errs.length) { console.error('page errors:\n' + errs.join('\n')); process.exit(1); }
  const END = await p0.evaluate(() => window.END);
  fs.writeFileSync(path.join(out, 'cues.json'), JSON.stringify(await p0.evaluate(() => cues())));
  await p0.close();
  const N = Math.round(END * FPS), per = Math.ceil(N / W);
  await Promise.all([...Array(W).keys()].map(async w => {
    const a = w * per, z = Math.min(N, a + per); if (a >= z) return;
    const p = await b.newPage({ viewport: vp }); await p.goto(url); await p.evaluate(() => document.fonts.ready);
    const ff = spawn('ffmpeg', ['-v','error','-y','-f','image2pipe','-framerate',String(FPS),'-i','-','-c:v','libx264','-preset','slow','-crf','16','-pix_fmt','yuv420p','-r',String(FPS), path.join(out, `chunk_${w}.mp4`)], { stdio: ['pipe','inherit','inherit'] });
    for (let f = a; f < z; f++) {
      await p.evaluate(t => seek(t), f / FPS);
      const buf = await p.screenshot({ type: 'png' });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    }
    ff.stdin.end(); await new Promise(r => ff.on('close', r)); await p.close();
  }));
  fs.writeFileSync(path.join(out, 'chunks.txt'), [...Array(W).keys()].filter(w => w * per < N).map(w => `file 'chunk_${w}.mp4'`).join('\n'));
  await b.close(); console.log('rendered', N, 'frames');
})();
