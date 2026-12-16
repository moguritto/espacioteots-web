# Web de Espacio TEOTS

Copia **calcada** de espacioteots.org (26/10/2026): es la web original de WordPress guardada tal cual con el plugin Simply Static, con solo las páginas elegidas. Se ve igual que la original en ordenador y en móvil.

- Dirección de prueba: https://moguritto.github.io/espacioteots-web/
- La web está en la carpeta **`docs/`**. Cada página es un `index.html` dentro de una carpeta con el mismo nombre que su dirección (por ejemplo, `docs/aviso-legal/index.html` es `/aviso-legal/`).
- El diseño (hoja de estilo, letras, iconos y fotos ligeras) está en `docs/diseno/`. De WordPress solo quedan las fotos originales, en `docs/wp-content/uploads/`; el resto (plugins, temas, `wp-includes`, letras de Elementor y un vídeo sin uso) se quitó el 16-12-2026 y sigue en el historial de git (commit 385b0aa).

## Cambiar un texto

1. Entra en https://github.com/moguritto/espacioteots-web y abre la carpeta `docs/`.
2. Abre la página que quieras cambiar (por ejemplo `docs/index.html` es la portada).
3. Pulsa el icono del lápiz (**Edit this file**), arriba a la derecha.
4. Busca el texto (Ctrl+F) y cámbialo. Toca solo el texto entre `>` y `<`, no las etiquetas.
5. Pulsa el botón verde **Commit changes…** y, en la ventana que sale, otra vez **Commit changes**.
6. En uno o dos minutos el cambio aparece en la web.

## Para quien mantenga la web

- `scripts/calcada/build.py`: genera `docs/` desde el ZIP de Simply Static (`python3 build.py ZIPDIR OUTDIR extra.txt`). Quita PixelYourSite y Google, cambia el feed de Instagram por un enlace, arregla los teléfonos mal enlazados, convierte las direcciones a relativas (sirve en github.io/espacioteots-web/ y en el dominio) y crea redirecciones desde direcciones antiguas.
- `scripts/calcada/test.cjs`: abre todas las páginas con Playwright y lista los archivos que faltan; `extra.txt` son los archivos que Elementor carga a demanda.
- `scripts/nuevo/amanecer.py`: los rayos de la portada de Inicio. `python3 -I scripts/nuevo/amanecer.py docs` los vuelve a escribir en `docs/index.html` (ver `DISENO.md`).
- `scripts/nuevo/menu.py`: el megamenú de la cabecera. Se cambia ahí y se estampa en todas las páginas con `python3 scripts/nuevo/menu.py docs` (ver `DISENO.md`).
- `scripts/` y `contenido/` (resto): herramientas de la primera copia (reconstruida), ya sustituida. Se conservan como referencia.

## Páginas rehechas a mano (noviembre y diciembre de 2026)

Desde el 14-12-2026 todas las páginas están escritas a mano con una hoja de estilo común
(`docs/diseno/`); ninguna es ya la copia de WordPress. Antes de tocarlas, leer `DISENO.md`.

El 15-12-2026 se añadió `docs/actividades/` (Actividades y eventos). Cómo añadir una propuesta
o una cita semanal está en `DISENO.md`, apartado «La página de Actividades».
