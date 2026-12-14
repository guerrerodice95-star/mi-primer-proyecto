const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  await p.goto('file://' + __dirname + '/post.html'); await p.waitForSelector('body[data-ready]'); await p.waitForTimeout(400);
  await p.screenshot({ path: __dirname + '/regla_500_dias.png' }); await b.close(); })();
