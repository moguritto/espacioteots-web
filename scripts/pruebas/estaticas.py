#!/usr/bin/env python3
"""Pruebas estáticas de la web (carpeta docs/), sin dependencias externas.

Uso:  python3 -I scripts/pruebas/estaticas.py            (desde la raíz del repo)
      python3 -I scripts/pruebas/estaticas.py --todo    (también avisos menores)

Comprueba en cada página .html de docs/:
  · que el HTML se pueda leer y que lleve <html lang="es…">;
  · que existan los archivos internos enlazados (href, src, srcset) y las anclas (#id);
  · que no haya ids repetidos;
  · que las imágenes tengan alt y los enlaces, un nombre accesible (texto, alt o aria-label);
  · que los enlaces target="_blank" lleven rel="noopener";
y además: que sitemap.xml sea válido y tenga los perfiles activos, que los .json del repo sean válidos y que no queden console.log en el JS propio.

Sale con código 1 si hay errores. Las páginas de la copia de WordPress se revisan con
menos exigencia (solo enlaces internos, lang y JSON), porque son la copia calcada.
"""
import json, os, re, sys
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DOCS = os.path.join(RAIZ, 'docs')
# Páginas escritas a mano (ver DISENO.md): se les exige todo.
A_MANO = {'terapias', 'coworking', 'coworking/tarifas', 'salas', 'manuel-lameiro', 'mari-alves', '404.html'}
TODO = '--todo' in sys.argv

errores, avisos = [], []


class Lector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = None
        self.ids = []
        self.refs = []     # (etiqueta, atributo, valor)
        self.imgs = []
        self.blank = []
        self.en_script = False
        self.scripts = []
        self.abiertos = []   # enlaces <a> abiertos, para ver si tienen nombre accesible
        self.sin_nombre = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'html':
            self.lang = a.get('lang')
        if a.get('id'):
            self.ids.append(a['id'])
        if tag == 'a' and a.get('name'):
            self.ids.append(a['name'])
        for at in ('href', 'src', 'poster', 'data-src'):
            if a.get(at):
                self.refs.append((tag, at, a[at]))
        for at in ('srcset', 'data-srcset'):
            if a.get(at):
                for trozo in a[at].split(','):
                    url = trozo.strip().split(' ')[0]
                    if url:
                        self.refs.append((tag, at, url))
        if tag == 'img':
            self.imgs.append(a)
            if self.abiertos:
                self.abiertos[-1]['texto'] += a.get('alt') or ''
        if tag == 'a' and a.get('href'):
            oculto = a.get('aria-hidden') == 'true' or a.get('tabindex') == '-1'
            nombre = (a.get('aria-label') or a.get('title') or '') + ('x' if oculto else '')
            self.abiertos.append({'href': a['href'], 'texto': nombre})
        elif self.abiertos and a.get('aria-label'):
            self.abiertos[-1]['texto'] += a['aria-label']
        if tag == 'a' and a.get('target') == '_blank':
            rel = (a.get('rel') or '').split()
            if 'noopener' not in rel and 'noreferrer' not in rel:
                self.blank.append(a.get('href'))
        self.en_script = tag == 'script' and a.get('type') in (None, '', 'text/javascript', 'module')

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag == 'a' and self.abiertos:
            self.handle_endtag('a')

    def handle_endtag(self, tag):
        if tag == 'script':
            self.en_script = False
        if tag == 'a' and self.abiertos:
            enlace = self.abiertos.pop()
            if not enlace['texto'].strip():
                self.sin_nombre.append(enlace['href'])

    def handle_data(self, d):
        if self.en_script:
            self.scripts.append(d)
        elif self.abiertos:
            self.abiertos[-1]['texto'] += d


def es_externo(url):
    return bool(re.match(r'^([a-z][a-z0-9+.-]*:|//)', url, re.I))


def destino(pagina, url):
    """Ruta en disco de una referencia relativa desde una página de docs/."""
    partes = urlsplit(url)
    ruta = unquote(partes.path)
    if ruta.startswith('/'):
        # absoluta: en producción la raíz es docs/ (dominio) o /espacioteots-web/ (pruebas)
        ruta = ruta[len('/espacioteots-web'):] if ruta.startswith('/espacioteots-web/') else ruta
        base = os.path.join(DOCS, ruta.lstrip('/'))
    else:
        base = os.path.normpath(os.path.join(os.path.dirname(pagina), ruta))
    if os.path.isdir(base):
        base = os.path.join(base, 'index.html')
    return base, partes.fragment


cache_ids = {}


def ids_de(fichero):
    if fichero not in cache_ids:
        l = Lector()
        try:
            l.feed(open(fichero, encoding='utf-8', errors='replace').read())
        except Exception:
            pass
        cache_ids[fichero] = set(l.ids)
    return cache_ids[fichero]


def nombre(pagina):
    rel = os.path.relpath(pagina, DOCS)
    return rel[:-len('/index.html')] if rel.endswith('/index.html') else rel


def revisar_pagina(pagina):
    rel = os.path.relpath(pagina, DOCS)
    clave = nombre(pagina)
    a_mano = clave in A_MANO
    texto = open(pagina, encoding='utf-8', errors='strict').read()
    l = Lector()
    try:
        l.feed(texto)
        l.close()
    except Exception as e:  # noqa
        errores.append(f'{rel}: el HTML no se puede leer ({e})')
        return
    if not (l.lang or '').lower().startswith('es'):
        errores.append(f'{rel}: <html lang> es «{l.lang}», debería empezar por «es»')
    vistos = set()
    for tag, at, url in l.refs:
        if es_externo(url) or url.startswith(('mailto:', 'tel:', 'javascript:', 'data:')):
            continue
        if url.startswith('#'):
            ancla = unquote(url[1:])
            if ancla and ancla not in l.ids and (a_mano or TODO):
                errores.append(f'{rel}: ancla «#{ancla}» sin id en la página')
            continue
        if (url, at) in vistos:
            continue
        vistos.add((url, at))
        fich, ancla = destino(pagina, url)
        if not os.path.exists(fich):
            errores.append(f'{rel}: <{tag} {at}> apunta a «{url}», que no existe')
            continue
        if ancla and fich.endswith('.html') and unquote(ancla) not in ids_de(fich):
            (errores if a_mano else avisos).append(f'{rel}: «{url}» apunta a un ancla que no existe en el destino')
    # Direcciones absolutas al propio dominio (og:image, JSON-LD…): el archivo tiene que estar en docs/
    for m in set(re.findall(r'https:(?:\\/\\/|//)espacioteots\.org(?:\\/|/)([^"\'\s<>]+?\.(?:jpe?g|png|webp|gif|svg|mp4|css|js))', texto)):
        ruta_abs = unquote(m.replace('\\/', '/'))
        if not os.path.exists(os.path.join(DOCS, ruta_abs)):
            errores.append(f'{rel}: https://espacioteots.org/{ruta_abs} no existe en docs/')
    for h in l.sin_nombre:
        errores.append(f'{rel}: enlace sin texto ni aria-label ({h})')
    if a_mano or TODO:
        dup = sorted({i for i in l.ids if l.ids.count(i) > 1})
        if dup:
            (errores if a_mano else avisos).append(f'{rel}: ids repetidos {dup}')
        for img in l.imgs:
            if img.get('alt') is None:
                (errores if a_mano else avisos).append(f'{rel}: imagen sin alt ({img.get("src")})')
            if a_mano and not (img.get('width') and img.get('height')):
                avisos.append(f'{rel}: imagen sin width/height ({img.get("src")})')
        for h in l.blank:
            (errores if a_mano else avisos).append(f'{rel}: target="_blank" sin rel="noopener" ({h})')
        for s in l.scripts:
            if re.search(r'\bconsole\.log\s*\(', s):
                (errores if a_mano else avisos).append(f'{rel}: console.log en un <script> de la página')
    return clave


def revisar_json():
    for base, dirs, files in os.walk(RAIZ):
        dirs[:] = [d for d in dirs if d not in ('.git', 'node_modules', '_OLD')]
        for f in files:
            if f.endswith('.json'):
                p = os.path.join(base, f)
                try:
                    json.load(open(p, encoding='utf-8'))
                except Exception as e:
                    errores.append(f'{os.path.relpath(p, RAIZ)}: JSON no válido ({e})')
    # JSON-LD dentro de las páginas
    for p in paginas():
        t = open(p, encoding='utf-8').read()
        for m in re.finditer(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', t, re.S):
            try:
                json.loads(m.group(1))
            except Exception as e:
                errores.append(f'{os.path.relpath(p, DOCS)}: JSON-LD no válido ({e})')


def revisar_sitemap():
    import xml.etree.ElementTree as ET
    ruta = os.path.join(DOCS, 'sitemap.xml')
    try:
        raiz = ET.parse(ruta).getroot()
    except Exception as e:
        errores.append(f'docs/sitemap.xml: XML no válido ({e})')
        return
    locs = [u.text.strip() for u in raiz.iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
    for u in locs:
        ruta_pg = re.sub(r'^https://espacioteots\.org/', '', u)
        fich = os.path.join(DOCS, ruta_pg, 'index.html')
        if not os.path.isfile(fich):
            errores.append(f'docs/sitemap.xml: {u} no existe en docs/')
        elif 'http-equiv="refresh"' in open(fich, encoding='utf-8').read()[:800]:
            errores.append(f'docs/sitemap.xml: {u} es una redirección, no una página')
    activos = open(os.path.join(DOCS, 'perfiles', 'activos.js'), encoding='utf-8').read()
    for slug in re.findall(r'"([a-z0-9-]+)"\s*:\s*true', activos):
        fich = os.path.join(DOCS, slug, 'index.html')
        if os.path.isfile(fich) and 'http-equiv="refresh"' not in open(fich, encoding='utf-8').read()[:800] \
                and f'https://espacioteots.org/{slug}/' not in locs:
            errores.append(f'docs/sitemap.xml: falta el perfil activo /{slug}/')


def revisar_js_propio():
    for carpeta in ('diseno', 'perfiles'):
        for base, _, files in os.walk(os.path.join(DOCS, carpeta)):
            for f in files:
                if f.endswith('.js'):
                    p = os.path.join(base, f)
                    if re.search(r'\bconsole\.log\s*\(', open(p, encoding='utf-8').read()):
                        errores.append(f'{os.path.relpath(p, RAIZ)}: console.log olvidado')


def paginas():
    for base, dirs, files in os.walk(DOCS):
        dirs[:] = [d for d in dirs if d not in ('wp-content', 'wp-includes')]
        for f in files:
            if f.endswith('.html'):
                yield os.path.join(base, f)


def main():
    n = 0
    for p in sorted(paginas()):
        revisar_pagina(p)
        n += 1
    revisar_json()
    revisar_sitemap()
    revisar_js_propio()
    print(f'Páginas revisadas: {n}')
    if avisos and TODO:
        print(f'\nAvisos ({len(avisos)}):')
        for a in avisos:
            print('  ·', a)
    elif avisos:
        print(f'Avisos menores: {len(avisos)} (verlos con --todo)')
    if errores:
        print(f'\nERRORES ({len(errores)}):')
        for e in errores:
            print('  ✗', e)
        sys.exit(1)
    print('Sin errores.')


if __name__ == '__main__':
    main()
