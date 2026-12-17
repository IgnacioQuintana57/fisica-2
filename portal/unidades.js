// Material por unidad del programa vigente (el de los modelos de coloquio 2025).
// "romano" es la numeración del programa 2005 que usan las clases grabadas y los índices viejos:
// cambian de lugar Alterna (X ↔ XI) y Ondas/Maxwell; Acústica era parte de la XII.
// "video" es el resumen propio de guia-de-estudio/videos/media/<slug>.mp4 (ancho: true si es horizontal).
// Las rutas son relativas a la raíz del repo. Los videos se toman solos de 07-clases-grabadas/INDICE-VIDEOS.md.
window.UNIDADES = [
  {
    n: "1", titulo: "Campo eléctrico y ley de Gauss", bloque: 1, romano: ["I"],
    video: { slug: "unidad-01", texto: "Carga, Coulomb, campo y Gauss · 4:56" },
    puntos: ["1.1 Coulomb", "1.2 Campo eléctrico", "1.3 Gauss (6/42)"],
    guia: "guia-de-estudio/unidad-01-02/index.html",
    podcast: ["guia-de-estudio/unidad-01-02/media/podcast/tema-1-coulomb.mp3", "guia-de-estudio/unidad-01-02/media/podcast/tema-2-campo.mp3", "guia-de-estudio/unidad-01-02/media/podcast/tema-3-gauss.mp3"],
    clases: ["07-clases-grabadas/transcripciones/01a_CampoElectrico_1.md", "07-clases-grabadas/transcripciones/01b_CampoElectrico_2.md"],
    practico: ["01-guias-problemas/practicos-intensivo-lazarte/01-campo-electrico.pdf"],
    resueltos: ["02-solucionarios/resoluciones-calvo-2022/guias-01-03-coulomb-campo-gauss.pdf", "02-solucionarios/ejercicios-de-clase-1er-parcial-celeste.pdf"],
    lab: [["I", "Video de campo eléctrico"], ["II", "Electrostática"]],
    labFiles: ["06-laboratorio/tp1-electrostatica-2025-celeste/consignas-tp1.pdf", "06-laboratorio/informes-propios-2022/tp1-electrostatica-informe.pdf", "06-laboratorio/tp1-electrostatica-2025-celeste/informe-grupo3-tp1.pdf"],
    practicoTipos: ["P1 Campo E de 2 cargas puntuales"]
  },
  {
    n: "2", titulo: "Potencial y energía del campo eléctrico", bloque: 1, romano: ["II"],
    video: { slug: "unidad-02", texto: "Potencial, equipotenciales y gradiente · 3:18" },
    puntos: ["2.1 Diferencia de potencial", "2.2 Equipotenciales", "2.3 Gradiente (3/42)"],
    guia: "guia-de-estudio/unidad-01-02/index.html",
    podcast: ["guia-de-estudio/unidad-01-02/media/podcast/tema-4-potencial.mp3", "guia-de-estudio/unidad-01-02/media/podcast/tema-5-gradiente.mp3"],
    clases: ["07-clases-grabadas/transcripciones/02a_EnergiaPotencial_1.md", "07-clases-grabadas/transcripciones/02b_EnergiaPotencial_2.md"],
    practico: ["01-guias-problemas/practicos-intensivo-lazarte/02-potencial-electrico.pdf"],
    resueltos: ["02-solucionarios/resoluciones-calvo-2022/guias-04-06-energia-potencial.pdf"],
    lab: [["I", "Video de campo eléctrico (equipotenciales)"]],
    practicoTipos: ["P1 Potencial de cargas puntuales", "P2 Partícula entre placas"]
  },
  {
    n: "3", titulo: "Propiedades eléctricas de la materia y capacitores", bloque: 1, romano: ["III"],
    video: { slug: "unidad-03", texto: "Conductores, dieléctricos, capacidad y energía · 4:29" },
    puntos: ["3.1 Conductores", "3.2 Dieléctricos (9/42)", "3.3 Capacidad", "3.4 Energía (5/42)"],
    guia: "guia-de-estudio/unidad-03/index.html",
    clases: ["07-clases-grabadas/transcripciones/03a_InduccionElectrostatica.md", "07-clases-grabadas/transcripciones/03b_Dielectricos.md"],
    practico: [],
    resueltos: ["02-solucionarios/resoluciones-calvo-2022/guias-07-12-dielectricos-capacitores.pdf"],
    lab: [["II", "Electrostática (jaula de Faraday)"]],
    practicoTipos: ["P2 Capacitor plano con dieléctrico"],
    nota: "El intensivo no tiene práctico 03: usá el cuadernillo 2025 y la guía de Rocchietti."
  },
  {
    n: "4", titulo: "Corriente eléctrica", bloque: 1, romano: ["IV"],
    video: { slug: "unidad-04", texto: "Corriente, resistencia, fem, Ohm generalizada y Joule · 2:46" },
    puntos: ["4.1 Corriente y resistividad", "4.2 fem y Ohm generalizada (3/42)", "4.3 Joule"],
    guia: "guia-de-estudio/unidad-04/index.html",
    clases: ["07-clases-grabadas/transcripciones/04_CorrienteElectrica.md"],
    practico: ["01-guias-problemas/practicos-intensivo-lazarte/04-corriente-electrica.pdf"],
    resueltos: ["02-solucionarios/resoluciones-calvo-2022/guias-13-16-corriente-fem-joule.pdf"],
    lab: [["III", "Ley de Ohm"]],
    practicoTipos: ["P3 Alambre de cobre y R(T)"]
  },
  {
    n: "5", titulo: "Circuitos eléctricos", bloque: 2, romano: ["V"],
    video: { slug: "unidad-05", texto: "Kirchhoff, instrumentos de medición y circuito RC · 3:20" },
    puntos: ["5.1 Kirchhoff", "5.2 Instrumentos (6/42)", "5.3 Circuito RC"],
    guia: "guia-de-estudio/unidad-05/index.html",
    clases: ["07-clases-grabadas/transcripciones/05_CircuitosCC.md"],
    practico: ["01-guias-problemas/practicos-intensivo-lazarte/05-circuitos-cc.pdf"],
    resueltos: ["02-solucionarios/resoluciones-calvo-2022/guias-17-21-circuitos-kirchhoff-wheatstone-rc.pdf"],
    lab: [["IV", "Reglas de Kirchhoff"], ["V", "Puente de Wheatstone"], ["VI", "Circuito potenciométrico"], ["VII", "Circuito RC"]],
    practicoTipos: ["P4 Circuito RC", "P5 Kirchhoff con 2–3 fuentes"]
  },
  {
    n: "6", titulo: "Campo magnético", bloque: 2, romano: ["VI"],
    video: { slug: "unidad-06", texto: "Biot–Savart, solenoide y ley de Ampère · 3:08" },
    puntos: ["6.1 Biot-Savart", "6.2 Solenoide", "6.3 Ampère"],
    guia: "guia-de-estudio/unidad-06/index.html",
    clases: ["07-clases-grabadas/transcripciones/06_CampoMagnetico.md"],
    practico: ["01-guias-problemas/practicos-intensivo-lazarte/06-campo-magnetico.pdf"],
    resueltos: [],
    lab: [["VIII", "Galvanómetro de tangentes"]],
    practicoTipos: ["P6 B de conductores paralelos"]
  },
  {
    n: "7", titulo: "Interacción magnética", bloque: 2, romano: ["VII"],
    video: { slug: "unidad-07", texto: "Lorentz, fuerza sobre conductores, torque, galvanómetro y motor · 4:34" },
    puntos: ["7.1 Lorentz (10/42)", "7.2 Fuerza sobre conductores", "7.3 Torque y momento magnético"],
    guia: "guia-de-estudio/unidad-07/index.html",
    clases: ["07-clases-grabadas/transcripciones/07_InteraccionMagnetica.md"],
    practico: ["01-guias-problemas/practicos-intensivo-lazarte/07-interaccion-magnetica.pdf"],
    resueltos: ["03-parciales/practicos/lazarte-maglione-2025/resolucion-2do-parcial-practico.pdf"],
    lab: [],
    practicoTipos: ["P7 Partícula en E y B", "P9 Fuerza entre conductores", "P10 Torque sobre espira"]
  },
  {
    n: "8", titulo: "Inducción electromagnética", bloque: 2, romano: ["VIII"],
    video: { slug: "unidad-08", texto: "Faraday–Lenz, fem de movimiento, inductancia y RL · 3:45" },
    puntos: ["8.1 Faraday-Lenz", "8.2 fem por movimiento", "8.3 Campos inducidos", "8.4 Inductancia", "8.5 Energía", "8.6 RL"],
    guia: "guia-de-estudio/unidad-08/index.html",
    clases: ["07-clases-grabadas/transcripciones/08_InduccionElectromagnetica.md"],
    practico: ["01-guias-problemas/practicos-intensivo-lazarte/08-induccion-electromagnetica.pdf"],
    resueltos: ["03-parciales/practicos/lazarte-maglione-2025/resolucion-2do-parcial-practico.pdf"],
    lab: [["IX", "Ley de Faraday"]],
    practicoTipos: ["P8 Faraday con B(t)"]
  },
  {
    n: "9", titulo: "Propiedades magnéticas de la materia", bloque: 3, romano: ["IX"],
    video: [{ slug: "unidad-09-corto", texto: "B, H y M, los tres materiales, histéresis y Hopkinson · 3:47" },
      { slug: "unidad-09", texto: "Clase completa: B, H y M, los tres materiales, histéresis, Hopkinson e imanes · 11:02", ancho: true }],
    puntos: ["9.1 M, H, B (7/42)", "9.2 Histéresis", "9.3 Hopkinson", "9.4 Imanes"],
    guia: "guia-de-estudio/unidad-09/index.html",
    clases: ["07-clases-grabadas/transcripciones/09_PropiedadesMagneticas.md"],
    practico: ["01-guias-problemas/practicos-intensivo-lazarte/09-propiedades-magneticas.pdf"],
    resueltos: [],
    lab: []
  },
  {
    n: "10", titulo: "Corriente alterna", bloque: 3, romano: ["XI"],
    video: [{ slug: "unidad-10-corto", texto: "Fasores, R, L y C, RLC, resonancia y potencia · 3:34" },
      { slug: "unidad-10", texto: "Clase completa: fasores, R, L y C, RLC, resonancia y potencia · 9:50", ancho: true }],
    puntos: ["10.1 Fasores", "10.2 R, L, C y reactancias (5/42)", "10.3 RLC y resonancia", "10.4 Potencia"],
    guia: "guia-de-estudio/unidad-10/index.html",
    clases: ["07-clases-grabadas/transcripciones/11_CorrienteAlterna.md"],
    practico: [], resueltos: [],
    lab: [],
    practicoTipos: ["P11 Impedancia en R, L, C"],
    nota: "En el programa 2005 y en las clases grabadas es la unidad XI."
  },
  {
    n: "11", titulo: "Ondas, ecuaciones de Maxwell y ondas EM", bloque: 3, romano: ["X"],
    video: { slug: "unidad-11", texto: "Maxwell integral y diferencial, ondas EM y Poynting · 5:05" },
    puntos: ["11.1 Ecuación de onda", "11.2 Maxwell integral (10/42)", "11.3 Maxwell diferencial (7/42)", "11.4 Poynting (5/42)"],
    guia: "guia-de-estudio/unidad-11/index.html",
    clases: ["07-clases-grabadas/transcripciones/10a_TeoriaOndulatoria_1.md", "07-clases-grabadas/transcripciones/10b_TeoriaOndulatoria_2.md"],
    practico: [], resueltos: [],
    lab: [["XI", "Ondas"]],
    extra: ["08-otros/resumen-oscilaciones-mas.pdf"],
    nota: "En el programa 2005 y en las clases grabadas es la unidad X."
  },
  {
    n: "12", titulo: "Óptica", bloque: 3, romano: ["XII"],
    video: { slug: "unidad-12", texto: "Clase completa: rayos, espejos, lentes, interferencia, difracción y polarización · 12:28", ancho: true },
    puntos: ["12.1–12.3 Óptica geométrica (nuevo)", "12.4 Interferencia", "12.5 Difracción", "12.6 Polarización"],
    guia: "guia-de-estudio/unidad-12/index.html",
    clases: ["07-clases-grabadas/transcripciones/12a_FisicaOndulatoria_1.md", "07-clases-grabadas/transcripciones/12b_FisicaOndulatoria_2.md"],
    practico: [], resueltos: [],
    lab: [["X", "Interferencia y difracción"]]
  },
  {
    n: "A", titulo: "Acústica (programa viejo, confirmar si entra)", bloque: 3, romano: ["XII"],
    puntos: ["A.1 Sonido", "A.2 Decibel", "A.3 Doppler (4/42)"],
    clases: ["07-clases-grabadas/transcripciones/12a_FisicaOndulatoria_1.md", "07-clases-grabadas/transcripciones/12b_FisicaOndulatoria_2.md"],
    practico: [], resueltos: [],
    lab: [["XII", "Acústica: tubo de Kundt"]]
  }
];

// Material que sirve para todas las unidades
window.GENERAL = {
  teoria: [
    "05-teoria/teoria-perez-lucero-lazarte.pdf",
    "05-teoria/teorico-chiappero.pdf",
    "05-teoria/filminas-primer-parcial-teorico.pdf",
    "05-teoria/formulas-1er-parcial-ignacio.pdf",
    "04-coloquio/resumen-coloquio-2022-02-prandi.pdf"
  ],
  practico: [
    "01-guias-problemas/cuadernillo-problemas-2025-catedra.pdf",
    "01-guias-problemas/guia-rocchietti.pdf",
    "02-solucionarios/solucionario-guia-rocchietti.pdf",
    "02-solucionarios/solucionario-fisica-2-escaneado.pdf",
    "02-solucionarios/carpeta-pablo-condori.pdf"
  ],
  programa: "00-programa/programa-fisica-2-plan-2005.pdf"
};

// Videos de laboratorio (se ven en "Videos cortos" y en guia-de-estudio/laboratorio).
window.VIDEOS_LAB = [
  { slug: "lab-01-02", titulo: "Labs 1 y 2", texto: "Electrostática y capacitores · 4:43" },
  { slug: "lab-03-07", titulo: "Labs 3 a 7", texto: "Ohm, Kirchhoff, Wheatstone, potenciométrico y RC · 6:14" },
  { slug: "lab-08-11", titulo: "Labs 8 a 11", texto: "Faraday, galvanómetro de tangentes, refracción e interferencia · 5:37" }
];

// Podcast de toda la materia (tarjeta en "Audios" y "Videos cortos"). caps = [segundo, título].
window.PODCAST = {
  path: "guia-de-estudio/audios/fisica-2-en-media-hora.mp3",
  guion: "guia-de-estudio/audios/guiones/fisica-2-en-media-hora.md",
  titulo: "Física 2 en media hora", dura: "29:42",
  texto: "Las doce unidades en una charla, sin laboratorios, con más tiempo para lo que más sale en coloquios y parciales.",
  caps: [
    [0, "Cómo te toman y qué sale más"],
    [61, "Unidad 1 · Campo eléctrico y Gauss"],
    [198, "Unidad 2 · Potencial y gradiente"],
    [267, "Unidad 3 · Dieléctricos y capacitores"],
    [462, "Unidad 4 · Corriente y fem"],
    [549, "Unidad 5 · Circuitos e instrumentos"],
    [693, "Unidad 6 · Campo magnético"],
    [780, "Unidad 7 · Fuerza de Lorentz"],
    [969, "Unidad 8 · Inducción"],
    [1101, "Unidad 9 · Materiales magnéticos"],
    [1252, "Unidad 10 · Corriente alterna"],
    [1361, "Unidad 11 · Ecuaciones de Maxwell"],
    [1609, "Unidad 12 · Óptica"],
    [1698, "Repaso relámpago y cierre"]
  ]
};
