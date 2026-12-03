const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage();
 await p.goto('file://' + process.cwd() + '/doc_vip.html'); await p.waitForTimeout(800);
 await p.pdf({ path: process.argv[2], format: 'A4', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } }); await b.close(); })();
