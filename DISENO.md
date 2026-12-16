# Diseño nuevo de espacioteots.org

Estado a 15 de diciembre de 2026 (último cambio: «El alma y el amanecer», más abajo). Lo lee cualquier IA o persona antes de tocar una página nueva.

## Qué hay

| Qué | Dónde |
| --- | --- |
| Hoja de estilo común | `docs/diseno/teots.css` |
| Comportamiento común (filtro de ciudad, perfiles apagados, fechas, mapa, pases de fotos) | `docs/diseno/teots.js` |
| Tipografías alojadas aquí: Fraunces (títulos), su cursiva (el acento de los títulos) e Instrument Sans (texto), licencia OFL | `docs/diseno/letras/` |
| Fotos ligeras en WebP, sacadas de `wp-content/uploads` | `docs/diseno/fotos/` |
| Páginas rehechas a mano | Todas: Inicio, `terapias/`, `coworking/`, `coworking/coruna/`, `coworking/tarifas/`, `salas/`, los diez perfiles, `tarifas-2026-manuel/`, `aviso-legal/`, `politica-de-privacidad/` y `404.html` |
| Página nueva (15-12-2026) | `actividades/` (Actividades y eventos). Ver «La página de Actividades», más abajo |
| Megamenú, igual en todas las páginas | `scripts/nuevo/menu.py` (lo estampa en la cabecera de cada página) |
| El amanecer de la portada de Inicio (los rayos) | `scripts/nuevo/amanecer.py` (escribe el `<svg class="amanecer">` de `docs/index.html`) |
| Herramientas con las que se rehicieron | `scripts/nuevo/` |

Desde el 14-12-2026 ninguna página visible es ya la copia de WordPress (Elementor): solo quedan las redirecciones y `wp-content/uploads`, de donde salen las fotos. La copia de cada página queda en el historial de git (hasta el commit d8457fc). Mismas direcciones, mismas anclas.

## La idea visual

Todo sale del propio centro. Los colores: cal (paredes), lino (sofás), tinta (el marrón del logotipo), yute (alfombras), sol (los lienzos de la Sala Amanecer) y pasillo (la pared turquesa). Las formas: arco para lo que se practica y para las puertas de las salas, círculo para las personas en los listados, esquinas suaves para las fotos de sala. El único gesto llamativo es el amanecer: rayos que nacen detrás del arco. Sale una sola vez, en la portada de Inicio; en las demás portadas el arco lleva un aro fino, como el de los retratos en círculo. La cursiva de Fraunces es el acento de los títulos: una o dos palabras, no más. No añadir más adornos.

## Reglas para que el editor (teots.org/editor) siga funcionando

1. Todo el texto va escrito en el HTML. Nada de contenido creado con JavaScript.
2. Una sola `<header>` (la cabecera) y un solo `<footer>` por página. Los títulos de sección van en `<div class="cab">`: el editor trata cualquier `<header>` como «Cabecera» y propaga sus cambios a otras páginas.
3. Las fotos son `<img>` con `width`, `height` y `alt`. Los fondos por CSS no se pueden cambiar desde el editor.
4. Los iconos son `<svg class="ico"><use href="#i-…"/></svg>`; el enlace lleva `aria-label`.
5. Rutas relativas (`../diseno/…`), como en el resto de la web.

## Lo que no se puede romper

- Anclas de Terapias: `servicios`, `profesionales`, `equipo`, `actividades`, `eventos`, `salas`, `contacto`, `ubicacion`, `parking`. Con `#coruna` el filtro abre en A Coruña.
- Anclas de Coworking: `espacio`, `ventajas`, `tarifas`, `salas`, `nuestroespacio`, `beneficios`, `referencias`, `equipo`, `contacto`, `ubicacion`, `parking`.
- Anclas de Salas: `esencia`, `umbral`, `amanecer`, `nido`, `eter`, `contacto`.
- Anclas de Tarifas: `formas`, `proyecto`, `salas`, `incluido`, `contacto`, `ubicacion`.
- Anclas de Actividades: `semana`, `organiza`, `contacto`, `ubicacion`, `parking`. Las direcciones antiguas `/eventos/` y `/events/` redirigen a `/actividades/`.
- El `<nav class="mega">` de la cabecera: no editarlo a mano en una página; se estampa con `scripts/nuevo/menu.py`.
- `data-perfil="slug"` en la tarjeta y en los enlaces de cada profesional: `perfiles/activos.js` los oculta si el perfil está en `false`.
- En cada perfil, las dos líneas `<script>` del principio del `<head>`: si el perfil está en `false`, enseñan la página 404.
- `data-ciudad="lugo"`, `"coruna"` o `"lugo coruna"` en cada tarjeta de Profesionales.
- El aviso «Espacio Teots es un espacio de alquiler de salas…» de Terapias, tal cual.

## Piezas (clases)

Comunes: `cabecera` con el megamenú `mega` · `portada` con `portada__imagen` > `arco` (el aro lo pone la hoja) · `seccion` (+ `--lino`, `--seguida`) · `cab` · `contacto` · `pie` · `boton` (+ `boton--sol`) · `enlace` · `nota`.
Terapias: `practicas`/`practica` · `filtro-ciudad` · `equipo`/`persona` · `cita` · `mosaico` (si la foto va dentro de un enlace, `<figure><a><img></a><figcaption>`, lleva a su sala).
Coworking: `ventajas` · `planes`/`plan` · `salas`/`sala` · `comparativa` · `opiniones`/`opinion` · `duo`.
Salas: `portada--salas` con `puertas`/`puerta` · `estancia` (+ `--inversa`) · `pase-caja` > `pase` · `rasgos`.
Tarifas: `portada__precios` · `tramos`/`tramo` (+ `--medio`) con `tramo__desde`, `tramo__precio`, `tramo__nota` · `modos` · `partes--tres` · `puertas--tarifas` con `puerta__que` · `aparte` · `opinion--suelta` · `contacto__datos--dos`.
Perfiles: `portada--perfil` · `perfil__que` · `frase` · `par` (+ `--inversa`, `--arriba`) · `partes` · `partida` · `puntos` · `destacado` · `credenciales` · `sedes` · `relacionados`/`relacionado` · `volver` · `titulo-largo` (un título que es una frase larga).
Inicio: `portada--inicio` con `amanecer` · `caminos`/`camino` (las dos puertas, con `camino__precio` y `camino__vias`) · `alma` con `alma__rejilla`, `alma__texto`, `alma__mision`, `alma__lado`, `alma__principios` y `alma__voz` · `sitios` con `sitios__vias` · logotipo neutro `docs/diseno/logo-espacio-teots.png`.
A Coruña: `planes--tres`. Tarifas de un profesional: `sesiones`/`sesion` con `sesion__dura` y `sesion__precio` · `sitios-linea`. Textos legales: `portada--texto` · `legal` con `datos`.
Actividades: `par` para lo que está en marcha · `libre` con `libre__puerta` y `libre__precio`. En reserva, sin usar: `proxima` · `citas` con `cita__clases` · `propuestas`/`propuesta` con `propuesta__puerta`, `propuesta__foto`, `propuesta__guia`, `propuesta__quien`, `propuesta__cuando`, `propuesta__texto` y `propuesta__vias` (ver «La página de Actividades»).

## El megamenú (15-12-2026)

La cabecera de todas las páginas lleva el mismo menú: «Terapias» (enlaces y los diez profesionales, cada uno con su círculo), «Actividades» (enlace directo a su página, desde el 15-12-2026), «Alquiler de salas» (enlaces y las puertas de las cinco salas y de A Coruña, en arco) y «Contacto».

- No se cambia a mano página por página. Se cambia en `scripts/nuevo/menu.py` (listas `GENTE` y `PUERTAS`, y la plantilla) y se vuelve a estampar: `python3 scripts/nuevo/menu.py docs`. El script solo toca el `<nav class="mega">` de la cabecera; el logotipo y el icono de la sede de cada página se quedan como están.
- De una página a otra solo varían las rutas, el apartado subrayado (`data-actual`) y «Contacto», que lleva al contacto de la propia página (`#contacto` o `#cita`) y, si no tiene, al de la portada.
- Va escrito en el HTML (regla 1 del editor). Cada apartado es un `<details name="mega">`: sin JavaScript se abre y se cierra con un clic. `teots.js` (punto 6) añade el paso del ratón, el clic que lo deja fijo, Escape, el clic fuera y, por debajo de 53.75rem, el botón «Menú», que abre una hoja a toda pantalla con los apartados plegados, el teléfono y las redes.
- Cada profesional lleva `data-perfil`. Para que el menú deje de enseñar a quien esté en `false`, todas las páginas cargan ya `perfiles/activos.js` antes de `teots.js` (el script lo añade donde falte).
- Piezas: `mega` · `mega__boton` con `mega__rayas` · `mega__lista` · `mega__panel` > `mega__dentro` · `mega__guia` con `mega__titulo` y `mega__enlaces` · `mega__gente` · `mega__puertas` · `mega__nombre` · `mega__que` · `mega__pie` · `mega__suelto` · `mega__redes` con `mega__telefono`. Fotos de las puertas: `menu-*.webp` (en `fotos.py`). Los retratos son los `retrato-*.webp` de Terapias.
- Al dar de alta a un profesional: añadirlo en `GENTE` (y en Terapias y en `activos.js`) y volver a estampar.
- Las páginas enlazan `teots.css?v=6` y `teots.js?v=5` (v=4 hasta la página de Actividades; la hoja pasó a v=6 con «El alma y el amanecer»). Si un cambio de la hoja o del script necesita que el HTML vaya a juego, subir ese número en todas.
- Comprobado el 15-12 con Playwright: ratón, clic, teclado, móvil y sin JavaScript (29 pruebas), y las 19 páginas sin desbordes ni errores en móvil, tableta y ordenador. Repetido ese mismo día con «Actividades» en el menú y 20 páginas: las 29 pruebas pasan y la cabecera cabe desde 861 px.

## La página de Actividades (15-12-2026, corregida el 16-12)

`docs/actividades/index.html`. Encargo de Mannu: «haz tú una muy chula que consideres, que vaya con la web».

**Regla de Mannu (16-12-2026): «No pongas nada que no sea real de momento».** En esta página y en el bloque «Actividades y eventos» de Terapias solo va lo que se está haciendo de verdad ahora y él ha confirmado. Que un profesional cuente en su perfil un taller, unas charlas o un retiro no basta para anunciarlo aquí.

Qué pasó. La primera versión (15-12) reunía lo que ya decía la web: la meditación de los jueves con sus fechas calculadas (venía del antiguo calendario EventON), el yoga de Barbara y cuatro puertas sin fecha (charlas mensuales y retiro de Elisabet, taller de pareja de Ana y Descarga psico-corporal de Manuel), más una línea «Lo próximo: meditación, el jueves…» en la portada. Mannu pidió quitar lo que no fuera real. El 16-12 se quitó todo lo que no se pudo comprobar: no aparece ninguna meditación en su calendario, la web de Elisabet no da fechas y la página de la descarga tampoco.

Cómo queda, con sus comentarios `<!-- 1 … 4 -->`:

1. Portada: arco con el círculo de cojines de la Sala Nido, con su aro, y la cursiva de la casa en «y eventos». Dice lo que hay: «De momento, lo que hay en marcha son las clases de yoga de Barbara Carbajal».
2. «En marcha» (`#semana`): una pieza `par par--inversa` por actividad real, con su `data-perfil`. Hoy, solo el yoga de Barbara: dato de Mannu (noviembre de 2026: una de las personas que alquilan da yoga varios días). Sin horario, porque no está publicado: el botón le escribe por WhatsApp con el mensaje ya puesto.
3. «¿Quieres organizar algo aquí?» (`#organiza`): la puerta libre (un arco de trazos con la libélula, hermana del círculo «Puedes ser tú» de Terapias), que lleva al alquiler.
4. Contacto (`#contacto`, `#ubicacion`, `#parking`), como en Terapias.

En Terapias, el bloque `#actividades` enseña esa misma clase de yoga en lugar de la meditación con fechas. Ya no queda ningún `data-semanal` en la web.

Piezas en reserva, sin usar, para cuando haya actividades reales con fecha (siguen en `teots.css` y `teots.js`): `proxima` (la línea «Lo próximo» de la portada, con `data-proxima`), `citas` (citas de dos en dos, con `cita__clases`), `propuestas`/`propuesta` (una puerta por propuesta: el arco con la foto y, sobre su pie, el círculo de quien la guía; en el móvil se recorren de lado) y las fechas semanales `data-semanal`. Las fotos `actividades-charlas`, `actividades-retiro` y `actividades-pareja` siguen en `fotos/` sin enlazar. La versión con todas las piezas montadas es la del commit `9984478`.

Para anunciar algo nuevo: primero, que Mannu lo confirme (qué, quién, cuándo, dónde, precio y cómo apuntarse). Si es continuo, otra `par` en «En marcha». Si tiene fecha, recuperar la pieza `propuestas` y hacer entonces el orden por fechas y la retirada de lo pasado.

Tocado fuera de la página el 15-12: el megamenú (apartado «Actividades» y el enlace del panel de Terapias), el botón de Terapias (hoy «Ver actividades»), «Ver actividades» (antes «Ver calendario») en Alquiler de Lugo y de A Coruña, el enlace «Actividades» de Inicio, las redirecciones `/eventos/` y `/events/` y `sitemap.xml`.

Comprobado el 16-12 con Playwright sobre la copia local: las 20 páginas sin desbordes ni errores en móvil, tableta y ordenador; 2.009 enlaces y recursos internos sin roturas; las pruebas del megamenú.

## El alma y el amanecer (15-12-2026, noche · Claude Fable 5.2)

Encargo de Mannu: de la revisión de diseño que le hizo Blanca, coger lo que conviniera cambiar y hacer solo lo que fuera cosa de Fable. Se miró antes la web en ordenador y en móvil (393 × 852) para comprobar cada observación.

Qué cambió
- **El amanecer sale una sola vez, en Inicio** (`portada--inicio`). Antes estaba en 17 portadas. Los rayos son más finos (1,5 px), de un oro más callado (`--rayo`), con una ligera irregularidad de trazo a mano, y caben enteros: llegan como mucho a un 30 % del ancho del arco y la hoja les reserva ese aire arriba y a los lados. Antes los cortaba la cabecera y el borde de la pantalla, y en móvil tocaban los botones. Se generan con `scripts/nuevo/amanecer.py`.
- **Las demás portadas llevan un aro fino** alrededor del arco (`.portada__imagen::before`), el mismo gesto que el aro de los retratos en círculo. Su `<svg class="amanecer">` sigue en el HTML, sin enseñarse: solo se cambió la hoja. Para devolver los rayos a todas las portadas basta deshacer este cambio de `teots.css`.
- **Cursiva de Fraunces** (`letras/fraunces-suave-cursiva.woff2`, mismo carácter suave y mismos pesos que la redonda; sale de Fontsource, licencia OFL). Se usa con `<em>` dentro de un título: «Un lugar para *crecer, compartir y crear*», «…el desarrollo de *la conciencia*», «…terapias *en Lugo*», «…terapias *en A Coruña*», «El precio lo hablamos *contigo*». Esas cinco páginas la precargan en el `<head>`.
- **Banda «La esencia del alma»** en Inicio (`#alma`), entre las dos puertas y El espacio. Color del pasillo y solo letra (sin foto, para que no se confunda con Contacto). Dice qué significa Teots, su misión, sus cuatro principios y una frase de una reseña.
- **El mosaico de Inicio** lleva cada foto a su sala (`salas/#nido`, etc.; A Coruña a `coworking/coruna/#salas`).
- En pantallas muy estrechas (320 px) el titular de Inicio baja un punto para seguir en tres líneas.
- La hoja pasa a `teots.css?v=6` en las 20 páginas. `teots.js` no se ha tocado.

De dónde sale el texto de la banda (nada inventado)
- «The Essence of the Soul» / «la esencia del alma», «Teots es un proyecto cuya misión es hacer un mundo más consciente» y los principios (Accesibilidad, Compasión, Integridad, Humildad): portada de teots.org, leída el 15-12-2026.
- «Un lugar para el desarrollo de la conciencia»: titular de Terapias y de Coworking.
- «Ambiente natural y cálido que facilita la introspección y la conexión interior», «Creemos en facilitar el camino de quienes acompañan a otros», «desde el cuerpo y el alma», «alma en cada rincón», «Sentirte parte de algo mayor»: Coworking, A Coruña, Terapias y la descripción para redes de Inicio. Están unidas en dos frases; **Mannu no ha leído todavía la redacción final**.
- La cita es un trozo literal de la reseña de Mar L. que ya está en Coworking, acabado en puntos suspensivos porque la frase sigue.

Lo que no se tomó de la revisión, y por qué
- Paleta nueva con verde salvia y terracota, texturas de papel, ilustraciones botánicas y sombras de hojas: los colores y las formas salen del centro; eso lo volvería una plantilla de bienestar cualquiera.
- Animaciones al desplazarse y vídeo en la portada: la web ya tiene el movimiento justo (los rayos al nacer y el acercamiento de las fotos). El vídeo de fondo se quitó el 14-12.
- Reducir los titulares interiores: sin rayos, el titular es la voz de la portada.
- Acortar el megamenú en móvil: abre plegado y la lista de profesionales es lo que se viene a buscar.

Comprobado (servidor local y Playwright, solo Chromium)
- Las 20 páginas (con la de Actividades, que otra sesión subió esa misma noche) en once anchos, de 320 a 1920 px: sin desbordes, sin errores de consola y sin archivos que falten.
- Inicio: el titular queda en tres líneas en los once anchos; los rayos, dentro de la pantalla y a más de 50 px de los botones en móvil.
- Enlaces y anclas nuevos de Inicio.
- No se ha podido mirar en Safari (aquí no hay WebKit): conviene abrir Inicio y Terapias en el iPhone.

## Mejoras del 16-12-2026 (Claude Fable 5.2)

Encargo de Mannu: «ve haciendo las mejoras» de la lista «Mejoras propuestas, por importancia» del 14-12. Hecho lo que no dependía de nadie más:

- **Código postal de A Coruña: 15005** en las siete páginas que lo dan (antes, cinco decían 15003). Rúa Pozo figura en 15005 en el callejero consultado (realadvisor.es) y es lo que ya ponían Rocío y Elisabet. Si el contrato de Mannu dice 15003, volver atrás.
- **Política de Privacidad**: la frase sobre tipografías de Google y una publicación de Instagram se cambió por lo que pasa hoy (nada de otras empresas al abrir; el mapa de Google, solo al pulsar «Ver el mapa»). Fecha de actualización: 16-12-2026. Comprobado antes: ninguna de las 20 páginas, ni la hoja, cargan nada de fuera al abrirse.
- **Perfil de Manuel**: «digitalización del libro “Un puente a la realidad”» ya no es un enlace de descarga directa desde Google Drive; el texto sigue igual.
- **Alquiler**: la Sala Nido tiene su propia descripción (sale de la página de Salas); «Perfecta para pláticas y entrevistas» queda solo en Éter.
- **WhatsApp con el mensaje ya escrito** en el contacto de Alquiler, de A Coruña y de Salas, y un botón «Escríbenos por WhatsApp» en los dos primeros (Tarifas ya lo tenía).
- **Datos de negocio para Google** (`LocalBusiness`, JSON-LD) en Inicio (Lugo y A Coruña), Terapias, Alquiler y A Coruña: nombre, dirección, teléfono, correo, mapa y redes. Sin horario ni valoraciones, porque no hay dato comprobado.
- **Imagen para compartir**: `docs/diseno/compartir.jpg` (1200 × 630), hecha con la portada de Inicio (logotipo, titular y arco con los rayos). Es la imagen de Inicio en WhatsApp y redes; las demás páginas conservan su foto.

No se hizo, y por qué:
- Lenguaje sanitario de los perfiles de Hayat («tratamiento integral de las patologías» y las listas de enfermedades, hasta «neurológicos y oncológicos») y de Rocío («cirugía astral»): revisado y con propuesta de cambio, pero son textos suyos. Falta el sí de Mannu y el de ellas.
- Precios: `teots.org/contacto/` dice «Sesiones: 1 h · 60 €» y «Primera sesión: 1 h 30 min · 80 €»; aquí, `tarifas-2026-manuel/` dice otra cosa (inicial 2 h 90 €, profunda 1 h 20 min 70 €, extendida 1 h 40 min 80 €, breve 45 min 50 €). teots.org es otro repositorio y lo lleva otra sesión. Allí el código postal de A Coruña sigue en 15003.
- Analítica sin cookies: hace falta abrir una cuenta; lo decide Mannu.
- Logo «COWORKING»: hace falta el archivo original o saber la tipografía de «RENT».
- Fotos de más resolución, reseña propia de A Coruña, duración de la sesión de Mari Alves y cómo escribe su apellido María: dependen de otras personas.
- Borrar los restos de WordPress (`docs/wp-content` pesa 51 MB, con las fotos en uso dentro) y la versión en gallego: sin empezar.
- Si GitHub Pages fuerza HTTPS: no se pudo consultar desde aquí.

## El molde de perfil

`docs/manuel-lameiro/index.html` es el molde de los otros nueve perfiles (los nueve están ya hechos con él). Lleva comentarios `<!-- 1 … 9 -->` con sus bloques:

1. Portada: nombre, práctica, dos acciones y retrato en el arco, con su aro. (El `<svg class="amanecer">` sigue escrito en los perfiles, pero desde el 15-12-2026 la hoja ya no lo enseña fuera de Inicio; en un perfil nuevo no hace falta ponerlo.)
2. Frase sobre la foto de naturaleza de cada profesional (la que tenía de fondo en la versión anterior).
3. La práctica, con una foto. 4. Cómo trabaja. 5. En qué puede ayudar. 6. Quién es, con segunda foto.
7. Cita: teléfono, redes y dónde atiende. 8. Opiniones. 9. Otras propuestas y «Volver».

Para otro profesional: copiar el archivo, cambiar el `slug` en las dos líneas `<script>` del `<head>` y en `canonical`/`og:url`, y verter su texto bloque a bloque. Los bloques que esa persona no tenga se borran enteros; no se inventa contenido para rellenarlos. Sus fotos se añaden a la lista de `scripts/nuevo/fotos.py` con el prefijo de su `slug`.

## Rehacer otra página gastando pocos tokens

No abrir nunca el HTML de Elementor en la conversación: cada página pesa entre 200 y 600 KB. Trabajar con su texto.

```
python3 -I scripts/nuevo/extraer.py docs/PAGINA/index.html > /tmp/pagina.txt      # texto, enlaces e imágenes en orden (2 a 5 KB)
node scripts/nuevo/visible.cjs http://127.0.0.1:8765/PAGINA/ /tmp/vis.txt         # lo que de verdad se ve (lo oculto en Elementor no se copia)
python3 -I scripts/nuevo/fotos.py docs docs/diseno/fotos                           # añadir antes las fotos nuevas a la lista del script
python3 -I scripts/nuevo/comprobar.py docs PAGINA original.html /tmp/vis.txt /tmp/vis.movil.txt
```

`extraer.py` saca también lo que Elementor tenía oculto; lo que manda es `visible.cjs`. `comprobar.py` avisa de textos del original que faltan, enlaces externos que no estaban, enlaces internos rotos, imágenes sin medidas e ids repetidos. Servir `docs/` con `python3 -m http.server 8765` y mirar capturas en escritorio y móvil antes de publicar. `visible.cjs` usa Playwright con las rutas del entorno de Claude en la nube.

## Decisiones tomadas (27-11-2026)

Terapias y Coworking
- Teléfono de Barbara Carbajal en Terapias: se puso el de su propio perfil (624 60 37 39). Antes tenía el de Hayat.
- «Puedes ser tú › Contáctanos» lleva al contacto de Coworking, que es donde hay teléfono y correo.
- El calendario EventON (en inglés) pasa a ser un bloque «Meditación. Jueves, de 19:00 a 20:00» con las cuatro fechas siguientes.
- El mapa de Google se carga al pulsar «Ver el mapa». Ninguna página nueva llama a terceros al abrirse.
- Coworking: una sola versión de precios para todos los tamaños (antes escritorio no mostraba precios, tableta decía 299 € y móvil 199 €). Se dejó 299 €, que es lo que decía también la página de A Coruña. Mannu lo corrigió el 1-12-2026: «desde 169 €» (ver Tarifas, más abajo).
- Coworking: fuera los emojis de la tabla; corregido «la introspección y la conexión interior».
- No se muestra lo que en Elementor estaba oculto en todos los tamaños: horario, «Coaching emocional», «Únete a nosotros».

Salas
- Solo el texto que se veía. Lo oculto (un taller antiguo, «Sala Agua», superficies sin cifra) no se ha copiado.
- Cada sala enseña todas sus fotos en un pase; la portada son cinco puertas que llevan a cada sala.
- Título de la pestaña: «Salas de terapia en Lugo | Espacio Teots» (antes «Salas - | Espacio Teots»).

Perfil de Manuel Lameiro
- Texto al pie de la letra. Solo cambian dos títulos: «Consulta en Lugo y A Coruña» (sin asterisco) y «Proceso en dos partes» (sin dos puntos).
- Las direcciones de Lugo y A Coruña pasan al bloque «Agenda una cita», con enlace a Google Maps en vez de dos mapas incrustados.
- Título de la pestaña: «Manuel Lameiro | Psicología Humanista y Transpersonal | Espacio Teots».

Tarifas (1-12-2026, encargo de Mannu)
- Lo que pidió: quitar todas las tablas, dejar solo sus dos precios («desde 169 € la sala, según cuál» y «sesiones sueltas desde 9 €»), decir que se alquila por mañanas, tardes, días sueltos, etc., y que el precio se fija según el proyecto de cada persona (quien empieza puede necesitar descuento: «es cosa de hablarlo»). También un enlace a precios en la página de inicio.
- `docs/coworking/tarifas/` está rehecha a mano. Ya no hay tablas, ni precios con y sin IVA, ni la promoción del 40 % (su plazo de activación había acabado el 19-9-2025). La copia de Elementor queda en el historial de git (commit e757711).
- «169 €» se ha escrito como precio **al mes** de la sala completa, porque sustituye al «desde 299 € / mes» que Mannu dio por malo. **Sin confirmar con él que sea al mes**, y no se dice si lleva IVA.
- Se conservan de la página anterior las franjas (mañana de 8:00 a 15:00, tarde de 15:00 a 22:00, día de 8:00 a 22:00) y las formas de alquilar, sin sus nombres comerciales («Tarifa Abierta», «Bono Teots», «Abono», «Membresía»). No se ha copiado la validez de los bonos (10 h, 3 meses; 25 h, 4 meses).
- Las frases de las salas salen de Coworking y de Salas. «Pláticas» pasa a «charlas» en esta página.
- El botón de WhatsApp de esta página abre el chat con un saludo ya escrito (`wa.me/34644632663?text=…`). Los demás enlaces de WhatsApp siguen como estaban.
- La página enlaza la hoja de estilo como `teots.css?v=2` para que nadie la vea con la hoja antigua guardada en el navegador. Si se vuelven a tocar sus estilos, subir el número.
- Coworking de Lugo: «Desde 299 € / mes» pasa a «Desde 169 € / mes».
- (1-12-2026, segunda vuelta) Mannu no quiere más precios que confundan: en Coworking de Lugo y en A Coruña se quitan los otros «desde» (59 €, 45 €, 7 €/hora y 89 €). Solo quedan «desde 169 € / mes» y «sesiones sueltas: desde 9 €» («horas sueltas» pasa a «sesiones sueltas», como dice él). Donde había cifras ahora hay ejemplos de uso: «un día al mes, dos mañanas a la semana o tu tarde fija», «a más horas, mejor precio», «días sueltos y fines de semana».
- El botón «Ver tarifas completas» pasa a «Ver tarifas» en Coworking, A Coruña y Salas: la página ya no es una lista completa de precios.
- Tarifas: la columna central son ahora ejemplos (un día al mes, dos mañanas a la semana, los jueves por la tarde, un fin de semana, un bono de horas) y la portada dice que el alquiler se adapta al uso. Las franjas (8:00 a 15:00, 15:00 a 22:00, 8:00 a 22:00) siguen dentro de los ejemplos.
- Fuera del alquiler siguen precios de terapia, que no se han tocado: `tarifas-2026-manuel/` (sesiones de Manuel; no la enlaza ninguna página, pero está en `sitemap.xml`) y el perfil de Hayat Lanouar (35, 70 y 50 €).
- A Coruña (copia de Elementor): «Desde 299€ / mes» pasa a «Desde 169€ / mes» en sus cinco variantes. Ojo: la tarjeta «Sala completa» solo se ve en tableta; en ordenador y en móvil está oculta.
- Inicio (copia de Elementor): añadido a mano el enlace «TARIFAS DE ALQUILER DE SALAS» bajo «LUGO | A CORUÑA | ONLINE», en la versión de móvil y en la de ordenador (clase `teots-tarifas`). Si se regenera `docs/` con `scripts/calcada/build.py`, este enlace y el cambio de A Coruña se pierden.

Perfil de Mari Alves (3-12-2026, encargo de Mannu: «lee ese audio y mensajes y rehaz su perfil web»)
- Rehecho con el molde. Fuentes: lo que Mari mandó por WhatsApp el 9-11-2026 (un texto, su teléfono y una nota de voz) y el texto que ya estaba publicado desde el 9-11 (en clave de bienestar, sin lenguaje sanitario).
- Nuevo bloque «Quién es», sin foto (solo hay un retrato y ya va en el arco): masaje relajante desde 2022 (ella dijo «desde hace 4 años») y experiencia en cruceros de compañías como MSC y Royal Caribbean. Su edad no se pone.
- Teléfono y WhatsApp: 641 01 21 70, su número de trabajo. Primero el WhatsApp quedó en el 611 37 28 58 (el número con el que escribe a Mannu); el 3-12-2026 ella confirmó que el 641 es el que usa para trabajar y se pasó todo a ese (perfil y tarjeta de Terapias).
- Sin Instagram: en la nota de voz explica que el que tiene no es de masaje y que abrirá otro para Lugo; lo mandará.
- La entrada y el primer párrafo del perfil anterior se juntan en uno para no repetir «maniobras suaves, rítmicas y progresivas». La frase de la foto del lago va sin autor: no es una cita.
- Sin los bloques 4 (cómo trabaja: cabe en el 3), 8 (opiniones) y 9 (otras propuestas). «Volver» lleva a Profesionales.
- La copia de Elementor queda en el historial de git (commit b8cd70b).
- Falta que ella diga cuánto dura una sesión, si atiende en otro sitio y si su foto se puede usar en redes.

## Pendiente

- (15-12) Mannu tiene que leer la banda «La esencia del alma» de Inicio y decir si la redacción y los cuatro principios se quedan así.
- (15-12) Fotos nuevas, que no puede hacer ninguna IA: el pasillo de la portada (ordenado, con luz cálida, en vertical y a más de 1600 px de ancho), dos o tres escenas con personas que den permiso, y retratos de los profesionales con la misma luz y sin el logotipo encima.
- (15-12) Tarjetas de Profesionales en móvil: con cinco iconos cada uno mide 32 px. Dejar teléfono y WhatsApp a 44 px y llevar el resto al perfil.
- (15-12) Cuando Mannu confirme que le gustan las portadas sin rayos: borrar de las 16 páginas interiores el `<svg class="amanecer">`, que ya no se enseña.
- Mannu tiene que decir: si «169 €» y «9 €» llevan IVA, y si en A Coruña la tarjeta «Sala completa» (169 €) se enseña en todos los tamaños o se quita (hoy solo se ve en tableta).
- Logo: Mannu quiere «COWORKING» en lugar de «RENT» en toda la web (`wp-content/uploads/2025/06/Logo_Rent-Marron.png` y sus textos alternativos «Espacio Teots Rent»). Aplazado por él el 1-12-2026.
- Sala Amanecer: «dos áreas separadas por un blindaje». Parece una errata (¿biombo?).
- Ana Andrade: el «Taller grupal: Relaciones de pareja» enlazaba a su propia página. Ahora es una línea en su banda de cita; falta saber si sigue en pie y sus fechas.
- Lucía Martínez: su retrato mide 500 px y en el arco se ve algo blando. Pedirle una foto mayor.
- «María Nuñez» va sin tilde en la u en toda la web, salvo en la descripción de su página. Preguntarle cómo lo escribe.
- Actividades: solo se anuncia lo real (regla del 16-12). Falta que Mannu diga si alguna de estas cosas se está haciendo, para volver a ponerla: la meditación de los jueves, las charlas mensuales online y el retiro de Elisabet, el taller de pareja de Ana y la Descarga psico-corporal. Y el horario de las clases de Barbara.
- (16-12) Lo que quedó sin hacer de la lista de mejoras, con su porqué, está en «Mejoras del 16-12-2026».

## Estado al 14-12-2026 (Claude Fable 5.2)

- Rehechas en esta sesión: Inicio, A Coruña, los ocho perfiles que faltaban (Lucía, Barbara, Ana, Roberto, Hayat, María, Rocío, Elisabet), las tarifas de Manuel, Aviso Legal, Política de Privacidad y la 404. Mari Alves (Opus 5.5, con el molde) se dejó como estaba.
- Inicio: fuera el vídeo de fondo; ya tiene el ancla `#contacto` a la que apuntaban los pies. `terapias/#coruna` baja ahora hasta Profesionales.
- A Coruña: se copió lo que se veía en ordenador y en móvil (tres formas de alquilar). La tarjeta «Sala completa» solo salía en tableta y no está.
- Texto al pie de la letra en todas, con erratas corregidas y sin párrafos repetidos. Cada commit dice qué se tocó.
- Comprobado: 20 páginas, sin enlaces internos ni anclas rotas, sin imágenes que falten, sin desbordes ni errores en móvil, tableta y ordenador (servidor local y Playwright).
- `sitemap.xml`: añadidos `mari-alves`, `rocio-quinteiro` y `elisabet-ros`.
- Las páginas nuevas enlazan `teots.css?v=3`.
