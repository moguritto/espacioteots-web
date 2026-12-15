#!/usr/bin/env python3
"""El amanecer de la portada de Inicio: los rayos que nacen detrás del arco.

Escribe el <svg class="amanecer"> que va pegado en docs/index.html, dentro de
<div class="portada__imagen">, justo antes del <div class="arco">.

    python3 -I scripts/nuevo/amanecer.py            # imprime el <svg>
    python3 -I scripts/nuevo/amanecer.py docs       # lo cambia en docs/index.html

Medidas (1 unidad = 1/400 del ancho del arco). El arco ocupa x de -200 a 200 e
y de -500 a 0. Los rayos salen del centro de la base (0, 0), como un sol que
asoma, y empiezan a HUECO unidades del borde del arco. Entre el arco y la punta
del rayo más largo nunca hay más de 120 unidades (el 30 % del ancho del arco):
ese es el aire que teots.css le reserva arriba y a los lados
(.portada--inicio .portada__imagen), para que ningún rayo toque el texto, los
botones ni el borde de la pantalla. Si se alargan los rayos, hay que subir ese
30 % en la hoja de estilo y el viewBox de aquí.

Los rayos alternan largo y corto, con una pequeña irregularidad fija (SEMILLA)
para que parezcan trazados a mano y no con compás.
"""
import math, random, re, sys

RAYOS = 25            # de 0° a 180°, uno cada 7,5°
HUECO = 24            # del borde del arco al arranque del rayo
LARGO, CORTO = 80, 36
VARIA = 0.12          # ± 12 % de longitud
SEMILLA = 7

def arranque(ang, hueco):
    """Distancia desde (0, 0) hasta el contorno del arco ensanchado «hueco» unidades."""
    c, s = math.cos(ang), math.sin(ang)
    lado = 200 + hueco
    if abs(c) > 1e-9:
        t = lado / abs(c)
        if t * s <= 300:                      # corta el lado recto, por debajo del arranque de la curva
            return t
    return 300 * s + math.sqrt((300 * s) ** 2 - (90000 - lado ** 2))

def svg():
    azar = random.Random(SEMILLA)
    lineas = []
    for k in range(RAYOS):
        ang = math.radians(180 * k / (RAYOS - 1) + azar.uniform(-0.7, 0.7) * (0 < k < RAYOS - 1))
        largo = (LARGO if k % 2 == 0 else CORTO) * (1 + azar.uniform(-VARIA, VARIA))
        t0 = arranque(ang, HUECO + azar.uniform(0, 5))
        t1 = t0 + largo
        c, s = math.cos(ang), -math.sin(ang)
        orden = abs((RAYOS - 1) // 2 - k)     # el del centro nace primero
        lineas.append('<line pathLength="1" style="--i:%d" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>'
                      % (orden, t0 * c, t0 * s + 0, t1 * c, t1 * s + 0))
    return ('<svg class="amanecer" viewBox="-320 -620 640 628" aria-hidden="true" focusable="false">\n'
            + '\n'.join(lineas) + '\n</svg>')

if __name__ == '__main__':
    if len(sys.argv) > 1:
        ruta = sys.argv[1].rstrip('/') + '/index.html'
        html = open(ruta, encoding='utf-8').read()
        nuevo, n = re.subn(r'<svg class="amanecer".*?</svg>', lambda m: svg(), html, count=1, flags=re.S)
        if n != 1:
            sys.exit('No encuentro el <svg class="amanecer"> en ' + ruta)
        open(ruta, 'w', encoding='utf-8').write(nuevo)
        print('Amanecer cambiado en', ruta)
    else:
        print(svg())
