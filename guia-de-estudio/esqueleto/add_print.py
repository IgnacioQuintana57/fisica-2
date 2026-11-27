#!/usr/bin/env python3
"""Inserta (o actualiza) el bloque de Imprimir / PDF A4 de imprimir.html en una o más guías.

Uso: python3 guia-de-estudio/esqueleto/add_print.py guia-de-estudio/unidad-XX/index.html [...]
Es idempotente: si la página ya tiene el bloque <!--IMPRIMIR-->…<!--/IMPRIMIR-->, lo reemplaza por la versión actual.
"""
import re, sys
from pathlib import Path

SNIP = (Path(__file__).resolve().parent / "imprimir.html").read_text(encoding="utf8").strip()

def apply(page: Path):
    s = page.read_text(encoding="utf8")
    if "<!--IMPRIMIR-->" in s:
        s = re.sub(r"<!--IMPRIMIR-->.*?<!--/IMPRIMIR-->", lambda m: SNIP, s, count=1, flags=re.S)
    elif "</body>" in s:
        s = s.replace("</body>", SNIP + "\n</body>", 1)
    else:
        s = s.rstrip() + "\n\n" + SNIP + "\n"
    page.write_text(s, encoding="utf8")
    print("imprimir:", page)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for a in sys.argv[1:]:
        apply(Path(a))
