# Filminas en grande dentro de la teoría de la Unidad VI (ver esqueleto/add_filminas.py).
CARPETA = "media/filminas"

FILMINAS = [
    # Tema 1
    ("fil6-imanes", "h4:1. Fuentes del campo", [199, 202], "Las cuatro fuentes del campo magnético, y las líneas de un imán: cerradas, tangentes a \\(\\vec B\\), de N a S por afuera."),
    ("fil6-carga", "h4:2. Campo de una carga", [204, 205], "Campo de una carga en movimiento: \\(\\vec B = \\frac{\\mu_0}{4\\pi}\\frac{q\\vec v\\times\\hat r}{r^2}\\), nulo sobre la línea del movimiento; las líneas son circunferencias."),
    ("fil6-biot", "h4:3. Ley de Biot-Savart", [206, 208], "Elemento de corriente y la deducción con \\(dQ = nqA\\,dl\\): \\(nqv_dA = I\\) lleva a la ley de Biot-Savart (1819)."),
    ("fil6-recto", "h4:4. Conductor rectilíneo", [209, 210, 211], "Tramo de largo \\(2a\\), integral por tablas y el límite \\(a \\to \\infty\\): \\(B = \\mu_0I/2\\pi x\\). Regla de la mano derecha, puntos y cruces."),
    ("fil6-espira", "h4:6. Espira circular", [212, 213, 214], "Espira sobre su eje: las componentes transversales se cancelan de a pares y queda \\(B_x = \\mu_0Ia^2/2(x^2 + a^2)^{3/2}\\). Sentido con la mano derecha."),
    ("fil6-bobina", "h4:7. Bobina circular plana", [216], "Bobina plana: \\(N\\) veces la espira, máximo \\(\\mu_0NI/2a\\) en el centro, y el gráfico de \\(B(x)\\) en forma de campana."),
    # Tema 2
    ("fil6-sol", "h4:1. Qué es un solenoide", [217, 224], "Solenoide: \\(N\\), \\(L\\) y \\(R\\); las líneas adentro casi paralelas al eje y afuera muy abiertas."),
    ("fil6-sol-ded", "h4:2. Deducción por Biot-Savart", [218, 219, 220, 221], "La deducción completa: la rodaja \\(dx\\), el diferencial de segundo orden, el cambio de variable a \\(\\varphi\\) y el resultado con \\(\\cos\\varphi_2 - \\cos\\varphi_1\\)."),
    ("fil6-sol-ce", "h4:3. Campo en el centro", [222, 223], "Centro y extremos de un solenoide cualquiera, y cómo varía \\(B\\) a lo largo del eje."),
    ("fil6-sol-largo", "h4:4. Solenoide largo (", [225], "Solenoide largo (\\(R \\ll L\\)): \\(\\mu_0Ni/L\\) en el centro y la mitad en los extremos."),
    ("fil6-sol-corto", "h4:5. Solenoide corto", [226], "Solenoide corto (\\(L \\ll R\\)): el \\(L\\) se cancela y queda \\(\\mu_0Ni/2R\\), el de la bobina plana."),
    # Tema 3
    ("fil6-amp", "h4:1. Enunciado y corriente", [227], "Ley de Ampère (1826): circulación de \\(\\vec B\\) = \\(\\mu_0I_{\\text{enc}}\\), con el signo de cada corriente por la mano derecha."),
    ("fil6-amp-cond", "h4:2. Conductor rectilíneo", [228, 229, 230], "Conductor recto: \\(B\\,2\\pi r = \\mu_0I\\); recorrido al revés da \\(-\\mu_0I\\); un camino que no lo rodea da cero."),
    ("fil6-amp-int", "h4:3. Interior del conductor", [231, 232], "Interior con \\(J = I/\\pi R^2\\): \\(B = \\mu_0Ir/2\\pi R^2\\), y el gráfico de \\(B(r)\\): recta hasta \\(R\\) y después \\(1/r\\)."),
    ("fil6-amp-sol", "h4:4. Solenoide largo por", [233, 234, 235], "Solenoide largo con el rectángulo \\(abcd\\): solo cuenta el lado de adentro, \\(I_{\\text{enc}} = nLI\\) y \\(B = \\mu_0nI\\)."),
    ("fil6-toro", "h4:5. Solenoide toroidal", [236], "Toroide con las tres trayectorias: campo confinado en el bobinado, \\(B = \\mu_0NI/2\\pi r\\), cero en el agujero y afuera."),
]
