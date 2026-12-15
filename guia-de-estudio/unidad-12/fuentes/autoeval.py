# Autoevaluación de la Unidad XII (ver esqueleto/add_autoeval.py). No cambiar los "id" una vez publicados.

NS = "u12"
TITULO = "Autoevaluación de la Unidad XII"
LEAD = ("<b>Tarjetas</b> para memorizar, <b>verdadero o falso</b> como en el teórico, <b>múltiple opción</b> con cuentas cortas, "
        "<b>completar</b> y <b>relacionar</b>. Lo que respondés queda guardado; con «Solo las que erré» repasás lo que falló.")
NOTA = ("El preguntero de parciales no tiene preguntas de óptica: las de acá están armadas con la clase de Lazarte, "
        "las respuestas del cuadernillo y las guías de los labs 10 y 11.")

TEMAS = {"1": "Óptica geométrica", "2": "Interferencia", "3": "Difracción y polarización"}

TARJETAS = [
    dict(id="c-snell", t=1, q="Reflexión y Snell",
         a=r"\(\theta_r = \theta_a\); \(n_a\operatorname{sen}\theta_a = n_b\operatorname{sen}\theta_b\); \(n = c/v\). A mayor n, el rayo se acerca a la normal."),
    dict(id="c-critico", t=1, q="Reflexión interna total",
         a=r"\(\operatorname{sen}\theta_c = n_b/n_a\), solo de mayor a menor índice. Acrílico–aire ≈ 42°. Fibra óptica."),
    dict(id="c-lente", t=1, q="Lente delgada",
         a=r"\(1/s + 1/s' = 1/f\), \(m = -s'/s\), \(P = 1/f\) [D]. Fabricante: \(1/f = (n - 1)(1/R_1 - 1/R_2)\). f > 0 convergente."),
    dict(id="c-imagenes", t=1, q="Imágenes de una convergente",
         a="Objeto más allá de 2f: real, invertida, menor. Entre f y 2f: real, invertida, mayor. Dentro de f: virtual, derecha, mayor (lupa)."),
    dict(id="c-coh", t=2, q="Fuentes coherentes",
         a="Misma frecuencia y diferencia de fase constante. Sin coherencia no hay patrón estable (dos lamparitas)."),
    dict(id="c-young", t=2, q="Young",
         a=r"Brillantes: \(d\operatorname{sen}\theta = m\lambda\); oscuras: \((m + \frac12)\lambda\). \(y_m = Rm\lambda/d\). Primera medición de λ de la luz."),
    dict(id="c-intens", t=2, q="Intensidad de dos fuentes",
         a=r"\(I = I_0\cos^2(\phi/2)\), \(\phi = 2\pi(r_2 - r_1)/\lambda\). \(I_0\) = 4 veces la de una fuente."),
    dict(id="c-pelicula", t=2, q="Películas delgadas",
         a=r"Camino extra \(2t\) dentro de la película (\(\lambda/n\)). Medio ciclo de desfase al reflejarse en un medio de mayor índice. Antirreflejo: capa \(\lambda/4n\)."),
    dict(id="c-michelson", t=2, q="Michelson",
         a=r"Mover el espejo \(\lambda/2\) corre una franja: \(\Delta L = m\lambda/2\). Michelson y Morley: no hay éter."),
    dict(id="c-ranura", t=3, q="Difracción de una ranura",
         a=r"Mínimos: \(a\operatorname{sen}\theta = m\lambda\) (m ≠ 0). Más angosta la ranura, más ancho el patrón. Circular: \(1{,}22\lambda\)."),
    dict(id="c-red", t=3, q="Red de difracción",
         a=r"\(d\operatorname{sen}\theta = m\lambda\), \(d = 1/\)(líneas por m). Máximos muy finos; el rojo se desvía más. \(R = Nm\)."),
    dict(id="c-malus", t=3, q="Polarizador y Malus",
         a=r"Luz no polarizada: pasa \(I_0/2\). Ya polarizada: \(I = I_{max}\cos^2\phi\). Cruzados: nada."),
    dict(id="c-brewster", t=3, q="Brewster",
         a=r"\(\operatorname{tg}\theta_p = n_b/n_a\); reflejado y refractado perpendiculares; el reflejado sale totalmente polarizado."),
]

VF = [
    dict(id="v-snell-normal", t=1, v=True, q="Al pasar del aire al vidrio, el rayo refractado se acerca a la normal.",
         e="El vidrio tiene mayor índice: \\(\\operatorname{sen}\\theta_b &lt; \\operatorname{sen}\\theta_a\\)."),
    dict(id="v-total", t=1, v=False, q="La reflexión interna total puede ocurrir cuando la luz pasa del aire al agua.",
         e="Solo del medio de mayor índice al de menor (agua → aire)."),
    dict(id="v-f-medio", t=1, v=False, q="Al pasar de un medio a otro cambia la frecuencia de la luz.",
         e="Cambian la velocidad y la longitud de onda; la frecuencia queda."),
    dict(id="v-lab10", t=1, v=False, q="Con una lente convergente y el objeto más allá del foco, la imagen siempre es mayor que el objeto.",
         e="Real e invertida sí, pero mayor solo entre f y 2f (la guía del Lab 10 lo dice mal)."),
    dict(id="v-convexo", t=1, v=True, q="Un espejo convexo siempre forma imágenes virtuales, derechas y más pequeñas.",
         e="Por eso se usa como retrovisor (cuadernillo 12.1.1)."),
    dict(id="v-coh", t=2, v=False, q="Dos lamparitas iguales encendidas producen un patrón de interferencia estable.",
         e="No son coherentes: sus fases cambian al azar."),
    dict(id="v-young-lambda", t=2, v=True, q="En el experimento de Young, las franjas se separan más si se usa luz roja en lugar de azul.",
         e="\\(\\Delta y = \\lambda R/d\\): crece con λ."),
    dict(id="v-young-d", t=2, v=False, q="Si se separan más las ranuras de Young, las franjas se separan más.",
         e="Al revés: \\(\\Delta y\\propto1/d\\)."),
    dict(id="v-energia", t=2, v=True, q="En un patrón de interferencia la energía no se destruye: se redistribuye entre franjas claras y oscuras.",
         e="Las claras tienen 4 veces la intensidad de una fuente, las oscuras cero; el promedio es el doble, como corresponde a dos fuentes."),
    dict(id="v-fase-refl", t=2, v=True, q="Una onda que se refleja en un medio de mayor índice de refracción sufre un desfase de medio ciclo.",
         e="Como una cuerda con el extremo fijo."),
    dict(id="v-gruesa", t=2, v=False, q="Una lámina de vidrio de varios milímetros muestra colores de interferencia como una pompa de jabón.",
         e="Con películas gruesas las dos reflexiones dejan de ser coherentes."),
    dict(id="v-ranura", t=3, v=True, q="Si se achica el ancho de una ranura, el máximo central de difracción se ensancha.",
         e="\\(\\operatorname{sen}\\theta_1 = \\lambda/a\\) (Lab 11)."),
    dict(id="v-red-rojo", t=3, v=True, q="En una red de difracción, la luz roja se desvía más que la violeta.",
         e="\\(\\operatorname{sen}\\theta = m\\lambda/d\\): mayor λ, mayor ángulo (al revés que en un prisma)."),
    dict(id="v-sonido-pol", t=3, v=False, q="El sonido en el aire se puede polarizar.",
         e="Es una onda longitudinal; solo las transversales se polarizan."),
    dict(id="v-malus-no", t=3, v=False, q="La ley de Malus se aplica a la luz no polarizada que llega a un polarizador.",
         e="Para luz no polarizada pasa siempre la mitad; Malus es para la que ya viene polarizada."),
    dict(id="v-brewster", t=3, v=True, q="En el ángulo de Brewster, el rayo reflejado y el refractado son perpendiculares.",
         e="\\(\\theta_p + \\theta_b = 90°\\)."),
]

MO = [
    dict(id="m-critico", t=1, q="El ángulo crítico de un acrílico de n = 1,49 en aire es:",
         ops=["≈ 34°", "≈ 42°", "≈ 48°", "≈ 56°"], ok=1, e="\\(\\arcsen(1/1{,}49)\\) (Lab 10)."),
    dict(id="m-lente", t=1, q="Objeto a 16 cm e imagen real a 36 cm. La distancia focal es:",
         ops=["20 cm", "11,1 cm", "52 cm", "2,25 cm"], ok=1, e="\\(1/16 + 1/36\\) (cuadernillo 12.2.12)."),
    dict(id="m-young", t=2, q="Rendijas a 0,2 mm, pantalla a 1 m, tercera franja brillante a 7,5 mm. λ vale:",
         ops=["750 nm", "500 nm", "250 nm", "1,5 µm"], ok=1, e="\\(y_md/mR\\) (cuadernillo 12.2.16)."),
    dict(id="m-dy", t=2, q="Rendijas a 0,3 mm, pantalla a 50 cm, 600 nm. La distancia entre franjas es:",
         ops=["0,1 mm", "1 mm", "10 mm", "0,5 mm"], ok=1, e="\\(\\lambda R/d\\) (cuadernillo 12.2.15)."),
    dict(id="m-michelson", t=2, q="Al mover el espejo de un Michelson 1 cm con luz de 589 nm pasan:",
         ops=["16 978 franjas", "33 956 franjas", "67 912 franjas", "1698 franjas"], ok=1, e="\\(2\\Delta L/\\lambda\\) (cuadernillo 12.2.4)."),
    dict(id="m-malus", t=3, q="Luz no polarizada pasa por dos polarizadores con ejes a 60°. Sale:",
         ops=["I₀/2", "I₀/4", "I₀/8", "3I₀/8"], ok=2, e="\\(\\frac12I_0\\cos^260° = \\frac12\\cdot\\frac14I_0\\)."),
    dict(id="m-brewster", t=3, q="El ángulo de Brewster para un vidrio de n = 1,5 en aire es:",
         ops=["33,7°", "41,8°", "48,6°", "56,3°"], ok=3, e="\\(\\operatorname{arctg}1{,}5\\)."),
]

COMPLETAR = [
    dict(id="k-young", t=2, q="En Young los máximos cumplen \\(d\\operatorname{sen}\\theta = \\)[[0]] y en una ranura los mínimos cumplen \\(a\\operatorname{sen}\\theta = \\)[[1]].",
         blanks=[dict(ops=["mλ", "(m + ½)λ", "1,22λ"], ok=0), dict(ops=["mλ (m ≠ 0)", "(m + ½)λ", "λ/2"], ok=0)]),
    dict(id="k-pol", t=3, q="Solo las ondas [[0]] se pueden polarizar; un polarizador deja pasar [[1]] de la luz no polarizada.",
         blanks=[dict(ops=["transversales", "longitudinales", "estacionarias"], ok=0), dict(ops=["la mitad", "toda", "un cuarto"], ok=0)]),
]

RELACIONAR = [
    dict(id="r-ley", t=1, q="Relacioná cada fenómeno con su ecuación.",
         pares=[["Snell", "\\(n_a\\operatorname{sen}\\theta_a = n_b\\operatorname{sen}\\theta_b\\)"], ["Ángulo crítico", "\\(\\operatorname{sen}\\theta_c = n_b/n_a\\)"],
                ["Brewster", "\\(\\operatorname{tg}\\theta_p = n_b/n_a\\)"], ["Malus", "\\(I_{max}\\cos^2\\phi\\)"]]),
    dict(id="r-aplic", t=2, q="Relacioná cada fenómeno con una aplicación.",
         pares=[["Película delgada", "recubrimiento antirreflejo"], ["Anillos de Newton", "controlar la forma de lentes"],
                ["Red de difracción", "espectrógrafo"], ["Fotoelasticidad", "ver esfuerzos en un modelo"]]),
]
