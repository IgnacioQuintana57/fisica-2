# Autoevaluación de la Unidad VIII (ver esqueleto/add_autoeval.py). No cambiar los "id" una vez publicados.

NS = "u8"
TITULO = "Autoevaluación de la Unidad VIII"
LEAD = ("<b>Tarjetas</b> para memorizar, <b>verdadero o falso</b> como en el teórico, <b>múltiple opción</b> con cuentas cortas, "
        "<b>completar</b> y <b>relacionar</b>. Lo que respondés queda guardado; con «Solo las que erré» repasás lo que falló.")
NOTA = ("Las V/F marcadas «Preguntero 2º parcial» salen del preguntero de 1º y 2º parcial "
        "(<code>04-coloquio/pregunteros/preguntas-1er-y-2do-parcial-FB.pdf</code>). Donde el preguntero duda o se equivoca, acá está corregido.")

TEMAS = {"1": "Faraday-Lenz", "2": "Inductancia y RL"}

TARJETAS = [
    dict(id="c-faraday", t=1, q="Ley de Faraday-Lenz",
         a=r"\(\varepsilon = -N\,d\Phi_B/dt\). Cualquier cambio de flujo (de B, del área o del ángulo) induce una fem."),
    dict(id="c-lenz", t=1, q="Ley de Lenz (el signo menos)",
         a="La corriente inducida crea un campo que se opone al cambio de flujo: si el flujo aumenta, campo opuesto; si disminuye, campo en el mismo sentido. Es conservación de la energía."),
    dict(id="c-alternador", t=1, q="fem de una espira que gira",
         a=r"\(\Phi = BS\cos\omega t\), \(\varepsilon = NBS\omega\operatorname{sen}\omega t\), máximo \(NBS\omega\) cuando el flujo es cero. Con conmutador: continua pulsante, media \(2NBS\omega/\pi\)."),
    dict(id="c-barra", t=1, q="Barra corrediza: fem, fuerza y potencia",
         a=r"\(\varepsilon = Blv\), \(I = Blv/R\), \(F = B^2l^2v/R\) contra el movimiento; \(P_{mec} = Fv = I^2R\)."),
    dict(id="c-disco", t=1, q="Disco de Faraday",
         a=r"\(\varepsilon = \int_0^R\omega rB\,dr = \omega BR^2/2\), continua, entre el eje y el borde."),
    dict(id="c-induc", t=1, q="Campo eléctrico inducido",
         a=r"\(\oint\vec E\cdot d\vec l = -d\Phi_B/dt\). Lo crea un B variable, no cargas; es no conservativo y sus líneas son cerradas. Es una ecuación de Maxwell."),
    dict(id="c-foucault", t=1, q="Corrientes de Foucault",
         a="Corrientes en remolino inducidas en masas metálicas; frenan y calientan. Se reducen con núcleos laminados. Aplicaciones: frenos, detectores de metales."),
    dict(id="c-mutua", t=2, q="Inductancia mutua",
         a=r"\(M = N_2\Phi_2/i_1 = N_1\Phi_1/i_2\), \(\varepsilon_2 = -M\,di_1/dt\). Depende solo de la geometría. Solenoides concéntricos: \(\mu_0N_1N_2S/l\)."),
    dict(id="c-auto", t=2, q="Autoinducción",
         a=r"\(L = N\Phi/i\) [H], \(\varepsilon = -L\,di/dt\): se opone a los cambios de corriente. Solenoide \(\mu_0N^2S/l\); toroide \(\mu_0N^2S/2\pi r\)."),
    dict(id="c-energia", t=2, q="Energía magnética",
         a=r"\(U = \frac12LI^2\) (de \(dU = Li\,di\)); densidad \(u = B^2/2\mu_0\). La energía está en el campo."),
    dict(id="c-rl", t=2, q="Circuito RL",
         a=r"Cierre: \(i = \frac{\varepsilon}{R}(1 - e^{-t/\tau})\), \(v_L = \varepsilon e^{-t/\tau}\). Apertura: \(i = I_0e^{-t/\tau}\). \(\tau = L/R\); en \(\tau\), 63 %."),
]

VF = [
    dict(id="fb-l-corriente", t=2, src="Preguntero 2º parcial", v=False,
         q="El coeficiente de autoinducción de un solenoide es inversamente proporcional a la corriente que circula por él.",
         e="El preguntero duda («V?»), pero es falso: \\(L = \\mu_0N^2S/l\\) depende solo de la geometría. Al subir \\(i\\) sube el flujo en la misma proporción."),
    dict(id="fb-l-producto", t=2, src="Preguntero 2º parcial", v=False,
         q="Se denomina coeficiente de autoinducción L al producto entre el flujo propio y la intensidad.",
         e="Es el <b>cociente</b>: \\(L = N\\Phi/i\\)."),
    dict(id="fb-toro-flujo", t=2, src="Preguntero 2º parcial", v=False,
         q="En un toroide de N espiras, el coeficiente de autoinducción es L = μ0NS/(2πr).",
         e="Falta una N: \\(L = \\mu_0N^2S/2\\pi r\\)."),
    dict(id="fb-toro-u", t=2, src="Preguntero 2º parcial", v=True,
         q="En un toroide con núcleo de aire, la densidad de energía magnética es u = B²/2μ0.",
         e="Es la densidad de energía del campo magnético en el vacío."),
    dict(id="fb-barra-fem", t=1, src="Preguntero 2º parcial", v=True,
         q="Una barra horizontal que cae en un campo B perpendicular al plano experimenta una fem inducida entre sus extremos.",
         e="Se mueve perpendicular a B: \\(\\varepsilon = BLv\\). Como no hay circuito cerrado, no circula corriente."),
    dict(id="fb-gauss", t=2, src="Preguntero 2º parcial", v=False,
         q="La fem inducida en una bobina está determinada por la ley integral de Gauss para campos magnéticos.",
         e="La determina la ley de <b>Faraday</b>. Gauss para B dice que el flujo por una superficie cerrada es cero."),
    dict(id="v-quieto", t=1, v=False,
         q="Un imán quieto dentro de una bobina induce una corriente constante.",
         e="Sin cambio de flujo no hay fem: la corriente es cero."),
    dict(id="v-lenz-flujo", t=1, v=False,
         q="La corriente inducida siempre produce un campo opuesto al campo externo.",
         e="Se opone al <b>cambio</b>: si el flujo disminuye, el campo inducido va en el mismo sentido que el externo."),
    dict(id="v-alt-max", t=1, v=True,
         q="En un alternador, la fem es máxima en el instante en que el flujo a través de la espira es cero.",
         e="\\(\\varepsilon\\propto\\operatorname{sen}\\omega t\\) y \\(\\Phi\\propto\\cos\\omega t\\): la fem es máxima donde el flujo cambia más rápido."),
    dict(id="v-conservativo", t=1, v=False,
         q="El campo eléctrico inducido por un B variable es conservativo.",
         e="Su circulación por una curva cerrada es la fem, distinta de cero: no es conservativo y no tiene potencial."),
    dict(id="v-laminado", t=1, v=True,
         q="Los núcleos de los transformadores se hacen laminados para reducir las pérdidas por corrientes de Foucault.",
         e="Las chapas aisladas cortan los caminos de las corrientes parásitas."),
    dict(id="v-m-geo", t=2, v=True,
         q="Si a un solenoide se le duplican las espiras y también el largo, la inductancia mutua con una bobina arrollada encima no cambia.",
         e="\\(M = \\mu_0(N_1/l)N_2S\\): las espiras por metro siguen iguales."),
    dict(id="v-n2", t=2, v=True,
         q="Duplicar el número de vueltas de un solenoide cuadruplica su autoinductancia.",
         e="\\(L\\propto N^2\\)."),
    dict(id="v-rl-0", t=2, v=True,
         q="Al cerrar el interruptor en un circuito RL, la corriente en t = 0 es cero.",
         e="El inductor no deja que la corriente cambie de golpe."),
    dict(id="v-dc", t=2, v=True,
         q="Con corriente continua y en régimen, un inductor ideal se comporta como un cable.",
         e="\\(di/dt = 0\\), así que \\(V_L = 0\\)."),
]

MO = [
    dict(id="m-p8", t=1, q="100 espiras de 20 cm de radio, B = (4t² + 5t + 7) T perpendicular. La fem en t = 10 s es:",
         ops=["107 V", "1068 V", "4,3×10³ V", "85 V"], ok=1, e="\\(NS\\,dB/dt = 100\\cdot0{,}1257\\cdot85 = 1068\\) V (2º parcial 2025)."),
    dict(id="m-barra", t=1, q="Barra de 10 cm a 0,8 m/s en 0,4 T. La fem es:",
         ops=["3,2 mV", "32 mV", "0,32 V", "0,32 mV"], ok=1, e="\\(Blv = 0{,}4\\cdot0{,}1\\cdot0{,}8 = 0{,}032\\) V."),
    dict(id="m-disco", t=1, q="Barra de 0,2 m que gira a 60 rad/s alrededor de un extremo en 1,2 T. La fem es:",
         ops=["0,72 V", "1,44 V", "2,88 V", "14,4 V"], ok=1, e="\\(\\omega BL^2/2 = 60\\cdot1{,}2\\cdot0{,}04/2 = 1{,}44\\) V."),
    dict(id="m-l-fem", t=2, q="2 H con 0,5 A que se cortan en 10 ms. La fem autoinducida media es:",
         ops=["1 V", "10 V", "100 V", "0,01 V"], ok=2, e="\\(L\\Delta I/\\Delta t = 2\\cdot0{,}5/0{,}01 = 100\\) V."),
    dict(id="m-tau", t=2, q="RL con 20 mH y 2 kΩ. τ vale:",
         ops=["10 µs", "40 s", "0,1 ms", "10 ms"], ok=0, e="\\(L/R = 0{,}02/2000 = 10^{-5}\\) s."),
    dict(id="m-toro", t=2, q="Un toroide con el doble de espiras y el doble de radio medio tiene una inductancia:",
         ops=["igual", "doble", "cuádruple", "mitad"], ok=1, e="\\(L\\propto N^2/r\\): \\(4/2 = 2\\)."),
    dict(id="m-u", t=2, q="Un inductor de 8,2 µH con 0,77 A guarda:",
         ops=["2,4×10⁻⁸ J", "2,4×10⁻⁶ J", "6,3×10⁻⁶ J", "3,2×10⁻⁶ J"], ok=1, e="\\(\\frac12LI^2 = 2{,}43\\times10^{-6}\\) J (la resolución del intensivo 33.1 pone ⁻⁸ por error)."),
]

COMPLETAR = [
    dict(id="k-lenz", t=1, q="La corriente inducida se opone al [[0]] del flujo; esto es consecuencia de la conservación de la [[1]].",
         blanks=[dict(ops=["cambio", "valor", "sentido"], ok=0), dict(ops=["energía", "carga", "cantidad de movimiento"], ok=0)]),
    dict(id="k-rl", t=2, q="En el RL la constante de tiempo es [[0]]; en el RC era [[1]].",
         blanks=[dict(ops=["L/R", "LR", "R/L"], ok=0), dict(ops=["RC", "R/C", "C/R"], ok=0)]),
    dict(id="k-energia", t=2, q="La energía de un inductor es [[0]] y la densidad de energía del campo magnético es [[1]].",
         blanks=[dict(ops=["½LI²", "LI", "½LI"], ok=0), dict(ops=["B²/2μ0", "μ0B²/2", "ε0E²/2"], ok=0)]),
]

RELACIONAR = [
    dict(id="r-form", t=1, q="Relacioná cada situación con su fem.",
         pares=[["Bobina en B(t)", "\\(NS\\,dB/dt\\)"], ["Espira que gira", "\\(NBS\\omega\\operatorname{sen}\\omega t\\)"], ["Barra corrediza", "\\(Blv\\)"],
                ["Disco de Faraday", "\\(\\omega BR^2/2\\)"], ["Autoinducción", "\\(-L\\,di/dt\\)"]]),
    dict(id="r-analog", t=2, q="Relacioná cada magnitud del capacitor con su par del inductor.",
         pares=[["C", "L"], ["½CV²", "½LI²"], ["ε0E²/2", "B²/2μ0"], ["τ = RC", "τ = L/R"]]),
]
