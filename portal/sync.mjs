#!/usr/bin/env node
// Sincroniza el avance con GitHub: guarda lo tildado (progreso/), trae lo nuevo del repo (guías, material)
// y sube. Cada dispositivo escribe en su propia carpeta de progreso/, así que no hay conflictos.
//   npm run sync     (o el botón "Sincronizar" del portal)
import { execFile } from "node:child_process";
import path from "node:path";
import { fileURLToPath } from "node:url";

function run(args, cwd, log) {
  return new Promise((ok, ko) => {
    execFile("git", args, { cwd, timeout: 180000, env: { ...process.env, GIT_TERMINAL_PROMPT: "0" } }, (err, stdout, stderr) => {
      const out = (stdout + stderr).trim();
      if (out) log.push(out);
      if (err) { err.out = out; ko(err); } else ok(out);
    });
  });
}

export async function sync(root, device) {
  const log = [];
  try {
    await run(["add", "progreso"], root, log);
    const changed = await run(["diff", "--cached", "--quiet", "--", "progreso"], root, log).then(() => false, () => true);
    if (changed) await run(["commit", "-q", "-m", `Avance de estudio (${device})`, "--", "progreso"], root, log);
    await run(["pull", "--rebase", "--autostash", "-q"], root, log);
    await run(["push", "-q"], root, log);
    const head = await run(["log", "-1", "--format=%h %s"], root, []);
    return { ok: true, subido: changed, head, log };
  } catch (e) {
    let msg = e.out || e.message;
    if (/Authentication failed|could not read Username|terminal prompts disabled|403/.test(msg)) msg = "GitHub no aceptó tus credenciales. Revisá el token (ver README, sección tablet).";
    else if (/Could not resolve host|unable to access|timed out/i.test(msg)) msg = "Sin conexión a internet. Lo tildado queda guardado y se sube la próxima vez.";
    else if (/Please tell me who you are|user\.email/.test(msg)) msg = "Falta configurar tu nombre y mail en git (git config user.name / user.email).";
    return { ok: false, error: msg, log };
  }
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
  const { default: os } = await import("node:os");
  const { readFileSync } = await import("node:fs");
  let device = process.env.F2_DEVICE;
  try { device ||= readFileSync(path.join(root, ".device"), "utf8").trim(); } catch {}
  device ||= os.hostname();
  const r = await sync(root, device);
  console.log(r.ok ? `Listo · ${r.subido ? "avance subido" : "nada nuevo para subir"} · ${r.head}` : "No se pudo sincronizar: " + r.error);
  process.exit(r.ok ? 0 : 1);
}
