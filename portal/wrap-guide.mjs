// Las guías son fuentes de artifact (claude.ai les agrega el esqueleto HTML al publicar).
// Para servirlas fuera de claude.ai se les pone doctype, charset y viewport, y los scripts de guardado.
export function wrapGuide(html, ns, label) {
  const scripts = `<script src="../../portal/store.js"></script><script src="../../portal/claude-shim.js" data-ns="${ns}"></script>`;
  if (label) html = html.replace("Guardado en línea · se sincroniza entre tus dispositivos", label);
  if (/^\s*<!doctype/i.test(html)) {
    return /<head[^>]*>/i.test(html) ? html.replace(/<head[^>]*>/i, m => m + scripts) : html.replace(/^\s*<!doctype[^>]*>/i, m => m + scripts);
  }
  return `<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n${scripts}\n<style>[hidden]:not([hidden=until-found i]){display:none!important}</style>\n` + html;
}
