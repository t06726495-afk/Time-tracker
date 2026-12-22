// usage: node shoot.js char track.json outdir [px] [part/parts]
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const [, , name, track, out, px = '560', part = '0/1'] = process.argv; const [k, m] = part.split('/').map(Number);
  fs.mkdirSync(out, { recursive: true }); const fr = JSON.parse(fs.readFileSync(track)).frames;
  const b = await chromium.launch(); const W = +px, H = Math.round(W * 850 / 830); const pg = await b.newPage({ viewport: { width: W, height: H } });
  await pg.goto('file://' + path.resolve(__dirname, 'page.html'));
  await pg.evaluate(([w, h]) => { const s = document.getElementById('s'); s.style.width = w + 'px'; s.style.height = h + 'px'; return document.fonts.load('80px Anton'); }, [W, H]);
  const a = Math.floor(fr.length * k / m), z = Math.floor(fr.length * (k + 1) / m);
  for (let i = a; i < z; i++) { await pg.evaluate(([n, p]) => { document.getElementById('s').innerHTML = draw(n, p); }, [name, fr[i]]); await pg.screenshot({ path: `${out}/${String(i).padStart(5, '0')}.png`, omitBackground: true }); }
  await b.close();
})();
