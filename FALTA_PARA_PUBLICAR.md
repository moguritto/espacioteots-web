# Qué falta para apagar WordPress (espacioteots.org)

Estado revisado el 14-12-2026 sobre `main` (commit 23ff7aa) y la rama `mejoras/paginas`.
Lo marcado **[DECIDE MANNU]** no lo puede resolver nadie más; **[REVISAR]** es un dato que hay que confirmar.

## 1. Lo que ya está listo

- [x] Todas las páginas visibles están rehechas a mano (Inicio, Terapias, Coworking, A Coruña, Tarifas, Salas, los diez perfiles, tarifas de Manuel, Aviso Legal, Política de Privacidad y 404). Ninguna depende ya de Elementor ni de WordPress para verse.
- [x] Las fotos se sirven desde la propia web (`docs/diseno/fotos/` y `docs/wp-content/uploads/`). Al apagar WordPress siguen apareciendo, incluidas las imágenes de Open Graph (comprobado: las 15 existen en `docs/`).
- [x] Ninguna página llama a terceros al abrirse (sin Google Fonts, sin analítica, sin incrustados). El mapa solo se carga al pulsar «Ver el mapa».
- [x] Redirecciones de direcciones antiguas ya hechas: `/alquiler/`, `/alquiler/coruna/`, `/coworking/coruna-old/`, `/coworking/tarifas-2/`, `/espacio-teots-one-page/`, `/espacio-teots-salas-en-lugo/`, `/eventos/`, `/events/`, `/events/relaciones-de-pareja-taller-grupal/`, `/info/`, `/salas-copy/`, `/tarifas/`, `/tarifas-2/`, `/videos/`, `/masaje-jhon-fernando-hidalgo-zapata/`, `/patricia-albarran/`.
- [x] `sitemap.xml` (19 direcciones), `robots.txt`, `404.html` y `CNAME` (espacioteots.org).
- [x] Título, descripción, `canonical` y Open Graph en todas las páginas.
- [x] Teléfonos, WhatsApp y correos: todos son enlaces que se pulsan en el móvil (ninguno queda como texto suelto).

## 2. Lo que falta (técnico)

- [ ] **Lista completa de direcciones de WordPress.** Desde aquí no se puede abrir espacioteots.org. Hace falta el `sitemap_index.xml` de WordPress (o la lista de «Páginas» y «Entradas» del escritorio) para comprobar que ninguna dirección con visitas queda sin redirección. Lo lleva el hilo de «archivos nuevos».
- [ ] **Activar GitHub Pages** desde `docs/` de `main` con el dominio propio y «Forzar HTTPS» (*Enforce HTTPS*). Lo hace Mannu; pasos en `DESPLIEGUE.md` (hilo de «archivos nuevos»).
- [ ] **DNS en IONOS**: cambiar solo los registros de la web (A/AAAA o CNAME de `espacioteots.org` y `www`). **No tocar los MX**: el correo `info@espacioteots.org` debe seguir funcionando. Lo hace Mannu.
- [ ] **Política de cookies**: no hay página propia. Como la web ya no pone cookies, basta con un texto corto enlazado desde el pie (hilo de «archivos nuevos»).
- [ ] **Datos estructurados (schema.org)**: cada página tiene `WebPage`, pero falta un `LocalBusiness` con las dos sedes. En curso en esta rama.
- [ ] **Imágenes**: los logotipos de cabecera y el dibujo de la muralla del pie siguen en PNG. En curso en esta rama (carga diferida en el pie).
- [ ] **Editor de teots.org** (`teots.org/editor`): comprobar que sigue publicando en este repositorio después del cambio de DNS.
- [ ] **PR #1 y PR #2** (abiertos esta tarde) se hicieron sobre una versión anterior de `main`, cuando aún quedaba copia de WordPress. Tocan las mismas páginas que se rehicieron después: al fusionar habrá conflictos. Recomendación: rehacer sobre `main` solo lo que siga valiendo (pruebas, `noopener`, `_OLD/`).

## 3. Lo que decide Mannu antes de publicar

- [ ] **[DECIDE MANNU] IVA**: si «desde 169 € / mes» y «sesiones sueltas desde 9 €» llevan IVA, y si los 169 € son al mes (se escribió así sin confirmar).
- [ ] **[DECIDE MANNU] Código postal de A Coruña**: Inicio, Tarifas, A Coruña, el perfil de Manuel y sus tarifas dicen **15003**; los perfiles de Rocío y Elisabet, **15005**.
- [ ] **[DECIDE MANNU] Promoción a terapeutas hasta el 31-10-2026**: en la web nueva no aparece. Si sigue en WordPress o en redes, ya está **caducada**: quitarla allí o dar la nueva.
- [ ] **[DECIDE MANNU] Tarifas de Manuel** (`/tarifas-2026-manuel/`): precios de 2026 (90, 70, 80, 50 y 100 €). ¿Siguen en 2027? La página no la enlaza ninguna otra, pero está en el mapa del sitio.
- [ ] **[DECIDE MANNU] Política de Privacidad**: dice que algunas páginas cargan letras de Google y una publicación de Instagram. Ya no es así. Texto legal: lo decide él.
- [ ] **[DECIDE MANNU] Nombres**: «Barbara/Bárbara» Carbajal y «María Nuñez/Núñez».
- [ ] **[DECIDE MANNU] Sala Amanecer**: «dos áreas separadas por un blindaje» (¿biombo?).
- [ ] **[DECIDE MANNU] Logo «RENT» → «COWORKING»** (aplazado por él el 1-12-2026).
- [ ] **[DECIDE MANNU] Libro «Un puente a la realidad»**: el perfil de Manuel enlaza a una descarga de Google Drive.
- [ ] **[REVISAR] Ana Andrade**: si sigue en pie el «Taller grupal: Relaciones de pareja» y sus fechas.
- [ ] **[REVISAR] Mari Alves**: duración de la sesión y permiso para usar su foto.

## 4. Orden recomendado para el día del cambio

1. Fusionar en `main` las ramas que Mannu apruebe (primero esta y la de «archivos nuevos»).
2. Comprobar en https://moguritto.github.io/espacioteots-web/ que todo se ve bien.
3. Exportar de WordPress una copia completa (por si acaso) y guardarla fuera de la web.
4. Cambiar el DNS en IONOS siguiendo `DESPLIEGUE.md` (sin tocar el correo).
5. Esperar a que GitHub dé el certificado y activar «Forzar HTTPS».
6. Probar desde el móvil: portada, Terapias, Salas, Tarifas, un perfil, llamar, WhatsApp y correo.
7. Dar de baja el WordPress solo cuando pasen unos días sin problemas.
