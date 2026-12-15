#!/usr/bin/env python3
"""Megamenú de espacioteots.org: una sola fuente para todas las páginas.

Uso:   python3 scripts/nuevo/menu.py docs

Sustituye el <nav> de la cabecera de cada página por el megamenú, con las rutas
relativas que le tocan. El menú va escrito en el HTML de cada página (así lo ve el
editor y funciona sin JavaScript), pero no se cambia a mano página por página:
se cambia aquí (un profesional nuevo, una sala, un enlace) y se vuelve a ejecutar.

Lo único que varía de una página a otra:
  · las rutas (prefijo según la carpeta);
  · el apartado subrayado (Terapias, Actividades o Alquiler de salas);
  · «Contacto»: lleva al contacto de la propia página si lo tiene (#contacto o #cita)
    y, si no, al de la portada.

Cada profesional lleva data-perfil="slug": si está en false en docs/perfiles/activos.js,
teots.js lo quita del menú. Por eso este script añade esa lista a las páginas que no la cargaban.
"""
import os, re, sys

# slug, nombre, práctica, foto (en docs/diseno/fotos/). Mismo orden que en Terapias.
GENTE = [
    ('manuel-lameiro', 'Manuel Lameiro', 'Psicología humanista y transpersonal', 'retrato-manuel-lameiro.webp'),
    ('lucia-martinez', 'Lucía Martínez', 'Psicología', 'retrato-lucia-martinez.webp'),
    ('yoga-barbara-carbajal', 'Barbara Carbajal', 'Yoga y movimiento', 'retrato-barbara-carbajal.webp'),
    ('ana-andrade', 'Ana Andrade', 'Especializada en Trauma', 'retrato-ana-andrade.webp'),
    ('roberto-linares', 'Roberto Liñares', 'Terapia Somática', 'retrato-roberto-linares.webp'),
    ('hayat-lanouar', 'Hayat Lanouar', 'Nutrición Consciente', 'retrato-hayat-lanouar.webp'),
    ('maria-sonoterapia', 'María Nuñez', 'Sonoterapia', 'retrato-maria-nunez.webp'),
    ('elisabet-ros', 'Elisabet Ros', 'Terapia transpersonal y duelo', 'retrato-elisabet-ros.webp'),
    ('mari-alves', 'Mari Alves', 'Masaje relajante', 'retrato-mari-alves.webp'),
    ('rocio-quinteiro', 'Rocío Quinteiro', 'Integración emocional, en A Coruña', 'retrato-rocio-quinteiro.webp'),
]
# destino (desde docs/), nombre, foto
PUERTAS = [
    ('salas/#esencia', 'Sala Esencia', 'menu-esencia.webp'),
    ('salas/#umbral', 'Sala Umbral', 'menu-umbral.webp'),
    ('salas/#amanecer', 'Sala Amanecer', 'menu-amanecer.webp'),
    ('salas/#nido', 'Sala Nido', 'menu-nido.webp'),
    ('salas/#eter', 'Sala Éter', 'menu-eter.webp'),
    ('coworking/coruna/#salas', 'A Coruña', 'menu-coruna.webp'),
]


def menu(p, actual, contacto):
    """p: prefijo hasta docs/ ('' en la portada). actual: 'terapias', 'actividades', 'alquiler' o ''."""
    gente = ''.join(
        f'                  <li data-perfil="{s}"><a href="{p}{s}/"><img src="{p}diseno/fotos/{f}" alt="" width="320" height="320" loading="lazy">'
        f'<span><span class="mega__nombre">{n}</span><span class="mega__que">{q}</span></span></a></li>\n' for s, n, q, f in GENTE)
    puertas = ''.join(
        f'                    <li><a href="{p}{h}"><span class="arco"><img src="{p}diseno/fotos/{f}" alt="" width="240" height="320" loading="lazy"></span>'
        f'<span class="mega__nombre">{n}</span></a></li>\n' for h, n, f in PUERTAS)
    at = ' data-actual' if actual == 'terapias' else ''
    aa = ' data-actual' if actual == 'alquiler' else ''
    ac = ' data-actual' if actual == 'actividades' else ''
    return f'''<nav class="mega" aria-label="Menú principal">
      <button class="mega__boton" type="button" aria-expanded="false" aria-controls="mega-lista" hidden><span class="mega__rayas" aria-hidden="true"></span>Menú</button>
      <ul class="mega__lista" id="mega-lista">
        <li>
          <details name="mega">
            <summary{at}>Terapias</summary>
            <div class="mega__panel">
              <div class="ancho mega__dentro">
                <div class="mega__guia">
                  <a class="mega__titulo" href="{p}terapias/">Terapias</a>
                  <p>Elige a la persona con la que quieres trabajar y escríbele directamente desde su perfil.</p>
                  <ul class="mega__enlaces">
                    <li><a href="{p}terapias/#servicios">Prácticas en el espacio</a></li>
                    <li><a href="{p}terapias/#profesionales">Profesionales</a></li>
                    <li><a href="{p}actividades/">Actividades y eventos</a></li>
                  </ul>
                </div>
                <ul class="mega__gente">
{gente}                </ul>
              </div>
            </div>
          </details>
        </li>
        <li><a class="mega__suelto" href="{p}actividades/"{ac}>Actividades</a></li>
        <li>
          <details name="mega">
            <summary{aa}>Alquiler de salas</summary>
            <div class="mega__panel">
              <div class="ancho mega__dentro">
                <div class="mega__guia">
                  <a class="mega__titulo" href="{p}coworking/">Alquiler de salas</a>
                  <p>Sesiones sueltas desde 9&nbsp;€. Salas desde 169&nbsp;€ al mes.</p>
                  <ul class="mega__enlaces">
                    <li><a href="{p}coworking/">En Lugo</a></li>
                    <li><a href="{p}coworking/coruna/">En A Coruña</a></li>
                    <li><a href="{p}coworking/tarifas/">Tarifas</a></li>
                    <li><a href="{p}coworking/#beneficios">Beneficios de compartir</a></li>
                  </ul>
                </div>
                <div>
                  <ul class="mega__puertas">
{puertas}                  </ul>
                  <p class="mega__pie">Cinco salas en Lugo, de la más recogida a la más amplia, y una en A Coruña. <a href="{p}salas/">Ver las salas</a></p>
                </div>
              </div>
            </div>
          </details>
        </li>
        <li><a class="mega__suelto" href="{contacto}">Contacto</a></li>
        <li class="mega__redes">
          <a class="mega__telefono" href="tel:+34644632663">644 63 26 63</a>
          <a href="https://wa.me/+34644632663" target="_blank" rel="noopener" aria-label="WhatsApp"><svg class="ico"><use href="#i-wa"/></svg></a>
          <a href="https://www.instagram.com/espacioteots/" target="_blank" rel="noopener" aria-label="Instagram"><svg class="ico"><use href="#i-ig"/></svg></a>
          <a href="https://www.facebook.com/espacioteots" target="_blank" rel="noopener" aria-label="Facebook"><svg class="ico"><use href="#i-fb"/></svg></a>
        </li>
      </ul>
    </nav>'''


def main(docs):
    hechas = 0
    for raiz, carpetas, archivos in os.walk(docs):
        carpetas[:] = [c for c in carpetas if not c.startswith('wp-')]
        if 'index.html' not in archivos:
            continue
        f = os.path.join(raiz, 'index.html')
        h = open(f, encoding='utf-8').read()
        if '<header class="cabecera">' not in h:
            continue  # redirecciones y páginas sin cabecera
        rel = os.path.relpath(raiz, docs).replace(os.sep, '/')
        rel = '' if rel == '.' else rel + '/'
        p = '../' * rel.count('/')
        if rel.startswith(('coworking/', 'salas/')):
            actual = 'alquiler'
        elif rel.startswith('actividades/'):
            actual = 'actividades'
        elif rel in ('', 'aviso-legal/', 'politica-de-privacidad/'):
            actual = ''
        else:
            actual = 'terapias'
        if re.search(r'\sid="contacto"', h):
            contacto = '#contacto'
        elif re.search(r'\sid="cita"', h):
            contacto = '#cita'
        else:
            contacto = (p or './') + '#contacto'
        cab = h[h.index('<header class="cabecera">'):h.index('</header>')]
        nav = re.search(r'<nav class="(?:menu|mega)"[^>]*>.*?</nav>', cab, flags=re.S)
        if not nav:
            print('SIN MENÚ', f)
            continue
        nueva = cab.replace(nav.group(0), menu(p, actual, contacto), 1)
        h2 = h.replace(cab, nueva, 1)
        # La lista de perfiles encendidos tiene que cargarse en todas las páginas:
        # así el menú deja de enseñar a quien esté en false en perfiles/activos.js.
        if 'perfiles/activos.js' not in h2:
            h2 = re.sub(r'(<script src="[^"]*diseno/teots\.js)', f'<script src="{p}perfiles/activos.js"></script>\n\\1', h2, count=1)
        if h2 != h:
            open(f, 'w', encoding='utf-8').write(h2)
        hechas += 1
        print(f'{rel or "/":34} {actual or "-":9} contacto → {contacto}')
    print(hechas, 'páginas con el megamenú')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'docs')
