/* Video de portada (igual que Saona): carga el clip según pantalla; respeta ahorro de datos y movimiento reducido. */
(function () {
  try {
    var c = navigator.connection; if ((c && c.saveData) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    var v = document.querySelector(matchMedia('(max-width:760px)').matches ? '.hv-m' : '.hv-d'); if (!v) return;
    v.src = v.dataset.src; v.addEventListener('playing', function () { v.classList.add('on'); }, { once: true });
    var p = v.play(); if (p && p.catch) p.catch(function () {});
  } catch (e) {}
})();
/* Reserva Cancún: total en vivo + envío al checkout (Make → Stripe) cuando EIM_CFG.checkout esté configurado. */
(function () {
  'use strict';
  var f = document.getElementById('reservar');
  if (!f) return;
  var A = parseFloat(f.dataset.adult), C = parseFloat(f.dataset.child);
  var tot = f.querySelector('[data-total]'), msg = f.querySelector('.msg'), d = f.elements.date;
  var t = new Date(); t.setDate(t.getDate() + 1);
  d.min = t.toISOString().slice(0, 10);
  function n(x, lo) { var v = parseInt(f.elements[x].value, 10); return isNaN(v) || v < lo ? lo : v; }
  function calc() { var v = n('adults', 1) * A + n('children', 0) * C; tot.textContent = '$' + (v % 1 ? v.toFixed(2) : v); return v; }
  f.addEventListener('input', calc); calc();
  function show(s) { msg.textContent = s; msg.hidden = false; }
  f.addEventListener('submit', function (ev) {
    ev.preventDefault();
    if (f.elements.website.value) return;
    var ok = d.value && f.elements.departure.value && f.elements.hotel.value.trim() && /.+@.+\..+/.test(f.elements.email.value);
    if (!ok) { show(msg.dataset.err); return; }
    var cfg = window.EIM_CFG || {};
    if (!cfg.checkout) { show(msg.dataset.soon); return; }
    var body = new URLSearchParams({
      tour: f.dataset.tour, lang: f.dataset.lang, date: d.value, departure: f.elements.departure.value,
      adults: n('adults', 1), children: n('children', 0), infants: n('infants', 0),
      hotel: f.elements.hotel.value.trim(), email: f.elements.email.value.trim(), total: calc()
    });
    var b = f.querySelector('button[type=submit]'); b.disabled = true;
    fetch(cfg.checkout, { method: 'POST', body: body, credentials: 'omit' })
      .then(function (r) { return r.text(); })
      .then(function (u) { u = (u || '').trim(); if (/^https:\/\/(checkout|buy)\.stripe\.com\//.test(u)) location.href = u; else throw 0; })
      .catch(function () { b.disabled = false; show(msg.dataset.soon); });
  });
})();
