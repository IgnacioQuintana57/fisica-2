# Esqueleto de las guías por unidad

Formato que se usó para las Unidades I y II (`unidad-01-02/index.html`) y que se sigue para el resto. Las fuentes de esas dos unidades están en `unidad-01-02/fuentes/u1/` y `u2/`: son el mejor ejemplo para copiar.

## Prioridades (desde la Unidad IV)

Con poco tiempo para el examen, cada guía marca qué hay que saber sí o sí:

- Arriba de la teoría de cada tema, un `<div class="prio-box must">` (o `read` si casi todo es para leer) que dice en dos líneas qué es SÍ O SÍ y qué es para tener en cuenta.
- Cada `<h4>` termina con `<span class="prio must">SÍ O SÍ</span>` o `<span class="prio read">Para tener en cuenta</span>` (después del texto, para no romper las anclas de las filminas).
- En "Qué se toma", una tabla `.prio-tab` por punto del programa y un recuadro "Si tenés una hora".
- SÍ O SÍ = sale en el coloquio (salidores), es un tipo de problema del práctico (P1–P11) o es una ficha de lab. El CSS está en `unidad-04/fuentes/gen_pagina.py` (`PRIO_CSS`).

## Estructura de cada tema

Cada tema es una `<section class="block tema" id="tema-N">` con tres partes, siempre en este orden: **① Teoría → ② Práctico → ③ Laboratorio**.

### ① Teoría (desarrollada, no resumida)

1. Podcast del tema arriba (`{{PODCAST:epN}}`).
2. Una `<div class="sheet">` por punto del programa. Su `<h3>` es el título del punto (con `id="t-..."` si el programa lo enlaza).
3. Debajo del `<h3>`, un `<p class="lead2">` con la pregunta o la idea que motiva el tema. Antes de cualquier fórmula.
4. El desarrollo, en subtítulos numerados `<h4>1. …</h4>`. Cada subtítulo sigue más o menos esta secuencia:
   - **La idea con palabras**, con una analogía si ayuda (lluvia y ventana para el flujo, curvas de nivel para las equipotenciales, pelota que cae para la energía).
   - **La fórmula**, en `<div class="formula">`, siempre seguida de su `<details class="symbols">` "¿Qué es cada letra?", con unidad entre corchetes.
   - **Cómo leerla**: qué pasa con los signos, casos límite y cómo cambia con la distancia.
   - **Cita de la clase** con `{{Q 01a 05:22}}texto{{/Q}}` (ver abajo).
   - Opcionales: `<p class="ex">` (ejemplo con números), `<p class="trap">` (error típico), `<p class="key">` (la regla para recordar) y `<p class="note">`.
5. Demostraciones en `<div class="deriv"><b>Demostración · …</b><ol class="steps">…`, explicando **cada paso intermedio** (de dónde sale, qué se simplifica y por qué). Siempre terminan con un control: un caso límite o la comparación con otro método.
6. **Filminas en grande dentro de la explicación**: cada subtítulo que tenga filminas de la cátedra lleva la(s) imagen(es) en grande justo después de su fórmula (o de su primer párrafo), con un epígrafe que dice qué mirar. Sobre todo en aplicaciones (Gauss, potencial de distribuciones, gradiente, casos de energía), que se estudian mejor desde el dibujo. Se listan en `fuentes/filminas.py` y se ponen con `python3 guia-de-estudio/esqueleto/add_filminas.py unidad-XX/index.html unidad-XX/fuentes/uN/t*.html unidad-XX/fuentes/filminas.py` (se abren en el mismo visor que la tira).
7. `<div class="watch">` con los minutos clave del video, la tira con todas las filminas del punto (`{{SLIDES:clave}}`) y los recortes (`{{CLIP:archivo}}`).

**Citas de las transcripciones** (`07-clases-grabadas/transcripciones/`): entre 4 y 8 por tema, de 2 a 5 oraciones cada una. Se corrige lo justo de Whisper ("efera" → "esfera", "Gaos" → "Gauss", números escritos bien) sin cambiar lo que dice el profesor. El minuto es el `[mm:ss]` del párrafo, y el ID del video va en `config.json` → `videos`.

### ② Práctico

1. Arriba, **3 ejercicios resueltos** (`<div class="sheet problem feat">`). Para cada uno:
   - `<div class="feat-tag">Ejercicio k de 3 · qué entrena</div>`.
   - `<h3>` con el **mismo título que tenía antes** si ya existía, porque los checks guardados dependen de ese texto. Nada adentro del `<h3>` salvo el texto.
   - Fuente con link al PDF, y dice si es el mismo ejercicio que otro de otra guía.
   - Enunciado: imagen o texto tipeado. Si la imagen del cuadernillo trae la solución, se recorta solo el enunciado (`…-enunciado.webp`).
   - `<details class="hint">` Pista.
   - `<details>` **Resolución paso a paso** escrita por nosotros (cada paso con un título en negrita, más un control final), seguida de la imagen de la resolución de la cátedra o de Calvo y un `<div class="answer">`.
   - Si la resolución de Calvo o de la cátedra tiene un error, se marca.
   - Se eligen ejercicios **que tengan resolución en el material**, en este orden de prioridad: parciales y finales, intensivo, cuadernillo, y Rocchietti con Calvo.
2. `<p class="more-link">` con link a `#todos-tN`.
3. El resto de los ejercicios **no va acá**: el script los pasa a la sección final.

### ③ Laboratorio

Queda como estaba (`{{LAB:N}}`).

### Sección final "Todos los prácticos"

`<section id="todos-practicos">` al final de la página, con un `<div class="part todos" data-part="practico" id="todos-tN">` por tema. Tiene el intensivo que no quedó arriba, el cuadernillo completo (cada uno dice si tiene resolución y dónde) y Rocchietti con Calvo. Al principio de cada grupo va la nota `extra` de `config.json`, que dice cuáles están resueltos arriba.

## Cómo armar una unidad nueva

1. Leer el tema en la página actual (teoría, problemas, lab) y las transcripciones de sus clases.
2. Mirar los enunciados y las resoluciones (`media/intensivo`, `media/cuadernillo`, `media/rocchietti`, `media/calvo`) y elegir los 3 destacados de cada tema. Verificar las cuentas.
3. Crear `unidad-XX/fuentes/uN/` con:
   - `config.json`: temas, notas `extra`, `videos`, `todos_titulo` y `nav_texto`.
   - `tN.html`: uno por tema, partiendo de `plantilla-tema.html`.
   - `feat.html`: partiendo de `plantilla-feat.html`, con un bloque `<!--FEATN-->` por tema.
4. Hacer una copia de la página y correr el armado:
   `python3 guia-de-estudio/esqueleto/build_unit.py unidad-XX/index.html unidad-XX/fuentes/uN`
   - Tiene que correr sobre la versión de la página en la que esos temas todavía tienen el práctico viejo completo.
   - Si la página es nueva y no tiene estilos del esqueleto, los agrega desde `estilos.css`.
5. Verificar:
   `node guia-de-estudio/esqueleto/check_page.cjs copia-vieja.html unidad-XX/index.html`
   - No se tiene que perder ningún check (PERDIDAS vacío).
   - No tiene que haber errores de MathJax.
   - En el celular el ancho tiene que ser 390.
   - Necesita `playwright` y `npm i mathjax@3.2.2` en la carpeta del script.
6. Autoevaluación: escribir `fuentes/autoeval.py` (tarjetas, V/F, múltiple opción, completar y relacionar; ver el de `unidad-01-02`) y correr
   `python3 guia-de-estudio/esqueleto/add_autoeval.py unidad-XX/index.html unidad-XX/fuentes/autoeval.py`.
   Priorizar preguntas de los teóricos y pregunteros reales (`03-parciales/teoricos/`, `04-coloquio/pregunteros/`), corrigiendo las respuestas que estén mal. No cambiar los `id` ya publicados.
7. El armado ya le pone el botón **🖨️ PDF A4** (ver abajo). En una página armada a mano: `python3 guia-de-estudio/esqueleto/add_print.py unidad-XX/index.html`.
8. Publicar el artifact de la página (con los archivos nuevos de `media/`), hacer commit y push.

## Imprimir / PDF A4

Cada guía tiene un botón **🖨️ PDF A4** en la barra de secciones (y en el portal, arriba a la derecha cuando estás en una guía). Abre un diálogo para elegir secciones y si van las pistas, las resoluciones escritas y las filminas; después imprime con el diálogo del navegador (Guardar como PDF o impresora, A4, con "Gráficos de fondo").

- Los desplegables salen abiertos ("¿Qué es cada letra?", pistas, resoluciones paso a paso).
- Las **imágenes dentro de desplegables** (resoluciones de la cátedra y de Calvo) no se imprimen: queda una línea "↳ … en la guía digital". Las imágenes de enunciados (fuera de desplegables) sí. Por eso los enunciados nunca van adentro de un `<details>`.
- Del práctico van solo los 3 ejercicios resueltos de cada tema: la sección final "Todos los prácticos" no se imprime nunca (ni aparece en el diálogo), se ve en la compu.
- Sin barra, checks, podcast, videos ni links de "ver clase". Cada tema arranca en hoja nueva.
- Todo vive en `imprimir.html` (CSS + JS). `add_print.py` lo inserta entre `<!--IMPRIMIR-->` y `<!--/IMPRIMIR-->`; si se cambia `imprimir.html`, se vuelve a correr sobre cada guía para actualizarla.

## Reglas que no se negocian

- Toda fórmula lleva su "¿Qué es cada letra?".
- Los ejercicios y resoluciones salen de las guías reales; no se inventan enunciados.
- Las resoluciones propias se marcan como tales cuando no hay oficial.
- No se cambian los títulos `<h3>` ni las claves `data-k` existentes, porque ahí se guarda el avance.
- Tiene que funcionar en la tablet y el celular: nada que desborde de ancho.
