// Guards the approved look and rules of the bin app. No install needed.
//   node lock.js            fails if a locked part has changed
//   node lock.js --accept   records the current version, only after the team has approved it
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const app = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
const file = path.join(__dirname, 'locked.json');

const between = (from, to) => {
  const i = app.indexOf(from), j = app.indexOf(to, i + from.length);
  if (i < 0 || j < 0) { console.error(`LOCK FAILED\nCannot find the part that starts with "${from}"`); process.exit(1); }
  return app.slice(i, j);
};
const parts = {
  'texture: waste, bubbles, sparks, flame': between('<script id="fs"', '</script>'),
  'levels, points and movement': between('const HOLD', '// Sound is made in code'),
  'sound': between('function sound()', 'const q = new URLSearchParams'),
  'screen styles': between('<style>', '</style>'),
};
const now = Object.fromEntries(Object.entries(parts).map(([k, v]) => [k, crypto.createHash('sha256').update(v).digest('hex')]));

if (process.argv.includes('--accept')) {
  fs.writeFileSync(file, JSON.stringify(now, null, 2) + '\n');
  console.log('Locked the current version');
} else {
  const saved = JSON.parse(fs.readFileSync(file, 'utf8'));
  const changed = Object.keys(now).filter(k => now[k] !== saved[k]);
  console.log(changed.length ? 'LOCK FAILED\nChanged without approval: ' + changed.join('; ') : 'Design lock holds');
  process.exit(changed.length ? 1 : 0);
}
