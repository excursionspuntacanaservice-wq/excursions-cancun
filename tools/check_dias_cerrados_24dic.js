// Anti-regreso 24-dic: el operador no sale el 25-dic ni el 1-ene (API del operador: todas las salidas CLOSED).
// Con el reloj puesto el 24-dic por la tarde (hora de Cancún) en una página de hotel:
// 1) "¿Vas mañana? Reserva esta noche…" oculto; 2) atajos de fecha sin el 25 y sin la palabra "Tomorrow" en el 26;
// 3) en el calendario el 25 está cerrado y al tocarlo dice que no hay salidas; 4) ?date=2026-12-25 no se pone.
// Con el reloj el 27-dic todo vuelve a lo normal ("Tomorrow · 28").
// Uso: node tools/check_dias_cerrados_24dic.js
const { chromium, devices } = require('playwright');
const fs = require('fs'), path = require('path'), http = require('http');
const ROOT = path.resolve(__dirname, '..');
const PAGE = 'isla-mujeres-catamaran-from-moon-palace-cancun.html';
function serve() {
  const types = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml' };
  const srv = http.createServer((q, r) => {
    let p = decodeURIComponent(q.url.split('?')[0].split('#')[0]); if (p.endsWith('/')) p += 'index.html';
    const f = path.join(ROOT, p); if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
    r.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
  });
  return new Promise(ok => srv.listen(0, '127.0.0.1', () => ok(srv)));
}
(async () => {
  const srv = await serve(), base = 'http://127.0.0.1:' + srv.address().port, errs = [];
  const b = await chromium.launch();
  const open = async (when, q, mob) => {
    const ctx = await b.newContext(mob ? devices['iPhone 13'] : { viewport: { width: 1366, height: 900 } });
    await ctx.route(/clarity\.ms|googletagmanager|facebook|onrender\.com|make\.com|wa\.me|nominatim|\.(webp|jpe?g|png|mp4|woff2?)(\?|$)/, r => r.abort());
    const p = await ctx.newPage();
    await p.clock.setFixedTime(new Date(when));
    await p.goto(base + '/' + PAGE + '?interno=1' + (q || ''), { waitUntil: 'load' });
    await p.waitForTimeout(1200);
    return { p, ctx };
  };
  // A) 24-dic 6 PM Cancún (23:00 UTC)
  {
    const { p, ctx } = await open('2026-12-24T23:00:00Z');
    const dq = await p.$$eval('.dq-hotel .dq-b:not(.dq-o)', els => els.map(e => ({ h: e.getAttribute('href'), t: e.textContent })));
    if (dq.some(x => /2026-12-25/.test(x.h))) errs.push('24-dic: atajo con el 25-dic');
    if (dq.length && (!/2026-12-26/.test(dq[0].h) || /Tomorrow/i.test(dq[0].t))) errs.push('24-dic: primer atajo debería ser el 26 sin "Tomorrow": ' + JSON.stringify(dq[0]));
    const qb = await p.$$eval('.dp-qb', els => els.map(e => e.dataset.d));
    if (qb.includes('2026-12-25')) errs.push('24-dic: atajo del calendario con el 25-dic');
    // calendario: el 25 cerrado y con aviso de festivo
    const btn = p.locator('.fld.dp .dp-btn:visible').first();
    await btn.click({ force: true }); await p.waitForTimeout(300);
    const root = p.locator('.fld.dp', { has: p.locator('.dp-pop:visible') }).first();
    const d25 = root.locator('.dp-d[data-d="2026-12-25"]');
    if (!(await d25.count())) errs.push('24-dic: el 25 no aparece en el calendario');
    else {
      if (!/dp-x/.test(await d25.getAttribute('class'))) errs.push('24-dic: el 25 no está cerrado en el calendario');
      await d25.click({ force: true }); await p.waitForTimeout(200);
      const msg = await root.locator('.dp-xn').textContent().catch(() => '');
      if (!/holiday|festivo/i.test(msg || '')) errs.push('24-dic: tocar el 25 no avisa del festivo: ' + msg);
    }
    const d01 = root.locator('.dp-d[data-d="2027-01-01"]');
    if (await d01.count() && !/dp-x/.test(await d01.getAttribute('class'))) errs.push('el 1-ene no está cerrado');
    await ctx.close();
  }
  // B) llegada con ?date=2026-12-25: no se pone
  {
    const { p, ctx } = await open('2026-12-24T23:00:00Z', '&date=2026-12-25');
    const v = await p.$$eval('form.bk [name=date]', els => els.map(e => e.value));
    if (v.includes('2026-12-25')) errs.push('?date=2026-12-25 quedó puesto');
    await ctx.close();
  }
  // C) móvil: "¿Vas mañana?" oculto el 24-dic y visible el 27-dic; atajos del calendario normales el 27
  for (const [when, want] of [['2026-12-24T23:00:00Z', 0], ['2026-12-27T23:00:00Z', 1]]) {
    const { p, ctx } = await open(when, '', true);
    const n = await p.$$eval('.v2-tom', els => els.filter(e => e.offsetParent !== null).length);
    if (!!n !== !!want) errs.push(when.slice(0, 10) + ' móvil: "¿Vas mañana?" visibles = ' + n + ' (esperado ' + (want ? '>0' : '0') + ')');
    if (want) { const qb = await p.$$eval('.dp-qb', els => els.map(e => e.dataset.d + ' ' + e.textContent));
      if (!qb.some(x => /^2026-12-28 Tomorrow/.test(x))) errs.push('27-dic: falta atajo "Tomorrow" del 28: ' + JSON.stringify(qb.slice(0, 2))); }
    await ctx.close();
  }
  await b.close(); srv.close();
  if (errs.length) { console.error('FALLA días cerrados:\n- ' + errs.join('\n- ')); process.exit(1); }
  console.log('OK días cerrados (25-dic y 1-ene)');
})();
