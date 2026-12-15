#!/usr/bin/env python3
"""Arma la página de la Unidad XI (ondas, Maxwell y ondas EM) con el mismo cascarón que las guías anteriores
y las marcas SÍ O SÍ / Para tener en cuenta de la Unidad IV. Uso, desde la raíz del repo:

    python3 guia-de-estudio/unidad-11/fuentes/gen_pagina.py
"""
import re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
G = ROOT / "guia-de-estudio"
U11 = G / "unidad-11"
SRC12 = (G / "unidad-01-02" / "index.html").read_text(encoding="utf8")
GH = "https://github.com/IgnacioQuintana57/fisica-2/blob/main/"
CUAD = GH + "01-guias-problemas/cuadernillo-problemas-2025-catedra.pdf"
ROC = GH + "01-guias-problemas/guia-rocchietti.pdf"
INT = CUAD
LABPDF = GH + "06-laboratorio/guia-laboratorios-2025-catedra.pdf"
VID = "https://drive.google.com/file/d/1uLc5SqZnJxo6WxM9eV1x4oB2zjBNAYtn/view"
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
tail = tail.replace('"fisica2-u1-2-visto"', '"fisica2-u11-visto"')
tail = re.sub(r"<footer>.*?</footer>", (
    '<footer>\n  <div class="wrap">Guía armada con el material del repo <a href="https://github.com/IgnacioQuintana57/fisica-2" %s>fisica-2</a>. '
    'Filminas de Pérez Lucero y Lazarte. Página anterior: '
    '<a href="../unidad-08/index.html">Unidad VIII</a>. Fichas de laboratorio: <a href="../laboratorio/index.html">labs 1 a 11</a>.</div>\n</footer>') % A, tail, count=1, flags=re.S)
head = head.replace("<title>Física II · Unidades I–II</title>", "<title>Física II · Unidad XI</title>")
head = head.replace("</style>", PRIO_CSS + LABFIG_CSS + "</style>", 1)

header = '''<header class="top">
  <div class="wrap">
    <div class="eyebrow">Física II · Libre · Unidad XI · versión exprés</div>
    <h1>Unidad XI: <span class="q">ondas, ecuaciones de Maxwell y ondas electromagnéticas</span></h1>
    <p class="lead">La unidad que más sale en el coloquio: corriente de desplazamiento y las cuatro ecuaciones de Maxwell (17 de 42 modelos entre forma integral y diferencial), y la onda electromagnética con el vector de Poynting (tema frecuente). No tiene problema propio en el práctico. Versión exprés: todos los conceptos con su marca <span class="prio must" style="margin-left:0">SÍ O SÍ</span> o <span class="prio read">Para tener en cuenta</span>, las demostraciones de la clase y los ejercicios del cuadernillo resueltos.</p>
  </div>
</header>

<nav class="tabs" aria-label="Secciones">
  <div class="wrap">
    <a href="#mapa">Qué se toma</a>
    <a href="#programa">Programa</a>
    <a href="#tema-1">1 · Ondas</a>
    <a href="#tema-2">2 · Maxwell</a>
    <a href="#tema-3">3 · Ondas EM</a>
    <a href="#repaso">Repaso</a>
    <a href="#coloquio">Coloquio</a>
    <a href="#clases">Clases grabadas</a>
    <span id="avance" aria-live="polite"></span>
  </div>
</nav>
'''

mapa = '''<section class="block" id="mapa">
  <div class="sec-head"><h2>Qué se toma de esta unidad</h2><span class="tag">empezá por acá</span></div>
  <div class="prio-box must"><b>Si tenés dos horas:</b> el Tema 2 entero (corriente de desplazamiento, las cuatro ecuaciones integrales con su significado, Gauss → divergencia y las cuatro diferenciales) y del Tema 3 los puntos 1 a 5 (ecuación de onda, E = cB, c y n, Poynting e intensidad). Del Tema 1, solo el punto 2 (onda armónica). Después, el guion de coloquio de abajo en voz alta.</div>
  <div class="sheet">
    <table class="prio-tab">
      <tr><th>Punto</th><th><span class="prio must" style="margin-left:0">SÍ O SÍ</span></th><th><span class="prio read">Para tener en cuenta</span></th></tr>
      <tr><td><b>11.1</b> Ondas</td><td>Onda armónica, \\(v = \\lambda f = \\omega/k\\), D'Alembert</td><td>Frentes de onda, cuerda \\(\\sqrt{F/\\mu}\\), estacionarias, resonancia</td></tr>
      <tr><td><b>11.2</b> Maxwell integral</td><td>Corriente de desplazamiento y B entre placas · las cuatro ecuaciones con su significado</td><td>—</td></tr>
      <tr><td><b>11.3</b> Maxwell diferencial</td><td>Teoremas de Gauss y Stokes · demostración de \\(\\nabla\\cdot\\vec E = \\rho/\\varepsilon_0\\) · las cuatro diferenciales</td><td>Anexo de operadores</td></tr>
      <tr><td><b>11.4</b> Ondas EM</td><td>Ecuación de onda desde Maxwell, \\(c = 1/\\sqrt{\\mu_0\\varepsilon_0}\\), \\(E = cB\\), \\(n\\), Poynting, intensidad</td><td>Presión de radiación, espectro</td></tr>
    </table>
  </div>
  <div class="overview">
    <div class="sheet">
      <h3>🎓 Coloquio</h3>
      <div class="chips" style="margin-bottom:8px">
        <span class="chip"><b>11.1</b> · 4/42</span><span class="chip hot"><b>11.2</b> · 10/42</span><span class="chip hot"><b>11.3</b> · 7/42</span>
        <span class="chip"><b>11.4</b> ondas EM · 3/42</span><span class="chip hot"><b>11.4</b> Poynting · 5/42</span>
      </div>
      <p class="src">Es la unidad con más apariciones de todo el programa. El guion para hablar está en <a href="#coloquio">Coloquio</a>.</p>
    </div>
    <div class="sheet">
      <h3>📐 Práctico</h3>
      <ul><li>Ningún problema del final (P1 a P11) es de esta unidad. Las cuentas cortas (B = E/c, intensidad, presión) pueden caer en el teórico.</li></ul>
    </div>
    <div class="sheet">
      <h3>🔬 Laboratorio</h3>
      <ul><li>No hay laboratorio de esta unidad. Los labs de óptica (10 y 11) están en la U12.</li></ul>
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
  + pitem("t-ondas", "11.1", "Movimiento ondulatorio. Ondas periódicas y armónicas. Doble periodicidad. Velocidad en ondas transversales. Ecuación de D'Alembert. Ondas estacionarias. Interferencia. Resonancia.", "4/42", "r")
  + pitem("t-maxwell", "11.2", "Corriente de desplazamiento. Ecuaciones de Maxwell en forma integral.", "10/42 +", "m")
  + pitem("t-maxwell", "11.3", "Ecuaciones de Maxwell en forma diferencial.", "7/42 +", "m")
  + pitem("t-oem", "11.4", "Ondas electromagnéticas. Velocidad de una onda plana. Índice de refracción. Energía transportada, vector de Poynting. Aplicaciones.", "8/42 +", "m")
  + '  </div>\n  <p class="note">Texto del programa vigente (el de los modelos de coloquio 2025). El 11.4 aparece en dos temas de coloquio: ondas EM (3) y Poynting (5, "tema frecuente").</p>\n</section>\n')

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

SUB_C = '<div class="subpart">Más ejercicios · <a href="%s" %s>cuadernillo 2025 de la cátedra</a>, capítulo 10 (casi sin respuestas: las de acá son nuestras)</div>' % (CUAD, A)
SIN = "Sin resolución en el material."
TODOS = {
    1: [SUB_C,
        mini("Cuadernillo 10.1.1 · resuelto por la cátedra", "Una antena de radio emite a 89,1 MHz. ¿Cuál es la longitud de onda de los campos en el vacío?", "Resolución de la cátedra: \\(\\lambda = c/f = 3\\times10^8/89{,}1\\times10^6 = 3{,}37\\) m.", []),
        mini("Cuadernillo 10.3.4 · opcional", "Aplicando las ecuaciones de Maxwell en el vacío, demostrar que cada componente de B cumple la ecuación de onda: \\(\\nabla^2\\vec B = \\mu_0\\varepsilon_0\\,\\partial^2\\vec B/\\partial t^2\\).", SIN + " Igual que para E en el Tema 3: rotor de Ampère-Maxwell, \\(\\nabla\\times(\\nabla\\times\\vec B) = \\mu_0\\varepsilon_0\\,\\partial(\\nabla\\times\\vec E)/\\partial t = -\\mu_0\\varepsilon_0\\,\\partial^2\\vec B/\\partial t^2\\), y con \\(\\nabla\\cdot\\vec B = 0\\) el lado izquierdo es \\(-\\nabla^2\\vec B\\).", [])],
    2: [SUB_C,
        mini("Cuadernillo 10.3.3 · opcional", "Demostrar que la forma diferencial de la ecuación de continuidad es \\(\\partial\\rho/\\partial t = -\\nabla\\cdot\\vec J\\).", SIN + " La corriente que sale de un volumen cerrado es lo que pierde de carga: \\(\\oint\\vec J\\cdot d\\vec S = -dq/dt\\). Con el teorema de Gauss, \\(\\iiint\\nabla\\cdot\\vec J\\,dV = -\\iiint\\partial\\rho/\\partial t\\,dV\\) para cualquier volumen. (También sale tomando divergencia a Ampère-Maxwell, porque la divergencia de un rotor es cero: así se ve que sin el término de Maxwell la carga no se conservaría.)", []),
        mini("Cuadernillo 10.3.5 · opcional", "En una región con B uniforme que aumenta a ritmo constante, \\(\\partial\\vec B/\\partial t = \\vec b\\): demostrar que \\(\\vec E = \\frac12\\vec b\\times\\vec r\\) cumple \\(\\nabla\\times\\vec E = -\\partial\\vec B/\\partial t\\).", SIN + " Con \\(\\vec b = b\\hat k\\): \\(\\vec E = \\frac b2(-y,\\,x,\\,0)\\) y \\(\\nabla\\times\\vec E = \\frac b2(1 + 1)\\hat k = b\\hat k\\). Da \\(+\\vec b\\): con el signo de Faraday el campo correcto es \\(-\\frac12\\vec b\\times\\vec r\\), líneas circulares alrededor del eje de B, como el campo inducido de la U8.", [])],
    3: [SUB_C,
        mini("Cuadernillo 10.2.3 · con respuesta", "Valor máximo del campo magnético donde el eléctrico máximo es 5,3 mV/m.", "\\(B = E/c = 1{,}77\\times10^{-11}\\) T = 17,66 pT (respuesta de la cátedra).", []),
        mini("Cuadernillo 10.2.9", "Luz de 500 nm (en el vacío) en un vidrio de índice 1,5: a) velocidad; b) longitud de onda en el vidrio.", SIN + " a) \\(v = c/n = 2\\times10^8\\) m/s. b) \\(\\lambda = 500/1{,}5 = 333\\) nm (la frecuencia no cambia).", []),
        mini("Cuadernillo 10.2.7", "Ondas de radio con E máximo de \\(10^{-1}\\) mV/m. a) B máximo. b) Intensidad media. c) Densidad media de energía. d) Si la emisora está a 1 km y emite isótropa, su potencia.", SIN + " a) \\(B = 10^{-4}/3\\times10^8 = 3{,}3\\times10^{-13}\\) T. b) \\(I = (10^{-4})^2/754 = 1{,}33\\times10^{-11}\\) W/m². c) \\(u_{med} = I/c = 4{,}4\\times10^{-20}\\) J/m³. d) \\(P = I\\cdot4\\pi(1000)^2 = 1{,}7\\times10^{-4}\\) W.", []),
        mini("Cuadernillo 10.2.8", "Un radar emite dentro de un cono de \\(10^{-2}\\) sr. A 1 km, E tiene amplitud de 10 V/m. a) B. b) Potencia del transmisor.", SIN + " a) \\(B = 10/c = 3{,}3\\times10^{-8}\\) T. b) \\(I = 100/754 = 0{,}133\\) W/m²; el área del casquete es \\(\\Omega r^2 = 10^{-2}\\cdot10^6 = 10^4\\) m²: \\(P = 1{,}3\\) kW.", []),
        mini("Cuadernillo 10.2.15", "Antena parabólica de 20 m de diámetro, señal de amplitud 0,2 µV/m, absorbe todo: a) B; b) intensidad; c) potencia recibida; d) fuerza sobre la antena.", SIN + " a) \\(6{,}7\\times10^{-16}\\) T. b) \\(I = (2\\times10^{-7})^2/754 = 5{,}3\\times10^{-17}\\) W/m². c) \\(P = I\\pi(10)^2 = 1{,}7\\times10^{-14}\\) W. d) \\(F = P/c = 5{,}6\\times10^{-23}\\) N.", []),
        mini("Cuadernillo 10.2.11", "Vela solar reflectante: nave de 2 t a la distancia de la Tierra (1,49×10⁸ km), sol de 1,97×10³⁰ kg, 1,4 kW/m². ¿Qué superficie compensa la gravedad del sol?", SIN + " \\(F_g = GMm/d^2 = 6{,}67\\times10^{-11}\\cdot1{,}97\\times10^{30}\\cdot2000/(1{,}49\\times10^{11})^2 = 11{,}8\\) N. Reflejando, \\(F = 2IA/c\\): \\(A = F c/2I = 1{,}3\\times10^6\\) m² (más de un km²). Las dos fuerzas bajan con \\(1/d^2\\): si alcanza a una distancia, alcanza a todas.", []),
        mini("Cuadernillo 10.2.14", "Demostrar que \\(1/\\sqrt{\\mu\\varepsilon}\\) se mide en m/s y \\(\\sqrt{L/C}\\) en Ω.", SIN + " \\([\\mu\\varepsilon] = \\frac{\\text{H}}{\\text{m}}\\cdot\\frac{\\text{F}}{\\text{m}} = \\frac{\\text{s}^2}{\\text{m}^2}\\), porque \\(\\text{H}\\cdot\\text{F} = (\\Omega\\text{s})(\\text{s}/\\Omega) = \\text{s}^2\\). Y \\(L/C = \\Omega\\text{s}/(\\text{s}/\\Omega) = \\Omega^2\\).", [])],
}

def labcard(titulo, n, figs, items, nota=""):
    lis = "".join("      <li>%s</li>\n" % i for i in items)
    f = "".join('    <figure class="lab-fig"><img src="../laboratorio/media/%s.webp" alt="%s" loading="lazy"></figure>\n' % (fig, alt) for fig, alt in figs)
    return ('  <div class="sheet">\n    <h3>%s <span class="prio must">SÍ O SÍ</span></h3>\n'
            '    <p class="note" style="margin-top:0">En la <a href="%s" %s>guía de laboratorios 2025</a> es el <b>Laboratorio N° %s</b>. Ficha completa en las <a href="../laboratorio/index.html#lab-%s">fichas de laboratorio</a>.%s</p>\n'
            '%s    <ul>\n%s    </ul>\n  </div>\n') % (titulo, LABPDF, A, n, n, nota, f, lis)

LAB = {n: '<div class="part" data-part="lab">\n    <div class="part-h">③ Laboratorio</div>\n  <p class="note">Esta unidad no tiene laboratorio. Los de óptica (Lab 10 y 11) están en la <a href="../unidad-12/index.html">Unidad XII</a>; las fichas de todos, en <a href="../laboratorio/index.html">laboratorio</a>.</p>\n  </div>' for n in (1, 2, 3)}

def old_tema(n):
    return ('<section class="block tema" id="tema-%d">\n  <div class="part" data-part="practico">\n%s\n  </div>\n%s\n</section>\n'
            % (n, "\n".join(TODOS[n]), LAB[n]))

repaso = '''<section class="block" id="repaso">
  <div class="sec-head"><h2>Repaso final de la Unidad XI</h2><span class="tag">después de los 3 temas</span></div>
  <p class="lead">Hacé la autoevaluación. Después, en una hoja en blanco: las cuatro ecuaciones en forma integral y diferencial con una frase cada una, la demostración de \\(\\nabla\\cdot\\vec E = \\rho/\\varepsilon_0\\) con el cubito, y la cadena "rotor de Faraday → Ampère-Maxwell → D'Alembert → \\(c = 1/\\sqrt{\\mu_0\\varepsilon_0}\\)". Si sale sin mirar, la unidad está.</p>
</section>

<section class="block" id="vf"></section>
'''

coloquio = '''<section class="block" id="coloquio">
  <div class="sec-head"><h2>Coloquio · cómo desarrollar el tema</h2><span class="tag">Bloque 3 · lo que más sale</span></div>
  <div class="sheet">
    <h3>11.2 · Corriente de desplazamiento. Maxwell en forma integral <span class="chip hot" style="margin-left:6px"><b>10</b>/42</span> <span class="prio must">SÍ O SÍ</span></h3>
    <ol class="outline">
      <li>Las cuatro leyes que veníamos usando y la asimetría: un B variable crea E (Faraday), pero faltaba lo recíproco.</li>
      <li>Capacitor que se carga: Ampère con la superficie plana da \\(\\mu_0i_C\\) y con la abombada da cero. Contradicción.</li>
      <li>\\(q = \\varepsilon_0\\Phi_E\\) → \\(i_C = \\varepsilon_0\\,d\\Phi_E/dt\\); definición de \\(i_D\\) y Ampère-Maxwell.</li>
      <li>B entre las placas: \\(\\frac{\\mu_0}{2\\pi}\\frac{r}{R^2}i_C\\), lineal; afuera, como el cable. La \\(i_D\\) es fuente de B.</li>
      <li>Las cuatro ecuaciones integrales escritas, con el tipo de integral y el significado de cada una (cargas fuentes de E; no hay monopolos; E inducido no conservativo; corrientes y E variable crean B).</li>
      <li>Cierre: con la fuerza de Lorentz resumen todo el electromagnetismo, y en el vacío predicen las ondas EM.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-maxwell">Tema 2</a>, puntos 1 y 2. Clase 10a, 03:10 a 09:48.</p>
  </div>
  <div class="sheet">
    <h3>11.3 · Maxwell en forma diferencial <span class="chip hot" style="margin-left:6px"><b>7</b>/42</span> <span class="prio must">SÍ O SÍ</span></h3>
    <ol class="outline">
      <li>Para qué: la integral habla de superficies y curvas; la diferencial, de cada punto.</li>
      <li>Teoremas de Gauss (divergencia) y de Stokes (rotor), escritos.</li>
      <li>Demostración con el cubito: flujo neto en x \\(= \\frac{\\partial E_x}{\\partial x}dv\\), sumar las tres direcciones, definir la divergencia, usar Gauss con \\(\\rho = dq/dv\\) → \\(\\nabla\\cdot\\vec E = \\rho/\\varepsilon_0\\). Interpretación (fuente, sumidero).</li>
      <li>\\(\\nabla\\cdot\\vec B = 0\\): no hay monopolos.</li>
      <li>Ampère-Maxwell con el rectangulito (o con Stokes): \\(\\nabla\\times\\vec B = \\mu_0(\\vec J + \\varepsilon_0\\partial\\vec E/\\partial t)\\); Faraday: \\(\\nabla\\times\\vec E = -\\partial\\vec B/\\partial t\\).</li>
      <li>Las cuatro juntas y, si hay tiempo, en el vacío: de ahí sale la ecuación de onda.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-maxwell">Tema 2</a>, puntos 3 a 6. Clase 10a, 09:48 al final, y 10b hasta 01:10.</p>
  </div>
  <div class="sheet">
    <h3>11.4 · Ondas EM. Velocidad de una onda plana. Índice de refracción <span class="chip" style="margin-left:6px"><b>3</b>/42</span> <span class="prio must">SÍ O SÍ</span></h3>
    <ol class="outline">
      <li>Maxwell en el vacío (\\(\\rho = 0\\), \\(\\vec J = 0\\)): la simetría.</li>
      <li>Rotor de Faraday, reemplazar Ampère-Maxwell, identidad del rotor del rotor → \\(\\nabla^2\\vec E = \\mu_0\\varepsilon_0\\,\\partial^2\\vec E/\\partial t^2\\); comparar con D'Alembert → \\(c = 1/\\sqrt{\\mu_0\\varepsilon_0} = 3\\times10^8\\) m/s.</li>
      <li>Onda plana \\(E_y\\), \\(B_z\\): con Faraday, \\(B_M = E_M/c\\), en fase, perpendiculares, propagación según \\(\\vec E\\times\\vec B\\).</li>
      <li>En un medio: \\(v = 1/\\sqrt{\\mu\\varepsilon} = c/n\\), \\(n = \\sqrt{K_mK}\\); la frecuencia no cambia.</li>
      <li>Espectro: todas a \\(c\\), distinta frecuencia.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-oem">Tema 3</a>, puntos 1 a 3 y 7. Clase 10b, 01:10 a 07:34.</p>
  </div>
  <div class="sheet">
    <h3>11.4 · Energía transportada. Vector de Poynting. Aplicaciones <span class="chip hot" style="margin-left:6px"><b>5</b>/42</span> <span class="prio must">SÍ O SÍ</span></h3>
    <ol class="outline">
      <li>Densidad de energía: \\(\\frac12\\varepsilon_0E^2 + B^2/2\\mu_0\\); con \\(B = E/c\\), las dos son iguales y \\(u = \\varepsilon_0E^2\\).</li>
      <li>Energía por unidad de área y tiempo: cilindro de largo \\(c\\,dt\\) → \\(S = uc = EB/\\mu_0\\); vector \\(\\vec S = \\vec E\\times\\vec B/\\mu_0\\), en la dirección de propagación.</li>
      <li>Onda armónica: \\(S\\) con \\(\\operatorname{sen}^2\\), doble periodicidad, nunca negativo.</li>
      <li>Intensidad = valor medio: \\(E_MB_M/2\\mu_0\\); fuente isótropa \\(P/4\\pi r^2\\); sol 1,4 kW/m².</li>
      <li>Aplicaciones: presión de radiación \\(I/c\\) y \\(2I/c\\) (4,7 y 9,4 µPa), velas solares, comunicaciones.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-oem">Tema 3</a>, puntos 4 a 6. Clase 10b, 07:34 a 14:53.</p>
  </div>
  <div class="sheet">
    <h3>11.1 · Movimiento ondulatorio <span class="chip" style="margin-left:6px"><b>4</b>/42</span></h3>
    <ol class="outline">
      <li>Qué es una onda; mecánicas y EM; transversales y longitudinales; frentes de onda y rayos.</li>
      <li>Onda armónica: \\(A\\operatorname{sen}(kx - \\omega t)\\), \\(k\\), \\(\\omega\\), \\(v = \\lambda f\\); doble periodicidad.</li>
      <li>Velocidad en la cuerda: \\(\\sqrt{F/\\mu}\\).</li>
      <li>Ecuación de D'Alembert derivando dos veces.</li>
      <li>Superposición: interferencia, estacionarias (nodos cada \\(\\lambda/2\\)) y resonancia (\\(f_n = nv/2L\\)).</li>
    </ol>
    <p class="src">Teoría: <a href="#t-ondas">Tema 1</a>. Lazarte da poco de esto: completar con el Sears, capítulo 15.</p>
  </div>
</section>
'''

mas = '''<section class="block" id="mas-practica">
  <div class="sec-head"><h2>Más práctica</h2></div>
  <div class="sheet">
    <h3 class="nocheck">Para seguir practicando</h3>
    <ul>
      <li><a href="%s" %s>Cuadernillo 2025</a>, capítulo 10: están todos los ejercicios en esta página, resueltos.</li>
      <li>Sears, Zemansky, Young y Freedman, volumen 2, capítulos 29 (desplazamiento), 32 (ondas EM) y volumen 1, capítulo 15 (ondas mecánicas).</li>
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
  '  <p class="lead">Si un link de Drive no abre, probalo con la cuenta <code>@mi.unc.edu.ar</code>. Lista completa en <a href="%s07-clases-grabadas/INDICE-VIDEOS.md" %s>el índice de videos</a>. En la numeración de Lazarte esta unidad es la "X · Teoría ondulatoria".</p>\n\n' % (GH, A)
  + '  <div class="sheet">\n    <h3 class="nocheck">Teórico · Gustavo Lazarte <span class="chip hot" style="margin-left:6px">recomendado</span></h3>\n'
  '    <p class="src">Dos clases de unos 24 minutos cada una, con transcripción.</p>\n    <ul class="vlist">\n'
  + vmom("laz-10a", "10a · Teoría ondulatoria 1: desplazamiento y Maxwell", VID, "11.1 a 11.3",
         [("00", "02", "Frentes de onda"), ("03", "10", "Corriente de desplazamiento"), ("07", "32", "Maxwell integral"), ("09", "48", "Gauss → divergencia"), ("14", "53", "div B y rotor de B"), ("21", "29", "E = cB"), ("22", "40", "Rotor de E")], "10a_TeoriaOndulatoria_1.md")
  + vmom("laz-10b", "10b · Teoría ondulatoria 2: ondas EM y Poynting", VID2, "11.3 y 11.4",
         [("00", "02", "Forma diferencial"), ("01", "10", "Ondas en el vacío"), ("04", "25", "Onda armónica"), ("06", "33", "Velocidad e índice"), ("07", "34", "Poynting"), ("10", "49", "Intensidad"), ("11", "55", "Presión"), ("14", "53", "Espectro"), ("17", "14", "Anexo nabla")], "10b_TeoriaOndulatoria_2.md")
  + '    </ul>\n  </div>\n\n'
  '  <div class="sheet">\n    <h3 class="nocheck">Teórico · Rubén Rocchietti</h3>\n    <ul class="vlist">\n'
  + vli("roc-10-1", "X · Corriente de desplazamiento y ecuaciones de Maxwell", "https://drive.google.com/file/d/1lytAjZraKpg7tv4eOBy6KGDPf4uMBuad/view", "11.2 y 11.3")
  + vli("roc-10-2", "X · Ondas", "https://drive.google.com/file/d/1SAdbvVgPoz9F9WoqidulizwpiFzDroOs/view", "11.1")
  + vli("roc-10-3", "X · Ondas electromagnéticas y vector de Poynting", "https://drive.google.com/file/d/1ipWk7yTk65h_mZFDOU5x3qILfsd4PV7-/view", "11.4")
  + '    </ul>\n  </div>\n</section>\n')

main = ('<main class="wrap">\n\n' + mapa + "\n" + programa + "\n" + "\n".join(old_tema(n) for n in (1, 2, 3))
        + "\n" + repaso + "\n" + coloquio + "\n" + mas + "\n" + clases + "\n</main>")
page = head + header + "\n" + main + tail
page = re.sub(r"<!--AUTOEVAL-->.*?<!--/AUTOEVAL-->\n*", "", page, flags=re.S)
out = U11 / "index.html"
out.write_text(page, encoding="utf8")

# ---------- fuentes con {{STRIP}} expandido ----------
tmp = Path(tempfile.mkdtemp())
for f in (U11 / "fuentes" / "u11").iterdir():
    s = f.read_text(encoding="utf8")
    def strip(m):
        a, b = map(int, m.group(1).split("-"))
        return "".join('<button type="button" class="sl" data-n="%d" aria-label="Filmina %d"><img src="media/filminas/f%03d.webp" alt="Filmina %d de Pérez Lucero y Lazarte" loading="lazy"><span>%d</span></button>' % (n, n, n, n, n)
                       for n in range(a, b + 1) if (U11 / "media" / "filminas" / ("f%03d.webp" % n)).exists())
    (tmp / f.name).write_text(re.sub(r"\{\{STRIP:(\d+-\d+)\}\}", strip, s), encoding="utf8")

E = G / "esqueleto"
run = lambda *a: subprocess.run([sys.executable, *map(str, a)], check=True, cwd=E)
run(E / "build_unit.py", out, tmp)
o = out.read_text(encoding="utf8")
o = o.replace("y las páginas de la guía de Rocchietti con las resoluciones a mano de Calvo.", "(las respuestas que no son de la cátedra son nuestras).")
out.write_text(o, encoding="utf8")
run(E / "add_filminas.py", out, U11 / "fuentes" / "filminas.py")
if (U11 / "fuentes" / "autoeval.py").exists():
    run(E / "add_autoeval.py", out, U11 / "fuentes" / "autoeval.py")
shutil.rmtree(tmp)
print("ok:", out)
