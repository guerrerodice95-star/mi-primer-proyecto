const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
 await p.goto('file://' + process.cwd() + '/thumb_f.html'); await p.waitForTimeout(800); await p.screenshot({ path: process.argv[2] || 'miniatura_mismo_miedo.png' }); await b.close(); })();
