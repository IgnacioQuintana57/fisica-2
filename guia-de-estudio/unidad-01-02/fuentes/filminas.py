# Filminas en grande dentro de la teoría de las Unidades I y II.
# Se aplica con:
#   python3 guia-de-estudio/esqueleto/add_filminas.py guia-de-estudio/unidad-01-02/index.html guia-de-estudio/unidad-01-02/fuentes/filminas.py
# (y también sobre fuentes/u1/tN.html y fuentes/u2/tN.html, para que un rearmado las conserve).
#
# Cada entrada: (clave, ancla, filminas, epígrafe)
#   ancla "h4:texto"      → dentro del subtítulo que empieza con ese texto, después de la primera fórmula
#                           (su "¿Qué es cada letra?") o, si no hay, del primer párrafo.
#   ancla "h3:texto"      → lo mismo, para un <h3> sin subtítulos.
#   ancla "antes:texto"   → justo antes de la línea que contiene ese texto.

CARPETA = "media/filminas"

FILMINAS = [
    # Tema 1
    ("fil-atomo", "h4:1. De dónde sale la carga", [18, 19], "El átomo de litio: neutro, ion positivo (le falta un electrón) e ion negativo (le sobra uno)."),
    ("fil-conserv", "h4:2. Dos propiedades de la carga", [20], "Conservación y cuantización: \\(Q = Ne\\)."),
    ("fil-cargar", "h4:3. Conductores, aislantes", [21, 24, 25], "Carga por contacto y carga por inducción paso a paso: la varilla separa las cargas, la tierra se lleva los electrones, se corta la tierra y recién después se saca la varilla."),
    ("fil-coulomb", "h4:4. La ley de Coulomb", [26, 28, 27], "La ley, los valores de \\(k\\) y \\(\\varepsilon_0\\), el par acción-reacción y la balanza de torsión con la que Coulomb la midió."),
    ("fil-superp", "h4:5. La fuerza es un vector", [29], "Superposición con números: se descompone cada fuerza y se suman las componentes."),
    # Tema 2
    ("fil-campo-def", "h4:1. La idea: la carga", [30, 31], "De la fuerza entre dos cuerpos al campo: se saca B y queda en P la «disposición» a empujar; se mide con una carga de prueba positiva."),
    ("fil-campo-punt", "h4:2. El campo de una carga puntual", [33, 34, 37], "Carga positiva: el campo sale. Carga negativa: entra. Y el dibujo de los vectores alrededor de cada una."),
    ("fil-campo-F", "h4:3. Del campo a la fuerza", [35], "\\(\\vec F = q_0\\vec E\\): misma dirección que el campo si la carga es positiva, opuesta si es negativa."),
    ("fil-campo-ej", "h4:4. Cómo calcular el campo", [38, 39], "El ejemplo de la clase resuelto con el versor, y la superposición de dos campos en un punto."),
    ("fil-lineas", "h4:5. Líneas de campo", [57, 58], "Líneas de una carga sola, de un dipolo y de dos cargas iguales: más juntas donde el campo es más intenso."),
    ("fil-dipolo-p", "antes:<p><b>El campo que crea un dipolo</b>", [42, 41], "La molécula de agua como dipolo (\\(\\vec p\\) va de − a +) y el campo de un dipolo calculado por superposición."),
    ("fil-dipolo-tau", "antes:<p>La energía \\(U\\) te dice qué posiciones", [43, 45], "Fuerza neta nula pero par de torsión \\(\\vec\\tau = \\vec p\\times\\vec E\\), y la energía \\(U = -\\vec p\\cdot\\vec E\\)."),
    ("fil-anillo", "antes:<div class=\"deriv\"><b>Demostración · anillo", [47, 48], "Anillo: las componentes \\(dE_y\\) se cancelan de a pares y solo se suman las \\(dE_x\\)."),
    ("fil-hilo", "antes:<div class=\"deriv\"><b>Demostración · hilo", [49, 51, 52], "Línea finita de largo \\(2a\\) y el límite \\(a\\to\\infty\\) que da el hilo infinito."),
    ("fil-disco", "antes:<div class=\"deriv\"><b>Demostración · disco", [53, 54, 55], "Disco armado con anillos, el límite \\(R\\to\\infty\\) que da el plano y las dos láminas con cargas opuestas."),
    # Tema 3
    ("fil-flujo", "h4:1. Qué es el flujo", [59, 60, 61], "Flujo a través de una superficie plana: de frente (\\(EA\\)), inclinada (\\(EA\\cos\\phi\\)) y de canto (cero); y la integral general."),
    ("fil-gauss-origen", "h4:2. De dónde sale la ley de Gauss", [62, 63], "El flujo de una carga puntual no depende del radio de la esfera ni de la forma de la superficie."),
    ("fil-gauss-enun", "h4:3. El enunciado", [64, 65], "Gauss con carga positiva (flujo saliente) y negativa (flujo entrante)."),
    ("fil-g-esfcond", "h4:a) Esfera conductora", [66], "Esfera conductora: \\(E = 0\\) adentro y \\(kq/r^2\\) afuera, con el gráfico \\(E(r)\\)."),
    ("fil-g-esfnocond", "h4:b) Esfera no conductora", [67], "Esfera no conductora: la carga encerrada crece con \\(r^3\\), el campo crece lineal hasta \\(R\\) y después cae."),
    ("fil-g-hilo", "h4:c) Hilo infinito", [68], "Gaussiana cilíndrica: por las tapas no hay flujo, todo sale por el costado."),
    ("fil-g-lamina", "h4:d) Lámina infinita", [69], "Lámina: el cilindro atraviesa el plano y el flujo sale por las dos tapas, \\(2EA = \\sigma A/\\varepsilon_0\\)."),
    ("fil-g-placas", "h3:Plano aislante, plano conductor", [70], "Placas paralelas con cargas opuestas: afuera los campos se cancelan, entre las placas se suman, \\(E = \\sigma/\\varepsilon_0\\)."),
    # Tema 4
    ("fil-U-trabajo", "h4:1. Trabajo y fuerzas conservativas", [75], "Trabajo de una fuerza, trabajo de una fuerza conservativa (\\(-\\Delta U\\)) y conservación de la energía."),
    ("fil-U-grav", "h4:2. La analogía con la gravedad", [76, 77], "El mismo dibujo dos veces: una pelota en el campo gravitatorio y una carga en un campo eléctrico uniforme. El trabajo no depende del camino."),
    ("fil-U-casos", "h4:3. En un campo uniforme", [78, 79, 80, 81, 82], "Los cuatro casos (carga positiva o negativa, a favor o en contra del campo) y la regla general."),
    ("fil-U-dos", "h4:4. Dos cargas puntuales", [83, 84, 85, 86], "Trabajo radial y por un camino cualquiera (da lo mismo), y la curva \\(U(r)\\) para cargas del mismo signo y de signo opuesto."),
    ("fil-U-varias", "h4:5. Varias cargas", [87], "Una carga frente a varias, y la energía de todo el conjunto sumando por pares."),
    ("fil-V-def", "h4:1. Definición: energía por unidad de carga", [89], "Potencial, diferencia de potencial y su relación con el campo: \\(V_a - V_b = \\int_a^b \\vec E\\cdot d\\vec l\\)."),
    ("fil-V-punt", "h4:3. Potencial de una carga puntual", [90], "Potencial de una carga y de un conjunto: suma de escalares."),
    ("fil-V-distrib", "h4:4. Distribuciones continuas", [91, 92, 94, 95, 96, 97], "Los casos del programa: línea infinita, anillo, esfera conductora (con los gráficos \\(E(r)\\) y \\(V(r)\\)) y esfera no conductora."),
    # Tema 5
    ("fil-equi-carga", "h4:1. Qué es una equipotencial", [98], "Equipotenciales (celeste) y líneas de campo (rojo) de una carga sola: esferas, siempre perpendiculares."),
    ("fil-equi-config", "h4:2. Las configuraciones", [99, 100, 101], "Dipolo, dos cargas iguales y carga frente a un conductor plano."),
    ("fil-equi-cond", "h4:3. Un conductor en equilibrio", [102, 103], "Por qué el campo no puede tener componente tangencial en la superficie de un conductor, y la cavidad vacía dentro de un conductor."),
    ("fil-grad-1d", "h4:1. La idea en una dimensión", [104], "De \\(V_a - V_b = \\int \\vec E\\cdot d\\vec l\\) a \\(E_x = -\\partial V/\\partial x\\)."),
    ("fil-grad-3d", "h4:2. En tres dimensiones", [105], "\\(\\vec E = -\\nabla V\\) con el operador nabla."),
    ("fil-grad-anillo", "h4:4. Aplicaciones del programa", [106], "Aplicación: del potencial del anillo sale su campo derivando."),
]
