const { chromium } = require('/Users/irfanali/Projects/Hackathon/Kitar3D/web/node_modules/playwright');
const fs = require('fs'); const D = JSON.parse(fs.readFileSync(__dirname + '/dur.json')); const W = 1600, H = 900, GAP = 0.9;
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: W, height: H }, recordVideo: { dir: __dirname + '/raw', size: { width: W, height: H } } });
  await ctx.addInitScript(() => { window.addEventListener('DOMContentLoaded', () => { const c = document.createElement('div'); c.id = '__cur';
    c.style.cssText = 'position:fixed;z-index:99999;width:22px;height:22px;margin:-11px 0 0 -11px;border-radius:50%;background:rgba(255,154,77,.9);border:2px solid #fff;box-shadow:0 2px 8px rgba(0,0,0,.5);pointer-events:none;left:-50px;top:-50px;transition:transform .12s';
    document.body.appendChild(c); addEventListener('mousemove', e => { c.style.left = e.clientX + 'px'; c.style.top = e.clientY + 'px'; }, true);
    addEventListener('mousedown', () => { c.style.transform = 'scale(.6)'; }, true); addEventListener('mouseup', () => { c.style.transform = 'scale(1)'; }, true); }); });
  const p = await ctx.newPage(); const t0 = Date.now(); const starts = []; const errs = []; p.on('pageerror', e => errs.push(e.message));
  const sleep = s => p.waitForTimeout(Math.max(0, s * 1000));
  const at = async (i, f) => Math.max(0, 0); let segT = 0;
  const begin = i => { segT = Date.now(); starts[i] = (segT - t0) / 1000; };
  const until = async (i, frac) => { const target = segT + D[i] * frac * 1000; await p.waitForTimeout(Math.max(0, target - Date.now())); };
  const end = async i => { await until(i, 1); await sleep(GAP); };
  const move = async sel => { const el = p.locator(sel).first(); await el.scrollIntoViewIfNeeded(); const bx = await el.boundingBox(); await p.mouse.move(bx.x + bx.width / 2, bx.y + bx.height / 2, { steps: 22 }); return bx; };
  const tap = async sel => { await move(sel); await sleep(0.25); await p.locator(sel).first().click(); };
  const slide = async (from, to) => { for (let v = from; v !== to; v += (to > from ? 5 : -5)) { await p.$eval('#part', (e, val) => { e.value = val; e.dispatchEvent(new Event('input')); }, v); await sleep(0.12); } await p.$eval('#part', (e, val) => { e.value = val; e.dispatchEvent(new Event('input')); }, to); };

  await p.goto('https://kitar-tenaga.nazrijz336.workers.dev/'); await sleep(2.2);
  // 0 Problem
  begin(0); await until(0, 0.12); await move('.ev[data-i="1"]'); await until(0, 0.42); await tap('.ev[data-i="0"]'); await until(0, 0.62); await tap('#srcX'); await sleep(0.4); await tap('.ev[data-i="2"]'); await until(0, 0.86); await tap('#srcX'); await end(0);
  // 1 Johor
  begin(1); await tap('#wGo'); await sleep(0.5); await move('#part'); await slide(10, 60); await sleep(0.3); await slide(60, 10); await until(1, 0.50); await move('#jRM'); await until(1, 0.80); await move('#jLand'); await end(1);
  // 2 Fly in + Measure
  begin(2); await tap('#jBack'); await until(2, 0.62); await move('[data-view="1"] .bars'); await until(2, 0.85); await move('[data-view="1"] .verdict'); await end(2);
  // 3 Pool
  begin(3); await tap('[data-view="1"] [data-go="2"]'); await until(3, 0.20); await tap('.leaflet-marker-icon[title^="Factory"]'); await until(3, 0.40); await tap('.leaflet-marker-icon[title^="Restoran"]'); await until(3, 0.68); await tap('.leaflet-marker-icon[title^="Kopitiam"]'); await sleep(0.7); await tap('.leaflet-marker-icon[title^="40 homes"]'); await sleep(0.6); await move('#cyl'); await end(3);
  // 4 Points, Pay, Start
  begin(4); await tap('[data-view="2"] [data-go="3"]'); await until(4, 0.16); await move('#rows3'); await until(4, 0.36); await tap('[data-view="3"] [data-go="4"]'); await until(4, 0.52); await move('#days'); await until(4, 0.78); await tap('[data-view="4"] [data-go="5"]'); await sleep(0.6); await move('.flow li:nth-child(2)'); await end(4);
  // 5 Daily
  begin(5); await tap('[data-view="5"] [data-go="6"]'); await until(5, 0.25); await move('#dKg'); await until(5, 0.45); await move('#dRM'); await until(5, 0.60); await p.locator('#dSend').scrollIntoViewIfNeeded(); await move('#dSend'); await until(5, 0.82); await p.$eval('aside', a => a.scrollTo({ top: 0, behavior: 'smooth' })); await sleep(0.5); await tap('.seg button[data-role="host"]'); await end(5);
  // 6 Team
  await p.goto('file://' + __dirname + '/card.html'); await p.evaluate(() => show('team')); await sleep(0.7);
  begin(6); await until(6, 0.16); await p.evaluate(() => hi('.c', 0)); await until(6, 0.42); await p.evaluate(() => hi('.c', 1)); await until(6, 0.74); await p.evaluate(() => hi('.c', 2)); await end(6);
  // 7 Why
  await p.evaluate(() => show('why')); await sleep(0.5);
  begin(7); await p.evaluate(() => hi('.l p', 0)); await until(7, 0.26); await p.evaluate(() => hi('.l p', 1)); await until(7, 0.55); await p.evaluate(() => hi('.l p', 2)); await until(7, 0.66); await p.evaluate(() => hi('.l p', 3)); await until(7, 0.83); await p.evaluate(() => show('title')); await until(7, 1); await sleep(3.5);
  const total = (Date.now() - t0) / 1000; const v = await p.video().path(); await ctx.close(); await b.close();
  fs.writeFileSync(__dirname + '/timeline.json', JSON.stringify({ starts, total, video: v, errs }));
  console.log('total', total.toFixed(1), 'starts', starts.map(x => x.toFixed(1)).join(' '), 'errors', errs.join('/') || 0);
})();
