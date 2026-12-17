# Física II — Examen libre (FCEFyN · UNC)

Repo de estudio para rendir Física II libre. Plan 2005, 12 unidades.

## Para estudiar: el portal

Todo el repo en una sola página: el plan del día con sus checks, las guías, cada unidad con su material (clases, transcripción, podcast, prácticos, resoluciones, lab), los audios y un visor para PDF, imágenes y .md.

### Online (tablet, celu, cualquier compu)

**https://ignacioquintana57.github.io/fisica-2/**

Se publica solo con cada push a `main` (workflow `.github/workflows/pages.yml`). En la tablet: Chrome → ⋮ → *Agregar a la pantalla principal* y queda como app.

Para que se guarde lo que tildás: abajo en el menú, **Conectar GitHub**, una vez por dispositivo. Pide un token *fine-grained* con acceso solo a `fisica-2` y permiso **Contents: Read and write** (que venza después del examen). Lo tildado se sube a `progreso/<dispositivo>/` a los pocos segundos; si no hay internet queda en el navegador y se sube cuando vuelve. Sin token igual podés estudiar, pero lo que tildes queda solo en ese navegador.

### En la compu, local

```bash
git pull
npm start        # abre http://localhost:4321
```

En Windows también sirve doble clic en `estudiar.cmd`. Solo necesita Node 18 o más, sin `npm install`. Lo tildado queda en `progreso/<compu>/`; el botón **⟳ Sincronizar** (o `npm run sync`) lo sube y trae lo nuevo.

Cada dispositivo escribe solo en su carpeta de `progreso/` y el portal junta todas quedándose con lo último que tocaste, así que no hay conflictos entre la compu, la tablet y la web.

<details><summary>Otras formas (sin internet en la tablet: Termux · misma wifi: npm run lan)</summary>

**Termux (Android, funciona sin internet):** Termux desde F-Droid, después `pkg install -y git nodejs-lts`, `git config --global credential.helper store`, `git clone --depth 1 https://github.com/IgnacioQuintana57/fisica-2 ~/fisica-2` y `sh ~/fisica-2/portal/termux.sh`. Para estudiar: `estudiar`.

**Misma wifi:** `npm run lan` en la compu y *Abrir en la tablet* muestra un QR.
</details>

## El examen (en orden)

1. **Laboratorio (escrito)**: explicar cada experiencia: qué se hizo, materiales, qué se buscaba, gráficos y su interpretación, fórmulas.
2. **Práctico**: 5 problemas.
3. **Coloquio (teórico)**: desarrollar 3 temas del programa. Solo si se aprobaron los dos anteriores.

## Cómo está organizado

| Carpeta | Contenido |
|---|---|
| `00-programa/` | Programa oficial |
| `01-guias-problemas/` | Cuadernillo 2025 de la cátedra y prácticos del intensivo |
| `02-solucionarios/` | Resoluciones de la guía |
| `03-parciales/` | Parciales prácticos y teóricos de años anteriores, y finales 2020 (incluido uno libre) |
| `04-coloquio/` | Modelos de coloquio, "salidores", pregunteros |
| `05-teoria/` | Apuntes de Chiappero y de Pérez Lucero-Lazarte, filminas, fórmulas |
| `06-laboratorio/` | Consignas e informes de laboratorio |
| `07-clases-grabadas/` | Índice de videos (los videos quedan en Drive) |
| `08-otros/` | Material suelto |
| `guia-de-estudio/` | La guía propia tema por tema (`unidad-01-02/`) y el plan vigente al 17/12 (`plan/`) |
| `guia-de-estudio/videos/` | Videos propios: los 11 laboratorios y un resumen por unidad. Se ven en la ficha de cada lab y en la página de cada unidad |
| `guia-de-estudio/audios/` | Podcast de toda la materia en media hora (`fisica-2-en-media-hora.mp3`) y los guiones |
| `portal/` | El portal de estudio (`npm start` local, o publicado en GitHub Pages) |
| `progreso/` | Lo que fuiste tildando |

## Índices

- [`INDICE-ARCHIVOS.md`](INDICE-ARCHIVOS.md): cada archivo, qué es y de qué Drive salió.
- [`07-clases-grabadas/INDICE-VIDEOS.md`](07-clases-grabadas/INDICE-VIDEOS.md): videos por unidad.
- `INDICE-POR-UNIDAD.md`: *(próximo)* el programa desarmado, con dónde estudiar cada punto.
- [`PLAN-DE-ESTUDIO.md`](PLAN-DE-ESTUDIO.md): el primer plan de 13 días (reemplazado por `guia-de-estudio/plan/`, el cronograma al 17/12).
- [`PENDIENTES.md`](PENDIENTES.md): lo que falta traer.

## Unidades del programa

1. Campo eléctrico y Ley de Gauss
2. Potencial y energía del campo eléctrico
3. Propiedades eléctricas de la materia y capacitores
4. Corriente eléctrica
5. Circuitos eléctricos
6. Campo magnético
7. Interacción magnética
8. Inducción electromagnética
9. Propiedades magnéticas de la materia
10. Teoría ondulatoria, ecuaciones de Maxwell, ondas EM
11. Corriente alterna
12. Óptica física y acústica

**Laboratorios:** I Video campo eléctrico · II Electrostática · III Ley de Ohm · IV Kirchhoff · V Puente de Wheatstone · VI Circuito potenciométrico · VII Circuito RC · VIII Galvanómetro de tangentes · IX Ley de Faraday · X Interferencia y difracción · XI Ondas · XII Acústica (tubo de Kundt)

> Repo privado: el material es de compañeros y de la cátedra. No hacerlo público.
