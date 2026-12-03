# Filminas en grande dentro de la teoría de la Unidad III (ver esqueleto/add_filminas.py).
CARPETA = "media/filminas"

FILMINAS = [
    # Tema 1
    ("fil3-faraday", "h4:2. El experimento de Faraday", [109, 110, 111], "Los tres pasos: la esfera cargada entra sin tocar e induce cargas; toca el fondo y toda su carga pasa al exterior del balde."),
    ("fil3-faraday-mod", "antes:<p>¿Hasta cuándo se puede repetir?", [112], "Versión moderna: si Gauss es correcta, el electrómetro entre las dos esferas nunca detecta carga."),
    ("fil3-vdg", "h4:3. El generador electrostático", [113], "Van de Graaff: la banda sube carga al interior de la esfera hueca y la carga se va sola a la superficie exterior."),
    ("fil3-jaula", "h4:4. La jaula de Faraday", [114], "Caja conductora en un campo uniforme: las cargas inducidas anulan el campo adentro y las líneas llegan perpendiculares."),
    # Tema 2
    ("fil3-cap", "h4:1. Qué es un capacitor", [115], "Dos conductores con cargas opuestas, los símbolos del circuito y la definición de capacidad."),
    ("fil3-plano", "h4:2. Capacitor plano", [116], "Capacitor plano: campo uniforme entre placas, \\(V = Ed\\) y \\(C = \\varepsilon_0A/d\\)."),
    ("fil3-esf", "h4:3. Capacitor esférico", [117], "La gaussiana entre las dos esferas, la integral del campo y la capacidad."),
    ("fil3-cil", "h4:4. Capacitor cilíndrico", [118], "Gaussiana cilíndrica, diferencia de potencial logarítmica y capacidad por unidad de largo."),
    ("fil3-serie", "h4:5. Conexión en serie", [119], "Serie: misma carga en todos, las tensiones se suman."),
    ("fil3-paralelo", "h4:6. Conexión en paralelo", [120], "Paralelo: misma tensión, las cargas se suman."),
    ("fil3-mixta", "h4:7. Redes mixtas", [121], "La red mixta de la clase reducida paso a paso hasta un único capacitor de 6 µF."),
    # Tema 3
    ("fil3-U", "h4:1. El trabajo de cargarlo", [122], "Trabajo para cargar el capacitor y las tres formas de la energía."),
    ("fil3-u", "h4:2. Dónde está la energía", [123], "De la energía del capacitor plano a la densidad de energía \\(u = \\tfrac12\\varepsilon_0E^2\\)."),
    ("fil3-Uesf", "h4:3. Ejemplo resuelto", [124], "El capacitor esférico: con \\(Q^2/2C\\) y integrando la densidad de energía da lo mismo."),
    # Tema 4
    ("fil3-K", "h4:1. Qué es un dieléctrico", [126, 127], "Para qué se usa un dieléctrico, cómo se arma un capacitor enrollado y la tabla de \\(K\\)."),
    ("fil3-faraday-K", "h4:2. El experimento de Faraday con el capacitor", [128], "Capacitor cargado y desconectado: al meter el dieléctrico, el electrómetro marca menos tensión."),
    ("fil3-sigmai", "h4:3. Por qué baja el campo", [129], "Las cargas inducidas en las caras del dieléctrico reducen el campo: \\(\\sigma_i = \\sigma(1 - 1/K)\\)."),
    ("fil3-eps", "h4:4. Permitividad absoluta", [130], "Con \\(\\varepsilon = K\\varepsilon_0\\) todas las fórmulas del vacío siguen valiendo."),
    ("fil3-dos-exp", "h4:5. Desconectado o conectado", [131, 132], "Los dos experimentos: desconectado (\\(Q\\) constante) y conectado (\\(V\\) constante)."),
    ("fil3-ruptura", "h4:6. Rigidez dieléctrica", [133], "Rigidez dieléctrica del aire y de algunos plásticos."),
    ("fil3-molec", "h4:1. El modelo molecular", [134], "Moléculas polares que se orientan y no polares que se vuelven dipolos inducidos."),
    ("fil3-P", "h4:2. El vector polarización", [135], "El vector \\(\\vec P\\): suma de momentos dipolares por volumen, con módulo \\(\\sigma_i\\)."),
    ("fil3-D", "h4:3. Ley de Gauss generalizada", [136, 137, 138], "Gauss sin y con dieléctrico, paso a paso hasta el vector desplazamiento \\(\\vec D = \\varepsilon_0\\vec E + \\vec P\\)."),
    ("fil3-EPD", "h4:4. Las relaciones entre los tres vectores", [139, 140], "El campo con dieléctrico \\(E = \\sigma/\\varepsilon\\) y la polarización \\(P = \\varepsilon_0\\chi_rE\\)."),
]
