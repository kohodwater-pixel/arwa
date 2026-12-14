// Layout check: content overflow, text below 9.5pt, elements outside the page.
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + path.resolve(process.argv[2]), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(() => {
    const out = [];
    document.querySelectorAll('.page').forEach((pg) => {
      const n = pg.dataset.page; const pr = pg.getBoundingClientRect();
      const c = pg.querySelector('.content');
      if (c && c.scrollHeight > c.clientHeight + 1) out.push(`p${n}: content overflow ${c.scrollHeight - c.clientHeight}px`);
      if (c) { // lowest descendant bottom vs content bottom
        const cb = c.getBoundingClientRect().bottom; let mx = 0;
        c.querySelectorAll('*').forEach(el => { const b = el.getBoundingClientRect().bottom; if (b > mx) mx = b; });
        out.push(`p${n}: free space below content ${(cb - mx) * 0.75 | 0}pt`);
      }
      pg.querySelectorAll('*').forEach(el => {
        const t = [...el.childNodes].some(x => x.nodeType === 3 && x.textContent.trim());
        if (!t) return;
        const fs = parseFloat(getComputedStyle(el).fontSize) * 0.75;
        if (fs < 9.5) out.push(`p${n}: small text ${fs.toFixed(1)}pt "${el.textContent.trim().slice(0, 30)}"`);
        const er = el.getBoundingClientRect();
        if (er.right > pr.right + 1 || er.left < pr.left - 1) out.push(`p${n}: outside page "${el.textContent.trim().slice(0, 30)}"`);
      });
    });
    return out;
  });
  console.log(r.join('\n')); await b.close();
})();
