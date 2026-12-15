#!/usr/bin/env python3
"""Arma la página de la Unidad VII (interacción magnética) con el mismo cascarón que las guías anteriores
y las marcas SÍ O SÍ / Para tener en cuenta de la Unidad IV. Uso, desde la raíz del repo:

    python3 guia-de-estudio/unidad-07/fuentes/gen_pagina.py
"""
import re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
G = ROOT / "guia-de-estudio"
U7 = G / "unidad-07"
SRC12 = (G / "unidad-01-02" / "index.html").read_text(encoding="utf8")
GH = "https://github.com/IgnacioQuintana57/fisica-2/blob/main/"
CUAD = GH + "01-guias-problemas/cuadernillo-problemas-2025-catedra.pdf"
ROC = GH + "01-guias-problemas/guia-rocchietti.pdf"
INT = GH + "01-guias-problemas/practicos-intensivo-lazarte/07-interaccion-magnetica.pdf"
LABPDF = GH + "06-laboratorio/guia-laboratorios-2025-catedra.pdf"
VID = "https://drive.google.com/file/d/1E1aaghSDSKc6U9dKRYywNTsB5O-qKYYZ/view"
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
tail = tail.replace('"fisica2-u1-2-visto"', '"fisica2-u7-visto"')
tail = re.sub(r"<footer>.*?</footer>", (
    '<footer>\n  <div class="wrap">Guía armada con el material del repo <a href="https://github.com/IgnacioQuintana57/fisica-2" %s>fisica-2</a>. '
    'Filminas de Pérez Lucero y Lazarte. Página anterior: '
    '<a href="../unidad-06/index.html">Unidad VI</a>. Fichas de laboratorio: <a href="../laboratorio/index.html">labs 1 a 11</a>.</div>\n</footer>') % A, tail, count=1, flags=re.S)
head = head.replace("<title>Física II · Unidades I–II</title>", "<title>Física II · Unidad VII</title>")
head = head.replace("</style>", PRIO_CSS + LABFIG_CSS + "</style>", 1)

header = '''<header class="top">
  <div class="wrap">
    <div class="eyebrow">Física II · Libre · Unidad VII</div>
    <h1>Unidad VII: <span class="q">interacción magnética</span></h1>
    <p class="lead">La unidad que más rinde: la fuerza de Lorentz es <b>el punto más tomado de toda la materia</b> en coloquio (10/42), y de acá salen tres de los once tipos de problema del final: el <b>P7</b> (partícula acelerada que entra a E y B), el <b>P9</b> (fuerza entre conductores) y el <b>P10</b> (momento magnético y torque). Cada punto está marcado <span class="prio must" style="margin-left:0">SÍ O SÍ</span> o <span class="prio read">Para tener en cuenta</span>.</p>
  </div>
</header>

<nav class="tabs" aria-label="Secciones">
  <div class="wrap">
    <a href="#mapa">Qué se toma</a>
    <a href="#programa">Programa</a>
    <a href="#tema-1">1 · Lorentz</a>
    <a href="#tema-2">2 · Conductores</a>
    <a href="#tema-3">3 · Espira</a>
    <a href="#repaso">Repaso</a>
    <a href="#clases">Clases grabadas</a>
    <span id="avance" aria-live="polite"></span>
  </div>
</nav>
'''

mapa = '''<section class="block" id="mapa">
  <div class="sec-head"><h2>Qué se toma de esta unidad</h2><span class="tag">empezá por acá</span></div>
  <div class="prio-box must"><b>Si tenés dos horas:</b> Tema 1, puntos 1, 3, 5 y 6 (fuerza sobre una carga, radio, selector y Thomson) con el ejercicio 1, que es el P7. Tema 2, punto 3 (fuerza entre conductores, el P9). Tema 3, puntos 1 y 2 (par y \\(\\vec\\tau = \\vec\\mu\\times\\vec B\\)) con el ejercicio 1, que es el P10. Después, Hall y espectrómetro para el coloquio.</div>
  <div class="sheet">
    <table class="prio-tab">
      <tr><th>Punto</th><th><span class="prio must" style="margin-left:0">SÍ O SÍ</span></th><th><span class="prio read">Para tener en cuenta</span></th></tr>
      <tr><td><b>7.1</b> Lorentz</td><td>\\(q\\vec v\\times\\vec B\\) con mano derecha y signo · flujo y Gauss para B · movimiento circular (R, ω, f) · selector de velocidades · Thomson · espectrómetro · efecto Hall · <b>P7 del práctico</b></td><td>Hélice, botella magnética, Van Allen, ciclotrón</td></tr>
      <tr><td><b>7.2</b> Conductores</td><td>\\(I\\vec l\\times\\vec B\\) con su deducción · fuerza entre conductores paralelos (atracción o repulsión) · <b>P9 del práctico</b></td><td>Conductor curvo · definición del ampere (vieja y actual)</td></tr>
      <tr><td><b>7.3</b> Espira</td><td>Par sobre una espira · \\(\\vec\\mu = NI\\vec S\\), \\(\\vec\\tau = \\vec\\mu\\times\\vec B\\) · \\(U = -\\vec\\mu\\cdot\\vec B\\) · galvanómetro de d'Arsonval (por qué θ ∝ I) · motor de continua · <b>P10 del práctico</b></td><td>Galvanómetro balístico</td></tr>
    </table>
  </div>
  <div class="overview">
    <div class="sheet">
      <h3>🎓 Coloquio</h3>
      <div class="chips" style="margin-bottom:8px">
        <span class="chip hot"><b>7.1</b> Lorentz · 10/42</span>
        <span class="chip"><b>7.2</b> Conductores · 1/42</span>
        <span class="chip"><b>7.3</b> Espira · 3/42</span>
      </div>
      <p class="src">Veces que salió en 42 coloquios (salidores 22-23). El 7.1 es el punto más tomado de toda la materia. Los guiones para desarrollar cada punto están más abajo, en "Coloquio".</p>
    </div>
    <div class="sheet">
      <h3>📐 Práctico</h3>
      <ul>
        <li><b>P7:</b> partícula acelerada por un ΔV que entra a un selector o a un B (2º parcial 2025, final 09/2020).</li>
        <li><b>P9:</b> fuerza por unidad de longitud entre conductores (2º parcial 2025, final 09/2020).</li>
        <li><b>P10:</b> momento magnético y torque sobre una espira o bobina (2º parcial 2025 y 2026, finales 2020).</li>
      </ul>
    </div>
    <div class="sheet">
      <h3>🔬 Laboratorio</h3>
      <ul>
        <li>No hay lab propio de esta unidad. La idea de par sobre un imán aparece en el <a href="../laboratorio/index.html#lab-9">Lab 9</a> (galvanómetro de tangentes, Unidad VI).</li>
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
  + pitem("t-lorentz", "7.1", "Fuerza de Lorentz. Flujo magnético. Partículas en E y B: selector de velocidad, Thomson, espectrómetro, efecto Hall.", "10/42 +", "m")
  + pitem("t-conductor", "7.2", "Fuerza sobre un conductor. Fuerza entre conductores paralelos. Definición del ampere.", "1/42", "m")
  + pitem("t-torque", "7.3", "Torque sobre una espira. Momento magnético. Galvanómetro, motor de continua.", "3/42", "m")
  + '  </div>\n  <p class="note">Texto del programa vigente (el de los modelos de coloquio 2025). El 7.2 salió poco en coloquio, pero la fuerza entre conductores es el P9 del práctico: por eso va como SÍ O SÍ.</p>\n</section>\n')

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
SUB_C = '<div class="subpart">Más ejercicios · <a href="%s" %s>cuadernillo 2025 de la cátedra</a> (sin respuestas)</div>' % (CUAD, A)
SUB_R = '<div class="subpart">Guía de Rocchietti (Calvo no resolvió esta unidad: las respuestas son nuestras)</div>'
SIN = "Sin resolución en el material."
TODOS = {
    1: [SUB_I,
        inten("25.2", "Electrón disparado hacia arriba en el campo terrestre de Córdoba", "i02", ["i03"], "es el 7.2.1 del cuadernillo · \\(F = 2{,}51\\times10^{-18}\\) N, \\(a = 2{,}76\\times10^{12}\\) m/s²; con norte = \\(+y\\) y arriba = \\(+z\\), la fuerza sobre el electrón apunta al <b>este</b>"),
        inten("25.5", "Campo mínimo para que la partícula no llegue a la placa", "i04", ["i05"], "\\(R = mv/qB < d\\), así que \\(B_{\\min} = \\sqrt{2mU_K}/(qd)\\); si la carga es negativa se desvía para el otro lado"),
        inten("25.6", "Protón a 10⁶ m/s en un círculo de 4 cm y el E que lo deja seguir derecho", "i06", ["i07", "i08"], "la cátedra usa \\(m = 1{,}6\\times10^{-27}\\) kg y da 0,25 T; con \\(1{,}67\\times10^{-27}\\) kg es 0,26 T · \\(E = vB = 2{,}5\\times10^5\\) V/m"),
        inten("26.1", "Radio en un espectrómetro con E = 950 V/m y B = 0,93 T", "i09", ["i10"], "\\(v = E/B = 1021\\) m/s y \\(R = mv/qB = 1{,}49\\) mm"),
        SUB_C,
        cuad("7.2.5", "Un electrón sale del reposo de la placa negativa y llega a la otra, a 2 cm, en \\(1{,}5\\times10^{-8}\\) s. a) Campo eléctrico. b) Velocidad al chocar.", SIN + " MRUV: \\(a = 2d/t^2 = 1{,}78\\times10^{14}\\) m/s²; \\(E = ma/e = 1{,}0\\times10^3\\) V/m. \\(v = at = 2{,}7\\times10^6\\) m/s. (Es repaso de la Unidad I: no hay campo magnético.)", "p55"),
        cuad("7.2.6", "Placas de 2 cm con 100 V y 1 cm de separación; un electrón entra con \\(10^7\\) m/s perpendicular al campo. a) Desviación al salir. b) Dónde llega a una pantalla a 0,5 m.", SIN + " \\(E = 10^4\\) V/m, \\(a = eE/m = 1{,}76\\times10^{15}\\) m/s², \\(t = 2\\times10^{-9}\\) s: \\(y = \\frac12at^2 = 3{,}5\\) mm. Sale con \\(v_y = at = 3{,}5\\times10^6\\) m/s (pendiente 0,35): en la pantalla \\(3{,}5\\ \\text{mm} + 0{,}5\\cdot0{,}35 \\approx 18\\) cm, hacia la placa positiva.", "p56"),
        cuad("7.2.7", "Electrones que no se desvían con \\(E = 3{,}4\\times10^5\\) V/m y \\(B = 2\\) T perpendiculares. a) Velocidad. b) Radio si se saca E.", SIN + " \\(v = E/B = 1{,}7\\times10^5\\) m/s; \\(R = mv/eB = 4{,}8\\times10^{-7}\\) m. (Es el 25.9 de Rocchietti con otros datos: allí \\(B = 20\\) mT da \\(v = 1{,}7\\times10^7\\) m/s y \\(R = 4{,}8\\) mm.)", "p56"),
        cuad("7.2.9", "Ciclotrón: deuterones (2,014 uma) en 32 cm de radio con \\(10^7\\) Hz. a) B. b) Energía al salir. c) Velocidad.", SIN + " \\(B = 2\\pi fm/q = 1{,}31\\) T; \\(v = 2\\pi fR = 2{,}0\\times10^7\\) m/s; \\(K = \\frac12mv^2 = 6{,}8\\times10^{-13}\\) J \\(\\approx 4{,}2\\) MeV.", "p56"),
        cuad("7.2.13", "Placa de plata de 0,2 mm, coeficiente Hall \\(0{,}84\\times10^{-10}\\) m³/C. a) Densidad de portadores. b) B si 20 A dan 15 µV.", SIN + " Es el 26.3 de Rocchietti. \\(n = 1/(R_He) = 7{,}4\\times10^{28}\\) m⁻³. \\(B = V_Ht/(R_HI) = (15\\times10^{-6}\\cdot2\\times10^{-4})/(0{,}84\\times10^{-10}\\cdot20) = 1{,}8\\) T. (En Rocchietti el exponente del coeficiente se lee −12; el valor real de la plata es del orden de \\(10^{-10}\\).)", "p58"),
        cuad("7.3.1", "<i>Opcional.</i> Separación de las líneas de Mg-24, 25 y 26 con un selector de \\(1{,}5\\times10^4\\) V/m y 0,5 T.", "Resuelto en el ejercicio 3 de arriba (último paso): 1,25 mm entre líneas consecutivas.", "p58"),
        SUB_R,
        roci("25.1", "Tubo de rayos catódicos con 2500 V de aceleración; placas de 3 cm separadas 1 cm, pantalla a 30 cm, desviación de 5 cm. a) Velocidad. b) \\(V_P\\). c) Fuerza entre placas. d) Trayectoria. e) Desviación con 4000 V.",
             "a) \\(v = \\sqrt{2eV/m} = 2{,}97\\times10^7\\) m/s. b) \\(Y = \\dfrac{V_P\\,l\\,(l/2 + L)}{2dV}\\), así que \\(V_P = \\dfrac{2dVY}{l(l/2 + L)} = 265\\) V. c) \\(F = eV_P/d = 4{,}2\\times10^{-15}\\) N hacia la placa positiva. d) Parábola \\(y = \\dfrac{V_P}{4dV}x^2 \\approx 2{,}65\\,x^2\\) (en metros). e) \\(Y\\propto1/V\\): 3,1 cm.", "r33L"),
        roci("25.3", "Protón de 200 keV en 500 G: radio y frecuencia.", "Hecho en la teoría (punto 3): \\(R = 1{,}29\\) m, \\(f = 7{,}6\\times10^5\\) Hz. Es el 7.2.2 del cuadernillo.", "r33R"),
        roci("25.4", "Protón y electrón de 200 eV en 10 mT: radios y frecuencias.", "\\(R = \\sqrt{2mK}/(eB)\\). Protón: 0,20 m y \\(1{,}5\\times10^5\\) Hz. Electrón: 4,8 mm y \\(2{,}8\\times10^8\\) Hz. La misma energía da radios muy distintos por la masa.", "r33R"),
        roci("25.7", "Selector con 10 mT para electrones de 10 keV.", "\\(v = \\sqrt{2K/m} = 5{,}9\\times10^7\\) m/s; \\(E = vB = 5{,}9\\times10^5\\) V/m.", "r34L"),
        roci("25.8", "Partícula alfa a \\(6{,}2\\times10^5\\) m/s en un campo de «1,1 kT»: E para que siga derecho.", "\\(E = vB\\). El dato del campo se lee «1,1 KT»; lo razonable es 1,1 kG = 0,11 T, que da \\(E = 6{,}8\\times10^4\\) V/m, perpendicular a \\(\\vec v\\) y a \\(\\vec B\\).", "r34L"),
        roci("25.9", "Electrones sin desviar con \\(E = 340\\) kV/m y \\(B = 20\\) mT; radio sin E.", "\\(v = 1{,}7\\times10^7\\) m/s; \\(R = mv/eB = 4{,}8\\) mm.", "r34L"),
        roci("25.10 y 25.11", "Ciclotrones: radio para protones de 34 MeV con 5,2 T; energía máxima de alfas en uno de 1,52 m a 9,37 MHz.", "25.10: \\(R = \\sqrt{2mK}/(eB) = 0{,}16\\) m. 25.11: \\(v = 2\\pi fR = 4{,}5\\times10^7\\) m/s y \\(K = \\frac12mv^2 \\approx 6{,}6\\times10^{-12}\\) J \\(\\approx 41\\) MeV.", "r34R"),
        roci("26.2", "Sonda Hall: 16 µV en 20 mT; con 23 µV, ¿qué campo?", "\\(V_H\\propto B\\): 28,8 mT.", "r34R"),
        roci("26.4", "Hoja de plata con 5 A en 1,2 T: espesor para 1 µV y para 1 mV.", "\\(t = R_HIB/V_H\\) con \\(R_H = 0{,}84\\times10^{-10}\\) m³/C: 0,5 mm y 0,5 µm. Cuanto más fina, más voltaje Hall.", "r35L"),
        roc("Secciones 25 y 26 · páginas del enunciado", ["r33L", "r33R", "r34L", "r34R", "r35L"], "El 25.2, 25.5, 25.6 y 26.1 están arriba en el intensivo; el 26.3 es el 7.2.13.")],
    2: [SUB_I,
        inten("27.2", "Alambre vertical con 30 A en el campo terrestre de Córdoba", "i11", [], "resuelto en la misma página: \\(F = IlB = 4{,}71\\times10^{-4}\\) N por metro, hacia el <b>oeste</b>"),
        SUB_C,
        mini("Cuadernillo 7.1.1 · resuelto por la cátedra", "Conductor de 30 cm y 20 g colgado de un resorte (\\(k = 20\\) N/m) en 0,1 T, con 10 A. a) Fuerza. b) Deformación del resorte.",
             "Resolución de la cátedra: \\(F = IlB = 0{,}3\\) N (en la cuenta escribe 0,03 m, pero el resultado usa 0,3 m) y \\(x = (mg + F)/k = 2{,}5\\) cm.", [("cuadernillo/p53", "enunciado y resolución"), ("cuadernillo/p54", "continuación")]),
        cuad("7.2.3", "En el ecuador, B terrestre horizontal de 0,5 G de sur a norte. Fuerza sobre un alambre de 20 m con 30 A a) de este a oeste, b) de norte a sur.", "Es el 27.1 de Rocchietti. a) \\(F = 0{,}03\\) N; con este = \\(+x\\), norte = \\(+y\\): \\((-\\hat\\imath)\\times\\hat\\jmath = -\\hat k\\), <b>hacia abajo</b>. b) Paralelo al campo: 0.", "p55"),
        cuad("7.2.10", "Densidad de corriente para que un alambre de aluminio este-oeste flote en el campo terrestre (\\(7\\times10^{-5}\\) T; \\(\\rho = 2700\\) kg/m³).", SIN + " \\(IlB = \\rho Slg\\), así que \\(J = I/S = \\rho g/B = 3{,}8\\times10^8\\) A/m². Enorme: un cable real se fundiría.", "p57"),
        cuad("7.2.11", "Dos alambres a 100 cm; el de arriba con 6 A entrante. P está 50 cm debajo del de abajo, Q 50 cm arriba del de arriba y S a 80 cm del de arriba y 60 cm del de abajo. a) \\(I_2\\) para B = 0 en P. b) B en Q y en S. c) Fuerza entre ellos.",
             SIN + " a) \\(I_1/1{,}5 = I_2/0{,}5\\): \\(I_2 = 2\\) A, <b>saliente</b> (opuesta, para que en P los campos se resten). b) Q: \\(2{,}4 - 0{,}27 = 2{,}1\\) µT, horizontal. S (triángulo 60-80-100, ángulo recto en S): campos perpendiculares de 1,5 µT y 0,67 µT, \\(|B| = 1{,}6\\) µT. c) \\(F/l = 2\\times10^{-7}\\cdot12/1 = 2{,}4\\times10^{-6}\\) N/m, de repulsión.", "p57"),
        cuad("7.2.12", "Carrito de 200 N con 10 conductores de 1 m en un plano inclinado a 30°, dentro de 1,2 T. Corriente por conductor para que no baje.", SIN + " Con B vertical como en la figura, la fuerza magnética es horizontal y debe equilibrar la componente del peso: \\(F\\cos30° = W\\operatorname{sen}30°\\), \\(F = W\\tan30° = 115\\) N, \\(I = F/(10\\,lB) = 9{,}6\\) A, en el sentido que empuja el carro hacia la pendiente. (Si B fuera perpendicular al plano, 8,3 A.)", "p58"),
        cuad("7.3.3", "<i>Opcional.</i> Lámina de ancho \\(w\\) con corriente \\(J\\) por unidad de ancho: B a una distancia \\(d\\) sobre el centro y el límite de plano infinito.", SIN + " Se suma la lámina como muchos cables de \\(J\\,dx\\): \\(B = \\dfrac{\\mu_0J}{\\pi}\\arctan\\dfrac{w}{2d}\\), paralelo a la lámina y perpendicular a la corriente. Con \\(d \\ll w\\): \\(B = \\mu_0J/2\\). (Es más de la Unidad VI.)", "p59"),
        SUB_R,
        roci("27.3", "Barra de 40 cm y 50 g en un plano inclinado a 37°, con \\(B_y = -0{,}20\\) T vertical. a) I para que quede en reposo. b) B paralelo a \\(x\\) con esa corriente.", "a) La fuerza es horizontal: \\(IlB\\cos37° = mg\\operatorname{sen}37°\\), \\(I = mg\\tan37°/(lB) = 4{,}6\\) A. b) Con B horizontal la fuerza puede ser vertical y debe igualar el peso: \\(B = mg/(Il) = 0{,}27\\) T, con el sentido que da la fuerza hacia arriba.", "r35R"),
        roci("27.5", "Varilla de masa M colgada como péndulo en un B entrante, con corriente I. Ángulo de equilibrio (con y sin una masa m en la punta).", "La fuerza \\(IlB\\) es perpendicular a la varilla y actúa en su mitad. Torques respecto del pivote: \\(IlB\\,\\frac l2 = Mg\\,\\frac l2\\operatorname{sen}\\theta\\), así que \\(\\operatorname{sen}\\theta = \\dfrac{IlB}{Mg}\\). Con la masa m en la punta: \\(\\operatorname{sen}\\theta = \\dfrac{IlB}{(M + 2m)g}\\).", "r36L"),
        roci("27.6", "Dos conductores a 10 cm con 5 A y 8 A en el mismo sentido.", "\\(F/l = 8\\times10^{-5}\\) N/m, de atracción.", "r36L"),
        roc("Sección 27 · páginas del enunciado", ["r35L", "r35R", "r36L"], "El 27.2 y el 27.7 están en el intensivo; el 27.4 está resuelto arriba.")],
    3: [SUB_I,
        inten("28.1", "Espira de 2 cm de circunferencia con 17 mA en 0,8 T", "i15", ["i16"], "es el problema 5 del 2º parcial 2025, resuelto arriba"),
        SUB_C,
        cuad("7.2.4", "Espira de 2 cm de circunferencia con 17 mA en 0,8 T paralelo a su plano: momento magnético y par.", "Es el 28.1: resuelto arriba en el ejercicio 1.", "p55"),
        cuad("7.3.2", "<i>Opcional.</i> Espira de 5 × 8 cm paralela a 0,15 T, con 10 A. a) Cupla. b) Momento magnético. c) Cupla máxima con el mismo largo de alambre.", SIN + " a) \\(\\tau = IAB = 10\\cdot0{,}004\\cdot0{,}15 = 6\\times10^{-3}\\) N·m. b) \\(\\mu = 0{,}04\\) A·m². c) Con 0,26 m de alambre, el área máxima es un círculo: \\(R = 4{,}1\\) cm, \\(A = 5{,}4\\times10^{-3}\\) m² y \\(\\tau = 8{,}1\\times10^{-3}\\) N·m.", "p58"),
        SUB_R,
        roci("28.2", "Con 1 m de alambre: espira circular con 70 mA. a) μ. b) μ si se hace una bobina de 50 vueltas.", "a) \\(R = 1/2\\pi\\), \\(A = 0{,}080\\) m², \\(\\mu = 5{,}6\\times10^{-3}\\) A·m². b) Cada vuelta tiene radio 50 veces menor: \\(\\mu = NIA = 1{,}1\\times10^{-4}\\) A·m², 50 veces menos. Con el mismo alambre conviene <b>una</b> vuelta grande.", "r36R"),
        roci("28.3", "Bobina de 100 espiras de 2,5 cm con 100 mA en 1,5 T: trabajo para girarla de μ paralelo a μ opuesto al campo.", "\\(\\mu = 100\\cdot0{,}1\\cdot\\pi(0{,}025)^2 = 0{,}0196\\) A·m²; \\(W = \\Delta U = \\mu B - (-\\mu B) = 2\\mu B = 0{,}059\\) J.", "r36R"),
        roc("Sección 28 · Cupla sobre una espira. Galvanómetros", ["r36R"], "")],
}

def labcard(titulo, n, figs, items, nota=""):
    lis = "".join("      <li>%s</li>\n" % i for i in items)
    f = "".join('    <figure class="lab-fig"><img src="../laboratorio/media/%s.webp" alt="%s" loading="lazy"></figure>\n' % (fig, alt) for fig, alt in figs)
    return ('  <div class="sheet">\n    <h3>%s <span class="prio must">SÍ O SÍ</span></h3>\n'
            '    <p class="note" style="margin-top:0">En la <a href="%s" %s>guía de laboratorios 2025</a> es el <b>Laboratorio N° %s</b>. Ficha completa en las <a href="../laboratorio/index.html#lab-%s">fichas de laboratorio</a>.%s</p>\n'
            '%s    <ul>\n%s    </ul>\n  </div>\n') % (titulo, LABPDF, A, n, n, nota, f, lis)

LAB = {
    1: '<div class="part" data-part="lab">\n    <div class="part-h">③ Laboratorio</div>\n  <p class="note">Esta unidad no tiene lab propio en la guía 2025. Lo más cercano es el <a href="../laboratorio/index.html#lab-9">Lab 9</a> (galvanómetro de tangentes): la brújula se orienta porque el campo hace un par sobre un dipolo magnético, la misma idea que \\(\\vec\\tau = \\vec\\mu\\times\\vec B\\) del Tema 3.</p>\n  </div>',
    2: '<div class="part" data-part="lab">\n    <div class="part-h">③ Laboratorio</div>\n  <p class="note">Sin lab propio. La fuerza sobre conductores no se mide en los labs de la guía 2025.</p>\n  </div>',
    3: '<div class="part" data-part="lab">\n    <div class="part-h">③ Laboratorio</div>\n  <p class="note">Sin lab propio. El galvanómetro de d\'Arsonval está dentro de todos los instrumentos de los labs 3 a 7 (amperímetro y voltímetro analógicos): ver la <a href="../unidad-05/index.html#t-instrumentos">guía de la Unidad V</a>.</p>\n  </div>',
}

def old_tema(n):
    return ('<section class="block tema" id="tema-%d">\n  <div class="part" data-part="practico">\n%s\n  </div>\n%s\n</section>\n'
            % (n, "\n".join(TODOS[n]), LAB[n]))

repaso = '''<section class="block" id="repaso">
  <div class="sec-head"><h2>Repaso final de la Unidad VII</h2><span class="tag">después de los 3 temas</span></div>
  <p class="lead">Cuando terminaste: hacé la autoevaluación, explicá en voz alta Lorentz con el selector y Thomson (es lo que más sale en coloquio) y rehacé sin mirar los tres problemas del 2º parcial 2025 que son de esta unidad (2, 4 b y 5). El flujo magnético de esta unidad es el punto de partida de la Unidad VIII (Faraday).</p>
</section>

<section class="block" id="vf"></section>
'''

coloquio = '''<section class="block" id="coloquio">
  <div class="sec-head"><h2>Coloquio · cómo desarrollar el tema</h2><span class="tag">Bloque 2</span></div>

  <div class="sheet">
    <h3>7.1 · Fuerza de Lorentz, flujo, partículas en E y B <span class="chip hot" style="margin-left:6px"><b>10</b>/42</span> <span class="prio must">SÍ O SÍ</span></h3>
    <ol class="outline">
      <li>\\(\\vec F = q\\vec v\\times\\vec B\\) con el dibujo: dirección, mano derecha, signo de la carga, casos paralelo y perpendicular, no hace trabajo.</li>
      <li>Fuerza de Lorentz \\(q\\vec E + q\\vec v\\times\\vec B\\). Flujo magnético (weber) y ley de Gauss para B: no hay monopolos.</li>
      <li>Movimiento circular: deducir \\(R = mv/|q|B\\), \\(\\omega\\) y \\(f\\); que \\(f\\) no depende de \\(v\\). Hélice y botella magnética (mencionar).</li>
      <li>Selector de velocidades: dibujo con las dos fuerzas y \\(v = E/B\\); qué pasa con las más rápidas y las más lentas.</li>
      <li>Thomson: tubo, \\(\\frac12mv^2 = eV\\), selector, deducción de \\(e/m = E^2/2VB^2\\); después Millikan.</li>
      <li>Espectrómetro: selector + campo \\(B'\\), \\(R\\propto m\\), isótopos.</li>
      <li>Efecto Hall: placa, acumulación de cargas, polaridad para portadores + y −, \\(qE + qv_dB = 0\\), \\(nq = -JB/E\\); conclusión: en los metales son electrones.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-lorentz">Tema 1</a>. Clase 07 hasta 22:20.</p>
  </div>

  <div class="sheet">
    <h3>7.2 · Fuerza sobre un conductor, entre conductores, definición del ampere <span class="chip" style="margin-left:6px"><b>1</b>/42</span></h3>
    <ol class="outline">
      <li>Deducción de \\(\\vec F = I\\vec l\\times\\vec B\\) desde \\(q\\vec v_d\\times\\vec B\\) con \\(nqv_dS = I\\).</li>
      <li>Conductor curvo: \\(d\\vec F = I\\,d\\vec l\\times\\vec B\\), la semicircunferencia da \\(2IRB\\).</li>
      <li>Dos conductores paralelos: campo de uno en el otro, \\(F/l = \\mu_0I_1I_2/2\\pi r\\), atracción con el mismo sentido, tercera ley.</li>
      <li>Definición del ampere: la vieja (2×10⁻⁷ N/m a 1 m) y la actual (carga elemental y cesio).</li>
    </ol>
    <p class="src">Teoría: <a href="#t-conductor">Tema 2</a>. Clase 07 de 22:20 a 31:00.</p>
  </div>

  <div class="sheet">
    <h3>7.3 · Torque sobre una espira, momento magnético, galvanómetro, motor <span class="chip" style="margin-left:6px"><b>3</b>/42</span> <span class="prio must">SÍ O SÍ</span></h3>
    <ol class="outline">
      <li>Espira rectangular en B uniforme: fuerzas sobre cada lado, por qué la neta es cero y qué par queda (\\(\\tau = IabB\\operatorname{sen}\\phi\\)).</li>
      <li>Momento magnético \\(\\vec\\mu = NI\\vec S\\), \\(\\vec\\tau = \\vec\\mu\\times\\vec B\\); equilibrio estable e inestable.</li>
      <li>Energía \\(U = -\\vec\\mu\\cdot\\vec B\\).</li>
      <li>Galvanómetro de bobina móvil: campo radial, resorte, ángulo proporcional a I.</li>
      <li>Motor de continua: estator, rotor, escobillas, conmutador; por qué hace falta invertir la corriente.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-torque">Tema 3</a>. Clase 07 desde 31:00.</p>
  </div>
</section>
'''

mas = '''<section class="block" id="mas-practica">
  <div class="sec-head"><h2>Más práctica</h2></div>
  <div class="sheet">
    <h3 class="nocheck">Para seguir practicando</h3>
    <ul>
      <li>El <a href="%s" %s>intensivo de Lazarte</a> tiene 7 ejercicios de esta unidad, todos resueltos: están al final de la página.</li>
      <li><a href="%s" %s>Cuadernillo 2025</a>, capítulo 7, y <a href="%s" %s>guía de Rocchietti</a>, secciones 25 a 28. Las resoluciones de Calvo no llegan a esta unidad.</li>
      <li>Para ver la fuerza de Lorentz en movimiento: el simulador "Laboratorio electromagnético de Faraday" de PhET o cualquier simulador de selector de velocidades.</li>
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
  '  <p class="lead">Todo lo que hay grabado de la Unidad VII, de más a menos útil. Si un link de Drive no abre, probalo con la cuenta <code>@mi.unc.edu.ar</code>. Lista completa en <a href="%s07-clases-grabadas/INDICE-VIDEOS.md" %s>el índice de videos</a>.</p>\n\n' % (GH, A)
  + '  <div class="sheet">\n    <h3 class="nocheck">Teórico · Gustavo Lazarte <span class="chip hot" style="margin-left:6px">recomendado</span></h3>\n'
  '    <p class="src">Una sola clase de 38 minutos, con transcripción. Si estás corto de tiempo, mirá de 06:17 a 22:24 (movimiento circular, selector, Thomson, espectrómetro, Hall) y de 30:53 al final (espira y motor).</p>\n    <ul class="vlist">\n'
  + vmom("laz-07", "07 · Interacción magnética", VID, "toda la unidad",
         [("00", "01", "Fuerza sobre una carga"), ("03", "13", "Flujo"), ("05", "14", "Gauss para B"), ("06", "17", "Movimiento circular"), ("08", "28", "Hélice y Van Allen"), ("10", "34", "Selector"), ("12", "46", "Thomson"), ("16", "01", "Espectrómetro"), ("18", "04", "Hall"), ("22", "24", "Fuerza sobre un conductor"), ("23", "27", "Conductores paralelos"), ("26", "42", "Ampere"), ("27", "48", "Conductor curvo"), ("30", "53", "Espira"), ("34", "00", "τ = μ × B"), ("35", "01", "Motor")], "07_InteraccionMagnetica.md")
  + '    </ul>\n  </div>\n\n'
  '  <div class="sheet">\n    <h3 class="nocheck">Teórico · Rubén Rocchietti</h3>\n    <p class="src">Más largas y más detalladas.</p>\n    <ul class="vlist">\n'
  + vli("roc-7-1", "VII · Fuerza sobre carga móvil. Selector. Thomson. Espectrómetro. Hall", "https://drive.google.com/file/d/17ihVCUn_EgnyNhpeCamDiEkkWl0SLfph/view", "7.1")
  + vli("roc-7-2", "VII · Fuerza sobre conductores. Momento sobre espira. Motor CC", "https://drive.google.com/file/d/1mJO6GzR4W--JjDGFLAluVHy5pVQeMBB0/view", "7.2 · 7.3")
  + '    </ul>\n  </div>\n\n'
  '  <div class="sheet">\n    <h3 class="nocheck">Moyano</h3>\n    <ul class="vlist">\n'
  + vli("moy-7", "Moyano · Interacción magnética", "https://drive.google.com/file/d/1GkQs7j4iNnMCH0S1QEhj-D3WqMIqgq-m/view", "teórico 2021")
  + vli("moy-7-cupla", "Moyano · Cupla sobre espiras", "https://drive.google.com/file/d/1jxp0EUnTtRZh5qRDU8b2UsWvfRixBN9J/view", "teórico 2021")
  + '    </ul>\n  </div>\n</section>\n')

main = ('<main class="wrap">\n\n' + mapa + "\n" + programa + "\n" + "\n".join(old_tema(n) for n in (1, 2, 3))
        + "\n" + repaso + "\n" + coloquio + "\n" + mas + "\n" + clases + "\n</main>")
page = head + header + "\n" + main + tail
page = re.sub(r"<!--AUTOEVAL-->.*?<!--/AUTOEVAL-->\n*", "", page, flags=re.S)
out = U7 / "index.html"
out.write_text(page, encoding="utf8")

# ---------- fuentes con {{STRIP}} expandido ----------
tmp = Path(tempfile.mkdtemp())
for f in (U7 / "fuentes" / "u7").iterdir():
    s = f.read_text(encoding="utf8")
    def strip(m):
        a, b = map(int, m.group(1).split("-"))
        return "".join('<button type="button" class="sl" data-n="%d" aria-label="Filmina %d"><img src="media/filminas/f%03d.webp" alt="Filmina %d de Pérez Lucero y Lazarte" loading="lazy"><span>%d</span></button>' % (n, n, n, n, n)
                       for n in range(a, b + 1) if (U7 / "media" / "filminas" / ("f%03d.webp" % n)).exists())
    (tmp / f.name).write_text(re.sub(r"\{\{STRIP:(\d+-\d+)\}\}", strip, s), encoding="utf8")

E = G / "esqueleto"
run = lambda *a: subprocess.run([sys.executable, *map(str, a)], check=True, cwd=E)
run(E / "build_unit.py", out, tmp)
o = out.read_text(encoding="utf8")
o = o.replace("y las páginas de la guía de Rocchietti con las resoluciones a mano de Calvo.", "y los de la guía de Rocchietti (Calvo no resolvió esta unidad: las respuestas son nuestras).")
out.write_text(o, encoding="utf8")
run(E / "add_filminas.py", out, U7 / "fuentes" / "filminas.py")
if (U7 / "fuentes" / "autoeval.py").exists():
    run(E / "add_autoeval.py", out, U7 / "fuentes" / "autoeval.py")
shutil.rmtree(tmp)
print("ok:", out)
