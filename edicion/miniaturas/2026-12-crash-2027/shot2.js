const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  for (const v of ['A', 'B']) { const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
    await p.goto('file://' + __dirname + '/thumb2.html?v=' + v); await p.waitForSelector('body[data-ready]'); await p.waitForTimeout(500);
    await p.screenshot({ path: __dirname + '/miniatura_2027_miedo_' + v + '.png' }); await p.close(); }
  await b.close(); })();
