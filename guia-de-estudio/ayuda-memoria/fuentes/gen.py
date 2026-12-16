"""Genera las hojas de ayuda memoria (una A4 por tema de coloquio).
Uso: python3 gen.py  -> ayuda-memoria/bloque-1.html, bloque-2.html, bloque-3.html, todos.html"""
import re, importlib.util, pathlib, html
AM = pathlib.Path(__file__).resolve().parent.parent
G = AM.parent
src = (AM / "papelito-1.html").read_text()
STYLE = re.search(r"<style>.*?</style>", src, re.S).group(0)
SECS = re.findall(r'<section class="page">.*?</section>', src, re.S)
HAND = {"7.3": SECS[0], "11.5": SECS[1], "3.4": SECS[2]}
HAND["7.3"] = HAND["7.3"].replace("<h1>1 · ", "<h1>7.3 · ")
HAND["11.5"] = HAND["11.5"].replace("<h1>2 · ", "<h1>11.5 · ").replace("punto 11.4 (tema frecuente)", "punto 11.5 · 5/42")
HAND["3.4"] = HAND["3.4"].replace("<h1>3 · ", "<h1>3.4 · ")
# el consejo de los 10 minutos va solo una vez, al principio
HAND["3.4"] = re.sub(r'<p class="tip">.*?</p>', '', HAND["3.4"], flags=re.S)

PROG = {}
for line in (AM / "fuentes" / "puntos.txt").read_text().splitlines():
    m = re.match(r"(\d+\.\d+)\.-\s*(.*)", line.strip())
    if m: PROG[m.group(1)] = re.sub(r"\s*loque 1:.*", "", m.group(2)).strip()

UNIDADES = {"u1": "unidad-01-02", "u2": "unidad-01-02", "u3": "unidad-03", "u4": "unidad-04", "u5": "unidad-05", "u6": "unidad-06",
            "u7": "unidad-07", "u8": "unidad-08", "u9": "unidad-09", "u10": "unidad-10", "u11": "unidad-11", "u12": "unidad-12"}

def fig(f):
    if isinstance(f, tuple):  # (svg, caption)
        return '<figure>%s<figcaption>%s</figcaption></figure>' % f
    u, n = f.split(":")
    p = "../%s/media/filminas/f%03d.webp" % (UNIDADES[u], int(n))
    assert (AM / p).resolve().exists(), p
    return '<img class="fil" src="%s" alt="filmina %s">' % (p, n)

def page(t):
    figs = [f for f in t["figs"]]
    imgs = "".join(fig(f) for f in figs if not isinstance(f, tuple))
    svgs = "".join(fig(f) for f in figs if isinstance(f, tuple))
    figs_html = ('<div class="fils">%s</div><p class="figcap">Filminas de la cátedra (Pérez Lucero · Lazarte).</p>' % imgs if imgs else "") + svgs
    g = "".join("<li>%s</li>" % x for x in t["guion"])
    e = "".join('<div class="eq">\\[ %s \\]</div>' % x for x in t["eqs"])
    q = "".join("<li><b>%s</b> %s</li>" % qa for qa in t["qa"])
    prog = PROG.get(t["id"], "")
    return f'''<section class="page">
  <header class="h">
    <h1>{t["id"]} · {t["titulo"]}</h1>
    <div class="meta">Unidad {t["u"]} · coloquio {t["col"]}<br>guía: {t["guia"]}</div>
  </header>
  <p class="prog"><b>Programa:</b> {prog}</p>
  <div class="grid">
    <div>
      <h2>Guion para desarrollarlo</h2>
      <ol class="check">{g}</ol>
    </div>
    <div>
      {figs_html}
      <h2>Si me preguntan</h2>
      <ul class="qa">{q}</ul>
    </div>
  </div>
  <h2>Ecuaciones</h2>
  <div class="eqs">{e}</div>
  <div class="trap"><b>Trampa:</b> {t["trap"]}</div>
</section>'''

EXTRA_CSS = """<style>
  .grid { grid-template-columns:minmax(0,1.15fr) minmax(0,1fr); }
  .eqs .eq { text-align:center; }
  .prog { font-size:8.3pt; color:var(--mute); margin:0 0 4px; line-height:1.25; }
  .fils { display:flex; flex-wrap:wrap; gap:4px; justify-content:center; }
  .fils img { width:100%; border:1px solid var(--line); border-radius:3px; }
  .figcap { font-size:7.8pt; color:var(--mute); text-align:center; margin:1px 0 3px; }
  .cover h1 { font-size:20pt; margin:0 0 6px; }
  .cover ol { columns:2; font-size:10pt; }
</style>"""

def load(n):
    spec = importlib.util.spec_from_file_location("b%d" % n, AM / "fuentes" / ("bloque%d.py" % n))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m.TEMAS

NOMBRES = {1: "Bloque 1 · Electrostática y circuitos (U1 a U5)", 2: "Bloque 2 · Magnetismo e inducción (U6 a U8)",
           3: "Bloque 3 · Alterna, ondas EM y óptica (U9 a U12)"}

def doc(title, pages, cover):
    head = src.split("<style>")[0].replace("<title>Ayuda memoria · papelito de coloquio</title>", "<title>%s</title>" % title)
    return head + STYLE + EXTRA_CSS + "\n</head>\n<body>\n" + cover + "\n".join(pages) + "\n</body>\n</html>\n"

def cover(titulo, temas):
    items = "".join("<li><b>%s</b> %s</li>" % (i, html.escape(PROG.get(i, n)[:90])) for i, n in temas)
    return f'''<section class="page cover">
  <h1>Ayuda memoria · {titulo}</h1>
  <p>Una hoja por tema del coloquio. En cada una: <b>guion</b> para desarrollarlo (tachá ☐ a medida que lo decís), <b>dibujo</b>, <b>ecuaciones</b>, <b>si me preguntan</b> (respuestas cortas para los temas que no desarrolles) y la <b>trampa</b> típica.</p>
  <p class="tip">En los 10 minutos del coloquio: elegí el tema a desarrollar, copiá a tu hoja los dibujos y las ecuaciones, y seguí el guion. Para los otros dos, mirá "Si me preguntan".</p>
  <ol>{items}</ol>
</section>'''

todos = []
for n in (1, 2, 3):
    f = AM / "fuentes" / ("bloque%d.py" % n)
    if not f.exists(): continue
    pages, idx = [], []
    for t in load(n):
        if isinstance(t, str):
            pages.append(HAND[t]); idx.append((t, ""))
        else:
            pages.append(page(t)); idx.append((t["id"], t["titulo"]))
    (AM / ("bloque-%d.html" % n)).write_text(doc("Ayuda memoria · " + NOMBRES[n], pages, cover(NOMBRES[n], idx)))
    todos.append((n, pages, idx))
    print("bloque", n, len(pages), "hojas")
if todos:
    allp = [p for _, ps, _ in todos for p in ps]; alli = [i for _, _, ix in todos for i in ix]
    (AM / "todos.html").write_text(doc("Ayuda memoria · todos los temas", allp, cover("todos los temas del coloquio", alli)))
