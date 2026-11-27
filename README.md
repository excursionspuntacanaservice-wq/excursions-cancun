# excursions-cancun

Web de **Excursions Isla Mujeres** (Cancún): tour Full Experience Isla Mujeres de Cancún Sailing. Misma forma de trabajo que excursions-web (Punta Cana).

- Páginas generadas por `python3 tools/build.py` (EN en la raíz, ES en `/es/`). Precios, horarios, dominio y contacto se cambian arriba en ese archivo.
- `book.js`: total en vivo y envío al checkout. Mientras `cfg.js` tenga `checkout:''`, el botón muestra "la reserva abre muy pronto" y no cobra nada.
- Fotos y video: hub de Cancún Sailing (procesadas a 800/1600 px webp+jpg; video 540p sin audio).

## Pendiente antes de publicar
1. Dominio (propuesto excursionsislamujeres.com, sin comprar) → cambiar `DOMAIN` y agregar `CNAME`.
2. Precio niño 5–11 $69: falta el sí de Carlos.
3. Joel: confirmar si la neta incluye transporte ($5) para mantener "recogida incluida".
4. Checkout: copia de Make (6697046) apuntando a la API de Joel + 2ª cuenta Stripe → poner la URL en `cfg.js`.
5. Número de México (Sofía Cancún) → `WHATSAPP` en build.py.
6. Clarity propio para Cancún.
