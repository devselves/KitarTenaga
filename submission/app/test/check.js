// Browser test for the bin app. Usage: PLAYWRIGHT=/path/to/node_modules/playwright node check.js
const path = require('path');
const { pathToFileURL } = require('url');
const { chromium } = require(process.env.PLAYWRIGHT || 'playwright');
const url = pathToFileURL(path.join(__dirname, '..', 'index.html')).href;

const fails = [];
const same = (what, got, want) => { if (got !== want) fails.push(`${what}: got "${got}", want "${want}"`); };

(async () => {
  const browser = await chromium.launch();
  const open = async (name, query = '', options = {}) => {
    const page = await (await browser.newContext({ viewport: { width: 390, height: 844 }, ...options })).newPage();
    page.on('pageerror', e => fails.push(`${name}: ${e.message}`));
    page.on('console', m => { if (m.type() === 'error') fails.push(`${name}: ${m.text()}`); });
    await page.goto(url + query);
    await page.waitForTimeout(400);
    return page;
  };
  const text = (page, id) => page.textContent('#' + id);
  const visibility = (page, id) => page.$eval('#' + id, e => e.style.visibility);
  const finished = page => page.waitForFunction(() => getComputedStyle(document.getElementById('again')).pointerEvents === 'auto', null, { timeout: 20000 }).then(() => page.waitForTimeout(300));
  const slide = async page => {
    const box = await (await page.$('#thumb')).boundingBox(), x = box.x + 28, y = box.y + 28;
    await page.mouse.move(x, y); await page.mouse.down(); await page.mouse.move(x + 280, y, { steps: 6 }); await page.mouse.up();
  };

  const level = (key, name, points) => async () => {
    const page = await open(name);
    same('empty bin hides the slider', await visibility(page, 'slide'), 'hidden');
    await page.keyboard.press(key);
    await page.waitForTimeout(2600);
    same(name + ' level', await text(page, 'level'), name);
    await slide(page); await finished(page);
    same(name + ' points', await text(page, 'points'), points);
    same(name + ' heading hidden at the flame', await visibility(page, 'today'), 'hidden');
    await page.click('#again'); await page.waitForTimeout(400);
    same(name + ' reset', await text(page, 'level'), 'Empty');
  };
  const sensor = async () => {
    const page = await open('sensor');
    const names = await page.evaluate(() => [90, 60, 28, 12, 0, 60, 88].map(cm => { bin.read(bin.percent(cm, 90, 10)); return LEVELS[level].name.split(',')[0]; }).join(' '));
    same('lid sensor', names, 'Empty Half Half Full Overfilled Half Empty');
  };
  const auto = async () => { const page = await open('auto', '?auto'); await finished(page); same('automatic play', await text(page, 'points'), '+38'); };
  const calm = async () => {
    const page = await open('reduced motion', '', { reducedMotion: 'reduce' });
    await page.keyboard.press('2'); await page.waitForTimeout(700);
    await page.focus('#thumb'); await page.keyboard.press('Enter'); await page.waitForTimeout(400);
    same('keyboard with reduced motion', await text(page, 'points'), '+38');
  };

  const jobs = [level('1', 'Half', '+19'), level('2', 'Full', '+38'), level('3', 'Overfilled, swap the bin', '+44'), sensor, auto, calm];
  for (let i = 0; i < jobs.length; i += 3) await Promise.all(jobs.slice(i, i + 3).map(job => job().catch(e => fails.push(e.message.split('\n')[0]))));
  await browser.close();
  console.log(fails.length ? 'FAILED\n' + fails.join('\n') : 'All checks passed');
  process.exit(fails.length ? 1 : 0);
})();
