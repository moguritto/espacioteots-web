// Prueba en navegador (Chromium con Playwright) de las páginas principales.
// Uso (desde la raíz del repo):  node scripts/pruebas/navegador.cjs  [carpeta-capturas]
// Levanta un servidor local solo en 127.0.0.1, abre cada página en escritorio y en móvil y falla si:
//   · algún archivo propio de la web da error (404…);
//   · la página lanza errores de JavaScript;
//   · una página se sale por los lados (scroll horizontal) a 360, 768 o 1280 px de ancho;
//   · en las portadas hechas a mano, los rayos del amanecer tapan el texto o los botones.
// Las peticiones a otros dominios (Google Maps, YouTube…) se bloquean: la prueba no depende de Internet.
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');

const DOCS = path.join(__dirname, '..', '..', 'docs');
const PUERTO = 8097;
const CAPTURAS = process.argv[2];
const A_MANO = ['terapias/', 'coworking/', 'coworking/tarifas/', 'salas/', 'manuel-lameiro/', 'mari-alves/', '404.html'];
const COPIA = ['', 'aviso-legal/', 'politica-de-privacidad/', 'rocio-quinteiro/', 'elisabet-ros/', 'hayat-lanouar/', 'lucia-martinez/', 'tarifas-2026-manuel/'];
const TIPOS = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'application/javascript', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf', '.mp4': 'video/mp4', '.gif': 'image/gif', '.json': 'application/json', '.ico': 'image/x-icon' };

const servidor = http.createServer((q, r) => {
  let ruta = decodeURIComponent(q.url.split('?')[0]);
  let p = path.normalize(path.join(DOCS, ruta));
  if (!p.startsWith(DOCS)) { r.writeHead(403); return r.end(); }
  if (fs.existsSync(p) && fs.statSync(p).isDirectory()) p = path.join(p, 'index.html');
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': TIPOS[path.extname(p).toLowerCase()] || 'application/octet-stream' });
  fs.createReadStream(p).pipe(r);
}).listen(PUERTO, '127.0.0.1');

(async () => {
  const base = `http://127.0.0.1:${PUERTO}/`;
  const nav = await chromium.launch();
  const fallos = [];
  for (const [ancho, alto, modo] of [[1280, 800, 'escritorio'], [768, 1024, 'tableta'], [360, 740, 'movil']]) {
    const tactil = modo !== 'escritorio';
    const ctx = await nav.newContext({ viewport: { width: ancho, height: alto }, isMobile: tactil, hasTouch: tactil });
    await ctx.route(u => !u.href.startsWith(base), ruta => ruta.abort());
    for (const pg of [...A_MANO, ...COPIA]) {
      const p = await ctx.newPage();
      const nombre = `${modo} /${pg}`;
      p.on('response', r => { if (r.status() >= 400 && r.url().startsWith(base) && !r.url().endsWith('/404.html')) fallos.push(`${nombre}: ${r.status()} ${decodeURIComponent(r.url().slice(base.length - 1))}`); });
      p.on('pageerror', e => fallos.push(`${nombre}: error de JavaScript: ${String(e).slice(0, 160)}`));
      await p.goto(base + pg, { waitUntil: 'load', timeout: 60000 }).catch(e => fallos.push(`${nombre}: no carga (${e.message.slice(0, 80)})`));
      await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 700) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); } window.scrollTo(0, 0); }).catch(() => {});
      await p.waitForTimeout(400);
      const sobra = await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
      if (sobra > 1) fallos.push(`${nombre}: se sale ${sobra}px por la derecha a ${ancho}px`);
      const tapados = await p.evaluate(() => {
        const sol = document.querySelector('.amanecer'), texto = document.querySelector('.portada__texto');
        if (!sol || !texto) return [];
        const rayos = [...sol.querySelectorAll('line')].map(l => l.getBoundingClientRect());
        return [...texto.querySelectorAll('a, p, h1')].filter(e => {
          const c = e.getBoundingClientRect();
          return rayos.some(r => r.left < c.right && r.right > c.left && r.top < c.bottom && r.bottom > c.top);
        }).map(e => e.textContent.trim().slice(0, 30));
      });
      if (tapados.length) fallos.push(`${nombre}: los rayos del amanecer tapan «${tapados.join('», «')}» a ${ancho}px`);
      if (CAPTURAS) { fs.mkdirSync(CAPTURAS, { recursive: true }); await p.screenshot({ path: path.join(CAPTURAS, `${modo}_${(pg || 'inicio').replace(/\//g, '_')}.png`), fullPage: true }); }
      await p.close();
    }
    await ctx.close();
  }
  await nav.close(); servidor.close();
  const unicos = [...new Set(fallos)];
  console.log(`Páginas probadas: ${A_MANO.length + COPIA.length} (a 1280, 768 y 360 px)`);
  if (unicos.length) { console.log(`\nFALLOS (${unicos.length}):`); unicos.forEach(f => console.log('  ✗ ' + f)); process.exit(1); }
  console.log('Sin fallos.');
})();
