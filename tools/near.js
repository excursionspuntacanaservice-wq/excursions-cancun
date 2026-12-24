    // Cancún (Carlos 28-nov): cliente en Airbnb/casa → buscamos su dirección y el punto del operador más cercano (hotel u Oxxo/plaza) con la hora de su salida.
    // Si el punto está a más de 1 km o no encontramos la dirección: NO adivinamos → "REVISAR" (lo confirma una persona por correo).
    var NT = {
      es: ['📍 Usar mi ubicación', 'Buscando…', 'Recogida: {p} (a {d} m de {a}) · {t}', 'No encontramos un punto de recogida cerca de esa dirección. Te confirmamos el punto y la hora por correo antes del tour.', 'No pudimos ubicar esa dirección. Te confirmamos el punto y la hora por correo antes del tour.', 'tu ubicación'],
      en: ['📍 Use my location', 'Searching…', 'Pickup: {p} ({d} m from {a}) · {t}', 'There is no pickup point near that address. We confirm the spot and time by email before the tour.', 'We couldn’t find that address. We confirm the spot and time by email before the tour.', 'your location'],
      fr: ['📍 Utiliser ma position', 'Recherche…', 'Prise en charge : {p} (à {d} m de {a}) · {t}', 'Aucun point de prise en charge près de cette adresse. Nous confirmons le lieu et l’heure par e-mail avant l’excursion.', 'Adresse introuvable. Nous confirmons le lieu et l’heure par e-mail avant l’excursion.', 'votre position'],
      pt: ['📍 Usar minha localização', 'Buscando…', 'Busca: {p} (a {d} m de {a}) · {t}', 'Não há ponto de busca perto desse endereço. Confirmamos o local e o horário por e-mail antes do passeio.', 'Não encontramos esse endereço. Confirmamos o local e o horário por e-mail antes do passeio.', 'sua localização'],
      de: ['📍 Meinen Standort verwenden', 'Suche…', 'Abholung: {p} ({d} m von {a}) · {t}', 'Kein Abholpunkt in der Nähe dieser Adresse. Ort und Zeit bestätigen wir vor der Tour per E-Mail.', 'Adresse nicht gefunden. Ort und Zeit bestätigen wir vor der Tour per E-Mail.', 'Ihrem Standort'],
      it: ['📍 Usa la mia posizione', 'Ricerca…', 'Ritiro: {p} (a {d} m da {a}) · {t}', 'Nessun punto di ritiro vicino a questo indirizzo. Confermiamo luogo e orario via e-mail prima del tour.', 'Indirizzo non trovato. Confermiamo luogo e orario via e-mail prima del tour.', 'la tua posizione'],
      pl: ['📍 Użyj mojej lokalizacji', 'Szukam…', 'Odbiór: {p} ({d} m od {a}) · {t}', 'Brak punktu odbioru w pobliżu tego adresu. Miejsce i godzinę potwierdzimy e-mailem przed wycieczką.', 'Nie znaleźliśmy tego adresu. Miejsce i godzinę potwierdzimy e-mailem przed wycieczką.', 'Twojej lokalizacji']
    }[L] ;
    var GEOP = null, MAXM = 1000;
    function geoLoad(cb) { if (GEOP) return cb(GEOP); fetch((document.querySelector('link[rel=stylesheet][href*="style.css"]').getAttribute('href').split('style.css')[0]) + 'data/pickup-geo.json').then(function (r) { return r.json(); }).then(function (j) { GEOP = j; cb(j); }).catch(function () { cb([]); }); }
    function distM(a, b, c, d) { var R = 6371000, r = Math.PI / 180, x = (d - b) * r * Math.cos((a + c) / 2 * r), y = (c - a) * r; return Math.round(Math.sqrt(x * x + y * y) * R); }
    function nearest(lat, lon, cb) { geoLoad(function (P) { var o = P.map(function (p) { return { n: p[0], d: distM(lat, lon, p[1], p[2]), t: p[3] }; }).sort(function (a, b) { return a.d - b.d; }); cb(o.slice(0, 2)); }); }
    var nearRes = null, nearMsg = null, nearSeq = 0;
    if (grp === 'im' && nearIn && NT) {
      nearMsg = document.createElement('p'); nearMsg.className = 'pk-time'; nearMsg.setAttribute('aria-live', 'polite'); nearMsg.hidden = true;
      var gb = document.createElement('button'); gb.type = 'button'; gb.className = 'btn btn-ghost btn-sm'; gb.style.marginTop = '.5rem'; gb.textContent = NT[0];
      nearIn.parentNode.appendChild(gb); nearIn.parentNode.appendChild(nearMsg);
      var nearShow = function () {
        if (!nearRes) { nearMsg.hidden = true; return; }
        var r = nearRes, ok = r.top && r.top[0] && r.top[0].d <= MAXM && r.top[0].t[shiftIdx | 0];
        r.ok = !!ok;
        nearMsg.textContent = r.err ? NT[4] : ok ? '✓ ' + NT[2].replace('{p}', r.top[0].n).replace('{d}', r.top[0].d).replace('{a}', r.label).replace('{t}', r.top[0].t[shiftIdx | 0]) : NT[3];
        nearMsg.hidden = false; refresh();
      };
      form._nearShow = nearShow;
      var setFrom = function (lat, lon, label, seq) { nearest(lat, lon, function (top) { if (seq !== nearSeq) return; nearRes = { lat: lat, lon: lon, label: label, top: top }; nearShow(); ev(top[0] && top[0].d <= MAXM ? 'near_auto' : 'near_review'); }); };
      var lookup = function () {
        var q = nearIn.value.trim(), seq = ++nearSeq; nearRes = null;
        if (q.length < 4) { nearMsg.hidden = true; return; }
        nearMsg.textContent = NT[1]; nearMsg.hidden = false;
        fetch('https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&countrycodes=mx&viewbox=-87.8,21.6,-86.5,19.9&bounded=1&q=' + encodeURIComponent(q))
          .then(function (r) { return r.json(); })
          .then(function (j) { if (seq !== nearSeq) return; if (!j.length) { nearRes = { err: 1, label: q, top: [] }; nearShow(); ev('near_notfound'); return; } setFrom(+j[0].lat, +j[0].lon, j[0].display_name.split(',').slice(0, 3).join(',').trim(), seq); })
          .catch(function () { if (seq === nearSeq) { nearRes = { err: 1, label: q, top: [] }; nearShow(); } });
      };
      var nearT = null;
      nearIn.addEventListener('input', function () { clearTimeout(nearT); nearT = setTimeout(lookup, 900); });
      nearIn.addEventListener('change', function () { clearTimeout(nearT); lookup(); });
      gb.addEventListener('click', function () {
        if (!navigator.geolocation) return;
        nearMsg.textContent = NT[1]; nearMsg.hidden = false;
        navigator.geolocation.getCurrentPosition(function (p) {
          var la = p.coords.latitude, lo = p.coords.longitude, seq = ++nearSeq;
          if (!nearIn.value.trim()) nearIn.value = la.toFixed(5) + ', ' + lo.toFixed(5);
          setFrom(la, lo, NT[5], seq); ev('near_gps');
        }, function () { nearMsg.textContent = NT[4]; }, { enableHighAccuracy: true, timeout: 10000 });
      });
    }
    function nearVal() {
      var a = nearIn.value.trim(), r = nearRes, dep = PK_SHIFTS.im.en[shiftIdx | 0];
      var near2 = r && r.top ? r.top.map(function (x) { return x.n + ' ' + x.d + ' m'; }).join(', ') : '';
      if (r && r.ok) return X(L, 'Punto de recogida: ', 'Pickup point: ') + r.top[0].n + ' (' + r.top[0].d + X(L, ' m de tu dirección: ', ' m from your address: ') + a + ') · Salida ' + dep;
      return 'REVISAR · ' + X(L, 'Dirección: ', 'Address: ') + a + (near2 ? ' (cercanos: ' + near2 + ')' : ' (no ubicada)') + ' · Salida ' + dep;
    }
