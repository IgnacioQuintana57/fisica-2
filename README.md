# Física II — Examen libre (FCEFyN · UNC)

Repo de estudio para rendir Física II libre. Plan 2005, 12 unidades.

## Para estudiar: el portal

Todo el repo en una sola página: el plan del día con sus checks, las guías, cada unidad con su material (clases, transcripción, podcast, prácticos, resoluciones, lab), los audios y un visor para PDF, imágenes y .md.

```bash
git pull
npm start        # abre http://localhost:4321
npm run lan      # para usarlo también desde la tablet o el celu (misma wifi)
```

En Windows también sirve doble clic en `estudiar.cmd` (en Mac, `estudiar.command`). Solo necesita Node 18 o más, sin `npm install`.

**En la tablet:** con `npm run lan` corriendo en la compu, tocá *Abrir en la tablet* (abajo en el menú) y escaneá el QR con la tablet en la misma wifi. Después agregalo a la pantalla de inicio (Safari → Compartir → Agregar a inicio, o Chrome → ⋮ → Agregar a la pantalla principal) y se abre como una app. En pantallas táctiles los PDF se abren con un visor propio que dibuja página por página y recuerda dónde quedaste. Ojo: con `lan` cualquiera en esa wifi puede abrirlo, usalo en tu casa.

Lo que tildás (en el portal, en el plan o en las guías) se guarda en `progreso/*.json`. Hacé commit y push de esa carpeta de vez en cuando: así Claude ve tu avance y reacomoda el plan.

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
| `portal/` | El portal de estudio (`npm start`) |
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
