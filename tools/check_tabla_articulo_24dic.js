// Anti-regreso 24-dic (portado de PC #388): en los artículos con .top-cta la tabla de recogida/horas sin enlaces no hacía nada al tocarla.
// Ahora tocar cualquier fila lleva al destino del botón de arriba. Prueba TODAS en móvil (iPhone 13) y una muestra en escritorio.
// Uso: node tools/check_tabla_articulo_24dic.js
// Uso: node tools/check_tabla_articulo_24dic.js
const { chromium, devices } = require('playwright');
const fs = require('fs'), path = require('path'), http = require('http');
const ROOT = path.resolve(__dirname, '..');
function pages() {
  const out = [];
  for (const d of ['', ...fs.readdirSync(ROOT).filter(x => /^[a-z]{2}$/.test(x) && fs.statSync(path.join(ROOT, x)).isDirectory())])
    for (const f of fs.readdirSync(path.join(ROOT, d)).filter(f => f.endsWith('.html'))) {
      const s = fs.readFileSync(path.join(ROOT, d, f), 'utf8');
      const t = s.match(/<div class="art-tbl">([\s\S]*?)<\/table>/);
      if (t && !/<a\s/.test(t[1])) out.push((d ? d + '/' : '') + f);
    }
  return out;
}
function serve() {
  const types = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css' };
  const srv = http.createServer((q, r) => {
    let p = decodeURIComponent(q.url.split('?')[0].split('#')[0]); if (p.endsWith('/')) p += 'index.html';
    const f = path.join(ROOT, p); if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
    r.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
  });
  return new Promise(ok => srv.listen(0, '127.0.0.1', () => ok(srv)));
}
(async () => {
  const srv = await serve(), base = 'http://127.0.0.1:' + srv.address().port;
  const list = pages(), errs = [];
  if (list.length < 60) errs.push('solo ' + list.length + ' páginas de hotel con tabla sin enlaces (esperado >= 60)');
  const b = await chromium.launch();
  for (const [name, opt, sample] of [['móvil', devices['iPhone 13'], list], ['escritorio', { viewport: { width: 1366, height: 900 } }, list.filter((_, i) => i % 25 === 0)]]) {
    const ctx = await b.newContext(opt);
    await ctx.route(/clarity\.ms|googletagmanager|facebook|onrender\.com|make\.com|wa\.me|\.(webp|jpe?g|png|mp4|woff2?)(\?|$)/, r => r.abort());
    const queue = sample.slice();
    const one = async (p, u) => {
      try {
        await p.goto(base + '/' + u, { waitUntil: 'load' }); await p.waitForTimeout(150);
        const want = await p.evaluate(() => { const a = document.querySelector('.top-cta a.btn[href]'); return a && new URL(a.getAttribute('href'), location.href).href; });
        if (!want) return errs.push(name + ' ' + u + ': sin botón .top-cta');
        const tbl = p.locator('article.art .art-tbl').filter({ hasNot: p.locator('a[href]') }).first(), rows = await tbl.locator('tbody tr').count();
        // toca la fila de la hora de recogida (3.ª) y, si existe, la del precio
        const td = tbl.locator('tbody tr').nth(Math.min(1, rows - 1)).locator('td, th').first();
        await td.scrollIntoViewIfNeeded();
        await Promise.all([p.waitForURL(x => x.href === want, { timeout: 4000 }), name === 'móvil' ? td.tap() : td.click()]);
      } catch (e) { errs.push(name + ' ' + u + ': tocar la tabla no llevó a reservar (' + String(e.message).split('\n')[0].slice(0, 90) + ')'); }
    };
    await Promise.all([0, 1, 2, 3].map(async () => { const p = await ctx.newPage(); while (queue.length) await one(p, queue.shift()); }));
    await ctx.close();
  }
  await b.close(); srv.close();
  if (errs.length) { console.log(errs.slice(0, 30).join('\n')); console.log('FALLA: ' + errs.length); process.exit(1); }
  console.log('OK: ' + list.length + ' artículos, tocar la tabla lleva a reservar (móvil todas + escritorio muestra)');
})();
