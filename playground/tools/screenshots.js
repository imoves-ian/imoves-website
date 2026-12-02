// Full-page screenshots of Playground pages at desktop (1440px) and phone (390px) width.
// usage: node playground/tools/screenshots.js <siteDir> <outDir> [/page/ ...]
// With no pages named, every built page in <siteDir> is shot. Outside links are blocked and motion is
// reduced, so two runs of the same files give identical pictures. Needs Playwright and Chrome.
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const [site, out, ...named] = process.argv.slice(2);
const SKIP = new Set(['default', 'video', 'files', 'shared', 'assets', 'login']);
const PAGES = named.length ? named : ['/', ...fs.readdirSync(site, {withFileTypes: true})
  .filter(d => d.isDirectory() && !SKIP.has(d.name) && fs.existsSync(path.join(site, d.name, 'index.html')))
  .map(d => '/' + d.name + '/')];
const types = {'.html':'text/html','.css':'text/css','.js':'text/javascript','.png':'image/png','.jpg':'image/jpeg','.webp':'image/webp','.svg':'image/svg+xml','.ttf':'font/ttf','.woff2':'font/woff2','.json':'application/json','.pdf':'application/pdf'};
const srv = http.createServer((q, r) => {
  let p = decodeURIComponent(q.url.split('?')[0]); if (p.endsWith('/')) p += 'index.html';
  const f = path.join(site, p);
  if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, {'content-type': types[path.extname(f)] || 'application/octet-stream'}); fs.createReadStream(f).pipe(r);
}).listen(8765);
(async () => {
  fs.mkdirSync(out, {recursive: true});
  const b = await chromium.launch({executablePath: process.env.CHROME || undefined});
  for (const [w, h, tag] of [[1440, 900, 'd'], [390, 844, 'm']]) {
    const c = await b.newContext({viewport: {width: w, height: h}, reducedMotion: 'reduce'});
    await c.route(/^https?:\/\/(?!localhost)/, r => r.abort());
    const pg = await c.newPage();
    for (const u of PAGES) {
      await pg.goto('http://localhost:8765' + u, {waitUntil: 'load'});
      await pg.evaluate(async () => { await document.fonts.ready; for (const i of document.images) i.loading = 'eager'; window.scrollTo(0, document.body.scrollHeight); await new Promise(r => setTimeout(r, 400)); window.scrollTo(0, 0); });
      await pg.waitForTimeout(500);
      const name = (u === '/' ? 'index' : u.replace(/\//g, '')) + '-' + tag + '.png';
      await pg.screenshot({path: path.join(out, name), fullPage: true, animations: 'disabled'});
    }
    await c.close();
  }
  await b.close(); srv.close();
})();
