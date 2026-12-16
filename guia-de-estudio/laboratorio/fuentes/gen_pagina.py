#!/usr/bin/env python3
"""Arma la página de fichas de laboratorio (guia-de-estudio/laboratorio/index.html) a partir de la guía
oficial de laboratorios 2025 de la cátedra (06-laboratorio/guia-laboratorios-2025-catedra.pdf).
Uso, desde la raíz del repo:

    python3 guia-de-estudio/laboratorio/fuentes/gen_pagina.py

Usa el mismo cascarón que las guías de unidad (head/tail de unidad-01-02: checks, visor, imprimir)
y el CSS de prioridades de la Unidad IV.
"""
import re, runpy, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
G = ROOT / "guia-de-estudio"
LAB = G / "laboratorio"
SRC12 = (G / "unidad-01-02" / "index.html").read_text(encoding="utf8")
GH = "https://github.com/IgnacioQuintana57/fisica-2/blob/main/"
PDF = GH + "06-laboratorio/guia-laboratorios-2025-catedra.pdf"
A = 'target="_blank" rel="noopener"'

# CSS de prioridades (copiado de unidad-04/fuentes/gen_pagina.py) y de las fichas
s4 = (G / "unidad-04" / "fuentes" / "gen_pagina.py").read_text(encoding="utf8")
PRIO_CSS = re.search(r'PRIO_CSS = """(.*?)"""', s4, re.S).group(1)
LAB_CSS = """
/* Fichas de laboratorio */
.obj { background: var(--accent-soft); border-radius: 8px; padding: 10px 14px; }
.lab-fig { margin: 12px 0 14px; }
.lab-fig img { display: block; max-width: 100%; height: auto; max-height: 340px; border: 1px solid var(--line); border-radius: 8px; background: #fff; padding: 6px; margin: 0 auto; }
.lab-fig.multi { display: grid; gap: 8px; grid-template-columns: repeat(auto-fit, minmax(min(100%, 220px), 1fr)); align-items: center; }
.lab-fig.multi figcaption { grid-column: 1 / -1; }
.lab-fig figcaption { font-size: 14px; color: var(--muted); margin-top: 6px; text-align: center; }
.mini-tab { width: 100%; border-collapse: collapse; font-size: 14.5px; margin: 8px 0 12px; }
.mini-tab td, .mini-tab th { border: 1px solid var(--line); padding: 6px 8px; text-align: left; vertical-align: top; }
.mini-tab th { background: var(--accent-soft); font-weight: 600; }
.trap-inline { display: block; margin-top: 6px; background: var(--hot-soft); border-radius: 6px; padding: 6px 10px; font-size: 14.5px; }
ul.qs li { margin-bottom: 4px; }
.cheat { width: 100%; border-collapse: collapse; font-size: 14.5px; }
.cheat td, .cheat th { border-bottom: 1px solid var(--line); padding: 8px 6px; text-align: left; vertical-align: top; }
.cheat th { font-family: var(--f-mono); font-size: 12px; text-transform: uppercase; letter-spacing: .05em; color: var(--muted); }
.cheat td:first-child { font-family: var(--f-mono); font-weight: 600; white-space: nowrap; }
.vid-row { display: grid; gap: 16px; grid-template-columns: repeat(auto-fit, minmax(min(100%, 230px), 1fr)); }
.vid-row figure, .vid-lab { margin: 0; }
.vid-row video, .vid-lab video { display: block; width: 100%; max-height: 78vh; aspect-ratio: 9 / 16; background: #12252b; border-radius: 10px; }
.vid-row figcaption { font-size: 14.5px; margin-top: 8px; }
.vid-lab { margin: 14px 0 4px; border: 1px solid var(--line); border-radius: 10px; padding: 10px 14px; }
.vid-lab summary { cursor: pointer; font-weight: 600; }
.vid-lab video { max-width: 400px; margin: 12px auto 4px; }
@media (max-width: 640px) {
  .cheat, .cheat tbody, .cheat tr, .cheat td { display: block; width: auto; }
  .cheat tr:first-child { display: none; }
  .cheat tr { padding: 8px 0; border-bottom: 1px solid var(--line); }
  .cheat td { border: 0; padding: 2px 0; }
  .cheat td:nth-child(3)::before { content: "Gráfico / medición · "; color: var(--muted); font-family: var(--f-mono); font-size: 12px; }
  .cheat td:nth-child(4)::before { content: "Fórmula · "; color: var(--muted); font-family: var(--f-mono); font-size: 12px; }
  .mini-tab { font-size: 13px; }
}
"""

head = SRC12[:SRC12.index('<header class="top">')]
tail = SRC12[SRC12.index("</main>") + len("</main>"):]
tail = tail.replace('"fisica2-u1-2-visto"', '"fisica2-lab-visto"')
tail = re.sub(r"<footer>.*?</footer>", (
    '<footer>\n  <div class="wrap">Fichas armadas con la <a href="%s" %s>guía de laboratorios 2025 de la cátedra</a>. '
    'Las figuras son de esa guía. Guías de unidad: <a href="../unidad-01-02/index.html">I y II</a> · <a href="../unidad-03/index.html">III</a> · <a href="../unidad-04/index.html">IV</a>.</div>\n</footer>') % (PDF, A), tail, count=1, flags=re.S)
head = head.replace("<title>Física II · Unidades I–II</title>", "<title>Física II · Laboratorio</title>")
head = head.replace("</style>", PRIO_CSS + LAB_CSS + "</style>", 1)

NOMBRES = [("1", "Electrostática", "Presencial y remota"), ("2", "Capacitores", "Remota"), ("3", "Ley de Ohm", "Presencial y remota"),
           ("4", "Reglas de Kirchhoff", "Presencial y remota"), ("5", "Puente de Wheatstone", "Presencial y remota"),
           ("6", "Circuito potenciométrico", "Remota"), ("7", "Circuito RC", "Presencial y remota"), ("8", "Ley de Faraday-Lenz", "Presencial y remota"),
           ("9", "Galvanómetro de tangentes", "Presencial"), ("10", "Reflexión y refracción", "Presencial y remota"), ("11", "Interferencia y difracción", "Remota")]

CORTOS = ["Electrostática", "Capacitores", "Ohm", "Kirchhoff", "Wheatstone", "Potenciométrico", "RC", "Faraday", "Tangentes", "Refracción", "Interferencia"]

header = '''<header class="top">
  <div class="wrap">
    <div class="eyebrow">Física II · Libre · Laboratorio</div>
    <h1>Fichas de <span class="q">laboratorio</span> para el escrito</h1>
    <p class="lead">Las 11 prácticas de la <a href="%s" %s>guía de laboratorios 2025 de la cátedra</a>, con lo que piden en el escrito del examen libre: <b>qué se hizo, objetivo, materiales, esquema, gráfico y fórmulas</b>. Es la primera instancia del examen: si no se aprueba, no se sigue.</p>
  </div>
</header>

<nav class="tabs" aria-label="Secciones">
  <div class="wrap">
    <a href="#mapa">Cómo estudiarlo</a>
    <a href="#videos">Videos</a>
    <a href="#tabla">Las 11 en una tabla</a>
%s    <span id="avance" aria-live="polite"></span>
  </div>
</nav>
''' % (PDF, A, "".join('    <a href="#lab-%s">%s · %s</a>\n' % (n, n, c) for (n, _, _), c in zip(NOMBRES, CORTOS)))

mapa = '''<section class="block" id="mapa">
  <div class="sec-head"><h2>Cómo estudiar el laboratorio</h2><span class="tag">empezá por acá</span></div>
  <div class="prio-box must"><b>SÍ O SÍ de cada práctica (es lo que pide el escrito):</b> el <b>objetivo</b> en una oración, los <b>materiales</b>, el <b>esquema</b> dibujado (dónde va cada instrumento), <b>qué se mide y qué gráfico se hace</b> (qué va en cada eje y qué representa la pendiente o la curva) y la <b>fórmula</b> que se verifica. Las respuestas a las preguntas de los cuestionarios suman, pero van después.</div>
  <div class="overview">
    <div class="sheet">
      <h3>📝 Cómo practicar</h3>
      <ul>
        <li>Tapá la ficha y escribí de memoria los cinco puntos de una práctica al azar. Después compará.</li>
        <li>Dibujá los circuitos: amperímetro <b>en serie</b>, voltímetro <b>en paralelo</b>.</li>
        <li>La tabla de abajo es el repaso rápido de la previa.</li>
      </ul>
    </div>
    <div class="sheet">
      <h3>⚠️ Ojo: la numeración cambió</h3>
      <p style="margin:0">La guía 2025 tiene <b>11 prácticas</b> y no 12. Entraron <b>Capacitores</b> (virtual) y <b>Reflexión y refracción</b>; ya no están "Video de campo eléctrico", "Ondas" ni "Acústica (tubo de Kundt)". Faraday es la 8 y Galvanómetro de tangentes la 9.</p>
    </div>
    <div class="sheet">
      <h3>📄 Estructura de un informe (guía)</h3>
      <p style="margin:0">Título · descripción de la experiencia · materiales · esquema · cálculos teóricos · simulación (si corresponde) · resultados prácticos · conclusiones. Máximo 5 páginas. Si en el escrito te piden "contá la práctica", seguí ese orden.</p>
    </div>
  </div>
</section>
'''

def row(n, nom, mod, med, form):
    return '      <tr><td><a href="#lab-%s">%s</a></td><td><b>%s</b><br><span class="muted">%s</span></td><td>%s</td><td>%s</td></tr>\n' % (n, n, nom, mod, med, form)

tabla = ('<section class="block" id="tabla">\n  <div class="sec-head"><h2>Las 11 prácticas en una tabla</h2><span class="tag">repaso de la previa</span></div>\n'
  '  <div class="sheet">\n    <table class="cheat">\n      <tr><th>N°</th><th>Práctica</th><th>Qué se mide / gráfico</th><th>Fórmula</th></tr>\n'
  + row("1", "Electrostática", "Presencial y remota", "Cualitativo: péndulo, electroscopio, electróforo, jaula de Faraday. Carga por frotamiento, contacto e inducción.", "Inducción: queda con signo opuesto al inductor. \\(E = 0\\) dentro del conductor.")
  + row("2", "Capacitores", "Remota (PhET)", "\\(Q, V, C, E, U\\) al variar \\(A\\), \\(d\\) y el dieléctrico, conectado y desconectado; serie y paralelo.", "\\(C = \\varepsilon_0A/d\\), \\(Q = CV\\), \\(K = E_0/E\\), \\(U = \\tfrac12CV^2\\)")
  + row("3", "Ley de Ohm", "Presencial y remota", "\\(V\\) en función de \\(I\\) en \\(R = 4700\\ \\Omega\\): recta, <b>pendiente \\(= R\\)</b>. Serie, paralelo, mixto.", "\\(V = RI\\), \\(V_{ab} = E - Ir\\)")
  + row("4", "Kirchhoff", "Presencial y remota", "Corrientes en todas las ramas y caídas en cada resistor; se agrega \\(R_5\\) entre A y B.", "\\(\\sum I = 0\\), \\(\\sum\\varepsilon = \\sum IR\\)")
  + row("5", "Puente de Wheatstone", "Presencial y remota", "Se ajusta \\(R_3\\) hasta que el galvanómetro marca cero.", "\\(R_1/R_2 = R_x/R_3\\)")
  + row("6", "Potenciométrico", "Remota", "Se ajusta \\(R_2\\) hasta corriente cero en la rama de \\(E_x\\).", "\\(E_x = IR_2\\), \\(I = E_1/(R_1 + R_2 + r)\\)")
  + row("7", "Circuito RC", "Presencial y remota", "\\(v_C(t)\\) cargando y descargando: exponencial; \\(\\tau\\) gráfico (63 % / 37 %).", "\\(\\tau = RC\\), \\(v_C = E(1 - e^{-t/RC})\\)")
  + row("8", "Faraday-Lenz", "Presencial y remota", "Bobina + amperímetro + imán: corriente solo mientras el flujo cambia; sentido según el polo y si entra o sale. RL virtual.", "\\(\\varepsilon = -N\\,d\\Phi/dt\\); RL: \\(\\tau = L/R\\)")
  + row("9", "Galvanómetro de tangentes", "Presencial", "\\(\\tan\\theta\\) en función de \\(i\\) (N fijo) y de \\(N\\) (i fija): rectas.", "\\(B = B_t\\tan\\theta = \\mu_0Ni/2R\\)")
  + row("10", "Reflexión y refracción", "Presencial y remota", "Ángulos de incidencia y refracción → \\(n\\); ángulo crítico; \\(s\\) y \\(s'\\) de una lupa → \\(f\\).", "Snell, \\(\\theta_c = \\arcsin(1/n)\\), \\(1/f = 1/s + 1/s'\\)")
  + row("11", "Interferencia y difracción", "Remota (PhET)", "Posición de los máximos → \\(\\lambda\\) y \\(f\\); patrón de una ranura, disco de Airy, red, Young.", "\\(d\\sin\\theta = m\\lambda\\), \\(z_m = m\\lambda L/d\\), \\(c = \\lambda f\\)")
  + '    </table>\n  </div>\n</section>\n')

fichas = (LAB / "fuentes" / "fichas.html").read_text(encoding="utf8")

# Videos (guia-de-estudio/videos/media): los tres completos arriba y, en cada ficha, el tramo de esa práctica.
V = "../videos/media/"
COMPLETOS = [("lab-01-02", "Labs 1 y 2 · Electrostática y capacitores", "4:43"),
             ("lab-03-07", "Labs 3 a 7 · Circuitos", "6:14"),
             ("lab-08-11", "Labs 8 a 11 · Magnetismo y óptica", "5:37")]
# práctica: (video, segundo inicial, segundo final)
TRAMOS = {
    1: ("lab-01-02", 16.3, 162.5),
    2: ("lab-01-02", 162.5, 249.3),
    3: ("lab-03-07", 17.3, 121.4),
    4: ("lab-03-07", 121.4, 179.8),
    5: ("lab-03-07", 179.8, 229.3),
    6: ("lab-03-07", 229.3, 277.3),
    7: ("lab-03-07", 277.3, 338.9),
    8: ("lab-08-11", 15.8, 79.9),
    9: ("lab-08-11", 79.9, 158.8),
    10: ("lab-08-11", 158.8, 233.0),
    11: ("lab-08-11", 233.0, 292.9),
}
videos = ('<section class="block" id="videos">\n  <div class="sec-head"><h2>Videos de las prácticas</h2><span class="tag">objetivo, materiales, qué se hace, qué se observa y conclusión</span></div>\n'
  '  <p>Lo que aparece en el papelito <b>«Decilo así»</b> es para escribirlo tal cual. Cada práctica termina con una ficha para capturar. El tramo de cada lab está también adentro de su ficha, más abajo.</p>\n  <div class="vid-row">\n'
  + "".join('    <figure><video src="%s%s.mp4" poster="%s%s.jpg" controls preload="none" playsinline></video><figcaption><b>%s</b> · %s</figcaption></figure>\n' % (V, f, V, f, t, d) for f, t, d in COMPLETOS)
  + '  </div>\n</section>\n')
for n, (f, a, b) in TRAMOS.items():
    bloque = ('<details class="vid-lab"><summary>▶ Video de esta práctica (%d:%02d)</summary><video src="%s%s.mp4#t=%s,%s" controls preload="none" playsinline></video></details>'
              % (*divmod(round(b - a), 60), V, f, a, b))
    fichas, k = re.subn(r'(<section class="block tema" id="lab-%d">.*?<p class="obj">.*?</p>)' % n, lambda m: m.group(1) + "\n    " + bloque, fichas, count=1, flags=re.S)
    assert k == 1, "no encontré la ficha %d" % n
vf = '<section class="block" id="vf"></section>\n'

main = '<main class="wrap">\n\n' + mapa + "\n" + videos + "\n" + tabla + "\n" + fichas + "\n" + vf + "\n</main>"
page = head + header + "\n" + main + tail
page = re.sub(r"<!--AUTOEVAL-->.*?<!--/AUTOEVAL-->\n*", "", page, flags=re.S)
out = LAB / "index.html"
out.write_text(page, encoding="utf8")

E = G / "esqueleto"
sys.path.insert(0, str(E))
import add_print
add_print.apply(out)
subprocess.run([sys.executable, str(E / "add_autoeval.py"), str(out), str(LAB / "fuentes" / "autoeval.py")], check=True, cwd=E)
print("ok:", out)
