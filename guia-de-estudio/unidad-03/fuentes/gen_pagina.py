#!/usr/bin/env python3
"""Arma la página inicial de la Unidad III (sin los temas armados) a partir del "cascarón" de la guía U1-2,
y después corre el armado del esqueleto. Uso, desde la raíz del repo:

    python3 guia-de-estudio/unidad-03/fuentes/gen_pagina.py

1. Toma de unidad-01-02/index.html el <head>, los estilos y los scripts (visor de filminas, checks, imprimir).
2. Escribe el contenido propio de la U-III (qué se toma, programa, repaso, coloquio, clases) y un tema-N
   "viejo" por tema con el laboratorio y la lista de ejercicios que van a "Todos los prácticos".
3. Expande {{STRIP:a-b}} en una copia de fuentes/u3 y corre build_unit.py, add_filminas.py y add_autoeval.py.
"""
import re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
G = ROOT / "guia-de-estudio"
U3 = G / "unidad-03"
SRC12 = (G / "unidad-01-02" / "index.html").read_text(encoding="utf8")
GH = "https://github.com/IgnacioQuintana57/fisica-2/blob/main/"
CUAD = GH + "01-guias-problemas/cuadernillo-problemas-2025-catedra.pdf"
ROC = GH + "01-guias-problemas/guia-rocchietti.pdf"
CALVO = GH + "02-solucionarios/resoluciones-calvo-2022/guias-07-12-dielectricos-capacitores.pdf"
A = 'target="_blank" rel="noopener"'

# ---------- cascarón ----------
head = SRC12[:SRC12.index('<header class="top">')]
tail = SRC12[SRC12.index("</main>") + len("</main>"):]
tail = tail.replace('"fisica2-u1-2-visto"', '"fisica2-u3-visto"')
tail = re.sub(r"<footer>.*?</footer>", (
    '<footer>\n  <div class="wrap">Guía armada con el material del repo <a href="https://github.com/IgnacioQuintana57/fisica-2" %s>fisica-2</a>. '
    'Filminas de Pérez Lucero y Lazarte; resoluciones a mano de Agustín Calvo (2022). Página anterior: '
    '<a href="../unidad-01-02/index.html">Unidades I y II</a>. Próxima: Unidad IV (corriente eléctrica).</div>\n</footer>') % A, tail, count=1, flags=re.S)
head = head.replace("<title>Física II · Unidades I–II</title>", "<title>Física II · Unidad III</title>")

header = '''<header class="top">
  <div class="wrap">
    <div class="eyebrow">Física II · Libre · Unidad III</div>
    <h1>Unidad III: <span class="q">conductores, capacitores</span> y dieléctricos</h1>
    <p class="lead">Teoría primero, con las filminas en grande y el minuto de la clase de Lazarte donde se explica cada cosa; después tres ejercicios resueltos por tema y al final todos los prácticos. El orden de los temas sigue la clase: conductores, capacitores, energía y recién ahí dieléctricos, que usa todo lo anterior.</p>
  </div>
</header>

<nav class="tabs" aria-label="Secciones">
  <div class="wrap">
    <a href="#mapa">Qué se toma</a>
    <a href="#programa">Programa</a>
    <a href="#tema-1">1 · Conductores</a>
    <a href="#tema-2">2 · Capacitores</a>
    <a href="#tema-3">3 · Energía</a>
    <a href="#tema-4">4 · Dieléctricos</a>
    <a href="#repaso">Repaso</a>
    <a href="#clases">Clases grabadas</a>
    <span id="avance" aria-live="polite"></span>
  </div>
</nav>
'''

mapa = '''<section class="block" id="mapa">
  <div class="sec-head"><h2>Qué se toma de esta unidad</h2></div>
  <div class="overview">
    <div class="sheet">
      <h3>🎓 Coloquio</h3>
      <div class="chips" style="margin-bottom:8px">
        <span class="chip hot"><b>3.2</b> Dieléctricos · 9/42</span>
        <span class="chip hot"><b>3.4</b> Energía · 5/42</span>
        <span class="chip"><b>3.1</b> Conductores · 1/42</span>
      </div>
      <p class="src">Veces que salió en 42 coloquios (salidores 22-23). Dieléctricos es de los temas más tomados de todo el Bloque 1.</p>
    </div>
    <div class="sheet">
      <h3>📐 Práctico</h3>
      <ul>
        <li><b>P2 del final:</b> capacitor plano, se calcula \\(C_0\\) y \\(Q_0\\), se desconecta (o no) y se mete un dieléctrico.</li>
        <li>Redes de capacitores en serie y paralelo; reconexiones.</li>
        <li>Energía antes y después de cambiar algo.</li>
      </ul>
    </div>
    <div class="sheet">
      <h3>🔬 Laboratorio</h3>
      <ul>
        <li><b>II</b> Electrostática: la parte de la jaula de Faraday es de esta unidad (ficha completa en la guía de las Unidades I y II).</li>
        <li><b>Lab 2</b> Capacitores (virtual): <a href="../laboratorio/index.html#lab-2">ficha</a>. El circuito RC (Lab 7) es de la Unidad V.</li>
      </ul>
    </div>
  </div>
</section>
'''

def pitem(href, pc, pt, pf):
    cls = "pf hot" if pf.startswith(("9", "5")) else ("pf none" if pf == "no salió" else "pf")
    return '    <a class="pitem" href="#%s"><span class="pc">%s</span><span class="pt">%s</span><span class="%s">%s</span></a>\n' % (href, pc, pt, cls, pf)

programa = ('<section class="block" id="programa">\n'
  '  <div class="sec-head"><h2>Programa de esta unidad</h2><span class="tag">texto oficial · tocá un punto para ir a su teoría</span></div>\n'
  '  <div class="sheet prog">\n'
  + pitem("t-conductores", "3.1", "Conductores en campos eléctricos. Inducción electrostática. El generador electrostático.", "1/42")
  + pitem("t-dielectricos", "3.2", "Dieléctricos. Coeficiente dieléctrico. Teoría molecular. Campo de ruptura. Polarización. Susceptibilidad. Desplazamiento. Relación entre los tres vectores eléctricos (E, P y D). Integral de Gauss para desplazamiento.", "9/42")
  + pitem("t-capacidad", "3.3", "Capacidad y capacitores. Cálculo de capacitores planos, esféricos y cilíndricos. Conexión de capacitores.", "no salió")
  + pitem("t-energia-cap", "3.4", "Energía almacenada en un capacitor. Densidad de energía. Fuerzas de interacción en el interior de un capacitor plano.", "5/42")
  + '  </div>\n  <p class="note">Texto del programa vigente (el de los modelos de coloquio 2025). En la guía el 3.2 va al final (Tema 4) porque usa capacidad y energía; el link te lleva igual.</p>\n</section>\n')

# ---------- ejercicios que van a "Todos los prácticos" ----------
def cuad(n, nota):
    k = n.replace(".", "-")
    return ('<div class="sheet problem mini">\n    <h3>Cuadernillo %s</h3>\n'
            '    <a class="pg" href="media/cuadernillo/c%s.webp" %s><img src="media/cuadernillo/c%s.webp" alt="Ejercicio %s del cuadernillo 2025" loading="lazy"></a>\n'
            '    <p class="res-note">%s</p>\n  </div>') % (n, k, A, k, n, nota)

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

SUB_C = '<div class="subpart">Más ejercicios · <a href="%s" %s>cuadernillo 2025 de la cátedra</a> (sin respuestas)</div>' % (CUAD, A)
SUB_R = '<div class="subpart">Guía de Rocchietti con resoluciones</div>'
SIN = "Sin resolución en el material."
TODOS = {
    1: [SUB_C, cuad("3.2.13", SIN + " Usá que la esfera chica a tierra queda a potencial cero: el potencial en su centro, sumando el de la esfera grande y el de su propia carga, tiene que dar 0."),
        SUB_R, roc("Sección 8 · Conductores en campos eléctricos. Inducción", ["r18R"], ["c01"], "El 8.1 es el 3.2.1 del cuadernillo.")],
    2: [SUB_C, cuad("3.2.4", "Es el 11.10 de Rocchietti: Calvo lo resuelve en la foto c08. Da \\(C = 22{,}1\\) pF y \\(Q = 26{,}6\\) nC; con esteatita (Calvo usa \\(K = 6\\)) \\(C' = 133\\) pF y \\(V' = 200\\) V."),
        cuad("3.2.8", SIN + " Equilibrio: \\(qE = mg\\) con \\(E = V/d\\)."),
        cuad("3.2.10", SIN + " Con S₁ cerrado y S₂ abierto hay dos ramas en paralelo (C₁–C₂ en serie y C₃–C₄ en serie); al cerrar S₂ quedan (C₁∥C₃) en serie con (C₂∥C₄)."),
        cuad("3.2.15", SIN + " Desconectado: \\(Q\\) fija. Ver la tabla del Tema 3, punto 5."),
        SUB_R, roc("Sección 11 · Capacidad y condensadores", ["r20L", "r20R", "r21L", "r21R", "r22L"], ["c05", "c06", "c07", "c08", "c13"], "El 11.10 es el 3.2.4 del cuadernillo."),
        roc("Sección 12 · Conexión de capacitores", ["r22L", "r22R", "r23L"], ["c08", "c09", "c10", "c12", "c13"], "El 12.2 es el 3.2.5 del cuadernillo y el 12.7 es el 3.2.6 (con 12 V en vez de 10 V).")],
    3: [SUB_C, cuad("3.2.9", SIN + " Ver el Tema 3, punto 4 (fuerza entre placas por trabajos virtuales)."),
        cuad("3.2.11", SIN + " Es la demostración del Tema 3, punto 5: la carga se conserva y la energía final es menor."),
        cuad("3.2.17", SIN + " Desconectado y \\(d\\) al doble: la energía se duplica (tabla del Tema 3)."),
        cuad("3.3.3", "Opcional, sin resolución. Igualá \\(Q^2/(8\\pi\\varepsilon_0R) = mc^2\\) (energía de una esfera cargada)."),
        SUB_R, roc("Sección 12 · Energía y densidad de energía", ["r23L", "r23R"], ["c11", "c14"], "El 12.11 está resuelto paso a paso arriba.")],
    4: [SUB_C, cuad("3.2.14", SIN + " Compará \\(C = K\\varepsilon_0A/d\\) en los dos casos."),
        cuad("3.2.16", SIN + " Desconectado: \\(Q\\) fija y \\(V\\div K\\)."),
        cuad("3.3.1", "Opcional, sin resolución. Es el punto 5 de la segunda hoja de teoría del Tema 4 (componente normal de D y tangencial de E)."),
        cuad("3.3.2", "Opcional, sin resolución. Partí de \\(u = \\tfrac12\\varepsilon_0E^2\\) en el capacitor y cambiá \\(\\varepsilon_0\\) por \\(\\varepsilon\\): queda \\(u = \\tfrac12\\varepsilon E^2 = \\tfrac12\\vec E\\cdot\\vec D\\)."),
        SUB_R, roc("Secciones 9 y 10 · Dieléctricos, polarización y Gauss para D", ["r19L", "r19R", "r20L"], ["c01", "c02", "c03", "c04", "c05"], "El 9.3 es el 3.2.2 del cuadernillo y el 10.2 es el 3.2.3 (la resolución de Calvo del 10.2 tiene un error, ver el Tema 4).")],
}

LAB = {
    1: '''<div class="part" data-part="lab">
    <div class="part-h">③ Laboratorio</div>
  <div class="sheet">
    <h3>Lab II · Electrostática: jaula de Faraday y electróforo</h3>
    <p>La parte del Lab II que es de esta unidad es la de <b>conductores</b>:</p>
    <ul>
      <li><b>Jaula de Faraday.</b> Un electroscopio dentro de una lata o malla metálica: al acercar un cuerpo cargado, las hojitas no se mueven. Las cargas se inducen en la superficie exterior de la jaula y adentro el campo es cero. Es el punto 4 de la teoría.</li>
      <li><b>Electróforo de Volta.</b> La placa metálica se carga por <b>inducción</b> apoyándola sobre el disco frotado, tocándola con el dedo (tierra) y levantándola: es el punto 1, paso por paso.</li>
      <li><b>Electroscopio.</b> Se abre al acercar un cuerpo cargado sin tocarlo: la carga se separa por inducción dentro del metal.</li>
    </ul>
    <p class="note">La ficha completa del Lab II (objetivo, materiales, procedimiento y qué escribir) está en la <a href="../unidad-01-02/index.html#tema-1">guía de las Unidades I y II, Tema 1</a>.</p>
  </div>
  </div>''',
    2: '''<div class="part" data-part="lab">
    <div class="part-h">③ Laboratorio</div>
  <div class="sheet"><p class="note" style="margin:0">En la guía de laboratorios 2025 está el <b>Laboratorio virtual N° 2 · Capacitores</b> (simulador PhET): capacitor plano, qué pasa al variar el área y la separación conectado y desconectado, y conexión en serie y en paralelo. Ficha en las <a href="../laboratorio/index.html#lab-2">fichas de laboratorio</a>. El capacitor también aparece en el Lab 7 · Circuito RC (Unidad V).</p></div>
  </div>''',
    3: '''<div class="part" data-part="lab">
    <div class="part-h">③ Laboratorio</div>
  <div class="sheet"><p class="note" style="margin:0">Sin laboratorio propio. En el Lab VII (Unidad V) se ve que la energía \\(\\tfrac12CV^2\\) que guarda el capacitor se disipa en la resistencia al descargarlo.</p></div>
  </div>''',
    4: '''<div class="part" data-part="lab">
    <div class="part-h">③ Laboratorio</div>
  <div class="sheet"><p class="note" style="margin:0">El dieléctrico se ve en el <b>Laboratorio virtual N° 2 · Capacitores</b>: con la fuente conectada y desconectada, \\(K = E_0/E\\) desde los campos del simulador y el cociente de energías. Ver la <a href="../laboratorio/index.html#lab-2">ficha del Lab 2</a>.</p></div>
  </div>''',
}

def old_tema(n):
    return ('<section class="block tema" id="tema-%d">\n  <div class="part" data-part="practico">\n%s\n  </div>\n%s\n</section>\n'
            % (n, "\n".join(TODOS[n]), LAB[n]))

repaso = '''<section class="block" id="repaso">
  <div class="sec-head"><h2>Repaso final de la Unidad III</h2><span class="tag">después de los 4 temas</span></div>
  <p class="lead">Cuando terminaste los cuatro temas: hacé la autoevaluación, desarrollá en voz alta los puntos de coloquio (dieléctricos primero) y, si te sobra tiempo, seguí con los problemas de abajo.</p>
</section>

<section class="block" id="vf"></section>
'''

coloquio = '''<section class="block" id="coloquio">
  <div class="sec-head"><h2>Coloquio · cómo desarrollar el tema</h2><span class="tag">Bloque 1</span></div>

  <div class="sheet">
    <h3>3.2 · Dieléctricos. Los tres vectores. Gauss para D <span class="chip hot" style="margin-left:6px"><b>9</b>/42</span></h3>
    <ol class="outline">
      <li>Qué es un dieléctrico y sus tres funciones en un capacitor. Definí \\(K = C/C_0\\) (aclarando que no es la \\(k\\) de Coulomb) y dá dos o tres valores de tabla.</li>
      <li>Experimento con el capacitor cargado y desconectado: \\(Q\\) fija, \\(V = V_0/K\\), \\(E = E_0/K\\), \\(C = KC_0\\).</li>
      <li>Teoría molecular: moléculas polares (se orientan) y no polares (dipolo inducido). Cargas ligadas en las caras. Dibujo del capacitor con \\(\\sigma\\) y \\(-\\sigma_i\\).</li>
      <li>Deducí \\(\\sigma_i = \\sigma(1 - 1/K)\\) y la permitividad absoluta \\(\\varepsilon = K\\varepsilon_0\\), con \\(E = \\sigma/\\varepsilon\\).</li>
      <li>Vector polarización: \\(\\vec P = \\sum\\vec p/\\text{Vol}\\), módulo \\(\\sigma_i\\), sentido de \\(\\vec E\\). Flujo de \\(\\vec P\\) = \\(-q_i\\).</li>
      <li>Gauss generalizada paso a paso hasta \\(\\vec D = \\varepsilon_0\\vec E + \\vec P\\) y \\(\\oint\\vec D\\cdot d\\vec S = q_{\\text{libre}}\\).</li>
      <li>Relaciones: \\(\\vec P = \\varepsilon_0(K-1)\\vec E = \\chi\\vec E\\), \\(\\vec D = \\varepsilon\\vec E\\). Susceptibilidad relativa y absoluta. La tablita \\(D = \\sigma\\), \\(P = \\sigma_i\\), \\(\\varepsilon_0E = \\sigma - \\sigma_i\\).</li>
      <li>Cerrá con el campo de ruptura (rigidez dieléctrica; aire \\(3\\times10^6\\) V/m) y la comparación desconectado/conectado con la energía.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-dielectricos">dieléctricos</a> y <a href="#t-polarizacion">polarización y los tres vectores</a> (Tema 4). Clase 03b completa.</p>
  </div>

  <div class="sheet">
    <h3>3.4 · Energía en un capacitor. Densidad de energía. Fuerza entre placas <span class="chip hot" style="margin-left:6px"><b>5</b>/42</span></h3>
    <ol class="outline">
      <li>Idea: cargar cuesta trabajo porque la tensión crece mientras cargás.</li>
      <li>Deducción: \\(dW = (q/C)\\,dq\\) → \\(U = Q^2/2C = \\tfrac12CV^2 = \\tfrac12QV\\). El gráfico \\(v(q)\\) y el área del triángulo. Analogía con el resorte.</li>
      <li>Densidad de energía en el capacitor plano: \\(u = U/(Ad) = \\tfrac12\\varepsilon_0E^2\\); vale para cualquier campo; con dieléctrico \\(\\tfrac12\\varepsilon E^2\\).</li>
      <li>Ejemplo del capacitor esférico calculado de las dos formas (con \\(C\\) y integrando \\(u\\)).</li>
      <li>Fuerza entre placas: \\(F = Q^2/(2\\varepsilon_0A)\\), por trabajos virtuales a carga constante y explicando por qué no es \\(QE\\).</li>
      <li>Cerrá con la tabla de qué pasa con \\(U\\) al separar las placas o meter un dieléctrico, conectado y desconectado.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-energia-cap">Tema 3</a>. Clase 03a desde 24:25.</p>
  </div>

  <div class="sheet">
    <h3>3.1 · Conductores en campos eléctricos. Inducción. Generador electrostático <span class="chip" style="margin-left:6px"><b>1</b>/42</span></h3>
    <ol class="outline">
      <li>Conductor en equilibrio: \\(E = 0\\) adentro, carga en la superficie, \\(E\\) perpendicular afuera, equipotencial (con Gauss).</li>
      <li>Inducción electrostática: el campo externo separa cargas hasta anular el campo interno. Conductor hueco con carga adentro: \\(-q\\) en la pared interior, \\(Q + q\\) afuera.</li>
      <li>Experimento de Faraday (balde y esfera) y su versión moderna: prueba de Gauss y de Coulomb.</li>
      <li>Van de Graaff: cómo funciona y su límite, \\(V_{\\max} = E_rR\\).</li>
      <li>Jaula de Faraday: blindaje electrostático y aplicaciones.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-conductores">Tema 1</a>. Clase 03a hasta 07:27.</p>
  </div>

  <div class="sheet">
    <h3>3.3 · Capacidad y capacitores <span class="chip" style="margin-left:6px">no salió</span></h3>
    <ol class="outline">
      <li>Definición \\(C = Q/V\\), farad, y que depende solo de la geometría y el material.</li>
      <li>Las tres deducciones con el mismo método (Gauss → integral → cociente): plano, esférico y cilíndrico, con sus controles de caso límite.</li>
      <li>Serie y paralelo con la explicación física (misma carga / misma tensión) y la red mixta de la filmina.</li>
    </ol>
    <p class="src">Teoría: <a href="#t-capacidad">Tema 2</a>. Clase 03a de 07:27 a 24:25.</p>
  </div>
</section>
'''

mas = '''<section class="block" id="mas-practica">
  <div class="sec-head"><h2>Más práctica</h2></div>
  <div class="sheet">
    <h3 class="nocheck">Para seguir practicando</h3>
    <ul>
      <li>El intensivo de Lazarte <b>no tiene práctico de la Unidad III</b>: los ejercicios salen del <a href="%s" %s>cuadernillo 2025</a> y de la <a href="%s" %s>guía de Rocchietti</a> (secciones 8 a 12), todos al final de esta página.</li>
      <li><a href="%s" %s>Solucionario escaneado (Fourier)</a>: problemas de finales y parciales de capacitores con dieléctricos y en serie/paralelo, con la respuesta. Están más o menos entre las páginas 20 y 31.</li>
      <li>Resoluciones de Calvo, <a href="%s" %s>guías 8 a 12</a> (14 fotos).</li>
    </ul>
  </div>
</section>
''' % (CUAD, A, ROC, A, GH + "02-solucionarios/solucionario-fisica-2-escaneado.pdf", A, CALVO, A)

def vli(k, t, url, src):
    return '      <li data-k="%s" data-t="%s"><a href="%s" %s>%s</a> <span class="src">· %s</span></li>\n' % (k, t, url, A, t, src)

def vmom(k, t, vid, src, moms, tr):
    base = "https://drive.google.com/file/d/%s/view" % vid
    m = "".join('<a href="%s?t=%d" %s>%s %s</a> ' % (base, int(mm) * 60 + int(ss), A, mm + ":" + ss, txt) for (mm, ss, txt) in moms)
    return ('      <li data-k="%s" data-t="%s"><a href="%s" %s>%s</a> <span class="src">· %s</span><div class="moms">%s<a class="tr" href="%s07-clases-grabadas/transcripciones/%s" %s>transcripción</a></div></li>\n'
            % (k, t, base, A, t, src, m, GH, tr, A))

clases = ('<section class="block" id="clases">\n'
  '  <div class="sec-head"><h2>Clases grabadas de esta unidad</h2><span class="tag">para ver o repasar</span></div>\n'
  '  <p class="lead">Todo lo que hay grabado de la Unidad III, de más a menos útil. Tildá cada clase cuando la veas. Si un link de Drive no abre, probalo con la cuenta <code>@mi.unc.edu.ar</code>. Lista completa en <a href="%s07-clases-grabadas/INDICE-VIDEOS.md" %s>el índice de videos</a>.</p>\n\n' % (GH, A)
  + '  <div class="sheet">\n    <h3 class="nocheck">Teórico · Gustavo Lazarte <span class="chip hot" style="margin-left:6px">recomendado</span></h3>\n'
  '    <p class="src">Cortas (24 y 32 min) y con transcripción. Los minutos llevan directo al tema.</p>\n    <ul class="vlist">\n'
  + vmom("laz-03a", "03a · Inducción electrostática y capacitores", "1CbCwDDn2mVaEzuhbFw9bVSi3kT32T1gl", "puntos 3.1 · 3.3 · 3.4",
         [("00", "02", "Faraday"), ("05", "17", "Van de Graaff"), ("06", "26", "Jaula de Faraday"), ("07", "27", "Capacitor"), ("14", "52", "Serie y paralelo"), ("24", "25", "Energía"), ("28", "47", "Densidad de energía")], "03a_InduccionElectrostatica.md")
  + vmom("laz-03b", "03b · Dieléctricos", "1DvLX5-A9JQN85i0ZlIREPWduJIrL2pKS", "punto 3.2",
         [("00", "01", "K y para qué sirve"), ("03", "09", "Capacitor desconectado"), ("06", "19", "Carga inducida"), ("10", "37", "Conectado y rigidez"), ("12", "48", "Modelo molecular"), ("17", "03", "Gauss generalizada y D")], "03b_Dielectricos.md")
  + '    </ul>\n  </div>\n\n'
  '  <div class="sheet">\n    <h3 class="nocheck">Teórico · Rubén Rocchietti</h3>\n    <p class="src">Más largas y más detalladas. Buenas para la demostración que no te salga.</p>\n    <ul class="vlist">\n'
  + vli("roc-3-1", "III · Capacidad. Dieléctricos. Energía (1)", "https://drive.google.com/file/d/1LVrK2xqAM81_yWs8VY791c7HPAQZuBld/view", "3.2 · 3.3")
  + vli("roc-3-2", "III · Capacidad. Dieléctricos. Energía (2)", "https://drive.google.com/file/d/1fq1cSRCeAqEcB9g7jg9FPiSZz5llXLNP/view", "3.3 · 3.4")
  + '    </ul>\n  </div>\n\n'
  '  <div class="sheet">\n    <h3 class="nocheck">Práctico · clases grabadas (lista de Celeste)</h3>\n    <p class="src">Resolución de ejercicios de la guía.</p>\n    <ul class="vlist">\n'
  + vli("pra-5", "5 · Capacitor", "https://drive.google.com/file/d/1IaF-639N5GulaO8FyhdxNOHNKi_yVXhL/view", "3.3 · 3.4")
  + vli("pra-6", "6 · Dieléctricos", "https://drive.google.com/file/d/1TintlCVTKtHs3WpuEYwRBA_0wnaho3yW/view", "3.2")
  + '    </ul>\n  </div>\n\n'
  '  <div class="sheet">\n    <h3 class="nocheck">Teórico · Moyano (2º cuatrimestre 2021)</h3>\n    <ul class="vlist">\n'
  + vli("moy-3", "III · Capacitores", "https://drive.google.com/file/d/1ey9PdNtmW_ZjLDOqqSy8c4LC5R_9vnRn/view", "3.3")
  + '    </ul>\n  </div>\n</section>\n')

main = ('<main class="wrap">\n\n' + mapa + "\n" + programa + "\n" + "\n".join(old_tema(n) for n in (1, 2, 3, 4))
        + "\n" + repaso + "\n" + coloquio + "\n" + mas + "\n" + clases + "\n</main>")
page = head + header + "\n" + main + tail
# sacar la autoevaluación de U1-2 que venía en el cascarón (la vuelve a poner add_autoeval)
page = re.sub(r"<!--AUTOEVAL-->.*?<!--/AUTOEVAL-->\n*", "", page, flags=re.S)
out = U3 / "index.html"
out.write_text(page, encoding="utf8")

# ---------- fuentes con {{STRIP}} expandido ----------
tmp = Path(tempfile.mkdtemp())
for f in (U3 / "fuentes" / "u3").iterdir():
    s = f.read_text(encoding="utf8")
    def strip(m):
        a, b = map(int, m.group(1).split("-"))
        return "".join('<button type="button" class="sl" data-n="%d" aria-label="Filmina %d"><img src="media/filminas/f%03d.webp" alt="Filmina %d de Pérez Lucero y Lazarte" loading="lazy"><span>%d</span></button>' % (n, n, n, n, n)
                       for n in range(a, b + 1) if (U3 / "media" / "filminas" / ("f%03d.webp" % n)).exists())
    (tmp / f.name).write_text(re.sub(r"\{\{STRIP:(\d+-\d+)\}\}", strip, s), encoding="utf8")

E = G / "esqueleto"
run = lambda *a: subprocess.run([sys.executable, *map(str, a)], check=True, cwd=E)
run(E / "build_unit.py", out, tmp)
run(E / "add_filminas.py", out, U3 / "fuentes" / "filminas.py")
if (U3 / "fuentes" / "autoeval.py").exists():
    run(E / "add_autoeval.py", out, U3 / "fuentes" / "autoeval.py")
shutil.rmtree(tmp)
print("ok:", out)
