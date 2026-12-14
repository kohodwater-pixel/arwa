// Measure SVG text widths; any line wider than its source line is reduced to fit (never enlarged).
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + process.argv[2], { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(() => [...document.querySelectorAll('svg text')].map(t => ({
    k: t.dataset.k, maxw: +t.dataset.maxw, size: +t.dataset.size, cur: +t.getAttribute('font-size'), w: t.getComputedTextLength() })));
  const fit = {}; let n = 0;
  for (const t of r) {
    const natural = t.w * t.size / t.cur;               // width at the source size
    if (t.maxw > 0 && natural > t.maxw) { fit[t.k] = { size: +(t.size * t.maxw / natural).toFixed(2) }; n++; }
  }
  fs.writeFileSync(process.argv[3], JSON.stringify(fit, null, 1));
  const worst = Object.entries(fit).map(([k, v]) => [k, v.size, r.find(x => x.k === k).size]).sort((a, b) => a[1] / a[2] - b[1] / b[2]).slice(0, 12);
  console.log('texts', r.length, 'reduced', n); console.log(worst.map(w => `${w[0]} ${w[2]}->${w[1]}`).join('\n'));
  await b.close();
})();
