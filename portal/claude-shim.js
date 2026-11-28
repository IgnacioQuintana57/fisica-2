// Reemplazo de window.claude para las guías fuera de claude.ai: el guardado ("db") va a F2Store
// (servidor local o GitHub, ver store.js). Lo demás (p. ej. "sample") no está disponible.
(function () {
  if (window.claude && window.claude.use) return;
  var me = document.currentScript;
  var NS = (me && me.dataset.ns) || "general";
  var S = window.F2Store;
  var data = null, listeners = [];

  function snap(col) {
    var c = (data && data[col]) || {};
    var docs = Object.keys(c).map(function (id) { var v = c[id]; return { id: id, exists: true, data: function () { return v; } }; });
    return { docs: docs, size: docs.length, empty: !docs.length, forEach: function (f) { docs.forEach(f); } };
  }
  function emit() { listeners.forEach(function (l) { try { l.cb(snap(l.col)); } catch (e) { console.error(e); } }); }
  function reload(force) { return S.read(NS, { force: force }).then(function (d) { data = d || {}; emit(); return data; }); }
  S.subscribe(function (ns) { if (ns === NS || ns === "*") reload(ns === "*").catch(function () {}); });

  function write(op, col, id, value) {
    return S.write(NS, op, col, id, value).then(function (d) {
      data = d; emit();
      try { if (parent && parent !== window) parent.postMessage({ type: "progreso", ns: NS }, "*"); } catch (e) {}
    });
  }
  var db = {
    collection: function (col) {
      return {
        doc: function (id) {
          return {
            id: id,
            set: function (v) { return write("set", col, id, v); },
            update: function (v) { return write("update", col, id, v); },
            delete: function () { return write("delete", col, id); },
            get: function () { return (data ? Promise.resolve(data) : reload()).then(function () { var v = (data[col] || {})[id]; return { id: id, exists: v !== undefined, data: function () { return v; } }; }); }
          };
        },
        get: function () { return (data ? Promise.resolve(data) : reload()).then(function () { return snap(col); }); },
        onSnapshot: function (cb, err) {
          var l = { col: col, cb: cb }; listeners.push(l);
          (data ? Promise.resolve(data) : reload()).then(function () { cb(snap(col)); }).catch(function (e) { err && err(e); });
          return function () { listeners = listeners.filter(function (x) { return x !== l; }); };
        }
      };
    }
  };
  window.claude = {
    local: true,
    use: function (name) {
      if (name === "db") return S.ready().then(function () { return reload(); }).then(function () { return db; });
      return Promise.reject({ code: "not_granted", message: "No disponible fuera de claude.ai" });
    }
  };
})();
