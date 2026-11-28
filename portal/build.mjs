#!/usr/bin/env node
// Arma el sitio estático para GitHub Pages en _site/:
//   · copia todo el repo (menos .git, .github, node_modules)
//   · index.html en la raíz = el portal
//   · portal/files.json = lista de archivos (lo que en local da /api/manifest)
//   · portal/site.json = modo "static" + repo, para que el guardado vaya a GitHub
//   · a cada guía le agrega store.js + claude-shim.js (en local los agrega el servidor)
import fs from "node:fs";
import fsp from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { wrapGuide } from "./wrap-guide.mjs";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const OUT = path.join(ROOT, process.argv[2] || "_site");
const SKIP = new Set([".git", ".github", "node_modules", "_site", ".device", ".DS_Store", "Thumbs.db", "desktop.ini"]);
const REPO = process.env.GITHUB_REPOSITORY || "IgnacioQuintana57/fisica-2";
const BRANCH = process.env.GITHUB_REF_NAME || "main";

async function walk(dir, out = []) {
  for (const e of await fsp.readdir(dir, { withFileTypes: true })) {
    if (SKIP.has(e.name) || e.name.endsWith(".tmp")) continue;
    const full = path.join(dir, e.name);
    if (e.isDirectory()) await walk(full, out);
    else if (e.isFile()) out.push(full);
  }
  return out;
}

await fsp.rm(OUT, { recursive: true, force: true });
const files = await walk(ROOT);
const list = [];
for (const full of files) {
  const rel = path.relative(ROOT, full).split(path.sep).join("/");
  const dest = path.join(OUT, rel);
  await fsp.mkdir(path.dirname(dest), { recursive: true });
  const g = rel.match(/^guia-de-estudio\/([^/]+)\/index\.html$/);
  if (g) {
    await fsp.writeFile(dest, wrapGuide(await fsp.readFile(full, "utf8"), g[1], "Guardado en GitHub · se ve en todos tus dispositivos"));
  } else {
    try { await fsp.link(full, dest); } catch { await fsp.copyFile(full, dest); }
  }
  list.push({ path: rel, size: (await fsp.stat(full)).size });
}
list.sort((a, b) => a.path.localeCompare(b.path));
await fsp.writeFile(path.join(OUT, "portal/files.json"), JSON.stringify(list));
await fsp.writeFile(path.join(OUT, "portal/site.json"), JSON.stringify({ mode: "static", repo: REPO, branch: BRANCH, built: new Date().toISOString() }));
await fsp.copyFile(path.join(ROOT, "portal/index.html"), path.join(OUT, "index.html"));
await fsp.writeFile(path.join(OUT, ".nojekyll"), "");
const total = list.reduce((s, f) => s + f.size, 0);
console.log(`Sitio en ${path.relative(ROOT, OUT)}/ · ${list.length} archivos · ${(total / 1048576).toFixed(0)} MB`);
