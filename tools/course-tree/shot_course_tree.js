// 截圖課程樹：檢查文字超出、彼此重疊、標籤是否壓進樹冠，並回報葉片與花數
const { chromium } = require('playwright');
(async () => {
  const dir = process.argv[2];
  const b = await chromium.launch();
  for (const key of ['zh', 'en']) {
    const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
    await p.goto(`http://localhost:8771/course_tree_${key}${process.argv[3]||''}.html`, { waitUntil: 'networkidle' });
    await p.waitForFunction(() => window.__done === true);
    await p.waitForTimeout(200);
    const r = await p.evaluate(() => {
      const els = [...document.querySelectorAll('.lb, .dest, .title, .sub, .pill, .uni, .locked, .tag, .tag2, .cols, .foot')];
      const bs = els.map(e => { const b = e.getBoundingClientRect(); return { t: (e.innerText || '').slice(0, 10).replace(/\n/g, ' '), x1: b.left, y1: b.top, x2: b.right, y2: b.bottom }; });
      const out = bs.filter(b => b.x1 < 40 || b.x2 > 1040 || b.y2 > 1340).map(b => b.t);
      const ov = [];
      for (let i = 0; i < bs.length; i++) for (let j = i + 1; j < bs.length; j++) {
        const a = bs[i], c = bs[j];
        if (a.x1 < c.x2 - 1 && c.x1 < a.x2 - 1 && a.y1 < c.y2 - 1 && c.y1 < a.y2 - 1) ov.push(a.t + ' × ' + c.t);
      }
      // 標籤方框與樹冠（含參差邊緣 20px）是否重疊
      const crownHits = [];
      for (const e of document.querySelectorAll('.lb[data-k]')) {
        const b = e.getBoundingClientRect();
        for (const [cx, cy, cr] of window.CROWN_DEF) {
          const dx = Math.max(b.left - cx, 0, cx - b.right), dy = Math.max(b.top - cy, 0, cy - b.bottom);
          if (Math.hypot(dx, dy) < cr + 20) { crownHits.push(e.dataset.k + ':' + Math.round(cr + 20 - Math.hypot(dx, dy))); break; }
        }
      }
      return { leaves: window.__leaves, flowers: window.__flowers, out, ov, crownHits };
    });
    console.log(key, JSON.stringify(r));
    await p.screenshot({ path: `${dir}/course-tree-${key}${process.argv[3]||''}.png` });
    await p.close();
  }
  await b.close();
})();
