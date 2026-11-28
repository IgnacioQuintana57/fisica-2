/* Guardado del avance, igual para el portal y para las guías.
 *
 *  · Modo "server" (npm start): habla con el servidor local, que escribe en progreso/<dispositivo>/.
 *  · Modo "github" (sitio publicado en GitHub Pages): lee y escribe progreso/<dispositivo>/<ns>.json
 *    directo en el repo con la API de GitHub. Hace falta un token (se carga una vez por dispositivo).
 *    Lo que tildás se guarda primero en el navegador y se sube a los pocos segundos; sin internet
 *    o sin token queda en espera y se sube después.
 *
 *  En los dos modos cada ítem guarda _t (cuándo se tocó) y al leer se juntan todas las carpetas de
 *  progreso/ quedándose con lo último. Así ningún dispositivo pisa a otro.
 */
(function () {
  if (window.F2Store) return;
  var here = document.currentScript && document.currentScript.src;
  var ROOT = here ? here.replace(/portal\/store\.js(\?.*)?$/, "") : "";
  var LS_TOKEN = "f2-gh-token", LS_DEVICE = "f2-device", LS_PEND = "f2-pend-";
  var listeners = [], cfg = null, mode = null, readyP = null;
  var cache = {}; // ns -> { at, layers: [obj] }   (capas remotas, sin lo pendiente)
  var blobCache = {};

  function ls(k, v) {
    try {
      if (v === undefined) return localStorage.getItem(k);
      if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v);
    } catch (e) { return null; }
  }
  function lsJson(k, v) {
    if (v === undefined) { try { return JSON.parse(ls(k) || "null"); } catch (e) { return null; } }
    ls(k, v === null ? null : JSON.stringify(v));
  }
  function b64enc(s) { return btoa(unescape(encodeURIComponent(s))); }
  function b64dec(s) { return decodeURIComponent(escape(atob(String(s).replace(/\s/g, "")))); }

  function merge(layers) {
    var best = {};
    layers.forEach(function (layer) {
      Object.keys(layer || {}).forEach(function (col) {
        Object.keys(layer[col] || {}).forEach(function (id) {
          var v = layer[col][id], t = (v && v._t) || 0;
          best[col] = best[col] || {};
          var cur = best[col][id];
          if (!cur || t >= ((cur && cur._t) || 0)) best[col][id] = v;
        });
      });
    });
    var out = {};
    Object.keys(best).forEach(function (col) {
      Object.keys(best[col]).forEach(function (id) {
        var v = best[col][id];
        if (!v || v._borrado) return;
        var d = {}; Object.keys(v).forEach(function (k) { if (k !== "_t") d[k] = v[k]; });
        (out[col] = out[col] || {})[id] = d;
      });
    });
    return out;
  }
  function apply(doc, op, col, id, data, t) {
    doc[col] = doc[col] || {};
    if (op === "delete") doc[col][id] = { _borrado: true, _t: t };
    else if (op === "update") {
      var prev = merge([{ x: { y: doc[col][id] } }]).x; prev = prev && prev.y;
      doc[col][id] = Object.assign({}, prev || {}, data || {}, { _t: t });
    } else doc[col][id] = Object.assign({}, data || {}, { _t: t });
  }
  function emit(ns) { listeners.forEach(function (fn) { try { fn(ns); } catch (e) { console.error(e); } }); }

  // ---------------- detección de modo ----------------
  function ready() {
    if (!readyP) readyP = fetch(ROOT + "portal/site.json", { cache: "no-store" })
      .then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; })
      .then(function (site) {
        if (site && site.mode === "static") { cfg = site; mode = "github"; return; }
        return fetch(ROOT + "api/info", { cache: "no-store" }).then(function (r) {
          if (!r.ok) throw 0; return r.json();
        }).then(function (inf) { cfg = inf; mode = "server"; })
          .catch(function () { cfg = {}; mode = "local"; });
      }).then(function () { return status(); });
    return readyP;
  }
  function status() {
    var pend = 0;
    try { for (var i = 0; i < localStorage.length; i++) { var k = localStorage.key(i); if (k.indexOf(LS_PEND) === 0) { var p = lsJson(k) || {}; Object.keys(p).forEach(function (c) { pend += Object.keys(p[c] || {}).length; }); } } } catch (e) {}
    return {
      mode: mode, repo: cfg && cfg.repo, branch: cfg && cfg.branch,
      device: mode === "server" ? cfg.device : device(),
      connected: mode === "server" || !!ls(LS_TOKEN), pending: pend, lastError: lastError
    };
  }
  function device() { return (ls(LS_DEVICE) || "tablet").toLowerCase().replace(/[^a-z0-9-]+/g, "-").replace(/^-+|-+$/g, "") || "tablet"; }

  // ---------------- GitHub ----------------
  var lastError = null;
  function gh(path, opts) {
    opts = opts || {};
    var h = { "Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28" };
    var tok = ls(LS_TOKEN); if (tok) h.Authorization = "Bearer " + tok;
    if (opts.body) h["Content-Type"] = "application/json";
    return fetch("https://api.github.com/repos/" + cfg.repo + path, { method: opts.method || "GET", headers: h, body: opts.body, cache: "no-store" })
      .then(function (r) {
        if (r.status === 404 && opts.allow404) return null;
        if (!r.ok) return r.json().catch(function () { return {}; }).then(function (j) {
          var e = new Error(j.message || ("HTTP " + r.status)); e.status = r.status; throw e;
        });
        return r.status === 204 ? null : r.json();
      });
  }
  function staticLayers(ns) {
    // Copia de progreso/ que se publicó con el sitio: sirve si la API no responde (sin internet o límite).
    return fetch(ROOT + "portal/files.json").then(function (r) { return r.json(); }).then(function (files) {
      var paths = files.map(function (f) { return f.path; }).filter(function (p) { return p === "progreso/" + ns + ".json" || new RegExp("^progreso/[^/]+/" + ns + "\\.json$").test(p); });
      return Promise.all(paths.map(function (p) { return fetch(ROOT + p).then(function (r) { return r.json(); }).catch(function () { return {}; }); }));
    }).catch(function () { return []; });
  }
  function remoteLayers(ns) {
    return gh("/git/trees/" + encodeURIComponent(cfg.branch) + "?recursive=1").then(function (tree) {
      var items = (tree.tree || []).filter(function (it) {
        return it.type === "blob" && (it.path === "progreso/" + ns + ".json" || new RegExp("^progreso/[^/]+/" + ns + "\\.json$").test(it.path));
      });
      return Promise.all(items.map(function (it) {
        if (blobCache[it.sha]) return blobCache[it.sha];
        return gh("/git/blobs/" + it.sha).then(function (b) { var j = JSON.parse(b64dec(b.content)); blobCache[it.sha] = j; return j; });
      }));
    });
  }
  function pending(ns) { return lsJson(LS_PEND + ns) || {}; }

  var timers = {}, flushing = {};
  function scheduleFlush(ns, ms) {
    clearTimeout(timers[ns]);
    timers[ns] = setTimeout(function () { flush(ns); }, ms == null ? 2500 : ms);
  }
  function flush(ns, attempt) {
    if (mode !== "github" || !ls(LS_TOKEN)) return Promise.resolve(false);
    if (flushing[ns]) { scheduleFlush(ns, 1500); return flushing[ns]; }
    var pend = pending(ns);
    if (!Object.keys(pend).length) return Promise.resolve(true);
    var path = "/contents/progreso/" + device() + "/" + ns + ".json";
    flushing[ns] = gh(path + "?ref=" + encodeURIComponent(cfg.branch), { allow404: true }).then(function (cur) {
      var remote = cur ? JSON.parse(b64dec(cur.content)) : {};
      var doc = JSON.parse(JSON.stringify(remote));
      // juntar quedándose con lo más nuevo de cada ítem (sin perder _borrado)
      Object.keys(pend).forEach(function (col) {
        Object.keys(pend[col]).forEach(function (id) {
          var v = pend[col][id], r = doc[col] && doc[col][id];
          if (!r || (v._t || 0) >= (r._t || 0)) { doc[col] = doc[col] || {}; doc[col][id] = v; }
        });
      });
      var body = { message: "Avance de estudio (" + device() + ")", content: b64enc(JSON.stringify(doc, null, 2) + "\n"), branch: cfg.branch };
      if (cur) body.sha = cur.sha;
      return gh(path, { method: "PUT", body: JSON.stringify(body) }).then(function () {
        // sacar de pendientes solo lo que se subió y no se volvió a tocar mientras tanto
        var now = pending(ns);
        Object.keys(pend).forEach(function (col) {
          Object.keys(pend[col]).forEach(function (id) {
            if (now[col] && now[col][id] && now[col][id]._t === pend[col][id]._t) delete now[col][id];
          });
          if (now[col] && !Object.keys(now[col]).length) delete now[col];
        });
        lsJson(LS_PEND + ns, Object.keys(now).length ? now : null);
        delete cache[ns]; lastError = null;
        return true;
      });
    }).catch(function (e) {
      if ((e.status === 409 || e.status === 422) && !(attempt > 2)) { flushing[ns] = null; return flush(ns, (attempt || 0) + 1); }
      lastError = e.status === 401 || e.status === 403 ? "El token no tiene permiso (o venció)." : e.status ? e.message : "Sin conexión: queda guardado acá y se sube después.";
      if (!e.status) scheduleFlush(ns, 30000);
      return false;
    }).then(function (ok) { flushing[ns] = null; emit(ns); return ok; });
    return flushing[ns];
  }
  function flushAll() {
    var nss = [];
    try { for (var i = 0; i < localStorage.length; i++) { var k = localStorage.key(i); if (k.indexOf(LS_PEND) === 0) nss.push(k.slice(LS_PEND.length)); } } catch (e) {}
    return Promise.all(nss.map(function (ns) { return flush(ns); }));
  }

  // ---------------- API pública ----------------
  function read(ns, opts) {
    return ready().then(function () {
      if (mode === "server") return fetch(ROOT + "api/db/" + encodeURIComponent(ns), { cache: "no-store" }).then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); });
      var c = cache[ns], fresh = c && Date.now() - c.at < 20000 && !(opts && opts.force);
      var layersP = fresh ? Promise.resolve(c.layers) : (mode === "github" ? remoteLayers(ns) : Promise.reject(0))
        .catch(function () { return staticLayers(ns); })
        .then(function (layers) { cache[ns] = { at: Date.now(), layers: layers }; return layers; });
      return layersP.then(function (layers) { return merge(layers.concat([pending(ns)])); });
    });
  }
  function write(ns, op, col, id, data) {
    return ready().then(function () {
      if (mode === "server") {
        return fetch(ROOT + "api/db/" + encodeURIComponent(ns), { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ op: op, col: col, id: id, data: data }) })
          .then(function (r) { if (!r.ok) throw new Error("No se pudo guardar"); return r.json(); })
          .then(function (d) { emit(ns); return d; });
      }
      var p = pending(ns); apply(p, op, col, id, data, Date.now()); lsJson(LS_PEND + ns, p);
      emit(ns); scheduleFlush(ns);
      return read(ns);
    });
  }

  // otra pestaña o la guía dentro del portal tocó algo
  window.addEventListener("storage", function (e) { if (e.key && e.key.indexOf(LS_PEND) === 0) emit(e.key.slice(LS_PEND.length)); });
  document.addEventListener("visibilitychange", function () {
    if (document.visibilityState === "hidden") flushAll();
    else { cache = {}; emit("*"); }
  });
  window.addEventListener("online", function () { flushAll(); });

  window.F2Store = {
    ready: ready, read: read, write: write, status: status, flush: flushAll,
    subscribe: function (fn) { listeners.push(fn); return function () { listeners = listeners.filter(function (x) { return x !== fn; }); }; },
    connect: function (token, dev) {
      ls(LS_TOKEN, token || null); if (dev) ls(LS_DEVICE, dev);
      cache = {}; lastError = null;
      if (!token) return Promise.resolve(status());
      return gh("").then(function (repo) {
        if (!repo.permissions || !repo.permissions.push) throw Object.assign(new Error("El token no tiene permiso de escritura en el repo."), { status: 403 });
        return flushAll();
      }).then(function () { emit("*"); return status(); })
        .catch(function (e) { ls(LS_TOKEN, null); throw e; });
    },
    disconnect: function () { ls(LS_TOKEN, null); cache = {}; emit("*"); },
    _merge: merge
  };
})();
