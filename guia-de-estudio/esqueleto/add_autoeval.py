#!/usr/bin/env python3
"""Inserta (o actualiza) la autoevaluación de una guía.

Uso: python3 guia-de-estudio/esqueleto/add_autoeval.py guia-de-estudio/unidad-XX/index.html guia-de-estudio/unidad-XX/fuentes/autoeval.py

- Las preguntas viven en fuentes/autoeval.py (ver el de unidad-01-02 como ejemplo).
- Reemplaza <section class="block" id="vf"> por la versión nueva con los datos en JSON.
- Pone el motor (autoeval.html) entre <!--AUTOEVAL--> y <!--/AUTOEVAL-->, antes del bloque de imprimir.
- Saca el V/F viejo (el script con getElementById("quiz")) si lo encuentra.
- En "completar" mezcla las opciones de cada espacio (fijo según el id) para que la correcta no sea siempre la primera.
Es idempotente.
"""
import json, random, re, runpy, sys
from pathlib import Path

ENGINE = (Path(__file__).resolve().parent / "autoeval.html").read_text(encoding="utf8").strip()


def load(src: Path):
    m = runpy.run_path(str(src))
    comp = []
    for q in m.get("COMPLETAR", []):
        q = dict(q)
        bl = []
        for i, b in enumerate(q["blanks"]):
            ops = list(b["ops"])
            idx = list(range(len(ops)))
            random.Random(f'{q["id"]}-{i}').shuffle(idx)
            bl.append({"ops": [ops[j] for j in idx], "ok": idx.index(b["ok"])})
        q["blanks"] = bl
        comp.append(q)
    data = {
        "ns": m["NS"], "temas": m["TEMAS"],
        "tarjetas": m.get("TARJETAS", []), "vf": m.get("VF", []), "mo": m.get("MO", []),
        "completar": comp, "relacionar": m.get("RELACIONAR", []),
    }
    ids = {}
    for k in ("tarjetas", "vf", "mo", "completar", "relacionar"):
        for q in data[k]:
            key = (k, q["id"])
            if key in ids:
                sys.exit(f"id repetido en {k}: {q['id']}")
            ids[key] = 1
    for q in data["mo"]:
        assert 0 <= q["ok"] < len(q["ops"]), q["id"]
    return m, data


def section(m, data):
    js = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    n = len(data["vf"]) + len(data["mo"]) + len(data["completar"]) + len(data["relacionar"])
    return (
        '<section class="block" id="vf">\n'
        f'  <div class="sec-head"><h2>{m.get("TITULO", "Autoevaluación")}</h2><span class="score" id="score">{n} preguntas</span></div>\n'
        f'  <p class="lead">{m.get("LEAD", "")}</p>\n'
        '  <div class="ae" id="ae"></div>\n'
        + (f'  <p class="note">{m["NOTA"]}</p>\n' if m.get("NOTA") else "")
        + f'  <script type="application/json" id="ae-data">{js}</script>\n'
        '</section>'
    )


def apply(page: Path, src: Path):
    m, data = load(src)
    s = page.read_text(encoding="utf8")
    sec = section(m, data)
    pat = re.compile(r'<section class="block" id="vf">.*?</section>', re.S)
    if pat.search(s):
        s = pat.sub(lambda _: sec, s, count=1)
    elif '<section class="block" id="coloquio">' in s:
        s = s.replace('<section class="block" id="coloquio">', sec + '\n\n<section class="block" id="coloquio">', 1)
    else:
        s = s.replace("</main>", sec + "\n</main>", 1)
    # V/F viejo
    s = re.sub(r'<script>\s*\(function \(\) \{\s*var items = \[(?:(?!</script>).)*?getElementById\("quiz"\)(?:(?!</script>).)*</script>\n?', "", s, flags=re.S)
    # motor
    if "<!--AUTOEVAL-->" in s:
        s = re.sub(r"<!--AUTOEVAL-->.*?<!--/AUTOEVAL-->", lambda _: ENGINE, s, count=1, flags=re.S)
    elif "<!--IMPRIMIR-->" in s:
        s = s.replace("<!--IMPRIMIR-->", ENGINE + "\n\n<!--IMPRIMIR-->", 1)
    elif "</body>" in s:
        s = s.replace("</body>", ENGINE + "\n</body>", 1)
    else:
        s = s.rstrip() + "\n\n" + ENGINE + "\n"
    # link en la barra
    if 'href="#vf"' not in s:
        s = re.sub(r'(<a href="#repaso">[^<]*</a>)', r'\1\n    <a href="#vf">Autoevaluación</a>', s, count=1)
    page.write_text(s, encoding="utf8")
    c = {k: len(v) for k, v in data.items() if isinstance(v, list)}
    print("autoeval:", page, c)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    apply(Path(sys.argv[1]), Path(sys.argv[2]))
