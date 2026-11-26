#!/usr/bin/env node
// Portal de estudio de Física II.
// Servidor estático sin dependencias: sirve todo el repo, deja saltar en audios/videos/PDF (Range)
// y guarda lo que tildás en progreso/*.json para que quede en el repo.
//
//   npm start            → http://localhost:4321 (solo esta compu)
//   npm run lan          → también desde la tablet o el celu, en la misma red wifi
//   npm run sync         → sube tu avance y trae lo nuevo del repo (también hay un botón en el portal)
import http from "node:http";
import fs from "node:fs";
import fsp from "node:fs/promises";
import path from "node:path";
import os from "node:os";
import { fileURLToPath } from "node:url";
import { exec } from "node:child_process";
import { sync } from "./sync.mjs";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const PROG = path.join(ROOT, "progreso");
const PORT = Number(process.env.PORT) || 4321;
const LAN = process.argv.includes("--lan");
const HOST = LAN ? "0.0.0.0" : "127.0.0.1";
const SKIP = new Set([".git", "node_modules", ".DS_Store", "Thumbs.db", "desktop.ini"]);

const MIME = {
  ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".mjs": "text/javascript; charset=utf-8",
  ".css": "text/css; charset=utf-8", ".json": "application/json; charset=utf-8", ".md": "text/markdown; charset=utf-8",
  ".txt": "text/plain; charset=utf-8", ".pdf": "application/pdf", ".png": "image/png", ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg", ".webp": "image/webp", ".gif": "image/gif", ".svg": "image/svg+xml", ".mp3": "audio/mpeg",
  ".m4a": "audio/mp4", ".wav": "audio/wav", ".ogg": "audio/ogg", ".mp4": "video/mp4", ".webm": "video/webm",
  ".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
  ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
  ".webmanifest": "application/manifest+json; charset=utf-8",
};

function lanUrls() {
  const out = [];
  for (const ifs of Object.values(os.networkInterfaces())) for (const i of ifs || [])
    if (i.family === "IPv4" && !i.internal) out.push(`http://${i.address}:${PORT}`);
  return out;
}

function send(res, code, body, type = "text/plain; charset=utf-8") {
  res.writeHead(code, { "Content-Type": type, "Cache-Control": "no-store" });
  res.end(body);
}

// ---------- índice de archivos ----------
async function walk(dir, out = []) {
  for (const e of await fsp.readdir(dir, { withFileTypes: true })) {
    if (SKIP.has(e.name)) continue;
    const full = path.join(dir, e.name);
    if (e.isDirectory()) await walk(full, out);
    else if (e.isFile()) {
      const st = await fsp.stat(full);
      out.push({ path: path.relative(ROOT, full).split(path.sep).join("/"), size: st.size, mtime: st.mtimeMs });
    }
  }
  return out;
}

// ---------- avance ----------
// Cada dispositivo escribe solo en su carpeta: progreso/<dispositivo>/<ns>.json. Al leer se juntan todas
// (y el progreso/<ns>.json de base) quedándose con lo último que se tocó de cada ítem. Así la compu y la
// tablet nunca editan el mismo archivo y sincronizar con git no da conflictos.
const NS_RE = /^[a-z0-9][a-z0-9-]{0,60}$/;
const ID_RE = /^[A-Za-z0-9_\-.~:@+]{1,200}$/;
function deviceName() {
  if (process.env.F2_DEVICE) return process.env.F2_DEVICE;
  try { const d = fs.readFileSync(path.join(ROOT, ".device"), "utf8").trim(); if (d) return d; } catch {}
  const h = os.hostname().toLowerCase().replace(/[^a-z0-9-]+/g, "-").replace(/^-+|-+$/g, "");
  return !h || h === "localhost" ? "tablet" : h;
}
const DEVICE = deviceName().replace(/[^a-z0-9-]+/gi, "-").toLowerCase();
const queue = new Map(); // ns -> promesa, para no pisar escrituras
async function readJson(file) { try { return JSON.parse(await fsp.readFile(file, "utf8")) || {}; } catch { return {}; } }
async function readNs(ns) {
  const layers = [await readJson(path.join(PROG, ns + ".json"))];
  try {
    for (const e of await fsp.readdir(PROG, { withFileTypes: true }))
      if (e.isDirectory()) layers.push(await readJson(path.join(PROG, e.name, ns + ".json")));
  } catch {}
  const best = {};
  for (const layer of layers) for (const col of Object.keys(layer)) for (const id of Object.keys(layer[col] || {})) {
    const v = layer[col][id], t = (v && v._t) || 0;
    best[col] ||= {};
    if (!best[col][id] || t >= ((best[col][id] && best[col][id]._t) || 0)) best[col][id] = v;
  }
  const out = {};
  for (const col of Object.keys(best)) for (const id of Object.keys(best[col])) {
    const v = best[col][id];
    if (!v || v._borrado) continue;
    const { _t, ...data } = v;
    (out[col] ||= {})[id] = data;
  }
  return out;
}
function updateNs(ns, fn) {
  const p = (queue.get(ns) || Promise.resolve()).then(async () => {
    const dir = path.join(PROG, DEVICE), file = path.join(dir, ns + ".json"), tmp = file + ".tmp";
    const mine = await readJson(file);
    fn(mine, Date.now());
    await fsp.mkdir(dir, { recursive: true });
    await fsp.writeFile(tmp, JSON.stringify(mine, null, 2) + "\n");
    await fsp.rename(tmp, file);
    return readNs(ns);
  });
  queue.set(ns, p.catch(() => {}));
  return p;
}
function readBody(req) {
  return new Promise((ok, ko) => {
    let s = ""; req.on("data", c => { s += c; if (s.length > 2e6) req.destroy(); });
    req.on("end", () => { try { ok(JSON.parse(s || "{}")); } catch (e) { ko(e); } });
    req.on("error", ko);
  });
}

// ---------- archivos ----------
const SHIM = '<script src="/portal/claude-shim.js" data-ns="%NS%"></script>\n';
async function serveFile(req, res, rel) {
  const full = path.resolve(ROOT, rel);
  if (!full.startsWith(ROOT + path.sep) && full !== ROOT) return send(res, 403, "Fuera del repo");
  let st;
  try { st = await fsp.stat(full); } catch { return send(res, 404, "No existe: " + rel); }
  if (st.isDirectory()) return serveFile(req, res, path.join(rel, "index.html"));
  const ext = path.extname(full).toLowerCase();
  const type = MIME[ext] || "application/octet-stream";

  // Las guías usan el guardado de los artifacts (window.claude): acá se lo damos local.
  const relPosix = path.relative(ROOT, full).split(path.sep).join("/");
  const g = relPosix.match(/^guia-de-estudio\/([^/]+)\/index\.html$/);
  if (g) {
    const html = (await fsp.readFile(full, "utf8"))
      .replace("Guardado en línea · se sincroniza entre tus dispositivos", "Guardado en el repo · progreso/" + DEVICE + "/ · se junta al sincronizar");
    return send(res, 200, SHIM.replace("%NS%", g[1]) + html, type);
  }

  const range = req.headers.range && /bytes=(\d*)-(\d*)/.exec(req.headers.range);
  const headers = { "Content-Type": type, "Accept-Ranges": "bytes", "Cache-Control": "no-cache" };
  if (range && (range[1] || range[2])) {
    let start = range[1] ? +range[1] : st.size - +range[2];
    let end = range[1] && range[2] ? +range[2] : st.size - 1;
    if (start >= st.size || start > end) { res.writeHead(416, { "Content-Range": `bytes */${st.size}` }); return res.end(); }
    end = Math.min(end, st.size - 1);
    res.writeHead(206, { ...headers, "Content-Range": `bytes ${start}-${end}/${st.size}`, "Content-Length": end - start + 1 });
    return fs.createReadStream(full, { start, end }).pipe(res);
  }
  res.writeHead(200, { ...headers, "Content-Length": st.size });
  if (req.method === "HEAD") return res.end();
  fs.createReadStream(full).pipe(res);
}

const server = http.createServer(async (req, res) => {
  try {
    const url = new URL(req.url, "http://x");
    const p = decodeURIComponent(url.pathname);

    if (p === "/" || p === "/index.html") return serveFile(req, res, "portal/index.html");
    if (p === "/api/sync" && req.method === "POST") {
      const ip = req.socket.remoteAddress || "";
      if (!/^(127\.0\.0\.1|::1|::ffff:127\.0\.0\.1)$/.test(ip)) return send(res, 403, "Sincronizar solo desde el mismo dispositivo");
      const r = await sync(ROOT, DEVICE);
      return send(res, r.ok ? 200 : 500, JSON.stringify(r), MIME[".json"]);
    }
    if (p === "/api/info") return send(res, 200, JSON.stringify({ lan: LAN, urls: LAN ? lanUrls() : [], port: PORT, device: DEVICE, git: fs.existsSync(path.join(ROOT, ".git")) }), MIME[".json"]);
    if (p === "/api/manifest") return send(res, 200, JSON.stringify(await walk(ROOT)), MIME[".json"]);

    const m = p.match(/^\/api\/db\/([^/]+)$/);
    if (m) {
      const ns = m[1];
      if (!NS_RE.test(ns)) return send(res, 400, "ns inválido");
      if (req.method === "GET") return send(res, 200, JSON.stringify(await readNs(ns)), MIME[".json"]);
      if (req.method === "POST") {
        const { op, col, id, data } = await readBody(req);
        if (!ID_RE.test(col || "") || !ID_RE.test(id || "")) return send(res, 400, "col/id inválido");
        const prev = op === "update" ? ((await readNs(ns))[col] || {})[id] : null;
        const out = await updateNs(ns, (d, t) => {
          d[col] ||= {};
          if (op === "delete") d[col][id] = { _borrado: true, _t: t };
          else if (op === "set") d[col][id] = { ...(data ?? {}), _t: t };
          else if (op === "update") d[col][id] = { ...(prev || {}), ...(data || {}), _t: t };
        });
        return send(res, 200, JSON.stringify(out), MIME[".json"]);
      }
      return send(res, 405, "Método no permitido");
    }

    if (req.method !== "GET" && req.method !== "HEAD") return send(res, 405, "Método no permitido");
    return serveFile(req, res, p.replace(/^\/+/, ""));
  } catch (e) {
    console.error(e);
    if (!res.headersSent) send(res, 500, String(e && e.message || e));
  }
});

server.listen(PORT, HOST, () => {
  const local = `http://localhost:${PORT}`;
  console.log(`\n  Física II · portal de estudio\n  ${local}`);
  if (LAN) for (const u of lanUrls()) console.log(`  Desde la tablet o el celu (misma wifi): ${u}`);
  else console.log("  Para usarlo en la tablet: cerralo y corré  npm run lan");
  console.log(`  Lo que tildes se guarda en progreso/${DEVICE}/ · Ctrl+C para cerrar\n`);
  if (!process.argv.includes("--no-open")) {
    const termux = (process.env.PREFIX || "").includes("com.termux");
    const cmd = termux ? `termux-open-url ${local}` : process.platform === "win32" ? `start "" "${local}"` : process.platform === "darwin" ? `open ${local}` : `xdg-open ${local}`;
    exec(cmd, () => {});
  }
});
