#!/usr/bin/env bash
# Lanza todas las pruebas de la web:  bash scripts/pruebas/probar.sh
# Necesita Python 3 y, para la parte de navegador, Node con Playwright (Chromium).
set -u
cd "$(dirname "$0")/../.."
fallo=0
echo "== Pruebas estáticas (HTML, enlaces, anclas, JSON, lang, alt, noopener, SEO, contacto, spam)"
python3 -I scripts/pruebas/estaticas.py || fallo=1
echo
if node -e "require('playwright')" 2>/dev/null; then
  echo "== Pruebas en navegador (1280, 768 y 360 px)"
  node scripts/pruebas/navegador.cjs "$@" || fallo=1
else
  echo "== Pruebas en navegador: omitidas (falta Playwright: npm i -g playwright && npx playwright install chromium)"
fi
exit $fallo
