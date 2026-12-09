# Autoevaluación del laboratorio (ver esqueleto/add_autoeval.py). No cambiar los "id" una vez publicados.

NS = "lab"
TITULO = "Autoevaluación del laboratorio"
LEAD = ("Para el escrito de laboratorio: <b>tarjetas</b> con objetivo y fórmula de cada práctica, <b>verdadero o falso</b> sobre lo que se observa, "
        "<b>múltiple opción</b> con cuentas de los datos de la guía y <b>relacionar</b>. Lo que respondés queda guardado.")
NOTA = "Las preguntas salen de la guía de laboratorios 2025 de la cátedra (objetivos, datos y cuestionarios)."

TEMAS = {"1": "Electrostática", "2": "Capacitores", "3": "Ohm", "4": "Kirchhoff", "5": "Wheatstone", "6": "Potenciométrico",
         "7": "RC", "8": "Faraday", "9": "Tangentes", "10": "Refracción", "11": "Interferencia"}

TARJETAS = [
    dict(id="t-l1", t=1, q="Lab 1 · ¿Cómo se carga un electroscopio por inducción con una varilla positiva?",
         a="Se acerca la varilla sin tocar, se toca el electroscopio con el dedo (suben electrones desde tierra), se saca el dedo y después se aleja la varilla. Queda cargado negativo, opuesto a la varilla, y la varilla no pierde carga."),
    dict(id="t-l1b", t=1, q="Lab 1 · Pasos para cargar el electróforo de Volta",
         a="Frotar el telgopor con lana; apoyar la placa metálica (se induce carga); tocarla con la mano (se va a tierra la carga del mismo signo que el telgopor); sacar la mano; levantar la placa por el mango. Queda con signo opuesto al telgopor."),
    dict(id="t-l2", t=2, q="Lab 2 · Dieléctrico con la fuente conectada y desconectada",
         a=r"Conectado: \(V\) y \(E\) iguales; \(C, Q, U \times K\). Desconectado: \(Q\) igual; \(C\times K\); \(V, E, U \div K\). \(K = E_0/E\)."),
    dict(id="t-l3", t=3, q="Lab 3 · Objetivo, gráfico y qué representa la pendiente",
         a=r"Verificar la ley de Ohm midiendo \(V\) e \(I\) en \(R = 4700\ \Omega\) para distintos \(E\). Gráfico \(V\) en función de \(I\): recta por el origen; la pendiente es \(R\). Material óhmico."),
    dict(id="t-l4", t=4, q="Lab 4 · Las dos reglas de Kirchhoff y qué conservan",
         a=r"Nudos: \(\sum I = 0\) (conservación de la carga). Mallas: \(\sum\varepsilon = \sum IR\) (conservación de la energía). Con \(N\) nudos se usan \(N - 1\) ecuaciones de nudo."),
    dict(id="t-l5", t=5, q="Lab 5 · Condición de equilibrio del puente de Wheatstone",
         a=r"Galvanómetro en cero: \(R_1/R_2 = R_x/R_3\), o sea \(R_x = R_3R_1/R_2\). No depende de la fem."),
    dict(id="t-l6", t=6, q="Lab 6 · ¿Por qué el voltímetro no marca la fem de la pila incógnita y cómo se mide bien?",
         a=r"Porque circula corriente y cae tensión en su resistencia interna. Se ajusta \(R_2\) hasta corriente cero en su rama: \(E_x = IR_2\). En la práctica se compara con una pila patrón de Weston."),
    dict(id="t-l7", t=7, q="Lab 7 · Cómo se obtiene la constante de tiempo del gráfico",
         a=r"En la carga, el tiempo en que \(v_C\) llega al 63 % de \(E\); en la descarga, cuando baja al 37 %. Teórica: \(\tau = RC\) (22 s con los datos del lab)."),
    dict(id="t-l8", t=8, q="Lab 8 · ¿Cuándo circula corriente en la bobina con el imán?",
         a="Solo mientras el flujo cambia: al acercar, meter o sacar el imán. Con el imán quieto, aunque esté adentro, no. El sentido se invierte al sacar o al cambiar de polo, y la fem es mayor cuanto más rápido."),
    dict(id="t-l9", t=9, q="Lab 9 · Fórmulas del galvanómetro de tangentes y cómo se orienta",
         a=r"Espiras en dirección norte-sur. \(B = B_t\tan\theta\) y \(B = \mu_0Ni/2R\). Lo lineal es \(\tan\theta\) contra \(i\) y contra \(N\), no \(\theta\)."),
    dict(id="t-l10", t=10, q="Lab 10 · Las tres experiencias y sus fórmulas",
         a=r"1) Índice de la lente con Snell, \(n = \sin\theta_i/\sin\theta_r\). 2) Ángulo crítico, \(\theta_c = \arcsin(1/n)\). 3) Potencia de una lupa: \(1/f = 1/s + 1/s'\), \(P = 1/f\) en dioptrías."),
    dict(id="t-l11", t=11, q="Lab 11 · Cómo se calcula la longitud de onda del láser",
         a=r"Midiendo la distancia \(z_1\) del máximo central al de primer orden y la distancia \(L\) a la pantalla: \(\lambda = z_1d/L\). Después \(f = c/\lambda\) y se verifica que corresponde al color."),
]

VF = [
    dict(id="v-pendulo", t=1, v=True, q="Un cuerpo cargado atrae al péndulo eléctrico descargado aunque la esferita sea de material aislante.",
         e="En el aislante hay polarización: la carga opuesta queda más cerca y la atracción le gana a la repulsión."),
    dict(id="v-electroscopio", t=1, v=False, q="El electroscopio permite medir el valor de la carga de un cuerpo.",
         e="Solo indica que hay carga (cualitativo): el ángulo depende de cómo se reparte la carga."),
    dict(id="v-jaula", t=1, v=True, q="Un alambre que toca la pared interior de un cilindro metálico cargado sale descargado.",
         e="En equilibrio no hay carga en la superficie interior de un conductor hueco vacío (jaula de Faraday)."),
    dict(id="v-largo-area", t=3, v=False, q="Si el largo de un alambre se duplica y su sección se reduce a la mitad, la resistencia no cambia.",
         e="\\(R = \\rho L/S\\): se cuadruplica. (Es una V/F de la guía.)"),
    dict(id="v-serie-quema", t=3, v=True, q="En el circuito serie, si se quema una resistencia deja de circular corriente por todas.",
         e="Hay un solo camino; en paralelo, las demás siguen funcionando."),
    dict(id="v-tierra", t=3, v=False, q="Una buena puesta a tierra debe tener alta resistencia.",
         e="Baja: así la corriente de falla se va por la tierra y no por la persona."),
    dict(id="v-matriz", t=4, v=True, q="En el lab virtual de Kirchhoff, si se cambian los valores de las fuentes, la matriz de coeficientes del sistema no cambia.",
         e="Los coeficientes son las resistencias; las fem solo cambian el vector de términos independientes."),
    dict(id="v-puente-fuente", t=5, v=True, q="Al intercambiar la fuente y el galvanómetro en el puente equilibrado se obtiene el mismo \\(R_x\\).",
         e="La condición de equilibrio es la misma."),
    dict(id="v-iman-quieto", t=8, v=False, q="Con el imán quieto adentro de la bobina circula corriente porque hay campo magnético.",
         e="Hace falta que el flujo cambie: con el imán quieto no hay fem inducida."),
    dict(id="v-transformador", t=8, v=False, q="Un transformador alimentado con continua induce una tensión constante en el secundario.",
         e="Con continua el flujo no cambia (salvo al conectar o desconectar): no se induce nada."),
    dict(id="v-tangentes", t=9, v=True, q="En el galvanómetro de tangentes, la corriente es proporcional a la tangente del ángulo que se desvía la brújula.",
         e="\\(\\mu_0Ni/2R = B_t\\tan\\theta\\)."),
    dict(id="v-critico", t=10, v=False, q="La reflexión total se produce cuando la luz pasa del aire al acrílico con un ángulo mayor que el crítico.",
         e="Solo ocurre yendo del medio de mayor índice al de menor (de acrílico a aire)."),
    dict(id="v-ranura", t=11, v=True, q="Al reducir el ancho de la ranura, el patrón de difracción se ensancha.",
         e="\\(a\\sin\\theta = m\\lambda\\): con \\(a\\) menor, \\(\\theta\\) mayor. La óptica geométrica predeciría lo contrario."),
]

MO = [
    dict(id="m-l3-serie", t=3, q="Lab 3, circuito serie: 1000, 820, 4700 y 1000 Ω con 6 V. La corriente es aproximadamente:",
         ops=["0,8 mA", "6 mA", "1,3 mA", "8 mA"], ok=0, e="\\(R_{eq} = 7520\\ \\Omega\\), \\(I = 6/7520 \\approx 0{,}8\\) mA."),
    dict(id="m-l3-par", t=3, q="Lab virtual 3: 10, 30 y 60 Ω en paralelo con 90 V. La corriente de la fuente es:",
         ops=["0,9 A", "13,5 A", "9 A", "4,5 A"], ok=1, e="9 + 3 + 1,5 = 13,5 A; \\(R_{eq} = 6{,}67\\ \\Omega\\)."),
    dict(id="m-l5", t=5, q="Puente con \\(R_1 = 820\\ \\Omega\\), \\(R_2 = 3300\\ \\Omega\\) en equilibrio con \\(R_3 = 1650\\ \\Omega\\). \\(R_x\\) vale:",
         ops=["410 Ω", "6640 Ω", "820 Ω", "3300 Ω"], ok=0, e="\\(R_x = R_3R_1/R_2 = 1650\\cdot820/3300 = 410\\ \\Omega\\)."),
    dict(id="m-l7", t=7, q="Lab 7 con \\(R = 4700\\ \\Omega\\) y \\(C = 4700\\ \\mu\\)F. La constante de tiempo es aproximadamente:",
         ops=["22 s", "2,2 ms", "4,7 s", "220 s"], ok=0, e="\\(4700\\cdot4{,}7\\times10^{-3} = 22{,}1\\) s."),
    dict(id="m-l8-rl", t=8, q="RL virtual con \\(L = 100\\) H y \\(R = 10\\ \\Omega\\). El tiempo aproximado para llegar al régimen es:",
         ops=["10 s", "50 s", "1000 s", "0,1 s"], ok=1, e="\\(\\tau = L/R = 10\\) s y el régimen se alcanza en unos \\(5\\tau\\)."),
    dict(id="m-l10", t=10, q="Con luz que incide a 30° desde el aire y se refracta a 19,6° en el acrílico, el índice del acrílico es:",
         ops=["1,49", "1,53", "0,67", "1,33"], ok=0, e="\\(n = \\sin30°/\\sin19{,}6° = 0{,}5/0{,}335 \\approx 1{,}49\\)."),
    dict(id="m-l10-lente", t=10, q="Una lupa forma la imagen nítida a 30 cm con el objeto a 15 cm. Su potencia es:",
         ops=["10 D", "5 D", "6,7 D", "15 D"], ok=0, e="\\(1/f = 1/0{,}15 + 1/0{,}3 = 10\\ \\text{m}^{-1}\\)."),
]

RELACIONAR = [
    dict(id="r-obj", t=3, q="Relacioná cada práctica con lo que se ajusta o se mide para llegar al resultado.",
         pares=[["Wheatstone", "\\(R_3\\) hasta que \\(G\\) marque cero"], ["Potenciométrico", "\\(R_2\\) hasta corriente cero en la rama de \\(E_x\\)"],
                ["Circuito RC", "\\(v_C\\) cada cierto tiempo con cronómetro"], ["Galvanómetro de tangentes", "ángulo de la brújula para cada \\(i\\) o \\(N\\)"],
                ["Ley de Ohm", "\\(V\\) e \\(I\\) para distintos \\(E\\)"]]),
    dict(id="r-graf", t=7, q="Relacioná cada práctica con su gráfico.",
         pares=[["Ley de Ohm", "recta \\(V(I)\\), pendiente \\(R\\)"], ["Circuito RC", "exponencial \\(v_C(t)\\)"],
                ["Galvanómetro de tangentes", "recta \\(\\tan\\theta(i)\\)"], ["Interferencia", "\\(I/I_0\\) en función de \\(z\\)"],
                ["Refracción", "tabla de \\(\\sin\\theta_i\\) y \\(\\sin\\theta_r\\)"]]),
    dict(id="r-modal", t=1, q="Relacioná cada práctica con su modalidad según la guía 2025.",
         pares=[["Capacitores", "solo remota"], ["Galvanómetro de tangentes", "solo presencial"], ["Interferencia y difracción", "solo remota"], ["Circuito RC", "presencial y remota"]]),
]
