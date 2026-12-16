#!/usr/bin/env python3
"""Recorta los enunciados de los exámenes (03-parciales/) a media/ex/*.webp.
Las páginas de PDF se renderizan antes con pdftoppm (ver README de esta guía); las fracciones son (x0, y0, x1, y1) de la imagen."""
import sys
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parents[3]
SCR = Path(sys.argv[1])  # carpeta con los renders de pdftoppm
OUT = R / "guia-de-estudio/practico-examenes/media/ex"
P = R / "03-parciales"
J = {
 "p1-2025": P / "practicos/lazarte-maglione-2025/1er-parcial-practico.jpg",
 "p2-2025": P / "practicos/lazarte-maglione-2025/2do-parcial-practico.jpg",
 "libre": P / "finales/2020-final-libre.jpg",
 "regular": P / "finales/2020-final-regular.jpg",
 "v1": P / "practicos/2020-pablo/06.jpg",
 "r23-1": SCR / "r23h-1.jpg", "r23-2": SCR / "r23h-2.jpg",
 "s1": SCR / "s09-1.jpg", "s2": SCR / "s09-2.jpg", "s3": SCR / "s09-3.jpg", "s4": SCR / "s09-4.jpg",
 "p26": SCR / "z-1.jpg",
 "cel3": SCR / "cel-03.jpg", "f22": SCR / "hc-10.jpg",
}
PX = {  # en píxeles cuando la imagen es una foto
 "p1-2025-1": ("p1-2025", 120, 125, 1000, 300), "p1-2025-2": ("p1-2025", 100, 315, 1010, 500),
 "p1-2025-3": ("p1-2025", 100, 505, 1020, 705), "p1-2025-4": ("p1-2025", 85, 705, 1090, 1040),
 "p1-2025-5": ("p1-2025", 80, 1070, 1110, 1425),
 "p2-2025-1": ("p2-2025", 140, 100, 1010, 390), "p2-2025-2": ("p2-2025", 120, 390, 1040, 745),
 "p2-2025-3": ("p2-2025", 110, 740, 1050, 990), "p2-2025-4": ("p2-2025", 100, 1000, 1110, 1265),
 "p2-2025-5": ("p2-2025", 100, 1258, 1040, 1480),
 "libre-p2": ("libre", 15, 115, 995, 475), "libre-p3": ("libre", 20, 490, 995, 958),
 "libre-p4": ("libre", 15, 975, 990, 1282), "libre-p5": ("libre", 1010, 110, 2032, 592),
 "libre-p6": ("libre", 1010, 610, 2036, 1278),
 "regular-p2": ("regular", 5, 130, 1095, 530), "regular-p3": ("regular", 5, 535, 1095, 1070),
 "regular-p4": ("regular", 1110, 140, 2215, 505), "regular-p5": ("regular", 1110, 510, 2215, 1072),
 "v1-p2": ("v1", 20, 25, 706, 287), "v1-p3": ("v1", 25, 315, 700, 627), "v1-p4": ("v1", 20, 655, 700, 890),
 "v1-p5": ("v1", 740, 15, 1362, 410), "v1-p6": ("v1", 740, 425, 1362, 892),
 "cel-var-1": ("cel3", 90, 20, 1050, 280),
}
FR = {  # fracciones para los renders de PDF
 "r23-1": ("r23-1", .04, 100/842, .98, 196/842), "r23-2": ("r23-1", .04, 245/842, .98, 386/842),
 "r23-3": ("r23-1", .04, 424/842, .98, 563/842), "r23-4": ("r23-1", .04, 603/842, .98, 770/842),
 "r23-5": ("r23-2", .04, 42/842, .98, 300/842),
 "s1-1": ("s1", 0, 0, 1, .435), "s1-2": ("s1", 0, .44, 1, .62), "s1-3": ("s1", 0, .645, 1, 1),
 "s2-1": ("s2", 0, 0, 1, .395), "s2-2": ("s2", 0, .43, 1, .50), "s2-3": ("s2", 0, .50, 1, 1),
 "s3-3": ("s3", 0, .555, 1, .99),
 "s4-1": ("s4", 0, .05, 1, .19), "s4-2": ("s4", 0, .19, 1, .64), "s4-3": ("s4", 0, .66, 1, .95),
 "f22-1": ("f22", .16, .152, .93, .293), "f22-2": ("f22", .16, .30, .93, .58),
 "f22-3": ("f22", .16, .582, .93, .757), "f22-4": ("f22", .16, .757, .93, .955),
 "p26-1": ("p26", .015, .435, .42, .53), "p26-2": ("p26", .05, .21, .40, .30),
 "p26-3": ("p26", .23, .27, .41, .42), "p26-4": ("p26", .43, .05, .82, .23), "p26-5": ("p26", .43, .23, .82, .41),
}
OUT.mkdir(parents=True, exist_ok=True)
cache = {}
def img(k):
    if k not in cache: cache[k] = Image.open(J[k]).convert("RGB")
    return cache[k]
def save(name, im):
    w = min(im.width, 1100)
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(OUT / (name + ".webp"), quality=80)
for n, (k, *b) in PX.items(): save(n, img(k).crop(tuple(b)))
for n, (k, *f) in FR.items():
    im = img(k); W, H = im.size
    save(n, im.crop((round(f[0]*W), round(f[1]*H), round(f[2]*W), round(f[3]*H))))
print(len(PX) + len(FR), "recortes en", OUT)
