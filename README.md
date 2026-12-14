# Web de Espacio Teots

Web de [Espacio Teots](https://espacioteots.org/): alquiler de salas para terapias y profesionales del bienestar en Lugo y A Coruña.

Es una web **estática** (solo HTML, CSS, JavaScript e imágenes), sin base de datos ni servidor propio. Tiene dos partes que conviven con las mismas direcciones:

- **Páginas hechas a mano** (noviembre y diciembre de 2026): `/terapias/`, `/coworking/`, `/coworking/tarifas/`, `/salas/`, `/manuel-lameiro/` y `/mari-alves/`. Usan una hoja de estilo común (`docs/diseno/`). Antes de tocarlas o de rehacer otra página, leer [`DISENO.md`](DISENO.md).
- **Copia calcada de WordPress** (26/10/2026): el resto de páginas, guardadas tal cual con el plugin Simply Static. Se ve igual que la original en ordenador y en móvil.

- Dirección de prueba: https://moguritto.github.io/espacioteots-web/
- Dominio: https://espacioteots.org/ (archivo `docs/CNAME`)

## Cambiar un texto (sin programar)

1. Entra en https://github.com/moguritto/espacioteots-web y abre la carpeta `docs/`.
2. Abre la página que quieras cambiar: cada página es un `index.html` dentro de una carpeta con el mismo nombre que su dirección (por ejemplo, `docs/aviso-legal/index.html` es `/aviso-legal/`, y `docs/index.html` es la portada).
3. Pulsa el icono del lápiz (**Edit this file**, «Editar este archivo»), arriba a la derecha.
4. Busca el texto (Ctrl+F) y cámbialo. Toca solo el texto entre `>` y `<`, no las etiquetas.
5. Pulsa el botón verde **Commit changes…** («Confirmar cambios…») y, en la ventana que sale, otra vez **Commit changes**.
6. En uno o dos minutos el cambio aparece en la web.

También se puede editar desde el editor web de Teots (teots.org/editor), que guarda los cambios en este mismo repositorio.

## Ver la web en tu ordenador

Solo hace falta Python 3 (viene con macOS y Linux):

```bash
git clone https://github.com/moguritto/espacioteots-web.git
cd espacioteots-web
python3 -m http.server 8765 --bind 127.0.0.1 -d docs
```

Y abrir http://127.0.0.1:8765/ en el navegador. El puerto es el **8765** (se puede usar cualquier otro libre). `--bind 127.0.0.1` hace que la web solo se vea desde tu ordenador, no desde la red.

## Pruebas

Con un solo comando, desde la raíz del repositorio:

```bash
bash scripts/pruebas/probar.sh
```

Hace dos cosas:

1. **Pruebas estáticas** (`scripts/pruebas/estaticas.py`, solo Python 3): que cada página se pueda leer, que lleve `lang="es"`, que existan los archivos internos enlazados (páginas, imágenes, estilos, scripts) y sus anclas (`#…`), que no haya ids repetidos, que las imágenes tengan `alt`, que los enlaces tengan nombre accesible, que los que abren pestaña nueva lleven `rel="noopener"`, que los `.json` y el JSON-LD sean válidos y que no queden `console.log`. También revisa el SEO técnico (un título y una descripción únicos por página, canonical, Open Graph con direcciones completas, JSON-LD), los enlaces de contacto (WhatsApp `wa.me/34…`, teléfonos y correos) y restos o spam (scripts de otros dominios, `meta generator`, contenido tras `</html>`, enlaces externos ocultos). Con `--todo` enseña además los avisos menores de la copia de WordPress.
2. **Pruebas en navegador** (`scripts/pruebas/navegador.cjs`, Node y [Playwright](https://playwright.dev/) con Chromium): abre las páginas principales a 1280, 768 y 360 px de ancho con un servidor local en `127.0.0.1:8097` y falla si algún archivo da error, si hay errores de JavaScript, si una página se sale por los lados a 360, 768 o 1280 px o si los rayos del amanecer tapan el texto de una portada. Las peticiones a otros dominios se bloquean, así que no depende de Internet. Si se le pasa una carpeta (`bash scripts/pruebas/probar.sh /tmp/capturas`) guarda capturas de cada página.

Si no está Playwright, la segunda parte se omite. Para instalarlo: `npm i -g playwright && npx playwright install chromium`.

## Despliegue

Lo que se ve en el repositorio:

- La web publicada es la carpeta **`docs/`** de la rama `main`, con GitHub Pages (por eso `docs/.nojekyll` y `docs/CNAME` con `espacioteots.org`).
- No hay paso de compilación: lo que se sube a `main` dentro de `docs/` es lo que se publica, en uno o dos minutos.
- Las direcciones internas son **relativas** (`../diseno/…`), para que la web funcione igual en `github.io/espacioteots-web/` y en el dominio.
- Las direcciones antiguas (`/tarifas/`, `/salas-copy/`, `/coworking/coruna-old/`…) son páginas mínimas que redirigen a la nueva. No borrarlas.
- `docs/404.html` es la página de «no encontrada» que sirve GitHub Pages; también la usan los perfiles apagados.

## Perfiles de profesionales

`docs/perfiles/activos.js` tiene la lista de perfiles: `true` = se ve y aparece en Terapias › Profesionales; `false` = el perfil enseña la página 404 y desaparece de Profesionales.

## Estructura de carpetas

| Carpeta | Qué hay |
| --- | --- |
| `docs/` | La web publicada. Una carpeta por página, con su `index.html`. |
| `docs/diseno/` | Hoja de estilo (`teots.css`), comportamiento (`teots.js`), tipografías (`letras/`, licencia OFL; `letras/eventon.css` y `letras/noto-sans/` son las del calendario EventON de la copia, antes pedidas a Google) y fotos ligeras en WebP (`fotos/`) de las páginas hechas a mano. |
| `docs/perfiles/` | Interruptor de perfiles (`activos.js`) y fotos de los perfiles nuevos (`img/`). |
| `docs/wp-content/`, `docs/wp-includes/` | Estilos, letras, fotos y vídeo de la copia de WordPress. No hace falta tocarlos. |
| `scripts/pruebas/` | Pruebas automáticas (ver arriba). |
| `scripts/nuevo/` | Herramientas para rehacer páginas con el diseño nuevo (ver `DISENO.md`). `fotos.py` necesita Pillow (`pip install Pillow`). |
| `scripts/calcada/` | Herramientas de la copia calcada: `build.py` genera `docs/` desde el ZIP de Simply Static (`python3 build.py ZIPDIR OUTDIR extra.txt`; quita PixelYourSite y Google, cambia el feed de Instagram por un enlace, arregla teléfonos mal enlazados, convierte las direcciones a relativas y crea redirecciones desde direcciones antiguas); `test.cjs` abre todas las páginas con Playwright y lista los archivos que faltan; `extra.txt` son los archivos que Elementor carga a demanda. |
| `_OLD/` | Lo que ya no se usa, guardado en vez de borrado, con su ruta original dentro: las herramientas de la primera copia (`_OLD/scripts/`, `_OLD/contenido/`) e imágenes de WordPress que ya no enlaza ninguna página (`_OLD/docs/wp-content/`). |
| `DISENO.md` | Reglas del diseño nuevo y de cómo rehacer páginas. |
