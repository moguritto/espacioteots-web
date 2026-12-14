"""Comprueba docs/_redirects: formato, orígenes repetidos y destinos internos que existan.

Uso: python3 -I scripts/redirecciones/comprobar.py docs
Además avisa si una carpeta «Redirigiendo…» de docs/ no tiene su línea en _redirects
(así GitHub Pages y Cloudflare Pages llevan al mismo sitio).
"""
import os
import re
import sys

raiz = sys.argv[1] if len(sys.argv) > 1 else "docs"
fallos, avisos, origenes = [], [], {}
with open(os.path.join(raiz, "_redirects"), encoding="utf-8") as f:
    for n, linea in enumerate(f, 1):
        linea = linea.strip()
        if not linea or linea.startswith("#"):
            continue
        partes = linea.split()
        if len(partes) != 3 or partes[2] not in {"301", "302"}:
            fallos.append(f"línea {n}: formato «origen destino 301»: {linea}")
            continue
        origen, destino, _ = partes
        if origen in origenes:
            fallos.append(f"línea {n}: {origen} repetido (ya en la línea {origenes[origen]})")
        origenes[origen] = n
        if destino.startswith("http"):
            continue
        ruta = destino.split("#")[0].lstrip("/")
        archivo = os.path.join(raiz, ruta, "index.html") if ruta.endswith("/") or not ruta else os.path.join(raiz, ruta)
        if not os.path.isfile(archivo):
            fallos.append(f"línea {n}: el destino {destino} no existe en {raiz}/")
        elif "Redirigiendo" in open(archivo, encoding="utf-8").read(2000):
            fallos.append(f"línea {n}: el destino {destino} es otra redirección (cadena)")

for carpeta, _, archivos in os.walk(raiz):
    if "index.html" in archivos:
        texto = open(os.path.join(carpeta, "index.html"), encoding="utf-8").read(600)
        if "<title>Redirigiendo" in texto:
            ruta = "/" + os.path.relpath(carpeta, raiz).replace(os.sep, "/") + "/"
            if ruta not in origenes and not any(o.endswith("*") and ruta.startswith(o[:-1]) for o in origenes):
                avisos.append(f"{ruta} redirige en GitHub Pages pero no está en _redirects")

for a in avisos:
    print("AVISO:", a)
for x in fallos:
    print("FALLO:", x)
print(f"{len(origenes)} reglas, {len(fallos)} fallos, {len(avisos)} avisos")
sys.exit(1 if fallos else 0)
