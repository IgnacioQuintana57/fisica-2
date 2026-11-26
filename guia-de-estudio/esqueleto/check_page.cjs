// Verifica una guía después de armarla.
// Uso: node check_page.cjs <pagina-vieja.html> <pagina-nueva.html>
// - compara las claves de los checks (no se tiene que perder ninguna)
// - cuenta errores de MathJax y mide el ancho en un celular (390 px)
// Requiere playwright y `npm i mathjax@3.2.2` en esta carpeta (la página carga MathJax de un CDN).
const { chromium } = require('playwright');
const path = require('path');
const [oldPage, newPage] = process.argv.slice(2).map(p => path.resolve(p));
const MJ = path.join(__dirname, 'node_modules/mathjax/es5/tex-svg.js');

(async () => {
  const b = await chromium.launch();
  const keys = {};
  for (const f of [oldPage, newPage]) {
    const p = await b.newPage({ viewport: { width: 390, height: 900 } });
    await p.route(/cdnjs\.cloudflare\.com.*tex-svg/, r => r.fulfill({ path: MJ, contentType: 'application/javascript' }));
    await p.route(/fonts\.(googleapis|gstatic)/, r => r.abort());
    const errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.goto('file://' + f);
    await p.evaluate(() => window.MathJax && MathJax.startup && MathJax.startup.promise);
    await p.waitForTimeout(800);
    const info = await p.evaluate(() => ({
      merror: document.querySelectorAll('mjx-merror, [data-mjx-error]').length,
      width: document.documentElement.scrollWidth,
    }));
    await p.evaluate(() => localStorage.clear());
    await p.evaluate(() => document.querySelectorAll('.seen input').forEach(i => i.click()));
    keys[f] = await p.evaluate(() => Object.keys(JSON.parse(Object.values(localStorage)[0] || '{}')));
    await p.evaluate(() => localStorage.clear());
    console.log(path.basename(f), '| checks', keys[f].length, '| errores MathJax', info.merror, '| ancho', info.width, '| errores JS', errs);
    await p.close();
  }
  const n = new Set(keys[newPage]), o = new Set(keys[oldPage]);
  console.log('PERDIDAS:', keys[oldPage].filter(k => !n.has(k)));
  console.log('NUEVAS:', keys[newPage].filter(k => !o.has(k)));
  await b.close();
})();
