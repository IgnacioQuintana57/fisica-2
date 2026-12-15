# Filminas en grande dentro de la teoría de la Unidad VII (ver esqueleto/add_filminas.py).
CARPETA = "media/filminas"

FILMINAS = [
    # Tema 1
    ("fil7-fuerza", "h4:1. Fuerza magnética sobre una carga", [239, 240, 241, 242], "\\(\\vec F = q\\vec v\\times\\vec B\\): perpendicular a \\(\\vec v\\) y a \\(\\vec B\\), mano derecha, cero si son paralelos, máxima si son perpendiculares, opuesta para cargas negativas."),
    ("fil7-flujo", "h4:2. Flujo magnético", [244, 245], "Flujo magnético \\(\\Phi_B = \\iint\\vec B\\cdot d\\vec S\\) en weber, y la ley de Gauss para B: el flujo por una superficie cerrada es cero, no hay monopolos."),
    ("fil7-circular", "h4:3. Movimiento circular", [246], "Protón perpendicular a B: \\(|q|vB = mv^2/R\\), \\(R = mv/|q|B\\), \\(\\omega = |q|B/m\\), \\(f = \\omega/2\\pi\\)."),
    ("fil7-helice", "h4:4. Hélice", [247, 248], "Entrada oblicua (hélice), botella magnética y cinturones de Van Allen con las auroras."),
    ("fil7-selector", "h4:5. Selector de velocidades", [249], "Selector de campos cruzados: \\(-qE + qvB = 0\\), así que pasan derecho las de \\(v = E/B\\)."),
    ("fil7-thomson", "h4:6. Experimento de Thomson", [250], "Thomson (1897): \\(\\frac12mv^2 = eV\\) y \\(v = E/B\\) dan \\(e/m = E^2/2VB^2\\)."),
    ("fil7-espectro", "h4:7. Espectrómetro de masas", [251], "Espectrómetro de masas (1919): selector y después \\(R = mv/qB'\\), un radio por isótopo."),
    ("fil7-hall", "h4:8. Efecto Hall", [252, 253], "Efecto Hall: los portadores se acumulan en una cara; con portadores negativos la polaridad se invierte. \\(qE_z + qv_dB_y = 0\\) y \\(nq = -J_xB_y/E_z\\)."),
    # Tema 2
    ("fil7-conductor", "h4:1. Fuerza sobre un conductor recto", [254], "De la carga al cable: \\(F = (nSl)(qv_dB) = IlB\\), o sea \\(\\vec F = I\\vec l\\times\\vec B\\)."),
    ("fil7-curvo", "h4:2. Conductor curvo", [258, 259], "Semicircunferencia: \\(dF = IRB\\,d\\theta\\), la componente \\(x\\) se cancela y queda \\(2IRB\\,\\hat\\jmath\\); total \\(IB(L + 2R)\\,\\hat\\jmath\\)."),
    ("fil7-paralelos", "h4:3. Fuerza entre dos conductores", [255], "Dos conductores con corrientes en el mismo sentido: \\(F/l = \\mu_0I_1I_2/2\\pi r\\), iguales y de atracción."),
    ("fil7-ampere", "h4:4. Definición del ampere", [256, 257], "Definición vieja (2×10⁻⁷ N/m a 1 m) y la actual desde 2019, con la carga elemental y el cesio 133."),
    # Tema 3
    ("fil7-espira", "h4:1. Fuerzas y par sobre una espira", [260, 261], "Espira rectangular en B uniforme: las fuerzas \\(F'\\) se cancelan en la misma recta, las \\(F = IaB\\) forman un par; casos de par máximo, nulo estable e inestable."),
    ("fil7-mu", "h4:2. Momento magnético", [262], "\\(\\tau = IBS\\operatorname{sen}\\phi\\), \\(\\vec\\mu = I\\vec S\\), \\(\\vec\\tau = \\vec\\mu\\times\\vec B\\) y \\(U = -\\vec\\mu\\cdot\\vec B\\)."),
    ("fil7-galva", "h4:4. Galvanómetro de bobina", [174], "Galvanómetro de d'Arsonval: imán con caras curvas, núcleo de hierro, bobina articulada y resorte. Par magnético contra par del resorte; desviación de escala completa a 90°."),
    ("fil7-motor", "h4:5. Motor de corriente continua", [263], "Motor de continua: estator, rotor, escobillas y conmutador de delgas partidas que invierte la corriente cada media vuelta."),
]
