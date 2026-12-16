# Práctico de examen

- `index.html`: guía con los 46 problemas de parciales y finales del repo (2020–2026), ordenados por tipo P1–P11, con receta, pista, resultado y resolución paso a paso. Al final, parciales de otras comisiones con respuestas cortas.
- `hoja-formulas.html` / `hoja-formulas.pdf`: hoja de fórmulas para imprimir (2 carillas A4).

Cómo se arma (desde la raíz del repo):

1. Renderizar las páginas de los PDF de `03-parciales/` con `pdftoppm` en una carpeta temporal (ver los nombres en `fuentes/recortes.py`) y correr `python3 guia-de-estudio/practico-examenes/fuentes/recortes.py <carpeta>`.
2. `python3 guia-de-estudio/practico-examenes/fuentes/gen_pagina.py` (el contenido está en `fuentes/contenido.py`).
3. `python3 guia-de-estudio/practico-examenes/fuentes/calculos.py` repite todas las cuentas.
4. El PDF de la hoja se imprime con Playwright (A4, sin márgenes, fondo activado) o desde el navegador.
