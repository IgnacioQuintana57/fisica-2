#!/usr/bin/env python3
"""Arma los temas de una unidad en una página de la guía con el formato del esqueleto.

Uso:
    python3 build_unit.py <pagina.html> <carpeta-fuentes>

La carpeta de fuentes tiene:
    config.json   temas, notas de la sección final y IDs de los videos (ver fuentes/u2/config.json)
    t<N>.html     teoría + práctico + lab de cada tema, con marcadores {{...}} (ver plantilla-tema.html)
    feat.html     los ejercicios destacados, separados por <!--FEAT<N>-->

Qué hace:
  * Reemplaza cada <section id="tema-N"> por el t<N>.html, rellenando los marcadores con lo que ya
    estaba en la página (podcast, filminas, recortes de video, laboratorio) y expandiendo las citas.
  * Todos los ejercicios del práctico viejo que no quedaron como destacados van a la sección
    final "Todos los prácticos", en un grupo por tema (la crea si no existe, si no la agranda).
  * Agrega los estilos del esqueleto (estilos.css) si la página todavía no los tiene.

Tiene que correr sobre la versión VIEJA de los temas (con el práctico completo adentro del tema).
Para rehacer una unidad ya armada, partí de la versión de la página anterior en git.
Los checks se guardan por el texto de cada <h3>: no cambies los títulos que ya existían.
"""
import json, re, sys, pathlib

HERE = pathlib.Path(__file__).parent
PAGE = pathlib.Path(sys.argv[1])
SRC = pathlib.Path(sys.argv[2])
cfg = json.loads((SRC / "config.json").read_text(encoding="utf8"))
src = PAGE.read_text(encoding="utf8")
TEMAS = [int(n) for n in cfg["temas"]]


def block_end(s, start, tag="div"):
    depth = 0
    for m in re.finditer(r"<(/?)%s\b" % tag, s[start:]):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return s.index(">", start + m.end()) + 1
    raise ValueError("etiqueta <%s> sin cerrar" % tag)


def grab(s, start_pat, tag="div"):
    i = s.index(start_pat)
    return s[i:block_end(s, i, tag)]


def h3text(block):
    m = re.search(r"<h3[^>]*>(.*?)</h3>", block, re.S)
    return re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else ""


def items(html):
    out, i = [], 0
    pat = re.compile(r'<div class="(subpart|sheet problem[^"]*)"')
    while (m := pat.search(html, i)):
        end = block_end(html, m.start())
        out.append((m.group(1).split()[0], html[m.start():end]))
        i = end
    return out


secs = {n: grab(src, '<section class="block tema" id="tema-%d">' % n, "section") for n in TEMAS}


def fill(t, n, feat):
    t = re.sub(r"\{\{PODCAST:(\w+)\}\}", lambda m: grab(src, '<figure class="podcast" data-k="%s">' % m.group(1), "figure"), t)
    t = re.sub(r"\{\{SLIDES:(\w+)\}\}", lambda m: grab(src, '<figure class="slides" data-k="%s">' % m.group(1), "figure"), t)

    def clip(m):
        j = src.index('src="media/%s.mp4"' % m.group(1))
        i = src.rindex('<figure class="clip">', 0, j)
        return src[i:block_end(src, i, "figure")]
    t = re.sub(r"\{\{CLIP:([\w-]+)\}\}", clip, t)
    t = t.replace("{{LAB:%d}}" % n, grab(secs[n], '<div class="part" data-part="lab">'))
    t = t.replace("{{FEAT:%d}}" % n, feat)

    def quote(m):
        v, mm, ss, txt = m.groups()
        url = "https://drive.google.com/file/d/%s/view?t=%d" % (cfg["videos"][v], int(mm) * 60 + int(ss))
        return ('    <blockquote class="clase"><div class="q-h">Así lo explica Lazarte en la clase</div>'
                '<p>“%s”</p><footer><a href="%s" target="_blank" rel="noopener">▶ %s · %s:%s</a> '
                '<span>transcripción de la clase, apenas corregida</span></footer></blockquote>'
                % (txt.strip(), url, v, mm, ss))
    t = re.sub(r"\{\{Q (\w+) (\d\d):(\d\d)\}\}(.*?)\{\{/Q\}\}", quote, t, flags=re.S)
    left = re.findall(r"\{\{[^}]*\}\}", t)
    assert not left, "marcadores sin resolver: %s" % left
    return t


feat_all = (SRC / "feat.html").read_text(encoding="utf8")
feats = dict(re.findall(r"<!--FEAT(\d+)-->\n(.*?)(?=<!--FEAT\d+-->|\Z)", feat_all, re.S))
featured = set()
for f in feats.values():
    featured |= {h3text(b) for _, b in items(f)}

new = {n: fill((SRC / ("t%d.html" % n)).read_text(encoding="utf8").rstrip(), n, feats[str(n)].rstrip()) for n in TEMAS}

groups = []
for n in TEMAS:
    keep = []
    for kind, html in items(grab(secs[n], '<div class="part" data-part="practico">')):
        if kind == "sheet" and h3text(html) in featured:
            continue
        keep.append(html.replace("resuelto más arriba en este tema",
                                 'resuelto en el <a href="#tema-%d">práctico del Tema %d</a>' % (n, n)))
    if keep and not keep[0].startswith('<div class="subpart"'):
        keep.insert(0, '    <div class="subpart">Práctico intensivo de Pérez Lucero y Lazarte · con resolución de la cátedra</div>')
    groups.append('  <div class="part todos" data-part="practico" id="todos-t%d">\n'
                  '    <div class="part-h">Tema %d · %s <span>· <a href="#tema-%d">volver a la teoría</a></span></div>\n'
                  '    %s\n%s\n  </div>' % (n, n, cfg["temas"][str(n)], n, cfg["extra"].get(str(n), ""), "\n".join(keep)))

out = src
for n in TEMAS:
    out = out.replace(secs[n], new[n], 1)

titulo = cfg.get("todos_titulo", "Todos los prácticos")
if 'id="todos-practicos"' in out:
    sec = grab(out, '<section class="block" id="todos-practicos">', "section")
    body = sec[:sec.rindex("</section>")].rstrip() + "\n\n" + "\n\n".join(groups) + "\n</section>"
    body = re.sub(r"<h2>.*?</h2>", "<h2>%s</h2>" % titulo, body, count=1)
    out = out.replace(sec, body, 1)
else:
    todos = ('<section class="block" id="todos-practicos">\n'
             '  <div class="sec-head"><h2>%s</h2><span class="tag">separados por tema · los resueltos al principio de cada tema no se repiten</span></div>\n'
             '  <p class="lead">Acá está todo lo que hay en el material para cada tema: los ejercicios del intensivo que no quedaron arriba, '
             'los del cuadernillo 2025 de la cátedra (cada uno dice si tiene resolución y dónde) y las páginas de la guía de Rocchietti con las resoluciones a mano de Calvo. '
             'Hacelos después de los tres resueltos de cada tema.</p>\n%s\n</section>\n' % (titulo, "\n\n".join(groups)))
    out = out.replace("</main>", todos + "</main>", 1)

nav = cfg.get("nav_texto", "Todos los prácticos")
if 'href="#todos-practicos"' in out:
    out = re.sub(r'(<a href="#todos-practicos">)[^<]*(</a>)', r"\g<1>%s\g<2>" % nav, out, count=1)
else:
    out = out.replace('    <a href="#clases">Clases grabadas</a>\n',
                      '    <a href="#clases">Clases grabadas</a>\n    <a href="#todos-practicos">%s</a>\n' % nav, 1)

if "/* teoría desarrollada" not in out:
    out = out.replace("</style>", (HERE / "estilos.css").read_text(encoding="utf8") + "</style>", 1)

PAGE.write_text(out, encoding="utf8")

# botón "PDF A4" para imprimir la guía (esqueleto/imprimir.html)
import add_print
add_print.apply(PAGE)
print("listo:", PAGE, "| temas", TEMAS, "| destacados:", len(featured), "| grupos al final:", len(groups))
