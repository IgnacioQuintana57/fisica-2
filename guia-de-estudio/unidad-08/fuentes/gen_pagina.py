#!/usr/bin/env python3
"""Arma la página de la Unidad VIII (inducción electromagnética) con el mismo cascarón que las guías anteriores
y las marcas SÍ O SÍ / Para tener en cuenta de la Unidad IV. Uso, desde la raíz del repo:

    python3 guia-de-estudio/unidad-08/fuentes/gen_pagina.py
"""
import re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
G = ROOT / "guia-de-estudio"
U8 = G / "unidad-08"
SRC12 = (G / "unidad-01-02" / "index.html").read_text(encoding="utf8")
GH = "https://github.com/IgnacioQuintana57/fisica-2/blob/main/"
CUAD = GH + "01-guias-problemas/cuadernillo-problemas-2025-catedra.pdf"
ROC = GH + "01-guias-problemas/guia-rocchietti.pdf"
INT = GH + "01-guias-problemas/practicos-intensivo-lazarte/08-induccion-electromagnetica.pdf"
LABPDF = GH + "06-laboratorio/guia-laboratorios-2025-catedra.pdf"
VID = "https://drive.google.com/file/d/1WcnHF371qQKSVGq38U0DuZhCyd-ulPmL/view"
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
tail = tail.replace('"fisica2-u1-2-visto"', '"fisica2-u8-visto"')
tail = re.sub(r"<footer>.*?</footer>", (
    '<footer>\n  <div class="wrap">Guía armada con el material del repo <a href="https://github.com/IgnacioQuintana57/fisica-2" %s>fisica-2</a>. '
    'Filminas de Pérez Lucero y Lazarte. Página anterior: '
    '<a href="../unidad-07/index.html">Unidad VII</a>. Fichas de laboratorio: <a href="../laboratorio/index.html">labs 1 a 11</a>.</div>\n</footer>') % A, tail, count=1, flags=re.S)
head = head.replace("<title>Física II · Unidades I–II</title>", "<title>Física II · Unidad VIII</title>")
head = head.replace("</style>", PRIO_CSS + LABFIG_CSS + "</style>", 1)

header = '''<header class="top">
  <div class="wrap">
    <div class="eyebrow">Física II · Libre · Unidad VIII · versión exprés</div>
    <h1>Unidad VIII: <span class="q">inducción electromagnética</span></h1>
    <p class="lead">Un campo magnético que cambia produce una fem. Es el <b>P8</b> del práctico (bobina en un B(t)), es una de las cuatro ecuaciones de Maxwell de la Unidad XI y es el <b>Lab 8</b>. Versión exprés: todos los conceptos con su marca <span class="prio must" style="margin-left:0">SÍ O SÍ</span> o <span class="prio read">Para tener en cuenta</span>, ejercicios de examen resueltos y los resueltos por la cátedra.</p>
  </div>
</header>

<nav class="tabs" aria-label="Secciones">
  <div class="wrap">
    <a href="#mapa">Qué se toma</a>
    <a href="#programa">Programa</a>
    <a href="#tema-1">1 · Faraday-Lenz</a>
    <a href="#tema-2">2 · Inductancia y RL</a>
    <a href="#repaso">Repaso</a>
    <a href="#clases">Clases grabadas</a>
    <span id="avance" aria-live="polite"></span>
  </div>
</nav>
'''

mapa = '''<section class="block" id="mapa">
  <div class="sec-head"><h2>Qué se toma de esta unidad</h2><span class="tag">empezá por acá</span></div>
  <div class="prio-box must"><b>Si tenés hora y media:</b> Tema 1 puntos 1, 2, 3 y 5 (Faraday-Lenz con el sentido, alternador, barra corrediza y campo inducido) con el ejercicio 1, que es el P8. Tema 2 puntos 2, 4 y 5 (autoinducción, energía y RL). La ficha del Lab 8.</div>
  <div class="sheet">
    <table class="prio-tab">
      <tr><th>Punto</th><th><span class="prio must" style="margin-left:0">SÍ O SÍ</span></th><th><span class="prio read">Para tener en cuenta</span></th></tr>
      <tr><td><b>8.1</b> Faraday-Lenz</td><td>\\(\\varepsilon = -N\\,d\\Phi/dt\\), sentido por Lenz, espira rotante (alternador) · <b>P8 del práctico</b> · Lab 8</td><td>Generador de continua y fcem</td></tr>
      <tr><td><b>8.2</b> fem de movimiento</td><td>Barra corrediza con potencias · disco de Faraday</td><td>—</td></tr>
      <tr><td><b>8.3</b> Campo inducido</td><td>\\(\\oint\\vec E\\cdot d\\vec l = -d\\Phi/dt\\), no conservativo (va a Maxwell)</td><td>Corrientes de Foucault</td></tr>
      <tr><td><b>8.4</b> Inductancia</td><td>M y L (definición, \\(\\varepsilon = -L\\,di/dt\\)), L del solenoide y del toroide</td><td>—</td></tr>
      <tr><td><b>8.5</b> Energía</td><td>\\(\\frac12LI^2\\) y \\(B^2/2\\mu_0\\)</td><td>—</td></tr>
      <tr><td><b>8.6</b> Circuito RL</td><td>Cierre y apertura, \\(\\tau = L/R\\)</td><td>—</td></tr>
    </table>
  </div>
  <div class="overview">
    <div class="sheet">
      <h3>🎓 Coloquio</h3>
      <div class="chips" style="margin-bottom:8px">
        <span class="chip"><b>8.1</b> · 2/42</span><span class="chip"><b>8.2</b> · 3/42</span><span class="chip"><b>8.3</b> · 2/42</span>
        <span class="chip"><b>8.4</b> · 3/42</span><span class="chip"><b>8.5</b> · 1/42</span><span class="chip"><b>8.6</b> · 1/42</span>
      </div>
      <p class="src">Repartido entre todos los puntos. Faraday y el campo inducido vuelven a aparecer en la U11 dentro de Maxwell, que es lo que más sale.</p>
    </div>
    <div class="sheet">
      <h3>📐 Práctico</h3>
      <ul><li><b>P8:</b> bobina en un B(t): fem, corriente y sentido por Lenz (2º parcial 2025).</li></ul>
    </div>
    <div class="sheet">
      <h3>🔬 Laboratorio</h3>
      <ul><li><b>Lab 8</b> Ley de Faraday-Lenz (y RL virtual): resumen en el Tema 1 y <a href="../laboratorio/index.html#lab-8">ficha completa</a>.</li></ul>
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
  + pitem("t-faraday", "8.1", "Ley de Faraday-Lenz. fem inducida en espira fija y rotante.", "2/42", "m")
  + pitem("t-faraday", "8.2", "fem por movimiento: conductor en traslación y rotación, disco de Faraday.", "3/42", "m")
  + pitem("t-faraday", "8.3", "Campos eléctricos inducidos (no electrostáticos). Corrientes de Foucault.", "2/42", "m")
  + pitem("t-inductancia", "8.4", "Inducción mutua y autoinducción. Solenoide, toroide.", "3/42", "m")
  + pitem("t-inductancia", "8.5", "Energía y densidad de energía del campo magnético.", "1/42", "m")
  + pitem("t-inductancia", "8.6", "Circuito RL: cierre, apertura, constante de tiempo.", "1/42", "m")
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
SUB_C = '<div class="subpart">Más ejercicios · <a href="%s" %s>cuadernillo 2025 de la cátedra</a> (sin respuestas: las de acá son nuestras)</div>' % (CUAD, A)
SIN = "Sin resolución en el material."
TODOS = {
    1: [SUB_I,
        inten("29.1", "Barra corrediza: fuerza para mantener 0,8 m/s y destino de la potencia", "i02", ["i03"], "es el 8.2.1 del cuadernillo · hecho en la teoría: \\(F = 2{,}56\\times10^{-3}\\) N y \\(P_{mec} = I^2R = 2{,}05\\) mW"),
        inten("29.3", "Barra que gira: la fem es proporcional a L²", "i04", ["i05"], "es el 8.2.3 · \\(\\varepsilon = \\omega BL^2/2 = 1{,}44\\) V (la cátedra la hace girar alrededor de un extremo)"),
        inten("30.1", "Ley de Lenz: cuatro situaciones para el sentido de la corriente", "i06", ["i07", "i08"], "práctica de sentidos: imán que se aleja, interruptor que se cierra, corriente que baja, barra que se mueve"),
        inten("31.1", "Campo eléctrico inducido por B = (0,03t² + 1,4) T", "i11", ["i12"], "es el 8.2.6 · hecho en la teoría: \\(1{,}8\\times10^{-3}\\) V/m, antihorario"),
        SUB_C,
        mini("Cuadernillo 8.1.1 · resuelto por la cátedra", "Espira rectangular de 10 cm de ancho que sale de un campo de 0,5 T a 6 m/s, con 0,4 Ω.", "Resolución de la cátedra: \\(\\varepsilon = Blv = 0{,}3\\) V, \\(I = 0{,}75\\) A, en sentido horario.", []),
        mini("Cuadernillo 8.2.2", "Alambre de 5 m este-oeste que se mueve hacia el norte a 10 m/s; componente vertical del campo terrestre 40 µT hacia abajo. fem y extremo positivo.", SIN + " \\(\\varepsilon = Blv = 40\\times10^{-6}\\cdot5\\cdot10 = 2\\) mV. Fuerza sobre una carga positiva: \\(\\vec v\\times\\vec B = \\hat\\jmath\\times(-\\hat k) = -\\hat\\imath\\): las positivas van al extremo <b>oeste</b>, que queda positivo.", []),
        mini("Cuadernillo 8.2.4", "Anillo de cobre de 10 cm de diámetro hecho con alambre de 2 mm. ¿A qué ritmo debe variar B para que circulen 10 A?", SIN + " \\(R = \\rho\\,l/S = 1{,}7\\times10^{-8}\\cdot0{,}314/3{,}14\\times10^{-6} = 1{,}7\\times10^{-3}\\) Ω; \\(\\varepsilon = IR = 0{,}017\\) V; \\(dB/dt = \\varepsilon/\\pi r^2 = 0{,}017/7{,}85\\times10^{-3} = 2{,}2\\) T/s.", []),
        mini("Cuadernillo 8.2.14", "Disco de radio a que gira con ω en un B paralelo al eje: diferencia de potencial entre el centro y el borde.", "Es la teoría del punto 4: \\(\\omega Ba^2/2\\).", [])],
    2: [SUB_I,
        inten("32.1", "Inductor de 2 H con 0,5 A que se corta en 10 ms", "i13", [], "es el 8.2.7 · resuelto en la misma página: \\(\\varepsilon = L\\Delta I/\\Delta t = 100\\) V"),
        inten("32.3", "Flujo en una bobina de 300 vueltas y 7,2 mH con 10 mA", "i14", [], "resuelto en la misma página: \\(\\Phi = LI/N = 0{,}24\\) µWb"),
        inten("33.1", "Energía en un solenoide de 68 vueltas con 0,77 A", "i15", [], "resuelto en la misma página, pero el resultado es \\(2{,}43\\times10^{-6}\\) J, no \\(10^{-8}\\) como figura"),
        inten("34.1", "RL de 20 mH y 2 kΩ: τ y el 99 %", "i16", [], "es el 8.2.11 · resuelto en la misma página: \\(\\tau = 10\\) µs, 99 % a los 4,6τ = 46 µs"),
        SUB_C,
        mini("Cuadernillo 8.2.9", "Solenoides A (400 vueltas) y B (700) en el mismo eje. 3,5 A en A dan 300 µWb en B. a) M. b) L de A. c) fem en B si \\(I_A\\) sube a 0,5 A/s.", SIN + " a) \\(M = N_B\\Phi_B/I_A = 700\\cdot3\\times10^{-4}/3{,}5 = 0{,}06\\) H. c) \\(\\varepsilon_B = M\\,dI_A/dt = 0{,}03\\) V. b) Falta el flujo propio de A: si se supone que también son 300 µWb por vuelta, \\(L_A = 400\\cdot3\\times10^{-4}/3{,}5 = 34\\) mH.", []),
        mini("Cuadernillo 8.2.13", "<i>Opcional.</i> Espira de 0,2 × 0,5 m que se mueve en un campo \\(B_x = (6 - y)\\) T, con velocidad constante o acelerada.", SIN + " El campo varía con la posición: el flujo es \\(\\int B\\,dS\\) sobre la espira, función de dónde está; se deriva con la regla de la cadena, \\(d\\Phi/dt = (d\\Phi/dy)\\,v\\). Si se mueve paralela a \\(z\\), B no cambia sobre ella y la fem es cero.", [])],
}

def labcard(titulo, n, figs, items, nota=""):
    lis = "".join("      <li>%s</li>\n" % i for i in items)
    f = "".join('    <figure class="lab-fig"><img src="../laboratorio/media/%s.webp" alt="%s" loading="lazy"></figure>\n' % (fig, alt) for fig, alt in figs)
    return ('  <div class="sheet">\n    <h3>%s <span class="prio must">SÍ O SÍ</span></h3>\n'
            '    <p class="note" style="margin-top:0">En la <a href="%s" %s>guía de laboratorios 2025</a> es el <b>Laboratorio N° %s</b>. Ficha completa en las <a href="../laboratorio/index.html#lab-%s">fichas de laboratorio</a>.%s</p>\n'
            '%s    <ul>\n%s    </ul>\n  </div>\n') % (titulo, LABPDF, A, n, n, nota, f, lis)

LAB = {
    1: '<div class="part" data-part="lab">\n    <div class="part-h">③ Laboratorio</div>\n' + labcard(
        "Lab 8 · Ley de Faraday-Lenz (y circuito RL virtual)", "8", [], [
        "<b>Objetivo.</b> Verificar que un flujo variable induce una fem (Faraday) y que el sentido de la corriente se opone al cambio (Lenz).",
        "<b>Materiales.</b> Una bobina y un galvanómetro (sin fuente) y un imán. Con SparkVue se grafica la fem en el tiempo.",
        "<b>Qué se observa.</b> Imán quieto, aunque esté adentro: nada. Al meterlo, la aguja va para un lado; al sacarlo, para el otro. Con el otro polo, al revés. Más rápido, o con más espiras, o con un imán más fuerte: más fem.",
        "<b>Virtual (PhET «Ley de Faraday»).</b> Bobina, electroimán, transformador y generador. En el transformador, con continua no se induce nada salvo al conectar o desconectar; con alterna, sí. El simulador mide en gauss (1 G = 10⁻⁴ T).",
        "<b>RL virtual.</b> \\(E = 10\\) V, \\(L = 100\\) H, \\(R = 10\\) Ω: \\(\\tau = L/R = 10\\) s. La tensión en el inductor arranca en E y cae como \\(Ee^{-t/\\tau}\\); la corriente sube como \\(\\frac ER(1 - e^{-t/\\tau})\\)."]) + '  </div>',
    2: '<div class="part" data-part="lab">\n    <div class="part-h">③ Laboratorio</div>\n  <p class="note">El circuito RL virtual es la segunda parte del <b>Lab 8</b>: está en la ficha del <a href="#tema-1">Tema 1</a>.</p>\n  </div>',
}

def old_tema(n):
    return ('<section class="block tema" id="tema-%d">\n  <div class="part" data-part="practico">\n%s\n  </div>\n%s\n</section>\n'
            % (n, "\n".join(TODOS[n]), LAB[n]))

repaso = '''<section class="block" id="repaso">
  <div class="sec-head"><h2>Repaso final de la Unidad VIII</h2><span class="tag">después de los 2 temas</span></div>
  <p class="lead">Hacé la autoevaluación y rehacé sin mirar el P8. Antes de pasar a la U11, asegurate de poder escribir \\(\\oint\\vec E\\cdot d\\vec l = -d\\Phi_B/dt\\) y explicar qué significa: es una de las cuatro ecuaciones de Maxwell.</p>
</section>

<section class="block" id="vf"></section>
'''

coloquio = '''<section class="block" id="coloquio">
  <div class="sec-head"><h2>Coloquio · cómo desarrollar el tema</h2><span class="tag">Bloque 2</span></div>
  <div class="sheet">
    <h3>8.1 y 8.2 · Faraday-Lenz, espira rotante, fem de movimiento, disco <span class="chip" style="margin-left:6px"><b>5</b>/42</span> <span class="prio must">SÍ O SÍ</span></h3>
    <ol class="outline">
      <li>Experimentos de Faraday y Henry: qué hace aparecer la corriente.</li>
      <li>Flujo magnético y ley \\(\\varepsilon = -N\\,d\\Phi/dt\\); ley de Lenz con un ejemplo de sentido y la conservación de la energía.</li>
      <li>Alternador: \\(\\Phi = BS\\cos\\omega t\\), \\(\\varepsilon = NBS\\omega\\operatorname{sen}\\omega t\\); generador de continua con conmutador.</li>
      <li>Barra corrediza: \\(Blv\\), fuerza de frenado y potencia mecánica = disipada; explicación con \\(q\\vec v\\times\\vec B\\).</li>
      <li>Disco de Faraday: \\(\\omega BR^2/2\\).</li>
    </ol>
    <p class="src">Teoría: <a href="#t-faraday">Tema 1</a>. Clase 08 hasta 21:40.</p>
  </div>
  <div class="sheet">
    <h3>8.3 · Campos eléctricos inducidos, Foucault <span class="chip" style="margin-left:6px"><b>2</b>/42</span></h3>
    <ol class="outline">
      <li>Solenoide con corriente variable y espira: aparece corriente sin movimiento.</li>
      <li>\\(\\oint\\vec E\\cdot d\\vec l = -d\\Phi_B/dt\\); \\(E = \\frac{1}{2\\pi r}\\frac{d\\Phi}{dt}\\).</li>
      <li>Diferencias con el campo electrostático: no conservativo, líneas cerradas, sin potencial.</li>
      <li>Corrientes de Foucault: qué son, pérdidas, núcleo laminado, aplicaciones.</li>
    </ol>
  </div>
  <div class="sheet">
    <h3>8.4 a 8.6 · Inductancia, energía, RL <span class="chip" style="margin-left:6px"><b>5</b>/42</span></h3>
    <ol class="outline">
      <li>Inductancia mutua: definición, \\(\\varepsilon_2 = -M\\,di_1/dt\\), dos solenoides concéntricos, depende de la geometría.</li>
      <li>Autoinducción: \\(L = N\\Phi/i\\), \\(\\varepsilon = -L\\,di/dt\\); L del toroide (o solenoide).</li>
      <li>Energía \\(\\frac12LI^2\\) con la integral y densidad \\(B^2/2\\mu_0\\).</li>
      <li>RL: ecuación de la malla, \\(i(t)\\), \\(\\tau = L/R\\), apertura.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-inductancia">Tema 2</a>. Clase 08 desde 28:40.</p>
  </div>
</section>
'''

mas = '''<section class="block" id="mas-practica">
  <div class="sec-head"><h2>Más práctica</h2></div>
  <div class="sheet">
    <h3 class="nocheck">Para seguir practicando</h3>
    <ul>
      <li>El <a href="%s" %s>intensivo de Lazarte</a> tiene 9 ejercicios de esta unidad, todos resueltos: están al final de la página.</li>
      <li><a href="%s" %s>Cuadernillo 2025</a>, capítulo 8, y <a href="%s" %s>guía de Rocchietti</a>, secciones 29 a 34.</li>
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
  '    <p class="src">Una sola clase de 46 minutos, con transcripción.</p>\n    <ul class="vlist">\n'
  + vmom("laz-08", "08 · Inducción electromagnética", VID, "toda la unidad",
         [("00", "01", "Experimentos"), ("03", "14", "Faraday-Lenz"), ("05", "27", "Signo de Lenz"), ("09", "55", "Alternador"), ("12", "06", "Barra corrediza"), ("19", "39", "Disco"), ("21", "40", "Campo inducido"), ("25", "55", "Foucault"), ("29", "11", "Mutua"), ("32", "21", "Autoinducción"), ("38", "48", "Energía"), ("41", "59", "RL")], "08_InduccionElectromagnetica.md")
  + '    </ul>\n  </div>\n\n'
  '  <div class="sheet">\n    <h3 class="nocheck">Teórico · Rubén Rocchietti</h3>\n    <ul class="vlist">\n'
  + vli("roc-8-1", "VIII · Faraday-Lenz: espira rotante, conductor recto, disco de Faraday. Foucault", "https://drive.google.com/file/d/1RHXhTztgdtDCPNF_v3Rvc9RQaevoAFnr/view", "8.1 a 8.3")
  + vli("roc-8-2", "VIII · Mutua y autoinducción. Energía en inductancia. Circuito RL", "https://drive.google.com/file/d/1kWMTu4CKSLopcGu76g1jYW84qEE8IsZd/view", "8.4 a 8.6")
  + '    </ul>\n  </div>\n</section>\n')

main = ('<main class="wrap">\n\n' + mapa + "\n" + programa + "\n" + "\n".join(old_tema(n) for n in (1, 2))
        + "\n" + repaso + "\n" + coloquio + "\n" + mas + "\n" + clases + "\n</main>")
page = head + header + "\n" + main + tail
page = re.sub(r"<!--AUTOEVAL-->.*?<!--/AUTOEVAL-->\n*", "", page, flags=re.S)
out = U8 / "index.html"
out.write_text(page, encoding="utf8")

# ---------- fuentes con {{STRIP}} expandido ----------
tmp = Path(tempfile.mkdtemp())
for f in (U8 / "fuentes" / "u8").iterdir():
    s = f.read_text(encoding="utf8")
    def strip(m):
        a, b = map(int, m.group(1).split("-"))
        return "".join('<button type="button" class="sl" data-n="%d" aria-label="Filmina %d"><img src="media/filminas/f%03d.webp" alt="Filmina %d de Pérez Lucero y Lazarte" loading="lazy"><span>%d</span></button>' % (n, n, n, n, n)
                       for n in range(a, b + 1) if (U8 / "media" / "filminas" / ("f%03d.webp" % n)).exists())
    (tmp / f.name).write_text(re.sub(r"\{\{STRIP:(\d+-\d+)\}\}", strip, s), encoding="utf8")

E = G / "esqueleto"
run = lambda *a: subprocess.run([sys.executable, *map(str, a)], check=True, cwd=E)
run(E / "build_unit.py", out, tmp)
o = out.read_text(encoding="utf8")
o = o.replace("y las páginas de la guía de Rocchietti con las resoluciones a mano de Calvo.", "y los de la guía de Rocchietti (Calvo no resolvió esta unidad: las respuestas son nuestras).")
out.write_text(o, encoding="utf8")
run(E / "add_filminas.py", out, U8 / "fuentes" / "filminas.py")
if (U8 / "fuentes" / "autoeval.py").exists():
    run(E / "add_autoeval.py", out, U8 / "fuentes" / "autoeval.py")
shutil.rmtree(tmp)
print("ok:", out)
