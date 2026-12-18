// uso: node grabar.js test t1 t2 ... | node grabar.js all  → anim.mp4 (1080x1320, 30 fps, 45 s)
const { chromium } = require('playwright'); const fs = require('fs'), { spawn } = require('child_process');
const DUR = 45.0, FPS = 30, mode = process.argv[2];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1320 } });
  await p.goto('file://' + __dirname + '/anim.html'); await p.waitForSelector('body[data-ready]');
  await p.evaluate(async () => { for (const w of [500, 600, 700, 800, 900]) await document.fonts.load(`${w} 40px Inter`); });
  const grab = async (t) => { await p.evaluate((t) => window.draw(t), t); return Buffer.from((await p.evaluate(() => document.getElementById('c').toDataURL('image/jpeg', 0.95))).split(',')[1], 'base64'); };
  if (mode === 'test') { for (const t of process.argv.slice(3)) fs.writeFileSync(`${__dirname}/t_${t}.jpg`, await grab(+t)); }
  else {
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', '-pix_fmt', 'yuv420p', __dirname + '/anim.mp4'], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let i = 0; i < Math.round(DUR * FPS); i++) { const buf = await grab(i / FPS); if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once('drain', r)); }
    ff.stdin.end(); await new Promise((r) => ff.on('close', r));
  }
  await b.close();
})();
