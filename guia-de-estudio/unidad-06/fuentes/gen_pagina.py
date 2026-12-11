#!/usr/bin/env python3
"""Arma la página de la Unidad VI (campo magnético) con el mismo cascarón que las guías anteriores
y las marcas SÍ O SÍ / Para tener en cuenta de la Unidad IV. Uso, desde la raíz del repo:

    python3 guia-de-estudio/unidad-06/fuentes/gen_pagina.py
"""
import re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
G = ROOT / "guia-de-estudio"
U6 = G / "unidad-06"
SRC12 = (G / "unidad-01-02" / "index.html").read_text(encoding="utf8")
GH = "https://github.com/IgnacioQuintana57/fisica-2/blob/main/"
CUAD = GH + "01-guias-problemas/cuadernillo-problemas-2025-catedra.pdf"
ROC = GH + "01-guias-problemas/guia-rocchietti.pdf"
INT = GH + "01-guias-problemas/practicos-intensivo-lazarte/06-campo-magnetico.pdf"
LABPDF = GH + "06-laboratorio/guia-laboratorios-2025-catedra.pdf"
VID = "https://drive.google.com/file/d/1hejntUIdJGB9a49cPodSLe1KDvFp72j9/view"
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
tail = tail.replace('"fisica2-u1-2-visto"', '"fisica2-u6-visto"')
tail = re.sub(r"<footer>.*?</footer>", (
    '<footer>\n  <div class="wrap">Guía armada con el material del repo <a href="https://github.com/IgnacioQuintana57/fisica-2" %s>fisica-2</a>. '
    'Filminas de Pérez Lucero y Lazarte. Página anterior: '
    '<a href="../unidad-05/index.html">Unidad V</a>. Fichas de laboratorio: <a href="../laboratorio/index.html">labs 1 a 11</a>.</div>\n</footer>') % A, tail, count=1, flags=re.S)
head = head.replace("<title>Física II · Unidades I–II</title>", "<title>Física II · Unidad VI</title>")
head = head.replace("</style>", PRIO_CSS + LABFIG_CSS + "</style>", 1)

header = '''<header class="top">
  <div class="wrap">
    <div class="eyebrow">Física II · Libre · Unidad VI</div>
    <h1>Unidad VI: el <span class="q">campo magnético</span> de las corrientes</h1>
    <p class="lead">Una unidad corta y que rinde: el P6 del final (dos conductores paralelos) sale de acá, en coloquio cada uno de sus tres puntos salió 3/42 (y otras 3 veces las aplicaciones del 6.1), y el Lab 9 (galvanómetro de tangentes) es una bobina plana. Cada punto está marcado <span class="prio must" style="margin-left:0">SÍ O SÍ</span> o <span class="prio read">Para tener en cuenta</span>.</p>
  </div>
</header>

<nav class="tabs" aria-label="Secciones">
  <div class="wrap">
    <a href="#mapa">Qué se toma</a>
    <a href="#programa">Programa</a>
    <a href="#tema-1">1 · Biot-Savart</a>
    <a href="#tema-2">2 · Solenoide</a>
    <a href="#tema-3">3 · Ampère</a>
    <a href="#repaso">Repaso</a>
    <a href="#clases">Clases grabadas</a>
    <span id="avance" aria-live="polite"></span>
  </div>
</nav>
'''

mapa = '''<section class="block" id="mapa">
  <div class="sec-head"><h2>Qué se toma de esta unidad</h2><span class="tag">empezá por acá</span></div>
  <div class="prio-box must"><b>Si tenés una hora y media:</b> Tema 1, puntos 3 a 7 (Biot-Savart, conductor recto, superposición, espira y bobina) con los ejercicios 1 y 2, que son el P6. Tema 3 completo (Ampère: conductor, interior, solenoide, toroide) con el ejercicio 1. Del Tema 2, solo los puntos 3 y 4 (fórmulas del centro y solenoide largo). La ficha del Lab 9.</div>
  <div class="sheet">
    <table class="prio-tab">
      <tr><th>Punto</th><th><span class="prio must" style="margin-left:0">SÍ O SÍ</span></th><th><span class="prio read">Para tener en cuenta</span></th></tr>
      <tr><td><b>6.1</b> Biot-Savart</td><td>Carga en movimiento · ley de Biot-Savart con su deducción · conductor recto (tramo e infinito) y mano derecha · superposición de cables paralelos · espira y bobina sobre el eje · <b>P6 del práctico</b> · Lab 9</td><td>Historia, imanes y líneas de campo</td></tr>
      <tr><td><b>6.2</b> Solenoide</td><td>Campo en el centro y en los extremos · solenoide largo \\(\\mu_0NI/L\\)</td><td>Deducción por Biot-Savart con \\(\\varphi_1\\), \\(\\varphi_2\\) · solenoide corto</td></tr>
      <tr><td><b>6.3</b> Ampère</td><td>Todo: enunciado con la corriente neta, conductor afuera y adentro con el gráfico \\(B(r)\\), solenoide largo, toroide con los tres caminos · salió en los dos 2º parciales</td><td>—</td></tr>
    </table>
  </div>
  <div class="overview">
    <div class="sheet">
      <h3>🎓 Coloquio</h3>
      <div class="chips" style="margin-bottom:8px">
        <span class="chip hot"><b>6.1</b> Biot-Savart · 3/42 (+3)</span>
        <span class="chip"><b>6.2</b> Solenoide · 3/42</span>
        <span class="chip"><b>6.3</b> Ampère · 3/42</span>
      </div>
      <p class="src">Veces que salió en 42 coloquios (salidores 22-23); el "+3" son las veces que salieron las aplicaciones del 6.1 (recto, espira, bobina). Los guiones para desarrollar cada punto están más abajo, en "Coloquio".</p>
    </div>
    <div class="sheet">
      <h3>📐 Práctico</h3>
      <ul>
        <li><b>P6:</b> campo de dos conductores rectos paralelos en un punto y dónde se anula (2º parcial 2025, problemas 1 y 4).</li>
        <li>Espira cuadrada por Biot-Savart y toroide por Ampère (2º parcial de mayo 2026).</li>
      </ul>
    </div>
    <div class="sheet">
      <h3>🔬 Laboratorio</h3>
      <ul>
        <li><b>Lab 9</b> Galvanómetro de tangentes: resumen en el Tema 1 y <a href="../laboratorio/index.html#lab-9">ficha completa</a>.</li>
      </ul>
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
  + pitem("t-biot", "6.1", "Campo de una carga en movimiento. Ley de Biot-Savart. Conductor recto, espira, eje de bobina.", "3/42 +3", "m")
  + pitem("t-solenoide", "6.2", "Campo de un solenoide por la ley elemental. Solenoide corto.", "3/42", "r")
  + pitem("t-ampere", "6.3", "Ley de Ampère. Interior de un conductor, solenoide largo, toroide.", "3/42", "m")
  + '  </div>\n  <p class="note">Texto del programa vigente (el de los modelos de coloquio 2025). Del 6.2 es para leer la deducción completa y el solenoide corto; las fórmulas del centro, de los extremos y del solenoide largo son SÍ O SÍ.</p>\n</section>\n')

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
            '    <details><summary>Resolución de la cátedra</summary><div class="inner">%s</div></details>\n  </div>') % (n, titulo, INT, A, nota, enun_img, A, enun_img, n, sol)

SUB_I = '<div class="subpart">Práctico intensivo de Pérez Lucero y Lazarte · con resolución de la cátedra</div>'
SUB_C = '<div class="subpart">Más ejercicios · <a href="%s" %s>cuadernillo 2025 de la cátedra</a> (sin respuestas)</div>' % (CUAD, A)
SUB_R = '<div class="subpart">Guía de Rocchietti (sin resoluciones de Calvo para esta unidad: las respuestas son nuestras)</div>'
SIN = "Sin resolución en el material."
TODOS = {
    1: [SUB_I,
        inten("22.4", "Dos alambres paralelos de 5 A a 40 cm", "i02", ["i03"], "es el 6.2.2 del cuadernillo · mismo sentido: 0 en el medio; opuestos: \\(10^{-5}\\) T"),
        inten("23.3", "Media espira: demostrar que B = µ0I/4a", "i04", ["i05"], "es el 6.2.4 del cuadernillo · los tramos rectos no aportan porque \\(d\\vec l \\parallel \\hat r\\)"),
        inten("23.4", "Cuadrado de 0,4 m con 10 A y la misma longitud en círculo", "i06", ["i07", "i08"],
              "es el 6.2.5 del cuadernillo · cuadrado \\(2{,}83\\times10^{-5}\\) T · círculo: con \\(R = 1{,}6/2\\pi = 0{,}255\\) m da \\(2{,}47\\times10^{-5}\\) T (la cátedra redondea \\(R = 0{,}25\\) m y da \\(2{,}51\\times10^{-5}\\) T)"),
        SUB_C,
        mini("Cuadernillo 6.1.1 · resuelto por la cátedra", "Campo creado por un conductor de 1 m de largo con 1 A en un punto enfrente de su mitad, a 1 m de distancia.",
             "Resolución de la cátedra con la fórmula de los ángulos: \\(B = \\dfrac{\\mu_0I}{4\\pi a}(\\cos\\alpha - \\cos\\beta) = 10^{-7}(\\cos63{,}43° - \\cos116{,}56°) = 8{,}9\\times10^{-8}\\) T, entrante. Con la del tramo: \\(10^{-7}\\cdot\\dfrac{1}{1\\cdot\\sqrt{1{,}25}} = 8{,}9\\times10^{-8}\\) T ✓.",
             [("cuadernillo/p47", "enunciado y resolución")]),
        cuad("6.2.1", "Alambre recto y largo con 5 A sobre el eje \\(x\\). Dirección y módulo de \\(B\\) en \\((3, 2, 0)\\) m.", "Es el 22.1 de Rocchietti. Distancia al cable: 2 m (la coordenada \\(x\\) no importa). \\(B = 2\\times10^{-7}\\cdot5/2 = 5\\times10^{-7}\\) T; \\(\\hat\\imath\\times\\hat\\jmath = \\hat k\\): dirección \\(+z\\).", "p48"),
        cuad("6.2.3", "Átomo de Bohr: electrón a 53 pm del protón con \\(2{,}2\\times10^6\\) m/s. Campo en el protón.", "Es el 23.2 de Rocchietti; está hecho en la teoría (punto 2): unos 12,5 T.", "p48"),
        cuad("6.2.8", "Dos bobinas de 100 espiras, de 20 cm de radio, en planos paralelos separados 20 cm (un radio), con 5 A en el mismo sentido. Campo en el punto medio del eje.", SIN + " Cada una está a \\(x = 0{,}1\\) m: \\(B_1 = \\dfrac{4\\pi\\times10^{-7}\\cdot100\\cdot5\\cdot0{,}04}{2(0{,}05)^{3/2}} = 1{,}12\\times10^{-3}\\) T; mismo sentido, se suman: <b>2,25 mT</b>. (Separadas un radio son las bobinas de Helmholtz: el campo en el medio es casi uniforme.)", "p49"),
        cuad("6.2.9", "Tres espiras coaxiales con 8 A en el mismo sentido, separadas 2 cm entre sí, y P a 2 cm de la más chica. La mayor tiene 3 cm de radio. Inducción en P.", SIN + " El enunciado solo da el radio de la mayor. Si las otras miden 2 y 1 cm (como sugiere el dibujo), están a 6, 4 y 2 cm de P: \\(B = \\dfrac{\\mu_0I}{2}\\sum\\dfrac{a^2}{(x^2 + a^2)^{3/2}} = 5{,}03\\times10^{-6}(2{,}98 + 4{,}47 + 8{,}94) \\approx 8{,}2\\times10^{-5}\\) T.", "p49"),
        cuad("6.2.10", "Un conductor de 1 m con 1,414 A se dobla formando un cuadrado. Campo en el centro.", SIN + " Lado 0,25 m: \\(B = \\dfrac{2\\sqrt2\\,\\mu_0I}{\\pi l} = \\dfrac{2{,}83\\cdot4\\times10^{-7}\\cdot1{,}414}{0{,}25} = 6{,}4\\times10^{-6}\\) T.", "p49"),
        SUB_R,
        roci("22.2", "Dos alambres largos con 5 A, uno sobre el eje \\(x\\) y otro sobre el eje \\(y\\). Campo en \\((40, 20, 0)\\) cm.", "El del eje \\(x\\) está a 20 cm: 5 µT en \\(+z\\). El del eje \\(y\\) está a 40 cm: 2,5 µT en \\(-z\\) (\\(\\hat\\jmath\\times\\hat\\imath = -\\hat k\\)). Total: <b>2,5 µT en \\(+z\\)</b>.", "r31L"),
        roci("22.3", "Conductor largo con 10 A. ¿A qué distancia el campo vale 100 µT?", "\\(r = 2\\times10^{-7}\\cdot10/10^{-4} = 2\\) cm.", "r31L"),
        roci("23.1", "Espira con 6 A. ¿Qué radio para que en el centro haya 15 µT?", "\\(R = \\mu_0I/2B = 0{,}251\\) m.", "r31L"),
        roci("23.5", "¿Cuántas vueltas para una bobina de 0,1 m de radio que con 10 A dé 3 mT en el centro?", "\\(N = 2aB/\\mu_0I = 47{,}7\\): <b>48 vueltas</b>.", "r31R"),
        roci("23.6", "Dos espiras iguales de radio \\(R\\) en \\(z = 0\\) y \\(z = R\\), las dos con corriente antihoraria. a) \\(B\\) sobre el eje. b) ¿Dónde se anula?",
             "a) \\(B(z) = \\dfrac{\\mu_0IR^2}{2}\\left[\\dfrac{1}{(z^2 + R^2)^{3/2}} + \\dfrac{1}{((z - R)^2 + R^2)^{3/2}}\\right]\\), en \\(+z\\). b) <b>En ningún punto</b>: con corrientes del mismo sentido los dos campos apuntan siempre para el mismo lado sobre el eje (es una trampa). Se anularía en \\(z = R/2\\) solo con corrientes opuestas.", "r32L"),
        roc("Sección 22 y 23 · páginas del enunciado", ["r31L", "r31R", "r32L"], "El 22.1 y el 23.2 están arriba (cuadernillo); 22.4, 23.3 y 23.4 están en el intensivo; 23.7 a 23.9 son del Tema 2.")],
    2: [SUB_C,
        cuad("6.2.11", "Dibujar un solenoide largo con sus líneas de campo y deducir el valor del campo.", "Es teoría: Tema 2, puntos 1 y 4, o por Ampère (Tema 3, punto 4). Dibujo: líneas paralelas adentro que salen por un extremo (N) y vuelven por afuera muy abiertas.", "p49"),
        cuad("6.2.12", "Dibujar un solenoide corto con sus líneas de campo y deducir el valor del campo.", "Es teoría: Tema 2, punto 5. En el centro, \\(\\mu_0NI/2R\\); las líneas se parecen a las de una espira (filmina 215).", "p49"),
        SUB_R,
        roci("23.8", "¿Qué corriente hace falta en un solenoide de 1000 vueltas repartidas en 0,4 m para tener 100 µT en el centro?", "Solenoide largo: \\(I = BL/\\mu_0N = 31{,}8\\) mA (está en el ejercicio 2 de arriba).", "r32L"),
        roc("Sección 23 · solenoides (23.7 a 23.9)", ["r32L"], "El 23.7 y el 23.9 están resueltos arriba.")],
    3: [SUB_C,
        cuad("6.2.6", "Devanado toroidal de 400 vueltas, radio interior 4 cm y exterior 6 cm, con 0,5 A. Campo en el punto medio del núcleo.", "Es el 24.1 de Rocchietti. \\(r = 5\\) cm: \\(B = 2\\times10^{-7}\\cdot400\\cdot0{,}5/0{,}05 = 8\\times10^{-4}\\) T.", "p48"),
        cuad("6.2.13", "Dibujar un toroide con sus líneas de campo y deducir el campo.", "Es teoría: Tema 3, punto 5 (los tres caminos).", "p49"),
        cuad("6.3.1", "<i>Opcional.</i> Cilindro hueco de radios \\(R_1\\) y \\(R_2\\) con corriente \\(I\\) uniforme en su sección. Campo en todas las regiones y gráfico.", SIN + " Tres caminos circulares: \\(r < R_1\\): no encierra corriente, \\(B = 0\\). \\(R_1 < r < R_2\\): \\(I_{\\text{enc}} = I\\dfrac{r^2 - R_1^2}{R_2^2 - R_1^2}\\), así que \\(B = \\dfrac{\\mu_0I}{2\\pi r}\\dfrac{r^2 - R_1^2}{R_2^2 - R_1^2}\\). \\(r > R_2\\): \\(\\mu_0I/2\\pi r\\).", "p50"),
        cuad("6.3.3", "<i>Opcional.</i> Deducir la ley de Ampère en forma diferencial.", SIN + " Con el teorema de Stokes, \\(\\oint\\vec B\\cdot d\\vec l = \\int(\\nabla\\times\\vec B)\\cdot d\\vec S\\), y la corriente encerrada es \\(\\int\\vec J\\cdot d\\vec S\\): como vale para cualquier superficie, \\(\\nabla\\times\\vec B = \\mu_0\\vec J\\).", "p50"),
        cuad("6.3.4 y 6.3.5", "<i>Opcionales.</i> Bobina que pivota con una pesa en un campo uniforme; varilla con corriente en equilibrio sobre un anillo.", "Son de la <b>Unidad VII</b> (par y fuerza sobre corrientes en un campo): quedan para esa guía.", "p50"),
        cuad("6.3.6", "<i>Opcional.</i> Esfera de radio \\(R\\) con densidad de carga \\(\\rho\\) que gira con \\(\\omega\\). Campo en el centro.", SIN + " Se arma con cáscaras: cada cáscara que gira es un conjunto de espiras. El resultado es \\(B = \\mu_0\\rho\\omega R^2/3\\). Es largo: solo si sobra tiempo.", "p51"),
        inten("24.2", "Toroide del reactor de fusión (enunciado y resolución)", "i09", ["i10"], "resuelto arriba, en el ejercicio 2: el b) de la cátedra está mal"),
        SUB_R,
        roc("Sección 24 · Teorema de Ampère. Toroide", ["r32L", "r32R"], "El 24.1 es el 6.2.6 (8×10⁻⁴ T); el 24.2 es el del intensivo (en el radio interior da 3,6 T).")],
}

def labcard(titulo, n, figs, items, nota=""):
    lis = "".join("      <li>%s</li>\n" % i for i in items)
    f = "".join('    <figure class="lab-fig"><img src="../laboratorio/media/%s.webp" alt="%s" loading="lazy"></figure>\n' % (fig, alt) for fig, alt in figs)
    return ('  <div class="sheet">\n    <h3>%s <span class="prio must">SÍ O SÍ</span></h3>\n'
            '    <p class="note" style="margin-top:0">En la <a href="%s" %s>guía de laboratorios 2025</a> es el <b>Laboratorio N° %s</b>. Ficha completa en las <a href="../laboratorio/index.html#lab-%s">fichas de laboratorio</a>.%s</p>\n'
            '%s    <ul>\n%s    </ul>\n  </div>\n') % (titulo, LABPDF, A, n, n, nota, f, lis)

LAB = {
    1: '<div class="part" data-part="lab">\n    <div class="part-h">③ Laboratorio</div>\n' + labcard(
        "Lab 9 · Galvanómetro de tangentes", "9", [("lab9-bobina", "Bobina circular vertical del galvanómetro de tangentes con una brújula en su centro"),
                                                   ("lab9-vectores", "Suma vectorial del campo de la bobina y la componente horizontal del campo terrestre, con el ángulo θ de la brújula")], [
        "<b>Objetivo.</b> Medir la componente horizontal del campo magnético terrestre \\(B_t\\) con una bobina plana y una brújula, y verificar que el campo de la bobina es proporcional a \\(i\\) y a \\(N\\).",
        "<b>Armado.</b> El plano de la bobina se orienta en la dirección <b>norte-sur</b> (la de la aguja sin corriente). Así el campo de la bobina en el centro queda perpendicular a \\(B_t\\) y la brújula se desvía un ángulo \\(\\theta\\).",
        "<b>Fórmula.</b> \\(\\tan\\theta = B/B_t\\), con \\(B = \\dfrac{\\mu_0Ni}{2R}\\) (centro de la bobina plana, Tema 1). Entonces \\(B_t = \\dfrac{\\mu_0Ni}{2R\\tan\\theta}\\).",
        "<b>Qué se hace.</b> Con \\(N\\) fijo se varía \\(i\\): \\(\\tan\\theta\\) es lineal en \\(i\\) y de la pendiente sale \\(B_t\\). Con \\(i\\) fija se cambia \\(N\\): también lineal. Al final se compara \\(B_t\\) con el que mide una app del celular.",
        "<b>Cuidados.</b> La medición es más precisa cerca de 45° (el error relativo de \\(\\tan\\theta\\) es mínimo). El amperímetro y los cables tienen que estar lejos de la brújula para no sumar su propio campo."]) + '  </div>',
    2: '<div class="part" data-part="lab">\n    <div class="part-h">③ Laboratorio</div>\n  <p class="note">El solenoide no tiene lab propio. El único lab de la unidad es el <b>Lab 9</b> (galvanómetro de tangentes), que está al final del <a href="#tema-1">Tema 1</a>; los solenoides vuelven en el <b>Lab 8</b> (ley de Faraday, Unidad VIII).</p>\n  </div>',
    3: '<div class="part" data-part="lab">\n    <div class="part-h">③ Laboratorio</div>\n  <p class="note">Ampère no tiene lab propio. El único lab de la unidad es el <b>Lab 9</b> (galvanómetro de tangentes), al final del <a href="#tema-1">Tema 1</a>.</p>\n  </div>',
}

def old_tema(n):
    return ('<section class="block tema" id="tema-%d">\n  <div class="part" data-part="practico">\n%s\n  </div>\n%s\n</section>\n'
            % (n, "\n".join(TODOS[n]), LAB[n]))

repaso = '''<section class="block" id="repaso">
  <div class="sec-head"><h2>Repaso final de la Unidad VI</h2><span class="tag">después de los 3 temas</span></div>
  <p class="lead">Cuando terminaste: hacé la autoevaluación, deducí en voz alta la espira sobre su eje y el toroide con los tres caminos, y rehacé sin mirar el P6 del 2º parcial 2025 (problemas 1 y 4). Las fórmulas de esta unidad vuelven en la VII (fuerza entre conductores) y en la VIII (inductancia del solenoide y del toroide).</p>
</section>

<section class="block" id="vf"></section>
'''

coloquio = '''<section class="block" id="coloquio">
  <div class="sec-head"><h2>Coloquio · cómo desarrollar el tema</h2><span class="tag">Bloque 2</span></div>

  <div class="sheet">
    <h3>6.1 · Carga en movimiento, Biot-Savart, conductor recto, espira, bobina <span class="chip hot" style="margin-left:6px"><b>3</b>/42 +3</span> <span class="prio must">SÍ O SÍ</span></h3>
    <ol class="outline">
      <li>Fuentes del campo magnético y líneas de campo (cerradas, sin polos sueltos). Unidad: tesla.</li>
      <li>Campo de una carga en movimiento con el dibujo: \\(\\vec B = \\frac{\\mu_0}{4\\pi}q\\vec v\\times\\hat r/r^2\\), dirección y por qué es cero sobre la trayectoria.</li>
      <li>Elemento de corriente y deducción de Biot-Savart con \\(dQ = nqA\\,dl\\) y \\(nqv_dA = I\\).</li>
      <li>Conductor recto: planteo con \\(\\operatorname{sen}\\phi = x/r\\), integral, resultado del tramo y límite \\(\\mu_0I/2\\pi x\\). Regla de la mano derecha.</li>
      <li>Espira: \\(d\\vec l \\perp \\hat r\\), componentes, cancelación de las transversales, \\(B_x = \\mu_0Ia^2/2(x^2 + a^2)^{3/2}\\) y centro.</li>
      <li>Bobina plana (por \\(N\\)) y el gráfico de \\(B(x)\\) con el máximo en el centro.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-biot">Tema 1</a>. Clase 06 hasta 19:40.</p>
  </div>

  <div class="sheet">
    <h3>6.2 · Solenoide por la ley elemental. Solenoide corto <span class="chip" style="margin-left:6px"><b>3</b>/42</span></h3>
    <ol class="outline">
      <li>Qué es un solenoide (\\(N\\), \\(L\\), \\(R\\)), líneas de campo y sentido con la mano derecha.</li>
      <li>Planteo: rodaja \\(dx\\) con \\(N\\,dx/L\\) espiras, componente axial \\(dB\\operatorname{sen}\\varphi\\), diferencial de segundo orden.</li>
      <li>Las dos integrales (sobre la espira, \\(2\\pi R\\), y a lo largo de \\(L\\)), el cambio a \\(\\varphi\\) y \\(B = \\frac{\\mu_0}{2}\\frac{Ni}{L}(\\cos\\varphi_2 - \\cos\\varphi_1)\\).</li>
      <li>Expresión en función de \\(x_P\\); centro y extremos; gráfico de \\(B\\) a lo largo del eje.</li>
      <li>Solenoide largo (\\(\\mu_0Ni/L\\), extremos a la mitad) y corto (\\(\\mu_0Ni/2R\\)).</li>
    </ol>
    <p class="src">Teoría: <a href="#t-solenoide">Tema 2</a>. Clase 06 de 19:40 a 31:30.</p>
  </div>

  <div class="sheet">
    <h3>6.3 · Ley de Ampère. Interior de un conductor, solenoide largo, toroide <span class="chip" style="margin-left:6px"><b>3</b>/42</span> <span class="prio must">SÍ O SÍ</span></h3>
    <ol class="outline">
      <li>Enunciado, corriente neta encerrada y criterio de signos; analogía con Gauss y cuándo sirve para despejar.</li>
      <li>Conductor recto afuera (\\(\\mu_0I/2\\pi r\\)); recorrido al revés y camino que no rodea al cable.</li>
      <li>Interior con \\(J\\) uniforme: \\(I_{\\text{enc}} = Ir^2/R^2\\), \\(B = \\mu_0Ir/2\\pi R^2\\), y el gráfico \\(B(r)\\).</li>
      <li>Solenoide largo con el rectángulo \\(abcd\\): \\(B = \\mu_0nI\\).</li>
      <li>Toroide con los tres caminos: cero en el agujero y afuera, \\(\\mu_0NI/2\\pi r\\) en el bobinado.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-ampere">Tema 3</a>. Clase 06 desde 31:30.</p>
  </div>
</section>
'''

mas = '''<section class="block" id="mas-practica">
  <div class="sec-head"><h2>Más práctica</h2></div>
  <div class="sheet">
    <h3 class="nocheck">Para seguir practicando</h3>
    <ul>
      <li>El <a href="%s" %s>intensivo de Lazarte</a> tiene 4 ejercicios de esta unidad, todos resueltos: están al final de la página. Ojo con el 24.2 (el b) está mal).</li>
      <li><a href="%s" %s>Cuadernillo 2025</a>, capítulo 6, y <a href="%s" %s>guía de Rocchietti</a>, secciones 22 a 24. Las resoluciones de Calvo no llegan a esta unidad.</li>
      <li>Para ver las líneas de campo: el simulador "Imanes y electroimanes" de PhET.</li>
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
  '  <p class="lead">Todo lo que hay grabado de la Unidad VI, de más a menos útil. Si un link de Drive no abre, probalo con la cuenta <code>@mi.unc.edu.ar</code>. Lista completa en <a href="%s07-clases-grabadas/INDICE-VIDEOS.md" %s>el índice de videos</a>.</p>\n\n' % (GH, A)
  + '  <div class="sheet">\n    <h3 class="nocheck">Teórico · Gustavo Lazarte <span class="chip hot" style="margin-left:6px">recomendado</span></h3>\n'
  '    <p class="src">Una sola clase de 43 minutos, con transcripción. Si estás corto de tiempo, mirá de 09:41 a 19:40 (recto, espira, bobina) y de 31:34 al final (Ampère).</p>\n    <ul class="vlist">\n'
  + vmom("laz-06", "06 · Campo magnético", VID, "toda la unidad",
         [("00", "01", "Historia"), ("01", "02", "Fuentes"), ("03", "14", "Carga en movimiento"), ("05", "21", "Elemento de corriente"), ("07", "30", "Biot-Savart"), ("09", "41", "Conductor recto"), ("13", "01", "Mano derecha"), ("14", "12", "Espira"), ("18", "34", "Bobina"), ("19", "38", "Solenoide"), ("28", "06", "Centro y extremos"), ("30", "17", "Largo y corto"), ("31", "34", "Ampère"), ("37", "07", "Interior"), ("39", "13", "Solenoide (Ampère)"), ("40", "23", "Toroide")], "06_CampoMagnetico.md")
  + '    </ul>\n  </div>\n\n'
  '  <div class="sheet">\n    <h3 class="nocheck">Teórico · Rubén Rocchietti</h3>\n    <p class="src">Más largas y más detalladas.</p>\n    <ul class="vlist">\n'
  + vli("roc-6-1", "VI · Campo B de carga móvil y corriente: recto, espira, bobina", "https://drive.google.com/file/d/17KlaAYWMIaavaEyzvzbUaYjwgnPzIflL/view", "6.1")
  + vli("roc-6-2", "VI · Solenoide. Ley de Ampère: conductor, solenoide largo, toroide", "https://drive.google.com/file/d/1Hj3HuJBzVk0VX3WxUZUJaBunoSWvfe7s/view", "6.2 · 6.3")
  + '    </ul>\n  </div>\n\n'
  '  <div class="sheet">\n    <h3 class="nocheck">Moyano</h3>\n    <ul class="vlist">\n'
  + vli("moy-6", "Moyano · Campo magnético", "https://drive.google.com/file/d/1UWHowuRnK9F-9pCXjT_2Lrha1EE4lb3k/view", "teórico 2021 · no verificado")
  + '    </ul>\n  </div>\n</section>\n')

main = ('<main class="wrap">\n\n' + mapa + "\n" + programa + "\n" + "\n".join(old_tema(n) for n in (1, 2, 3))
        + "\n" + repaso + "\n" + coloquio + "\n" + mas + "\n" + clases + "\n</main>")
page = head + header + "\n" + main + tail
page = re.sub(r"<!--AUTOEVAL-->.*?<!--/AUTOEVAL-->\n*", "", page, flags=re.S)
out = U6 / "index.html"
out.write_text(page, encoding="utf8")

# ---------- fuentes con {{STRIP}} expandido ----------
tmp = Path(tempfile.mkdtemp())
for f in (U6 / "fuentes" / "u6").iterdir():
    s = f.read_text(encoding="utf8")
    def strip(m):
        a, b = map(int, m.group(1).split("-"))
        return "".join('<button type="button" class="sl" data-n="%d" aria-label="Filmina %d"><img src="media/filminas/f%03d.webp" alt="Filmina %d de Pérez Lucero y Lazarte" loading="lazy"><span>%d</span></button>' % (n, n, n, n, n)
                       for n in range(a, b + 1) if (U6 / "media" / "filminas" / ("f%03d.webp" % n)).exists())
    (tmp / f.name).write_text(re.sub(r"\{\{STRIP:(\d+-\d+)\}\}", strip, s), encoding="utf8")

E = G / "esqueleto"
run = lambda *a: subprocess.run([sys.executable, *map(str, a)], check=True, cwd=E)
run(E / "build_unit.py", out, tmp)
o = out.read_text(encoding="utf8")
o = o.replace("y las páginas de la guía de Rocchietti con las resoluciones a mano de Calvo.", "y los de la guía de Rocchietti (Calvo no resolvió esta unidad: las respuestas son nuestras).")
out.write_text(o, encoding="utf8")
run(E / "add_filminas.py", out, U6 / "fuentes" / "filminas.py")
if (U6 / "fuentes" / "autoeval.py").exists():
    run(E / "add_autoeval.py", out, U6 / "fuentes" / "autoeval.py")
shutil.rmtree(tmp)
print("ok:", out)
