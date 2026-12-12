# Filminas en grande dentro de la teoría de la Unidad V (ver esqueleto/add_filminas.py).
CARPETA = "media/filminas"

FILMINAS = [
    # Tema 1
    ("fil5-serie", "h4:1. Resistores en serie", [166], "Resistores en serie: las caídas se suman y \\(R_{eq} = R_1 + R_2 + R_3\\), mayor que cualquiera."),
    ("fil5-paralelo", "h4:2. Resistores en paralelo", [167], "Resistores en paralelo: las corrientes se suman y \\(1/R_{eq} = \\sum 1/R_i\\), menor que cualquiera."),
    ("fil5-mixto", "h4:3. Circuitos mixtos", [168], "El ejemplo de 18 V reducido paso a paso (a → d) y vuelto hacia atrás (e → f) con las corrientes de cada resistencia."),
    ("fil5-defs", "h4:4. Nudos, ramas", [169], "Nudo, rama y malla en un circuito de dos fuentes; corrientes de sentido arbitrario; \\(N - 1\\) ecuaciones de nudo."),
    ("fil5-reglas", "h4:5. Las dos reglas", [170], "Las dos reglas, la analogía con las tuberías de agua y la convención de signos para fem y resistencias."),
    ("fil5-ejemplo", "h4:6. Convención de signos", [171, 172, 173], "El ejemplo completo: ecuación de nudo, las dos mallas recorridas en sentido antihorario y el sistema de 3 ecuaciones."),
    # Tema 2
    ("fil5-galv", "h4:1. Galvanómetro", [174], "Galvanómetro de d'Arsonval: imán permanente, bobina móvil, resorte y aguja."),
    ("fil5-amp", "h4:2. Amperímetro", [175], "Ampliación de escala del amperímetro: shunt en paralelo, \\(I_{fs}R_c = (I_a - I_{fs})R_{sh}\\) y la potencia del shunt."),
    ("fil5-volt", "h4:3. Voltímetro", [176], "Ampliación de escala del voltímetro: \\(R_s\\) en serie, \\(V_{ab} = I_{fs}(R_c + R_s)\\) y la potencia de \\(R_s\\)."),
    ("fil5-va", "h4:4. Medir R", [177], "Las dos formas de conectar voltímetro y amperímetro para medir \\(R\\), y qué mide de más cada una."),
    ("fil5-ohm", "h4:5. Óhmetro", [178], "Óhmetro de bobina móvil: ajuste del cero con \\(R_s\\) y lectura directa."),
    ("fil5-pot", "h4:6. Circuito potenciométrico", [179], "Los dos equilibrios (A con la patrón, B con la incógnita) y \\(\\varepsilon_2 = I R'_{cb}\\)."),
    ("fil5-wh", "h4:7. Puente de Wheatstone", [180], "Puente equilibrado: \\(V_{ac} = V_{ad}\\), \\(V_{cb} = V_{db}\\) y \\(R_4 = R_2R_3/R_1\\)."),
    ("fil5-hilo", "h4:8. Puente de hilo", [181], "Puente de hilo: los brazos son tramos de un hilo uniforme y \\(R_x = R_0\\,x/(L - x)\\)."),
    # Tema 3
    ("fil5-carga", "h4:1. Proceso de carga", [182, 183, 184, 185], "Del interruptor abierto a la solución: Kirchhoff, la ecuación diferencial, la separación de variables y \\(q(t)\\), \\(i(t)\\)."),
    ("fil5-tau", "h4:2. Constante de tiempo", [186, 187], "Gráficos de \\(q(t)\\) e \\(i(t)\\), el 63 % y el 37 %, y la determinación experimental de \\(\\tau\\) con la tangente en el origen."),
    ("fil5-desc", "h4:3. Proceso de descarga", [188, 189, 190, 191], "Descarga: planteo, integración, corriente en sentido contrario y gráficos."),
    ("fil5-energia", "h4:4. Energía en el proceso de carga", [192, 193, 194, 195], "Balance de potencias y las tres integrales: \\(C\\varepsilon^2\\) de la batería, la mitad al resistor y la mitad al capacitor."),
]
