// 28-dic: hoteles que el operador recoge pero sin hora en data/pickups.json, y direcciones escritas a mano. Se venden igual, pero:
// 1) la reserva dice "hora por confirmar, te la enviamos por correo y WhatsApp el día antes"; 2) el hotel sale limpio (sin la dirección de Maps
// con guiones) y sin hora inventada; 3) los hoteles con hora siguen igual. Nada llega a Make ni a Stripe. Uso: node tools/check_hora_por_confirmar_28dic.js
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const R = path.resolve(__dirname, '..'), H = 'https://excursionscancun.net', bad = [];
const src = fs.readFileSync(R + '/app.js', 'utf8'), arr = re => JSON.parse(src.match(re)[1]);
const NT = arr(/var HOTELS_NT = (\[\[.*?\]\]);/), PK = arr(/PK\.im = (\[\[.*?\]\]);/), LISTA = arr(/var HOTELS = (\[\[.*?\]\]);/);
const n = s => ' ' + s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, ' ').trim() + ' ', nt = s => NT.some(r => n(s).includes(' ' + r[2] + ' '));
// a) cada hotel sin hora está en la lista (los que no son hoteles se nombran aquí; Sensira ya sale con hora con su nombre)
const NO = /directo|custom_|oficinas|meeting point|oxxo|super aki|^sensira|^margarita ville|^residence inn marriot pdc/i; // 31-dic: ese está como "Residence Inn Marriott Playa del Carmen"; el de Cancún sí tiene hora
for (const r of JSON.parse(fs.readFileSync(R + '/data/pickups.json', 'utf8'))) if (!Object.keys(r.times || {}).length && !NO.test(r.name) && !nt(r.name)) bad.push('sin hora y fuera de HOTELS_NT: ' + r.name);
// b) ninguna clave le quita la hora a un hotel que sí la tiene
for (const r of [...PK, ...LISTA]) if (nt(r[0])) bad.push('HOTELS_NT tapa un hotel con hora: ' + r[0]);
for (const r of NT) if (!nt(r[0])) bad.push('nombre y clave no coinciden: ' + r[0]);
const DICE = { 'index.html': /to be confirmed: we send it by email and WhatsApp the day before/, 'es/index.html': /por confirmar: te la enviamos por correo y WhatsApp el día antes/, 'fr/index.html': /à confirmer : nous vous l’envoyons par e-mail et WhatsApp la veille/, 'de/index.html': /am Vortag per E-Mail und WhatsApp/, 'pt/index.html': /por e-mail e WhatsApp no dia anterior/, 'it/index.html': /via e-mail e WhatsApp il giorno prima/, 'pl/index.html': /e-mailem i przez WhatsApp dzień wcześniej/ };
const SAL = ' · Salida 8:30 AM · Punta Norte';
const CASOS = [ // página, modo, lo que escribe, lo que se manda, ¿hora?
  ...Object.keys(DICE).map(p => [p, 'hotel', 'Secrets Mirabel Cancun Resort', 'Secrets Mirabel Cancun Resort' + SAL, false]),
  ['index.html', 'hotel', 'Secrets-Mirabel-Cancun,Blvd.-Kukulcan-Km-19.5,Zona-Hotelera,Cancun,Room-912', 'Secrets Mirabel Cancun, Room 912' + SAL, false],
  ['index.html', 'hotel', 'Devossion by Live Aqua Playa del Carmen', 'Devossion by Live Aqua Playa del Carmen' + SAL, false],
  ['index.html', 'hotel', 'Casa Luna, Calle 10 Norte 123, Playa del Carmen', 'Casa Luna, Calle 10 Norte 123, Playa del Carmen' + SAL, false],
  ['es/index.html', 'hotel', 'Riu Cancun, Blvd. Kukulcan Km 8.5, Cancún', 'Riu Cancun' + SAL, true],
  ['es/index.html', 'hotel', 'Riu Cancun', 'Riu Cancun' + SAL, true],
  // Secrets Mirabel: el operador solo dio la salida de 10:00 (8:30 AM); al elegirla sale la hora, también con la dirección pegada
  ['index.html', 'hotel', 'Secrets-Mirabel-Cancun,Blvd.-Kukulcan-Km-19.5,Cancun,Room-12', 'Secrets Mirabel Cancun, Room 12 · Salida 10:00 AM · Las Perlas', '8:30 AM', 1],
  ['es/index.html', 'hotel', 'Secrets Mirabel Cancun Resort', 'Secrets Mirabel Cancun Resort · Salida 11:30 AM · Punta Norte', false, 2],
  // hora recibida del operador el 28-dic: 8:30 → 7:55 AM
  ...['Riu Caribe', 'Casa Maya Cancún', 'Dos Playas', 'Sunset Marina'].map(h => ['index.html', 'hotel', h, h + SAL, '7:55 AM']),
  ['index.html', 'near', 'Calle-10-Norte-123,Playa-del-Carmen', 'REVISAR · Address: Calle 10 Norte 123, Playa del Carmen (no ubicada)' + SAL, false],
  ['es/index.html', 'near', 'Calle 10 Norte 123', 'REVISAR · Dirección: Calle 10 Norte 123 (no ubicada)' + SAL, false],
];
(async () => {
  const b = await chromium.launch(), jobs = CASOS.slice(); let ok = 0;
  await Promise.all([1, 2, 3, 4].map(async () => {
    let j; while ((j = jobs.shift())) {
      const [pg, modo, txt, espera, hora, salida] = j, c = await b.newContext({ viewport: { width: 390, height: 780 }, locale: 'en-US' }); let env = null;
      await c.route('**/*', rt => {
        const u = new URL(rt.request().url()), h = { 'access-control-allow-origin': '*' };
        if (u.origin === H) { const f = path.join(R, u.pathname); return fs.existsSync(f) ? rt.fulfill({ path: f }) : rt.fulfill({ status: 404, body: '' }); }
        if (/nominatim/.test(u.host)) return rt.fulfill({ contentType: 'application/json', headers: h, body: '[]' });
        if (/make\.com/.test(u.host) && rt.request().method() === 'POST') { const q = new URLSearchParams(rt.request().postData() || ''); if (q.has('pickup_time') && q.has('adults')) env = q; return rt.fulfill({ headers: h, contentType: 'application/json', body: '{"ok":false}' }); }
        return rt.abort();
      });
      const p = await c.newPage(); p.setDefaultTimeout(8000);
      try {
        await p.goto(H + '/' + pg); await p.waitForTimeout(300);
        await p.locator('[data-open="bk-modal"]').first().evaluate(e => e.click());
        const f = p.locator('#bk-modal form.bk'); await f.locator('.dp-qb').filter({ visible: true }).nth(1).click();
        const nx = f.locator('.bk-next'); if (await nx.isVisible()) await nx.click();
        if (salida) await f.locator('.pk-shift input').nth(salida).evaluate(e => e.click());
        if (modo === 'near') await f.locator('.seg label:has(input[value=nohotel])').click();
        await f.locator('[name=email]').fill('prueba@example.com');
        const i = f.locator(`[name=${modo}]`); await i.fill(txt); await i.blur(); await p.waitForTimeout(1200);
        const dice = await f.locator('.pk-time').filter({ visible: true }).allTextContents(), t = dice.join(' ');
        if (hora ? !/✓.*\d:\d\d AM/.test(t) : (modo === 'hotel' ? !DICE[pg].test(t) : !/(email and WhatsApp the day before|correo y WhatsApp el día antes)/.test(t))) bad.push(`${pg} "${txt}": en pantalla dice "${t}"`);
        await f.locator('button.pay').evaluate(e => e.click()); await p.waitForTimeout(500);
        if (!env) bad.push(`${pg} "${txt}": no se pudo pagar`);
        else { if (env.get('hotel') !== espera) bad.push(`${pg} "${txt}": manda "${env.get('hotel')}"`); const pt = env.get('pickup_time'); if (hora === true ? !pt : pt !== (hora || '')) bad.push(`${pg} "${txt}": hora "${env.get('pickup_time')}"`); }
        ok++;
      } catch (e) { bad.push(`${pg} "${txt}": ${String(e).split('\n')[0]}`); }
      await c.close();
    }
  }));
  await b.close();
  if (bad.length || ok < CASOS.length) { console.log(bad.join('\n') + '\nFALLA'); process.exit(1); }
  console.log(`OK hotel sin hora y dirección a mano: se vende y se dice "por confirmar" (${ok} casos, ${NT.length} hoteles)`);
})();
