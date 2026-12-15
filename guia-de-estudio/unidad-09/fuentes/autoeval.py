# Autoevaluación de la Unidad IX (ver esqueleto/add_autoeval.py). No cambiar los "id" una vez publicados.

NS = "u9"
TITULO = "Autoevaluación de la Unidad IX"
LEAD = ("<b>Tarjetas</b> para memorizar, <b>verdadero o falso</b> como en el teórico, <b>múltiple opción</b> con cuentas cortas, "
        "<b>completar</b> y <b>relacionar</b>. Lo que respondés queda guardado; con «Solo las que erré» repasás lo que falló.")
NOTA = ("Las V/F marcadas «Preguntero 2º parcial» salen del preguntero de 1º y 2º parcial "
        "(<code>04-coloquio/pregunteros/preguntas-1er-y-2do-parcial-FB.pdf</code>). Donde el preguntero se equivoca, acá está corregido.")

TEMAS = {"1": "Magnetización: B, M y H", "2": "Histéresis y Hopkinson"}

TARJETAS = [
    dict(id="c-km", t=1, q="Permeabilidad relativa",
         a=r"\(B = k_mB_0\), \(\mu = k_m\mu_0\). Dia: apenas menor que 1. Para: apenas mayor que 1. Ferro: mucho mayor y depende de \(B_0\)."),
    dict(id="c-M", t=1, q="Vector magnetización",
         a=r"\(\vec M = \sum d\vec m/dV\) [A/m]: momento magnético por unidad de volumen, de las corrientes amperianas. Toroide: \(M = I_mN/l\)."),
    dict(id="c-H", t=1, q="Vector excitación y Ampère generalizada",
         a=r"\(\vec H = \vec B/\mu_0 - \vec M\) [A·v/m]; \(\oint\vec H\cdot d\vec l = NI\): solo depende de las corrientes de conducción. Toroide: \(H = NI/l\)."),
    dict(id="c-BHM", t=1, q="Relación entre los tres vectores",
         a=r"\(\vec B = \mu_0(\vec H + \vec M)\). H lo ponés con la corriente, M es la respuesta del material, B es el total."),
    dict(id="c-chi", t=1, q="Susceptibilidad",
         a=r"\(\chi_r = M/H\); \(B = B_0(1 + \chi_r)\); \(k_m = 1 + \chi_r\). Dia: \(\chi_r < 0\); para: \(> 0\) chica; ferro: \(\gg 0\)."),
    dict(id="c-dia", t=1, q="Modelo del diamagnetismo",
         a=r"Átomos sin momento propio. El campo cambia las velocidades de los electrones (Lorentz) y aparece un momento opuesto: M opuesto a H, \(I_m\) contraria a I."),
    dict(id="c-para", t=1, q="Modelo del paramagnetismo",
         a=r"Átomos con momento propio, desordenados por la temperatura; el campo los alinea un poco. M en el sentido de H. \(\chi\propto1/T\) (Curie)."),
    dict(id="c-ferro", t=1, q="Modelo del ferromagnetismo",
         a=r"Dominios con momentos alineados espontáneamente; el campo hace crecer los alineados. No lineal, \(I_m \gg I\), saturación e histéresis."),
    dict(id="c-hist", t=2, q="Ciclo de histéresis",
         a=r"Curva de primera imanación, remanencia \(B_r = \mu_0M\) con H = 0, coercitividad \(H_c\) para anular B. Área = energía disipada por m³ y por ciclo."),
    dict(id="c-curie", t=2, q="Cómo desmagnetizar",
         a="Alterna con amplitud que baja de a poco a cero, o calentar por encima de la temperatura de Curie (pasa a paramagnético) y enfriar sin campo."),
    dict(id="c-iman", t=2, q="Los tres vectores en un imán",
         a=r"B: líneas cerradas. \(\mu_0M\): solo adentro, de S a N. H: afuera igual a \(B/\mu_0\); adentro opuesto a B (desmagnetizante), nace en N y muere en S."),
    dict(id="c-hopk", t=2, q="Ley de Hopkinson",
         a=r"\(\Phi = NI/\mathcal R\), \(\mathcal R = \oint dl/\mu S\) [A·v/Wb]. Serie: se suman; paralelo: se suman las inversas. Un entrehierro de aire domina la reluctancia."),
]

VF = [
    dict(id="fb-para-iman", t=2, src="Preguntero 2º parcial", v=False,
         q="El paramagnetismo es el fenómeno mediante el cual se logran construir imanes permanentes de gran intensidad.",
         e="El preguntero lo marca V (y en otra versión «V-¿F?»), pero es falso: los imanes permanentes se hacen con <b>ferromagnéticos</b>, por su remanencia."),
    dict(id="fb-ferro-crece", t=1, src="Preguntero 2º parcial", v=True,
         q="Los materiales ferromagnéticos son aquellos en los cuales el campo magnético crece fuertemente con el incremento de la excitación magnética aplicada.",
         e="\\(k_m\\) de cientos a miles."),
    dict(id="fb-dia-lineal", t=1, src="Preguntero 2º parcial", v=True,
         q="En los materiales diamagnéticos el campo magnético crece linealmente con la excitación magnética aplicada.",
         e="\\(k_m\\) es constante (apenas menor que 1): B es proporcional a H."),
    dict(id="fb-dia-chi", t=1, src="Preguntero 2º parcial", v=False,
         q="En un material diamagnético la susceptibilidad magnética relativa es ligeramente mayor que cero.",
         e="Es ligeramente <b>menor</b> que cero: M es opuesto a H."),
    dict(id="fb-dia-M", t=1, src="Preguntero 2º parcial", v=True,
         q="En un material diamagnético el vector magnetización es opuesto al vector excitación magnética.",
         e="\\(\\chi_r &lt; 0\\)."),
    dict(id="fb-dia-dipolo", t=1, src="Preguntero 2º parcial", v=True,
         q="El diamagnetismo se manifiesta principalmente en materiales cuyos átomos tienen momento dipolar magnético despreciable.",
         e="Si los átomos tienen momento propio, el paramagnetismo lo tapa."),
    dict(id="fb-dia-dominios", t=1, src="Preguntero 2º parcial", v=False,
         q="El diamagnetismo depende de la existencia de dominios magnéticos.",
         e="Los dominios son del ferromagnetismo."),
    dict(id="fb-ferro-lineal", t=2, src="Preguntero 2º parcial", v=False,
         q="Los ferromagnéticos presentan una relación lineal entre B y H y, por lo tanto, no tienen histéresis.",
         e="Es no lineal y tienen histéresis."),
    dict(id="fb-ferro-rem", t=2, src="Preguntero 2º parcial", v=True,
         q="Los ferromagnéticos presentan campos magnéticos remanentes, que permiten construir imanes permanentes.",
         e="Con H = 0 queda \\(B_r = \\mu_0M\\)."),
    dict(id="fb-iman-dentro", t=2, src="Preguntero 2º parcial", v=False,
         q="En el interior de una barra imantada, B, H y M tienen la misma dirección y sentido.",
         e="Adentro H es opuesto a B y M (campo desmagnetizante)."),
    dict(id="fb-iman-fuera", t=2, src="Preguntero 2º parcial", v=True,
         q="En el exterior de una barra imantada, B y H tienen la misma dirección y sentido.",
         e="Afuera M = 0 y \\(\\vec B = \\mu_0\\vec H\\)."),
    dict(id="fb-iman-cond", t=2, src="Preguntero 2º parcial", v=True,
         q="En una barra imantada no existen corrientes de conducción.",
         e="Solo corrientes de magnetización (amperianas); por eso \\(\\oint\\vec H\\cdot d\\vec l = 0\\)."),
    dict(id="fb-hopk-B", t=2, src="Preguntero 2º parcial", v=False,
         q="Según la ley de Hopkinson, el campo magnético en el interior del bobinado es el cociente entre la fuerza magnetomotriz y la reluctancia.",
         e="Lo que da el cociente es el <b>flujo</b> \\(\\Phi\\), no B."),
    dict(id="fb-fmm-N2", t=2, src="Preguntero 2º parcial", v=False,
         q="La fuerza magnetomotriz de un bobinado toroidal depende del cuadrado del número de espiras.",
         e="fmm = NI (lineal en N). El que tiene \\(N^2\\) es L."),
    dict(id="fb-serie", t=2, src="Preguntero 2º parcial", v=True,
         q="La reluctancia de un circuito magnético formado por dos tramos de distinto material es la suma de las reluctancias de cada tramo.",
         e="Están en serie."),
    dict(id="fb-paralelo", t=2, src="Preguntero 2º parcial", v=False,
         q="En un circuito magnético paralelo, la reluctancia equivalente es igual a la suma de las inversas de las reluctancias.",
         e="Es la <b>inversa</b> de la equivalente la que es igual a la suma de las inversas."),
    dict(id="fb-aire", t=2, src="Preguntero 2º parcial", v=True,
         q="En un circuito magnético con entrehierro, el aire presenta el mayor valor de reluctancia.",
         e="\\(\\mu_{aire} = \\mu_0\\), miles de veces menor que la del hierro."),
    dict(id="fb-rel-ciclo", t=2, src="Preguntero 2º parcial", v=True,
         q="Para calcular la reluctancia de un ferromagnético hay que saber en qué punto del ciclo de histéresis se encuentra.",
         e="\\(\\mathcal R = l/\\mu S\\) y μ depende del punto de trabajo."),
    dict(id="v-H-indep", t=1, v=True,
         q="En un toroide, la excitación H es la misma con núcleo de aire que con núcleo de hierro, para la misma corriente.",
         e="\\(H = NI/l\\): solo depende de las corrientes de conducción."),
]

MO = [
    dict(id="m-H", t=1, q="Toroide de 500 vueltas, l = 0,5 m, 0,3 A, μ<sub>r</sub> = 600. H vale:",
         ops=["300 A·v/m", "180 000 A·v/m", "0,226 A·v/m", "75 A·v/m"], ok=0, e="\\(NI/l\\) (intensivo 36.3)."),
    dict(id="m-B", t=1, q="En ese toroide, B vale:",
         ops=["0,38 mT", "0,226 T", "2,26 T", "0,113 T"], ok=1, e="\\(\\mu_0\\mu_rH\\)."),
    dict(id="m-chi", t=1, q="Un material con susceptibilidad relativa 10⁻⁴ tiene k<sub>m</sub>:",
         ops=["10⁻⁴", "0,9999", "1,0001", "10⁴"], ok=2, e="\\(k_m = 1 + \\chi_r\\) (cuadernillo 9.2.1): paramagnético."),
    dict(id="m-desiman", t=2, q="Para anular una barra de H<sub>c</sub> = 4000 A/m en un solenoide de 12 cm y 60 espiras hace falta:",
         ops=["0,8 A", "8 A", "80 A", "2 A"], ok=1, e="\\(I = H_cl/N\\) (cuadernillo 9.2.13)."),
    dict(id="m-fmm", t=2, q="Un flujo de 10⁻⁴ Wb en un circuito de reluctancia 2,71×10⁶ A·v/Wb requiere una fmm de:",
         ops=["27,1 A·v", "271 A·v", "2710 A·v", "0,271 A·v"], ok=1, e="\\(\\Phi\\mathcal R\\) (intensivo 38.1)."),
    dict(id="m-area", t=2, q="El área del ciclo de histéresis tiene unidades de:",
         ops=["J/m³", "W", "T·m", "A·v"], ok=0, e="A/m · T = J/m³: energía por unidad de volumen y por ciclo."),
]

COMPLETAR = [
    dict(id="k-BHM", t=1, q="\\(\\vec B = \\mu_0(\\)[[0]]\\( + \\)[[1]]\\()\\), y \\(\\oint\\vec H\\cdot d\\vec l\\) es igual a [[2]].",
         blanks=[dict(ops=["H", "B", "χ"], ok=0), dict(ops=["M", "μ", "Φ"], ok=0), dict(ops=["NI", "NI + NIm", "cero"], ok=0)]),
    dict(id="k-hist", t=2, q="Con H = 0 queda el campo [[0]]; para anular B hay que aplicar la excitación [[1]].",
         blanks=[dict(ops=["remanente", "coercitivo", "de saturación"], ok=0), dict(ops=["coercitiva", "remanente", "de Curie"], ok=0)]),
]

RELACIONAR = [
    dict(id="r-mat", t=1, q="Relacioná cada tipo de material con un ejemplo.",
         pares=[["Diamagnético", "bismuto"], ["Paramagnético", "aluminio"], ["Ferromagnético", "hierro"]]),
    dict(id="r-ohm", t=2, q="Relacioná cada magnitud magnética con su análoga eléctrica.",
         pares=[["Fuerza magnetomotriz NI", "fem"], ["Flujo Φ", "corriente"], ["Reluctancia", "resistencia"], ["Permeabilidad μ", "conductividad"]]),
]
