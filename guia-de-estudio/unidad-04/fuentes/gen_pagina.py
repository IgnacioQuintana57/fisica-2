#!/usr/bin/env python3
"""Arma la página de la Unidad IV (corriente eléctrica) a partir del "cascarón" de la guía U1-2,
igual que unidad-03/fuentes/gen_pagina.py. Uso, desde la raíz del repo:

    python3 guia-de-estudio/unidad-04/fuentes/gen_pagina.py

Diferencia con U3: cada subtema lleva la marca SÍ O SÍ o Para tener en cuenta (clases .prio y .prio-box).
"""
import re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
G = ROOT / "guia-de-estudio"
U4 = G / "unidad-04"
SRC12 = (G / "unidad-01-02" / "index.html").read_text(encoding="utf8")
GH = "https://github.com/IgnacioQuintana57/fisica-2/blob/main/"
CUAD = GH + "01-guias-problemas/cuadernillo-problemas-2025-catedra.pdf"
ROC = GH + "01-guias-problemas/guia-rocchietti.pdf"
INT = GH + "01-guias-problemas/practicos-intensivo-lazarte/04-corriente-electrica.pdf"
CALVO = GH + "02-solucionarios/resoluciones-calvo-2022/guias-13-16-corriente-fem-joule.pdf"
VID = "https://drive.google.com/file/d/188V5OvLSz7rpLHSxf0nrBTH2HkUf7GzZ/view"
A = 'target="_blank" rel="noopener"'

PRIO_CSS = """
/* Prioridades SÍ O SÍ / Para tener en cuenta (U4 en adelante) */
.prio { display: inline-block; font-family: var(--f-mono); font-size: 11px; font-weight: 600; letter-spacing: .03em; padding: 2px 7px; border-radius: 4px; margin-left: 6px; vertical-align: 2px; white-space: nowrap; }
.prio.must { background: var(--hot); color: #fff; }
.prio.read { color: var(--muted); border: 1px dashed var(--line); font-weight: 400; margin-left: 0; margin-right: 6px; }
h4 .prio.read { margin-left: 6px; margin-right: 0; }
.prio-box { border-radius: 10px; padding: 12px 16px; margin: 0 0 14px; font-size: 15.5px; line-height: 1.5; }
.prio-box.must { background: var(--hot-soft); border-left: 4px solid var(--hot); }
.prio-box.read { background: var(--accent-soft); border-left: 4px dashed var(--muted); }
.prio-tab { width: 100%; border-collapse: collapse; font-size: 15px; }
.prio-tab td, .prio-tab th { text-align: left; vertical-align: top; padding: 8px 10px; border-bottom: 1px solid var(--line); }
.prio-tab th { font-family: var(--f-mono); font-size: 12px; text-transform: uppercase; letter-spacing: .05em; color: var(--muted); font-weight: 600; }
@media (max-width: 600px) {
  .prio-tab, .prio-tab tbody, .prio-tab tr, .prio-tab td { display: block; width: auto; }
  .prio-tab tr:first-child { display: none; }
  .prio-tab tr { border-bottom: 1px solid var(--line); padding: 8px 0; }
  .prio-tab td { border: 0; padding: 3px 0; }
  .prio-tab td:nth-child(2)::before { content: "SÍ O SÍ · "; color: var(--hot); font-family: var(--f-mono); font-size: 12px; font-weight: 600; }
  .prio-tab td:nth-child(3)::before { content: "Para tener en cuenta · "; color: var(--muted); font-family: var(--f-mono); font-size: 12px; }
}
@media print { .prio.must { color: #000; border: 1.5px solid #000; background: none; } .prio-box { border: 1px solid #999; } }
"""

# ---------- cascarón ----------
head = SRC12[:SRC12.index('<header class="top">')]
tail = SRC12[SRC12.index("</main>") + len("</main>"):]
tail = tail.replace('"fisica2-u1-2-visto"', '"fisica2-u4-visto"')
tail = re.sub(r"<footer>.*?</footer>", (
    '<footer>\n  <div class="wrap">Guía armada con el material del repo <a href="https://github.com/IgnacioQuintana57/fisica-2" %s>fisica-2</a>. '
    'Filminas de Pérez Lucero y Lazarte; resoluciones a mano de Agustín Calvo (2022). Página anterior: '
    '<a href="../unidad-03/index.html">Unidad III</a>. Próxima: Unidad V (circuitos).</div>\n</footer>') % A, tail, count=1, flags=re.S)
head = head.replace("<title>Física II · Unidades I–II</title>", "<title>Física II · Unidad IV</title>")
head = head.replace("</style>", PRIO_CSS + "</style>", 1)

header = '''<header class="top">
  <div class="wrap">
    <div class="eyebrow">Física II · Libre · Unidad IV</div>
    <h1>Unidad IV: <span class="q">corriente</span>, fem y energía eléctrica</h1>
    <p class="lead">Unidad corta y muy de práctico. Cada punto está marcado <span class="prio must" style="margin-left:0">SÍ O SÍ</span> (lo que se toma en el práctico o en el coloquio) o <span class="prio read">Para tener en cuenta</span> (una leída para no quedar en blanco). Si tenés poco tiempo, hacé solo lo rojo y los ejercicios de arriba de cada tema.</p>
  </div>
</header>

<nav class="tabs" aria-label="Secciones">
  <div class="wrap">
    <a href="#mapa">Qué se toma</a>
    <a href="#programa">Programa</a>
    <a href="#tema-1">1 · Corriente y resistencia</a>
    <a href="#tema-2">2 · Fem</a>
    <a href="#tema-3">3 · Potencia</a>
    <a href="#repaso">Repaso</a>
    <a href="#clases">Clases grabadas</a>
    <span id="avance" aria-live="polite"></span>
  </div>
</nav>
'''

mapa = '''<section class="block" id="mapa">
  <div class="sec-head"><h2>Qué se toma de esta unidad</h2><span class="tag">empezá por acá</span></div>
  <div class="prio-box must"><b>Si tenés una hora:</b> Tema 1, puntos 4 y 5 (\\(R = \\rho L/S\\) y \\(R(T)\\)) con los ejercicios 1 y 2 del Tema 1, que son el P3 del final. Tema 2 completo (es corto) con el ejercicio 2. Del Tema 3, solo \\(P = I^2R\\). La ficha del Lab III.</div>
  <div class="sheet">
    <table class="prio-tab">
      <tr><th>Punto</th><th><span class="prio must" style="margin-left:0">SÍ O SÍ</span></th><th><span class="prio read">Para tener en cuenta</span></th></tr>
      <tr><td><b>4.1</b> Corriente y resistencia</td><td>Corriente y sentido · \\(J = nqv_d\\) y cómo sacar \\(n\\) · resistividad y Ohm microscópica · \\(\\rho(T)\\) y \\(R(T)\\) · \\(R = \\rho L/S\\) y \\(V = RI\\) · <b>P3 del práctico</b></td><td>Semiconductores y superconductores · flujo radial · teoría de la conducción metálica (\\(\\tau\\))</td></tr>
      <tr><td><b>4.2</b> Fem y Ohm generalizada</td><td>Todo: fem ideal y real · \\(V_{ab} = \\varepsilon \\mp Ir\\) · \\(I = \\varepsilon/(R + r)\\) · diagrama de potencial · <b>3/42 en coloquio</b></td><td>—</td></tr>
      <tr><td><b>4.3</b> Energía y potencia</td><td>\\(P = VI = I^2R = V^2/R\\) y \\(Q = Pt\\) (lo pide el P5)</td><td>Potencia de una fuente · kWh · máxima transferencia y rendimiento (sale en V/F)</td></tr>
      <tr><td><b>Lab 3</b> Ley de Ohm</td><td>Objetivo, circuito con voltímetro y amperímetro, gráfico \\(V\\)–\\(I\\) y pendiente \\(= R\\)</td><td>—</td></tr>
    </table>
  </div>
  <div class="overview">
    <div class="sheet">
      <h3>🎓 Coloquio</h3>
      <div class="chips" style="margin-bottom:8px">
        <span class="chip hot"><b>4.2</b> Fem y Ohm generalizada · 3/42</span>
        <span class="chip"><b>4.1</b> Corriente · 1/42</span>
        <span class="chip"><b>4.3</b> Potencia · no salió</span>
      </div>
      <p class="src">Veces que salió en 42 coloquios (salidores 22-23). Unidad poco tomada en el coloquio: lo fuerte es el práctico.</p>
    </div>
    <div class="sheet">
      <h3>📐 Práctico</h3>
      <ul>
        <li><b>P3 del final:</b> resistencia de un alambre de cobre desde la masa o el largo, y a otra temperatura. Salió en el 1er parcial 2025 y en los dos finales 2020.</li>
        <li>Velocidad de deriva y densidad de corriente.</li>
        <li>Fem y resistencia interna con dos mediciones.</li>
      </ul>
    </div>
    <div class="sheet">
      <h3>🔬 Laboratorio</h3>
      <ul>
        <li><b>Lab 3</b> Ley de Ohm (en el plan figuraba como III): resumen en el Tema 1 y <a href="../laboratorio/index.html#lab-3">ficha completa</a>.</li>
        <li>Kirchhoff, Wheatstone, potenciométrico y RC (labs 4 a 7) son de la Unidad V.</li>
      </ul>
    </div>
  </div>
</section>
'''

def pitem(href, pc, pt, pf, prio):
    cls = "pf hot" if pf.startswith("3") else ("pf none" if pf == "no salió" else "pf")
    tag = '<span class="prio must">SÍ O SÍ</span>' if prio == "m" else '<span class="prio read">en parte para leer</span>'
    return '    <a class="pitem" href="#%s"><span class="pc">%s</span><span class="pt">%s %s</span><span class="%s">%s</span></a>\n' % (href, pc, pt, tag, cls, pf)

programa = ('<section class="block" id="programa">\n'
  '  <div class="sec-head"><h2>Programa de esta unidad</h2><span class="tag">texto oficial · tocá un punto para ir a su teoría</span></div>\n'
  '  <div class="sheet prog">\n'
  + pitem("t-corriente", "4.1", "Intensidad de corriente. Modelo clásico de conducción. Resistividad. Ley de Ohm. Variación de la resistividad con la temperatura.", "1/42", "m")
  + pitem("t-fem", "4.2", "Fuerza electromotriz y ley de Ohm generalizada. Diagrama de potencial en un circuito.", "3/42", "m")
  + pitem("t-potencia", "4.3", "Energía y potencia en corriente continua. Efecto Joule.", "no salió", "r")
  + '  </div>\n  <p class="note">Texto del programa vigente (el de los modelos de coloquio 2025). Del 4.3 lo SÍ O SÍ es solo la potencia en una resistencia; el resto es para leer.</p>\n</section>\n')

# ---------- ejercicios que van a "Todos los prácticos" ----------
def cuad(n, enun, nota, fig=None):
    f = ''
    if fig:
        f = '\n    <p class="src"><a href="media/cuadernillo/%s.webp" %s>Ver la figura en la página del cuadernillo</a></p>' % (fig, A)
    return ('<div class="sheet problem mini">\n    <h3>Cuadernillo %s</h3>\n    <p>%s</p>%s\n'
            '    <p class="res-note">%s</p>\n  </div>') % (n, enun, f, nota)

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
        inten("13.5", "Conductor de sección variable", "i02", ["i03", "i04"], "es el 4.2.2 del cuadernillo y el 13.5 de Rocchietti"),
        inten("13.6", "Carga con i(t) = 2t² − 3t + 7", "i05", [], "es el 4.2.3 del cuadernillo · enunciado y resolución en la misma lámina. Da 33,3 C; Calvo (foto c03) llega a 34 C por un error de cuenta en \\(\\tfrac23(4^3 - 2^3)\\)"),
        inten("14.2", "Alambre de platino de 1,5 m", "i06", ["i07"], "es el 4.2.5 del cuadernillo · la cátedra parte de \\(\\rho_0\\) a 0 °C y pasa a 20 °C: da 20,3 Ω"),
        inten("14.5", "Porcentaje de cambio de R de 0 °C a 160 °C", "i08", ["i09"], "es el 4.2.6 del cuadernillo · en la lámina dice «(1 − 10 × 0,00393)» pero la cuenta está hecha con 20: es una errata. Da 69 %"),
        SUB_C,
        cuad("4.2.1", "Un alambre de cobre de 3 mm² de sección conduce 5 A. ¿Cuál es el módulo de la velocidad de desplazamiento de los electrones?", "Es el 13.1 de Rocchietti: Calvo lo resuelve en la foto c01 y da \\(v_d \\approx 1{,}23\\times10^{-4}\\) m/s (con \\(n_{Cu} = 8{,}49\\times10^{28}\\) m⁻³)."),
        cuad("4.2.4", "Un conductor cilíndrico homogéneo de radio 1,2 cm transporta 3 A, generada por un campo de 120 V/m. Determinar la resistividad del material.", "Es el 14.1 de Rocchietti (Calvo, foto c03). \\(\\rho = E/J = ES/I \\approx 1{,}8\\times10^{-2}\\ \\Omega\\cdot\\)m."),
        cuad("4.2.9", "Por un hilo de cobre de 1 mm de diámetro circulan 5 A. a) ¿Cuántos electrones atraviesan en un segundo una sección? b) ¿Cuál es la velocidad de arrastre? Datos: \\(M_{Cu} = 64\\) g/mol, \\(\\delta = 9\\) g/cm³.", SIN + " a) \\(I/e = 3{,}1\\times10^{19}\\) electrones por segundo. b) \\(n = N_A\\delta/M = 8{,}5\\times10^{28}\\) m⁻³ y \\(v_d \\approx 4{,}7\\times10^{-4}\\) m/s."),
        cuad("4.2.11", "Tabla de \\(I\\) y \\(V\\) de un alambre: (0,5 A; 4,75 V), (1 A; 5,81 V), (1,5 A; 7,05 V), (2 A; 8,56 V). a) Graficar \\(V(I)\\): ¿sigue la ley de Ohm? b) Estimar la resistencia con 1,5 A. c) Compararla con la resistencia media entre 1 A y 2 A.", SIN + " a) No: \\(V/I\\) no es constante (9,5 Ω; 5,8 Ω; 4,7 Ω; 4,3 Ω) y la recta no pasa por el origen. c) \\(\\Delta V/\\Delta I = (8{,}56 - 5{,}81)/1 = 2{,}75\\ \\Omega\\)."),
        cuad("4.2.17", "Una resistencia \\(R\\) en un recinto cerrado está conectada a una batería de 12 V. A 0 °C la corriente es 0,12 A y a 40 °C baja a 0,1 A. Determinar \\(\\alpha\\).", SIN + " \\(R_0 = 100\\ \\Omega\\), \\(R_{40} = 120\\ \\Omega\\) y \\(\\alpha = (120 - 100)/(100\\cdot40) = 0{,}005\\) 1/°C.", "p30"),
        cuad("4.2.18", "Un alambre de cobre y uno de hierro de 10 m y 2 mm de diámetro se unen formando un alambre compuesto al que se aplican 100 V. Calcular en cada uno: diferencia de potencial, densidad de corriente y campo. \\(\\rho_{Cu} = 1{,}7\\times10^{-8}\\), \\(\\rho_{Fe} = 10^{-7}\\ \\Omega\\cdot\\)m.", SIN + " Están en serie: \\(R_{Cu} = 0{,}054\\ \\Omega\\), \\(R_{Fe} = 0{,}318\\ \\Omega\\), \\(I = 268\\) A. \\(V_{Cu} = 14{,}5\\) V, \\(V_{Fe} = 85{,}5\\) V. \\(J = 8{,}5\\times10^7\\) A/m² en los dos (misma corriente y sección). \\(E_{Cu} = 1{,}45\\) V/m, \\(E_{Fe} = 8{,}55\\) V/m."),
        cuad("4.3.1", "<i>Opcional.</i> La corriente en un conductor es \\(i = 4 + 2t^2\\) (A, s). Hallar el valor medio y el valor medio cuadrático entre 0 y 10 s.", SIN + " Medio: \\(\\frac1{10}\\int_0^{10} i\\,dt \\approx 70{,}7\\) A. Cuadrático: \\(\\sqrt{\\frac1{10}\\int_0^{10} i^2dt} \\approx 92{,}5\\) A."),
        cuad("4.3.2 y 4.3.3", "<i>Opcionales.</i> Conductor cilíndrico hueco de largo \\(L\\) y radios \\(R_1\\), \\(R_2\\), conductividad \\(\\sigma\\). Resistencia con la corriente a) paralela al eje, b) radial hacia afuera.", SIN + " a) \\(R = L/[\\sigma\\pi(R_2^2 - R_1^2)]\\). b) \\(R = \\ln(R_2/R_1)/(2\\pi\\sigma L)\\): es el punto 6 de la teoría."),
        SUB_R,
        roc("Sección 13 · Corriente eléctrica. Teoría cinética", ["r24R"], ["c01", "c02", "c03"], "El 13.1 es el 4.2.1 del cuadernillo y el 13.5 es el 4.2.2."),
        roc("Sección 14 · Resistividad, variación con la temperatura y ley de Ohm", ["r24R", "r25L"], ["c03", "c04", "c05", "c06"], "El 14.1 es el 4.2.4, el 14.2 es el 4.2.5 y el 14.5 es el 4.2.6 del cuadernillo.")],
    2: [SUB_C,
        cuad("4.2.12", "La aguja de un galvanómetro se desvía toda su escala (50 divisiones) con 0,1 mA. Su resistencia es 5 Ω. ¿Qué hay que hacer para transformarlo a) en un amperímetro con 0,2 A por división, b) en un voltímetro con 0,5 V por división?", "Es de instrumentos (Unidad V, 5.2), pero está en este capítulo. " + SIN + " a) Fondo de escala 10 A: shunt en paralelo \\(R_s = I_gR_g/(I - I_g) \\approx 5\\times10^{-5}\\ \\Omega\\). b) Fondo de escala 25 V: resistencia en serie \\(R = V/I_g - R_g \\approx 250\\) kΩ."),
        SUB_R,
        roc("Sección 15 · Fem y ley de Ohm generalizada", ["r25L", "r25R"], ["c06", "c07"], "El 15.1 y el 15.2 están resueltos arriba (ojo: en el 15.1 la resistencia interna es 0,9 Ω, no 9 Ω). El 15.3 y el 15.4 los resuelve Calvo en la foto c07.")],
    3: [SUB_C,
        cuad("4.2.10", "Tres resistores iguales en serie consumen 10 W con cierta tensión. ¿Qué potencia consumen si se conectan en paralelo a la misma tensión?", SIN + " Serie: \\(V^2/3R = 10\\) W. Paralelo: \\(V^2/(R/3) = 9\\cdot10 = 90\\) W."),
        cuad("4.2.14", "El calorímetro K tiene una espiral de \\(R_1 = 60\\ \\Omega\\) conectada como en la figura, con \\(R_2 = 30\\ \\Omega\\). ¿Qué temperatura alcanzan 480 g de agua a 20 °C después de 5 minutos, si el amperímetro marca 6 A?", SIN + " \\(R_1\\) y \\(R_2\\) en paralelo y el amperímetro mide el total: por la espiral pasan \\(6\\cdot30/90 = 2\\) A, \\(Q = I^2R_1t = 72\\) kJ y \\(\\Delta T = Q/(mc) \\approx 36\\) °C: llega a unos 56 °C.", "p29"),
        cuad("4.2.15", "Una pava eléctrica con 1 L de agua a 13,5 °C hierve a los 5 minutos. a) ¿Qué potencia consume? b) ¿Cuál es su resistencia con 120 V?", SIN + " a) \\(Q = mc\\Delta T = 361{,}6\\) kJ en 300 s: \\(P \\approx 1205\\) W. b) \\(R = V^2/P \\approx 11{,}9\\ \\Omega\\)."),
        cuad("4.2.16", "Un calentador de inmersión alimentado por una batería de 12 V con \\(R = 1\\ \\Omega\\). ¿Cuánto tarda en llevar 1 kg de agua de 10 °C a 100 °C?", SIN + " \\(P = V^2/R = 144\\) W y \\(Q = 376{,}2\\) kJ: \\(t \\approx 2610\\) s, unos 44 minutos."),
        cuad("4.2.19", "Batería de auto de 12 V y 55 Ah. a) Energía almacenada. b) ¿Cuánto tarda en descargarse con 4 luces de posición de 15 W?", SIN + " a) \\(U = qV = 55\\cdot3600\\cdot12 = 2{,}38\\times10^6\\) J. b) \\(t = U/P = 2{,}38\\times10^6/60 = 39\\,600\\) s \\(= 11\\) h."),
        cuad("4.3.4", "<i>Opcional.</i> Un motor funciona con 24 V; disipa 4,5 W por Joule en sus bobinados de 0,5 Ω. Hallar la corriente, la potencia que consume, la potencia mecánica, el rendimiento y el costo de 10 h a $0,10 el kWh.", SIN + " \\(I = \\sqrt{4{,}5/0{,}5} = 3\\) A, \\(P = 72\\) W, \\(P_{\\text{mec}} = 67{,}5\\) W, \\(\\eta = 93{,}75\\) %, 0,72 kWh → $0,072.", "p31"),
        SUB_R,
        roc("Sección 16 · Intercambios de energía. Efecto Joule", ["r25R", "r26L"], ["c08", "c09"], "El 16.6 es el 4.2.8 del cuadernillo, resuelto arriba.")],
}

LAB = {
    1: '''<div class="part" data-part="lab">
    <div class="part-h">③ Laboratorio</div>
  <div class="sheet">
    <h3>Lab III · Ley de Ohm <span class="prio must">SÍ O SÍ</span></h3>
    <p class="note" style="margin-top:0">En la <a href="https://github.com/IgnacioQuintana57/fisica-2/blob/main/06-laboratorio/guia-laboratorios-2025-catedra.pdf" target="_blank" rel="noopener">guía de laboratorios 2025</a> es el <b>Laboratorio N° 3</b> (páginas 24 a 35). La ficha completa, con los circuitos de la guía, está en las <a href="../laboratorio/index.html#lab-3">fichas de laboratorio</a>.</p>
    <figure class="lab-fig" style="margin:10px 0"><img src="../laboratorio/media/lab3-circuito.webp" alt="Circuito del Lab 3: fuente E, amperímetro en serie con R y voltímetro en paralelo" loading="lazy" style="max-width:100%;max-height:260px;border:1px solid var(--line);border-radius:8px;background:#fff;padding:6px"></figure>
    <ul>
      <li><b>Objetivo (de la guía).</b> Verificar la ley de Ohm conectando baterías y resistores y midiendo corriente y caída de tensión; aplicar la ley de Ohm generalizada.</li>
      <li><b>Materiales y datos.</b> Fuente de continua variable, \\(R = 4700\\ \\Omega\\), amperímetro, voltímetro, multímetro digital. Segunda parte: \\(R_1 = 1000\\), \\(R_2 = 820\\), \\(R_3 = 4700\\), \\(R_4 = 1000\\ \\Omega\\) con \\(E = 6\\) V.</li>
      <li><b>Circuito.</b> Amperímetro <b>en serie</b> con \\(R\\), voltímetro <b>en paralelo</b>.</li>
      <li><b>Qué se hace.</b> Para distintos \\(E\\) se miden \\(V\\) e \\(I\\); se grafica <b>\\(V\\) en función de \\(I\\)</b>: recta por el origen cuya <b>pendiente es \\(R\\)</b>, que se compara con el multímetro. Se determina la resistencia interna de la fuente (\\(V_{ab} = E - Ir\\)). Se invierte la polaridad: cambian los signos, no los módulos.</li>
      <li><b>Segunda parte.</b> Serie, paralelo y mixto, midiendo y comparando con el cálculo. Serie: \\(R_{eq} = 7520\\ \\Omega\\) e \\(I \\approx 0{,}8\\) mA.</li>
      <li><b>Virtual.</b> V/F de resistencia (largo doble y sección a la mitad: \\(R\\) se <b>cuadruplica</b>), código de colores y un anexo de seguridad eléctrica (camino mano–mano, puesta a tierra de baja resistencia).</li>
    </ul>
  </div>
  </div>''',
    2: '''<div class="part" data-part="lab">
    <div class="part-h">③ Laboratorio</div>
  <div class="sheet"><p class="note" style="margin:0">Sin laboratorio propio. Lo que se usa de este tema en el lab es cómo se conectan los instrumentos: voltímetro en paralelo (mide \\(V_{ab}\\)) y amperímetro en serie (mide \\(I\\)), igual que en la filmina 154. Midiendo \\(V_{ab}\\) con dos corrientes distintas se sacan \\(\\varepsilon\\) y \\(r\\) de una pila.</p></div>
  </div>''',
    3: '''<div class="part" data-part="lab">
    <div class="part-h">③ Laboratorio</div>
  <div class="sheet"><p class="note" style="margin:0">Sin laboratorio propio. La lamparita del Lab III es un ejemplo de efecto Joule: se calienta y por eso deja de ser óhmica.</p></div>
  </div>''',
}

def old_tema(n):
    return ('<section class="block tema" id="tema-%d">\n  <div class="part" data-part="practico">\n%s\n  </div>\n%s\n</section>\n'
            % (n, "\n".join(TODOS[n]), LAB[n]))

repaso = '''<section class="block" id="repaso">
  <div class="sec-head"><h2>Repaso final de la Unidad IV</h2><span class="tag">después de los 3 temas</span></div>
  <p class="lead">Cuando terminaste: hacé la autoevaluación, desarrollá en voz alta el 4.2 (diagrama de potencial incluido) y repetí un P3 sin mirar. Si sobra tiempo, los ejercicios de abajo.</p>
</section>

<section class="block" id="vf"></section>
'''

coloquio = '''<section class="block" id="coloquio">
  <div class="sec-head"><h2>Coloquio · cómo desarrollar el tema</h2><span class="tag">Bloque 1</span></div>

  <div class="sheet">
    <h3>4.2 · Fuerza electromotriz. Ley de Ohm generalizada. Diagrama de potencial <span class="chip hot" style="margin-left:6px"><b>3</b>/42</span> <span class="prio must">SÍ O SÍ</span></h3>
    <ol class="outline">
      <li>Para qué hace falta una fuente: sin ella las cargas igualan potenciales y la corriente se corta. Analogía de la bomba de agua.</li>
      <li>Definición: trabajo por unidad de carga, se mide en volts, no es una fuerza. Ejemplos de fuentes y qué energía convierten.</li>
      <li>Campos coulombiano y no coulombiano adentro de la fuente. Fem ideal: \\(V_{ab} = \\varepsilon\\) en abierto y en cerrado; cortocircuito.</li>
      <li>Fem real: resistencia interna en serie, \\(V_{ab} = \\varepsilon - Ir = IR\\), y de ahí \\(I = \\varepsilon/(R + r)\\). Casos límite: abierto, cortocircuito, \\(r = 0\\). Cómo se mide (voltímetro y amperímetro).</li>
      <li>Fuente que recibe corriente: \\(V_{ab} = \\varepsilon + Ir\\) (carga de una batería).</li>
      <li>Cerrá con el diagrama de potencial del ejemplo de 12 V, 2 Ω y 4 Ω (0 → 12 → 8 → 8 → 0 V) y la suma igual a cero alrededor del lazo, que anticipa Kirchhoff.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-fem">Tema 2</a>. Clase 04 de 14:20 a 23:40.</p>
  </div>

  <div class="sheet">
    <h3>4.1 · Corriente. Modelo clásico de conducción. Resistividad. Ohm. Variación con la temperatura <span class="chip" style="margin-left:6px"><b>1</b>/42</span></h3>
    <ol class="outline">
      <li>Corriente como carga por unidad de tiempo; sentido convencional; es un escalar.</li>
      <li>Deducción de \\(I = nqv_dS\\) y \\(J = nqv_d\\); órdenes de magnitud (\\(10^6\\) m/s al azar contra \\(10^{-4}\\) m/s de deriva).</li>
      <li>Resistividad y Ohm microscópica \\(\\vec J = \\sigma\\vec E\\); tabla de metales, semiconductores y aislantes.</li>
      <li>\\(\\rho(T)\\) lineal, \\(\\alpha\\), y los casos de semiconductores y superconductores.</li>
      <li>De \\(E = \\rho J\\) a \\(V = RI\\) con \\(R = \\rho L/S\\); resistor óhmico y conductancia.</li>
      <li>Si queda tiempo: el modelo de conducción con el tiempo libre medio, \\(\\rho = m/ne^2\\tau\\), y por qué el conductor se calienta.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-corriente">Tema 1</a>. Clase 04 hasta 14:20 y desde 31:30.</p>
  </div>

  <div class="sheet">
    <h3>4.3 · Energía y potencia. Efecto Joule <span class="chip" style="margin-left:6px">no salió</span> <span class="prio read">Para tener en cuenta</span></h3>
    <ol class="outline">
      <li>\\(P = V_{ab}I\\) y en una resistencia \\(I^2R = V^2/R\\); efecto Joule.</li>
      <li>Balance de la fuente: \\(\\varepsilon I - I^2r\\) al entregar y \\(\\varepsilon I + I^2r\\) al recibir.</li>
      <li>Máxima transferencia (\\(R = r\\), \\(P_{\\max} = \\varepsilon^2/4r\\)) y rendimiento del 50 %.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-potencia">Tema 3</a>. Clase 04 de 23:40 a 31:30.</p>
  </div>
</section>
'''

mas = '''<section class="block" id="mas-practica">
  <div class="sec-head"><h2>Más práctica</h2></div>
  <div class="sheet">
    <h3 class="nocheck">Para seguir practicando</h3>
    <ul>
      <li>El <a href="%s" %s>intensivo de Lazarte</a> tiene 6 ejercicios de esta unidad, todos resueltos: 3 están arriba y el resto al final de la página.</li>
      <li><a href="%s" %s>Cuadernillo 2025</a>, capítulo 4, y <a href="%s" %s>guía de Rocchietti</a>, secciones 13 a 16, con las <a href="%s" %s>resoluciones de Calvo</a> (9 fotos).</li>
      <li><a href="%s" %s>Solucionario escaneado (Fourier)</a>: más problemas de finales de resistencia y fem con respuesta.</li>
    </ul>
  </div>
</section>
''' % (INT, A, CUAD, A, ROC, A, CALVO, A, GH + "02-solucionarios/solucionario-fisica-2-escaneado.pdf", A)

def vli(k, t, url, src):
    return '      <li data-k="%s" data-t="%s"><a href="%s" %s>%s</a> <span class="src">· %s</span></li>\n' % (k, t, url, A, t, src)

def vmom(k, t, base, src, moms, tr):
    m = "".join('<a href="%s?t=%d" %s>%s %s</a> ' % (base, int(mm) * 60 + int(ss), A, mm + ":" + ss, txt) for (mm, ss, txt) in moms)
    return ('      <li data-k="%s" data-t="%s"><a href="%s" %s>%s</a> <span class="src">· %s</span><div class="moms">%s<a class="tr" href="%s07-clases-grabadas/transcripciones/%s" %s>transcripción</a></div></li>\n'
            % (k, t, base, A, t, src, m, GH, tr, A))

clases = ('<section class="block" id="clases">\n'
  '  <div class="sec-head"><h2>Clases grabadas de esta unidad</h2><span class="tag">para ver o repasar</span></div>\n'
  '  <p class="lead">Todo lo que hay grabado de la Unidad IV, de más a menos útil. Si un link de Drive no abre, probalo con la cuenta <code>@mi.unc.edu.ar</code>. Lista completa en <a href="%s07-clases-grabadas/INDICE-VIDEOS.md" %s>el índice de videos</a>.</p>\n\n' % (GH, A)
  + '  <div class="sheet">\n    <h3 class="nocheck">Teórico · Gustavo Lazarte <span class="chip hot" style="margin-left:6px">recomendado</span></h3>\n'
  '    <p class="src">Una sola clase de 35 minutos, con transcripción. Si estás corto de tiempo, mirá de 14:20 a 23:40 (fem y diagrama de potencial).</p>\n    <ul class="vlist">\n'
  + vmom("laz-04", "04 · Corriente eléctrica", VID, "toda la unidad",
         [("00", "01", "Corriente"), ("03", "08", "Deriva"), ("06", "36", "Resistividad"), ("10", "57", "Resistencia"), ("14", "20", "Fem"), ("20", "32", "Fem real"), ("21", "34", "Diagrama de potencial"), ("23", "47", "Potencia"), ("29", "25", "Máxima transferencia"), ("31", "31", "Conducción metálica")], "04_CorrienteElectrica.md")
  + '    </ul>\n  </div>\n\n'
  '  <div class="sheet">\n    <h3 class="nocheck">Teórico · Rubén Rocchietti</h3>\n    <p class="src">Más largas y más detalladas.</p>\n    <ul class="vlist">\n'
  + vli("roc-4-1", "IV · Corriente. Teoría cinética. Resistividad", "https://drive.google.com/file/d/1AqakBgH3QYyN990KsHaEgYl_D-Y7TWz3/view", "4.1")
  + vli("roc-4-2", "IV · Resistencia. Fem. Energía y potencia eléctrica", "https://drive.google.com/file/d/1fWo4QpdMrTs0M2nyPnEbPqWwnM2Q2hpG/view", "4.1 · 4.2 · 4.3")
  + '    </ul>\n  </div>\n</section>\n')

main = ('<main class="wrap">\n\n' + mapa + "\n" + programa + "\n" + "\n".join(old_tema(n) for n in (1, 2, 3))
        + "\n" + repaso + "\n" + coloquio + "\n" + mas + "\n" + clases + "\n</main>")
page = head + header + "\n" + main + tail
page = re.sub(r"<!--AUTOEVAL-->.*?<!--/AUTOEVAL-->\n*", "", page, flags=re.S)
out = U4 / "index.html"
out.write_text(page, encoding="utf8")

# ---------- fuentes con {{STRIP}} expandido ----------
tmp = Path(tempfile.mkdtemp())
for f in (U4 / "fuentes" / "u4").iterdir():
    s = f.read_text(encoding="utf8")
    def strip(m):
        a, b = map(int, m.group(1).split("-"))
        return "".join('<button type="button" class="sl" data-n="%d" aria-label="Filmina %d"><img src="media/filminas/f%03d.webp" alt="Filmina %d de Pérez Lucero y Lazarte" loading="lazy"><span>%d</span></button>' % (n, n, n, n, n)
                       for n in range(a, b + 1) if (U4 / "media" / "filminas" / ("f%03d.webp" % n)).exists())
    (tmp / f.name).write_text(re.sub(r"\{\{STRIP:(\d+-\d+)\}\}", strip, s), encoding="utf8")

E = G / "esqueleto"
run = lambda *a: subprocess.run([sys.executable, *map(str, a)], check=True, cwd=E)
run(E / "build_unit.py", out, tmp)
run(E / "add_filminas.py", out, U4 / "fuentes" / "filminas.py")
if (U4 / "fuentes" / "autoeval.py").exists():
    run(E / "add_autoeval.py", out, U4 / "fuentes" / "autoeval.py")
shutil.rmtree(tmp)
print("ok:", out)
