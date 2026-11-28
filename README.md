# excursions-cancun

Web de **Excursions Cancún** (excursionscancun.net): catamarán a Isla Mujeres desde Cancún.

- Las páginas se generan con `python3 tools/build.py` (EN en la raíz, ES en `/es/`). Precios, horarios, dominio y contacto se editan arriba en ese archivo.
- `book.js`: video de portada, total en vivo y envío al checkout. Mientras `cfg.js` tenga `checkout:''`, el botón muestra "la reserva abre muy pronto".
