// uso: node grabar.js <carpeta grafica> <test|all> [fotogramas...]  -> chart.mp4 (para el reel) y app_full.mp4
const { chromium } = require('playwright');
const fs = require('fs'), { spawn } = require('child_process');
const dir = process.argv[2], mode = process.argv[3];
const D = JSON.parse(fs.readFileSync(dir + '/data.json'));
const NH = D.H.length, FPS = 30, TOTAL = 1201, PAUSE = 22;
// ---- timeline ----
const stopsT = D.stops.map((i) => i + 1);
const SP = [12, 12, 12, 15, 15, 15, 13, 13, 18, 18, 18, 14, 14, 14, 16, 16, 13, 13, 12];
const START_HOLD = 23, ZOOM = 109;
const END_HOLD = 48, motionTotal = TOTAL - START_HOLD - stopsT.length * PAUSE - ZOOM - END_HOLD;
let prevT = NH; const segDays = stopsT.map((t) => { const d = t - prevT; prevT = t; return d; });
const w = segDays.map((d) => Math.pow(d, 0.8)), ws = w.reduce((a, b) => a + b, 0);
let segF = w.map((x) => Math.max(6, Math.round(x / ws * motionTotal)));
let diff = motionTotal - segF.reduce((a, b) => a + b, 0); segF[segF.length - 1] += diff;
const states = [];
const clockOf = (T) => { const f = T - (Math.ceil(T) - 1); const m = Math.min(1439, Math.floor(f * 1440)); return `${Math.floor(m / 60)}:${String(m % 60).padStart(2, '0')}`; };
let T = NH, s = SP[0];
for (let i = 0; i < START_HOLD; i++) states.push({ T, s });
stopsT.forEach((t1, j) => {
  const t0 = T, n = segF[j];
  for (let i = 1; i <= n; i++) states.push({ T: t0 + (t1 - t0) * i / n, s: SP[j] });
  T = t1;
  for (let i = 0; i < PAUSE; i++) states.push({ T, s: i < PAUSE / 2 ? SP[j] : (SP[j + 1] || SP[j]) });
});
const s0 = states[states.length - 1].s, sFull = (1458 - 30) / (T - 1);
for (let i = 1; i <= ZOOM; i++) { const u = i / ZOOM, e = u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2; states.push({ T, s: Math.exp(Math.log(s0) + (Math.log(sFull) - Math.log(s0)) * e) }); }
while (states.length < TOTAL) states.push({ T, s: sFull });
states.length = TOTAL;
states.forEach((st, i) => { st.clock = clockOf(st.T); st.buy = 50 + 3.2 * Math.sin(st.T * 0.9) + 1.7 * Math.sin(st.T * 2.3 + 1); });
fs.writeFileSync(dir + '/estados.json', JSON.stringify(states.map((x, i) => [i, +x.T.toFixed(3), +x.s.toFixed(2)])));
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1768, height: 3840 } });
  await p.goto('file://' + dir + '/app.html');
  await p.evaluate(async () => { await document.fonts.load('700 50px Inter'); await document.fonts.load('400 50px Inter'); await document.fonts.load('600 50px Inter'); await document.fonts.load('800 50px Inter'); await document.fonts.load('500 50px Inter'); });
  await p.evaluate((d) => window.init(d), D);
  const grab = async (i) => { await p.evaluate((st) => window.draw(st), states[i]); return Buffer.from((await p.evaluate(() => document.getElementById('c').toDataURL('image/jpeg', 0.95))).split(',')[1], 'base64'); };
  if (mode === 'test') {
    for (const fr of process.argv.slice(4)) fs.writeFileSync(`${dir}/t_${fr}.jpg`, await grab(+fr));
  } else {
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-',
      '-filter_complex', '[0]split[a][b];[a]crop=1768:2640:0:280,scale=-2:1250:flags=lanczos,pad=1080:1320:(1080-iw)/2:70:white,format=yuv420p[c];[b]scale=884:1920:flags=lanczos,format=yuv420p[f]',
      '-map', '[c]', '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', dir + '/chart.mp4',
      '-map', '[f]', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', dir + '/app_full.mp4'], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let i = 0; i < TOTAL; i++) { const buf = await grab(i); if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once('drain', r)); if (i % 100 === 0) console.log('frame', i); }
    ff.stdin.end(); await new Promise((r) => ff.on('close', r));
  }
  await b.close();
})();
