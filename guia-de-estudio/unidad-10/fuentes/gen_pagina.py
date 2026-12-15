#!/usr/bin/env python3
"""Arma la página de la Unidad X (corriente alterna) con el mismo cascarón que las guías anteriores
y las marcas SÍ O SÍ / Para tener en cuenta de la Unidad IV. Uso, desde la raíz del repo:

    python3 guia-de-estudio/unidad-10/fuentes/gen_pagina.py
"""
import re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
G = ROOT / "guia-de-estudio"
U10 = G / "unidad-10"
SRC12 = (G / "unidad-01-02" / "index.html").read_text(encoding="utf8")
GH = "https://github.com/IgnacioQuintana57/fisica-2/blob/main/"
CUAD = GH + "01-guias-problemas/cuadernillo-problemas-2025-catedra.pdf"
ROC = GH + "01-guias-problemas/guia-rocchietti.pdf"
INT = CUAD
LABPDF = GH + "06-laboratorio/guia-laboratorios-2025-catedra.pdf"
VID = "https://drive.google.com/file/d/19FzLvEaifq0mAE93guoiMZfs1dHMU1hk/view"
VID2 = "https://drive.google.com/file/d/1R_efpKWtqaivSG_loKS28Ds_vFnZ0bNj/view"
A = 'target="_blank" rel="noopener"'

# CSS de prioridades: una sola fuente, la de la Unidad IV
s4 = (G / "unidad-04" / "fuentes" / "gen_pagina.py").read_text(encoding="utf8")
PRIO_CSS = re.search(r'PRIO_CSS = """(.*?)"""', s4, re.S).group(1)
LABFIG_CSS = """
.lab-fig { margin: 10px 0 12px; }
.lab-fig img { display: block; max-width: 100%; height: auto; max-height: 280px; border: 1px solid var(--line); border-radius: 8px; background: #fff; padding: 6px; margin: 0 auto; }
"""

# ---------- cascarón ----------
head = SRC12[:SRC12.index('<header class="top">')]
tail = SRC12[SRC12.index("</main>") + len("</main>"):]
tail = tail.replace('"fisica2-u1-2-visto"', '"fisica2-u10-visto"')
tail = re.sub(r"<footer>.*?</footer>", (
    '<footer>\n  <div class="wrap">Guía armada con el material del repo <a href="https://github.com/IgnacioQuintana57/fisica-2" %s>fisica-2</a>. '
    'Filminas de Pérez Lucero y Lazarte. Página anterior: '
    '<a href="../unidad-11/index.html">Unidad XI</a>. Fichas de laboratorio: <a href="../laboratorio/index.html">labs 1 a 11</a>.</div>\n</footer>') % A, tail, count=1, flags=re.S)
head = head.replace("<title>Física II · Unidades I–II</title>", "<title>Física II · Unidad X</title>")
head = head.replace("</style>", PRIO_CSS + LABFIG_CSS + "</style>", 1)

header = '''<header class="top">
  <div class="wrap">
    <div class="eyebrow">Física II · Libre · Unidad X · versión exprés</div>
    <h1>Unidad X: <span class="q">corriente alterna</span></h1>
    <p class="lead">Fasores, reactancias, RLC y resonancia, potencia. Es el <b>P11</b> del práctico (R, L y C por separado a 220 V y 50 Hz, final libre 2020) y salió 9 veces en coloquio, sobre todo el 10.2. Versión exprés: todos los conceptos con su marca <span class="prio must" style="margin-left:0">SÍ O SÍ</span> o <span class="prio read">Para tener en cuenta</span>, el P11 resuelto y el capítulo 11 del cuadernillo.</p>
  </div>
</header>

<nav class="tabs" aria-label="Secciones">
  <div class="wrap">
    <a href="#mapa">Qué se toma</a>
    <a href="#programa">Programa</a>
    <a href="#tema-1">1 · R, L, C</a>
    <a href="#tema-2">2 · RLC y potencia</a>
    <a href="#repaso">Repaso</a>
    <a href="#coloquio">Coloquio</a>
    <a href="#clases">Clases grabadas</a>
    <span id="avance" aria-live="polite"></span>
  </div>
</nav>
'''

mapa = '''<section class="block" id="mapa">
  <div class="sec-head"><h2>Qué se toma de esta unidad</h2><span class="tag">empezá por acá</span></div>
  <div class="prio-box must"><b>Si tenés una hora y media:</b> Tema 1 puntos 2 a 5 (eficaz, R, L y C con sus desfasajes y qué pasa en continua) con el P11 resuelto. Tema 2 puntos 1, 2, 4 y 6 (impedancia serie, diagrama de tensiones, resonancia y potencia media) con el 11.2.1 del cuadernillo.</div>
  <div class="sheet">
    <table class="prio-tab">
      <tr><th>Punto</th><th><span class="prio must" style="margin-left:0">SÍ O SÍ</span></th><th><span class="prio read">Para tener en cuenta</span></th></tr>
      <tr><td><b>10.1</b> Fasores</td><td>Valor eficaz \\(V/\\sqrt2\\)</td><td>Complejos, fasor, generador</td></tr>
      <tr><td><b>10.2</b> R, L, C</td><td>\\(X_L = \\omega L\\), \\(X_C = 1/\\omega C\\), desfasajes, comportamiento en continua · <b>P11</b></td><td>—</td></tr>
      <tr><td><b>10.3</b> RLC</td><td>Impedancia serie, diagrama de tensiones, resonancia \\(1/\\sqrt{LC}\\)</td><td>Paralelo y admitancia, generalización, aplicaciones</td></tr>
      <tr><td><b>10.4</b> Potencia</td><td>\\(P = V_{ef}I_{ef}\\cos\\varphi\\), L y C no consumen</td><td>Triángulo P, Q, S y corrección del factor de potencia</td></tr>
    </table>
  </div>
  <div class="overview">
    <div class="sheet">
      <h3>🎓 Coloquio</h3>
      <div class="chips" style="margin-bottom:8px">
        <span class="chip"><b>10.1</b> · 0/42</span><span class="chip hot"><b>10.2</b> · 5/42</span><span class="chip"><b>10.3</b> · 3/42</span><span class="chip"><b>10.4</b> · 1/42</span>
      </div>
      <p class="src">El 10.2 (circuitos resistivos, inductivos y capacitivos) es el más pedido.</p>
    </div>
    <div class="sheet">
      <h3>📐 Práctico</h3>
      <ul><li><b>P11:</b> impedancia y corriente eficaz de R, L y C por separado en alterna, y qué pasa con continua (final libre 2020, P6).</li></ul>
    </div>
    <div class="sheet">
      <h3>🔬 Laboratorio</h3>
      <ul><li>No hay laboratorio de alterna. El circuito RL (Lab 8) está en la U8.</li></ul>
    </div>
  </div>
</section>
'''

def pitem(href, pc, pt, pf, prio):
    cls = "pf hot" if "+" in pf else ("pf none" if pf == "no salió" else "pf")
    tag = '<span class="prio must">SÍ O SÍ</span>' if prio == "m" else '<span class="prio read">en parte para leer</span>'
    return '    <a class="pitem" href="#%s"><span class="pc">%s</span><span class="pt">%s %s</span><span class="%s">%s</span></a>\n' % (href, pc, pt, tag, cls, pf)

programa = ('<section class="block" id="programa">\n'
  '  <div class="sec-head"><h2>Programa de esta unidad</h2><span class="tag">texto oficial · tocá un punto para ir a su teoría</span></div>\n'
  '  <div class="sheet prog">\n'
  + pitem("t-fasores", "10.1", "Números complejos y fasores. Forma exponencial de un complejo. Fuente de corriente alterna: representaciones de la misma.", "no salió", "r")
  + pitem("t-fasores", "10.2", "Circuitos en corriente alterna: resistivos, inductivos y capacitivos. Reactancia inductiva y capacitiva.", "5/42 +", "m")
  + pitem("t-rlc", "10.3", "Circuito RLC en serie. Impedancia serie. Diagrama fasorial de tensiones y corriente. RLC en paralelo. Admitancia. Diagrama fasorial de corrientes y tensión. Generalización. Resonancia.", "3/42", "m")
  + pitem("t-rlc", "10.4", "Potencia y energía en corriente alterna. Diferentes tipos. Casos particulares.", "1/42", "m")
  + '  </div>\n  <p class="note">Texto del programa vigente (el de los modelos de coloquio 2025). En las clases grabadas de Lazarte esta unidad es la XI.</p>\n</section>\n')

# ---------- ejercicios que van a "Todos los prácticos" ----------
def mini(titulo, enun, nota, figs=(), src=None):
    f = "".join('\n    <p class="src"><a href="media/%s.webp" %s>Ver la figura (%s)</a></p>' % (p, A, lab) for p, lab in figs)
    s = '\n    <p class="src">%s</p>' % src if src else ""
    return ('<div class="sheet problem mini">\n    <h3>%s</h3>%s\n    <p>%s</p>%s\n'
            '    <p class="res-note">%s</p>\n  </div>') % (titulo, s, enun, f, nota)

def cuad(n, enun, nota, fig=None):
    return mini("Cuadernillo " + n, enun, nota, [("cuadernillo/" + fig, "página del cuadernillo")] if fig else [])

def roci(n, enun, nota, fig):
    return mini("Rocchietti " + n, enun, nota, [("rocchietti/" + fig, "página de Rocchietti")])

def pages(imgs, folder, alt):
    return '<div class="pages">' + "".join(
        '<a class="pg" href="media/%s/%s.webp" %s><img src="media/%s/%s.webp" alt="%s %s" loading="lazy"></a>' % (folder, i, A, folder, i, alt, i) for i in imgs) + "</div>"

def roc(titulo, rpages, nota=""):
    return ('<div class="sheet problem">\n    <h3>Guía de Rocchietti · %s</h3>\n'
            '    <p class="src">Fuente: <a href="%s" %s>Guía de problemas de Física II</a> (selección de Rubén Rocchietti). %s</p>\n'
            '    %s\n  </div>') % (titulo, ROC, A, nota, pages(rpages, "rocchietti", "Guía de Rocchietti, página"))

def inten(n, titulo, enun_img, sol_imgs, nota):
    sol = "".join('<a class="pg" href="media/intensivo/%s.webp" %s><img src="media/intensivo/%s.webp" alt="Resolución de la cátedra del %s" loading="lazy"></a>' % (i, A, i, n) for i in sol_imgs)
    return ('<div class="sheet problem">\n    <h3>Intensivo %s · %s</h3>\n'
            '    <p class="src">Fuente: <a href="%s" %s>práctico intensivo de Pérez Lucero y Lazarte</a> · %s</p>\n'
            '    <figure class="enun"><a class="pg" href="media/intensivo/%s.webp" %s><img src="media/intensivo/%s.webp" alt="Enunciado del %s" loading="lazy"></a></figure>\n'
            '    %s\n  </div>') % (n, titulo, INT, A, nota, enun_img, A, enun_img, n, ('<details><summary>Resolución de la cátedra</summary><div class="inner">%s</div></details>' % sol) if sol else "")

SUB_C = '<div class="subpart">Más ejercicios · <a href="%s" %s>cuadernillo 2025 de la cátedra</a>, capítulo 11 (con respuestas de la cátedra)</div>' % (CUAD, A)
SIN = "Sin resolución en el material."
TODOS = {
    1: [SUB_C,
        mini("Cuadernillo 11.2.2", "Circuito serie de R = 20 Ω y L = 20 mH con impedancia \\(40\\angle\\theta\\). Hallar θ y la frecuencia.", "Respuestas de la cátedra: 60° y 275 Hz. \\(\\cos\\theta = 20/40\\) → θ = 60°; \\(X_L = 40\\operatorname{sen}60° = 34{,}6\\) Ω → \\(\\omega = 34{,}6/0{,}02 = 1732\\) rad/s → \\(f = 276\\) Hz.", []),
        mini("Cuadernillo 11.2.3", "Sumar con el diagrama vectorial \\(i_1 = 14{,}14\\operatorname{sen}(\\omega t + 13{,}2°)\\) A e \\(i_2 = 8{,}95\\operatorname{sen}(\\omega t + 121{,}6°)\\) A.", "Respuesta de la cátedra: \\(10\\angle50°\\) (en eficaces). En componentes: \\(i_1 = (13{,}77;\\ 3{,}23)\\), \\(i_2 = (-4{,}69;\\ 7{,}62)\\); suma \\((9{,}08;\\ 10{,}85)\\): amplitud 14,15 A (10 A eficaces) a 50,1°.", [])],
    2: [SUB_C,
        mini("Cuadernillo 11.1.1 · resuelto por la cátedra", "400 mH, 4,43 µF y 500 Ω en serie a 50 Hz, con corriente máxima de 250 mA. a) Voltaje máximo. b) Desfasaje.", "Resolución de la cátedra: \\(X_L = 126\\) Ω, \\(X_C = 719\\) Ω, \\(|Z| = 776\\) Ω, \\(V_m = 194\\) V, \\(\\varphi = -49{,}9°\\). Está en la teoría del punto 1.", []),
        mini("Cuadernillo 11.2.7", "Un RLC serie sintoniza una FM de 99,7 MHz (el enunciado dice µHz, es un error), con R = 12 Ω y L = 1,4 µH. ¿Qué C hace falta?", "Respuesta de la cátedra: 1,82 pF. \\(C = 1/(\\omega^2L) = 1/[(2\\pi\\cdot99{,}7\\times10^6)^2\\cdot1{,}4\\times10^{-6}]\\).", []),
        mini("Cuadernillo 11.2.9", "Diagrama fasorial de impedancia a escala: R = 300 Ω, C = 11 µF, L = 0,2 H, f = 500/π Hz.", "Respuesta de la cátedra: 20°. \\(\\omega = 1000\\) rad/s; \\(X_L = 200\\) Ω, \\(X_C = 90{,}9\\) Ω; \\(\\varphi = \\operatorname{arctg}(109/300) = 20°\\), inductivo.", []),
        mini("Cuadernillo 11.2.4", "Transformador de 500 kVA a plena carga con factor de potencia 0,6 inductivo; se corrige a 0,9 con capacitores. a) Potencia reactiva de los capacitores. b) Porcentaje de carga del transformador después.", "Respuesta de la cátedra en b): 66,7 % (a quedó sin respuesta). \\(P = 300\\) kW, \\(Q_1 = 400\\) kVAR; con 0,9: \\(Q_2 = 300\\operatorname{tg}(25{,}8°) = 145\\) kVAR → capacitores de 255 kVAR. \\(S_2 = 300/0{,}9 = 333\\) kVA = 66,7 %.", [])],
}

def labcard(titulo, n, figs, items, nota=""):
    lis = "".join("      <li>%s</li>\n" % i for i in items)
    f = "".join('    <figure class="lab-fig"><img src="../laboratorio/media/%s.webp" alt="%s" loading="lazy"></figure>\n' % (fig, alt) for fig, alt in figs)
    return ('  <div class="sheet">\n    <h3>%s <span class="prio must">SÍ O SÍ</span></h3>\n'
            '    <p class="note" style="margin-top:0">En la <a href="%s" %s>guía de laboratorios 2025</a> es el <b>Laboratorio N° %s</b>. Ficha completa en las <a href="../laboratorio/index.html#lab-%s">fichas de laboratorio</a>.%s</p>\n'
            '%s    <ul>\n%s    </ul>\n  </div>\n') % (titulo, LABPDF, A, n, n, nota, f, lis)

LAB = {n: '<div class="part" data-part="lab">\n    <div class="part-h">③ Laboratorio</div>\n  <p class="note">Esta unidad no tiene laboratorio. El circuito RL virtual (Lab 8) está en la <a href="../unidad-08/index.html">Unidad VIII</a>; las fichas de todos, en <a href="../laboratorio/index.html">laboratorio</a>.</p>\n  </div>' for n in (1, 2)}

def old_tema(n):
    return ('<section class="block tema" id="tema-%d">\n  <div class="part" data-part="practico">\n%s\n  </div>\n%s\n</section>\n'
            % (n, "\n".join(TODOS[n]), LAB[n]))

repaso = '''<section class="block" id="repaso">
  <div class="sec-head"><h2>Repaso final de la Unidad X</h2><span class="tag">después de los 2 temas</span></div>
  <p class="lead">Hacé la autoevaluación y rehacé sin mirar el P11. Tenés que poder dibujar de memoria el diagrama fasorial de un RLC serie inductivo y el triángulo de impedancia.</p>
</section>

<section class="block" id="vf"></section>
'''

coloquio = '''<section class="block" id="coloquio">
  <div class="sec-head"><h2>Coloquio · cómo desarrollar el tema</h2><span class="tag">Bloque 3</span></div>
  <div class="sheet">
    <h3>10.1 y 10.2 · Fasores. Circuitos resistivo, inductivo y capacitivo <span class="chip hot" style="margin-left:6px"><b>5</b>/42</span> <span class="prio must">SÍ O SÍ</span></h3>
    <ol class="outline">
      <li>Generador (espira rotante) y tensión senoidal; valor medio cero y eficaz \\(V/\\sqrt2\\) con su significado (220 V, 311 V, 50 Hz).</li>
      <li>Fasor: vector giratorio; forma exponencial \\(|Z|e^{j\\varphi}\\); multiplicar por \\(j\\) es girar 90°.</li>
      <li>Resistor: \\(v = iR\\), en fase, diagrama.</li>
      <li>Inductor: \\(v = L\\,di/dt\\) → adelanta 90°, \\(X_L = \\omega L\\), crece con ω, en continua es un cable.</li>
      <li>Capacitor: \\(q = \\int i\\,dt\\) → atrasa 90°, \\(X_C = 1/\\omega C\\), baja con ω, en continua es un abierto.</li>
      <li>Gráficas de v e i en el tiempo y diagramas fasoriales de los tres.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-fasores">Tema 1</a>. Clase 11 hasta 13:01.</p>
  </div>
  <div class="sheet">
    <h3>10.3 · RLC serie y paralelo. Resonancia <span class="chip" style="margin-left:6px"><b>3</b>/42</span> <span class="prio must">SÍ O SÍ</span></h3>
    <ol class="outline">
      <li>Hipótesis: elementos ideales, régimen permanente.</li>
      <li>Serie: misma corriente; \\(\\vec Z = R + j(X_L - X_C)\\), triángulo de impedancia, \\(|Z|\\), \\(\\varphi\\).</li>
      <li>Diagrama fasorial de tensiones (caso inductivo).</li>
      <li>Paralelo: misma tensión; \\(\\vec Y = G + j(B_C - B_L)\\), diagrama de corrientes.</li>
      <li>Generalización: impedancias en serie y admitancias en paralelo se suman.</li>
      <li>Resonancia: \\(\\omega_0 = 1/\\sqrt{LC}\\); serie con corriente máxima, paralelo con corriente mínima; gráfica I(ω). Aplicación: sintonía.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-rlc">Tema 2</a>, puntos 1 a 5. Clase 11, 13:01 a 34:12.</p>
  </div>
  <div class="sheet">
    <h3>10.4 · Potencia y energía en alterna <span class="chip" style="margin-left:6px"><b>1</b>/42</span></h3>
    <ol class="outline">
      <li>Potencia instantánea \\(p = vi\\) y potencia media.</li>
      <li>Casos: R pura (\\(V_{ef}I_{ef}\\)), L o C puros (cero), caso general \\(V_{ef}I_{ef}\\cos\\varphi\\).</li>
      <li>Factor de potencia \\(R/|Z|\\); triángulo P, Q, S; por qué se corrige con capacitores.</li>
      <li>Energía: \\(P\\,t\\), kWh.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-rlc">Tema 2</a>, punto 6. Clase 11 desde 34:12.</p>
  </div>
</section>
'''

mas = '''<section class="block" id="mas-practica">
  <div class="sec-head"><h2>Más práctica</h2></div>
  <div class="sheet">
    <h3 class="nocheck">Para seguir practicando</h3>
    <ul>
      <li><a href="%s" %s>Cuadernillo 2025</a>, capítulo 11: están todos los ejercicios en esta página, con las respuestas de la cátedra.</li>
      <li>Sears, Zemansky, Young y Freedman, volumen 2, capítulo 31.</li>
    </ul>
  </div>
</section>
''' % (CUAD, A)

def vli(k, t, url, src):
    return '      <li data-k="%s" data-t="%s"><a href="%s" %s>%s</a> <span class="src">· %s</span></li>\n' % (k, t, url, A, t, src)

def vmom(k, t, base, src, moms, tr):
    m = "".join('<a href="%s?t=%d" %s>%s %s</a> ' % (base, int(mm) * 60 + int(ss), A, mm + ":" + ss, txt) for (mm, ss, txt) in moms)
    return ('      <li data-k="%s" data-t="%s"><a href="%s" %s>%s</a> <span class="src">· %s</span><div class="moms">%s<a class="tr" href="%s07-clases-grabadas/transcripciones/%s" %s>transcripción</a></div></li>\n'
            % (k, t, base, A, t, src, m, GH, tr, A))

clases = ('<section class="block" id="clases">\n'
  '  <div class="sec-head"><h2>Clases grabadas de esta unidad</h2><span class="tag">para ver o repasar</span></div>\n'
  '  <p class="lead">Si un link de Drive no abre, probalo con la cuenta <code>@mi.unc.edu.ar</code>. Lista completa en <a href="%s07-clases-grabadas/INDICE-VIDEOS.md" %s>el índice de videos</a>. En la numeración de Lazarte esta unidad es la "XI · Corriente alterna".</p>\n\n' % (GH, A)
  + '  <div class="sheet">\n    <h3 class="nocheck">Teórico · Gustavo Lazarte <span class="chip hot" style="margin-left:6px">recomendado</span></h3>\n'
  '    <p class="src">Una clase de 40 minutos, con transcripción.</p>\n    <ul class="vlist">\n'
  + vmom("laz-11", "11 · Corriente alterna", VID, "toda la unidad",
         [("01", "06", "Complejos"), ("04", "25", "Fasor"), ("05", "34", "Generador y eficaz"), ("07", "40", "R"), ("08", "42", "L"), ("10", "47", "C"), ("13", "01", "RLC serie"), ("20", "27", "Paralelo"), ("26", "50", "Resonancia"), ("29", "58", "Aplicaciones"), ("34", "12", "Potencia")], "11_CorrienteAlterna.md")
  + '    </ul>\n  </div>\n\n'
  '  <div class="sheet">\n    <h3 class="nocheck">Teórico · Rubén Rocchietti</h3>\n    <ul class="vlist">\n'
  + vli("roc-11-1", "XI · Corriente alterna, parte 1", "https://drive.google.com/file/d/1QIZVlGm2K9I0v7vvUaMVdI0ovpcBeCHk/view", "10.1 y 10.2")
  + vli("roc-11-2", "XI · Corriente alterna, parte 2", "https://drive.google.com/file/d/1fplgLkKScvbe1R5_qO6e9FeGLBuqekzN/view", "10.3 y 10.4")
  + '    </ul>\n  </div>\n</section>\n')

main = ('<main class="wrap">\n\n' + mapa + "\n" + programa + "\n" + "\n".join(old_tema(n) for n in (1, 2))
        + "\n" + repaso + "\n" + coloquio + "\n" + mas + "\n" + clases + "\n</main>")
page = head + header + "\n" + main + tail
page = re.sub(r"<!--AUTOEVAL-->.*?<!--/AUTOEVAL-->\n*", "", page, flags=re.S)
out = U10 / "index.html"
out.write_text(page, encoding="utf8")

# ---------- fuentes con {{STRIP}} expandido ----------
tmp = Path(tempfile.mkdtemp())
for f in (U10 / "fuentes" / "u10").iterdir():
    s = f.read_text(encoding="utf8")
    def strip(m):
        a, b = map(int, m.group(1).split("-"))
        return "".join('<button type="button" class="sl" data-n="%d" aria-label="Filmina %d"><img src="media/filminas/f%03d.webp" alt="Filmina %d de Pérez Lucero y Lazarte" loading="lazy"><span>%d</span></button>' % (n, n, n, n, n)
                       for n in range(a, b + 1) if (U10 / "media" / "filminas" / ("f%03d.webp" % n)).exists())
    (tmp / f.name).write_text(re.sub(r"\{\{STRIP:(\d+-\d+)\}\}", strip, s), encoding="utf8")

E = G / "esqueleto"
run = lambda *a: subprocess.run([sys.executable, *map(str, a)], check=True, cwd=E)
run(E / "build_unit.py", out, tmp)
o = out.read_text(encoding="utf8")
o = o.replace("y las páginas de la guía de Rocchietti con las resoluciones a mano de Calvo.", "(las respuestas que no son de la cátedra son nuestras).")
out.write_text(o, encoding="utf8")
run(E / "add_filminas.py", out, U10 / "fuentes" / "filminas.py")
if (U10 / "fuentes" / "autoeval.py").exists():
    run(E / "add_autoeval.py", out, U10 / "fuentes" / "autoeval.py")
shutil.rmtree(tmp)
print("ok:", out)
