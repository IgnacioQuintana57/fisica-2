/* Portal de estudio de Física II — app sin dependencias (salvo marked para los .md) */
(function () {
  "use strict";
  var $ = function (s, el) { return (el || document).querySelector(s); };
  var view = $("#view"), crumbs = $("#crumbs"), baract = $("#baract");
  var EXAM = new Date("2026-12-17T09:00:00");
  var FILES = [], BYPATH = {}, VIDEOS = [], PLAN = null, PROG = { plan: {}, guia: {} };
  var LS_REC = "f2-portal-recientes", LS_POS = "f2-portal-audio-pos";

  // ---------- utilidades ----------
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function ext(p) { var m = /\.([a-z0-9]+)$/i.exec(p); return m ? m[1].toLowerCase() : ""; }
  function base(p) { return p.split("/").pop(); }
  function dir(p) { return p.split("/").slice(0, -1).join("/"); }
  function url(p) { return p.split("/").map(encodeURIComponent).join("/"); }
  function nice(p) {
    var b = base(p).replace(/\.[^.]+$/, "");
    if (b === "index" || b === "README") b = base(dir(p)) + (b === "README" ? " · README" : "");
    b = b.replace(/[-_]+/g, " ").replace(/\s+/g, " ").trim();
    return b.charAt(0).toUpperCase() + b.slice(1);
  }
  function size(n) { return n > 1048576 ? (n / 1048576).toFixed(n > 1e7 ? 0 : 1) + " MB" : Math.max(1, Math.round(n / 1024)) + " KB"; }
  function ls(k, v) { try { if (v === undefined) return JSON.parse(localStorage.getItem(k) || "null"); localStorage.setItem(k, JSON.stringify(v)); } catch (e) { return null; } }
  function isoToday() { var d = new Date(); return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }
  function daysLeft() { return Math.ceil((EXAM - new Date()) / 86400000); }
  function hrefFile(p) { return "#/ver?f=" + encodeURIComponent(p); }

  function fileRow(p, label, sub) {
    var f = BYPATH[p], e = ext(p);
    if (!f) return '<div class="file" title="No está en el repo"><span class="ty">—</span><span class="nm"><b>' + esc(label || nice(p)) + '</b><span>falta: ' + esc(p) + '</span></span><span></span></div>';
    var href = e === "mp3" ? "#" : hrefFile(p);
    return '<a class="file" href="' + href + '"' + (e === "mp3" ? ' data-play="' + esc(p) + '"' : "") + '><span class="ty ' + e + '">' + e + '</span><span class="nm"><b>' + esc(label || nice(p)) + '</b><span>' + esc(sub || dir(p)) + '</span></span><span class="sz">' + size(f.size) + '</span></a>';
  }
  function fileList(paths) { return paths.length ? '<div class="files">' + paths.map(function (p) { return fileRow(p); }).join("") + '</div>' : '<p class="empty">Nada todavía.</p>'; }
  function vidRow(v) {
    return '<a class="vid" href="' + esc(v.url) + '" target="_blank" rel="noopener"><span class="ty">▶</span><span class="nm"><b>' + esc(v.titulo) + '</b><span>' + esc(v.fuente) + '</span></span><span class="sz">Drive ↗</span></a>';
  }
  function setCrumbs(parts) {
    crumbs.innerHTML = parts.map(function (p, i) { return i === parts.length - 1 ? "<b>" + esc(p[0]) + "</b>" : '<a href="' + p[1] + '">' + esc(p[0]) + "</a>"; }).join(" / ");
  }
  function page(html, full) {
    view.classList.toggle("full", !!full);
    view.innerHTML = full ? html : '<div class="page">' + html + '</div>';
    view.scrollTop = 0;
  }

  // ---------- datos ----------
  function loadManifest() {
    return F2Store.ready().then(function (st) { if (st.mode === "github") throw 0; return fetch("api/manifest", { cache: "no-store" }); }).then(function (r) { if (!r.ok) throw 0; return r.json(); })
      .catch(function () { return fetch("portal/files.json", { cache: "no-store" }).then(function (r) { return r.json(); }); })
      .then(function (list) {
      FILES = list.filter(function (f) { return !/^portal\//.test(f.path) && !/^progreso\//.test(f.path) && f.path !== "package.json" && !/\/media\/(?!podcast\/)/.test(f.path); })
        .sort(function (a, b) { return a.path.localeCompare(b.path, "es", { numeric: true }); });
      BYPATH = {}; list.forEach(function (f) { BYPATH[f.path] = f; });
    });
  }
  function loadProgress() {
    return Promise.all([
      F2Store.read("plan").catch(function () { return {}; }),
      F2Store.read("unidad-01-02").catch(function () { return {}; })
    ]).then(function (r) { PROG.plan = r[0] || {}; PROG.guia = r[1] || {}; renderSideFoot(); });
  }
  // Lee el calendario y el programa directamente del plan (guia-de-estudio/plan/index.html),
  // así hay una sola fuente de verdad.
  function loadPlan() {
    return fetch("guia-de-estudio/plan/index.html", { cache: "no-store" }).then(function (r) { return r.text(); }).then(function (t) {
      var a = t.indexOf("var UNITS = ["), b = t.indexOf("var state = {}");
      if (a < 0 || b < 0) return;
      try { PLAN = new Function(t.slice(a, b) + "\nreturn {UNITS: UNITS, PTYPES: PTYPES, LABS: LABS, DAYS: DAYS};")(); } catch (e) { console.warn("No pude leer el plan", e); }
    }).catch(function () {});
  }
  // Videos de 07-clases-grabadas/INDICE-VIDEOS.md, por unidad del programa 2005.
  var PRACT_ROM = { 1: "I", 2: "I", 3: "I", 4: "II", 5: "III", 6: "III", 7: "V", 8: "V", 9: "VI", 10: "VII", 11: "VIII", 12: "VIII", 13: "VIII" };
  function loadVideos() {
    return fetch(url("07-clases-grabadas/INDICE-VIDEOS.md")).then(function (r) { return r.text(); }).then(function (t) {
      var sec = "", sub = "";
      t.split("\n").forEach(function (line) {
        var h = /^##\s+(.*)/.exec(line); if (h && !/^###/.test(line)) { sec = h[1].replace(/[⭐✅]/g, "").trim(); sub = ""; return; }
        var h3 = /^###\s+(.*)/.exec(line); if (h3) { sub = h3[1].trim(); return; }
        if (!/^\|/.test(line)) return;
        var cells = line.split("|").slice(1, -1).map(function (c) { return c.trim(); });
        var link = /\[([^\]]*)\]\((https?:[^)]+)\)/.exec(cells[cells.length - 1] || "");
        if (!link) return;
        var rom = /^(I|II|III|IV|V|VI|VII|VIII|IX|X|XI|XII)$/.test(cells[0]) ? cells[0] : null;
        if (!rom && /^3\./.test(sec) && /^\d+$/.test(cells[0])) rom = PRACT_ROM[+cells[0]];
        if (!rom) return;
        var titulo = cells.slice(1, -1).filter(function (c) { return c && !/^\d{4}-\d\d-\d\d$/.test(c); }).join(" · ");
        VIDEOS.push({ romano: rom, titulo: titulo, url: link[2], fuente: sec.replace(/^\d+[a-z]?\.\s*/, "") + (sub ? " · " + sub.replace(/,.*$/, "") : "") });
      });
    }).catch(function () {});
  }
  function countDone(obj) { var n = 0; Object.keys(obj || {}).forEach(function (k) { if (obj[k] && obj[k].done) n++; }); return n; }

  // ---------- reproductor fijo (sigue sonando aunque cambies de sección) ----------
  var player = $("#player"), audioEl = null, saveT = 0;
  function play(p, desde) {
    if (audioEl && !player.hidden && desde != null && audioEl.getAttribute("src") === url(p)) { audioEl.currentTime = desde; audioEl.play(); return; }
    player.hidden = false;
    player.innerHTML = '<div class="pt"><span>🎧</span><b>' + esc(nice(p)) + '</b><button type="button" aria-label="Cerrar reproductor">✕</button></div><audio controls autoplay preload="metadata" src="' + url(p) + '"></audio>';
    audioEl = $("audio", player);
    var pos = (ls(LS_POS) || {})[p];
    audioEl.addEventListener("loadedmetadata", function () { var t = desde != null ? desde : pos; if (t && t < audioEl.duration - 5) audioEl.currentTime = t; });
    audioEl.addEventListener("timeupdate", function () {
      if (Date.now() - saveT < 3000) return; saveT = Date.now();
      var all = ls(LS_POS) || {}; all[p] = audioEl.currentTime; ls(LS_POS, all);
    });
    document.body.classList.add("playing");
    $("button", player).onclick = function () { audioEl.pause(); player.hidden = true; player.innerHTML = ""; document.body.classList.remove("playing"); };
    pushRecent(p);
  }
  document.addEventListener("click", function (e) {
    var a = e.target.closest("[data-play]");
    if (a) { e.preventDefault(); var d = a.getAttribute("data-desde"); play(a.getAttribute("data-play"), d == null ? null : +d); }
  });

  function pushRecent(p) {
    var r = (ls(LS_REC) || []).filter(function (x) { return x !== p; });
    r.unshift(p); ls(LS_REC, r.slice(0, 8));
  }

  // ---------- vistas ----------
  var DN = ["domingo", "lunes", "martes", "miércoles", "jueves", "viernes", "sábado"];
  var KIND = { sem: "Semana · 18 a 21:30", finde: "Finde · dos turnos", feriado: "Feriado · dos turnos", sim: "Simulacro", mesa: "1ra mesa (no vas)", previa: "Previa · pedí el día si podés", exam: "Examen" };

  function info(code) {
    if (!PLAN) return code;
    var r = null;
    PLAN.UNITS.forEach(function (u) { u[3].forEach(function (it) { if (it[0] === code) r = it[1].split(". ")[0].replace(/\.$/, ""); }); });
    PLAN.PTYPES.forEach(function (p) { if (p[0] === code) r = p[1]; });
    return r || code;
  }
  function unitOf(spec) {
    var t = spec[0], v = spec.slice(2);
    if (t === "t" || t === "c") return v.split(".")[0];
    if (t === "p") { var p = (PLAN.PTYPES.filter(function (x) { return x[0] === v; })[0] || [])[2] || ""; var m = /U(\w+)/.exec(p); return m && m[1]; }
    if (t === "l") { var l = (PLAN.LABS.filter(function (x) { return x[0] === v; })[0] || [])[2] || ""; var n = /U(\w+)|^(A)$/.exec(l); return n && (n[1] || n[2]); }
    return null;
  }
  function dayCard(d) {
    var dt = new Date(d[0] + "T12:00:00"), i = 0, body = "";
    var prog = (PROG.plan.progreso || {});
    if (d[4]) body += '<div class="dnote">' + esc(d[4]) + '</div>';
    d[3].forEach(function (b) {
      body += '<div class="blk"><div class="tm">' + esc(b[0]) + '<b>' + esc(b[1]) + '</b></div><div>' + b[2].map(function (sp) {
        var t = sp[0], v = sp.slice(2), key, tag = "", txt;
        if (t === "t") { key = "t-" + v; tag = "Teoría " + v; txt = info(v); }
        else if (t === "c") { key = "c-" + v; tag = "Coloquio " + v; txt = "Lo explico en voz alta: " + info(v); }
        else if (t === "p") { key = "p-" + v; tag = "Práctico " + v; txt = info(v); }
        else if (t === "l") { key = "l-" + v; tag = "Lab " + v; txt = "Ficha: " + ((PLAN.LABS.filter(function (x) { return x[0] === v; })[0] || [])[1] || v); }
        else { key = "x-" + d[0] + "-" + i; txt = v; }
        i++;
        var on = prog[key] && prog[key].done, u = t !== "x" ? unitOf(sp) : null;
        return '<label class="it' + (on ? " on" : "") + '"><input type="checkbox" data-key="' + esc(key) + '"' + (on ? " checked" : "") + '><span class="tx">' + (tag ? '<span class="kt">' + esc(tag) + '</span>' : "") + esc(txt) + '</span>' + (u ? '<a class="go" href="#/unidad/' + u + '">material →</a>' : "") + '</label>';
      }).join("") + '</div></div>';
    });
    var cls = d[1];
    return '<div class="card day ' + cls + '"><div class="dhead"><div><div class="eyebrow">' + DN[dt.getDay()] + " " + dt.getDate() + "/" + (dt.getMonth() + 1) + " · " + esc(KIND[cls] || "") + '</div><h2 style="margin-top:4px">' + esc(d[2]) + '</h2></div><div class="daynav"><button class="btn" data-dmove="-1">← anterior</button><button class="btn" data-dmove="1">siguiente →</button></div></div>' + body + '</div>';
  }

  var dayOffset = 0;
  function vHoy() {
    setCrumbs([["Hoy"]]);
    var left = daysLeft(), dl = PLAN ? PLAN.DAYS : [];
    var today = isoToday(), idx = dl.findIndex(function (d) { return d[0] === today; });
    if (idx < 0) idx = dl.findIndex(function (d) { return d[0] > today; });
    if (idx < 0) idx = dl.length - 1;
    var di = Math.min(Math.max(idx + dayOffset, 0), dl.length - 1);
    var keysTotal = 0, keysDone = 0;
    if (PLAN) {
      var prog = PROG.plan.progreso || {};
      PLAN.UNITS.forEach(function (u) { u[3].forEach(function (it) { keysTotal += 2; if (prog["t-" + it[0]]) keysDone++; if (prog["c-" + it[0]]) keysDone++; }); });
      PLAN.PTYPES.forEach(function (p) { keysTotal++; if (prog["p-" + p[0]]) keysDone++; });
      PLAN.LABS.forEach(function (l) { keysTotal++; if (prog["l-" + l[0]]) keysDone++; });
    }
    var pct = keysTotal ? Math.round(keysDone / keysTotal * 100) : 0;
    var guiaN = countDone(PROG.guia.visto);
    var rec = (ls(LS_REC) || []).filter(function (p) { return BYPATH[p]; });

    var h = '<div class="eyebrow">FCEFyN · UNC · Examen libre</div><h1>Física II: lo de hoy</h1>' +
      '<p class="muted" style="max-width:66ch">Todo en un lugar: el plan del día, las guías, las clases, los audios y cada archivo del repo. Lo que tildás acá o en las guías se guarda en <code>progreso/</code> dentro del repo.</p>' +
      '<div class="hero" style="margin-top:16px"><div class="card count"><div class="big">' + (left > 0 ? left : 0) + '</div><div class="lbl">' + (left > 0 ? "días para el jueves 17/12" : "¡Es hoy!") + '</div>' +
      '<div class="stages"><span>1 · Lab escrito</span><span>2 · Práctico (5)</span><span>3 · Coloquio (3)</span></div></div>' +
      '<div class="grid g2"><div class="card"><div class="big">' + pct + '%</div><div class="lbl">Programa · ' + keysDone + '/' + keysTotal + '</div><div class="bar8"><i style="width:' + pct + '%"></i></div></div>' +
      '<div class="card"><div class="big">' + guiaN + '</div><div class="lbl">Vistos en guía U1–2</div><div style="margin-top:10px"><a class="btn" href="#/guia/unidad-01-02">Abrir guía</a></div></div></div></div>';

    h += '<div class="sec">' + (dl.length ? dayCard(dl[di]) : '<p class="empty">No pude leer el calendario del plan.</p>') + '</div>';

    h += '<div class="sec grid g2"><div class="card"><h3>Seguir donde dejaste</h3>' + (rec.length ? '<div class="files">' + rec.map(function (p) { return fileRow(p); }).join("") + '</div>' : '<p class="empty">Lo que abras va a aparecer acá.</p>') + '</div>' +
      '<div class="card"><h3>Atajos</h3><div class="files">' +
      '<a class="file" href="#/plan"><span class="ty html">plan</span><span class="nm"><b>Calendario completo y avance</b><span>Programa, lo que más sale, práctico, lab, repaso</span></span><span></span></a>' +
      '<a class="file" href="#/examen"><span class="ty">exa</span><span class="nm"><b>Parciales, finales y coloquio</b><span>Para los simulacros</span></span><span></span></a>' +
      fileRow(GENERAL.programa, "Programa oficial (plan 2005)") +
      fileRow("01-guias-problemas/cuadernillo-problemas-2025-catedra.pdf", "Cuadernillo 2025 de la cátedra") +
      fileRow("05-teoria/teoria-perez-lucero-lazarte.pdf", "Apunte de Pérez Lucero y Lazarte") +
      '</div></div></div>';
    page(h);
    view.querySelectorAll("[data-dmove]").forEach(function (b) { b.onclick = function () { dayOffset += +b.dataset.dmove; vHoy(); }; });
    view.querySelectorAll(".it input").forEach(function (inp) {
      inp.onchange = function () {
        var key = inp.dataset.key, on = inp.checked;
        inp.closest(".it").classList.toggle("on", on);
        F2Store.write("plan", on ? "set" : "delete", "progreso", key, on ? { done: true, at: new Date().toISOString() } : undefined)
          .then(function (d) { PROG.plan = d; renderSideFoot(); })
          .catch(function () { toast("No se pudo guardar.", true); });
      };
    });
  }

  function frame(src, title, crumb, imprimir) {
    setCrumbs(crumb);
    baract.innerHTML = (imprimir ? '<a class="btn" href="' + src + '#imprimir" target="_blank" rel="noopener" title="Imprimir o guardar como PDF (A4)">🖨️ PDF A4</a> ' : '') +
      '<a class="btn" href="' + src + '" target="_blank" rel="noopener">Abrir aparte ↗</a>';
    page('<div class="viewer"><iframe src="' + src + '" title="' + esc(title) + '"></iframe></div>', true);
  }
  function guides() { return FILES.filter(function (f) { return /^guia-de-estudio\/[^/]+\/index\.html$/.test(f.path) && !/\/plan\//.test(f.path); }); }

  function vGuias() {
    setCrumbs([["Guías de estudio"]]);
    var g = guides();
    var h = '<h1>Guías de estudio</h1><p class="muted">Las guías propias, tema por tema: teoría → práctico → lab, con los checks de lo que ya viste. Se van sumando a medida que avanzamos con el plan.</p><div class="sec grid g2">';
    h += g.map(function (f) {
      var ns = f.path.split("/")[1];
      var n = ns === "unidad-01-02" ? countDone(PROG.guia.visto) : null;
      return '<a class="card" style="text-decoration:none;color:inherit" href="#/guia/' + ns + '"><div class="eyebrow">Guía</div><h2 style="margin-top:4px">' + esc(nice(ns)) + '</h2><p class="muted" style="margin:0">' + (n !== null ? n + " ítems marcados como vistos" : "Abrir") + '</p></a>';
    }).join("");
    h += '<a class="card" style="text-decoration:none;color:inherit" href="#/plan"><div class="eyebrow">Plan</div><h2 style="margin-top:4px">Plan y avance</h2><p class="muted" style="margin:0">Calendario al 17/12, programa con frecuencias, tipos de problema, labs y repaso diario.</p></a></div>';
    h += '<div class="sec card"><h3>Las que faltan</h3><p class="muted" style="margin:0">Unidades 3 a 12 y Acústica: mientras no tengan guía, cada unidad tiene su página con todo el material (clases, transcripción, prácticos, resoluciones y lab). Entrá desde los números del menú.</p></div>';
    page(h);
  }

  function vUnidad(n) {
    var u = UNIDADES.filter(function (x) { return x.n === n; })[0];
    if (!u) return vHoy();
    setCrumbs([["Unidades", "#/unidad/1"], ["Unidad " + u.n]]);
    var vids = VIDEOS.filter(function (v) { return u.romano.indexOf(v.romano) >= 0; });
    var puntos = PLAN ? (PLAN.UNITS.filter(function (x) { return x[0] === n; })[0] || [null, null, null, []])[3] : [];
    var prog = PROG.plan.progreso || {};
    var idx = UNIDADES.indexOf(u), prev = UNIDADES[idx - 1], next = UNIDADES[idx + 1];

    var h = '<div class="uhead"><div class="unum">' + esc(u.n) + '</div><div><div class="eyebrow">Unidad ' + esc(u.n) + ' · Bloque ' + u.bloque + (u.romano ? " · U" + u.romano.join("/") + " en el programa 2005" : "") + '</div><h1>' + esc(u.titulo) + '</h1></div></div>';
    if (u.nota) h += '<p class="note">' + esc(u.nota) + '</p>';

    // programa con frecuencias y estado
    if (puntos.length) {
      h += '<div class="sec card"><h3>Programa · qué tenés que saber</h3><div class="files">' + puntos.map(function (it) {
        var t = prog["t-" + it[0]], c = prog["c-" + it[0]];
        var f = it[2] ? '<span class="chip' + (it[2] >= 6 ? " hot" : "") + '">' + it[2] + '/42</span>' : '<span class="chip" style="background:none">no salió</span>';
        return '<div class="file" style="grid-template-columns:48px minmax(0,1fr) auto"><span class="mono" style="font-weight:600;color:var(--accent)">' + it[0] + '</span><span class="nm" style="white-space:normal"><span style="font-family:var(--f-body);font-size:15px;color:var(--ink);white-space:normal">' + esc(it[1]) + '</span><span>' + (t ? "✓ estudiado" : "sin estudiar") + (c ? " · ✓ lo explico" : "") + '</span></span>' + f + '</div>';
      }).join("") + '</div><p class="muted" style="font-size:13px;margin:8px 0 0">Los checks se marcan en el <a href="#/plan">plan</a> o en la tarjeta del día. La etiqueta es cuántas veces salió en 42 coloquios.</p></div>';
    }

    if (u.guia) h += '<div class="sec card" style="border-color:var(--ok)"><div style="display:flex;gap:12px;align-items:center;flex-wrap:wrap"><div style="flex:1;min-width:220px"><div class="eyebrow">Guía propia</div><h2 style="margin:4px 0 0">Estudiá esta unidad desde la guía</h2><p class="muted" style="margin:4px 0 0">Teoría con fórmulas explicadas, ejercicios reales con resolución, ficha de lab y checks.</p></div><a class="btn pri" href="#/guia/' + u.guia.split("/")[1] + '">Abrir guía →</a></div></div>';

    if (u.video) h += '<div class="sec card"><h3><span class="ic">▶</span>Video resumen de la unidad</h3>' + [].concat(u.video).map(function (v) { return '<p class="muted" style="margin:10px 0 8px">' + esc(v.texto) + '</p>' + videoPropio(v); }).join("") + '<p style="margin:12px 0 0"><a class="btn" href="#/cortos">Todos los videos cortos →</a></p></div>';

    h += '<div class="sec grid g2">';
    // teoría
    h += '<div class="card col"><h3><span class="ic">①</span>Teoría</h3>';
    if (u.podcast) h += '<div class="lbl" style="margin:4px 0 4px">Podcast</div>' + fileList(u.podcast);
    h += '<div class="lbl" style="margin:10px 0 4px">Clase de Lazarte (transcripción)</div>' + fileList(u.clases);
    h += '<div class="lbl" style="margin:10px 0 4px">Apuntes (para todas las unidades)</div>' + fileList(GENERAL.teoria.slice(0, u.bloque === 1 || +u.n <= 5 ? 4 : 2).concat(GENERAL.teoria.slice(4)));
    if (u.extra) h += '<div class="lbl" style="margin:10px 0 4px">Extra</div>' + fileList(u.extra);
    h += '</div>';
    // videos
    h += '<div class="card col"><h3><span class="ic">▶</span>Clases grabadas</h3>' + (vids.length ? '<div class="files">' + vids.map(vidRow).join("") + '</div>' : '<p class="empty">No hay videos de esta unidad en el índice.</p>') + '<p class="muted" style="font-size:13px;margin:8px 0 0">Se abren en Drive con tu cuenta @mi.unc.edu.ar.</p></div>';
    // práctico
    h += '<div class="card col"><h3><span class="ic">②</span>Práctico</h3>';
    if (u.practicoTipos) h += '<div class="chips" style="margin-bottom:10px">' + u.practicoTipos.map(function (t) { return '<span class="chip">' + esc(t) + '</span>'; }).join("") + '</div>';
    if (u.practico.length) h += '<div class="lbl" style="margin:4px 0 4px">Práctico del intensivo</div>' + fileList(u.practico);
    if (u.resueltos.length) h += '<div class="lbl" style="margin:10px 0 4px">Resueltos</div>' + fileList(u.resueltos);
    h += '<div class="lbl" style="margin:10px 0 4px">Guías generales</div>' + fileList(GENERAL.practico);
    h += '</div>';
    // lab
    h += '<div class="card col"><h3><span class="ic">③</span>Laboratorio</h3>';
    h += u.lab.length ? u.lab.map(function (l) { var on = prog["l-" + l[0]]; return '<div class="labrow"><b>' + l[0] + '</b><span>' + esc(l[1]) + (on ? ' <span class="chip" style="color:var(--ok)">✓ ficha lista</span>' : "") + '</span></div>'; }).join("") : '<p class="empty">Esta unidad no tiene práctica de laboratorio.</p>';
    if (u.labFiles) h += '<div class="lbl" style="margin:10px 0 4px">Consignas e informes</div>' + fileList(u.labFiles);
    else if (u.lab.length) h += '<p class="note">Todavía no hay consignas ni informes de este lab en el repo (ver <a href="' + hrefFile("PENDIENTES.md") + '">pendientes</a>).</p>';
    h += '</div></div>';

    h += '<div class="sec" style="display:flex;justify-content:space-between;gap:8px">' + (prev ? '<a class="btn" href="#/unidad/' + prev.n + '">← Unidad ' + prev.n + '</a>' : "<span></span>") + (next ? '<a class="btn" href="#/unidad/' + next.n + '">Unidad ' + next.n + ' →</a>' : "") + '</div>';
    page(h);
  }

  function vClases() {
    setCrumbs([["Clases"]]);
    var tx = FILES.filter(function (f) { return /^07-clases-grabadas\/transcripciones\/\d/.test(f.path); }).map(function (f) { return f.path; });
    var listados = FILES.filter(function (f) { return /^07-clases-grabadas\/listados\//.test(f.path); }).map(function (f) { return f.path; });
    var bySrc = {};
    VIDEOS.forEach(function (v) { (bySrc[v.fuente] = bySrc[v.fuente] || []).push(v); });
    var h = '<h1>Clases</h1><p class="muted">Transcripciones de las 17 clases de Lazarte (se leen acá, con marcas de tiempo) y los videos de Drive ordenados por fuente. Las unidades van con la numeración del programa 2005.</p>';
    h += '<div class="sec grid g2"><div class="card"><h3>Transcripciones · Lazarte</h3>' + fileList(tx) + '</div><div class="card"><h3>Listados originales</h3>' + fileList(listados) + '<div style="margin-top:10px"><a class="btn" href="' + hrefFile("07-clases-grabadas/INDICE-VIDEOS.md") + '">Ver el índice de videos completo</a></div></div></div>';
    h += '<div class="sec"><h2>Videos en Drive</h2>' + Object.keys(bySrc).map(function (k, i) {
      return '<details class="fold"' + (i === 0 ? " open" : "") + '><summary>' + esc(k) + '<small>' + bySrc[k].length + ' videos</small></summary><div class="inner files">' + bySrc[k].map(function (v) { var c = Object.assign({}, v, { fuente: "Unidad " + v.romano }); return vidRow(c); }).join("") + '</div></details>';
    }).join("") + '</div>';
    page(h);
  }

  // ---------- videos cortos (propios, guia-de-estudio/videos/media) ----------
  function videoPropio(v) {
    var b = url("guia-de-estudio/videos/media/" + v.slug);
    return '<video class="vprop' + (v.ancho ? " ancho" : "") + '" src="' + b + '.mp4" poster="' + b + '.jpg" controls preload="none" playsinline></video>';
  }
  function vCortos() {
    setCrumbs([["Videos cortos"]]);
    var cortos = [], clases = [];
    UNIDADES.forEach(function (u) { [].concat(u.video || []).forEach(function (v) { (v.ancho ? clases : cortos).push({ u: u, v: v }); }); });
    var card = function (x) {
      return '<div class="card vcard">' + videoPropio(x.v) + '<div class="eyebrow" style="margin-top:10px">' + (x.u ? "Unidad " + esc(x.u.n) : "Laboratorio") + '</div><b>' + esc(x.u ? x.u.titulo : x.v.titulo) + '</b><p class="muted">' + esc(x.v.texto) + '</p><a href="' + (x.u ? "#/unidad/" + x.u.n : "#/guia/laboratorio") + '">' + (x.u ? "Ir a la unidad →" : "Ir a las fichas →") + '</a></div>';
    };
    page('<h1>Videos cortos</h1><p class="muted">Todos los videos de repaso en un solo lugar. Lo que aparece en el papelito <b>«Decilo así»</b> es para decirlo o escribirlo tal cual.</p>' + cardPodcast() +
      '<div class="sec"><h2>Laboratorio</h2><div class="vgrid">' + VIDEOS_LAB.map(function (v) { return card({ v: v }); }).join("") + '</div></div>' +
      '<div class="sec"><h2>Unidades · resumen corto</h2><div class="vgrid">' + cortos.map(card).join("") + '</div></div>' +
      '<div class="sec"><h2>Clases completas</h2><p class="muted">Más largas y explicadas desde cero, en formato horizontal.</p><div class="vgrid ancho">' + clases.map(card).join("") + '</div></div>');
  }
  // al darle play a un video se pausan los otros
  document.addEventListener("play", function (e) { document.querySelectorAll("video.vprop").forEach(function (v) { if (v !== e.target) v.pause(); }); }, true);

  // podcast de toda la materia, con un botón por capítulo (window.PODCAST en unidades.js)
  function cardPodcast() {
    var P = window.PODCAST; if (!P) return "";
    var mm = function (t) { return Math.floor(t / 60) + ":" + String(Math.floor(t % 60)).padStart(2, "0"); };
    return '<div class="sec card pod"><div class="eyebrow">Podcast · ' + esc(P.dura) + '</div><h2>' + esc(P.titulo) + '</h2><p class="muted">' + esc(P.texto) + '</p>' +
      '<div class="podbtn"><a class="btn pri" href="#" data-play="' + esc(P.path) + '">▶ Escuchar</a><a class="btn" href="' + url(P.path) + '" download>Descargar MP3</a><a class="btn" href="' + hrefFile(P.guion) + '">Leer el texto</a></div>' +
      '<div class="lbl" style="margin:12px 0 6px">Ir directo a</div><div class="podcap">' + P.caps.map(function (c) { return '<a href="#" data-play="' + esc(P.path) + '" data-desde="' + c[0] + '"><span>' + mm(c[0]) + '</span>' + esc(c[1]) + '</a>'; }).join("") + '</div></div>';
  }

  function vAudios() {
    setCrumbs([["Audios"]]);
    var aud = FILES.filter(function (f) { return /\.(mp3|m4a|wav|ogg)$/i.test(f.path) && f.path !== (window.PODCAST || {}).path; });
    var pos = ls(LS_POS) || {};
    var h = '<h1>Audios</h1><p class="muted">El podcast de cada tema, para escuchar con la guía a mano. El reproductor queda fijo abajo, así podés seguir navegando, y recuerda por dónde ibas.</p>' + cardPodcast() + '<div class="sec">';
    h += aud.length ? aud.map(function (f) {
      var p = pos[f.path];
      return '<div class="aud"><div class="t"><b>' + esc(nice(f.path)) + '</b><span>' + esc(dir(f.path)) + ' · ' + size(f.size) + (p ? " · ibas por el " + Math.floor(p / 60) + ":" + String(Math.floor(p % 60)).padStart(2, "0") : "") + '</span><a class="btn pri" style="margin-left:auto" href="#" data-play="' + esc(f.path) + '">▶ ' + (p ? "Seguir" : "Escuchar") + '</a></div></div>';
    }).join("") : '<p class="empty">No hay audios en el repo todavía.</p>';
    var guiones = FILES.filter(function (f) { return /audios\/guiones\//.test(f.path); }).map(function (f) { return f.path; });
    if (guiones.length) h += '<div class="sec card"><h3>Guiones (el texto de cada episodio)</h3>' + fileList(guiones) + '</div>';
    page(h + '</div>');
  }

  function group(prefix) { return FILES.filter(function (f) { return f.path.indexOf(prefix) === 0; }).map(function (f) { return f.path; }); }
  function vExamen() {
    setCrumbs([["Exámenes y lab"]]);
    var h = '<h1>Exámenes y laboratorio</h1><p class="muted">El libre es en cadena: <b>escrito de lab</b> → <b>práctico de 5 problemas</b> → <b>coloquio de 3 temas</b> (uno por bloque). Acá está lo que hay para practicar cada instancia.</p>';
    h += '<div class="sec grid g3"><div class="card"><div class="eyebrow">1</div><h2>Laboratorio</h2><p class="muted" style="font-size:14px">Objetivo, materiales, procedimiento, gráfico y fórmulas de cada práctica.</p>' + fileList(group("06-laboratorio/")) + '</div>';
    h += '<div class="card"><div class="eyebrow">2</div><h2>Práctico</h2><p style="margin:4px 0 10px"><a class="btn pri" href="#/guia/practico-examenes">Guía: todos los parciales y finales resueltos →</a></p>' + fileList(["guia-de-estudio/practico-examenes/hoja-formulas.pdf"]) + '<div class="lbl" style="margin:10px 0 4px">Finales</div>' + fileList(group("03-parciales/finales/")) + '<div class="lbl" style="margin:10px 0 4px">Parciales prácticos</div>' + fileList(group("03-parciales/practicos/")) + '</div>';
    h += '<div class="card"><div class="eyebrow">3</div><h2>Coloquio</h2>' + fileList(group("04-coloquio/").filter(function (p) { return !/pregunteros|notas-de-companeros/.test(p); })) + '<div class="lbl" style="margin:10px 0 4px">Pregunteros</div>' + fileList(group("04-coloquio/pregunteros/")) + '<div class="lbl" style="margin:10px 0 4px">Notas de compañeros</div>' + fileList(group("04-coloquio/notas-de-companeros/")) + '<div class="lbl" style="margin:10px 0 4px">Parciales teóricos</div>' + fileList(group("03-parciales/teoricos/")) + '</div></div>';
    page(h);
  }

  var FOLDERS = { "00-programa": "Programa", "01-guias-problemas": "Guías de problemas", "02-solucionarios": "Solucionarios", "03-parciales": "Parciales y finales", "04-coloquio": "Coloquio", "05-teoria": "Teoría", "06-laboratorio": "Laboratorio", "07-clases-grabadas": "Clases grabadas", "08-otros": "Otros", "guia-de-estudio": "Guía de estudio" };
  function vArchivos(q) {
    setCrumbs([["Todos los archivos"]]);
    q = (q || "").trim().toLowerCase();
    var norm = function (s) { return s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, ""); };
    var terms = norm(q).split(/\s+/).filter(Boolean);
    var list = FILES.filter(function (f) { var s = norm(f.path); return terms.every(function (t) { return s.indexOf(t) >= 0; }); });
    var groups = {};
    list.forEach(function (f) { var top = f.path.indexOf("/") > 0 ? f.path.split("/")[0] : "(raíz)"; (groups[top] = groups[top] || []).push(f.path); });
    var tot = list.reduce(function (s, f) { return s + f.size; }, 0);
    var h = '<h1>' + (q ? "Buscando “" + esc(q) + "”" : "Todos los archivos") + '</h1><p class="muted">' + list.length + ' archivos · ' + size(tot) + (q ? ' · <a href="#/archivos">ver todo</a>' : " · tocá cualquiera para abrirlo acá mismo") + '</p><div class="sec">';
    h += Object.keys(groups).map(function (g) {
      return '<details class="fold"' + (q || Object.keys(groups).length < 4 ? " open" : "") + '><summary>' + esc(FOLDERS[g] || g) + ' <span class="mono muted" style="font-weight:400;font-size:12px">' + esc(g) + '/</span><small>' + groups[g].length + '</small></summary><div class="inner">' + fileList(groups[g]) + '</div></details>';
    }).join("") || '<p class="empty">No encontré nada con eso.</p>';
    page(h + '</div>');
  }

  function vNotas() {
    setCrumbs([["Índices del repo"]]);
    var docs = ["README.md", "INDICE-ARCHIVOS.md", "07-clases-grabadas/INDICE-VIDEOS.md", "PENDIENTES.md", "PLAN-DE-ESTUDIO.md", "07-clases-grabadas/transcripciones/README.md", "guia-de-estudio/README.md", "guia-de-estudio/audios/README.md"];
    page('<h1>Índices del repo</h1><p class="muted">Los .md del repo: qué hay, de dónde salió cada cosa y qué falta traer.</p><div class="sec card">' + fileList(docs.filter(function (d) { return BYPATH[d]; })) + '</div><p class="note">PLAN-DE-ESTUDIO.md es el plan viejo de 13 días; el vigente es el de <a href="#/plan">Plan y avance</a>.</p>');
  }

  // ---------- visor ----------
  function vVer(p) {
    var f = BYPATH[p], e = ext(p);
    var parts = [["Archivos", "#/archivos"]];
    dir(p).split("/").filter(Boolean).forEach(function (seg, i, arr) { parts.push([seg, "#/archivos?q=" + encodeURIComponent(arr.slice(0, i + 1).join("/"))]); });
    parts.push([base(p)]);
    setCrumbs(parts);
    if (!f) { page('<h1>No encontrado</h1><p class="muted">' + esc(p) + ' no está en el repo.</p>'); return; }
    pushRecent(p);
    baract.innerHTML = '<a class="btn" href="' + url(p) + '" target="_blank" rel="noopener">Abrir aparte ↗</a><a class="btn" href="' + url(p) + '" download>Descargar</a>';
    var src = url(p);
    if (e === "pdf") {
      var simple = usePdfjs();
      baract.insertAdjacentHTML("afterbegin", '<button class="btn" id="pdfMode" title="Cambiar de visor">' + (simple ? "Visor del navegador" : "Visor táctil") + '</button>');
      $("#pdfMode").onclick = function () { ls(LS_PDFMODE, simple ? "nativo" : "propio"); route(); };
      if (simple) pdfView(p);
      else page('<div class="viewer"><iframe src="' + src + '#view=FitH" title="' + esc(base(p)) + '"></iframe></div>', true);
    }
    else if (/^(jpg|jpeg|png|webp|gif|svg)$/.test(e)) page('<div class="viewer media"><img src="' + src + '" alt="' + esc(nice(p)) + '"></div>', true);
    else if (/^(mp4|webm|mov)$/.test(e)) page('<div class="viewer media"><video src="' + src + '" controls preload="metadata"></video></div>', true);
    else if (/^(mp3|m4a|wav|ogg)$/.test(e)) { play(p); page('<div class="viewer media"><p class="muted">Sonando en el reproductor de abajo.</p></div>', true); }
    else if (e === "html") page('<div class="viewer"><iframe src="' + src + '" title="' + esc(base(p)) + '"></iframe></div>', true);
    else if (e === "md" || e === "txt") {
      page('<div class="viewer scroll"><article class="md" id="md"><p class="muted">Cargando…</p></article></div>', true);
      fetch(src).then(function (r) { return r.text(); }).then(function (t) {
        var el = $("#md"); if (!el) return;
        if (e === "txt") { el.innerHTML = '<h1>' + esc(nice(p)) + '</h1><pre style="white-space:pre-wrap">' + esc(t) + '</pre>'; return; }
        el.innerHTML = marked.parse(t);
        el.querySelectorAll("a[href]").forEach(function (a) {
          var href = a.getAttribute("href");
          if (/^(https?:|mailto:)/.test(href)) { a.target = "_blank"; a.rel = "noopener"; return; }
          if (href.charAt(0) === "#") return;
          var target = resolve(dir(p), href.split("#")[0]);
          if (BYPATH[target]) a.setAttribute("href", hrefFile(target));
          else if (FILES.some(function (x) { return x.path.indexOf(target + "/") === 0; })) a.setAttribute("href", "#/archivos?q=" + encodeURIComponent(target));
        });
        el.querySelectorAll("img[src]").forEach(function (img) { var s = img.getAttribute("src"); if (!/^(https?:|data:)/.test(s)) img.src = url(resolve(dir(p), s)); });
        // marcas de tiempo [mm:ss] de las transcripciones, resaltadas
        el.querySelectorAll("p, li").forEach(function (n) { if (/\[\d{1,2}:\d{2}(:\d{2})?\]/.test(n.innerHTML)) n.innerHTML = n.innerHTML.replace(/\[(\d{1,2}:\d{2}(?::\d{2})?)\]/g, '<span class="ts">[$1]</span>'); });
      });
    } else {
      page('<div class="dl card"><h2>' + esc(nice(p)) + '</h2><p class="muted">Los .' + e + ' no se pueden mostrar en el navegador. Descargalo y abrilo con Excel/Word, o abrilo directo desde la carpeta del repo.</p><p class="mono muted" style="font-size:12px">' + esc(p) + '</p><a class="btn pri" href="' + src + '" download>Descargar (' + size(f.size) + ')</a></div>');
    }
  }
  // ---------- visor de PDF propio (pdf.js) ----------
  // En iPad (Safari) un PDF dentro de un iframe muestra solo la primera hoja y en Android se descarga,
  // así que en pantallas táctiles se dibuja página por página, solo las que están a la vista.
  var LS_PDFMODE = "f2-portal-pdf-modo", LS_PDFPAGE = "f2-portal-pdf-pagina", LS_PDFZOOM = "f2-portal-pdf-zoom";
  var pdfjsP = null, curPdf = null;
  function usePdfjs() {
    var m = ls(LS_PDFMODE);
    if (m === "propio") return true;
    if (m === "nativo") return false;
    return window.matchMedia("(pointer: coarse)").matches || /iPad|Android/i.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
  }
  function loadPdfjs() {
    if (!pdfjsP) pdfjsP = new Promise(function (ok, ko) {
      var sc = document.createElement("script");
      sc.src = "portal/vendor/pdfjs/pdf.min.js";
      sc.onload = function () { window.pdfjsLib.GlobalWorkerOptions.workerSrc = new URL("portal/vendor/pdfjs/pdf.worker.min.js", location.href).href; ok(window.pdfjsLib); };
      sc.onerror = function () { pdfjsP = null; ko(new Error("No se pudo cargar el visor de PDF")); };
      document.head.appendChild(sc);
    });
    return pdfjsP;
  }
  function closePdf() {
    if (!curPdf) return;
    try { curPdf.obs && curPdf.obs.disconnect(); curPdf.task && curPdf.task.destroy(); } catch (e) {}
    curPdf = null;
  }
  function pdfView(p) {
    closePdf();
    page('<div class="pdfv"><div class="pdfbar"><button class="btn" data-z="-1" aria-label="Achicar">−</button><button class="btn" data-z="0">Ajustar</button><button class="btn" data-z="1" aria-label="Agrandar">+</button><span class="sp"></span><span>Pág.</span><input id="pdfPg" type="number" inputmode="numeric" min="1" value="1" aria-label="Ir a la página"><span id="pdfN">/ …</span></div><div class="pdfpages" id="pdfPages"><div class="pdfmsg">Abriendo ' + esc(base(p)) + '…</div></div></div>', true);
    var box = $("#pdfPages"), me = { p: p }, zooms = ls(LS_PDFZOOM) || {}, zoom = zooms[p] || 1;
    curPdf = me;
    var pages = [], ratios = [], live = [], N = 0;
    function width() { return Math.max(200, Math.min(box.clientWidth - 24, 1000) * zoom); }
    function sizeAll() {
      var W = width();
      pages.forEach(function (d, i) { d.style.width = W + "px"; d.style.height = W * ratios[i] + "px"; });
    }
    function render(i) {
      var d = pages[i]; if (!d || d.dataset.st) return;
      d.dataset.st = "cargando";
      me.doc.getPage(i + 1).then(function (pg) {
        if (curPdf !== me) return;
        var vp1 = pg.getViewport({ scale: 1 });
        if (Math.abs(vp1.height / vp1.width - ratios[i]) > 0.01) { ratios[i] = vp1.height / vp1.width; d.style.height = width() * ratios[i] + "px"; }
        var dpr = Math.min(window.devicePixelRatio || 1, 2), scale = width() / vp1.width * dpr;
        var vp = pg.getViewport({ scale: scale }), c = document.createElement("canvas");
        c.width = Math.floor(vp.width); c.height = Math.floor(vp.height);
        return pg.render({ canvasContext: c.getContext("2d"), viewport: vp }).promise.then(function () {
          if (curPdf !== me || d.dataset.st !== "cargando") return;
          var old = d.querySelector("canvas"); if (old) old.remove();
          d.insertBefore(c, d.firstChild); d.dataset.st = "listo";
          live.push(i);
          // no tener más de ~10 páginas dibujadas a la vez: la tablet se queda sin memoria con los escaneados
          if (live.length > 10) {
            var c0 = cur();
            live.slice().sort(function (a, b) { return Math.abs(b - c0) - Math.abs(a - c0); })
              .slice(0, live.length - 10).forEach(function (j) { if (Math.abs(j - c0) > 3) unload(j); });
          }
        });
      }).catch(function () { d.dataset.st = ""; });
    }
    function unload(i) { var d = pages[i]; if (!d) return; var c = d.querySelector("canvas"); if (c) { c.width = c.height = 0; c.remove(); } d.dataset.st = ""; live = live.filter(function (x) { return x !== i; }); }
    function cur() {
      var mid = box.scrollTop + box.clientHeight / 3;
      for (var i = 0; i < pages.length; i++) if (pages[i].offsetTop + pages[i].offsetHeight > mid) return i;
      return pages.length - 1;
    }
    function go(i) { i = Math.max(0, Math.min(N - 1, i)); if (pages[i]) box.scrollTop = pages[i].offsetTop - 8; }
    function rezoom(z) {
      var at = cur(); zoom = z; zooms[p] = z; ls(LS_PDFZOOM, zooms);
      live.slice().forEach(unload); sizeAll(); go(at);
    }
    loadPdfjs().then(function (lib) {
      if (curPdf !== me) return;
      me.task = lib.getDocument({ url: url(p), disableAutoFetch: true, disableStream: true, rangeChunkSize: 262144 });
      return me.task.promise;
    }).then(function (doc) {
      if (!doc || curPdf !== me) return;
      me.doc = doc; N = doc.numPages; $("#pdfN").textContent = "/ " + N; $("#pdfPg").max = N;
      return doc.getPage(1).then(function (pg) {
        var vp = pg.getViewport({ scale: 1 }), r = vp.height / vp.width;
        box.innerHTML = "";
        for (var i = 0; i < N; i++) {
          var d = document.createElement("div"); d.className = "pdfpage"; d.dataset.i = i;
          d.innerHTML = '<span class="pn">' + (i + 1) + '</span>';
          box.appendChild(d); pages.push(d); ratios.push(r);
        }
        sizeAll();
        me.obs = new IntersectionObserver(function (ents) {
          ents.forEach(function (en) { if (en.isIntersecting) render(+en.target.dataset.i); });
        }, { root: box, rootMargin: "800px 0px" });
        pages.forEach(function (d) { me.obs.observe(d); });
        var last = (ls(LS_PDFPAGE) || {})[p];
        if (last) go(last - 1);
      });
    }).catch(function (e) {
      if (curPdf !== me) return;
      box.innerHTML = '<div class="pdfmsg">No se pudo abrir el PDF (' + esc(e && e.message || e) + ').<br><br><a class="btn" href="' + url(p) + '" target="_blank" rel="noopener">Abrirlo con el visor del sistema</a></div>';
    });
    var t = 0;
    box.addEventListener("scroll", function () {
      if (t) return;
      t = requestAnimationFrame(function () {
        t = 0; if (!N) return;
        var c = cur() + 1, inp = $("#pdfPg");
        if (inp && document.activeElement !== inp) inp.value = c;
        var all = ls(LS_PDFPAGE) || {}; all[p] = c; ls(LS_PDFPAGE, all);
      });
    }, { passive: true });
    $("#pdfPg").addEventListener("change", function (e) { go(+e.target.value - 1); });
    view.querySelectorAll("[data-z]").forEach(function (b) {
      b.onclick = function () { var z = +b.dataset.z; rezoom(z === 0 ? 1 : Math.max(0.5, Math.min(3, Math.round((zoom + z * 0.25) * 100) / 100))); };
    });
    var rt = 0;
    window.addEventListener("resize", function onR() {
      if (curPdf !== me) { window.removeEventListener("resize", onR); return; }
      clearTimeout(rt); rt = setTimeout(function () { rezoom(zoom); }, 250);
    });
  }

  function resolve(from, rel) {
    var parts = (from ? from.split("/") : []).concat(decodeURIComponent(rel).split("/")), out = [];
    parts.forEach(function (s) { if (!s || s === ".") return; if (s === "..") out.pop(); else out.push(s); });
    return out.join("/");
  }

  // ---------- índice de la guía abierta (barra lateral) ----------
  // Se arma leyendo la estructura de la guía, así sirve para todas las unidades, las de ahora y las que vengan.
  // Cada punto tiene dos tildes: 👁 "lo vi" y ✍ "lo practiqué". Se guardan en el ns "indice", colección = guía.
  var GI = null, giSeq = 0;
  var GI_NAV_ONLY = { mapa: 1, programa: 1, tabla: 1, clases: 1, "mas-practica": 1, repaso: 1 };
  var GI_SEL = 'h4, .feat > h3, .part.todos > .part-h, [data-part="lab"] > .sheet > h3, .sheet > h3';
  var TEX = { "\\mu": "μ", "\\varphi": "φ", "\\phi": "φ", "\\theta": "θ", "\\alpha": "α", "\\beta": "β", "\\varepsilon": "ε", "\\epsilon": "ε",
    "\\rho": "ρ", "\\sigma": "σ", "\\lambda": "λ", "\\omega": "ω", "\\Omega": "Ω", "\\pi": "π", "\\Delta": "Δ", "\\tau": "τ", "\\gg": "≫", "\\ll": "≪",
    "\\cdot": "·", "\\times": "×", "\\infty": "∞", "\\to": "→", "\\approx": "≈", "\\le": "≤", "\\ge": "≥" };
  function tex2txt(s) {
    return s.replace(/\\[()[\]]/g, "").replace(/\\[a-zA-Z]+/g, function (c) { return TEX[c] || ""; })
      .replace(/[{}$]/g, "").replace(/_(\w)/g, "$1").replace(/\s+/g, " ").trim();
  }
  function giSlug(s) { return s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 48); }
  function giClean(el) {
    var c = el.cloneNode(true);
    c.querySelectorAll(".prio, .chip, .src, label, input, button, span.tag, .part-h span, .seen").forEach(function (x) { x.remove(); });
    return tex2txt(c.textContent || "");
  }
  // qué elementos de una sección van al índice (se usa igual sobre el HTML crudo y sobre la guía viva)
  function giPick(sec) {
    if (sec.id === "vf") return [];
    return Array.prototype.filter.call(sec.querySelectorAll(GI_SEL), function (el) {
      if (el.tagName === "H4") return /^\s*\d+\./.test(el.textContent) && !el.closest(".part.todos");
      if (el.matches(".sheet > h3") && !el.matches(".feat > h3, [data-part=\"lab\"] > .sheet > h3")) return sec.id === "coloquio";
      return true;
    });
  }
  function giParse(html) {
    var doc = new DOMParser().parseFromString(html, "text/html"), groups = [];
    doc.querySelectorAll("section.block[id]").forEach(function (sec) {
      var h2 = sec.querySelector(".sec-head h2") || sec.querySelector("h2");
      if (!h2) return;
      var seen = {}, items = giPick(sec).map(function (el, i) {
        var label = giClean(el), pre = el.matches(".feat > h3") ? "Ejercicio · " : el.matches(".part-h") ? "Prácticos · " : "";
        var k = sec.id + "|" + (giSlug(label) || i); while (seen[k]) k += "+"; seen[k] = 1;
        return { key: k, label: pre + label, must: !!el.querySelector(".prio.must"), idx: i };
      });
      var nav = !!GI_NAV_ONLY[sec.id];
      if (items.length === 1) items = [];
      groups.push({ id: sec.id, title: giClean(h2) || sec.id, key: sec.id + "|", items: nav ? [] : items, check: !nav && !items.length, nav: nav });
    });
    return groups;
  }
  function giEntries() {
    var out = [];
    GI.groups.forEach(function (g) { if (g.check) out.push(g); g.items.forEach(function (it) { out.push(it); }); });
    return out;
  }
  function giToggles(key) {
    var d = GI.data[key] || {};
    return '<button type="button" class="tg' + (d.v ? " on" : "") + '" data-tg="v" data-k="' + esc(key) + '" title="Lo vi" aria-label="Lo vi" aria-pressed="' + !!d.v + '">👁</button>' +
      '<button type="button" class="tg p' + (d.p ? " on" : "") + '" data-tg="p" data-k="' + esc(key) + '" title="Lo practiqué" aria-label="Lo practiqué" aria-pressed="' + !!d.p + '">✍</button>';
  }
  function giRender() {
    var box = $("#guideIndex");
    if (!GI || !GI.groups) { box.hidden = true; box.innerHTML = ""; return; }
    var all = giEntries(), nv = 0, np = 0;
    all.forEach(function (e) { var d = GI.data[e.key] || {}; if (d.v) nv++; if (d.p) np++; });
    var pc = function (n) { return all.length ? Math.round(100 * n / all.length) : 0; };
    var hide = ls("f2-gidx-hide"), open = GI.open;
    var h = '<button type="button" class="gidx-t" data-gi="hide"><span>Índice · ' + esc(nice(GI.ns)) + '</span><i>' + (hide ? "▸" : "▾") + '</i></button>';
    if (!hide) {
      h += '<div class="gidx-prog"><div><span>👁 Visto</span><b>' + nv + "/" + all.length + '</b></div><i><s style="width:' + pc(nv) + '%"></s></i>' +
        '<div><span>✍ Practicado</span><b>' + np + "/" + all.length + '</b></div><i class="p"><s style="width:' + pc(np) + '%"></s></i></div>';
      GI.groups.forEach(function (g) {
        var gv = 0, gp = 0, n = g.items.length;
        g.items.forEach(function (it) { var d = GI.data[it.key] || {}; if (d.v) gv++; if (d.p) gp++; });
        var isOpen = !!open[g.id], cur = GI.cur && GI.cur.g === g.id;
        h += '<div class="gidx-g' + (isOpen ? " open" : "") + (cur ? " cur" : "") + (g.nav ? " nav" : "") + '">';
        h += '<div class="gidx-gh">' + (n ? '<button type="button" class="gx" data-gx="' + esc(g.id) + '" aria-label="Abrir o cerrar">' + (isOpen ? "▾" : "▸") + '</button>' : '<span class="gx"></span>') +
          '<a href="#" data-go="' + esc(g.key) + '">' + esc(g.title) + '</a>' +
          (n ? '<span class="cnt' + (gv === n ? " full" : "") + '">' + gv + "/" + n + (gp ? " ✍" + gp : "") + '</span>' : g.check ? giToggles(g.key) : "") + '</div>';
        if (n && isOpen) {
          h += '<div class="gidx-items">' + g.items.map(function (it) {
            var d = GI.data[it.key] || {};
            return '<div class="gidx-it' + (d.v ? " v" : "") + (d.p ? " p" : "") + (GI.cur && GI.cur.k === it.key ? " cur" : "") + '"><a href="#" data-go="' + esc(it.key) + '">' +
              (it.must ? '<em title="SÍ O SÍ">!</em>' : "") + esc(it.label) + '</a>' + giToggles(it.key) + '</div>';
          }).join("") + '</div>';
        }
        h += '</div>';
      });
      h += '<p class="gidx-ley"><em>!</em> SÍ O SÍ · tocá un título para ir a esa parte</p>';
    }
    box.innerHTML = h; box.hidden = false;
    var c = box.querySelector(".gidx-it.cur, .gidx-g.cur .gidx-gh");
    if (c && GI.follow) { GI.follow = false; c.scrollIntoView({ block: "nearest" }); }
  }
  function giFind(key) {
    if (!GI || !GI.win) return null;
    var doc = GI.win.document;
    for (var i = 0; i < GI.groups.length; i++) {
      var g = GI.groups[i], sec = doc.getElementById(g.id);
      if (!sec) continue;
      if (g.key === key) return sec;
      for (var j = 0; j < g.items.length; j++) if (g.items[j].key === key) return giPick(sec)[g.items[j].idx] || sec;
    }
    return null;
  }
  function giGo(key) {
    var el = giFind(key);
    if (!el) return;
    for (var d = el.parentElement; d; d = d.parentElement) if (d.tagName === "DETAILS") d.open = true;
    el.scrollIntoView({ behavior: "smooth", block: "start" });
    if (window.matchMedia("(max-width: 860px)").matches) toggleMenu(false);
  }
  function giSpy() {
    if (!GI || !GI.win) return;
    var doc = GI.win.document, top = Math.max(GI.margin + 8, GI.win.innerHeight * 0.3), cur = null;
    GI.groups.forEach(function (g) {
      var sec = doc.getElementById(g.id);
      if (!sec || sec.getBoundingClientRect().top > top) return;
      cur = { g: g.id, k: null };
      var els = giPick(sec);
      g.items.forEach(function (it) { var el = els[it.idx]; if (el && el.getBoundingClientRect().top <= top) cur.k = it.key; });
    });
    var key = cur ? cur.g + "#" + cur.k : "", was = GI.cur ? GI.cur.g + "#" + GI.cur.k : "";
    if (key === was) return;
    if (cur && !(GI.cur && GI.cur.g === cur.g)) { GI.open[cur.g] = true; }
    GI.cur = cur; GI.follow = true; giRender();
  }
  function giAttach(iframe) {
    var my = GI;
    iframe.addEventListener("load", function () {
      if (GI !== my) return;
      try {
        var w = iframe.contentWindow, doc = w.document, tabs = doc.querySelector("nav.tabs");
        GI.win = w; GI.margin = (tabs ? tabs.offsetHeight : 0) + 10;
        var st = doc.createElement("style");
        st.textContent = "h3, h4, .part-h, section.block { scroll-margin-top: " + GI.margin + "px; }";
        doc.head.appendChild(st);
        var t = 0;
        w.addEventListener("scroll", function () { if (!t) t = setTimeout(function () { t = 0; giSpy(); }, 150); }, { passive: true });
        giSpy();
      } catch (e) { /* guía de otro origen: el índice navega igual por ancla de sección */ }
    });
  }
  function giLoadData() {
    if (!GI) return;
    var ns = GI.ns;
    F2Store.read("indice").then(function (d) { if (GI && GI.ns === ns) { GI.data = (d && d[ns]) || {}; giRender(); } }).catch(function () {});
  }
  function giSetup(ns, src) {
    var my = GI = { ns: ns, groups: null, data: {}, open: ls("f2-gidx-open-" + ns) || {}, cur: null, win: null, margin: 60, seq: ++giSeq };
    var iframe = view.querySelector(".viewer iframe");
    if (iframe) giAttach(iframe);
    fetch(src, { cache: "no-store" }).then(function (r) { return r.text(); }).then(function (html) {
      if (GI !== my) return;
      GI.groups = giParse(html);
      if (!Object.keys(GI.open).length && GI.groups.length) GI.groups.forEach(function (g) { if (/^tema-1$|^lab-1$/.test(g.id)) GI.open[g.id] = true; });
      giRender(); giLoadData(); giSpy();
    }).catch(function () {});
  }
  function giClear() { GI = null; giRender(); }
  F2Store.subscribe(function (ns) { if (GI && (ns === "indice" || ns === "*")) giLoadData(); });
  $("#guideIndex").addEventListener("click", function (e) {
    var b = e.target.closest("[data-tg],[data-gx],[data-go],[data-gi]");
    if (!b || !GI) return;
    e.preventDefault();
    if (b.dataset.gi === "hide") { ls("f2-gidx-hide", !ls("f2-gidx-hide")); giRender(); return; }
    if (b.dataset.gx) { GI.open[b.dataset.gx] = !GI.open[b.dataset.gx]; ls("f2-gidx-open-" + GI.ns, GI.open); giRender(); return; }
    if (b.dataset.go) { giGo(b.dataset.go); return; }
    var key = b.dataset.k, f = b.dataset.tg, d = Object.assign({}, GI.data[key] || {});
    d[f] = !d[f]; if (!d[f]) delete d[f];
    var empty = !d.v && !d.p;
    if (empty) delete GI.data[key]; else GI.data[key] = { v: !!d.v, p: !!d.p };
    giRender();
    F2Store.write("indice", empty ? "delete" : "set", GI.ns, key, empty ? undefined : { v: !!d.v, p: !!d.p, at: new Date().toISOString() })
      .catch(function () { toast("No se pudo guardar el tilde.", true); });
  });

  // ---------- menú ----------
  function renderNavUnits() {
    $("#navUnits").innerHTML = UNIDADES.map(function (u) { return '<a href="#/unidad/' + u.n + '" data-r="unidad/' + u.n + '" class="' + (u.guia ? "has" : "") + '" title="' + esc(u.titulo) + '">' + u.n + '</a>'; }).join("");
  }
  function renderSideFoot() {
    var left = daysLeft();
    $("#sidefoot").innerHTML = '<b>' + Math.max(left, 0) + '</b> días · ' + countDone(PROG.plan.progreso) + ' ítems tildados';
  }
  function markNav(r) {
    document.querySelectorAll("#nav a").forEach(function (a) { a.classList.toggle("on", a.dataset.r === r || (r.indexOf("guia/") === 0 && a.dataset.r === "guias")); });
  }

  // ---------- router ----------
  function route() {
    var h = location.hash.replace(/^#\/?/, "") || "hoy";
    var qi = h.indexOf("?"), path = qi >= 0 ? h.slice(0, qi) : h, qs = new URLSearchParams(qi >= 0 ? h.slice(qi + 1) : "");
    baract.innerHTML = ""; markNav(path); closePdf();
    if (path.indexOf("guia/") !== 0) giClear();
    toggleMenu(false);
    if (path !== "hoy") dayOffset = 0;
    if (path === "hoy") vHoy();
    else if (path === "plan") frame("guia-de-estudio/plan/index.html", "Plan", [["Plan y avance"]]);
    else if (path === "guias") vGuias();
    else if (path.indexOf("guia/") === 0) {
      var ns = path.slice(5), gsrc = "guia-de-estudio/" + ns + "/index.html";
      frame(gsrc, ns, [["Guías", "#/guias"], [nice(ns)]], true);
      if (ns !== "plan") giSetup(ns, gsrc); else giClear();
      if (window.matchMedia("(max-width: 860px)").matches) baract.insertAdjacentHTML("afterbegin", '<button class="btn" type="button" id="giOpen" title="Índice de la guía">☰ Índice</button>');
      var gob = $("#giOpen"); if (gob) gob.onclick = function () { ls("f2-gidx-hide", false); toggleMenu(true); giRender(); var gi = $("#guideIndex"); if (gi) gi.scrollIntoView({ block: "start" }); };
    }
    else if (path.indexOf("unidad/") === 0) vUnidad(path.slice(7));
    else if (path === "clases") vClases();
    else if (path === "cortos") vCortos();
    else if (path === "audios") vAudios();
    else if (path === "examen") vExamen();
    else if (path === "archivos") vArchivos(qs.get("q"));
    else if (path === "notas") vNotas();
    else if (path === "ver") vVer(qs.get("f") || "");
    else vHoy();
    view.focus({ preventScroll: true });
  }

  var qT = 0;
  $("#q").addEventListener("input", function (e) {
    clearTimeout(qT); var v = e.target.value;
    qT = setTimeout(function () { location.hash = v.trim() ? "#/archivos?q=" + encodeURIComponent(v) : "#/archivos"; }, 200);
  });
  function toggleMenu(open) {
    if (open === undefined) open = !$("#side").classList.contains("open");
    $("#side").classList.toggle("open", open); $("#scrim").hidden = !open;
  }
  $("#menu").onclick = function () { toggleMenu(); };
  $("#scrim").onclick = function () { toggleMenu(false); };

  // ---------- sincronizar con GitHub ----------
  var toastT = 0;
  function toast(msg, bad) {
    var t = $("#toast"); t.textContent = msg; t.className = "toast" + (bad ? " bad" : ""); t.hidden = false;
    clearTimeout(toastT); toastT = setTimeout(function () { t.hidden = true; }, bad ? 9000 : 4500);
  }
  var INFO = {};
  function renderStoreButtons() {
    var st = F2Store.status();
    var local = /^(localhost|127\.0\.0\.1|\[::1\])$/.test(location.hostname);
    $("#syncBtn").hidden = !(st.mode === "server" && INFO.git && local);
    $("#tabletBtn").hidden = st.mode !== "server" || INFO.device === "tablet";
    var g = $("#ghBtn");
    g.hidden = st.mode !== "github";
    if (st.mode === "github") {
      g.textContent = !st.connected ? "⚠ Conectar GitHub" : st.lastError ? "⚠ " + (st.pending ? st.pending + " sin subir" : "Revisar guardado") : st.pending ? "⟳ Subiendo " + st.pending + "…" : "✓ Guardado · " + st.device;
      g.title = st.lastError || "";
    }
  }
  F2Store.ready().then(function (st) {
    if (st.mode === "server") return fetch("api/info").then(function (r) { return r.json(); }).then(function (inf) { INFO = inf || {}; });
  }).catch(function () {}).then(renderStoreButtons);
  F2Store.subscribe(function () {
    renderStoreButtons();
    loadProgress().then(function () { if (/^(#\/?(hoy)?)?$/.test(location.hash)) { var y = view.scrollTop; vHoy(); view.scrollTop = y; } });
  });
  $("#ghBtn").onclick = function () {
    var st = F2Store.status(), dlg = $("#tablet");
    dlg.innerHTML = '<h2>Guardar tu avance en GitHub</h2>' +
      '<p class="muted" style="margin-top:0">Lo que tildás se sube a <code>progreso/' + esc(st.device) + '/</code> en el repo. Así lo ves en todos tus dispositivos y yo veo cómo venís. Se hace una sola vez por dispositivo.</p>' +
      '<ol><li>Entrá a <a href="https://github.com/settings/personal-access-tokens/new" target="_blank" rel="noopener">github.com → Settings → Fine-grained tokens</a>.</li>' +
      '<li>Repository access: <b>Only select repositories</b> → <code>' + esc(st.repo) + '</code>.</li>' +
      '<li>Permissions → Repository → <b>Contents: Read and write</b>. Expiración: después del 17/12.</li>' +
      '<li>Generalo, copialo y pegalo acá.</li></ol>' +
      '<label class="lbl" for="ghTok">Token</label><input id="ghTok" type="password" autocomplete="off" placeholder="github_pat_…" style="width:100%;font:inherit;font-size:16px;padding:9px 10px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);margin:4px 0 10px">' +
      '<label class="lbl" for="ghDev">Nombre de este dispositivo</label><input id="ghDev" value="' + esc(st.device) + '" style="width:100%;font:inherit;font-size:16px;padding:9px 10px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);margin:4px 0 10px">' +
      '<p id="ghMsg" class="muted" style="font-size:14px;min-height:1.4em">' + (st.connected ? "Este dispositivo ya está conectado." + (st.pending ? " " + st.pending + " cambios esperando para subir." : "") : "Sin token, lo que tildes queda solo en este navegador hasta que lo conectes.") + '</p>' +
      '<div style="display:flex;gap:8px;justify-content:flex-end;flex-wrap:wrap">' + (st.connected ? '<button class="btn" id="ghOut">Desconectar</button>' : "") + '<button class="btn" id="dlgClose">Cerrar</button><button class="btn pri" id="ghSave">Conectar</button></div>';
    $("#dlgClose").onclick = function () { dlg.close(); };
    if ($("#ghOut")) $("#ghOut").onclick = function () { F2Store.disconnect(); renderStoreButtons(); dlg.close(); };
    $("#ghSave").onclick = function () {
      var tok = $("#ghTok").value.trim(), dev = $("#ghDev").value.trim() || "tablet";
      if (!tok && st.connected) { localStorage.setItem("f2-device", dev); dlg.close(); return; }
      if (!tok) { $("#ghMsg").textContent = "Pegá el token."; return; }
      $("#ghMsg").textContent = "Probando el token…";
      F2Store.connect(tok, dev).then(function () { toast("Conectado: tu avance se guarda en GitHub."); renderStoreButtons(); dlg.close(); toggleMenu(false); })
        .catch(function (e) { $("#ghMsg").textContent = "No funcionó: " + (e.status === 401 ? "el token no es válido." : e.message); });
    };
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute("open", "");
  };
  $("#syncBtn").onclick = function () {
    var b = $("#syncBtn"); b.disabled = true; b.textContent = "⟳ Sincronizando…";
    fetch("api/sync", { method: "POST" }).then(function (r) { return r.json(); }).then(function (r) {
      if (r.ok) toast(r.subido ? "Avance subido y repo actualizado." : "Todo al día: no había nada nuevo para subir.");
      else toast("No se pudo sincronizar: " + r.error, true);
      return Promise.all([loadManifest(), loadProgress(), loadPlan()]).then(route);
    }).catch(function () { toast("No se pudo sincronizar. ¿Está corriendo el portal?", true); })
      .then(function () { b.disabled = false; b.textContent = "⟳ Sincronizar"; });
  };

  // ---------- abrir en la tablet ----------
  $("#tabletBtn").onclick = function () {
    var dlg = $("#tablet");
    fetch("api/info").then(function (r) { return r.json(); }).catch(function () { return {}; }).then(function (inf) {
      var here = !/^(localhost|127\.0\.0\.1|\[::1\])$/.test(location.hostname);
      var h = '<h2>Abrir en la tablet</h2>';
      if (inf.lan && inf.urls && inf.urls.length) {
        var u = inf.urls[0] + "/#/hoy", qr = "";
        try { var q = qrcode(0, "M"); q.addData(u); q.make(); qr = q.createSvgTag({ cellSize: 6, margin: 2, scalable: true }); } catch (e) {}
        h += '<p class="muted" style="margin:0">Con la tablet en la <b>misma wifi</b> que esta compu, escaneá el código con la cámara o escribí la dirección:</p>' +
          (qr ? '<div class="qr">' + qr + '</div>' : "") + '<p>' + inf.urls.map(function (x) { return "<code>" + esc(x) + "</code>"; }).join("<br>") + '</p>';
      } else if (here) {
        h += '<p>Ya lo estás usando desde otro dispositivo.</p>';
      } else {
        h += '<p class="muted">El portal está abierto solo para esta compu. Para entrar desde la tablet:</p><ol><li>Cerrá la terminal del portal (Ctrl+C).</li><li>Corré <code>npm run lan</code> en la carpeta del repo.</li><li>Volvé a tocar este botón: aparece un código QR para escanear con la tablet.</li></ol><p class="note">La compu tiene que quedar prendida mientras estudiás en la tablet, y las dos en la misma wifi.</p>';
      }
      h += '<p class="muted" style="font-size:14px"><b>Como app:</b> en iPad, Safari → Compartir → <i>Agregar a inicio</i>. En Android, Chrome → ⋮ → <i>Agregar a la pantalla principal</i>. Se abre a pantalla completa, sin la barra del navegador.</p><div style="text-align:right"><button class="btn pri" id="dlgClose">Listo</button></div>';
      dlg.innerHTML = h;
      $("#dlgClose").onclick = function () { dlg.close(); };
      if (dlg.showModal) dlg.showModal(); else dlg.setAttribute("open", "");
    });
  };
  window.addEventListener("hashchange", route);
  // las guías avisan cuando guardan algo
  window.addEventListener("message", function (e) { if (e.data && e.data.type === "progreso") loadProgress(); });
  document.addEventListener("visibilitychange", function () { if (document.visibilityState === "visible") loadProgress().then(function () { if (/^#\/(hoy)?$|^$/.test(location.hash)) vHoy(); }); });

  renderNavUnits();
  page('<p class="muted">Cargando el repo…</p>');
  Promise.all([loadManifest(), loadProgress(), loadPlan(), loadVideos()]).then(route).catch(function (e) {
    page('<h1>No se pudo cargar</h1><p class="muted">Abrí el portal con <code>npm start</code> desde la carpeta del repo (no con doble clic en el archivo).</p><pre>' + esc(e && e.message || e) + '</pre>');
  });
})();
