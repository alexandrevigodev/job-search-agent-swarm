// Renders swarm-flow.svg frame by frame (SMIL seeked deterministically).
// usage: node render_frames.js <outDir> [fps=15] [t1 t2 ...]  (explicit times => preview frames)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const out = process.argv[2], fps = +(process.argv[3] || 15), T = 22;
  const only = process.argv.slice(4).map(Number);
  const svg = fs.readFileSync(path.join(__dirname, '..', 'swarm-flow.svg'), 'utf8');
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1200, height: 720 } });
  await pg.setContent(`<html><body style="margin:0;background:#0b1020">${svg}</body></html>`);
  await pg.evaluate(() => document.querySelector('svg').pauseAnimations());
  const times = only.length ? only : Array.from({ length: T * fps }, (_, i) => i / fps);
  fs.mkdirSync(out, { recursive: true });
  for (let n = 0; n < times.length; n++) {
    await pg.evaluate(t => document.querySelector('svg').setCurrentTime(t), times[n]);
    await pg.screenshot({ path: path.join(out, only.length ? `p_${times[n]}.png` : `f${String(n).padStart(4, '0')}.png`) });
  }
  await b.close();
})();
