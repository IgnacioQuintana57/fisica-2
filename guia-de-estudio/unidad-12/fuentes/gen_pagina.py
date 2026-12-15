#!/usr/bin/env python3
"""Arma la página de la Unidad XII (óptica) con el mismo cascarón que las guías anteriores
y las marcas SÍ O SÍ / Para tener en cuenta de la Unidad IV. Uso, desde la raíz del repo:

    python3 guia-de-estudio/unidad-12/fuentes/gen_pagina.py
"""
import re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
G = ROOT / "guia-de-estudio"
U12 = G / "unidad-12"
SRC12 = (G / "unidad-01-02" / "index.html").read_text(encoding="utf8")
GH = "https://github.com/IgnacioQuintana57/fisica-2/blob/main/"
CUAD = GH + "01-guias-problemas/cuadernillo-problemas-2025-catedra.pdf"
ROC = GH + "01-guias-problemas/guia-rocchietti.pdf"
INT = CUAD
LABPDF = GH + "06-laboratorio/guia-laboratorios-2025-catedra.pdf"
VID = "https://drive.google.com/file/d/1N4BXiP4DaVBNsdZ2zOSs4be80E55gK9T/view"
VID2 = "https://drive.google.com/file/d/1nkSEYL21rKZhnzWNaxqVC7mfTvVGDJfW/view"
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
tail = tail.replace('"fisica2-u1-2-visto"', '"fisica2-u12-visto"')
tail = re.sub(r"<footer>.*?</footer>", (
    '<footer>\n  <div class="wrap">Guía armada con el material del repo <a href="https://github.com/IgnacioQuintana57/fisica-2" %s>fisica-2</a>. '
    'Filminas de Pérez Lucero y Lazarte. Página anterior: '
    '<a href="../unidad-11/index.html">Unidad XI</a>. Fichas de laboratorio: <a href="../laboratorio/index.html">labs 1 a 11</a>.</div>\n</footer>') % A, tail, count=1, flags=re.S)
head = head.replace("<title>Física II · Unidades I–II</title>", "<title>Física II · Unidad XII</title>")
head = head.replace("</style>", PRIO_CSS + LABFIG_CSS + "</style>", 1)

header = '''<header class="top">
  <div class="wrap">
    <div class="eyebrow">Física II · Libre · Unidad XII · versión exprés</div>
    <h1>Unidad XII: <span class="q">óptica</span></h1>
    <p class="lead">Óptica geométrica (Snell, reflexión total, lentes), interferencia (Young, películas, Michelson), difracción y polarización. Es la unidad de los <b>Labs 10 y 11</b>, y en coloquio salieron interferencia (3), difracción (1) y polarización (1). Versión exprés: todos los conceptos con su marca <span class="prio must" style="margin-left:0">SÍ O SÍ</span> o <span class="prio read">Para tener en cuenta</span>, el capítulo 12 del cuadernillo resuelto y las fichas de los dos labs.</p>
  </div>
</header>

<nav class="tabs" aria-label="Secciones">
  <div class="wrap">
    <a href="#mapa">Qué se toma</a>
    <a href="#programa">Programa</a>
    <a href="#tema-1">1 · Geométrica</a>
    <a href="#tema-2">2 · Interferencia</a>
    <a href="#tema-3">3 · Difracción</a>
    <a href="#repaso">Repaso</a>
    <a href="#coloquio">Coloquio</a>
    <a href="#clases">Clases grabadas</a>
    <span id="avance" aria-live="polite"></span>
  </div>
</nav>
'''

mapa = '''<section class="block" id="mapa">
  <div class="sec-head"><h2>Qué se toma de esta unidad</h2><span class="tag">empezá por acá</span></div>
  <div class="prio-box must"><b>Si tenés una hora y media:</b> las fichas de los Labs 10 y 11 (Tema 1 y Tema 2), Snell y ángulo crítico, Young con su intensidad, películas delgadas, mínimos de una ranura, red y Malus. Lo geométrico de espejos y lentes, solo leído.</div>
  <div class="sheet">
    <table class="prio-tab">
      <tr><th>Punto</th><th><span class="prio must" style="margin-left:0">SÍ O SÍ</span></th><th><span class="prio read">Para tener en cuenta</span></th></tr>
      <tr><td><b>12.1–12.3</b> Geométrica</td><td>Snell, reflexión total, lente delgada · <b>Lab 10</b></td><td>Dispersión, espejos, fabricante de lentes, trazado de rayos</td></tr>
      <tr><td><b>12.4</b> Interferencia</td><td>Coherencia, Young, intensidad, películas delgadas · <b>Lab 11</b></td><td>Antirreflejo, Newton, Michelson</td></tr>
      <tr><td><b>12.5</b> Difracción</td><td>Una ranura, red de difracción · <b>Lab 11</b></td><td>Intensidad de una ranura, N ranuras, resolución</td></tr>
      <tr><td><b>12.6</b> Polarización</td><td>Polarizador, Malus, Brewster</td><td>Circular, fotoelasticidad</td></tr>
    </table>
  </div>
  <div class="overview">
    <div class="sheet">
      <h3>🎓 Coloquio</h3>
      <div class="chips" style="margin-bottom:8px">
        <span class="chip"><b>12.1–12.3</b> · nuevos</span><span class="chip"><b>12.4</b> · 3/42</span><span class="chip"><b>12.5</b> · 1/42</span><span class="chip"><b>12.6</b> · 1/42</span>
      </div>
      <p class="src">Los puntos de óptica geométrica son nuevos en el programa y no tienen clase de Lazarte.</p>
    </div>
    <div class="sheet">
      <h3>📐 Práctico</h3>
      <ul><li>Ningún problema del final (P1 a P11) es de esta unidad. Las cuentas del Lab 11 (λ con Young, red) son las que pueden caer en el escrito de laboratorio.</li></ul>
    </div>
    <div class="sheet">
      <h3>🔬 Laboratorio</h3>
      <ul><li><b>Lab 10</b> Reflexión y refracción: en el Tema 1 y <a href="../laboratorio/index.html#lab-10">ficha completa</a>.</li><li><b>Lab 11</b> Interferencia y difracción: en el Tema 2 y <a href="../laboratorio/index.html#lab-11">ficha completa</a>.</li></ul>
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
  + pitem("t-geometrica", "12.1", "Naturaleza de la luz. Reflexión y refracción, ley de Snell, índice de refracción. Reflexión interna total. Dispersión.", "nuevo", "m")
  + pitem("t-geometrica", "12.2", "Reflexión y refracción en una superficie plana. Reflexión y refracción en una superficie esférica.", "nuevo", "r")
  + pitem("t-geometrica", "12.3", "Lentes delgadas. Convergentes y divergentes. Ecuación del fabricante de lentes. Métodos gráficos.", "nuevo", "r")
  + pitem("t-interferencia", "12.4", "Interferencia. Experiencia de Young. Intensidad. Películas delgadas y cuñas. Anillos de Newton. Interferómetro de Michelson.", "3/42", "m")
  + pitem("t-difraccion", "12.5", "Difracción. Abertura única y múltiples. Intensidad de una ranura y de ranuras múltiples. Red de difracción.", "1/42", "m")
  + pitem("t-difraccion", "12.6", "Polarización de la luz. Medios para polarizar. Analizadores. Fotoelasticidad.", "1/42", "m")
  + '  </div>\n  <p class="note">Texto del programa vigente (el de los modelos de coloquio 2025). En las clases grabadas de Lazarte esta unidad es la "XII · Física ondulatoria", y la parte 2 es sonido (fuera del programa actual).</p>\n</section>\n')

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

SUB_C = '<div class="subpart">Más ejercicios · <a href="%s" %s>cuadernillo 2025 de la cátedra</a>, capítulo 12 (con respuestas de la cátedra, varias con errores que marcamos)</div>' % (CUAD, A)
SIN = "Sin resolución en el material."
TODOS = {
    1: [SUB_C,
        mini("Cuadernillo 12.2.8", "Objeto de 0,6 cm a 16,5 cm de un espejo cóncavo de radio 22 cm: posición, tamaño, orientación y naturaleza de la imagen.", "Respuesta de la cátedra: 33 cm, 1,2 cm, invertida, real. \\(f = 11\\) cm; \\(1/s' = 1/11 - 1/16{,}5\\); \\(m = -2\\).", []),
        mini("Cuadernillo 12.2.9", "Lo mismo con un espejo convexo.", "Respuesta de la cátedra: 6,6 cm detrás del espejo, 0,24 cm, virtual. \\(f = -11\\) cm; \\(m = +0{,}4\\): la imagen es <b>derecha</b> (el cuadernillo dice invertida, error).", []),
        mini("Cuadernillo 12.2.11", "Insecto de 3,75 mm a 22,5 cm de una lente planoconvexa (R = 13 cm, n = 1,7).", "Respuesta de la cátedra en a): 106,4 cm, real. \\(1/f = 0{,}7/13\\) → \\(f = 18{,}6\\) cm; \\(s' = 106\\) cm; \\(m = -4{,}73\\): imagen de 17,7 <b>mm</b>, <b>invertida</b> (el cuadernillo pone cm y derecha). Dar vuelta una lente delgada no cambia f, así que b) da lo mismo; la respuesta del cuadernillo para b) no cierra.", []),
        mini("Cuadernillo 12.2.13", "Dos lentes de |f| = 15 cm a 12 cm, objeto de 4 mm a 5 cm de la primera (el enunciado se contradice sobre cuál es divergente; la respuesta toma la primera divergente).", "Respuestas de la cátedra: −3,75 cm; 312,5 cm; real; 5,96 cm invertida. Primera: \\(s' = -3{,}75\\) cm, m = 0,75. Segunda (convergente): objeto a 15,75 cm, \\(s' \\approx 315\\) cm, m = −20. Total −15: 6 cm, invertida.", []),
        mini("Cuadernillo 12.2.6", "Haz que forma 47,5° con la superficie de un vidrio de n = 1,66: ángulos del reflejado y del refractado con la superficie.", "Respuestas de la cátedra: 47,5° y 26,7°. El reflejado forma el mismo ángulo con la superficie. Para el refractado, ojo: Snell usa el ángulo con la <b>normal</b> (42,5°): \\(\\operatorname{sen}\\theta_b = 0{,}676/1{,}66\\) → 24° con la normal. La respuesta 26,7° sale de usar 47,5° como si fuera desde la normal.", [])],
    2: [SUB_C,
        mini("Cuadernillo 12.2.15", "Rendijas a 0,3 mm, pantalla a 50 cm, 600 nm: distancia entre la segunda y la tercera línea oscura.", "Respuesta de la cátedra: 1 mm. Entre dos oscuras vecinas hay lo mismo que entre dos claras: \\(\\lambda R/d\\).", []),
        mini("Cuadernillo 12.2.17", "Young con 600 nm, orificios a 1 mm y pantalla a 3 m: posición de las tres primeras franjas brillantes.", "Respuesta de la cátedra: 1,8; 3,6 y 5,4 mm. \\(y_m = m\\lambda R/d\\).", [])],
    3: [SUB_C,
        mini("Lab 11 · red de difracción", "Con el simulador de ophysics: λ entre 400 y 700 nm, red de 200 a 500 líneas/mm, pantalla a 3–10 m.", "\\(d = 1/(\\text{líneas por metro})\\); por ejemplo, 500 líneas/mm → \\(d = 2\\) µm; con 600 nm, \\(\\operatorname{sen}\\theta_1 = 0{,}3\\). Más λ o más L, máximos más separados. Ficha completa en <a href='../laboratorio/index.html#lab-11'>laboratorio</a>.", [])],
}

def labcard(titulo, n, figs, items, nota=""):
    lis = "".join("      <li>%s</li>\n" % i for i in items)
    f = "".join('    <figure class="lab-fig"><img src="../laboratorio/media/%s.webp" alt="%s" loading="lazy"></figure>\n' % (fig, alt) for fig, alt in figs)
    return ('  <div class="sheet">\n    <h3>%s <span class="prio must">SÍ O SÍ</span></h3>\n'
            '    <p class="note" style="margin-top:0">En la <a href="%s" %s>guía de laboratorios 2025</a> es el <b>Laboratorio N° %s</b>. Ficha completa en las <a href="../laboratorio/index.html#lab-%s">fichas de laboratorio</a>.%s</p>\n'
            '%s    <ul>\n%s    </ul>\n  </div>\n') % (titulo, LABPDF, A, n, n, nota, f, lis)

LAB = {
    1: '<div class="part" data-part="lab">\n    <div class="part-h">③ Laboratorio</div>\n' + labcard(
        "Lab 10 · Reflexión y refracción", "10", [("lab10-refraccion", "Disco óptico con la lente semicilíndrica de acrílico y el rayo refractado")], [
        "<b>Objetivo.</b> Medir el índice de refracción de una lente de acrílico, su ángulo crítico y la potencia de una lente convergente.",
        "<b>Materiales.</b> Fuente de luz de un rayo, lente semicilíndrica de acrílico, disco óptico graduado, lupa.",
        "<b>Experiencia 1.</b> Se varía el ángulo de incidencia (unas 7 medidas), se lee el de refracción y con Snell (\\(n_{aire} = 1\\)) se calcula n; se promedia con su incerteza. Acrílico ≈ 1,49.",
        "<b>Experiencia 2.</b> Con la luz entrando por la cara curva (acrílico → aire), se gira hasta que el refractado sale rasante: ese es el ángulo crítico (≈ 42°). Más allá, reflexión total.",
        "<b>Experiencia 3.</b> Objeto a \\(s\\) de la lupa, imagen nítida a \\(s'\\): \\(1/f = 1/s + 1/s'\\) y \\(P = 1/f\\).",
        "<b>Virtual (PhET).</b> Refracción aire–agua y agua–vidrio a 30°, 45° y 60°; prismas y dispersión con 540 y 430 nm."]) + '  </div>',
    2: '<div class="part" data-part="lab">\n    <div class="part-h">③ Laboratorio</div>\n' + labcard(
        "Lab 11 · Interferencia y difracción (virtual)", "11", [], [
        "<b>Objetivo.</b> Comprobar la naturaleza ondulatoria de la luz, calcular la λ de un láser y la posición de máximos y mínimos.",
        "<b>Materiales.</b> Simulador «Interferencia de ondas» de PhET y el de redes de difracción de ophysics.",
        "<b>Interferencia.</b> Dos fuentes coherentes: se mide la distancia del máximo central al de primer orden y L, y se calcula \\(\\lambda = yd/L\\) y \\(f = c/\\lambda\\); se grafica \\(I/I_0\\).",
        "<b>Inverso del cuadrado.</b> Onda esférica: la amplitud cae como 1/r y la intensidad como \\(1/r^2\\).",
        "<b>Difracción.</b> Al achicar la ranura, el patrón se ensancha (contra la óptica geométrica). Con abertura circular, disco de Airy.",
        "<b>Red.</b> \\(d\\operatorname{sen}\\theta = m\\lambda\\): los máximos se separan más con mayor λ y mayor L.",
        "<b>Young con ranuras reales.</b> Las franjas de interferencia salen moduladas por la envolvente de difracción de cada ranura."]) + '  </div>',
    3: '<div class="part" data-part="lab">\n    <div class="part-h">③ Laboratorio</div>\n  <p class="note">La difracción es la segunda parte del <b>Lab 11</b>: está en la ficha del <a href="#tema-2">Tema 2</a>.</p>\n  </div>',
}

def old_tema(n):
    return ('<section class="block tema" id="tema-%d">\n  <div class="part" data-part="practico">\n%s\n  </div>\n%s\n</section>\n'
            % (n, "\n".join(TODOS[n]), LAB[n]))

repaso = '''<section class="block" id="repaso">
  <div class="sec-head"><h2>Repaso final de la Unidad XII</h2><span class="tag">después de los 3 temas</span></div>
  <p class="lead">Hacé la autoevaluación y repasá las fichas de los Labs 10 y 11 con su autoevaluación en la <a href="../laboratorio/index.html">página de laboratorio</a>. En una hoja: Young con la deducción de \\(d\\operatorname{sen}\\theta\\) y \\(I_0\\cos^2(\\phi/2)\\).</p>
</section>

<section class="block" id="vf"></section>
'''

coloquio = '''<section class="block" id="coloquio">
  <div class="sec-head"><h2>Coloquio · cómo desarrollar el tema</h2><span class="tag">Bloque 3</span></div>
  <div class="sheet">
    <h3>12.4 · Interferencia <span class="chip" style="margin-left:6px"><b>3</b>/42</span> <span class="prio must">SÍ O SÍ</span></h3>
    <ol class="outline">
      <li>Principio de superposición; fuentes coherentes; constructiva \\(m\\lambda\\) y destructiva \\((m + \\frac12)\\lambda\\).</li>
      <li>Young: dispositivo, \\(d\\operatorname{sen}\\theta\\), franjas, \\(y_m = Rm\\lambda/d\\), medición de λ.</li>
      <li>Intensidad con fasores: \\(I_0\\cos^2(\\phi/2)\\), \\(\\phi = 2\\pi(r_2 - r_1)/\\lambda\\).</li>
      <li>Películas delgadas: camino \\(2t\\), desfase de medio ciclo por reflexión, condiciones; cuña de aire; antirreflejo.</li>
      <li>Anillos de Newton y Michelson (\\(\\Delta L = m\\lambda/2\\)).</li>
    </ol>
    <p class="src">Teoría: <a href="#t-interferencia">Tema 2</a>. Clase 12a hasta 39:36.</p>
  </div>
  <div class="sheet">
    <h3>12.5 · Difracción <span class="chip" style="margin-left:6px"><b>1</b>/42</span></h3>
    <ol class="outline">
      <li>Qué es; Fresnel y Fraunhofer; Huygens.</li>
      <li>Una ranura: mínimos \\(a\\operatorname{sen}\\theta = m\\lambda\\) con el argumento de las dos mitades; ancho del patrón.</li>
      <li>Intensidad con fasores en arco: \\(I_0[\\operatorname{sen}(\\beta/2)/(\\beta/2)]^2\\).</li>
      <li>Dos ranuras finitas (Young modulado), N ranuras, red \\(d\\operatorname{sen}\\theta = m\\lambda\\), poder de resolución.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-difraccion">Tema 3</a>, puntos 1 a 3. Clase 12a, 39:36 a 1:02:00.</p>
  </div>
  <div class="sheet">
    <h3>12.6 · Polarización <span class="chip" style="margin-left:6px"><b>1</b>/42</span></h3>
    <ol class="outline">
      <li>Ondas transversales; luz polarizada y no polarizada.</li>
      <li>Polarizador (mitad de la intensidad) y analizador: Malus.</li>
      <li>Polarización por reflexión: Brewster.</li>
      <li>Circular y elíptica, birrefringencia; fotoelasticidad.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-difraccion">Tema 3</a>, puntos 4 a 6. Clase 12a desde 1:02:00.</p>
  </div>
  <div class="sheet">
    <h3>12.1 a 12.3 · Óptica geométrica <span class="chip" style="margin-left:6px">nuevos</span></h3>
    <ol class="outline">
      <li>Naturaleza de la luz; reflexión; Snell; índice; reflexión total; dispersión.</li>
      <li>Espejos planos y esféricos; refracción en superficie esférica.</li>
      <li>Lentes delgadas, fabricante de lentes, trazado de rayos.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-geometrica">Tema 1</a> (Sears caps. 33 y 34).</p>
  </div>
</section>
'''

mas = '''<section class="block" id="mas-practica">
  <div class="sec-head"><h2>Más práctica</h2></div>
  <div class="sheet">
    <h3 class="nocheck">Para seguir practicando</h3>
    <ul>
      <li><a href="%s" %s>Cuadernillo 2025</a>, capítulo 12: están casi todos en esta página.</li>
      <li>Sears, Zemansky, Young y Freedman, volumen 2, capítulos 33 a 36.</li>
    </ul>
  </div>
</section>
''' % (CUAD, A)

def vli(k, t, url, src):
    return '      <li data-k="%s" data-t="%s"><a href="%s" %s>%s</a> <span class="src">· %s</span></li>\n' % (k, t, url, A, t, src)

def vmom(k, t, base, src, moms, tr):
    m = "".join('<a href="%s?t=%d" %s>%s</a> ' % (base, s, A, txt) for (s, txt) in moms)
    return ('      <li data-k="%s" data-t="%s"><a href="%s" %s>%s</a> <span class="src">· %s</span><div class="moms">%s<a class="tr" href="%s07-clases-grabadas/transcripciones/%s" %s>transcripción</a></div></li>\n'
            % (k, t, base, A, t, src, m, GH, tr, A))

clases = ('<section class="block" id="clases">\n'
  '  <div class="sec-head"><h2>Clases grabadas de esta unidad</h2><span class="tag">para ver o repasar</span></div>\n'
  '  <p class="lead">Si un link de Drive no abre, probalo con la cuenta <code>@mi.unc.edu.ar</code>. Lista completa en <a href="%s07-clases-grabadas/INDICE-VIDEOS.md" %s>el índice de videos</a>.</p>\n\n' % (GH, A)
  + '  <div class="sheet">\n    <h3 class="nocheck">Teórico · Gustavo Lazarte <span class="chip hot" style="margin-left:6px">recomendado</span></h3>\n'
  '    <p class="src">La parte 1 (1 h 12 min) es toda la óptica física del programa; la parte 2 es sonido, que ya no está en el programa.</p>\n    <ul class="vlist">\n'
  + vmom("laz-12a", "12a · Física ondulatoria 1: interferencia, difracción, polarización", VID, "12.4 a 12.6",
         [(3, "00:03 Superposición"), (569, "09:29 Young"), (828, "13:48 Intensidad"), (1280, "21:20 Películas"), (1994, "33:14 Newton"), (2115, "35:15 Michelson"), (2376, "39:36 Difracción"), (3084, "51:24 Ranuras"), (3276, "54:36 Red"), (3720, "1:02:00 Polarización"), (4103, "1:08:23 Brewster")], "12a_FisicaOndulatoria_1.md")
  + vli("laz-12b", "12b · Física ondulatoria 2: sonido (fuera del programa actual)", VID2, "opcional")
  + '    </ul>\n  </div>\n\n'
  '  <div class="sheet">\n    <h3 class="nocheck">Teórico · Rubén Rocchietti</h3>\n    <ul class="vlist">\n'
  + vli("roc-12-1", "XII · Interferencia", "https://drive.google.com/file/d/162ba5Bw13GJDnTr3g4XfiqMLgyVXd6TZ/view", "12.4")
  + vli("roc-12-2", "XII · Láminas delgadas", "https://drive.google.com/file/d/1_L76wVAyn9piUxuDGvzf8gWT5kl4OKZ-/view", "12.4")
  + vli("roc-12-3", "XII · Difracción", "https://drive.google.com/file/d/1dDUEUsGoreApNbawivGVbwO0FWz1ISu3/view", "12.5")
  + '    </ul>\n  </div>\n</section>\n')

main = ('<main class="wrap">\n\n' + mapa + "\n" + programa + "\n" + "\n".join(old_tema(n) for n in (1, 2, 3))
        + "\n" + repaso + "\n" + coloquio + "\n" + mas + "\n" + clases + "\n</main>")
page = head + header + "\n" + main + tail
page = re.sub(r"<!--AUTOEVAL-->.*?<!--/AUTOEVAL-->\n*", "", page, flags=re.S)
out = U12 / "index.html"
out.write_text(page, encoding="utf8")

# ---------- fuentes con {{STRIP}} expandido ----------
tmp = Path(tempfile.mkdtemp())
for f in (U12 / "fuentes" / "u12").iterdir():
    s = f.read_text(encoding="utf8")
    def strip(m):
        a, b = map(int, m.group(1).split("-"))
        return "".join('<button type="button" class="sl" data-n="%d" aria-label="Filmina %d"><img src="media/filminas/f%03d.webp" alt="Filmina %d de Pérez Lucero y Lazarte" loading="lazy"><span>%d</span></button>' % (n, n, n, n, n)
                       for n in range(a, b + 1) if (U12 / "media" / "filminas" / ("f%03d.webp" % n)).exists())
    (tmp / f.name).write_text(re.sub(r"\{\{STRIP:(\d+-\d+)\}\}", strip, s), encoding="utf8")

E = G / "esqueleto"
run = lambda *a: subprocess.run([sys.executable, *map(str, a)], check=True, cwd=E)
run(E / "build_unit.py", out, tmp)
o = out.read_text(encoding="utf8")
o = o.replace("y las páginas de la guía de Rocchietti con las resoluciones a mano de Calvo.", "(las respuestas que no son de la cátedra son nuestras).")
out.write_text(o, encoding="utf8")
run(E / "add_filminas.py", out, U12 / "fuentes" / "filminas.py")
if (U12 / "fuentes" / "autoeval.py").exists():
    run(E / "add_autoeval.py", out, U12 / "fuentes" / "autoeval.py")
shutil.rmtree(tmp)
print("ok:", out)
