// 29-dic: en Cancún cada clic a WhatsApp se registra en la hoja de Cancún (walog en cfg.js), nunca con el hook de Punta Cana.
const http = require('http'), fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const R = path.resolve(__dirname, '..'), PC = 'a4pf96xny4cxg2m2m6v6s9omc4b42fu6', T = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css' };
(async () => {
  const hook = (fs.readFileSync(R + '/cfg.js', 'utf8').match(/walog:'([^']+)'/) || [])[1], bad = [];
  if (!hook) { console.log('cfg.js sin walog'); process.exit(1); }
  for (const f of ['cfg.js', 'app.js', 'sofia.js']) if (fs.readFileSync(R + '/' + f, 'utf8').includes(PC)) bad.push(f + ' lleva el registro de Punta Cana');
  const s = http.createServer((q, r) => { const f = path.join(R, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': T[path.extname(f)] || 'application/octet-stream' }); r.end(e ? '' : d); }); }).listen(0);
  const B = 'http://localhost:' + s.address().port, b = await chromium.launch();
  for (const u of ['/', '/es/']) {
    const c = await b.newContext({ viewport: { width: 390, height: 844 } }), p = await c.newPage(), got = [];
    await c.route(x => !x.href.startsWith(B), r => { if (r.request().url() === hook) got.push(r.request().postData() || ''); return /hook\.us2\.make\.com/.test(r.request().url()) ? r.fulfill({ status: 200, body: 'Accepted', headers: { 'access-control-allow-origin': '*' } }) : r.abort(); });
    await p.goto(B + u + '?interno=1'); await p.waitForTimeout(800);
    const n = await p.evaluate(() => { const a = document.querySelector('a[href*="wa.me/"]'); if (!a) return 0; a.addEventListener('click', e => e.preventDefault()); a.click(); return 1; });
    await p.waitForTimeout(600);
    if (!n) bad.push(u + ': sin enlace de WhatsApp'); else if (got.length !== 1 || !/pagina=/.test(got[0]) || !/boton=/.test(got[0])) bad.push(u + ': el clic no se registró (' + got.length + ')');
    await c.close();
  }
  await b.close(); s.close();
  console.log(bad.length ? bad.join('\n') : 'OK clics a WhatsApp en la hoja de Cancún'); process.exit(bad.length ? 1 : 0);
})();
