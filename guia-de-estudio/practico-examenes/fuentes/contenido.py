# -*- coding: utf-8 -*-
"""Contenido de la guía práctica de exámenes: recetas por tipo de problema y todos los problemas
de parciales y finales del repo con su resolución. Las cuentas están verificadas con Python
(ver calculos.py en esta carpeta)."""

GH = "https://github.com/IgnacioQuintana57/fisica-2/blob/main/"
F = {
    "p1-2025": (GH + "03-parciales/practicos/lazarte-maglione-2025/1er-parcial-practico.jpg", "1er parcial práctico 2025 (Lazarte-Maglione)"),
    "p2-2025": (GH + "03-parciales/practicos/lazarte-maglione-2025/2do-parcial-practico.jpg", "2º parcial práctico 2025 (Lazarte-Maglione)"),
    "res-2025": (GH + "03-parciales/practicos/lazarte-maglione-2025/resolucion-2do-parcial-practico.pdf", "resolución del 2º parcial 2025"),
    "r23": (GH + "03-parciales/practicos/2023-2c-1er-parcial-practico-reparcializado.pdf", "1er parcial práctico 2023 (reparcializado)"),
    "p26": (GH + "03-parciales/practicos/2026-05-2do-parcial-practico.pdf", "2º parcial práctico mayo 2026 (Bovina)"),
    "libre": (GH + "03-parciales/finales/2020-final-libre.jpg", "Final libre 2020 (versión 2)"),
    "regular": (GH + "03-parciales/finales/2020-final-regular.jpg", "Final regular 2020 (versión 2)"),
    "v1": (GH + "03-parciales/practicos/2020-pablo/06.jpg", "Final 2020 (versión 1)"),
    "s09": (GH + "03-parciales/finales/2020-09-final-problemas.pdf", "Final de septiembre 2020 (4 versiones)"),
    "f22": (GH + "03-parciales/practicos/fotos-parciales-practicos-celeste.pdf", "Final 24/11/2022, 1er turno (fotos de Celeste, pág. 10)"),
    "cel": (GH + "03-parciales/practicos/fotos-parciales-practicos-celeste.pdf", "variante del 2º parcial 2025 (fotos de Celeste, pág. 3)"),
}

def sym(*rows):
    """Desplegable '¿Qué es cada letra?'"""
    return ('<details class="symbols"><summary>¿Qué es cada letra?</summary><div class="inner"><ul>'
            + "".join("<li>%s</li>" % r for r in rows) + "</ul></div></details>")

def fml(tex, *rows):
    return '<div class="formula">%s</div>%s' % (tex, sym(*rows))

# ---------------------------------------------------------------------------------------------
# Cada tipo: id, título, cuántas veces salió, receta (HTML) y la lista de problemas.
# Cada problema: id, examen (clave de F), num (texto), titulo, img (lista de media/ex/*.webp),
#   hint, pasos (lista de HTML), resp (HTML), extra (nota opcional), guia (link a resolución larga)
# ---------------------------------------------------------------------------------------------
TIPOS = []

TIPOS.append(dict(id="p1", tit="P1 · Cargas puntuales: campo, fuerza, potencial y energía",
 corto="P1 Cargas puntuales", veces="8 veces: está en casi todos los 1º parciales y finales",
 receta=r'''
<p class="lead2">Siempre lo mismo: dibujar las cargas en los ejes, armar el vector que va <b>desde la carga hasta el punto</b>, y sumar componente a componente.</p>
<ol class="steps">
<li><b>Vector distancia.</b> \(\vec r = P - Q_i\) (punto menos posición de la carga). Su módulo \(r\).</li>
<li><b>Campo de cada carga</b> como vector: \(\vec E_i = k\,Q_i\,\vec r/r^3\). El signo de \(Q\) va adentro: si es negativa, el campo apunta hacia la carga.</li>
<li><b>Superposición:</b> sumar \(\hat\imath\), \(\hat\jmath\), \(\hat k\) por separado. Módulo con Pitágoras y, si piden el dibujo, el ángulo con \(\tan\theta = E_y/E_x\) (mirar el cuadrante).</li>
<li><b>Potencial</b> (escalar, sin vectores): \(V = \sum kQ_i/r_i\), con signo.</li>
<li><b>Fuerza</b> de 1 sobre 2: el vector va de 1 a 2. <b>Energía mutua</b> \(U = kQ_1Q_2/r\).</li>
</ol>
''' + fml(r"\[\vec E = k\,\frac{Q}{r^3}\,\vec r \qquad V = k\,\frac{Q}{r} \qquad \vec F_{12} = k\,\frac{Q_1Q_2}{r^3}\,\vec r_{12} \qquad U = k\,\frac{Q_1Q_2}{r}\]",
  r"\(k = 1/4\pi\varepsilon_0 = 8{,}99\times10^9\) N·m²/C²", r"\(Q\): carga que crea el campo [C], con su signo",
  r"\(\vec r\): vector desde la carga hasta el punto [m]; \(r\) su módulo", r"\(\vec r_{12}\): vector desde \(Q_1\) hasta \(Q_2\)",
  r"\(V\): potencial [V]; \(U\): energía potencial del par [J]") + r'''
<p class="trap">Error típico: usar \(kQ/r^2\) y después "ponerle la dirección a ojo". Con \(\vec r/r^3\) la dirección y el signo salen solos.</p>''',
 probs=[
  dict(id="p1-libre", ex="libre", num="V2 T2 P2", tit="Final libre 2020 · Q₁ = +50 µC y Q₂ = −30 µC, campo en P(3, 2, 0)",
   img=["libre-p2"], guia=("../unidad-01-02/index.html", "Unidades I–II"),
   hint=r"P está justo arriba de \(Q_1\) y justo a la derecha de \(Q_2\): cada campo sale sobre un solo eje.",
   pasos=[r"<b>Desde Q₁:</b> \(\vec r_1 = (3,2,0) - (3,0,0) = (0,2,0)\), \(r_1 = 2\) m. \(\vec E_1 = \dfrac{8{,}99\times10^9\cdot50\times10^{-6}}{2^2}\,\hat\jmath = 1{,}124\times10^5\,\hat\jmath\) N/C (hacia arriba: \(Q_1\) es positiva).",
          r"<b>Desde Q₂:</b> \(\vec r_2 = (3,2,0)-(0,2,0) = (3,0,0)\), \(r_2 = 3\) m. \(\vec E_2 = \dfrac{8{,}99\times10^9\cdot(-30\times10^{-6})}{3^2}\,\hat\imath = -2{,}996\times10^4\,\hat\imath\) N/C (apunta hacia \(Q_2\), que es negativa).",
          r"<b>Suma:</b> \(\vec E_P = (-3{,}0\times10^4\,\hat\imath + 1{,}12\times10^5\,\hat\jmath)\) N/C.",
          r"<b>Módulo y dibujo:</b> \(|\vec E_P| = \sqrt{(3{,}0\times10^4)^2 + (1{,}12\times10^5)^2} = 1{,}16\times10^5\) N/C. Apunta arriba y un poco a la izquierda (2º cuadrante), a 105° del eje +x."],
   resp=r"\(\vec E_P = (-3{,}0\times10^4\,\hat\imath + 1{,}12\times10^5\,\hat\jmath)\) N/C · \(|\vec E_P| \approx 1{,}16\times10^5\) N/C"),
  dict(id="p1-regular", ex="regular", num="V2 T1 P2", tit="Final regular 2020 · Q₁ = +20 µC y Q₂ = +30 µC, campo en P(2, 3, 0)",
   img=["regular-p2"], hint="Igual que el del libre: P está arriba de Q₁ y a la derecha de Q₂.",
   pasos=[r"<b>Desde Q₁</b> en (2, 0, 0): \(\vec r_1 = (0,3,0)\), \(r_1 = 3\) m. \(\vec E_1 = \dfrac{k\cdot20\times10^{-6}}{9}\,\hat\jmath = 2{,}00\times10^4\,\hat\jmath\) N/C.",
          r"<b>Desde Q₂</b> en (0, 3, 0): \(\vec r_2 = (2,0,0)\), \(r_2 = 2\) m. \(\vec E_2 = \dfrac{k\cdot30\times10^{-6}}{4}\,\hat\imath = 6{,}74\times10^4\,\hat\imath\) N/C.",
          r"<b>Suma y módulo:</b> \(\vec E_P = (6{,}74\times10^4\,\hat\imath + 2{,}00\times10^4\,\hat\jmath)\) N/C; \(|\vec E_P| = 7{,}03\times10^4\) N/C, a 16,5° sobre el eje +x (las dos positivas: el campo se aleja de las dos)."],
   resp=r"\(\vec E_P = (6{,}74\,\hat\imath + 2{,}00\,\hat\jmath)\times10^4\) N/C · \(|\vec E_P| \approx 7{,}03\times10^4\) N/C"),
  dict(id="p1-2025", ex="p1-2025", num="Problema 1", tit="1er parcial 2025 · campo en el origen y potencial en P(3, 0, 0)",
   img=["p1-2025-1"], guia=("../unidad-01-02/index.html", "Unidades I–II"),
   hint=r"Para el campo en el origen, el vector va de cada carga al origen: \(\vec r = -\,\)posición de la carga.",
   pasos=[r"<b>Q₁ = +20 µC en (0, 3, 0):</b> \(\vec r_1 = (0,-3,0)\), \(r_1 = 3\). \(\vec E_1 = k\cdot20\times10^{-6}\,(0,-3,0)/27 = -2{,}00\times10^4\,\hat\jmath\) N/C.",
          r"<b>Q₂ = −40 µC en (0, 0, 2):</b> \(\vec r_2 = (0,0,-2)\), \(r_2 = 2\). \(\vec E_2 = k(-40\times10^{-6})(0,0,-2)/8 = +8{,}99\times10^4\,\hat k\) N/C (hacia Q₂).",
          r"<b>a)</b> \(\vec E_0 = (-2{,}0\times10^4\,\hat\jmath + 9{,}0\times10^4\,\hat k)\) N/C, \(|\vec E_0| = 9{,}2\times10^4\) N/C.",
          r"<b>b) Potencial en P(3, 0, 0):</b> \(r_1 = \sqrt{3^2+3^2} = 4{,}24\) m, \(r_2 = \sqrt{3^2+2^2} = 3{,}61\) m. \(V_P = k\left(\dfrac{20\times10^{-6}}{4{,}24} - \dfrac{40\times10^{-6}}{3{,}61}\right) = -5{,}73\times10^4\) V."],
   resp=r"\(\vec E_0 = (-2{,}0\times10^4\,\hat\jmath + 9{,}0\times10^4\,\hat k)\) N/C · \(|\vec E_0| \approx 9{,}2\times10^4\) N/C · \(V_P \approx -57{,}3\) kV"),
  dict(id="p1-2023", ex="r23", num="Problema 1", tit="1er parcial 2023 · fuerza que Q₁ = +20 µC ejerce sobre Q₂ = −40 µC",
   img=["r23-1"], hint=r"\(\vec F_{12}\) usa el vector que va <b>de Q₁ a Q₂</b>. Las cargas tienen la misma z: el vector queda en el plano.",
   pasos=[r"<b>Vector de 1 a 2:</b> \(\vec r_{12} = (3,2,2) - (0,0,2) = (3,2,0)\) m, \(r = \sqrt{13} = 3{,}61\) m, \(r^3 = 46{,}9\) m³.",
          r"<b>Fuerza:</b> \(\vec F_{12} = \dfrac{8{,}99\times10^9\cdot(20\times10^{-6})(-40\times10^{-6})}{46{,}9}\,(3,2,0) = -0{,}153\,(3,2,0)\) N.",
          r"<b>a)</b> \(\vec F_{12} = (-0{,}460\,\hat\imath - 0{,}307\,\hat\jmath)\) N: apunta de Q₂ hacia Q₁ (se atraen, signos opuestos ✓).",
          r"<b>b)</b> \(|\vec F_{12}| = kQ_1|Q_2|/r^2 = 0{,}553\) N."],
   resp=r"\(\vec F_{12} = (-0{,}46\,\hat\imath - 0{,}31\,\hat\jmath)\) N · \(|\vec F_{12}| \approx 0{,}55\) N"),
  dict(id="p1-2022", ex="f22", num="Problema 1", tit="Final 2022 · fuerza de Q₂ sobre Q₁ y energía mutua",
   img=["f22-1"], hint=r"La fuerza sobre Q₁ usa el vector de Q₂ a Q₁. La energía mutua es un escalar con signo.",
   pasos=[r"<b>Vector de Q₂ a Q₁:</b> \(\vec r_{21} = (0,0) - (3,3) = (-3,-3)\) m, \(r = \sqrt{18} = 4{,}24\) m, \(r^3 = 76{,}4\) m³.",
          r"<b>a)</b> \(\vec F_{21} = \dfrac{k(-20\times10^{-6})(30\times10^{-6})}{76{,}4}(-3,-3) = (0{,}212\,\hat\imath + 0{,}212\,\hat\jmath)\) N; \(|\vec F| = 0{,}30\) N, apunta hacia Q₂ (atracción).",
          r"<b>b)</b> \(U = \dfrac{kQ_1Q_2}{r} = \dfrac{8{,}99\times10^9(-20\times10^{-6})(30\times10^{-6})}{4{,}24} = -1{,}27\) J (negativa: el sistema está ligado).",
          r"<b>Ojo:</b> en la foto el alumno puso \(F = 1{,}27\) N y está tachado: es el valor de \(U\) en joules, no la fuerza."],
   resp=r"\(\vec F_{21} = (0{,}21\,\hat\imath + 0{,}21\,\hat\jmath)\) N, \(|F| \approx 0{,}30\) N · \(U \approx -1{,}27\) J"),
  dict(id="p1-v1", ex="v1", num="V1 T2 P2", tit="Final 2020 v1 · carga de −50 µC dentro de un campo uniforme de 10⁵ N/C",
   img=["v1-p2"], hint="El campo uniforme se suma como vector constante. Para el trabajo, sobre Q solo actúa el campo externo (su propio campo no la empuja).",
   pasos=[r"<b>Campo de Q en P(0, 2, 0):</b> \(\vec r = (0,2,0)\), \(\vec E_Q = \dfrac{k(-50\times10^{-6})}{4}\,\hat\jmath = -1{,}12\times10^5\,\hat\jmath\) N/C.",
          r"<b>c) Resultante:</b> \(\vec E_P = \vec E_0 + \vec E_Q = (1{,}0\times10^5\,\hat\imath - 1{,}12\times10^5\,\hat\jmath)\) N/C (abajo a la derecha).",
          r"<b>d)</b> \(|\vec E_P| = 1{,}50\times10^5\) N/C.",
          r"<b>e) Trabajo externo</b> para llevar Q de (0, 0, 0) a (2, 0, 0) sin acelerarla: \(W_{ext} = \Delta U = Q\,\Delta V\), con \(\Delta V = -E_0\,\Delta x = -10^5\cdot2 = -2\times10^5\) V. \(W_{ext} = (-50\times10^{-6})(-2\times10^5) = +10\) J.",
          r"<b>Control:</b> el campo empuja a la carga negativa hacia −x con \(F = 5\) N; para llevarla 2 m hacia +x hay que hacer \(5\cdot2 = 10\) J ✓."],
   resp=r"\(\vec E_P = (1{,}0\,\hat\imath - 1{,}12\,\hat\jmath)\times10^5\) N/C · \(|\vec E_P| \approx 1{,}5\times10^5\) N/C · \(W_{ext} = +10\) J"),
  dict(id="p1-esfera", ex="f22", num="Problema 2", tit="Final 2022 · esfera de 20 g colgada en un campo de 10 000 N/C",
   img=["f22-2"], hint="Tensión cero quiere decir que la fuerza eléctrica sostiene todo el peso.",
   pasos=[r"<b>a) Campo hacia abajo y T = 0:</b> la fuerza eléctrica tiene que apuntar hacia arriba, al revés que \(\vec E\): la carga es <b>negativa</b>. \(|q|E = mg \Rightarrow |q| = \dfrac{0{,}020\cdot9{,}8}{10^4} = 1{,}96\times10^{-5}\) C.",
          r"<b>b) Campo horizontal hacia la izquierda:</b> sobre la carga negativa la fuerza va hacia la derecha, \(F = |q|E = mg = 0{,}196\) N. Equilibrio: \(\tan\varphi = F/mg = 1 \Rightarrow \varphi = 45°\)."],
   resp=r"\(q = -1{,}96\times10^{-5}\) C · \(\varphi = 45°\)"),
 ]))

TIPOS.append(dict(id="p2", tit="P2 · Capacitor plano, dieléctrico y partícula entre placas",
 corto="P2 Capacitores", veces="5 veces: finales 2020 (v1 y v2) y 1er parcial 2025",
 receta=r'''
<p class="lead2">La pregunta clave: <b>¿la fuente sigue conectada?</b> Conectada → \(\Delta V\) fijo. Desconectada → \(Q\) fijo.</p>
''' + fml(r"\[C_0 = \frac{\varepsilon_0 S}{d} \qquad Q = C\,\Delta V \qquad C' = K\,C_0 \qquad U = \tfrac12 C\,\Delta V^2 = \frac{Q^2}{2C} \qquad q\,\Delta V = \tfrac12 m v^2\]",
  r"\(\varepsilon_0 = 8{,}85\times10^{-12}\) C²/N·m²", r"\(S\): área de cada placa [m²] (1 cm² = 10⁻⁴ m²); \(d\): separación [m]",
  r"\(C\): capacidad [F] (pF = 10⁻¹²); \(Q\): carga de cada placa [C]; \(\Delta V\): tensión entre placas [V]",
  r"\(K\) (o \(K_e\), \(\kappa\)): constante dieléctrica, sin unidad; \(U\): energía almacenada [J]",
  r"\(q, m, v\): carga, masa y rapidez de la partícula que se acelera entre las placas") + r'''
<table class="prio-tab"><tr><th>Se mete un dieléctrico…</th><th>C</th><th>Q</th><th>ΔV</th><th>U</th></tr>
<tr><td>con la fuente <b>conectada</b></td><td>×K</td><td>×K</td><td>igual</td><td>×K</td></tr>
<tr><td>con la fuente <b>desconectada</b></td><td>×K</td><td>igual</td><td>÷K</td><td>÷K</td></tr></table>''',
 probs=[
  dict(id="p2-libre", ex="libre", num="V2 T1 P3 (igual en el regular)", tit="Finales 2020 · capacitor de 20 cm² y 2 mm, se desconecta y se mete K = 3,5",
   img=["libre-p3"], guia=("../unidad-03/index.html", "Unidad III"), hint="Después de desconectar, la carga queda atrapada en las placas.",
   pasos=[r"<b>a)</b> \(C_0 = \dfrac{8{,}85\times10^{-12}\cdot20\times10^{-4}}{2\times10^{-3}} = 8{,}85\times10^{-12}\) F \(= 8{,}85\) pF.",
          r"<b>b)</b> \(Q_0 = C_0\,\Delta V = 8{,}85\times10^{-12}\cdot20 = 1{,}77\times10^{-10}\) C \(= 177\) pC.",
          r"<b>c)</b> \(C' = K C_0 = 3{,}5\cdot8{,}85 = 31{,}0\) pF.",
          r"<b>d)</b> Desconectado: \(Q' = Q_0 = 177\) pC.",
          r"<b>e)</b> \(\Delta V' = Q'/C' = \Delta V/K = 20/3{,}5 = 5{,}71\) V."],
   resp=r"\(C_0 = 8{,}85\) pF · \(Q_0 = 177\) pC · \(C' = 31\) pF · \(Q' = 177\) pC · \(\Delta V' = 5{,}71\) V"),
  dict(id="p2-v1", ex="v1", num="V1 T2 P3", tit="Final 2020 v1 · capacitor de 200 cm² y 1 mm, se mete K = 3,5 con la fuente conectada",
   img=["v1-p3"], hint="Acá es al revés que en el anterior: con la fuente conectada la tensión queda en 20 V y aumenta la carga.",
   pasos=[r"<b>a)</b> \(C_0 = \dfrac{8{,}85\times10^{-12}\cdot200\times10^{-4}}{10^{-3}} = 1{,}77\times10^{-10}\) F \(= 177\) pF.",
          r"<b>b)</b> Si todavía no se conectó, \(Q = 0\). Conectado a 20 V: \(Q_0 = C_0\cdot20 = 3{,}54\times10^{-9}\) C \(= 3{,}54\) nC (+ en la placa del borne +, − en la otra).",
          r"<b>c)</b> \(C' = 3{,}5\cdot177 = 620\) pF.",
          r"<b>d)</b> Conectado: \(\Delta V = 20\) V, \(Q' = C'\Delta V = 6{,}20\times10^{-10}\cdot20 = 1{,}24\times10^{-8}\) C \(= 12{,}4\) nC.",
          r"<b>e)</b> \(U = \tfrac12C'\Delta V^2 = \tfrac12\cdot6{,}20\times10^{-10}\cdot400 = 1{,}24\times10^{-7}\) J."],
   resp=r"\(C_0 = 177\) pF · \(Q_0 = 3{,}54\) nC · \(C' = 620\) pF · \(Q' = 12{,}4\) nC · \(U = 1{,}24\times10^{-7}\) J"),
  dict(id="p2-2025", ex="p1-2025", num="Problema 2", tit="1er parcial 2025 · placas de 100 cm² a 3 mm con 100 pC, y un protón que se suelta",
   img=["p1-2025-2"], guia=("../unidad-01-02/index.html", "Unidades I–II"), hint="Primero C con la geometría; después ΔV = Q/C. Para el protón, conservación de la energía.",
   pasos=[r"<b>Capacidad:</b> \(C = \dfrac{8{,}85\times10^{-12}\cdot100\times10^{-4}}{3\times10^{-3}} = 2{,}95\times10^{-11}\) F.",
          r"<b>a)</b> \(|\Delta V| = Q/C = \dfrac{100\times10^{-12}}{2{,}95\times10^{-11}} = 3{,}39\) V.",
          r"<b>b)</b> El protón cae de la placa + a la −: \(e\,\Delta V = \tfrac12 m v^2 \Rightarrow v = \sqrt{\dfrac{2\cdot1{,}6\times10^{-19}\cdot3{,}39}{1{,}67\times10^{-27}}} = 2{,}55\times10^4\) m/s."],
   resp=r"\(|\Delta V| \approx 3{,}39\) V · \(v \approx 2{,}55\times10^4\) m/s"),
 ]))

TIPOS.append(dict(id="p3", tit="P3 · Alambre de cobre: R a partir de la geometría y R(T)",
 corto="P3 Alambre de cobre", veces="3 veces: finales 2020 (libre y regular) y 1er parcial 2025",
 receta=fml(r"\[R = \rho\,\frac{L}{A} \qquad A = \frac{\pi d^2}{4} \qquad V_{ol} = \frac{m}{\delta} = L\,A \qquad R_T = R_{20}\,[1 + \alpha\,(T - 20\,°C)]\]",
  r"\(\rho\): resistividad [Ω·m] (cobre \(1{,}72\times10^{-8}\))", r"\(L\): largo [m]; \(A\): sección [m²]; \(d\): diámetro [m] (1 mm = 10⁻³ m)",
  r"\(m\): masa [kg]; \(\delta\): densidad [kg/m³] (cobre 8890)", r"\(\alpha\): coeficiente de temperatura [1/°C] (cobre 0,00393); \(R_{20}\): resistencia a 20 °C") + r'''
<p class="trap">Las dos erratas de los enunciados: "δ = 8.89 kg/m³" es 8890 kg/m³, y "ρ = 17,24×10⁻⁹ Ω/m" es Ω·m. Cuidado con el diámetro: el radio es la mitad.</p>''',
 probs=[
  dict(id="p3-libre", ex="libre", num="V2 T2 P4 (igual en el regular)", tit="Finales 2020 · 500 g de cobre en un alambre de 0,1 mm, R a 100 °C",
   img=["libre-p4"], guia=("../unidad-04/index.html", "Unidad IV"), hint="Con la masa y la densidad sacás el volumen; con el volumen y la sección, el largo.",
   pasos=[r"<b>Volumen:</b> \(V_{ol} = 0{,}5/8890 = 5{,}62\times10^{-5}\) m³.",
          r"<b>Sección:</b> \(A = \pi(0{,}05\times10^{-3})^2 = 7{,}85\times10^{-9}\) m². <b>Largo:</b> \(L = V_{ol}/A = 7{,}16\times10^3\) m (¡7 km de alambre!).",
          r"<b>R a 20 °C:</b> \(R_{20} = \dfrac{1{,}72\times10^{-8}\cdot7161}{7{,}85\times10^{-9}} = 1{,}57\times10^4\) Ω.",
          r"<b>R a 100 °C:</b> \(R_{100} = 15\,683\,[1 + 0{,}00393\cdot80] = 15\,683\cdot1{,}314 = 2{,}06\times10^4\) Ω."],
   resp=r"\(L \approx 7{,}16\) km · \(R_{20} \approx 15{,}7\) kΩ · \(R_{100} \approx 20{,}6\) kΩ"),
  dict(id="p3-2025", ex="p1-2025", num="Problema 3", tit="1er parcial 2025 · cable de 1 mm con 15 Ω a 20 °C",
   img=["p1-2025-3"], guia=("../unidad-04/index.html", "Unidad IV"), hint="Despejá L de R = ρL/A.",
   pasos=[r"<b>Sección:</b> \(A = \pi(0{,}5\times10^{-3})^2 = 7{,}85\times10^{-7}\) m².",
          r"<b>a)</b> \(L = \dfrac{RA}{\rho} = \dfrac{15\cdot7{,}85\times10^{-7}}{17{,}24\times10^{-9}} = 683\) m.",
          r"<b>b)</b> \(R_{150} = 15\,[1 + 0{,}00393\cdot130] = 15\cdot1{,}511 = 22{,}7\) Ω."],
   resp=r"\(L \approx 683\) m · \(R_{150} \approx 22{,}7\) Ω"),
 ]))

TIPOS.append(dict(id="p4", tit="P4 · Circuito RC: carga, descarga y llaves",
 corto="P4 Circuito RC", veces="7 veces: 1er parcial 2023 y 2025, final 2022 y las 3 versiones del final de septiembre 2020",
 receta=r'''
<p class="lead2">Antes de cualquier cuenta, mirar <b>qué resistencias quedan en la malla</b> con cada posición de la llave: la τ de carga y la de descarga casi nunca son la misma.</p>
''' + fml(r"\[\tau = R\,C \qquad \text{carga: } q(t) = C\varepsilon\,(1 - e^{-t/\tau}) \qquad \text{descarga: } q(t) = Q_0\,e^{-t/\tau} \qquad i(t) = \frac{V_0}{R}\,e^{-t/\tau}\]",
  r"\(\tau\): constante de tiempo [s] (Ω·F = s)", r"\(R\): resistencia <b>total de la malla</b> por donde pasa la corriente en ese momento [Ω]",
  r"\(C\): capacidad [F] (mF = 10⁻³, µF = 10⁻⁶)", r"\(\varepsilon\): fem de la fuente [V]; \(Q_0, V_0\): carga y tensión del capacitor al empezar la descarga",
  r"\(V_C = q/C\): tensión en el capacitor") + r'''
<ul>
<li>"Hasta el régimen" = carga completa: \(Q = C\varepsilon\) (R no importa).</li>
<li>Perder el 80 % = queda 20 %: \(t = \tau\ln 5\). Perder la mitad: \(t = \tau\ln2\). Llegar al 90 %: \(t = \tau\ln 10\).</li>
<li>Control rápido: en \(t = \tau\) queda el 37 % (descarga) o se llegó al 63 % (carga).</li>
</ul>''',
 probs=[
  dict(id="p4-2025", ex="p1-2025", num="Problema 4", tit="1er parcial 2025 · RC con L1 y L2 (24 V, 2 kΩ, 3 kΩ, 50 mF), carga a los 60 s",
   img=["p1-2025-4"], guia=("../unidad-05/index.html", "Unidad V"), hint="Con L2 cerrada y L1 abierta, el capacitor se descarga por R1 y R2 en serie.",
   pasos=[r"<b>a)</b> En régimen: \(Q = C\,\Delta V = 0{,}05\cdot24 = 1{,}2\) C. La placa unida (por R1) al borne + queda positiva. La carga tarda \(\tau = R_1C = 100\) s.",
          r"<b>Descarga:</b> malla C – R1 – L2 – R2: \(\tau' = (R_1+R_2)C = 5000\cdot0{,}05 = 250\) s.",
          r"<b>b)</b> \(q(60) = 1{,}2\,e^{-60/250} = 1{,}2\cdot0{,}787 = 0{,}944\) C.",
          r"<b>Control:</b> 60 s es menos que τ', así que queda más del 37 % ✓."],
   resp=r"\(Q = 1{,}2\) C · \(q(60\text{ s}) \approx 0{,}94\) C"),
  dict(id="p4-2023", ex="r23", num="Problema 2", tit="1er parcial 2023 · el mismo RC, carga a los 0,5 s",
   img=["r23-2"], hint="Es el mismo circuito del 2025. Compará 0,5 s con τ' = 250 s.",
   pasos=[r"<b>a)</b> \(Q = C\,\Delta V = 0{,}05\cdot24 = 1{,}2\) C.",
          r"<b>b)</b> Descarga por \(R_1 + R_2\): \(\tau' = 250\) s. \(q(0{,}5) = 1{,}2\,e^{-0{,}5/250} = 1{,}2\cdot0{,}998 = 1{,}198\) C.",
          r"<b>Lectura:</b> 0,5 s es nada frente a 250 s: casi no se descargó (perdió el 0,2 %)."],
   resp=r"\(Q = 1{,}2\) C · \(q(0{,}5\text{ s}) \approx 1{,}198\) C"),
  dict(id="p4-2022", ex="f22", num="Problema 4", tit="Final 2022 · RC con i1 e i2 (30 V, 100 Ω, 200 Ω, 7500 µF)",
   img=["f22-4"], hint="Mirá el dibujo: i1 cierra la malla fuente – R1 – C – R2. i2 está entre R1 y C, así que al cerrarla el capacitor se descarga solo por R2.",
   pasos=[r"<b>Carga</b> (i1 cerrada): la corriente pasa por \(R_1\) y \(R_2\): \(\tau = 300\cdot7{,}5\times10^{-3} = 2{,}25\) s. Carga final \(C\varepsilon = 0{,}225\) C.",
          r"<b>a)</b> \(q(4) = 0{,}225\,(1 - e^{-4/2{,}25}) = 0{,}225\cdot0{,}831 = 0{,}187\) C.",
          r"<b>Descarga</b> (i1 abierta, i2 cerrada): malla C – R2 – i2: \(\tau' = R_2C = 200\cdot7{,}5\times10^{-3} = 1{,}5\) s.",
          r"<b>b)</b> Perder el 50 %: \(e^{-t/\tau'} = 0{,}5 \Rightarrow t = \tau'\ln2 = 1{,}04\) s."],
   resp=r"\(q(4\text{ s}) \approx 0{,}187\) C · \(t_{50\%} \approx 1{,}04\) s", extra="Si se lee que la descarga pasa también por R1, daría τ' = 2,25 s y t = 1,56 s. En la foto el alumno puso 0,4 C en a) y está mal."),
  dict(id="p4-s09v1", ex="s09", num="Versión 1 · P3", tit="Final sep. 2020 v1 · llave S en 1 (18 V, R1 = 4,7 kΩ, C = 4800 µF) y en 2 (R2 + R3)",
   img=["s1-3"], hint="En 1 se carga por R1 pero no llega al régimen: hay que usar la exponencial. En 2 se descarga por R2 + R3.",
   pasos=[r"<b>Carga:</b> \(\tau_1 = R_1C = 4700\cdot4{,}8\times10^{-3} = 22{,}6\) s.",
          r"<b>a)</b> \(V_C(3) = 18\,(1 - e^{-3/22{,}6}) = 2{,}24\) V; \(Q = CV = 4{,}8\times10^{-3}\cdot2{,}24 = 1{,}08\times10^{-2}\) C.",
          r"<b>Descarga:</b> \(\tau_2 = (R_2+R_3)C = 5900\cdot4{,}8\times10^{-3} = 28{,}3\) s.",
          r"<b>b)</b> Pierde el 80 %: \(e^{-t/\tau_2} = 0{,}2 \Rightarrow t = \tau_2\ln5 = 45{,}6\) s.",
          r"<b>c)</b> \(i(3) = \dfrac{V_0}{R_2+R_3}\,e^{-3/28{,}3} = \dfrac{2{,}24}{5900}\cdot0{,}90 = 3{,}4\times10^{-4}\) A."],
   resp=r"\(V = 2{,}24\) V, \(Q = 10{,}8\) mC · \(t = 45{,}6\) s · \(i \approx 0{,}34\) mA"),
  dict(id="p4-s09v4", ex="s09", num="Versión 4 · P2", tit="Final sep. 2020 v4 · el mismo con 12 V, R1 = 5 kΩ, C = 5000 µF, R2 = 4 kΩ, R3 = 2 kΩ",
   img=["s4-2"], hint="Mismo método que la versión 1.",
   pasos=[r"<b>Carga:</b> \(\tau_1 = 5000\cdot5\times10^{-3} = 25\) s. <b>a)</b> \(V_C(3) = 12(1 - e^{-0{,}12}) = 1{,}36\) V; \(Q = 5\times10^{-3}\cdot1{,}36 = 6{,}8\times10^{-3}\) C.",
          r"<b>Descarga:</b> \(\tau_2 = 6000\cdot5\times10^{-3} = 30\) s. <b>b)</b> \(t = 30\ln5 = 48{,}3\) s.",
          r"<b>c)</b> \(i(3) = \dfrac{1{,}36}{6000}\,e^{-0{,}1} = 2{,}0\times10^{-4}\) A."],
   resp=r"\(V = 1{,}36\) V, \(Q = 6{,}8\) mC · \(t = 48{,}3\) s · \(i \approx 0{,}20\) mA"),
  dict(id="p4-s09v2", ex="s09", num="Versión 2 · P3", tit="Final sep. 2020 v2 · 20 V, R = 10 kΩ, C = 5000 µF, a los 2 s y 1 s después",
   img=["s2-3"], hint="R está en la rama común: carga y descarga pasan por la misma R.",
   pasos=[r"<b>τ:</b> \(RC = 10^4\cdot5\times10^{-3} = 50\) s (igual para carga y descarga).",
          r"<b>a)</b> \(V_C(2) = 20(1 - e^{-2/50}) = 0{,}784\) V.",
          r"<b>b)</b> En la posición 2 se descarga: \(i(1) = \dfrac{0{,}784}{10^4}e^{-1/50} = 7{,}7\times10^{-5}\) A \(= 77\ \mu\)A, en sentido contrario al de la carga."],
   resp=r"\(V_C \approx 0{,}78\) V · \(i \approx 77\ \mu\)A"),
 ]))

TIPOS.append(dict(id="p5", tit="P5 · Kirchhoff, circuitos resistivos y energía",
 corto="P5 Kirchhoff", veces="7 veces: 1er parcial 2023 y 2025, finales 2020, 2022, sep. 2020 y 2º parcial 2026",
 receta=r'''
<ol class="steps">
<li><b>Simplificar</b> lo que esté en serie o en paralelo (sin fuentes en el medio).</li>
<li><b>Polaridades:</b> raya larga = borne +. Elegir un sentido para cada corriente de rama (si da negativa, iba al revés).</li>
<li><b>Nudos:</b> \(\sum I_{entran} = \sum I_{salen}\). Con 2 nudos conviene el <b>método de nudos</b>: una sola incógnita \(V_A\).</li>
<li><b>Mallas:</b> \(\sum\varepsilon = \sum IR\) recorriendo la malla; fuente de − a + suma, resistencia a favor de la corriente resta.</li>
<li><b>Energía:</b> \(W = P\,t = I^2R\,t\) con t en segundos (1 h = 3600 s; 1 kWh = 3,6 MJ).</li>
</ol>''' + fml(r"\[\sum I = 0 \qquad \sum \varepsilon = \sum I R \qquad R_s = R_1 + R_2 \qquad \frac{1}{R_p} = \frac1{R_1} + \frac1{R_2} \qquad P = VI = I^2R \qquad W = P\,t\]",
  r"\(I\): corriente de cada rama [A]; \(\varepsilon\): fem [V]; \(R\): resistencia [Ω]", r"\(R_s, R_p\): equivalente en serie y en paralelo",
  r"\(P\): potencia [W]; \(W\): energía [J]; \(t\): tiempo [s]") + r'''
<p class="note">Puente de Wheatstone equilibrado (el galvanómetro marca cero): \(R_1R_x = R_2R_3\) (los productos "en cruz"), y la rama del galvanómetro se puede sacar.</p>''',
 probs=[
  dict(id="p5-2025", ex="p1-2025", num="Problema 5", tit="1er parcial 2025 · 50 V, 30 V y 10 V: corriente en la de 4 Ω y energía en 1,5 h",
   img=["p1-2025-5"], guia=("../unidad-05/index.html", "Unidad V"), hint="La rama del medio tiene solo la fuente de 30 V: fija la tensión entre los dos nudos. Cada malla lateral sale sola.",
   pasos=[r"<b>Polaridades:</b> las tres fuentes con el + arriba (la de 50 V con el + hacia el nudo de arriba T). Corrientes: \(I_1\) sube por la rama izquierda, \(I_2\) sube por la de 30 V, \(I_3\) baja por la rama derecha.",
          r"<b>Malla derecha</b> (sube por 30 V, baja por 4 Ω y la de 10 V): \(30 - 4I_3 - 10 = 0 \Rightarrow I_3 = 5\) A.",
          r"<b>Malla izquierda:</b> \(50 - (10+3)I_1 - 30 = 0 \Rightarrow I_1 = 1{,}54\) A; nudo: \(I_2 = I_3 - I_1 = 3{,}46\) A.",
          r"<b>a)</b> 5 A por la de 4 Ω, del nudo de arriba hacia la fuente de 10 V (entra por su +: la está cargando).",
          r"<b>b)</b> \(P = I^2R = 25\cdot4 = 100\) W; \(W = 100\cdot5400 = 5{,}4\times10^5\) J."],
   resp=r"\(I = 5\) A por la de 4 Ω · \(W = 540\) kJ (0,15 kWh)"),
  dict(id="p5-2023", ex="r23", num="Problema 3", tit="1er parcial 2023 · el mismo circuito, energía en 5 horas",
   img=["r23-3"], hint="Mismo circuito que el de 2025: solo cambia el tiempo.",
   pasos=[r"<b>a)</b> Igual que el de 2025: \(I = (30 - 10)/4 = 5\) A.", r"<b>b)</b> \(W = 25\cdot4\cdot5\cdot3600 = 1{,}8\times10^6\) J \(= 0{,}5\) kWh."],
   resp=r"\(I = 5\) A · \(W = 1{,}8\) MJ"),
  dict(id="p5-v1", ex="v1", num="V1 T2 P4", tit="Final 2020 v1 · R1 = 10 Ω en serie con R2 = 20 Ω ∥ R3 = 40 Ω, a 20 V",
   img=["v1-p4"], guia=("../unidad-05/index.html", "Unidad V"), hint="\"Capacidad equivalente\" es una errata: es la resistencia equivalente.",
   pasos=[r"<b>b)</b> \(R_{23} = \dfrac{20\cdot40}{60} = 13{,}3\) Ω; \(R_{eq} = 10 + 13{,}3 = 23{,}3\) Ω.",
          r"<b>c)</b> \(I = 20/23{,}3 = 0{,}857\) A.", r"<b>d)</b> \(P = 20\cdot0{,}857 = 17{,}1\) W; \(W = 17{,}1\cdot7200 = 1{,}23\times10^5\) J."],
   resp=r"\(R_{eq} \approx 23{,}3\) Ω · \(I \approx 0{,}857\) A · \(W \approx 123\) kJ"),
  dict(id="p5-2026", ex="p26", num="Problema 1", tit="2º parcial 2026 · −110 V y 120 V, llave S1 cerrada y abierta",
   img=["p26-1"], hint="Primero simplificar: 30 Ω y 0,5 Ω en serie (30,5 Ω); las dos de 200 Ω en paralelo (100 Ω). Queda un circuito de dos mallas con la rama de 100 Ω en el medio.",
   pasos=[r"<b>Simplificación:</b> \(R_1 = 0{,}5\) Ω; \(R_{23} = 30 + 0{,}5 = 30{,}5\) Ω; \(R_{45} = 200\parallel200 = 100\) Ω (rama de S1). Los bornes de arriba de las fuentes están a \(V_1 = -110\) V y \(V_2 = +120\) V respecto de abajo (masa).",
          r"<b>Mallas</b> (horarias, \(I_a\) izquierda, \(I_b\) derecha): \(-110 - 0{,}5I_a - 100(I_a - I_b) = 0\) y \(-100(I_b - I_a) - 30{,}5I_b - 120 = 0\).",
          r"<b>a) S1 cerrada:</b> \(I_a = -8{,}46\) A, \(I_b = -7{,}40\) A. Por la rama del medio: \(I_a - I_b = -1{,}06\) A (sube 1,06 A, 0,53 A por cada 200 Ω). Con nudos da lo mismo: \(V_A = \dfrac{-110/0{,}5 + 120/30{,}5}{1/0{,}5 + 1/30{,}5 + 1/100} = -105{,}8\) V.",
          r"<b>Lectura:</b> 8,46 A van del nudo A hacia la fuente de −110 V (por R1), 7,40 A llegan a A desde la de 120 V y 1,06 A suben por la rama del medio.",
          r"<b>b) S1 abierta:</b> queda una sola malla: \(-110 - 31I - 120 = 0 \Rightarrow I = -7{,}42\) A: circulan 7,42 A en sentido antihorario por las dos ramas de los costados; por la del medio, 0."],
   resp=r"S1 cerrada: \(I_1 = 8{,}46\) A, \(I_2 = 7{,}40\) A, \(I_3 = 1{,}06\) A (\(V_A = -105{,}8\) V) · S1 abierta: \(I_1 = I_2 = 7{,}42\) A, \(I_3 = 0\)",
   extra="Coincide con la resolución a mano que está en el mismo PDF (págs. 1–2)."),
  dict(id="p5-s09v3", ex="s09", num="Versión 3 · P3", tit="Final sep. 2020 v3 · tres mallas con 6 V, 12 V y 8 V",
   img=["s3-3"], hint="Hay solo dos nudos (arriba al medio y toda la línea de abajo). La de 40 Ω en diagonal queda en paralelo con 10 Ω + 30 Ω, y 15 Ω ∥ 20 Ω.",
   pasos=[r"<b>Simplificar:</b> \(40\parallel(10+30) = 20\) Ω; \(15\parallel20 = 8{,}57\) Ω. Ramas entre los dos nudos: izquierda \(18 + 20 = 38\) Ω con 6 V; medio \(12 + 15 = 27\) Ω con 12 V; derecha \(8{,}57 + 25 = 33{,}6\) Ω con 8 V.",
          r"<b>Polaridades leídas del dibujo</b> (raya larga = +): 6 V con el + arriba, 12 V con el + abajo, 8 V con el + a la derecha.",
          r"<b>Mallas horarias</b> (\(I_1\) izquierda, \(I_3\) derecha; \(I_2 = I_3 - I_1\) sube por el medio): \(6 + 12 = 65I_1 - 27I_3\) y \(-12 - 8 = 60{,}6I_3 - 27I_1\).",
          r"<b>Resultado:</b> \(I_1 = 0{,}172\) A, \(I_3 = -0{,}254\) A, \(I_2 = -0{,}425\) A. Los negativos dicen que \(I_2\) en realidad baja por el medio e \(I_3\) sube por la de 25 Ω.",
          r"<b>Control con nudos:</b> \(V_{arriba} = -0{,}52\) V y \(\dfrac{6 - V}{38} + \dfrac{-12 - V}{27} = \dfrac{V - 8}{33{,}6}\) ✓."],
   resp=r"\(I_1 \approx 0{,}17\) A · \(I_2 \approx -0{,}43\) A · \(I_3 \approx -0{,}25\) A", extra="La foto está borrosa: si alguna polaridad está al revés, el método es el mismo y cambia el signo de esa fem."),
  dict(id="p5-2022", ex="f22", num="Problema 3", tit="Final 2022 · puente de Wheatstone equilibrado (175, 250 y 400 Ω)",
   img=["f22-3"], hint="Equilibrado: no pasa corriente por el galvanómetro y se puede sacar. Quedan dos ramas en paralelo.",
   pasos=[r"<b>a)</b> \(R_1R_x = R_2R_3 \Rightarrow R_x = \dfrac{250\cdot400}{175} = 571\) Ω.",
          r"<b>Req:</b> ramas \(R_1 + R_3 = 575\) Ω y \(R_2 + R_x = 821\) Ω en paralelo: \(R_{eq} = 338\) Ω.",
          r"<b>b)</b> \(P = \varepsilon^2/R_{eq} = 220^2/338 = 143\) W; \(W = 143\cdot7200 = 1{,}03\times10^6\) J (0,29 kWh)."],
   resp=r"\(R_x \approx 571\) Ω · \(W \approx 1{,}03\) MJ"),
 ]))

TIPOS.append(dict(id="p6", tit="P6 · Campo magnético de corrientes (rectas, espiras, toroide, solenoide)",
 corto="P6 Campo B de corrientes", veces="11 problemas: está en todos los 2º parciales y finales",
 receta=r'''
<p class="lead2">Para cada conductor: módulo con la fórmula, dirección con la <b>regla de la mano derecha</b> (pulgar = corriente, dedos = B). En vectores: \(\hat B = \hat u_I \times \hat r\).</p>
''' + fml(r"\[B_{recto} = \frac{\mu_0 I}{2\pi r} \qquad B_{espira,\,centro} = \frac{\mu_0 I}{2R} \qquad B_{lado} = \frac{\mu_0 I}{4\pi a}(\operatorname{sen}\theta_1 + \operatorname{sen}\theta_2)\]",
  r"\(\mu_0 = 4\pi\times10^{-7}\) T·m/A (así \(\mu_0/2\pi = 2\times10^{-7}\))", r"\(I\): corriente [A]; \(r\): distancia perpendicular al conductor [m]",
  r"\(R\): radio de la espira; \(a\): distancia del punto al tramo recto; \(\theta_{1,2}\): ángulos a los extremos del tramo") + fml(
  r"\[B_{toroide} = \frac{\mu_0 N I}{2\pi r} \qquad B_{solenoide} = \mu_0\,n\,I \qquad H = nI \qquad M = \chi H \qquad B = \mu_0(H + M) = \mu_0(1+\chi)H\]",
  r"\(N\): número de vueltas; \(n = N/L\): vueltas por metro", r"\(H\): excitación magnética [A/m]; \(M\): magnetización [A/m]; \(\chi\): susceptibilidad (sin unidad)") + r'''
<ul><li><b>Punto donde se anula</b> entre dos rectos: corrientes <b>iguales</b> de sentido → entre los dos; <b>opuestas</b> → afuera, del lado de la menor. Igualar \(I_1/x = I_2/(d \mp x)\).</li>
<li>⊙ saliente: B gira antihorario; ⊗ entrante: horario.</li></ul>''',
 probs=[
  dict(id="p6-2025", ex="p2-2025", num="Problema 1", tit="2º parcial 2025 · I1 = 3 A ⊗ en el origen e I2 = 5 A ⊙ en (0, 2, 0); B en P(0, −1, 0)",
   img=["p2-2025-1"], guia=("../unidad-06/index.html", "Unidad VI"), hint="P está a 1 m de I1 y a 3 m de I2, del mismo lado de los dos.",
   pasos=[r"<b>Módulos:</b> \(B_1 = 2\times10^{-7}\cdot3/1 = 6{,}0\times10^{-7}\) T; \(B_2 = 2\times10^{-7}\cdot5/3 = 3{,}33\times10^{-7}\) T.",
          r"<b>Sentidos:</b> como las corrientes son opuestas y P está del mismo lado de las dos, los campos son opuestos (perpendiculares a la recta de los cables).",
          r"<b>a)</b> \(B_P = 6{,}0 - 3{,}33 = 2{,}67\times10^{-7}\) T, con el sentido de \(\vec B_1\). Con los ejes del enunciado: \(\vec B_P = -2{,}67\times10^{-7}\,\hat\imath\) T.",
          r"<b>b)</b> Para que se anule: \(I_1/1 = 5/3 \Rightarrow I_1 = 1{,}67\) A."],
   resp=r"\(|\vec B_P| = 2{,}67\times10^{-7}\) T (sentido de B₁) · \(I_1 = 1{,}67\) A"),
  dict(id="p6-var", ex="cel", num="Problema 1 (variante)", tit="Variante 2025 · I2 en (2, 0, 0) y P(−1, 0, 0)",
   img=["cel-var-1"], hint="Mismas distancias (1 m y 3 m): mismos números, otra dirección.",
   pasos=[r"<b>I1 ⊗:</b> \(\hat u = -\hat k\), \(\hat r = -\hat\imath\): \(\hat B_1 = (-\hat k)\times(-\hat\imath) = +\hat\jmath\); \(B_1 = 6{,}0\times10^{-7}\) T.",
          r"<b>I2 ⊙:</b> \(\hat u = +\hat k\), \(\hat r = -\hat\imath\): \(\hat B_2 = \hat k\times(-\hat\imath) = -\hat\jmath\); \(B_2 = 3{,}33\times10^{-7}\) T.",
          r"<b>a)</b> \(\vec B_P = 2{,}67\times10^{-7}\,\hat\jmath\) T. <b>b)</b> \(I_1 = 1{,}67\) A (la foto tiene las dos bien)."],
   resp=r"\(\vec B_P = 2{,}67\times10^{-7}\,\hat\jmath\) T · \(I_1 = 1{,}67\) A"),
  dict(id="p6-2023", ex="r23", num="Problema 5", tit="1er parcial 2023 · I1 = 10 A ⊙ en (3, 0) cm e I2 = 5 A ⊗ en (0, −1) cm",
   img=["r23-5"], hint="Cada campo sale sobre un eje: I1 está sobre el eje x e I2 sobre el y.",
   pasos=[r"<b>I1:</b> \(B_1 = 2\times10^{-7}\cdot10/0{,}03 = 6{,}67\times10^{-5}\) T. Saliente, el origen está a su izquierda: \(\hat k\times(-\hat\imath) = -\hat\jmath\).",
          r"<b>I2:</b> \(B_2 = 2\times10^{-7}\cdot5/0{,}01 = 1{,}0\times10^{-4}\) T. Entrante, el origen está arriba: \((-\hat k)\times\hat\jmath = +\hat\imath\).",
          r"<b>a)</b> \(\vec B_0 = (1{,}0\times10^{-4}\,\hat\imath - 6{,}67\times10^{-5}\,\hat\jmath)\) T; \(|\vec B_0| = 1{,}20\times10^{-4}\) T.",
          r"<b>b)</b> I2 tiene que dar \(+6{,}67\times10^{-5}\,\hat\jmath\): distancia \(r = 2\times10^{-7}\cdot5/6{,}67\times10^{-5} = 0{,}015\) m, y (entrante) el origen tiene que quedar a su izquierda: I2 en <b>(1,5; 0) cm</b>, entre el origen e I1."],
   resp=r"\(\vec B_0 = (1{,}0\,\hat\imath - 0{,}67\,\hat\jmath)\times10^{-4}\) T, \(|B| \approx 1{,}2\times10^{-4}\) T · I2 en (1,5; 0) cm"),
  dict(id="p6-s09v2", ex="s09", num="Versión 2 · P1", tit="Final sep. 2020 v2 · 6 A y 4 A en el mismo sentido, a 40 cm: dónde B = 0",
   img=["s2-1"], hint="Mismo sentido → el cero está entre los dos, más cerca del de menor corriente.",
   pasos=[r"\(\dfrac{6}{x} = \dfrac{4}{0{,}4 - x} \Rightarrow 6(0{,}4 - x) = 4x \Rightarrow x = 0{,}24\) m.",
          r"Es una <b>recta paralela</b> a los cables, en su plano, a 24 cm del de 6 A (16 cm del de 4 A). Fuera de ese plano no se anula."],
   resp=r"Recta a 24 cm del de 6 A (16 cm del de 4 A)"),
  dict(id="p6-s09v1", ex="s09", num="Versión 1 · P1 (igual en la 3)", tit="Final sep. 2020 · dos cables ⊙ de 25 A: B en P, fuerza sobre una carga y fuerza por metro",
   img=["s1-1"], guia=("../unidad-07/index.html", "Unidad VII"), hint="Poné el cable de arriba en el origen, el de abajo en (0, −10) cm y P en (10, 0) cm.",
   pasos=[r"<b>Cable de arriba:</b> \(r = 0{,}1\) m, \(B = 5{,}0\times10^{-5}\) T; P a la derecha de un saliente: \(+\hat\jmath\).",
          r"<b>Cable de abajo:</b> \(\vec r = (0{,}1;\,0{,}1)\), \(r = 0{,}141\) m, \(B = 3{,}54\times10^{-5}\) T; dirección \(\hat k\times(\hat\imath+\hat\jmath)/\sqrt2 = (-\hat\imath + \hat\jmath)/\sqrt2\): \((-2{,}5\,\hat\imath + 2{,}5\,\hat\jmath)\times10^{-5}\) T.",
          r"<b>a)</b> \(\vec B_P = (-2{,}5\,\hat\imath + 7{,}5\,\hat\jmath)\times10^{-5}\) T, \(|B| = 7{,}9\times10^{-5}\) T.",
          r"<b>b)</b> \(\vec F = e\,\vec v\times\vec B\), \(\vec v = 1{,}5\times10^6\,\hat k\): \(\vec F = (-1{,}8\,\hat\imath - 0{,}6\,\hat\jmath)\times10^{-17}\) N, \(|F| = 1{,}9\times10^{-17}\) N.",
          r"<b>c)</b> \(F/l = \dfrac{\mu_0 I^2}{2\pi d} = \dfrac{2\times10^{-7}\cdot625}{0{,}1} = 1{,}25\times10^{-3}\) N/m, de atracción (mismo sentido): el de abajo es tirado hacia arriba."],
   resp=r"\(\vec B_P = (-2{,}5\,\hat\imath + 7{,}5\,\hat\jmath)\times10^{-5}\) T · \(|F| \approx 1{,}9\times10^{-17}\) N · \(F/l = 1{,}25\times10^{-3}\) N/m"),
  dict(id="p6-s09v4", ex="s09", num="Versión 4 · P1", tit="Final sep. 2020 v4 · 5 A por el eje x (hacia −x) y 3 A por el eje y: B en (2, 0, 2) m",
   img=["s4-1"], hint=r"Para cada cable, \(\vec r\) es el vector perpendicular desde el eje hasta el punto: para el eje x es (0, 0, 2); para el eje y es (2, 0, 2).",
   pasos=[r"<b>Cable en x</b> (\(\hat u = -\hat\imath\)): \(\vec r = (0,0,2)\), \(r = 2\) m, \(B = 2\times10^{-7}\cdot5/2 = 5\times10^{-7}\) T; dirección \((-\hat\imath)\times\hat k = +\hat\jmath\).",
          r"<b>Cable en y</b> (\(\hat u = \hat\jmath\)): \(\vec r = (2,0,2)\), \(r = 2{,}83\) m, \(B = 2{,}12\times10^{-7}\) T; dirección \(\hat\jmath\times(\hat\imath + \hat k)/\sqrt2 = (\hat\imath - \hat k)/\sqrt2\): \((1{,}5\,\hat\imath - 1{,}5\,\hat k)\times10^{-7}\) T.",
          r"<b>Total:</b> \(\vec B = (1{,}5\,\hat\imath + 5{,}0\,\hat\jmath - 1{,}5\,\hat k)\times10^{-7}\) T, \(|B| = 5{,}4\times10^{-7}\) T."],
   resp=r"\(\vec B = (1{,}5\,\hat\imath + 5\,\hat\jmath - 1{,}5\,\hat k)\times10^{-7}\) T · \(|B| \approx 5{,}4\times10^{-7}\) T"),
  dict(id="p6-2026sq", ex="p26", num="Problema 2", tit="2º parcial 2026 · espira cuadrada de 2 cm con 15 A: B en el centro (Biot-Savart)",
   img=["p26-2"], guia=("../unidad-06/index.html", "Unidad VI"), hint="Cada lado es un tramo recto finito visto desde su punto medio a 1 cm, con ángulos de 45°.",
   pasos=[r"<b>Un lado:</b> \(a = 0{,}01\) m, \(\theta_1 = \theta_2 = 45°\): \(B_{lado} = \dfrac{10^{-7}\cdot15}{0{,}01}(2\operatorname{sen}45°) = 2{,}12\times10^{-4}\) T.",
          r"<b>Cuatro lados</b> (todos suman en el mismo sentido): \(B = 4\cdot2{,}12\times10^{-4} = 8{,}5\times10^{-4}\) T.",
          r"<b>Sentido:</b> con la corriente antihoraria del dibujo, saliente (\(+\hat k\))."],
   resp=r"\(B \approx 8{,}5\times10^{-4}\) T, saliente"),
  dict(id="p6-2026tor", ex="p26", num="Problema 3", tit="2º parcial 2026 · toroide de 200 espiras (11 y 13 cm) con 15 A",
   img=["p26-3"], guia=("../unidad-06/index.html", "Unidad VI"), hint=r"Ampère con una circunferencia de radio r: \(B\,2\pi r = \mu_0 I_{enc}\).",
   pasos=[r"<b>a)</b> Radio medio \(r = 0{,}12\) m; \(I_{enc} = NI\): \(B = \dfrac{\mu_0NI}{2\pi r} = \dfrac{2\times10^{-7}\cdot200\cdot15}{0{,}12} = 5{,}0\times10^{-3}\) T.",
          r"<b>b)</b> Para \(r < 11\) cm la circunferencia no encierra corriente: \(B = 0\)."],
   resp=r"\(B = 5\) mT en el radio medio · \(B = 0\) adentro del hueco"),
  dict(id="p6-s09v2b", ex="s09", num="Versión 2 · P2", tit="Final sep. 2020 v2 · carga de 4 µC girando a 15 rpm en un círculo de 40 cm",
   img=["s2-2"], hint="Una carga que da vueltas es una corriente: carga por segundo que pasa por un punto.",
   pasos=[r"<b>Corriente:</b> \(f = 15/60 = 0{,}25\) Hz; \(I = qf = 4\times10^{-6}\cdot0{,}25 = 1{,}0\times10^{-6}\) A.",
          r"<b>Centro de la espira:</b> \(R = 0{,}2\) m, \(B = \dfrac{\mu_0 I}{2R} = \dfrac{4\pi\times10^{-7}\cdot10^{-6}}{0{,}4} = 3{,}1\times10^{-12}\) T, perpendicular al plano."],
   resp=r"\(B \approx 3{,}1\times10^{-12}\) T"),
  dict(id="p6-v1sol", ex="v1", num="V1 T1 P6", tit="Final 2020 v1 · solenoides de 1000 vueltas y 0,5 m con 2 A, sin núcleo y con χ = 500",
   img=["v1-p6"], guia=("../unidad-09/index.html", "Unidad IX"), hint="H depende solo de las corrientes de conducción: es el mismo en los dos.",
   pasos=[r"<b>H (los dos):</b> \(n = 1000/0{,}5 = 2000\) m⁻¹; \(H = nI = 4000\) A/m.",
          r"<b>Sin núcleo:</b> \(M = 0\); \(B = \mu_0H = 5{,}0\times10^{-3}\) T.",
          r"<b>Con núcleo:</b> \(M = \chi H = 2{,}0\times10^6\) A/m; \(B = \mu_0(1+\chi)H = 2{,}52\) T.",
          r"<b>Dibujo:</b> los tres vectores sobre el eje del solenoide, mismo sentido (regla de la mano derecha con la corriente)."],
   resp=r"\(H = 4000\) A/m (los dos) · vacío: \(B = 5\) mT, \(M = 0\) · núcleo: \(M = 2\times10^6\) A/m, \(B \approx 2{,}5\) T"),
 ]))

TIPOS.append(dict(id="p7", tit="P7 · Partícula cargada en E y B: aceleración, selector y radio",
 corto="P7 Partícula en E y B", veces="5 veces: 2º parcial 2025, 1er parcial 2023 y las versiones del final de sep. 2020",
 receta=fml(r"\[q\,\Delta V = \tfrac12 m v^2 \qquad \vec F = q(\vec E + \vec v\times\vec B) \qquad \text{sin desviarse: } E = vB \qquad r = \frac{mv}{|q|B} \qquad T = \frac{2\pi m}{|q|B}\]",
  r"\(q\): carga con signo (electrón \(-1{,}6\times10^{-19}\) C); \(m\): masa [kg] (electrón \(9{,}1\times10^{-31}\))",
  r"\(\Delta V\): tensión que la acelera [V]; 1 eV = \(1{,}6\times10^{-19}\) J", r"\(\vec E\) [N/C = V/m]; \(\vec B\) [T]; \(\vec v\) [m/s]",
  r"\(r\): radio de la órbita [m]; \(T\): período [s], no depende de v") + r'''
<ul><li>Un electrón que gana energía va de menor a mayor potencial: la placa de llegada es la <b>+</b>.</li>
<li>Selector: \(\vec E = -\vec v\times\vec B\) (para cualquier signo de carga).</li>
<li>Sentido de giro: \(\vec F = q\,\vec v\times\vec B\) apunta al centro. Para el electrón, al revés que para una carga +.</li></ul>''',
 probs=[
  dict(id="p7-2025", ex="p2-2025", num="Problema 2", tit="2º parcial 2025 · electrón de 350 eV que entra en B = 0,2 T: E para que no se desvíe",
   img=["p2-2025-2"], guia=("../unidad-07/index.html", "Unidad VII"), hint="Primero la rapidez con la energía; después E = vB y la dirección con E = −v × B.",
   pasos=[r"<b>a)</b> El electrón gana 350 eV yendo de A a B: \(\Delta V_{AB} = V_A - V_B = -350\) V (A negativa, B positiva).",
          r"<b>Rapidez:</b> \(v = \sqrt{2\cdot350\cdot1{,}6\times10^{-19}/9{,}1\times10^{-31}} = 1{,}11\times10^7\) m/s.",
          r"<b>b)</b> \(E = vB = 1{,}11\times10^7\cdot0{,}2 = 2{,}22\times10^6\) N/C. Con \(\vec v = v\,\hat\imath\) y \(\vec B = -B\,\hat k\): \(\vec v\times\vec B = vB\,\hat\jmath\), entonces \(\vec E = -2{,}22\times10^6\,\hat\jmath\) N/C (hacia abajo).",
          r"<b>Control:</b> fuerza eléctrica sobre el electrón \(-e\vec E\) hacia arriba; magnética \(-e\,\vec v\times\vec B\) hacia abajo ✓."],
   resp=r"\(\Delta V_{AB} = -350\) V · \(\vec E = -2{,}22\times10^6\,\hat\jmath\) N/C"),
  dict(id="p7-2023", ex="r23", num="Problema 4", tit="1er parcial 2023 · electrón de 350 eV en B = 2 T: trayectoria y fuerza",
   img=["r23-4"], hint="Sin campo eléctrico, la fuerza magnética es siempre perpendicular a la velocidad: movimiento circular.",
   pasos=[r"<b>a)</b> Igual que el 2025: \(\Delta V = 350\) V, placa B positiva.",
          r"<b>Fuerza:</b> \(F = evB = 1{,}6\times10^{-19}\cdot1{,}11\times10^7\cdot2 = 3{,}55\times10^{-12}\) N (mismo módulo en toda la trayectoria).",
          r"<b>Radio:</b> \(r = \dfrac{mv}{eB} = \dfrac{9{,}1\times10^{-31}\cdot1{,}11\times10^7}{1{,}6\times10^{-19}\cdot2} = 3{,}2\times10^{-5}\) m.",
          r"<b>Dibujo:</b> entra hacia la derecha con B entrante: \(-e(\hat\imath\times(-\hat k)) = -e\,\hat\jmath\): la fuerza apunta hacia abajo. Describe media circunferencia hacia abajo (sentido horario) y en cada punto la fuerza apunta al centro."],
   resp=r"\(\Delta V = 350\) V · \(F \approx 3{,}55\times10^{-12}\) N, circunferencia de \(r \approx 32\ \mu\)m"),
  dict(id="p7-s09", ex="s09", num="Versiones 1, 3 y 4 · P2/P3", tit="Final sep. 2020 · haz de electrones con B = 0,4 T y v = 2×10⁵ m/s",
   img=["s1-2"], guia=("../unidad-07/index.html", "Unidad VII"), hint="En la versión 4 dice 2×10⁻⁵ m/s: es una errata, es 2×10⁵.",
   pasos=[r"<b>Selector:</b> \(E = vB = 2\times10^5\cdot0{,}4 = 8\times10^4\) V/m, perpendicular a v y a B.",
          r"<b>Sin E:</b> \(r = \dfrac{mv}{eB} = \dfrac{9{,}1\times10^{-31}\cdot2\times10^5}{1{,}6\times10^{-19}\cdot0{,}4} = 2{,}8\times10^{-6}\) m.",
          r"<b>Esquema:</b> por ejemplo \(\vec v = v\hat\imath\), \(\vec B = B\hat k\) → \(\vec E = -\vec v\times\vec B = vB\,\hat\jmath\)."],
   resp=r"\(E = 8\times10^4\) V/m · \(r \approx 2{,}8\times10^{-6}\) m"),
 ]))

TIPOS.append(dict(id="p8", tit="P8 · Inducción: Faraday-Lenz",
 corto="P8 Faraday", veces="3 veces: 2º parcial 2025, 2º parcial 2026 y final 2020 v1",
 receta=fml(r"\[\Phi = B\,A\cos\theta \qquad \varepsilon = -N\frac{d\Phi}{dt} \qquad \varepsilon_{media} = N\frac{|\Delta\Phi|}{\Delta t} \qquad \varepsilon = B\,L\,v \qquad I = \frac{\varepsilon}{R} \qquad F = B\,I\,L\]",
  r"\(\Phi\): flujo [Wb = T·m²]; \(A\): área de una espira [m²]; \(\theta\): ángulo entre \(\vec B\) y la normal de la espira",
  r"\(N\): número de espiras; \(\varepsilon\): fem inducida [V]", r"\(L\): largo del lado que corta las líneas; \(v\): rapidez [m/s]",
  r"\(R\): resistencia del bobinado [Ω]; \(F\): fuerza magnética sobre el lado que está en el campo") + r'''
<p class="key">Lenz: la corriente inducida crea un campo que se opone al <b>cambio</b> del flujo. Flujo que crece → B inducido al revés que B; flujo que baja → B inducido igual que B. Después, mano derecha para el sentido de la corriente.</p>''',
 probs=[
  dict(id="p8-2025", ex="p2-2025", num="Problema 3", tit="2º parcial 2025 · 100 espiras de 20 cm en B = (4t² + 5t + 7) T hacia −x",
   img=["p2-2025-3"], guia=("../unidad-08/index.html", "Unidad VIII"), hint="La espira está en el plano yz: su normal es x y B es paralelo a la normal (θ = 0).",
   pasos=[r"<b>Área:</b> \(A = \pi(0{,}2)^2 = 0{,}126\) m².",
          r"<b>a)</b> \(\dfrac{dB}{dt} = 8t + 5 = 85\) T/s en \(t = 10\) s; \(|\varepsilon| = NA\dfrac{dB}{dt} = 100\cdot0{,}126\cdot85 = 1{,}07\times10^3\) V.",
          r"<b>b)</b> \(I = 1068/5 = 214\) A.",
          r"<b>Sentido:</b> el flujo hacia −x crece; la corriente crea B hacia +x: <b>antihoraria vista desde +x</b> (mirando desde la punta del eje x)."],
   resp=r"\(|\varepsilon| \approx 1{,}07\times10^3\) V · \(I \approx 214\) A, antihoraria vista desde +x"),
  dict(id="p8-2026", ex="p26", num="Problema 5", tit="2º parcial 2026 · espira de 6 × 4 cm que gira 90° en 5 ms en B = 1,2 T",
   img=["p26-5"], hint="En una posición el flujo es máximo (B perpendicular a la espira) y en la otra es cero. La fem media es ΔΦ/Δt.",
   pasos=[r"<b>a)</b> \(A = 0{,}06\cdot0{,}04 = 2{,}4\times10^{-3}\) m². Posición con B perpendicular a la espira: \(\Phi = BA = 1{,}2\cdot2{,}4\times10^{-3} = 2{,}88\times10^{-3}\) Wb. Posición con B paralelo a la espira: \(\Phi = 0\).",
          r"<b>b) Fórmula:</b> \(\Phi(\theta) = BA\cos\theta\), \(\varepsilon = -\dfrac{d\Phi}{dt} = BA\,\omega\operatorname{sen}\theta\), con \(\omega = \dfrac{\pi/2}{0{,}005} = 314\) rad/s.",
          r"<b>fem media:</b> \(\varepsilon = \dfrac{|\Delta\Phi|}{\Delta t} = \dfrac{2{,}88\times10^{-3}}{5\times10^{-3}} = 0{,}576\) V (la máxima sería \(BA\omega = 0{,}90\) V).",
          r"<b>Corriente:</b> \(I = 0{,}576/0{,}1 = 5{,}76\) A. Sentido (Lenz): mientras el flujo baja, la corriente circula de modo que su campo tenga el mismo sentido que \(\vec B\) a través de la espira."],
   resp=r"\(\Phi_{máx} = 2{,}88\times10^{-3}\) Wb y \(\Phi = 0\) · \(\varepsilon_{media} = 0{,}576\) V · \(I = 5{,}76\) A",
   extra="Coincide con la resolución a mano del mismo PDF (pág. 4). Cuál de las dos posiciones es θ = 0° depende de cómo se lea el dibujo; los valores son esos dos."),
  dict(id="p8-v1", ex="v1", num="V1 T2 P5", tit="Final 2020 v1 · espira cuadrada de 20 cm que atraviesa B = 1,5 T a 4 m/s",
   img=["v1-p5"], hint="Hay fem solo mientras cambia el flujo: cuando la espira está entrando o saliendo de la zona con campo.",
   pasos=[r"<b>c) Dónde hay fem:</b> en 1 y 5 (afuera) y en 3 (toda adentro) el flujo no cambia: \(\varepsilon = 0\). En 2 (entrando) y 4 (saliendo): \(\varepsilon = BLv = 1{,}5\cdot0{,}2\cdot4 = 1{,}2\) V.",
          r"<b>Corriente:</b> \(I = 1{,}2/2 = 0{,}6\) A. En 2 el flujo saliente crece → corriente horaria; en 4 baja → antihoraria.",
          r"<b>d) Fuerza:</b> sobre el lado que está en el campo, \(F = BIL = 1{,}5\cdot0{,}6\cdot0{,}2 = 0{,}18\) N, frena la espira. Para mantener v constante hay que empujar con 0,18 N hacia +x (sentido de \(\vec v\)) en las posiciones 2 y 4."],
   resp=r"fem solo en 2 y 4: \(\varepsilon = 1{,}2\) V, \(I = 0{,}6\) A · \(F_{ext} = 0{,}18\) N hacia +x"),
 ]))

TIPOS.append(dict(id="p9", tit="P9 · Fuerza entre conductores paralelos",
 corto="P9 Fuerza entre conductores", veces="2 veces: 2º parcial 2025 y final de sep. 2020 (ese está en P6)",
 receta=fml(r"\[\frac{F}{l} = \frac{\mu_0 I_1 I_2}{2\pi d} \qquad \vec F = I\,\vec l\times\vec B\]",
  r"\(F/l\): fuerza por unidad de longitud [N/m]; \(I_1, I_2\): corrientes [A]; \(d\): distancia entre los cables [m]",
  r"\(\vec l\): vector largo del conductor, en el sentido de la corriente") + r'''
<p class="key">Mismo sentido → se atraen. Sentidos opuestos → se repelen. La fuerza sobre 1 y sobre 2 es la misma (acción y reacción).</p>''',
 probs=[
  dict(id="p9-2025", ex="p2-2025", num="Problema 4", tit="2º parcial 2025 · I1 = 10 A e I2 = 7 A a 40 cm: dónde B = 0 y fuerza por metro",
   img=["p2-2025-4"], guia=("../unidad-06/index.html", "Unidad VI"), hint="En el dibujo las dos corrientes van hacia la derecha.",
   pasos=[r"<b>a)</b> Mismo sentido → el cero está entre los dos: \(\dfrac{10}{x} = \dfrac{7}{0{,}4 - x} \Rightarrow x = \dfrac{4}{17} = 0{,}235\) m del conductor 1.",
          r"<b>b)</b> \(F/l = \dfrac{2\times10^{-7}\cdot10\cdot7}{0{,}4} = 3{,}5\times10^{-5}\) N/m, de atracción: sobre 1 hacia 2 y sobre 2 hacia 1.",
          r"<b>Ojo:</b> en la foto el alumno puso 1,33 m en a) y está mal: es el resultado de suponer que las corrientes son opuestas."],
   resp=r"\(x \approx 0{,}235\) m del conductor 1 · \(F/l = 3{,}5\times10^{-5}\) N/m, de atracción"),
 ]))

TIPOS.append(dict(id="p10", tit="P10 · Momento magnético, torque y fuerza sobre espiras",
 corto="P10 Torque sobre espira", veces="4 veces: finales 2020 (libre y regular), 2º parcial 2025 y 2026",
 receta=fml(r"\[\vec\mu = N\,I\,\vec A \qquad \vec\tau = \vec\mu\times\vec B \qquad \tau = \mu B\operatorname{sen}\varphi \qquad F_{lado} = I\,L\,B\operatorname{sen}\alpha\]",
  r"\(\vec\mu\): momento magnético [A·m²], perpendicular a la espira, sentido con la mano derecha (dedos = corriente)",
  r"\(N\): espiras; \(I\): corriente [A]; \(A\): área de una espira [m²]", r"\(\vec\tau\): torque [N·m]; \(\varphi\): ángulo entre \(\vec\mu\) y \(\vec B\)",
  r"\(\alpha\): ángulo entre el lado y \(\vec B\)") + r'''
<ul><li>Espira en el plano xy recorrida en sentido <b>horario</b> (mirando desde +z): \(\vec\mu = -\mu\hat k\). Antihoraria: \(+\hat k\).</li>
<li>B paralelo al plano de la espira → \(\varphi = 90°\) → torque máximo. Si dan "espira a 30° del campo", \(\varphi = 60°\).</li>
<li>Circunferencia \(c\): \(r = c/2\pi\), \(A = c^2/4\pi\).</li></ul>''',
 probs=[
  dict(id="p10-2025", ex="p2-2025", num="Problema 5", tit="2º parcial 2025 · espira de 2 cm de circunferencia, 17 mA, B = 0,8 T paralelo al plano",
   img=["p2-2025-5"], guia=("../unidad-07/index.html", "Unidad VII"), hint="2 cm es la circunferencia, no el radio.",
   pasos=[r"<b>Área:</b> \(r = 0{,}02/2\pi = 3{,}18\times10^{-3}\) m; \(A = \pi r^2 = 3{,}18\times10^{-5}\) m².",
          r"<b>a)</b> \(\mu = IA = 0{,}017\cdot3{,}18\times10^{-5} = 5{,}4\times10^{-7}\) A·m², perpendicular a la espira (por ejemplo \(+\hat k\) si la espira está en xy y gira antihoraria).",
          r"<b>b)</b> B paralelo al plano → perpendicular a \(\vec\mu\): \(\tau = \mu B = 5{,}4\times10^{-7}\cdot0{,}8 = 4{,}3\times10^{-7}\) N·m. Con \(\vec B = 0{,}8\,\hat\jmath\): \(\vec\tau = \mu B(\hat k\times\hat\jmath) = -4{,}3\times10^{-7}\,\hat\imath\) N·m.",
          r"<b>Ojo:</b> en la foto le tacharon las respuestas por no darlas como vectores."],
   resp=r"\(\mu \approx 5{,}4\times10^{-7}\) A·m² · \(\tau \approx 4{,}3\times10^{-7}\) N·m (máximo)"),
  dict(id="p10-libre", ex="libre", num="V2 T1 P5", tit="Final libre 2020 · bobinado rectangular de 100 espiras, 2 A, en B = 3,5 T según y",
   img=["libre-p5"], guia=("../unidad-07/index.html", "Unidad VII"), hint="Medí el rectángulo en el gráfico: de x = 1 a 5 cm y de y = 1 a 3 cm.",
   pasos=[r"<b>Área:</b> \(A = 0{,}04\cdot0{,}02 = 8\times10^{-4}\) m².",
          r"<b>a)</b> \(\mu = NIA = 100\cdot2\cdot8\times10^{-4} = 0{,}16\) A·m². La corriente gira en sentido horario: \(\vec\mu = -0{,}16\,\hat k\) A·m² (entrante).",
          r"<b>b)</b> \(\vec\tau = \vec\mu\times\vec B = (-0{,}16\,\hat k)\times(3{,}5\,\hat\jmath) = +0{,}56\,\hat\imath\) N·m."],
   resp=r"\(\vec\mu = -0{,}16\,\hat k\) A·m² · \(\vec\tau = 0{,}56\,\hat\imath\) N·m"),
  dict(id="p10-regular", ex="regular", num="V2 T2 P5", tit="Final regular 2020 · bobina circular de 100 espiras de 30 cm, 2 A, B = 1,5 T según y",
   img=["regular-p5"], guia=("../unidad-07/index.html", "Unidad VII"), hint="La corriente baja por el lado derecho: sentido horario.",
   pasos=[r"<b>a)</b> \(\mu = NI\pi R^2 = 100\cdot2\cdot\pi\cdot0{,}09 = 56{,}5\) A·m²; horaria → \(\vec\mu = -56{,}5\,\hat k\) A·m².",
          r"<b>b)</b> \(\vec\tau = (-56{,}5\,\hat k)\times(1{,}5\,\hat\jmath) = +84{,}8\,\hat\imath\) N·m."],
   resp=r"\(\vec\mu = -56{,}5\,\hat k\) A·m² · \(\vec\tau = 84{,}8\,\hat\imath\) N·m"),
  dict(id="p10-2026", ex="p26", num="Problema 4", tit="2º parcial 2026 · espira de 6 × 4 cm con 10 A a 30° de B = 0,8 T",
   img=["p26-4"], guia=("../unidad-07/index.html", "Unidad VII"), hint="Los lados a quedan perpendiculares a B; los lados b reciben fuerzas que se anulan.",
   pasos=[r"<b>a)</b> En cada lado a: \(F = IaB = 10\cdot0{,}06\cdot0{,}8 = 0{,}48\) N, iguales y opuestas en los dos lados (forman una cupla).",
          r"<b>b)</b> \(\mu = IA = 10\cdot0{,}06\cdot0{,}04 = 0{,}024\) A·m².",
          r"<b>Torque:</b> la espira está a 30° de B, así que \(\vec\mu\) está a 60°: \(\tau = \mu B\operatorname{sen}60° = 0{,}024\cdot0{,}8\cdot0{,}866 = 1{,}66\times10^{-2}\) N·m. Mismo resultado con la cupla: \(F\cdot b\cos30°\)."],
   resp=r"\(F = 0{,}48\) N en cada lado a · \(\mu = 0{,}024\) A·m² · \(\tau \approx 1{,}7\times10^{-2}\) N·m"),
 ]))

TIPOS.append(dict(id="p11", tit="P11 · Corriente alterna: R, L y C por separado",
 corto="P11 Alterna", veces="1 vez: final libre 2020",
 receta=fml(r"\[\omega = 2\pi f \qquad X_L = \omega L \qquad X_C = \frac{1}{\omega C} \qquad Z = \sqrt{R^2 + (X_L - X_C)^2} \qquad I_{ef} = \frac{V_{ef}}{Z}\]",
  r"\(f\): frecuencia [Hz]; \(\omega\): pulsación [rad/s]", r"\(X_L, X_C\): reactancias inductiva y capacitiva [Ω]; \(L\) [H], \(C\) [F]",
  r"\(Z\): impedancia [Ω]; \(V_{ef}, I_{ef}\): valores eficaces (\(V_{máx} = \sqrt2V_{ef}\))") + r'''
<p class="key">En continua (\(f = 0\)): la bobina ideal es un cortocircuito (\(X_L = 0\)) y el capacitor un circuito abierto (\(X_C \to \infty\)): pasa corriente solo mientras se carga.</p>''',
 probs=[
  dict(id="p11-libre", ex="libre", num="V2 T1 P6", tit="Final libre 2020 · R = 100 Ω, L = 50 mH y C = 100 µF, cada uno a 220 V y 50 Hz",
   img=["libre-p6"], guia=("../unidad-10/index.html", "Unidad X"), hint="Cada circuito tiene un solo elemento: Z es R, X_L o X_C.",
   pasos=[r"<b>ω</b> \(= 2\pi\cdot50 = 314\) rad/s.",
          r"<b>R:</b> \(Z = 100\) Ω, \(I = 2{,}2\) A (en fase).",
          r"<b>L:</b> \(X_L = 314\cdot0{,}05 = 15{,}7\) Ω, \(I = 14{,}0\) A (atrasa 90°).",
          r"<b>C:</b> \(X_C = 1/(314\cdot10^{-4}) = 31{,}8\) Ω, \(I = 6{,}9\) A (adelanta 90°).",
          r"<b>b) Con 220 V de continua:</b> R → 2,2 A igual; L → cortocircuito (solo la limita la protección de la fuente); C → pico de carga y después 0."],
   resp=r"R: 100 Ω, 2,2 A · L: 15,7 Ω, 14 A · C: 31,8 Ω, 6,9 A · en continua: 2,2 A, cortocircuito, 0"),
 ]))

# ---------------------------------------------------------------------------------------------
# Exámenes completos (para simulacro): examen → lista de (id de problema, etiqueta)
# ---------------------------------------------------------------------------------------------
EXAMENES = [
 ("1er parcial práctico 2025", "p1-2025", [("p1-2025", "P1 cargas"), ("p2-2025", "P2 placas"), ("p3-2025", "P3 cobre"), ("p4-2025", "P4 RC"), ("p5-2025", "P5 Kirchhoff")]),
 ("1er parcial práctico 2023 (reparcializado)", "r23", [("p1-2023", "P1 fuerza"), ("p4-2023", "P2 RC"), ("p5-2023", "P3 Kirchhoff"), ("p7-2023", "P4 electrón"), ("p6-2023", "P5 B de 2 cables")]),
 ("2º parcial práctico 2025", "p2-2025", [("p6-2025", "P1 B de 2 cables"), ("p7-2025", "P2 selector"), ("p8-2025", "P3 Faraday"), ("p9-2025", "P4 fuerza entre cables"), ("p10-2025", "P5 torque")]),
 ("2º parcial práctico mayo 2026", "p26", [("p5-2026", "P1 mallas"), ("p6-2026sq", "P2 espira cuadrada"), ("p6-2026tor", "P3 toroide"), ("p10-2026", "P4 torque"), ("p8-2026", "P5 espira que gira")]),
 ("Final libre 2020 (versión 2)", "libre", [("p1-libre", "P2 cargas"), ("p2-libre", "P3 capacitor"), ("p3-libre", "P4 cobre"), ("p10-libre", "P5 torque"), ("p11-libre", "P6 alterna")]),
 ("Final regular 2020 (versión 2)", "regular", [("p1-regular", "P2 cargas"), ("p2-libre", "P3 capacitor (igual al libre)"), ("p3-libre", "P4 cobre (igual al libre)"), ("p10-regular", "P5 torque")]),
 ("Final 2020 (versión 1)", "v1", [("p1-v1", "P2 carga + campo uniforme"), ("p2-v1", "P3 capacitor conectado"), ("p5-v1", "P4 serie-paralelo"), ("p8-v1", "P5 espira que atraviesa B"), ("p6-v1sol", "P6 solenoides")]),
 ("Final de septiembre 2020 (4 versiones)", "s09", [("p6-s09v1", "v1/v3 P1 dos cables"), ("p7-s09", "P2 selector"), ("p4-s09v1", "v1 P3 RC"), ("p6-s09v2", "v2 P1 B = 0"), ("p6-s09v2b", "v2 P2 carga girando"), ("p4-s09v2", "v2 P3 RC"), ("p5-s09v3", "v3 P3 mallas"), ("p6-s09v4", "v4 P1 B en 3D"), ("p4-s09v4", "v4 P2 RC")]),
 ("Final 24/11/2022 (1er turno)", "f22", [("p1-2022", "P1 fuerza y energía"), ("p1-esfera", "P2 esfera colgada"), ("p5-2022", "P3 Wheatstone"), ("p4-2022", "P4 RC")]),
]

# ---------------------------------------------------------------------------------------------
# Otras comisiones y años: página completa + respuestas cortas
# ---------------------------------------------------------------------------------------------
OTROS = [
 dict(id="o-2014", tit="2º parcial práctico 2014 · tema B (Maglione)", img="2014-2p-tema-b", src="f22",
  resp=[r"<b>I.</b> 8 Ω + (16 ∥ (10 + 6)) = 16 Ω entre A y B, en paralelo con 14 Ω: 7,47 Ω. \(R_{eq} = 4 + 12 + 7{,}47 = 23{,}5\) Ω, \(I = 1{,}70\) A. 1) \(P_{16} = 2{,}53\) W. 2) \(V_{AB} = 12{,}7\) V.",
        r"<b>II.</b> (con \(R = 8\times10^6\) Ω) 3) \(Q_{máx} = C\varepsilon = 60\ \mu\)C, \(I_{máx} = \varepsilon/R = 1{,}5\ \mu\)A. 4) \(P(t) = \dfrac{\varepsilon^2}{R}e^{-t/RC}\); de la energía total \(C\varepsilon^2\), la mitad queda en C y la mitad se disipa en R.",
        r"<b>III.</b> (O a 0,5 m de I1 y de I2, I3 a 1 m; I1 baja, I2 e I3 suben) 5) los tres campos salen del plano: \(B = 2\times10^{-7}(3/0{,}5 + 5/0{,}5 + 5/1) = 4{,}2\times10^{-6}\) T. 6) Sobre 2: 1 la repele (3×10⁻⁶ N/m) y 3 la atrae (10⁻⁵ N/m), las dos hacia 3: \(1{,}3\times10^{-5}\) N/m.",
        r"<b>IV.</b> 7) \(D = 2(r_a - r_b) = \dfrac{2v(m_a - m_b)}{qB}\). 8) Una carga negativa gira hacia el otro lado; la fuerza siempre apunta al centro.",
        r"<b>V.</b> 9) \(\varepsilon = \pi r^2\,dB/dt = \pi\cdot0{,}01\cdot0{,}1 = 3{,}1\times10^{-3}\) V. 10) \(I = 1{,}6\) mA, antihoraria vista por el lector (refuerza el campo que disminuye)."]),
 dict(id="o-2024", tit="1er parcial 2024 · comisión 1.5, tema X (problemas literales)", img="2024-1p-tema-x", src="f22",
  resp=[r"<b>P1.</b> \(q_2 = \dfrac{q_1 d^2}{2\sqrt2\,l^2}\), del mismo signo que \(q_1\) (la componente horizontal de la fuerza de \(q_1\) lleva \(\cos45°\)).",
        r"<b>P3.</b> \(C_{eq} = C_1/2\) (según la corrección de la foto).", r"<b>P2 y P4:</b> sin resolución verificada; son de otra comisión y con otro estilo (literal)."]),
 dict(id="o-2020a", tit="2º parcial 2020 · grupo 3.1", img="2020-2p-grupo31", src="v1",
  resp=[r"<b>1.</b> Recto: \(\mu_0I/2\pi R = 1{,}56\times10^{-2}\) T; espira: \(\mu_0I/2R = 4{,}90\times10^{-2}\) T; los dos entrantes: \(B = 6{,}5\times10^{-2}\) T, entrante.",
        r"<b>2.</b> \(r = mv/|q|B = 1{,}2\times10^5\) m; con q negativa gira hacia abajo (horario). Con 3B hace falta 3v = \(6\times10^7\) m/s. El cuarto de vuelta \(T/4 = \pi m/2|q|B\) no depende de v: tarda más con el campo más chico (9,4 ms contra 3,1 ms).",
        r"<b>3.</b> Si las dos barras bajan con v: AC corta las líneas, \(\varepsilon = BLv = 7{,}8\) V, A a mayor potencial; DF se mueve a lo largo de sí misma: \(\varepsilon = 0\)."]),
 dict(id="o-2020b", tit="2º parcial 2020 · comisión 3.4, tema 1", img="2020-2p-com34-t1", src="v1",
  resp=[r"<b>1.</b> \(F = qvB = 6{,}8\times10^{-14}\) N (las dos); \(r_1 = 0{,}110\) m, \(r_2 = 0{,}147\) m; giran para lados opuestos: separación \(2r_1 + 2r_2 + 1\) cm \(= 0{,}525\) m.",
        r"<b>2.</b> AB: \(F = 15\cdot0{,}2\cdot2{,}5\operatorname{sen}45° = 5{,}3\) N (entrante); BD: \(15\cdot0{,}283\cdot2{,}5 = 10{,}6\) N (saliente); A→C total: 0 (el tramo equivalente AC es paralelo a B).",
        r"<b>3.</b> \(I = 30/5 = 6\) A; \(T = mg = 0{,}98\) N sin corriente y 1,48 N con corriente; \(B = \Delta T/IL = 0{,}5/(6\cdot0{,}1) = 0{,}83\) T, perpendicular al plano de la espira y con el sentido que hace que \(I\vec l\times\vec B\) apunte hacia abajo en AB."]),
 dict(id="o-2020c", tit="2º parcial 2020 · comisión 3.4, tema 3", img="2020-2p-com34-t3", src="v1",
  resp=[r"<b>1.</b> Igual que el problema 2 del tema 1 (alambre en Z).", r"<b>2a.</b> \(B_1 = \mu_0I_1/2\pi L = 6{,}7\times10^{-5}\) T. La b) depende de la geometría del arco: sin resolución verificada.",
        r"<b>3.</b> \(B = \mu_0 n i = 7{,}5\times10^{-2}\operatorname{sen}(50\pi t)\) T; el flujo es solo por la sección del solenoide: \(\Phi = 2{,}1\times10^{-4}\operatorname{sen}(50\pi t)\) Wb; \(\varepsilon = -3{,}3\times10^{-2}\cos(50\pi t)\) V."]),
 dict(id="o-2020d", tit="2º parcial 2020 · problemas literales (plano inclinado, cargas que se cruzan, cuadrado de corrientes)", img="2020-2p-com-a-p1", img2="2020-2p-com-a-p2", src="v1",
  resp=[r"<b>1.</b> B vertical: \(ILB\cos\theta = Mg\operatorname{sen}\theta \Rightarrow I = \dfrac{Mg\tan\theta}{LB}\). Con B al revés, la corriente al revés. Con B horizontal ⟂ al alambre la fuerza es vertical: \(I = Mg/LB\).",
        r"<b>2.</b> \(F_e = kq_1q_2/r^2\), \(F_m = \dfrac{\mu_0 q_1q_2v^2}{4\pi r^2}\); \(F_m/F_e = v^2/c^2 \ll 1\): domina la eléctrica.",
        r"<b>3.</b> a) todas ⊗: \(B = 0\); b) diagonales iguales: \(B = 0\); c) dos ⊗ arriba y dos ⊙ abajo: \(B = 2\mu_0I/\pi L\), paralelo a las filas. Circulación: a) \(4\mu_0I\), b) 0, c) 0.",
        r"<b>Problema 2 (dos conductores, I y 4I):</b> corrientes del mismo sentido; B = 0 en una recta a \(d/5\) del de menor corriente. \(F/l = \dfrac{\mu_0\,4I^2}{2\pi d}\), de atracción. \(\oint\vec B\cdot d\vec l = 5\mu_0I\)."]),
]
