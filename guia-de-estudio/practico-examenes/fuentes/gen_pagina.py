#!/usr/bin/env python3
"""Arma la guía práctica de exámenes (todos los parciales y finales del repo, por tipo de problema)
con el mismo cascarón que las demás guías. Uso, desde la raíz del repo:

    python3 guia-de-estudio/practico-examenes/fuentes/gen_pagina.py

El contenido (recetas, problemas, resoluciones) está en contenido.py; los recortes de los enunciados
se hacen con recortes.py.
"""
import re, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from contenido import TIPOS, EXAMENES, OTROS, F, GH

ROOT = Path(__file__).resolve().parents[3]
G = ROOT / "guia-de-estudio"
OUTD = G / "practico-examenes"
SRC12 = (G / "unidad-01-02" / "index.html").read_text(encoding="utf8")
A = 'target="_blank" rel="noopener"'

s4 = (G / "unidad-04" / "fuentes" / "gen_pagina.py").read_text(encoding="utf8")
PRIO_CSS = re.search(r'PRIO_CSS = """(.*?)"""', s4, re.S).group(1)
CSS = PRIO_CSS + """
.exam-list { display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 12px; margin-top: 10px; }
.exam-list .sheet { margin: 0; }
.exam-list h3 { font-size: 16px; margin: 0 0 6px; }
.exam-list ol { margin: 0; padding-left: 20px; font-size: 14.5px; }
.exam-list li { margin: 2px 0; }
.tipo-tab td:first-child { white-space: nowrap; }
details.res > summary { color: var(--ok, #2e7d32); }
.feat .pg img { max-height: 460px; object-fit: contain; }
.otro-img { display: block; max-width: 100%; height: auto; border: 1px solid var(--line); border-radius: 8px; margin: 8px 0; }
.hoja-cta { display: flex; gap: 12px; align-items: center; flex-wrap: wrap; }
.formula { overflow-x: auto; overflow-y: hidden; }
.formula.fwrap { display: flex; flex-wrap: wrap; justify-content: center; gap: 10px 34px; align-items: center; }
.formula.fwrap .fpart { white-space: nowrap; }
@media (max-width: 640px) { mjx-container:not([display]) { display: inline-block; max-width: 100%; overflow-x: auto; overflow-y: hidden; vertical-align: middle; } }
.hoja-cta .btn { display: inline-block; padding: 8px 14px; border: 1px solid var(--line); border-radius: 8px; text-decoration: none; font-weight: 600; }
"""

head = SRC12[:SRC12.index('<header class="top">')]
tail = SRC12[SRC12.index("</main>") + len("</main>"):]
tail = tail.replace('"fisica2-u1-2-visto"', '"fisica2-practico-visto"')
tail = re.sub(r"<footer>.*?</footer>", (
    '<footer>\n  <div class="wrap">Guía armada con los parciales y finales de <a href="https://github.com/IgnacioQuintana57/fisica-2/tree/main/03-parciales" %s>03-parciales</a>. '
    'Las resoluciones son nuestras salvo donde se indica; las cuentas están verificadas con Python (<code>fuentes/calculos.py</code>). '
    'Hoja de fórmulas para imprimir: <a href="hoja-formulas.html">hoja-formulas.html</a> · <a href="hoja-formulas.pdf">PDF</a>.</div>\n</footer>') % A, tail, count=1, flags=re.S)
tail = re.sub(r"<!--AUTOEVAL-->.*?<!--/AUTOEVAL-->\n*", "", tail, flags=re.S)
head = head.replace("<title>Física II · Unidades I–II</title>", "<title>Física II · Práctico de examen</title>")
head = head.replace("</style>", CSS + "</style>", 1)

n_probs = sum(len(t["probs"]) for t in TIPOS)

header = '''<header class="top">
  <div class="wrap">
    <div class="eyebrow">Física II · Libre · Práctico de examen</div>
    <h1>Práctico: <span class="q">todos los parciales y finales, resueltos</span></h1>
    <p class="lead">Los %d problemas de los parciales y finales que hay en el repo (2020 a 2026), ordenados por los 11 tipos que se repiten (P1 a P11). Cada tipo arranca con la receta y las fórmulas; cada problema tiene el enunciado original, una pista, el resultado solo y la resolución paso a paso. Para imprimir y llevar: la <a href="hoja-formulas.html">hoja de fórmulas</a> (2 carillas A4).</p>
  </div>
</header>
''' % n_probs

tabs = ['<a href="#mapa">Cómo usarla</a>', '<a href="#examenes">Por examen</a>'] + [
    '<a href="#%s">%s</a>' % (t["id"], t["id"].upper()) for t in TIPOS] + ['<a href="#otros">Otras comisiones</a>']
nav = '<nav class="tabs" aria-label="Secciones">\n  <div class="wrap">\n    ' + "\n    ".join(tabs) + '\n    <span id="avance" aria-live="polite"></span>\n  </div>\n</nav>\n'

def link_ex(k):
    url, lab = F[k]
    return '<a href="%s" %s>%s</a>' % (url, A, lab)

# ---------- qué se toma ----------
filas = "".join('<tr><td><a href="#%s"><b>%s</b></a></td><td>%s</td><td>%d</td></tr>' % (
    t["id"], t["corto"], t["veces"], len(t["probs"])) for t in TIPOS)
mapa = '''<section class="block" id="mapa">
  <div class="sec-head"><h2>Cómo usar esta guía</h2><span class="tag">empezá por acá</span></div>
  <div class="prio-box must"><b>El práctico son 5 problemas</b> y siempre salen de estos tipos. En el 1er bloque (unidades I a V) casi seguro hay P1 cargas, P2 o P3, P4 RC y P5 Kirchhoff; en el 2º (VI a IX) P6 campo de corrientes, P7 partícula, P8 Faraday y P10 torque. Si tenés poco tiempo: leé la receta de cada tipo y hacé <b>el primer problema</b> de cada uno sin mirar la resolución.</div>
  <div class="sheet">
    <table class="prio-tab tipo-tab"><tr><th>Tipo</th><th>Cuándo salió</th><th>Problemas</th></tr>%s</table>
    <p class="note" style="margin-top:10px">Cómo practicar: tapá la resolución, hacé el problema, abrí <b>“Ver solo el resultado”</b> para controlar, y recién si no te dio abrí el paso a paso. Marcá 👁 / ✍ en el índice de la izquierda del portal. Los problemas que ya estaban en las guías de cada unidad tienen el link a la resolución larga.</p>
    <p class="note">Constantes: \\(k = 8{,}99\\times10^9\\) N·m²/C² · \\(\\varepsilon_0 = 8{,}85\\times10^{-12}\\) C²/N·m² · \\(\\mu_0 = 4\\pi\\times10^{-7}\\) T·m/A · \\(e = 1{,}6\\times10^{-19}\\) C · \\(m_e = 9{,}1\\times10^{-31}\\) kg · \\(m_p = 1{,}67\\times10^{-27}\\) kg · \\(g = 9{,}8\\) m/s².</p>
  </div>
  <div class="sheet hoja-cta">
    <div style="flex:1;min-width:220px"><h3 class="nocheck" style="margin:0">Hoja de fórmulas para imprimir</h3><p class="src" style="margin:4px 0 0">Dos carillas A4 con todas las ecuaciones que hacen falta para estos problemas, constantes y unidades.</p></div>
    <a class="btn" href="hoja-formulas.html" %s>Abrir hoja ↗</a> <a class="btn" href="hoja-formulas.pdf" %s>PDF A4 ↗</a>
  </div>
</section>
''' % (filas, A, A)

# ---------- por examen ----------
tit_de = {p["id"]: (t["id"], p) for t in TIPOS for p in t["probs"]}
cards = []
for nom, k, items in EXAMENES:
    lis = "".join('<li><a href="#%s">%s</a> <span class="src">· %s</span></li>' % (pid, lab, tit_de[pid][0].upper()) for pid, lab in items)
    cards.append('<div class="sheet"><h3 class="nocheck">%s</h3><p class="src" style="margin:0 0 6px">%s</p><ol>%s</ol></div>' % (nom, link_ex(k), lis))
examenes = '''<section class="block" id="examenes">
  <div class="sec-head"><h2>Simulacro: los exámenes completos</h2><span class="tag">2 horas con reloj</span></div>
  <p class="lead">Elegí un examen, poné 2 horas y hacé los problemas en orden desde estos links (cada uno te lleva al problema dentro de su tipo).</p>
  <div class="exam-list">%s</div>
</section>
''' % "".join(cards)

# ---------- tipos ----------
def prob_html(p, t, i):
    imgs = "".join('<a class="pg" href="media/ex/%s.webp" %s><img src="media/ex/%s.webp" alt="Enunciado: %s" loading="lazy"></a>' % (im, A, im, p["tit"]) for im in p["img"])
    src = 'Fuente: %s, %s' % (link_ex(p["ex"]), p["num"])
    if p.get("guia"):
        src += ' · resolución larga en la guía de la <a href="%s">%s</a>' % p["guia"]
    pasos = "".join("<li>%s</li>" % s for s in p["pasos"])
    extra = '<p class="note">%s</p>' % p["extra"] if p.get("extra") else ""
    return '''  <div class="sheet problem feat" id="%s">
    <div class="feat-tag">%s · problema %d de %d</div>
    <h3>%s</h3>
    <p class="src">%s</p>
    %s
    <details class="hint"><summary>Pista</summary><div class="inner">%s</div></details>
    <details class="res"><summary>Ver solo el resultado</summary><div class="inner"><div class="answer">%s</div></div></details>
    <details><summary>Resolución paso a paso</summary><div class="inner">
      <ol class="steps">%s</ol>
      %s<div class="answer">%s</div>
    </div></details>
  </div>
''' % (p["id"], t["corto"], i + 1, len(t["probs"]), p["tit"], src, imgs, p["hint"], p["resp"], pasos, extra, p["resp"])

secs = []
for t in TIPOS:
    body = "".join(prob_html(p, t, i) for i, p in enumerate(t["probs"]))
    secs.append('''<section class="block tema" id="%s">
  <div class="sec-head"><h2>%s</h2><span class="tag">%s</span></div>
  <div class="sheet receta">
    <h3 class="nocheck">Receta y fórmulas</h3>
    %s
  </div>
%s</section>
''' % (t["id"], t["tit"], t["veces"], t["receta"], body))

# ---------- otras comisiones ----------
SRCO = {"f22": GH + "03-parciales/practicos/fotos-parciales-practicos-celeste.pdf", "v1": "https://github.com/IgnacioQuintana57/fisica-2/tree/main/03-parciales/practicos/2020-pablo"}
otros = []
for o in OTROS:
    imgs = [o["img"]] + ([o["img2"]] if o.get("img2") else [])
    im = "".join('<details><summary>Ver el enunciado completo</summary><div class="inner"><a href="media/otros/%s.webp" %s><img class="otro-img" src="media/otros/%s.webp" alt="%s" loading="lazy"></a></div></details>' % (x, A, x, o["tit"]) for x in imgs)
    otros.append('''  <div class="sheet problem feat" id="%s">
    <div class="feat-tag">Otra comisión · para practicar de más</div>
    <h3>%s</h3>
    <p class="src">Archivo original: <a href="%s" %s>03-parciales</a></p>
    %s
    <details class="res"><summary>Respuestas</summary><div class="inner"><ul>%s</ul></div></details>
  </div>
''' % (o["id"], o["tit"], SRCO[o["src"]], A, im, "".join("<li>%s</li>" % r for r in o["resp"])))
otros_sec = '''<section class="block" id="otros">
  <div class="sec-head"><h2>Otras comisiones y años</h2><span class="tag">extra, si sobra tiempo</span></div>
  <p class="lead">Parciales de otras comisiones (2014, 2020, 2024). Tienen otro estilo (más literales o con otra geometría), pero los temas son los mismos. Van con las respuestas cortas.</p>
%s</section>
''' % "".join(otros)

def split_formulas(html):
    def rep(m):
        parts = [x.strip() for x in m.group(1).split(r"\qquad")]
        return '<div class="formula fwrap">' + "".join('<span class="fpart">\\(\\displaystyle %s\\)</span>' % x for x in parts) + "</div>"
    return re.sub(r'<div class="formula">\\\[(.*?)\\\]</div>', rep, html, flags=re.S)

main = '<main class="wrap">\n\n' + mapa + "\n" + examenes + "\n" + "\n".join(secs) + "\n" + otros_sec + "\n</main>"
main = split_formulas(main)
page = head + header + "\n" + nav + "\n" + main + tail
out = OUTD / "index.html"
out.write_text(page, encoding="utf8")
subprocess.run([sys.executable, str(G / "esqueleto" / "add_print.py"), str(out)], check=True)
print("ok:", out, n_probs, "problemas")
