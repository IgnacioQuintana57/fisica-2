// Reemplazo local de window.claude para las guías: el guardado ("db") va al servidor del portal
// y queda en progreso/<ns>.json. Lo demás (p. ej. "sample", corregir con Claude) no está en local.
(function () {
  if (window.claude && window.claude.use) return;
  var me = document.currentScript;
  var NS = (me && me.dataset.ns) || "general";
  var API = "/api/db/" + encodeURIComponent(NS);
  var data = null, listeners = [], loading = null;

  function load() {
    if (!loading) loading = fetch(API, { cache: "no-store" }).then(function (r) {
      if (!r.ok) throw { code: "unavailable" }; return r.json();
    }).then(function (d) { data = d || {}; return data; });
    return loading;
  }
  function snap(col) {
    var c = (data && data[col]) || {};
    return { docs: Object.keys(c).map(function (id) { var v = c[id]; return { id: id, exists: true, data: function () { return v; } }; }), size: Object.keys(c).length };
  }
  function emit() { listeners.forEach(function (l) { try { l.cb(snap(l.col)); } catch (e) { console.error(e); } }); }
  function write(op, col, id, value) {
    if (data) { // optimista
      data[col] = data[col] || {};
      if (op === "delete") delete data[col][id];
      else if (op === "update") data[col][id] = Object.assign({}, data[col][id] || {}, value);
      else data[col][id] = value;
      emit();
    }
    return fetch(API, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ op: op, col: col, id: id, data: value }) })
      .then(function (r) { if (!r.ok) throw { code: "write_failed" }; return r.json(); })
      .then(function (d) { data = d; emit(); try { parent && parent !== window && parent.postMessage({ type: "progreso", ns: NS }, "*"); } catch (e) {} });
  }
  // Si otra pestaña tildó algo, lo trae al volver a esta.
  document.addEventListener("visibilitychange", function () {
    if (document.visibilityState === "visible" && data) { loading = null; load().then(emit).catch(function () {}); }
  });

  var db = {
    collection: function (col) {
      return {
        doc: function (id) {
          return {
            id: id,
            set: function (v) { return write("set", col, id, v); },
            update: function (v) { return write("update", col, id, v); },
            delete: function () { return write("delete", col, id); },
            get: function () { return load().then(function () { var v = (data[col] || {})[id]; return { id: id, exists: v !== undefined, data: function () { return v; } }; }); }
          };
        },
        get: function () { return load().then(function () { return snap(col); }); },
        onSnapshot: function (cb, err) {
          var l = { col: col, cb: cb }; listeners.push(l);
          load().then(function () { cb(snap(col)); }).catch(function (e) { err && err(e); });
          return function () { listeners = listeners.filter(function (x) { return x !== l; }); };
        }
      };
    }
  };

  window.claude = {
    local: true,
    use: function (name) {
      if (name === "db") return load().then(function () { return db; });
      return Promise.reject({ code: "not_granted", message: "No disponible en el portal local" });
    }
  };
})();
