/* Espacio Teots · comportamiento común de todas las páginas.
   Todo es un añadido: sin JavaScript la página se lee entera. */
(function () {
  'use strict';
  var d = document;

  /* 1. Perfiles apagados en /perfiles/activos.js: se ocultan sus tarjetas y sus enlaces. */
  var P = window.PERFILES || {};
  d.querySelectorAll('[data-perfil]').forEach(function (e) {
    if (P[e.getAttribute('data-perfil')] === false) e.hidden = true;
  });

  /* 2. Profesionales: filtro Lugo / A Coruña. Con #coruna en la dirección abre en A Coruña y baja hasta Profesionales. */
  var filtro = d.querySelector('.filtro-ciudad');
  if (filtro) {
    var ver = function (c) {
      filtro.querySelectorAll('button').forEach(function (b) {
        b.setAttribute('aria-pressed', b.dataset.c === c ? 'true' : 'false');
      });
      d.querySelectorAll('[data-ciudad]').forEach(function (e) {
        e.classList.toggle('fuera-ciudad', (' ' + e.getAttribute('data-ciudad') + ' ').indexOf(' ' + c + ' ') < 0);
      });
    };
    filtro.addEventListener('click', function (ev) {
      var b = ev.target.closest('button');
      if (b) ver(b.dataset.c);
    });
    ver(location.hash === '#coruna' ? 'coruna' : 'lugo');
    if (location.hash === '#coruna') { var prof = d.getElementById('profesionales'); if (prof) prof.scrollIntoView(); }
  }

  /* 3. Citas semanales. data-dia: 0 domingo … 4 jueves … 6 sábado. Las horas son de Madrid.
        a) [data-semanal] escribe las próximas fechas y las enlaza a Google Calendar:
           <div data-semanal data-dia="4" data-inicio="19:00" data-fin="20:00" data-titulo="…" data-lugar="…" hidden>
        b) [data-proxima] cambia el texto fijo de su <span data-cuando> («cada jueves») por la próxima fecha
           («hoy» o «el jueves 17 de diciembre»):
           <p data-proxima data-dia="4" data-fin="20:00">… <span data-cuando>cada jueves</span> …</p> */
  var siguiente = function (dia, fin) {
    var m = {};
    new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Madrid', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hour12: false })
      .formatToParts(new Date()).forEach(function (p) { m[p.type] = p.value; });
    var hoy = Date.UTC(+m.year, +m.month - 1, +m.day), f = new Date(hoy);
    var yaPaso = (m.hour + ':' + m.minute) >= fin;
    while (f.getUTCDay() !== dia || (yaPaso && f.getTime() === hoy)) f.setUTCDate(f.getUTCDate() + 1);
    return { fecha: f, esHoy: f.getTime() === hoy };
  };
  d.querySelectorAll('[data-proxima]').forEach(function (caja) {
    try {
      var hueco = caja.querySelector('[data-cuando]');
      if (!hueco) return;
      var s = siguiente(+caja.dataset.dia, caja.dataset.fin);
      hueco.textContent = s.esHoy ? 'hoy' : 'el ' + new Intl.DateTimeFormat('es-ES', { timeZone: 'UTC', weekday: 'long', day: 'numeric', month: 'long' }).format(s.fecha).replace(',', '');
    } catch (e) { /* queda el texto fijo */ }
  });
  d.querySelectorAll('[data-semanal]').forEach(function (caja) {
    try {
      var dia = +caja.dataset.dia, ini = caja.dataset.inicio, fin = caja.dataset.fin, veces = +(caja.dataset.veces || 4);
      var f = siguiente(dia, fin).fecha;
      var dos = function (n) { return (n < 10 ? '0' : '') + n; };
      var texto = new Intl.DateTimeFormat('es-ES', { timeZone: 'UTC', day: 'numeric', month: 'long' });
      var largo = new Intl.DateTimeFormat('es-ES', { timeZone: 'UTC', weekday: 'long', day: 'numeric', month: 'long' });
      var ul = d.createElement('ul');
      for (var i = 0; i < veces; i++, f.setUTCDate(f.getUTCDate() + 7)) {
        var sello = f.getUTCFullYear() + dos(f.getUTCMonth() + 1) + dos(f.getUTCDate());
        var a = d.createElement('a');
        a.href = 'https://www.google.com/calendar/event?action=TEMPLATE' +
          '&text=' + encodeURIComponent(caja.dataset.titulo) +
          '&dates=' + sello + 'T' + ini.replace(':', '') + '00/' + sello + 'T' + fin.replace(':', '') + '00' +
          '&ctz=Europe%2FMadrid&location=' + encodeURIComponent(caja.dataset.lugar || '');
        a.target = '_blank'; a.rel = 'noopener';
        a.textContent = texto.format(f);
        a.setAttribute('aria-label', 'Guardar en Google Calendar: ' + largo.format(f));
        var li = d.createElement('li'); li.appendChild(a); ul.appendChild(li);
      }
      caja.appendChild(ul);
      caja.hidden = false;
    } catch (e) { /* sin fechas: queda el texto fijo */ }
  });

  /* 4. Mapa de Google: se carga solo cuando se pide. */
  d.querySelectorAll('[data-mapa]').forEach(function (boton) {
    boton.addEventListener('click', function () {
      var caja = d.getElementById(boton.getAttribute('aria-controls'));
      if (!caja) return;
      if (!caja.firstChild) {
        var marco = d.createElement('iframe');
        marco.src = boton.dataset.mapa;
        marco.title = boton.dataset.titulo || 'Mapa';
        marco.loading = 'lazy';
        caja.appendChild(marco);
      }
      caja.hidden = false;
      boton.hidden = true;
    });
  });

  /* 5. Pases de fotos (.pase dentro de .pase-caja): flechas y contador. Sin esto se deslizan igual. */
  d.querySelectorAll('.pase').forEach(function (pase) {
    var n = pase.children.length, caja = pase.parentNode;
    if (n < 2 || !caja.classList.contains('pase-caja')) return;
    var suave = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth';
    var cuenta = d.createElement('span'); cuenta.className = 'pase__cuenta'; cuenta.setAttribute('aria-hidden', 'true');
    var flecha = function (clase, texto, puntos, sentido) {
      var b = d.createElement('button'); b.type = 'button'; b.className = 'pase__boton ' + clase; b.setAttribute('aria-label', texto);
      b.innerHTML = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="' + puntos + '"/></svg>';
      b.addEventListener('click', function () { pase.scrollBy({ left: sentido * pase.children[0].getBoundingClientRect().width, behavior: suave }); });
      caja.appendChild(b); return b;
    };
    var antes = flecha('pase__boton--anterior', 'Foto anterior', 'M15 5l-7 7 7 7', -1);
    var despues = flecha('pase__boton--siguiente', 'Foto siguiente', 'M9 5l7 7-7 7', 1);
    caja.appendChild(cuenta);
    var poner = function () {
      var paso = pase.children[0].getBoundingClientRect().width || 1;
      var i = Math.min(n - 1, Math.round(pase.scrollLeft / paso));
      if (pase.scrollLeft + pase.clientWidth >= pase.scrollWidth - 4) i = n - 1;
      cuenta.textContent = (i + 1) + ' / ' + n; antes.disabled = i === 0; despues.disabled = i === n - 1;
    };
    pase.addEventListener('scroll', poner, { passive: true }); poner();
  });

  /* 6. Megamenú. Sin esto, cada apartado se abre y se cierra con un clic (son <details>).
        Aquí: se abre al pasar el ratón, un clic lo deja fijo, Escape o un clic fuera lo cierran
        y, en pantallas pequeñas, el botón «Menú» abre la hoja con todo. */
  var mega = d.querySelector('.mega');
  if (mega) {
    var cab = mega.closest('.cabecera'), boton = mega.querySelector('.mega__boton');
    var apartados = [].slice.call(mega.querySelectorAll('details'));
    var estrecho = window.matchMedia('(max-width:53.75rem)');
    var cerrar = function (menos) {
      apartados.forEach(function (x) { if (x !== menos) { x.open = false; x.fijo = false; } });
    };
    var hoja = function (abrir) {
      if (abrir) { mega.style.setProperty('--mega-alto', cab.offsetHeight + 'px'); mega.setAttribute('data-abierto', ''); }
      else mega.removeAttribute('data-abierto');
      d.documentElement.classList.toggle('mega-abierto', !!abrir);
      if (boton) boton.setAttribute('aria-expanded', abrir ? 'true' : 'false');
    };
    mega.classList.add('mega--js');
    apartados.forEach(function (x) {
      var espera, titulo = x.querySelector('summary');
      x.addEventListener('toggle', function () { if (x.open) cerrar(x); });
      x.addEventListener('pointerenter', function (ev) {
        if (ev.pointerType !== 'mouse' || estrecho.matches) return;
        clearTimeout(espera);
        espera = setTimeout(function () { if (!x.open) { x.open = true; x.fijo = false; } }, 80);
      });
      x.addEventListener('pointerleave', function (ev) {
        if (ev.pointerType !== 'mouse' || estrecho.matches) return;
        clearTimeout(espera);
        espera = setTimeout(function () { if (!x.fijo) x.open = false; }, 240);
      });
      /* Con ratón, el clic sobre un apartado ya abierto por el paso del ratón lo deja fijo en vez de cerrarlo. */
      titulo.addEventListener('click', function (ev) {
        if (estrecho.matches || ev.detail === 0) return;
        clearTimeout(espera);
        if (x.open && !x.fijo) { ev.preventDefault(); x.fijo = true; }
        else if (!x.open) x.fijo = true;
      });
      x.addEventListener('focusout', function (ev) {
        if (estrecho.matches || x.fijo) return;
        if (ev.relatedTarget && !x.contains(ev.relatedTarget)) x.open = false;
      });
    });
    d.addEventListener('click', function (ev) {
      if (!mega.contains(ev.target)) { cerrar(); if (!cab.contains(ev.target)) hoja(false); }
      else if (ev.target.closest('a')) { cerrar(); hoja(false); }
    });
    d.addEventListener('keydown', function (ev) {
      if (ev.key !== 'Escape') return;
      var abierto = apartados.filter(function (x) { return x.open; })[0];
      if (abierto) { cerrar(); abierto.querySelector('summary').focus(); }
      else if (mega.hasAttribute('data-abierto')) { hoja(false); if (boton) boton.focus(); }
    });
    if (boton) {
      boton.hidden = false;
      boton.addEventListener('click', function () { cerrar(); hoja(!mega.hasAttribute('data-abierto')); });
    }
    var alCambiar = function () { cerrar(); hoja(false); };
    if (estrecho.addEventListener) estrecho.addEventListener('change', alCambiar); else if (estrecho.addListener) estrecho.addListener(alCambiar);
  }
})();
