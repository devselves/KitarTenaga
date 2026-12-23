// Usage: node capture.js <list.json> <outdir>
// Opens each source in a fresh headless Chromium, removes overlays, screenshots the top of the page,
// finds the paragraph that contains the needle text, highlights the sentence, screenshots it,
// and records the exact sentence, title and date taken from the page.
const { chromium } = require('/Users/irfanali/Projects/Hackathon/Kitar3D/web/node_modules/playwright');
const fs = require('fs');
const [listPath, out] = process.argv.slice(2);
const list = JSON.parse(fs.readFileSync(listPath, 'utf8'));
fs.mkdirSync(out, { recursive: true });

const clean = () => {
  for (const el of document.querySelectorAll('iframe, [id*="google_ads"], [class*="advert"], [class*="Advert"], ins.adsbygoogle')) el.remove();
  for (const el of [...document.querySelectorAll('body *')]) {
    const cs = getComputedStyle(el);
    if ((cs.position === 'fixed' || cs.position === 'sticky') && !el.closest('table')) el.remove();
  }
  document.documentElement.style.overflow = 'auto';
  document.body.style.overflow = 'auto';
};

const findAndMark = ({ sets, scope }) => {
  const root = scope ? document.querySelector(scope) : document;
  if (!root) return null;
  const cands = [...root.querySelectorAll('p, li, tr, td, blockquote, h1, h2, h3, div, span, section')]
    .filter((el) => el.offsetParent !== null && (el.innerText || '').trim().length > 0 && !el.closest('h1, header, nav, title'));
  for (const needles of sets) {
    let best = null;
    for (const el of cands) {
      const t = el.innerText || '';
      if (needles.every((n) => t.includes(n)) && (!best || t.length < best.innerText.length)) best = el;
    }
    if (!best) continue;
    const text = best.innerText.trim();
    const raw = text.split(/(?<=[.!?])\s+(?=[A-Z"“(])/), sentences = [];
    for (const piece of raw) {
      const prev = sentences[sentences.length - 1];
      if (prev && /(\b[A-Z]\.){1,3}$|\b(Dr|Mr|Mrs|Ms|Datuk|Sdn|Bhd|No|St|vs|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)\.$/.test(prev)) sentences[sentences.length - 1] = prev + ' ' + piece;
      else sentences.push(piece);
    }
    const sentence = (sentences.find((s) => needles.every((n) => s.includes(n))) || text).trim();
    if (best.tagName === 'TR') {
      for (const c of best.children) c.style.background = '#ffe14d';
      best.style.background = '#ffe14d';
      best.scrollIntoView({ block: 'center' });
      return { needles, sentence: text.replace(/\t+/g, ' | '), paragraph: text, marked: true };
    }
    const walker = document.createTreeWalker(best, NodeFilter.SHOW_TEXT);
    const nodes = []; let full = '';
    while (walker.nextNode()) { const n = walker.currentNode; nodes.push({ n, start: full.length }); full += n.nodeValue; }
    const esc = sentence.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/\s+/g, '\\s+');
    const m = new RegExp(esc).exec(full);
    let marked = false;
    if (m) {
      const a = m.index, b = a + m[0].length;
      for (const { n, start } of nodes) {
        const end = start + n.nodeValue.length;
        if (end <= a || start >= b) continue;
        const r = document.createRange();
        r.setStart(n, Math.max(a, start) - start); r.setEnd(n, Math.min(b, end) - start);
        const mk = document.createElement('mark'); mk.style.cssText = 'background:#ffe14d;color:inherit;padding:0';
        r.surroundContents(mk);
      }
      marked = true;
    } else {
      best.style.background = '#ffe14d';
    }
    best.scrollIntoView({ block: 'center' });
    return { needles, sentence, paragraph: text.slice(0, 1500), marked };
  }
  return null;
};

const meta = () => {
  const pick = (sel, attr) => { const el = document.querySelector(sel); return el ? (attr ? el.getAttribute(attr) : el.innerText) : null; };
  return {
    title: document.title,
    h1: (pick('h1') || '').trim() || null,
    date: pick('meta[property="article:published_time"]', 'content') || pick('meta[name="date"]', 'content') ||
      pick('meta[itemprop="datePublished"]', 'content') || pick('time[datetime]', 'datetime') || pick('meta[name="citation_publication_date"]', 'content') || null,
  };
};

(async () => {
  const browser = await chromium.launch();
  const results = [];
  for (const s of list) {
    const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1.5, locale: 'en-MY' });
    const page = await ctx.newPage();
    const r = { id: s.id, sub: s.sub || null, slug: s.slug, url: s.url };
    try {
      const resp = await page.goto(s.url, { waitUntil: 'domcontentloaded', timeout: 90000 });
      r.status = resp ? resp.status() : null;
      await page.waitForTimeout(4000);
      await page.evaluate(clean);
      Object.assign(r, await page.evaluate(meta));
      await page.evaluate(() => window.scrollTo(0, 0));
      await page.waitForTimeout(500);
      if (!s.sub) { r.headline = `${s.id}-${s.slug}.png`; await page.screenshot({ path: `${out}/${r.headline}` }); }
      if (s.prep) await page.evaluate(new Function(s.prep));
      const f = await page.evaluate(findAndMark, { sets: s.needles, scope: s.scope || null });
      if (f) {
        Object.assign(r, f);
        await page.waitForTimeout(1200);
        await page.evaluate(clean);
        await page.evaluate(() => { const m = document.querySelector('mark') || [...document.querySelectorAll('*')].find((e) => e.style && e.style.background === 'rgb(255, 225, 77)'); if (m) m.scrollIntoView({ block: 'center' }); });
        await page.waitForTimeout(600);
        await page.evaluate(() => { const m = document.querySelector('mark'); if (m) m.scrollIntoView({ block: 'center' }); });
        await page.waitForTimeout(300);
        r.content = `${s.id}${s.sub || 'a'}-${s.slug}.png`;
        await page.screenshot({ path: `${out}/${r.content}` });
      } else {
        r.found = false;
      }
    } catch (e) {
      r.error = String(e).slice(0, 300);
    }
    results.push(r);
    console.log(JSON.stringify({ id: r.id, status: r.status, title: r.title, date: r.date, sentence: r.sentence, marked: r.marked, error: r.error }));
    await ctx.close();
  }
  fs.writeFileSync(`${out}/results.json`, JSON.stringify(results, null, 2));
  await browser.close();
})();
