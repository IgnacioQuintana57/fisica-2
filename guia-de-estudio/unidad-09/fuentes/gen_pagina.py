#!/usr/bin/env python3
"""Arma la página de la Unidad IX (propiedades magnéticas) con el mismo cascarón que las guías anteriores
y las marcas SÍ O SÍ / Para tener en cuenta de la Unidad IV. Uso, desde la raíz del repo:

    python3 guia-de-estudio/unidad-09/fuentes/gen_pagina.py
"""
import re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
G = ROOT / "guia-de-estudio"
U9 = G / "unidad-09"
SRC12 = (G / "unidad-01-02" / "index.html").read_text(encoding="utf8")
GH = "https://github.com/IgnacioQuintana57/fisica-2/blob/main/"
CUAD = GH + "01-guias-problemas/cuadernillo-problemas-2025-catedra.pdf"
ROC = GH + "01-guias-problemas/guia-rocchietti.pdf"
INT = GH + "01-guias-problemas/practicos-intensivo-lazarte/09-propiedades-magneticas.pdf"
LABPDF = GH + "06-laboratorio/guia-laboratorios-2025-catedra.pdf"
VID = "https://drive.google.com/file/d/1S6JGoymlptC8kmmvtTJ5_mmbhbOFRc6I/view"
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
tail = tail.replace('"fisica2-u1-2-visto"', '"fisica2-u9-visto"')
tail = re.sub(r"<footer>.*?</footer>", (
    '<footer>\n  <div class="wrap">Guía armada con el material del repo <a href="https://github.com/IgnacioQuintana57/fisica-2" %s>fisica-2</a>. '
    'Filminas de Pérez Lucero y Lazarte. Página anterior: '
    '<a href="../unidad-08/index.html">Unidad VIII</a>. Fichas de laboratorio: <a href="../laboratorio/index.html">labs 1 a 11</a>.</div>\n</footer>') % A, tail, count=1, flags=re.S)
head = head.replace("<title>Física II · Unidades I–II</title>", "<title>Física II · Unidad IX</title>")
head = head.replace("</style>", PRIO_CSS + LABFIG_CSS + "</style>", 1)

header = '''<header class="top">
  <div class="wrap">
    <div class="eyebrow">Física II · Libre · Unidad IX · versión exprés</div>
    <h1>Unidad IX: <span class="q">propiedades magnéticas de la materia</span></h1>
    <p class="lead">Qué pasa cuando se pone un núcleo dentro de una bobina: los vectores B, M y H, los materiales dia, para y ferromagnéticos, la histéresis y los circuitos magnéticos (ley de Hopkinson). El 9.1 salió 7 veces en coloquio y el preguntero tiene muchas V/F de esta unidad. Versión exprés: todos los conceptos con su marca <span class="prio must" style="margin-left:0">SÍ O SÍ</span> o <span class="prio read">Para tener en cuenta</span> y el intensivo resuelto por la cátedra.</p>
  </div>
</header>

<nav class="tabs" aria-label="Secciones">
  <div class="wrap">
    <a href="#mapa">Qué se toma</a>
    <a href="#programa">Programa</a>
    <a href="#tema-1">1 · B, M y H</a>
    <a href="#tema-2">2 · Histéresis y Hopkinson</a>
    <a href="#repaso">Repaso</a>
    <a href="#coloquio">Coloquio</a>
    <a href="#clases">Clases grabadas</a>
    <span id="avance" aria-live="polite"></span>
  </div>
</nav>
'''

mapa = '''<section class="block" id="mapa">
  <div class="sec-head"><h2>Qué se toma de esta unidad</h2><span class="tag">empezá por acá</span></div>
  <div class="prio-box must"><b>Si tenés una hora y cuarto:</b> el Tema 1 entero (la cadena \\(k_m\\) → M → H → \\(\\chi\\) → \\(B = \\mu_0(H + M)\\) y los tres modelos) con el 36.3 del intensivo. Del Tema 2: el ciclo de histéresis y Hopkinson con el 38.1. Después, la autoevaluación: tiene 13 V/F del preguntero.</div>
  <div class="sheet">
    <table class="prio-tab">
      <tr><th>Punto</th><th><span class="prio must" style="margin-left:0">SÍ O SÍ</span></th><th><span class="prio read">Para tener en cuenta</span></th></tr>
      <tr><td><b>9.1</b> B, M, H</td><td>\\(k_m\\), clasificación, M, H y Ampère generalizada, \\(\\chi\\), \\(B = \\mu_0(H + M)\\), modelos dia, para y ferro</td><td>Detalle del modelo de dos electrones</td></tr>
      <tr><td><b>9.2</b> Ferromagnéticos</td><td>Curva de primera imanación, saturación, ciclo de histéresis, energía del ciclo</td><td>Temperatura de Curie, desmagnetización</td></tr>
      <tr><td><b>9.3</b> Circuitos magnéticos</td><td>Reluctancia y ley de Hopkinson, entrehierro</td><td>Serie y paralelo</td></tr>
      <tr><td><b>9.4</b> Imán permanente</td><td>—</td><td>Los tres vectores en una barra, campo desmagnetizante</td></tr>
    </table>
  </div>
  <div class="overview">
    <div class="sheet">
      <h3>🎓 Coloquio</h3>
      <div class="chips" style="margin-bottom:8px">
        <span class="chip hot"><b>9.1</b> · 7/42</span><span class="chip"><b>9.2</b> · 2/42</span><span class="chip"><b>9.3</b> · 2/42</span><span class="chip"><b>9.4</b> · 0/42</span>
      </div>
      <p class="src">El 9.1 es el tema del bloque 3 más pedido después de Maxwell.</p>
    </div>
    <div class="sheet">
      <h3>📐 Práctico</h3>
      <ul><li>Ningún problema del final (P1 a P11) es de esta unidad; los ejercicios de toroide y entrehierro del intensivo sirven para el teórico.</li></ul>
    </div>
    <div class="sheet">
      <h3>🔬 Laboratorio</h3>
      <ul><li>No hay laboratorio de esta unidad.</li></ul>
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
  + pitem("t-magnetizacion", "9.1", "Campos magnéticos en los medios materiales. Permeabilidad. Clasificación. Vector magnetización. Corrientes magnetizantes. Vector excitación. Susceptibilidad. Relación entre los tres vectores. Modelos del dia, para y ferromagnetismo.", "7/42 +", "m")
  + pitem("t-ferro", "9.2", "Sustancias ferromagnéticas. Curvas características. Ciclo de histéresis. Energía del ciclo.", "2/42", "m")
  + pitem("t-ferro", "9.3", "Circuitos magnéticos. Ley de Hopkinson.", "2/42", "m")
  + pitem("t-ferro", "9.4", "Cuerpos magnetizados. Los tres vectores en un imán permanente. Polos o masas magnéticas. Campo desmagnetizante.", "no salió", "r")
  + '  </div>\n  <p class="note">Texto del programa vigente (el de los modelos de coloquio 2025).</p>\n</section>\n')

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

SUB_I = '<div class="subpart">Práctico intensivo de Pérez Lucero y Lazarte · con resolución de la cátedra</div>'
SUB_C = '<div class="subpart">Más ejercicios · <a href="%s" %s>cuadernillo 2025 de la cátedra</a>, capítulo 9 (con respuestas de la cátedra)</div>' % (CUAD, A)
SIN = "Sin resolución en el material."
TODOS = {
    1: [SUB_C,
        mini("Cuadernillo 9.2.1", "¿Cuál es la permeabilidad relativa de un material con susceptibilidad \\(10^{-4}\\)?", "Respuesta de la cátedra: 1,0001. \\(k_m = 1 + \\chi_r\\): es paramagnético.", []),
        mini("Cuadernillo 9.2.8", "Solenoide con núcleo de hierro, sección 10 cm², flujo 1,4 mWb, L = 0,44 H, largo 1 m. a) Permeabilidad del núcleo. b) Corriente.", "Respuestas de la cátedra: 1400 y 1,6 A. a) \\(B = \\Phi/S = 1{,}4\\) T; falta la curva B(H) del hierro (el problema la supone): con 1,4 T da \\(H \\approx 800\\) A/m y \\(\\mu_r = B/\\mu_0H \\approx 1400\\). b) \\(NI = Hl = 800\\) A·v y \\(L = N\\Phi/I\\) da \\(N = 314\\,I\\): \\(314I^2 = 800\\), \\(I = 1{,}6\\) A.", []),
        mini("Cuadernillo 9.2.9", "Susceptibilidad del alumbre férrico amónico a distintas temperaturas: graficar \\(1/\\chi\\) contra T y ver si cumple la ley de Curie.", "Respuesta de la cátedra: constante de Curie 0,194 K. Si \\(\\chi = C/T\\), \\(1/\\chi\\) contra T es una recta por el origen: con 300 K y \\(6{,}5\\times10^{-4}\\), \\(C = \\chi T = 0{,}195\\) K.", [])],
    2: [SUB_I,
        inten("36.4", "B en un toroide lleno de hierro dulce, con la curva de imanación", "i04", ["i05"], "es el 9.2.3 · \\(H = B_0/\\mu_0 = 796\\) A/m; de la curva, \\(J = 1{,}65\\) T; \\(B = J + B_0 = 1{,}651\\) T"),
        SUB_C,
        mini("Cuadernillo 9.2.10", "Electroimán del ciclotrón del MIT: entrehierro de 14 cm, 5,5 m de hierro de 1,3 m de diámetro, polos de 107 cm, \\(\\chi = 5400\\), dos bobinas de 1000 espiras. ¿Qué corriente da 1 T en el entrehierro?", "Respuesta de la cátedra: 55,7 A. \\(\\Phi = 1\\cdot\\pi(0{,}535)^2 = 0{,}90\\) Wb. Aire: \\(Hl = (1/\\mu_0)\\cdot0{,}14 = 111\\,400\\) A·v. Hierro: \\(B = 0{,}90/1{,}33 = 0{,}68\\) T, \\(H = B/\\mu_0\\mu_r = 100\\) A/m, \\(Hl = 550\\) A·v. Total ≈ 112 000 A·v con 2000 espiras: 56 A. Casi todo es el entrehierro.", []),
        mini("Cuadernillo 9.2.11", "Tabla B(H) del acero al silicio: permeabilidad máxima, inicial y a H = 800 000 A/m; graficar.", "Respuestas de la cátedra: 0,0108; 0,005 y \\(3{,}7\\times10^{-6}\\) Wb/A·m. μ = B/H en cada punto: máxima cerca de H = 40–50 (0,43/40 = 0,0108), inicial 0,05/10 = 0,005 y en saturación 2,92/800 000. Es la curva de la filmina 310 con números.", [])],
}

def labcard(titulo, n, figs, items, nota=""):
    lis = "".join("      <li>%s</li>\n" % i for i in items)
    f = "".join('    <figure class="lab-fig"><img src="../laboratorio/media/%s.webp" alt="%s" loading="lazy"></figure>\n' % (fig, alt) for fig, alt in figs)
    return ('  <div class="sheet">\n    <h3>%s <span class="prio must">SÍ O SÍ</span></h3>\n'
            '    <p class="note" style="margin-top:0">En la <a href="%s" %s>guía de laboratorios 2025</a> es el <b>Laboratorio N° %s</b>. Ficha completa en las <a href="../laboratorio/index.html#lab-%s">fichas de laboratorio</a>.%s</p>\n'
            '%s    <ul>\n%s    </ul>\n  </div>\n') % (titulo, LABPDF, A, n, n, nota, f, lis)

LAB = {n: '<div class="part" data-part="lab">\n    <div class="part-h">③ Laboratorio</div>\n  <p class="note">Esta unidad no tiene laboratorio. Las fichas de todos están en <a href="../laboratorio/index.html">laboratorio</a>.</p>\n  </div>' for n in (1, 2)}

def old_tema(n):
    return ('<section class="block tema" id="tema-%d">\n  <div class="part" data-part="practico">\n%s\n  </div>\n%s\n</section>\n'
            % (n, "\n".join(TODOS[n]), LAB[n]))

repaso = '''<section class="block" id="repaso">
  <div class="sec-head"><h2>Repaso final de la Unidad IX</h2><span class="tag">después de los 2 temas</span></div>
  <p class="lead">Hacé la autoevaluación (tiene muchas V/F del preguntero). En una hoja: la deducción de H en el toroide y el ciclo de histéresis dibujado con \\(B_r\\) y \\(H_c\\) marcados.</p>
</section>

<section class="block" id="vf"></section>
'''

coloquio = '''<section class="block" id="coloquio">
  <div class="sec-head"><h2>Coloquio · cómo desarrollar el tema</h2><span class="tag">Bloque 3</span></div>
  <div class="sheet">
    <h3>9.1 · Campos magnéticos en medios materiales. Los tres vectores <span class="chip hot" style="margin-left:6px"><b>7</b>/42</span> <span class="prio must">SÍ O SÍ</span></h3>
    <ol class="outline">
      <li>Toroide: \\(B_0 = \\mu_0NI/2\\pi R_m\\); con núcleo, \\(B = k_mB_0\\), \\(\\mu = k_m\\mu_0\\).</li>
      <li>Clasificación: dia, para y ferro con su \\(k_m\\), dependencia con \\(B_0\\) y T, y ejemplos.</li>
      <li>Modelo de Ampère: corrientes magnetizantes; \\(\\vec M = \\sum d\\vec m/dV\\); en el toroide \\(M = I_mN/l\\) y \\(\\oint\\vec M\\cdot d\\vec l = NI_m\\).</li>
      <li>Ampère con \\(I + I_m\\) → \\(\\vec H = \\vec B/\\mu_0 - \\vec M\\), \\(\\oint\\vec H\\cdot d\\vec l = NI\\) (fmm): ley de Ampère generalizada.</li>
      <li>\\(\\chi_r = M/H\\), \\(B = B_0(1 + \\chi_r)\\), \\(k_m = 1 + \\chi_r\\).</li>
      <li>Modelos: diamagnetismo con los dos electrones y Lorentz; paramagnetismo con dipolos propios; ferromagnetismo con dominios.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-magnetizacion">Tema 1</a>. Clase 09 hasta 15:06.</p>
  </div>
  <div class="sheet">
    <h3>9.2 · Sustancias ferromagnéticas. Histéresis <span class="chip" style="margin-left:6px"><b>2</b>/42</span> <span class="prio must">SÍ O SÍ</span></h3>
    <ol class="outline">
      <li>Anillo de Rowland desmagnetizado: curva B(H) no lineal, μ(H) con máximo, saturación (M constante).</li>
      <li>Ciclo: primera imanación, remanencia \\(B_r = \\mu_0M\\), coercitividad \\(H_c\\), lazo completo; memoria.</li>
      <li>Desmagnetización: alterna decreciente o temperatura de Curie.</li>
      <li>Energía del ciclo: área en J/m³, se disipa como calor (más Foucault); materiales duros y blandos.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-ferro">Tema 2</a>, puntos 1 y 2. Clase 09, 15:06 a 20:36.</p>
  </div>
  <div class="sheet">
    <h3>9.3 · Circuitos magnéticos. Hopkinson <span class="chip" style="margin-left:6px"><b>2</b>/42</span> <span class="prio must">SÍ O SÍ</span></h3>
    <ol class="outline">
      <li>Circuito magnético: el camino cerrado de las líneas de B.</li>
      <li>\\(\\oint\\vec H\\cdot d\\vec l = NI\\) con \\(H = \\Phi/\\mu S\\) → \\(\\Phi\\oint dl/\\mu S = NI\\): reluctancia y \\(\\Phi = NI/\\mathcal R\\).</li>
      <li>Analogía con Ohm; anillo de Rowland; serie y paralelo; el entrehierro.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-ferro">Tema 2</a>, punto 4. Clase 09 desde 24:00.</p>
  </div>
  <div class="sheet">
    <h3>9.4 · Imán permanente <span class="chip" style="margin-left:6px"><b>0</b>/42</span></h3>
    <ol class="outline">
      <li>Barra magnetizada uniforme, sin corriente de conducción.</li>
      <li>Líneas de B (cerradas), de \\(\\mu_0M\\) (solo adentro) y de \\(\\mu_0H\\) (de N a S, opuesta a B adentro: campo desmagnetizante).</li>
      <li>Por qué: \\(\\oint\\vec H\\cdot d\\vec l = 0\\). Polos o masas magnéticas.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-ferro">Tema 2</a>, punto 3. Clase 09, 20:36 a 24:00.</p>
  </div>
</section>
'''

mas = '''<section class="block" id="mas-practica">
  <div class="sec-head"><h2>Más práctica</h2></div>
  <div class="sheet">
    <h3 class="nocheck">Para seguir practicando</h3>
    <ul>
      <li>El <a href="%s" %s>intensivo de Lazarte</a> tiene 4 ejercicios de esta unidad, todos resueltos: están en esta página.</li>
      <li><a href="%s" %s>Cuadernillo 2025</a>, capítulo 9, y <a href="%s" %s>guía de Rocchietti</a>, secciones 36 a 38.</li>
    </ul>
  </div>
</section>
''' % (INT, A, CUAD, A, ROC, A)

def vli(k, t, url, src):
    return '      <li data-k="%s" data-t="%s"><a href="%s" %s>%s</a> <span class="src">· %s</span></li>\n' % (k, t, url, A, t, src)

def vmom(k, t, base, src, moms, tr):
    m = "".join('<a href="%s?t=%d" %s>%s %s</a> ' % (base, int(mm) * 60 + int(ss), A, mm + ":" + ss, txt) for (mm, ss, txt) in moms)
    return ('      <li data-k="%s" data-t="%s"><a href="%s" %s>%s</a> <span class="src">· %s</span><div class="moms">%s<a class="tr" href="%s07-clases-grabadas/transcripciones/%s" %s>transcripción</a></div></li>\n'
            % (k, t, base, A, t, src, m, GH, tr, A))

clases = ('<section class="block" id="clases">\n'
  '  <div class="sec-head"><h2>Clases grabadas de esta unidad</h2><span class="tag">para ver o repasar</span></div>\n'
  '  <p class="lead">Si un link de Drive no abre, probalo con la cuenta <code>@mi.unc.edu.ar</code>. Lista completa en <a href="%s07-clases-grabadas/INDICE-VIDEOS.md" %s>el índice de videos</a>.</p>\n\n' % (GH, A)
  + '  <div class="sheet">\n    <h3 class="nocheck">Teórico · Gustavo Lazarte <span class="chip hot" style="margin-left:6px">recomendado</span></h3>\n'
  '    <p class="src">Una clase de 28 minutos, con transcripción.</p>\n    <ul class="vlist">\n'
  + vmom("laz-09", "09 · Propiedades magnéticas", VID, "toda la unidad",
         [("00", "01", "Toroide"), ("01", "04", "Clasificación"), ("03", "08", "Magnetización"), ("07", "23", "Excitación H"), ("09", "38", "Susceptibilidad"), ("10", "50", "Modelos"), ("15", "06", "Ferro"), ("17", "20", "Histéresis"), ("20", "36", "Imán"), ("24", "00", "Hopkinson")], "09_PropiedadesMagneticas.md")
  + '    </ul>\n  </div>\n\n'
  '  <div class="sheet">\n    <h3 class="nocheck">Teórico · Rubén Rocchietti</h3>\n    <ul class="vlist">\n'
  + vli("roc-9-1", "IX · Propiedades magnéticas, parte 1", "https://drive.google.com/file/d/1RqJVWtRqFMum-gUDweM18n9wO8byN6b-/view", "9.1")
  + vli("roc-9-2", "IX · Propiedades magnéticas, parte 2", "https://drive.google.com/file/d/139DuBt0y-flW8ohrU6uOei3xiJp9s9CE/view", "9.2 a 9.4")
  + '    </ul>\n  </div>\n</section>\n')

main = ('<main class="wrap">\n\n' + mapa + "\n" + programa + "\n" + "\n".join(old_tema(n) for n in (1, 2))
        + "\n" + repaso + "\n" + coloquio + "\n" + mas + "\n" + clases + "\n</main>")
page = head + header + "\n" + main + tail
page = re.sub(r"<!--AUTOEVAL-->.*?<!--/AUTOEVAL-->\n*", "", page, flags=re.S)
out = U9 / "index.html"
out.write_text(page, encoding="utf8")

# ---------- fuentes con {{STRIP}} expandido ----------
tmp = Path(tempfile.mkdtemp())
for f in (U9 / "fuentes" / "u9").iterdir():
    s = f.read_text(encoding="utf8")
    def strip(m):
        a, b = map(int, m.group(1).split("-"))
        return "".join('<button type="button" class="sl" data-n="%d" aria-label="Filmina %d"><img src="media/filminas/f%03d.webp" alt="Filmina %d de Pérez Lucero y Lazarte" loading="lazy"><span>%d</span></button>' % (n, n, n, n, n)
                       for n in range(a, b + 1) if (U9 / "media" / "filminas" / ("f%03d.webp" % n)).exists())
    (tmp / f.name).write_text(re.sub(r"\{\{STRIP:(\d+-\d+)\}\}", strip, s), encoding="utf8")

E = G / "esqueleto"
run = lambda *a: subprocess.run([sys.executable, *map(str, a)], check=True, cwd=E)
run(E / "build_unit.py", out, tmp)
o = out.read_text(encoding="utf8")
o = o.replace("y las páginas de la guía de Rocchietti con las resoluciones a mano de Calvo.", "y los de la guía de Rocchietti (Calvo no resolvió esta unidad: las respuestas son nuestras).")
out.write_text(o, encoding="utf8")
run(E / "add_filminas.py", out, U9 / "fuentes" / "filminas.py")
if (U9 / "fuentes" / "autoeval.py").exists():
    run(E / "add_autoeval.py", out, U9 / "fuentes" / "autoeval.py")
shutil.rmtree(tmp)
print("ok:", out)
