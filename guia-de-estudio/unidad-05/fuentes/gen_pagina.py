#!/usr/bin/env python3
"""Arma la página de la Unidad V (circuitos de corriente continua) con el mismo cascarón que las
guías anteriores y las marcas SÍ O SÍ / Para tener en cuenta de la Unidad IV. Uso, desde la raíz del repo:

    python3 guia-de-estudio/unidad-05/fuentes/gen_pagina.py
"""
import re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
G = ROOT / "guia-de-estudio"
U5 = G / "unidad-05"
SRC12 = (G / "unidad-01-02" / "index.html").read_text(encoding="utf8")
GH = "https://github.com/IgnacioQuintana57/fisica-2/blob/main/"
CUAD = GH + "01-guias-problemas/cuadernillo-problemas-2025-catedra.pdf"
ROC = GH + "01-guias-problemas/guia-rocchietti.pdf"
INT = GH + "01-guias-problemas/practicos-intensivo-lazarte/05-circuitos-cc.pdf"
CALVO = GH + "02-solucionarios/resoluciones-calvo-2022/guias-17-21-circuitos-kirchhoff-wheatstone-rc.pdf"
LABPDF = GH + "06-laboratorio/guia-laboratorios-2025-catedra.pdf"
VID = "https://drive.google.com/file/d/1Zxe7aVxWpBaA5__IvLdklGQQ8-Pc33IR/view"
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
tail = tail.replace('"fisica2-u1-2-visto"', '"fisica2-u5-visto"')
tail = re.sub(r"<footer>.*?</footer>", (
    '<footer>\n  <div class="wrap">Guía armada con el material del repo <a href="https://github.com/IgnacioQuintana57/fisica-2" %s>fisica-2</a>. '
    'Filminas de Pérez Lucero y Lazarte; resoluciones a mano de Agustín Calvo (2022). Página anterior: '
    '<a href="../unidad-04/index.html">Unidad IV</a>. Fichas de laboratorio: <a href="../laboratorio/index.html">labs 1 a 11</a>.</div>\n</footer>') % A, tail, count=1, flags=re.S)
head = head.replace("<title>Física II · Unidades I–II</title>", "<title>Física II · Unidad V</title>")
head = head.replace("</style>", PRIO_CSS + LABFIG_CSS + "</style>", 1)

header = '''<header class="top">
  <div class="wrap">
    <div class="eyebrow">Física II · Libre · Unidad V</div>
    <h1>Unidad V: <span class="q">circuitos</span> de corriente continua</h1>
    <p class="lead">Unidad de práctico y de laboratorio: Kirchhoff es el P5 del final, el RC es el P4, y salen cuatro labs (3 a 7). En el coloquio lo que más se toma son los instrumentos (6/42). Cada punto está marcado <span class="prio must" style="margin-left:0">SÍ O SÍ</span> o <span class="prio read">Para tener en cuenta</span>.</p>
  </div>
</header>

<nav class="tabs" aria-label="Secciones">
  <div class="wrap">
    <a href="#mapa">Qué se toma</a>
    <a href="#programa">Programa</a>
    <a href="#tema-1">1 · Kirchhoff</a>
    <a href="#tema-2">2 · Instrumentos</a>
    <a href="#tema-3">3 · RC</a>
    <a href="#repaso">Repaso</a>
    <a href="#clases">Clases grabadas</a>
    <span id="avance" aria-live="polite"></span>
  </div>
</nav>
'''

mapa = '''<section class="block" id="mapa">
  <div class="sec-head"><h2>Qué se toma de esta unidad</h2><span class="tag">empezá por acá</span></div>
  <div class="prio-box must"><b>Si tenés una hora y media:</b> Tema 1, puntos 5 y 6 (método de Kirchhoff) con el ejercicio 2, que es el P5 del parcial. Tema 2, puntos 2, 3 y 7 (amperímetro, voltímetro y Wheatstone) con los ejercicios 1 a 3. Tema 3, puntos 1 a 3 (carga, \\(\\tau\\), descarga) con el ejercicio 1, que es el P4. Las fichas de los labs 4, 5, 6 y 7.</div>
  <div class="sheet">
    <table class="prio-tab">
      <tr><th>Punto</th><th><span class="prio must" style="margin-left:0">SÍ O SÍ</span></th><th><span class="prio read">Para tener en cuenta</span></th></tr>
      <tr><td><b>5.1</b> Serie, paralelo, Kirchhoff</td><td>Todo: equivalentes serie y paralelo, reducir un mixto, nudos y mallas, convención de signos, energía en una resistencia · <b>P5 del práctico</b> · Lab 4</td><td>—</td></tr>
      <tr><td><b>5.2</b> Instrumentos</td><td>Galvanómetro de d'Arsonval · amperímetro con shunt · voltímetro con R en serie (con la deducción) · Wheatstone · potenciométrico · <b>6/42 en coloquio</b> · labs 5 y 6</td><td>Medir R con V y A · óhmetro · puente de hilo</td></tr>
      <tr><td><b>5.3</b> Circuito RC</td><td>Carga y descarga (\\(q\\), \\(i\\), \\(v_C\\), \\(v_R\\)), gráficos, \\(\\tau = RC\\), 63 % y 37 % · Balance de energía en la carga (mitad al capacitor, mitad al resistor) · <b>P4 del práctico</b> · Lab 7</td><td>—</td></tr>
    </table>
  </div>
  <div class="overview">
    <div class="sheet">
      <h3>🎓 Coloquio</h3>
      <div class="chips" style="margin-bottom:8px">
        <span class="chip hot"><b>5.2</b> Instrumentos · 6/42</span>
        <span class="chip"><b>5.1</b> Kirchhoff · 1/42</span>
        <span class="chip"><b>5.3</b> RC · no salió</span>
      </div>
      <p class="src">Veces que salió en 42 coloquios (salidores 22-23). Ampliación de escala, Wheatstone y potenciométrico son los que hay que poder desarrollar con el dibujo.</p>
    </div>
    <div class="sheet">
      <h3>📐 Práctico</h3>
      <ul>
        <li><b>P5:</b> Kirchhoff con 2 o 3 fuentes y la energía en una resistencia (1er parcial 2025).</li>
        <li><b>P4:</b> RC que se carga con una llave y se descarga con otra (1er parcial 2025).</li>
        <li>Circuito mixto con corriente y energía (examen 2020).</li>
      </ul>
    </div>
    <div class="sheet">
      <h3>🔬 Laboratorio</h3>
      <ul>
        <li><b>Lab 4</b> Kirchhoff · <b>Lab 5</b> Wheatstone · <b>Lab 6</b> potenciométrico (virtual) · <b>Lab 7</b> RC. Resumen en cada tema y <a href="../laboratorio/index.html">fichas completas</a>.</li>
        <li>La segunda parte del <b>Lab 3</b> (serie, paralelo y mixto) también es de esta unidad.</li>
      </ul>
    </div>
  </div>
</section>
'''

def pitem(href, pc, pt, pf, prio):
    cls = "pf hot" if pf.startswith("6") else ("pf none" if pf == "no salió" else "pf")
    tag = '<span class="prio must">SÍ O SÍ</span>' if prio == "m" else '<span class="prio read">en parte para leer</span>'
    return '    <a class="pitem" href="#%s"><span class="pc">%s</span><span class="pt">%s %s</span><span class="%s">%s</span></a>\n' % (href, pc, pt, tag, cls, pf)

programa = ('<section class="block" id="programa">\n'
  '  <div class="sec-head"><h2>Programa de esta unidad</h2><span class="tag">texto oficial · tocá un punto para ir a su teoría</span></div>\n'
  '  <div class="sheet prog">\n'
  + pitem("t-kirchhoff", "5.1", "Conexión de resistores en serie y en paralelo. Reglas de Kirchhoff. Resolución de redes.", "1/42", "m")
  + pitem("t-instrumentos", "5.2", "Instrumentos de medición: galvanómetro de d'Arsonval, amperímetro, voltímetro, ampliación de escala. Óhmetro. Circuito potenciométrico. Puente de Wheatstone.", "6/42", "r")
  + pitem("t-rc", "5.3", "Circuito RC: carga y descarga del capacitor. Constante de tiempo.", "no salió", "m")
  + '  </div>\n  <p class="note">Texto del programa vigente (el de los modelos de coloquio 2025). Del 5.2 es para leer solo el óhmetro, la medición con V y A y el puente de hilo; el resto es SÍ O SÍ.</p>\n</section>\n')

# ---------- ejercicios que van a "Todos los prácticos" ----------
def mini(titulo, enun, nota, figs=(), src=None):
    f = "".join('\n    <p class="src"><a href="media/%s.webp" %s>Ver la figura (%s)</a></p>' % (p, A, lab) for p, lab in figs)
    s = '\n    <p class="src">%s</p>' % src if src else ""
    return ('<div class="sheet problem mini">\n    <h3>%s</h3>%s\n    <p>%s</p>%s\n'
            '    <p class="res-note">%s</p>\n  </div>') % (titulo, s, enun, f, nota)

def cuad(n, enun, nota, fig=None):
    return mini("Cuadernillo " + n, enun, nota, [("cuadernillo/" + fig, "página del cuadernillo")] if fig else [])

def pages(imgs, folder, alt):
    return '<div class="pages">' + "".join(
        '<a class="pg" href="media/%s/%s.webp" %s><img src="media/%s/%s.webp" alt="%s %s" loading="lazy"></a>' % (folder, i, A, folder, i, alt, i) for i in imgs) + "</div>"

def roc(titulo, rpages, cpages, nota=""):
    return ('<div class="sheet problem">\n    <h3>Guía de Rocchietti · %s</h3>\n'
            '    <p class="src">Fuente: <a href="%s" %s>Guía de problemas de Física II</a> (selección de Rubén Rocchietti). %s</p>\n'
            '    %s\n'
            '    <details><summary>Resoluciones de Calvo (a mano, 2022)</summary><div class="inner">\n'
            '      <p class="src">Fotos de las resoluciones de Agustín Calvo para esta sección. Cada foto puede traer el final de la sección anterior o el comienzo de la siguiente. <a href="%s" %s>PDF completo</a></p>\n'
            '      %s\n    </div></details>\n  </div>') % (titulo, ROC, A, nota, pages(rpages, "rocchietti", "Guía de Rocchietti, página"), CALVO, A, pages(cpages, "calvo", "Resolución manuscrita de Calvo, foto"))

def inten(n, titulo, enun_img, sol_imgs, nota):
    sol = "".join('<a class="pg" href="media/intensivo/%s.webp" %s><img src="media/intensivo/%s.webp" alt="Resolución de la cátedra del %s" loading="lazy"></a>' % (i, A, i, n) for i in sol_imgs)
    return ('<div class="sheet problem">\n    <h3>Intensivo %s · %s</h3>\n'
            '    <p class="src">Fuente: <a href="%s" %s>práctico intensivo de Pérez Lucero y Lazarte</a> · %s</p>\n'
            '    <figure class="enun"><a class="pg" href="media/intensivo/%s.webp" %s><img src="media/intensivo/%s.webp" alt="Enunciado del %s" loading="lazy"></a></figure>\n'
            '    <details><summary>Resolución de la cátedra</summary><div class="inner">%s</div></details>\n  </div>') % (n, titulo, INT, A, nota, enun_img, A, enun_img, n, sol)

SUB_I = '<div class="subpart">Práctico intensivo de Pérez Lucero y Lazarte · con resolución de la cátedra</div>'
SUB_C = '<div class="subpart">Más ejercicios · <a href="%s" %s>cuadernillo 2025 de la cátedra</a> (sin respuestas)</div>' % (CUAD, A)
SUB_R = '<div class="subpart">Guía de Rocchietti con resoluciones</div>'
SIN = "Sin resolución en el material."
TODOS = {
    1: [SUB_I,
        inten("18.3", "Dos redes de resistencias", "i02", ["i03", "i04"], "son el 5.2.2 y el 5.2.3 del cuadernillo y el 18.3 y 18.4 de Rocchietti · dan 9 Ω y 12 Ω"),
        inten("18.5", "Resistencia equivalente, I1 e I2 con 12 V", "i05", ["i06"], "es el 5.2.4 del cuadernillo · ayuda: a, b y c son el mismo punto · 12 Ω, 1 A y 0,33 A"),
        inten("18.6", "Resistencia equivalente, I1 e I2 con 36 V", "i07", ["i08"], "es el 5.2.5 del cuadernillo · 3,6 Ω, 10 A y 6 A (Calvo lo detalla en la foto c02)"),
        SUB_C,
        mini("Cuadernillo 5.1.1 · resuelto por la cátedra", "Con \\(E_1 = 20\\) V, \\(R_1 = 6\\ \\Omega\\), \\(R_2 = 4\\ \\Omega\\), \\(R_3 = 2\\ \\Omega\\), \\(I_1 = 1\\) A, \\(I_3 = 2\\) A y cada fem con 1 Ω de resistencia interna, hallar \\(V_{ab}\\), \\(E_2\\) y \\(E_3\\), la potencia en \\(R_1\\) y la energía en \\(R_2\\) en 1 minuto.",
             "Resolución de la cátedra (Ohm generalizada por rama): \\(V_{ab} = E_1 - I_1(r + R_1) = 13\\) V; \\(I_2 = I_3 - I_1 = 1\\) A; \\(E_2 = V_{ab} + I_2(r + R_2) = 18\\) V; \\(E_3 = V_{ab} - I_3(r + R_3) = 7\\) V; \\(P_1 = 6\\) W; \\(W_2 = I_2^2R_2t = 240\\) J.",
             [("cuadernillo/p33", "enunciado"), ("cuadernillo/p34", "resolución")]),
        cuad("5.2.1", "Cuatro resistencias de 2, 3, 6 y 12 Ω. ¿Cuál es la resistencia equivalente en serie? ¿Y en paralelo?", "Es el 18.1 de Rocchietti (Calvo, foto c01): serie 23 Ω; paralelo 0,923 Ω (menor que 2 Ω ✓)."),
        cuad("5.2.10", "a) Diferencia de potencial entre a y b. b) Si se unen a y b, corriente en \\(E_3\\). \\(R_1 = R_3 = R_7 = 1\\ \\Omega\\), \\(R_4 = R_5 = R_6 = 2\\ \\Omega\\), \\(R_2 = 4\\ \\Omega\\), \\(E_1 = 8\\) V, \\(E_2 = 10\\) V, \\(E_3 = 12\\) V.", SIN + " a) Con a y b abiertos hay una sola malla con corriente: sacala y recorré desde a hasta b sumando fem y caídas. b) Al unirlos aparece otra rama: Kirchhoff con dos mallas.", "p37"),
        cuad("5.2.12", "Los puntos A y B están al mismo potencial. Hallar \\(R\\). \\(R_1 = 1\\ \\Omega\\), \\(R_2 = R_5 = 3\\ \\Omega\\), \\(R_3 = 64\\ \\Omega\\), \\(R_4 = 5\\ \\Omega\\), \\(R_6 = 25\\ \\Omega\\), \\(R_7 = 16\\ \\Omega\\), \\(E = 4\\) V.", SIN + " Si A y B están al mismo potencial, es un puente equilibrado: productos en cruz iguales (Tema 2).", "p38"),
        cuad("5.2.17", "Con la ley de Ohm generalizada, hallar \\(E_3\\) para que \\(V_{ab} = 0\\), y graficar el potencial. \\(R_1 = 10\\), \\(R_2 = 15\\), \\(R_3 = 5\\ \\Omega\\); \\(E_1 = 10\\) V, \\(E_2 = 40\\) V; \\(I = 2\\) A.", SIN + " En un tramo de a a b: \\(V_{ab} = \\sum(\\pm IR) - \\sum(\\pm E)\\) recorriendo el tramo; igualalo a cero y despejá \\(E_3\\). El gráfico es el diagrama de potencial de la Unidad IV.", "p40"),
        cuad("5.2.18", "Corriente por la batería, por cada resistencia y \\(V_{ab}\\). \\(R_1 = R_6 = 1\\ \\Omega\\), \\(R_2 = 4\\), \\(R_3 = 6\\), \\(R_4 = 12\\), \\(R_5 = 8\\ \\Omega\\), \\(E = 12\\) V.", SIN + " Una sola fuente: se resuelve reduciendo serie y paralelo y volviendo hacia atrás.", "p40"),
        cuad("5.2.19", "Resistencia limitadora \\(R_2\\) para que en \\(R_1 = 20\\ \\Omega\\) caigan 40 V con \\(E = 120\\) V. ¿Cuántas espiras de nicrome de 1 mm² (\\(\\rho = 1\\ \\Omega\\,\\text{mm}^2/\\text{m}\\)) sobre un cilindro de radio 2,5 cm?", SIN + " \\(I = 40/20 = 2\\) A; \\(R_2 = 80/2 = 40\\ \\Omega\\); largo \\(L = RS/\\rho = 40\\) m; cada espira mide \\(2\\pi\\cdot0{,}025 = 0{,}157\\) m: unas <b>255 espiras</b>. (Mezcla con la Unidad IV.)", "p41"),
        cuad("5.3.1 y 5.3.2", "<i>Opcionales.</i> \\(V_{ab}\\) con el interruptor S abierto, corriente por S cerrado y resistencias equivalentes. \\(V_{cc} = 36\\) V, \\(R_1 = R_4 = 6\\ \\Omega\\), \\(R_2 = R_3 = 3\\ \\Omega\\) (y \\(R_5 = 3\\ \\Omega\\) en el segundo).", SIN + " Con S abierto son dos divisores de tensión en paralelo; con S cerrado cambian los agrupamientos (lo que antes estaba en serie pasa a estar en paralelo).", "p42"),
        cuad("5.3.4", "<i>Opcional.</i> Doce barras de 3,5 Ω forman las aristas de un cubo. Resistencia equivalente entre vértices opuestos.", SIN + " Por simetría, los 3 vértices vecinos de cada extremo están al mismo potencial: \\(R_{eq} = R/3 + R/6 + R/3 = 5R/6 = 2{,}92\\ \\Omega\\)."),
        cuad("5.3.5", "<i>Opcional.</i> Calorías en \\(R_1\\) en 10 s y potencia de cada batería. \\(R_1 = 100\\), \\(R_2 = 200\\), \\(R_3 = 150\\), \\(R_4 = 10\\), \\(R_5 = 5\\), \\(R_6 = 50\\ \\Omega\\); \\(E_1 = 50\\) V, \\(E_2 = 100\\) V.", SIN + " Kirchhoff, después \\(Q = I^2Rt\\) en joules y dividido por 4,18 para calorías.", "p44"),
        SUB_R,
        roc("Sección 18 · Conexión de generadores y resistencias", ["r26R", "r27L", "r27R"], ["c01", "c02", "c03", "c04"], "El 18.1 es el 5.2.1; del 18.3 al 18.6 están en el intensivo. Los 18.8 a 18.11 son de instrumentos: van en el Tema 2."),
        roc("Sección 19 · Circuitos ramificados. Leyes de Kirchhoff", ["r27R", "r28L", "r28R", "r29L"], ["c04", "c05"], "El 19.1 está resuelto arriba. Calvo hace el 19.1, el 19.2 y el 19.3.")],
    2: [SUB_C,
        cuad("5.2.7", "Un puente de Wheatstone se balancea cuando \\(R_1 = 10\\ \\Omega\\), \\(R_2 = 20\\ \\Omega\\), \\(R_3 = 30\\ \\Omega\\). ¿Cuál es la resistencia desconocida?", "Es el 20.2 de Rocchietti; Calvo (foto c06) toma \\(R_x = R_2R_3/R_1 = 60\\ \\Omega\\) según la figura del 20.1. El resultado depende de dónde esté cada resistencia: aplicá la regla en cruz."),
        cuad("5.2.13", "a) Resistencia equivalente entre A y B. b) Si \\(R_3\\) fuera un galvanómetro y \\(R_4\\) variable, ¿qué valor equilibra el puente? c) Con \\(R_4\\) 10 % mayor y 6 V entre A y B, corriente por el galvanómetro. \\(R_1 = 3\\), \\(R_2 = 8\\), \\(R_3 = 20\\), \\(R_4 = 4\\), \\(R_5 = 5\\ \\Omega\\).", SIN + " a) No es serie ni paralelo: Kirchhoff (o transformación). b) Equilibrio en cruz: en la figura \\(R_1\\) queda enfrentada a \\(R_5\\) y \\(R_2\\) a \\(R_4\\), así que \\(R_4 = R_1R_5/R_2 = 15/8 = 1{,}875\\ \\Omega\\). c) Kirchhoff con el puente desequilibrado.", "p38"),
        cuad("5.2.20", "Lectura del amperímetro y del voltímetro ideales. \\(V_{xy} = 36\\) V, \\(R_1 = R_6 = 6\\ \\Omega\\), \\(R_2 = 3\\), \\(R_3 = 2\\), \\(R_4 = 9\\), \\(R_5 = 18\\ \\Omega\\).", SIN + " Amperímetro ideal = cable (R = 0); voltímetro ideal = circuito abierto (no lleva corriente). Redibujá así el circuito y reducí.", "p41"),
        cuad("5.2.21", "Indicación del amperímetro y del voltímetro ideales y corrientes por \\(R_1\\), \\(R_2\\) y \\(R_3\\). \\(E = 4\\) V, \\(r = 1\\ \\Omega\\), \\(R_1 = R_2 = R_3 = 45\\ \\Omega\\).", SIN + " Mismo truco: amperímetro = cable, voltímetro = abierto. Ojo con qué resistencias quedan en paralelo con el amperímetro (se cortocircuitan).", "p42"),
        cuad("5.3.3", "<i>Opcional.</i> Localizar una fuga a tierra en un cable con un puente (\\(R_b = 1\\ \\Omega\\), \\(R_a = 2{,}54\\ \\Omega\\), cables de 2 km en total).", SIN + " Es un puente de Wheatstone donde dos brazos son tramos de cable: el cociente de resistencias es el cociente de largos (como el puente de hilo).", "p43"),
        mini("Rocchietti 18.9 · con errata", "Galvanómetro de 60 Ω que necesita 0,5 mA para escala completa. ¿Qué resistencia en paralelo para un amperímetro de escala completa 0,1 mA?",
             "No se puede: un shunt solo sirve para medir corrientes <b>mayores</b> que la de escala completa. Debe ser 0,1 <b>A</b>: \\(R_{sh} = 0{,}5\\times10^{-3}\\cdot60/(0{,}1 - 0{,}0005) = 0{,}30\\ \\Omega\\). Calvo no lo resuelve.", [("rocchietti/r27R", "página de Rocchietti")]),
        mini("Rocchietti 18.11", "Medidor de 50 Ω y 50 µA. a) ¿Qué resistencia en serie para un voltímetro de escala completa 20 V? b) ¿Resistencia equivalente del voltímetro?",
             "Nuestra: \\(R_V = 20/50\\times10^{-6} = 400\\) kΩ; \\(R_s = 400\\,000 - 50 = 399\\,950\\ \\Omega\\).", [("rocchietti/r27R", "página de Rocchietti")]),
        SUB_R,
        roc("Sección 20 · Puente de Wheatstone, de hilo. Circuito potenciométrico", ["r29L", "r29R", "r30L"], ["c06", "c07"], "El 20.1 está resuelto arriba; el 20.2 es el 5.2.7 (60 Ω); el 20.3 da 225 Ω (Calvo); el 20.4 es un puente de hilo: \\(R = 2{,}5\\cdot8 = 20\\ \\Omega\\); el 20.5 es potenciométrico (Calvo no lo hace).")],
    3: [SUB_C,
        cuad("5.2.15", "Un capacitor de 1 µF cargado a 90 V se descarga a través de 500 Ω. a) Graficar \\(i\\), \\(V_R\\) y \\(V_C\\). b) ¿Qué cambia con \\(R\\) doble o a la mitad?", SIN + " \\(\\tau = 0{,}5\\) ms; \\(V_C\\) baja de 90 V a 0 (33 V en \\(\\tau\\)); \\(|i|\\) arranca en 0,18 A y baja a 0, en sentido contrario al de la carga; \\(|V_R| = |V_C|\\) en todo momento (son los únicos elementos de la malla). Con \\(R\\) doble, \\(\\tau = 1\\) ms e \\(I_0 = 0{,}09\\) A."),
        cuad("5.2.16", "Graficar corrientes y tensiones al cerrar el interruptor, y después de abrirlo habiendo estado cerrado mucho tiempo. \\(R_1 = R_3 = 1\\) kΩ, \\(R_2 = 500\\ \\Omega\\), \\(C = 1\\ \\mu\\)F, \\(E = 90\\) V.", SIN + " Regla: en \\(t = 0\\) el capacitor descargado es un cable; en régimen es un circuito abierto. Calculá las corrientes en esos dos instantes y uní con exponenciales. \\(\\tau\\) = \\(C\\) por la resistencia que ve el capacitor (con la fuente como cable); al abrir, \\(\\tau\\) es otra (la de la malla que queda).", "p39"),
        cuad("5.2.22", "El coeficiente \\(\\alpha\\) de un material se determinó a 20 °C. ¿Cuánto vale referido a 0 °C?", "Es de la Unidad IV. " + SIN + " \\(\\alpha_0 = \\alpha_{20}/(1 - 20\\,\\alpha_{20})\\): sale de igualar las dos rectas \\(\\rho(T)\\)."),
        SUB_R,
        roc("Sección 21 · Corriente de desplazamiento. Circuito RC", ["r30L", "r30R"], ["c07", "c08"], "El 21.1 y el 21.7 están resueltos arriba. 21.3: \\(\\tau = 5\\) s y \\(Q_{\\max} = 150\\ \\mu\\)C. 21.9 pide demostrar que la mitad de la energía queda en el capacitor (Tema 3, punto 4).")],
}

def labcard(titulo, n, fig, alt, items, nota=""):
    lis = "".join("      <li>%s</li>\n" % i for i in items)
    return ('  <div class="sheet">\n    <h3>%s <span class="prio must">SÍ O SÍ</span></h3>\n'
            '    <p class="note" style="margin-top:0">En la <a href="%s" %s>guía de laboratorios 2025</a> es el <b>Laboratorio N° %s</b>. Ficha completa en las <a href="../laboratorio/index.html#lab-%s">fichas de laboratorio</a>.%s</p>\n'
            '    <figure class="lab-fig"><img src="../laboratorio/media/%s.webp" alt="%s" loading="lazy"></figure>\n'
            '    <ul>\n%s    </ul>\n  </div>\n') % (titulo, LABPDF, A, n, n, nota, fig, alt, lis)

LAB = {
    1: '<div class="part" data-part="lab">\n    <div class="part-h">③ Laboratorio</div>\n' + labcard(
        "Lab 4 · Reglas de Kirchhoff", "4", "lab4-circuito", "Circuito del Lab 4 con tres fuentes, R1 a R4 y los puntos A y B", [
        "<b>Objetivo.</b> Verificar experimentalmente las reglas de Kirchhoff en un circuito resistivo con varias fuentes.",
        "<b>Materiales y datos.</b> \\(R_1 = 3300\\), \\(R_2 = 1000\\), \\(R_3 = 820\\), \\(R_4 = 4700\\ \\Omega\\), \\(E_1 = E_2 = 6\\) V, amperímetro y voltímetro (o multímetros); \\(R_5 = 3300\\ \\Omega\\) para el segundo paso.",
        "<b>Qué se hace.</b> Se miden las corrientes de todas las ramas y la caída en cada resistor; se verifica \\(\\sum I = 0\\) en los nudos y \\(\\sum\\varepsilon = \\sum IR\\) en las mallas. Después se conecta \\(R_5\\) entre A y B (aparece otra rama) y se repite.",
        "<b>Virtual.</b> 4 fuentes y 4 resistencias: se plantea el sistema en forma matricial, se resuelve y se compara con lo medido. Si cambian las fuentes, la matriz de coeficientes no cambia.",
        "<b>Serie, paralelo y mixto</b> son la segunda parte del Lab 3 (con \\(E = 6\\) V y 1000, 820, 4700 y 1000 Ω: en serie \\(I \\approx 0{,}8\\) mA)."]) + '  </div>',
    2: '<div class="part" data-part="lab">\n    <div class="part-h">③ Laboratorio</div>\n' + labcard(
        "Lab 5 · Puente de Wheatstone", "5", "lab5-puente", "Puente de Wheatstone del Lab 5 con R1, R2, R3, Rx, galvanómetro G y fuente E", [
        "<b>Objetivo.</b> Construir y calibrar un puente de Wheatstone y medir con él una resistencia incógnita.",
        "<b>Materiales y datos.</b> \\(R_1 = 820\\ \\Omega\\), \\(R_2 = 3300\\ \\Omega\\), \\(R_3\\) caja de resistencias (variable), fuente, galvanómetro de cero central, \\(R_x\\).",
        "<b>Qué se hace.</b> Se varía \\(R_3\\) hasta que \\(G\\) marca cero y se calcula \\(R_x = R_3R_1/R_2\\). Se intercambian fuente y galvanómetro y se obtiene lo mismo. Virtual: \\(R_x\\) es la equivalente de una red, y se compara con el cálculo."]) + labcard(
        "Lab 6 · Circuito potenciométrico (virtual)", "6", "lab6-potenciometro", "Circuito potenciométrico del Lab 6 con E1, R1, R2 y la rama de Ex con amperímetro", [
        "<b>Objetivo.</b> Medir la fem de una pila incógnita sin que circule corriente por ella.",
        "<b>Datos.</b> \\(E_1 = 9{,}5\\) V, \\(E_x = 4{,}5\\) V, \\(R_1 = 120\\ \\Omega\\), \\(R_2\\) ajustable, resistencias internas de 10 Ω.",
        "<b>Qué se hace.</b> El voltímetro sobre \\(E_x\\) conectada no marca 4,5 V (cae tensión en su \\(r\\)). Se ajusta \\(R_2\\) hasta corriente cero en la rama de \\(E_x\\): entonces \\(E_x = IR_2\\) con \\(I = E_1/(R_1 + R_2 + r_1)\\). En la práctica se compara con una pila patrón de Weston."]) + '  </div>',
    3: '<div class="part" data-part="lab">\n    <div class="part-h">③ Laboratorio</div>\n' + labcard(
        "Lab 7 · Circuito RC", "7", "lab7-rc", "Circuito RC con generador de onda cuadrada, resistencia de 10 kΩ, capacitor de 0,22 µF y osciloscopio", [
        "<b>Objetivo.</b> Graficar la carga y la descarga de un RC serie, determinar experimentalmente la constante de tiempo y ver el proceso en el osciloscopio.",
        "<b>Materiales y datos.</b> \\(R = 4700\\ \\Omega\\), \\(C = 4700\\ \\mu\\)F, \\(E = 6\\) V, voltímetro y cronómetro: \\(\\tau = 22\\) s. Con osciloscopio, onda cuadrada, 10 kΩ y 0,22 µF: \\(\\tau = 2{,}2\\) ms.",
        "<b>Qué se hace y gráfico.</b> Se mide \\(v_C\\) cada tantos segundos cargando y descargando; se grafica \\(v_C(t)\\) y se saca \\(\\tau\\) donde llega al 63 % de \\(E\\) (carga) o baja al 37 % (descarga), o con la tangente en el origen. Se compara con \\(RC\\).",
        "<b>Virtual.</b> \\(E = 100\\) V, \\(C = 0{,}2\\) F, \\(R = 100\\ \\Omega\\): \\(\\tau = 20\\) s, cargado en unos 100 s; tablas de \\(q\\), \\(i\\) y \\(v_R\\) cada 5 s."]) + '  </div>',
}

def old_tema(n):
    return ('<section class="block tema" id="tema-%d">\n  <div class="part" data-part="practico">\n%s\n  </div>\n%s\n</section>\n'
            % (n, "\n".join(TODOS[n]), LAB[n]))

repaso = '''<section class="block" id="repaso">
  <div class="sec-head"><h2>Repaso final de la Unidad V</h2><span class="tag">después de los 3 temas</span></div>
  <p class="lead">Cuando terminaste: hacé la autoevaluación, desarrollá en voz alta la ampliación de escala y el puente de Wheatstone con el dibujo, y rehacé sin mirar el P5 y el P4 del parcial 2025.</p>
</section>

<section class="block" id="vf"></section>
'''

coloquio = '''<section class="block" id="coloquio">
  <div class="sec-head"><h2>Coloquio · cómo desarrollar el tema</h2><span class="tag">Bloque 1</span></div>

  <div class="sheet">
    <h3>5.2 · Instrumentos de medición <span class="chip hot" style="margin-left:6px"><b>6</b>/42</span> <span class="prio must">SÍ O SÍ</span></h3>
    <ol class="outline">
      <li>Galvanómetro de d'Arsonval: partes (bobina, imán, resorte, aguja), por qué el ángulo es proporcional a la corriente, \\(I_{fs}\\) y \\(R_c\\).</li>
      <li>Amperímetro: en serie; shunt en paralelo; deducción de \\(R_{sh} = I_{fs}R_c/(I_a - I_{fs})\\) con el dibujo; potencia del shunt; resistencia total casi nula.</li>
      <li>Voltímetro: en paralelo; resistencia en serie; deducción de \\(R_s = V_{ab}/I_{fs} - R_c\\); resistencia total muy grande.</li>
      <li>Puente de Wheatstone: esquema, equilibrio con \\(I_G = 0\\), deducción de \\(R_x\\) (productos en cruz), por qué es preciso.</li>
      <li>Circuito potenciométrico: para qué (fem sin corriente), pila patrón, los dos equilibrios y \\(\\varepsilon_x = \\varepsilon_p R'_{cb}/R_{cb}\\).</li>
      <li>Si queda tiempo: óhmetro, medición de R con V y A (las dos conexiones) y puente de hilo.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-instrumentos">Tema 2</a>. Clase 05 de 11:50 a 25:50.</p>
  </div>

  <div class="sheet">
    <h3>5.1 · Serie, paralelo y reglas de Kirchhoff <span class="chip" style="margin-left:6px"><b>1</b>/42</span></h3>
    <ol class="outline">
      <li>Serie y paralelo con la deducción de cada equivalente y su propiedad (mayor que la mayor, menor que la menor).</li>
      <li>Nudo, rama y malla. Para qué sirve Kirchhoff (fuentes en varias ramas).</li>
      <li>Regla de los nudos (conservación de la carga) y de las mallas (campo conservativo). Cuántas ecuaciones de cada una.</li>
      <li>Convención de signos con un ejemplo de dos mallas, y qué significa una corriente negativa.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-kirchhoff">Tema 1</a>. Clase 05 hasta 11:50.</p>
  </div>

  <div class="sheet">
    <h3>5.3 · Circuito RC <span class="chip" style="margin-left:6px">no salió</span></h3>
    <ol class="outline">
      <li>Planteo con Kirchhoff, ecuación diferencial, separación de variables y \\(q(t)\\), \\(i(t)\\) en la carga.</li>
      <li>Gráficos y constante de tiempo (63 % y 37 %); determinación experimental.</li>
      <li>Descarga: ecuaciones y gráficos.</li>
      <li>Balance de energía: multiplicar la malla por \\(i\\), las tres integrales (batería \\(C\\varepsilon^2\\), resistencia y capacitor \\(\\frac12C\\varepsilon^2\\)), por qué no depende de \\(R\\) y la descarga.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-rc">Tema 3</a>. Clase 05 desde 25:50.</p>
  </div>
</section>
'''

mas = '''<section class="block" id="mas-practica">
  <div class="sec-head"><h2>Más práctica</h2></div>
  <div class="sheet">
    <h3 class="nocheck">Para seguir practicando</h3>
    <ul>
      <li>El <a href="%s" %s>intensivo de Lazarte</a> tiene 7 ejercicios de esta unidad, todos resueltos: 3 están arriba y el resto al final de la página. Ojo con el 19.1 (tiene un error en la resolución).</li>
      <li><a href="%s" %s>Cuadernillo 2025</a>, capítulo 5, y <a href="%s" %s>guía de Rocchietti</a>, secciones 18 a 21, con las <a href="%s" %s>resoluciones de Calvo</a> (8 fotos).</li>
      <li>Para verificar circuitos: simuladores como el "Kit de construcción de circuitos" de PhET (lo recomienda la clase).</li>
    </ul>
  </div>
</section>
''' % (INT, A, CUAD, A, ROC, A, CALVO, A)

def vli(k, t, url, src):
    return '      <li data-k="%s" data-t="%s"><a href="%s" %s>%s</a> <span class="src">· %s</span></li>\n' % (k, t, url, A, t, src)

def vmom(k, t, base, src, moms, tr):
    m = "".join('<a href="%s?t=%d" %s>%s %s</a> ' % (base, int(mm) * 60 + int(ss), A, mm + ":" + ss, txt) for (mm, ss, txt) in moms)
    return ('      <li data-k="%s" data-t="%s"><a href="%s" %s>%s</a> <span class="src">· %s</span><div class="moms">%s<a class="tr" href="%s07-clases-grabadas/transcripciones/%s" %s>transcripción</a></div></li>\n'
            % (k, t, base, A, t, src, m, GH, tr, A))

clases = ('<section class="block" id="clases">\n'
  '  <div class="sec-head"><h2>Clases grabadas de esta unidad</h2><span class="tag">para ver o repasar</span></div>\n'
  '  <p class="lead">Todo lo que hay grabado de la Unidad V, de más a menos útil. Si un link de Drive no abre, probalo con la cuenta <code>@mi.unc.edu.ar</code>. Lista completa en <a href="%s07-clases-grabadas/INDICE-VIDEOS.md" %s>el índice de videos</a>.</p>\n\n' % (GH, A)
  + '  <div class="sheet">\n    <h3 class="nocheck">Teórico · Gustavo Lazarte <span class="chip hot" style="margin-left:6px">recomendado</span></h3>\n'
  '    <p class="src">Una sola clase de 36 minutos, con transcripción. Si estás corto de tiempo, mirá de 11:50 a 25:50 (instrumentos).</p>\n    <ul class="vlist">\n'
  + vmom("laz-05", "05 · Circuitos de corriente continua", VID, "toda la unidad",
         [("00", "01", "Serie"), ("01", "08", "Paralelo"), ("04", "18", "Kirchhoff"), ("07", "30", "Signos"), ("11", "53", "d'Arsonval"), ("13", "59", "Amperímetro"), ("16", "04", "Voltímetro"), ("19", "18", "Potenciométrico"), ("21", "26", "Wheatstone"), ("25", "53", "RC carga"), ("30", "04", "τ"), ("31", "07", "Descarga"), ("33", "19", "Energía")], "05_CircuitosCC.md")
  + '    </ul>\n  </div>\n\n'
  '  <div class="sheet">\n    <h3 class="nocheck">Teórico · Rubén Rocchietti</h3>\n    <p class="src">Más largas y más detalladas.</p>\n    <ul class="vlist">\n'
  + vli("roc-5-1", "V · Kirchhoff. Galvanómetro d'Arsonval. Ampliación de escala. Potenciométrico", "https://drive.google.com/file/d/1huVJFds_SvThd2olOPoM9flZIWpO4AG5/view", "5.1 · 5.2")
  + vli("roc-5-2", "V · Puente de Wheatstone. Circuito RC", "https://drive.google.com/file/d/1Liwk0xsbmaaHsN0VNSL0Zb2l2gVyxWbr/view", "5.2 · 5.3")
  + '    </ul>\n  </div>\n\n'
  '  <div class="sheet">\n    <h3 class="nocheck">Moyano y práctico</h3>\n    <ul class="vlist">\n'
  + vli("moy-5-1", "Moyano · Kirchhoff", "https://drive.google.com/file/d/1ZK9NXhcVmkvsuRG25mHhBuTbse-x0tj7/view", "5.1")
  + vli("moy-5-2", "Moyano · Carga y descarga RC", "https://drive.google.com/file/d/135UqX-M9o-ZW6BtLZah5n1doP6QKmJ76/view", "5.3")
  + vli("pra-7", "Práctico 7 · Circuitos resistivos", "https://drive.google.com/file/d/1JqHivlBS8cHn5ZqcOHaG_WCAb4fPuXbW/view", "5.1 · no verificado")
  + vli("pra-8", "Práctico 8 · Circuito RC", "https://drive.google.com/file/d/118RbXyBIeAIS014ZXBvVDnGq3mPm8ZLx/view", "5.3 · no verificado")
  + '    </ul>\n  </div>\n</section>\n')

main = ('<main class="wrap">\n\n' + mapa + "\n" + programa + "\n" + "\n".join(old_tema(n) for n in (1, 2, 3))
        + "\n" + repaso + "\n" + coloquio + "\n" + mas + "\n" + clases + "\n</main>")
page = head + header + "\n" + main + tail
page = re.sub(r"<!--AUTOEVAL-->.*?<!--/AUTOEVAL-->\n*", "", page, flags=re.S)
out = U5 / "index.html"
out.write_text(page, encoding="utf8")

# ---------- fuentes con {{STRIP}} expandido ----------
tmp = Path(tempfile.mkdtemp())
for f in (U5 / "fuentes" / "u5").iterdir():
    s = f.read_text(encoding="utf8")
    def strip(m):
        a, b = map(int, m.group(1).split("-"))
        return "".join('<button type="button" class="sl" data-n="%d" aria-label="Filmina %d"><img src="media/filminas/f%03d.webp" alt="Filmina %d de Pérez Lucero y Lazarte" loading="lazy"><span>%d</span></button>' % (n, n, n, n, n)
                       for n in range(a, b + 1) if (U5 / "media" / "filminas" / ("f%03d.webp" % n)).exists())
    (tmp / f.name).write_text(re.sub(r"\{\{STRIP:(\d+-\d+)\}\}", strip, s), encoding="utf8")

E = G / "esqueleto"
run = lambda *a: subprocess.run([sys.executable, *map(str, a)], check=True, cwd=E)
run(E / "build_unit.py", out, tmp)
run(E / "add_filminas.py", out, U5 / "fuentes" / "filminas.py")
if (U5 / "fuentes" / "autoeval.py").exists():
    run(E / "add_autoeval.py", out, U5 / "fuentes" / "autoeval.py")
shutil.rmtree(tmp)
print("ok:", out)
