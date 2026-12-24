// 23-dic: quien escribe su dirección (Airbnb) al final y pulsa Pagar con un clic humano de 100 ms no puede perder ese clic.
// Al salir del campo se repetía la búsqueda y el texto movía el botón entre pulsar y soltar. Uso: node tools/check_clic_pagar_direccion_23dic.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const R = path.resolve(__dirname, '..'), H = 'https://excursionscancun.net';
(async () => {
  const b = await chromium.launch(), jobs = [], bad = []; let n = 0;
  for (const dev of ['móvil', 'escritorio']) for (const espera of [200, 1500]) for (const y of [0.2, 0.8]) jobs.push({ dev, espera, y });
  await Promise.all([1, 2, 3, 4].map(async () => {
    let j; while ((j = jobs.shift())) {
      const c = await b.newContext({ viewport: j.dev === 'móvil' ? { width: 390, height: 780 } : { width: 1366, height: 768 }, locale: 'en-US' }); let sent = 0;
      await c.route('**/*', async rt => {
        const u = new URL(rt.request().url());
        if (u.origin === H) { const f = path.join(R, u.pathname.endsWith('/') ? u.pathname + 'index.html' : u.pathname); return fs.existsSync(f) ? rt.fulfill({ path: f }) : rt.fulfill({ status: 404, body: '' }); }
        if (/nominatim/.test(u.host)) { await new Promise(r => setTimeout(r, 60)); return rt.fulfill({ contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: '[]' }).catch(() => {}); }
        if (/make\.com/.test(u.host) && rt.request().method() === 'POST') { if (/pickup_time/.test(rt.request().postData() || '')) sent = 1; return rt.fulfill({ headers: { 'access-control-allow-origin': '*' }, contentType: 'application/json', body: '{"ok":false}' }); }
        return rt.abort();
      });
      const p = await c.newPage(); p.setDefaultTimeout(8000);
      try {
        await p.goto(H + '/index.html');
        let id = '#bk-side'; if (j.dev === 'móvil' || !await p.locator(id).isVisible()) { await p.locator('[data-open="bk-modal"]').filter({ visible: true }).first().evaluate(b => b.click()); /* 24-dic: la barra fija puede estar fuera de pantalla si la portada es más corta ("¿Vas mañana?" oculto un día sin salida); aquí se prueba el clic en Pagar, no abrir la hoja */ id = '#bk-modal form.bk'; }
        const f = p.locator(id); await p.waitForTimeout(300); await f.locator('.dp-qb').filter({ visible: true }).nth(1).click();
        const nx = f.locator('.bk-next'); if (await nx.isVisible()) await nx.click();
        await f.locator('.seg label:has(input[value=nohotel])').click(); await f.locator('[name=email]').fill('info@excursionspuntacana.net');
        await f.locator('[name=near]').click(); await f.locator('[name=near]').pressSequentially('Zona hotelera km 12', { delay: 10 });
        const pay = f.locator('button.pay'); await pay.scrollIntoViewIfNeeded(); await p.waitForTimeout(j.espera); const bb = await pay.boundingBox();
        await p.mouse.move(bb.x + bb.width / 2, bb.y + bb.height * j.y); await p.mouse.down(); await p.waitForTimeout(100); await p.mouse.up(); await p.waitForTimeout(900);
        n++; if (!sent) bad.push(`${j.dev}, ${j.espera} ms, altura ${j.y}: el clic en Pagar se perdió`);
      } catch (e) { bad.push(`${j.dev}: ${String(e).split('\n')[0]}`); }
      await c.close();
    }
  }));
  await b.close();
  if (bad.length || n < 8) { console.log(bad.join('\n') + `\nFALLA (${n} pruebas)`); process.exit(1); }
  console.log(`OK el clic en Pagar llega tras escribir la dirección (${n} pruebas)`);
})();
