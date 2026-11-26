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

**En la tablet (Android, sin la compu):** el portal corre en la tablet misma con Termux. Se instala una vez:

1. Instalá **Termux** desde F-Droid (la versión de Play Store está vieja y no anda).
2. En GitHub creá un token: Settings → Developer settings → Personal access tokens → *Fine-grained*, con acceso solo a `fisica-2` y permiso **Contents: Read and write**.
3. En Termux:
   ```sh
   pkg update && pkg install -y git nodejs-lts
   git config --global credential.helper store
   git clone --depth 1 https://github.com/IgnacioQuintana57/fisica-2 ~/fisica-2
   sh ~/fisica-2/portal/termux.sh
   ```
   El clone pide usuario (`IgnacioQuintana57`) y contraseña: ahí va el **token**. Queda guardado. Ocupa unos 750 MB.

Para estudiar: abrí Termux y escribí `estudiar`. Trae lo nuevo del repo si hay internet y abre el portal en Chrome. Sin internet funciona igual con lo que ya tiene. Con *Agregar a la pantalla principal* en Chrome queda como app (Termux tiene que estar abierto atrás).

**Sincronizar:** el botón ⟳ del menú sube lo que tildaste y trae lo nuevo (guías nuevas, material). En la compu, lo mismo o `npm run sync`. Cada dispositivo guarda su avance en su propia carpeta (`progreso/<dispositivo>/`) y el portal junta todo quedándose con lo último que tocaste, así que nunca hay conflictos.

**En la tablet con la compu prendida (misma wifi):** también podés correr `npm run lan` en la compu y tocar *Abrir en la tablet* para escanear un QR. Ojo: así cualquiera en esa wifi puede abrirlo.

Lo que tildás (en el portal, en el plan o en las guías) se guarda en `progreso/`. Sincronizá seguido (botón ⟳): así Claude ve tu avance y reacomoda el plan.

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
