# Autoevaluación de la Unidad X (ver esqueleto/add_autoeval.py). No cambiar los "id" una vez publicados.

NS = "u10"
TITULO = "Autoevaluación de la Unidad X"
LEAD = ("<b>Tarjetas</b> para memorizar, <b>verdadero o falso</b> como en el teórico, <b>múltiple opción</b> con cuentas cortas, "
        "<b>completar</b> y <b>relacionar</b>. Lo que respondés queda guardado; con «Solo las que erré» repasás lo que falló.")
NOTA = ("El preguntero de parciales no tiene preguntas de corriente alterna: las de acá están armadas con la clase de Lazarte, "
        "el P6 del final libre 2020 y las respuestas del cuadernillo.")

TEMAS = {"1": "Fasores, R, L y C", "2": "RLC, resonancia y potencia"}

TARJETAS = [
    dict(id="c-fasor", t=1, q="Fasor",
         a=r"Vector que gira con ω en sentido antihorario; su largo es la amplitud y su proyección, el valor instantáneo. Multiplicar por \(j\) = girar 90° adelante."),
    dict(id="c-eficaz", t=1, q="Valor eficaz",
         a=r"\(V_{ef} = V/\sqrt2\): la continua que produce el mismo calor en una R. Red: 220 V eficaces, 311 V máximos, 50 Hz. El valor medio es cero."),
    dict(id="c-R", t=1, q="Resistor en alterna",
         a=r"\(V_R = IR\), tensión y corriente en fase. No depende de la frecuencia."),
    dict(id="c-L", t=1, q="Inductor en alterna",
         a=r"\(X_L = \omega L\), la tensión adelanta 90°. Crece con ω; en continua es un cable."),
    dict(id="c-C", t=1, q="Capacitor en alterna",
         a=r"\(X_C = 1/\omega C\), la tensión atrasa 90°. Baja con ω; en continua es un circuito abierto."),
    dict(id="c-Z", t=2, q="Impedancia RLC serie",
         a=r"\(\vec Z = R + j(X_L - X_C)\); \(|Z| = \sqrt{R^2 + (X_L - X_C)^2}\); \(\varphi = \operatorname{arctg}[(X_L - X_C)/R]\); \(I = V/|Z|\)."),
    dict(id="c-Y", t=2, q="Admitancia RLC paralelo",
         a=r"\(\vec Y = 1/\vec Z = G + j(\omega C - 1/\omega L)\) [S]. Misma tensión en las ramas; \(I = V|Y|\)."),
    dict(id="c-res", t=2, q="Resonancia",
         a=r"\(X_L = X_C\): \(\omega_0 = 1/\sqrt{LC}\). Serie: Z = R mínima, corriente máxima, en fase. Paralelo: corriente de la fuente mínima."),
    dict(id="c-pot", t=2, q="Potencia media",
         a=r"\(P = V_{ef}I_{ef}\cos\varphi = I_{ef}^2R\); \(\cos\varphi = R/|Z|\). L y C puros: P media = 0."),
    dict(id="c-triang", t=2, q="Triángulo de potencias",
         a=r"Activa \(P = VI\cos\varphi\) [W], reactiva \(Q = VI\operatorname{sen}\varphi\) [VAR], aparente \(S = VI\) [VA], \(S^2 = P^2 + Q^2\)."),
]

VF = [
    dict(id="v-media", t=1, v=True, q="El valor medio de una tensión senoidal en un período es cero.",
         e="Es simétrica respecto del eje del tiempo."),
    dict(id="v-eficaz", t=1, v=False, q="Los 220 V de la red domiciliaria son el valor máximo de la tensión.",
         e="Son eficaces; el máximo es \\(220\\sqrt2 = 311\\) V."),
    dict(id="v-L-adelanta", t=1, v=True, q="En un inductor puro la tensión adelanta 90° a la corriente.",
         e="\\(v_L = L\\,di/dt\\): derivar un coseno lo adelanta 90°."),
    dict(id="v-C-adelanta", t=1, v=False, q="En un capacitor puro la tensión adelanta 90° a la corriente.",
         e="Atrasa 90° (es la corriente la que adelanta)."),
    dict(id="v-XL-f", t=1, v=False, q="La reactancia inductiva disminuye al aumentar la frecuencia.",
         e="\\(X_L = \\omega L\\) aumenta. La que disminuye es \\(X_C\\)."),
    dict(id="v-C-dc", t=1, v=True, q="En continua y en régimen permanente, por un capacitor no circula corriente.",
         e="\\(X_C\\to\\infty\\): es un circuito abierto (solo hay corriente mientras se carga)."),
    dict(id="v-suma", t=2, v=False, q="En un RLC serie, la suma de las amplitudes de tensión de R, L y C es igual a la amplitud de la fuente.",
         e="Están desfasadas: \\(V^2 = V_R^2 + (V_L - V_C)^2\\). \\(V_L\\) puede ser mayor que la fuente."),
    dict(id="v-res-R", t=2, v=True, q="En resonancia, un RLC serie se comporta como una resistencia pura.",
         e="\\(X_L = X_C\\): \\(\\vec Z = R\\) y la corriente está en fase con la tensión."),
    dict(id="v-res-paralelo", t=2, v=False, q="En un RLC paralelo en resonancia la corriente que entrega la fuente es máxima.",
         e="Es mínima (\\(V/R\\)); la máxima es en el serie."),
    dict(id="v-pot-L", t=2, v=True, q="Un inductor ideal en alterna no consume potencia media.",
         e="\\(\\varphi = 90°\\), \\(\\cos\\varphi = 0\\): guarda energía y la devuelve."),
    dict(id="v-fp", t=2, v=False, q="Un factor de potencia bajo es conveniente porque reduce la corriente en la línea.",
         e="Al revés: para la misma potencia útil hace falta más corriente y hay más pérdidas \\(I^2R\\). Se corrige con capacitores."),
]

MO = [
    dict(id="m-XL", t=1, q="Un inductor de 50 mH a 50 Hz tiene una reactancia de:",
         ops=["2,5 Ω", "15,7 Ω", "314 Ω", "0,064 Ω"], ok=1, e="\\(\\omega L = 314{,}2\\cdot0{,}05\\) (final libre 2020)."),
    dict(id="m-XC", t=1, q="Un capacitor de 100 µF a 50 Hz conectado a 220 V eficaces deja pasar:",
         ops=["6,9 A", "2,2 A", "0,069 A", "14 A"], ok=0, e="\\(X_C = 31{,}8\\) Ω; \\(220/31{,}8\\) (final libre 2020)."),
    dict(id="m-max", t=1, q="Una tensión de 220 V eficaces tiene un valor máximo de:",
         ops=["156 V", "220 V", "311 V", "440 V"], ok=2, e="\\(220\\sqrt2\\)."),
    dict(id="m-Z", t=2, q="RLC serie con R = 150 Ω, X<sub>L</sub> = 78,5 Ω y X<sub>C</sub> = 1592 Ω. |Z| vale:",
         ops=["1820 Ω", "1520 Ω", "1663 Ω", "150 Ω"], ok=1, e="\\(\\sqrt{150^2 + 1513^2}\\) (cuadernillo 11.2.1)."),
    dict(id="m-f0", t=2, q="Un RLC con L = 10 mH y C = 100 µF resuena a:",
         ops=["1000 rad/s", "100 rad/s", "10⁴ rad/s", "159 rad/s"], ok=0, e="\\(1/\\sqrt{10^{-6}} = 1000\\) rad/s."),
    dict(id="m-fp", t=2, q="R = 20 Ω y |Z| = 40 Ω. El factor de potencia es:",
         ops=["0,25", "0,5", "0,87", "2"], ok=1, e="\\(\\cos\\varphi = R/|Z|\\); \\(\\varphi = 60°\\) (cuadernillo 11.2.2)."),
    dict(id="m-P", t=2, q="Por una R de 10 Ω circula una corriente de 2,77 A eficaces. La potencia media es:",
         ops=["27,7 W", "38,4 W", "76,9 W", "153 W"], ok=2, e="\\(I_{ef}^2R\\)."),
]

COMPLETAR = [
    dict(id="k-reac", t=1, q="La reactancia inductiva es [[0]] y la capacitiva es [[1]].",
         blanks=[dict(ops=["ωL", "1/ωL", "L/ω"], ok=0), dict(ops=["1/ωC", "ωC", "C/ω"], ok=0)]),
    dict(id="k-res", t=2, q="La frecuencia angular de resonancia es [[0]]; en el serie, la impedancia es [[1]].",
         blanks=[dict(ops=["1/√(LC)", "√(LC)", "1/(LC)"], ok=0), dict(ops=["mínima e igual a R", "máxima", "cero"], ok=0)]),
]

RELACIONAR = [
    dict(id="r-fase", t=1, q="Relacioná cada elemento con el desfasaje de su tensión respecto de la corriente.",
         pares=[["Resistor", "en fase"], ["Inductor", "adelanta 90°"], ["Capacitor", "atrasa 90°"]]),
    dict(id="r-pot", t=2, q="Relacioná cada potencia con su unidad.",
         pares=[["Activa P", "W"], ["Reactiva Q", "VAR"], ["Aparente S", "VA"]]),
]
