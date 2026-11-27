# Diseño nuevo de espacioteots.org

Estado a 27 de noviembre de 2026. Lo lee cualquier IA o persona antes de tocar una página nueva.

## Qué hay

| Qué | Dónde |
| --- | --- |
| Hoja de estilo común | `docs/diseno/teots.css` |
| Comportamiento común (filtro de ciudad, perfiles apagados, fechas, mapa, pases de fotos) | `docs/diseno/teots.js` |
| Tipografías alojadas aquí: Fraunces (títulos) e Instrument Sans (texto), licencia OFL | `docs/diseno/letras/` |
| Fotos ligeras en WebP, sacadas de `wp-content/uploads` | `docs/diseno/fotos/` |
| Páginas ya rehechas a mano | `docs/terapias/`, `docs/coworking/`, `docs/salas/`, `docs/manuel-lameiro/` |
| Herramientas para rehacer las demás | `scripts/nuevo/` |

El resto de la web sigue siendo la copia de WordPress (Elementor). Las dos conviven: mismas direcciones, mismas anclas.

## La idea visual

Todo sale del propio centro. Los colores: cal (paredes), lino (sofás), tinta (el marrón del logotipo), yute (alfombras), sol (los lienzos de la Sala Amanecer) y pasillo (la pared turquesa). Las formas: arco para lo que se practica y para las puertas de las salas, círculo para las personas en los listados, esquinas suaves para las fotos de sala. El único gesto llamativo es el amanecer de la portada: rayos que nacen detrás del arco. No añadir más adornos.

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
- `data-perfil="slug"` en la tarjeta y en los enlaces de cada profesional: `perfiles/activos.js` los oculta si el perfil está en `false`.
- En cada perfil, las dos líneas `<script>` del principio del `<head>`: si el perfil está en `false`, enseñan la página 404.
- `data-ciudad="lugo"`, `"coruna"` o `"lugo coruna"` en cada tarjeta de Profesionales.
- El aviso «Espacio Teots es un espacio de alquiler de salas…» de Terapias, tal cual.

## Piezas (clases)

Comunes: `cabecera` · `portada` con `arco` y `amanecer` · `seccion` (+ `--lino`, `--seguida`) · `cab` · `contacto` · `pie` · `boton` (+ `boton--sol`) · `enlace` · `nota`.
Terapias: `practicas`/`practica` · `filtro-ciudad` · `equipo`/`persona` · `cita` · `mosaico`.
Coworking: `ventajas` · `planes`/`plan` · `salas`/`sala` · `comparativa` · `opiniones`/`opinion` · `duo`.
Salas: `portada--salas` con `puertas`/`puerta` · `estancia` (+ `--inversa`) · `pase-caja` > `pase` · `rasgos`.
Perfiles: `portada--perfil` · `perfil__que` · `frase` · `par` (+ `--inversa`, `--arriba`) · `partes` · `partida` · `puntos` · `destacado` · `credenciales` · `sedes` · `relacionados`/`relacionado` · `volver`.

## El molde de perfil

`docs/manuel-lameiro/index.html` es el molde de los otros nueve perfiles. Lleva comentarios `<!-- 1 … 9 -->` con sus bloques:

1. Portada: nombre, práctica, dos acciones y retrato en el arco con el amanecer.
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
- Coworking: una sola versión de precios para todos los tamaños (antes escritorio no mostraba precios, tableta decía 299 € y móvil 199 €). Se dejó 299 €, que es lo que dice también la página de A Coruña. **Pendiente de que Mannu confirme.**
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

## Pendiente

- Publicar: los cambios están preparados pero **no subidos** (la sesión del 27-11 no tenía permiso de escritura en el repositorio).
- Sala Amanecer: «dos áreas separadas por un blindaje». Parece una errata (¿biombo?).
- Sala Nido y Sala Éter comparten descripción en Coworking («Perfecta para pláticas y entrevistas»).
- Los «desde» de Coworking no cuadran con la tabla de `coworking/tarifas/`.
- `../#contacto` (pie, «Lugo | A Coruña | Online») apunta a un ancla que la portada no tiene.
- El perfil de Manuel enlaza a una descarga de Google Drive del libro «Un puente a la realidad»: ya salía en la auditoría del 9-11.
- Siguientes páginas, por orden: los otros nueve perfiles, portada, tarifas, A Coruña, textos legales.
