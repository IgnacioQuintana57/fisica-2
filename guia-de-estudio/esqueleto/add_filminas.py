#!/usr/bin/env python3
"""Pone filminas en grande dentro de la teoría, junto a lo que explican.

Uso: python3 guia-de-estudio/esqueleto/add_filminas.py <pagina-o-fuente.html> [...] <fuentes/filminas.py>

- El último argumento es el archivo con la lista FILMINAS (ver unidad-01-02/fuentes/filminas.py).
- Sirve tanto para la página armada (index.html) como para las fuentes tN.html: cada entrada se aplica
  donde encuentra su ancla y se saltea donde no.
- En la página agrega también el CSS (.fil) y hace que el visor de filminas (lightbox) las abra.
- Es idempotente: una figura con la misma data-k no se vuelve a poner.
"""
import re, runpy, sys
from pathlib import Path

CSS = """
/* Filminas en grande dentro de la teoría (esqueleto/add_filminas.py) */
.fil { margin: 14px 0 16px; }
.fil-g { display: grid; gap: 8px; grid-template-columns: minmax(0, 1fr); }
.fil-g.multi { grid-template-columns: repeat(auto-fit, minmax(min(100%, 320px), 1fr)); }
.fil .sl { display: block; width: 100%; padding: 0; border: 1px solid var(--line); border-radius: 8px; background: #fff; cursor: zoom-in; overflow: hidden; position: relative; }
.fil .sl:hover, .fil .sl:focus-visible { border-color: var(--accent); }
.fil .sl img { display: block; width: 100%; height: auto; aspect-ratio: 16/9; object-fit: contain; }
.fil .sl span { position: absolute; left: 6px; bottom: 6px; font-family: var(--f-mono); font-size: 11px; background: rgba(0,0,0,.6); color: #fff; padding: 1px 6px; border-radius: 4px; }
.fil figcaption { font-size: 14px; color: var(--muted); margin-top: 6px; line-height: 1.45; }
.fil figcaption b { color: var(--ink); font-family: var(--f-mono); font-size: 12px; font-weight: 600; }
@media print { .fil { break-inside: avoid; } .fil-g.multi { grid-template-columns: 1fr 1fr; } .fil .sl img { max-height: 70mm; } .fil .sl span { display: none; } }
"""

CITA = re.compile(r'\{\{Q |<blockquote class="clase"')


def figure(key, nums, cap, carpeta):
    btns = "".join(
        f'<button type="button" class="sl" data-n="{n}" aria-label="Filmina {n}, ampliar">'
        f'<img src="{carpeta}/f{n:03d}.webp" alt="Filmina {n} de Pérez Lucero y Lazarte" loading="lazy"><span>{n}</span></button>'
        for n in nums)
    lab = f"Filmina {nums[0]}" if len(nums) == 1 else "Filminas " + ", ".join(map(str, nums))
    cls = "fil-g multi" if len(nums) > 1 else "fil-g"
    return (f'    <figure class="fil" data-k="{key}"><div class="{cls}">{btns}</div>'
            f'<figcaption><b>{lab}</b> · {cap}</figcaption></figure>\n')


def insert_point(s, anchor):
    kind, _, text = anchor.partition(":")
    if kind == "antes":
        i = s.find(text)
        if i < 0:
            return None
        return s.rfind("\n", 0, i) + 1
    tag = kind  # h3 / h4
    m = re.search(r"<%s[^>]*>\s*%s" % (tag, re.escape(text)), s)
    if not m:
        return None
    start = s.find("\n", m.end()) + 1
    # fin de la subsección: próximo h3/h4 o fin de la hoja
    nxt = re.compile(r"<h[34][ >]|\n  </div>\n").search(s, start)
    end = nxt.start() if nxt else len(s)
    seg = s[start:end]
    cita = CITA.search(seg)
    lim = cita.start() if cita else len(seg)
    sym = seg.find('<details class="symbols">')
    if 0 <= sym < lim:
        j = seg.find("</details>", sym)
        return start + seg.find("\n", j) + 1
    p = seg.find("</p>")
    if 0 <= p:
        return start + seg.find("\n", p) + 1
    return start


def apply(page: Path, entries, carpeta):
    s = page.read_text(encoding="utf8")
    done = skipped = 0
    for key, anchor, nums, cap in entries:
        if f'data-k="{key}"' in s:
            continue
        i = insert_point(s, anchor)
        if i is None:
            skipped += 1
            continue
        s = s[:i] + figure(key, nums, cap, carpeta) + s[i:]
        done += 1
    if "<html" in s or "<style>" in s:  # página armada
        if ".fil-g" not in s:
            s = s.replace("</style>", CSS + "</style>", 1)
        s = s.replace("querySelectorAll('.slides .sl')", "querySelectorAll('.slides .sl, .fil .sl')")
    page.write_text(s, encoding="utf8")
    print(f"filminas: {page} · {done} nuevas · {skipped} sin ancla acá")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    m = runpy.run_path(sys.argv[-1])
    for a in sys.argv[1:-1]:
        apply(Path(a), m["FILMINAS"], m.get("CARPETA", "media/filminas"))
