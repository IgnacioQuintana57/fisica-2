# Guía de estudio

Páginas HTML (se abren en el navegador). Versiones publicadas:

- **Plan y avance** (tildable): https://claude.ai/artifact/U9pu4Yqp9a8m7gC88vTd6c (`plan/index.html`)
- Unidades I y II: https://claude.ai/artifact/2Uw864kJm1JG8JjA85okxH (`unidad-01-02/index.html`)
- Unidad III: en el portal (`unidad-03/index.html`). Se arma entera con `python3 guia-de-estudio/unidad-03/fuentes/gen_pagina.py`.
- **Laboratorio**: fichas de las 11 prácticas de la guía oficial 2025, en el portal (`laboratorio/index.html`). Se arma con `python3 guia-de-estudio/laboratorio/fuentes/gen_pagina.py`; las fichas están en `laboratorio/fuentes/fichas.html` y las figuras recortadas de la guía en `laboratorio/media/`.
- Unidad VIII (exprés): en el portal (`unidad-08/index.html`). Se arma con `python3 guia-de-estudio/unidad-08/fuentes/gen_pagina.py`.
- Unidad IX (exprés): en el portal (`unidad-09/index.html`). Se arma con `python3 guia-de-estudio/unidad-09/fuentes/gen_pagina.py`.
- Unidad X (exprés): en el portal (`unidad-10/index.html`). Se arma con `python3 guia-de-estudio/unidad-10/fuentes/gen_pagina.py`.
- Unidad XI (exprés): en el portal (`unidad-11/index.html`). Se arma con `python3 guia-de-estudio/unidad-11/fuentes/gen_pagina.py`.
- Unidad XII (exprés): en el portal (`unidad-12/index.html`). Se arma con `python3 guia-de-estudio/unidad-12/fuentes/gen_pagina.py`.
- Unidad VII: en el portal (`unidad-07/index.html`). Se arma con `python3 guia-de-estudio/unidad-07/fuentes/gen_pagina.py`.
- Unidad VI: en el portal (`unidad-06/index.html`). Se arma con `python3 guia-de-estudio/unidad-06/fuentes/gen_pagina.py`; la ficha del Lab 9 toma las figuras de `laboratorio/media/`.
- Unidad V: en el portal (`unidad-05/index.html`). Se arma con `python3 guia-de-estudio/unidad-05/fuentes/gen_pagina.py`; reusa el CSS de prioridades de la Unidad IV.
- **Práctico de examen**: todos los parciales y finales del repo resueltos, por tipo de problema (P1–P11), en el portal (`practico-examenes/index.html`), más la hoja de fórmulas para imprimir (`practico-examenes/hoja-formulas.pdf`, 2 carillas A4). Se arma con `python3 guia-de-estudio/practico-examenes/fuentes/gen_pagina.py`.
- Unidad IV: en el portal (`unidad-04/index.html`). Se arma con `python3 guia-de-estudio/unidad-04/fuentes/gen_pagina.py`. Desde esta unidad cada punto va marcado **SÍ O SÍ** o **Para tener en cuenta** (clases `.prio` y `.prio-box`, el CSS está en su `gen_pagina.py`).

## Esqueleto para las próximas unidades

El formato de las Unidades I y II (teoría desarrollada con citas de las clases, 3 ejercicios resueltos al principio de cada práctico y todos los prácticos al final) está documentado en [esqueleto/README.md](esqueleto/README.md), con plantillas, el script que arma la página (`build_unit.py`) y el de verificación (`check_page.cjs`). Las fuentes de cada unidad quedan en `unidad-XX/fuentes/`.

- Ayuda memoria para el coloquio (imprimible, una hoja A4 por tema): `ayuda-memoria/bloque-1.pdf`, `bloque-2.pdf`, `bloque-3.pdf` y `todos.pdf`. Se arma con `python3 guia-de-estudio/ayuda-memoria/fuentes/gen.py` (los temas están en `fuentes/bloqueN.py`) y el PDF con Playwright. `papelito-1.html` tiene las tres hojas dibujadas a mano (3.4, 7.3, 11.5).
