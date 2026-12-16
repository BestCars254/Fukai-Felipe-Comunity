// node render.js overwork-check.html ../UNIAO-overwork-check.pdf  -> PDF + boxes.json (field positions)
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const [src, out] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + path.resolve(src), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const info = await p.evaluate(() => [...document.querySelectorAll('.page')].map((pg, i) => {
    const pr = pg.getBoundingClientRect();
    const f = pg.querySelector('.footer').getBoundingClientRect().top;
    const kids = [...pg.querySelectorAll('*')].filter(e => !e.closest('.footer') && !e.classList.contains('disc'));
    const bottom = Math.max(...kids.map(e => e.getBoundingClientRect().bottom));
    const boxes = [...pg.querySelectorAll('[data-id]')].map(e => { const r = e.getBoundingClientRect();
      return { id: e.dataset.id, x: r.left - pr.left, y: r.top - pr.top, w: r.width, h: r.height }; });
    return { page: i, free: Math.round(f - bottom), boxes };
  }));
  info.forEach(x => console.log(`p${x.page + 1}: ${x.free}px free above footer, ${x.boxes.length} fields`));
  fs.writeFileSync(path.join(path.dirname(path.resolve(src)), 'boxes.json'), JSON.stringify(info));
  await p.pdf({ path: out, preferCSSPageSize: true, printBackground: true }); await b.close();
})();
