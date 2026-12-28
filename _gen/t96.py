"""T96 (T60): enlazado interno para potenciar las páginas que ya tienen impresiones/visitas.

Se aplica al final de build.py sobre el HTML ya generado (idempotente: marca data-t96).
- Enlaces contextuales entrantes (3-6 por página fuerte) desde páginas del mismo tema, con anchors variados.
- Bloque «Relacionados» por cluster en cada página fuerte (salientes a hermanas).
- Migas de pan visibles (+ BreadcrumbList) donde faltaban.
- Bloque «Lo más buscado» en home y hubs.
- Antes/después de enlaces entrantes (solo dentro de <main>) en trafico/enlazado-interno.csv.
No toca <title> ni meta description (en medición T91 hasta 10/01/2027).
"""
import csv
import html
import json
import os
import re
from collections import deque

SITE = "https://tukit.com.ar"

# página fuerte: (lang, anchors variados, fuentes que deben enlazarla, hermanas del cluster, miga (hub, nombre), motivo)
TOP = {
    "/calendario-2027-feriados-argentina-pdf/": ("es",
        ["calendario 2027 con feriados de Argentina", "el calendario 2027 argentino en PDF",
         "almanaque 2027 con los feriados nacionales", "los feriados 2027 en un calendario para imprimir",
         "calendario 2027 de Argentina para imprimir"],
        ["/guias/feriados-2027-argentina/", "/calendario-2027-para-imprimir-pdf/", "/agenda-2027-semanal-para-imprimir/",
         "/planner-enero-2027-para-imprimir/", "/guias/como-calcular-aguinaldo-2027/", "/herramientas/calendario-2027-para-imprimir/",
         "/calendario-2027-con-semanas-numeradas/"],
        ["/guias/feriados-2027-argentina/", "/calendario-2027-para-imprimir-pdf/", "/calendario-2027-con-semanas-numeradas/",
         "/agenda-2027-semanal-para-imprimir/", "/planner-enero-2027-para-imprimir/", "/planner-2027/"],
        None, "GC 21 visitas dic; GSC consultas calendario 2027 feriados argentina"),
    "/herramientas/calculadora-de-ahorro/": ("es",
        ["calculadora de ahorro", "calcular cuánto ahorrar por mes para tu meta", "esta calculadora de ahorro gratis",
         "cuánto tienes que ahorrar cada mes"],
        ["/plantilla-de-ahorro-mensual-excel/", "/reto-ahorro-52-semanas-2027/", "/reto-100-sobres-ahorro/",
         "/metas-y-habitos-2027/ahorro/", "/presupuesto-por-situacion/ahorro-para-viaje/", "/cuanto-debe-ser-el-fondo-de-emergencia/"],
        ["/plantilla-de-ahorro-mensual-excel/", "/reto-ahorro-52-semanas-2027/", "/calculadora-interes-compuesto-aporte-mensual/",
         "/cuanto-debe-ser-el-fondo-de-emergencia/", "/herramientas/calculadora-regla-50-30-20/", "/metas-y-habitos-2027/ahorro/"],
        None, "GC 9 visitas dic; GSC plan de ahorro 2027"),
    "/planner-2027/": ("es",
        ["Planner 2027 en PDF", "planner 2027 para imprimir o usar en la tablet", "el planner 2027 completo",
         "agenda planner 2027 en español"],
        ["/planner-2027-para-imprimir-gratis/", "/agenda-2027-semanal-para-imprimir/", "/guias/como-planificar-el-ano-2027/",
         "/planner-2027-por-uso/", "/planner-enero-2027-para-imprimir/", "/habit-tracker-2027-para-imprimir/"],
        ["/planner-2027-para-imprimir-gratis/", "/planner-2027-por-uso/semanal/", "/planner-2027-por-uso/mensual/",
         "/agenda-2027-semanal-para-imprimir/", "/calendario-2027-feriados-argentina-pdf/", "/plantilla-metas-2027/"],
        ("/planner-2027-por-uso/", "Planner 2027 por uso"), "GC 7 visitas dic"),
    "/plantilla-presupuesto-personal/": ("es",
        ["plantilla de presupuesto personal 2027", "presupuesto personal en Excel y Google Sheets",
         "una planilla de presupuesto que hace las cuentas", "plantilla de presupuesto mensual"],
        ["/presupuesto-2027-excel/", "/guias/como-hacer-planilla-de-gastos-mensuales-excel/", "/guias/como-organizar-gastos-mensuales/",
         "/plantilla-gastos-mensuales-excel-gratis/", "/presupuesto-familiar-mensual-ejemplo/", "/presupuesto-enero-2027-cuesta-de-enero/"],
        ["/presupuesto-2027-excel/", "/plantilla-gastos-mensuales-excel-gratis/", "/plantilla-registro-gastos-diarios-excel/",
         "/herramientas/calculadora-regla-50-30-20/", "/presupuesto-familiar-mensual-ejemplo/", "/gastos-hormiga-plantilla/"],
        ("/presupuesto-por-situacion/", "Presupuesto por situación"), "GC 6 visitas dic"),
    "/plantilla-metas-2027/": ("es",
        ["plantilla de metas 2027", "seguir tus metas 2027 en una planilla", "plantilla para medir tus objetivos del año",
         "metas 2027 con seguimiento mensual"],
        ["/propositos-ano-nuevo-2027-plantilla/", "/rueda-de-la-vida-plantilla-2027/", "/guias/como-planificar-el-ano-2027/",
         "/metas-y-habitos-2027/", "/habit-tracker-2027-para-imprimir/", "/guias/como-hacer-un-habit-tracker/"],
        ["/propositos-ano-nuevo-2027-plantilla/", "/rueda-de-la-vida-plantilla-2027/", "/metas-y-habitos-2027/",
         "/habit-tracker-2027-para-imprimir/", "/guias/como-planificar-el-ano-2027/", "/planner-2027/"],
        ("/metas-y-habitos-2027/", "Metas y hábitos 2027"), "GC 4 visitas dic; GSC metas 2027 (11 impr.)"),
    "/dinero-y-vida/": ("es",
        ["Dinero y vida", "guías de dinero para momentos difíciles", "la sección Dinero y vida (despido, hijos y deudas)"],
        ["/guias/como-salir-de-deudas-2027/", "/guias/plan-para-pagar-deudas/", "/cuanto-debe-ser-el-fondo-de-emergencia/",
         "/como-dividir-gastos-en-pareja/", "/guias/como-calcular-aguinaldo-2027/", "/plantilla-control-de-deudas-excel-gratis/"],
        ["/calculadora-indemnizacion-despido-argentina-2027/", "/despido-sin-causa-que-me-corresponde/", "/como-dividir-gastos-de-los-hijos/",
         "/plan-de-pagos-de-deudas/", "/como-salir-del-veraz/", "/carta-para-negociar-deuda-de-tarjeta/"],
        None, "sección nueva 28/12 (hub)"),
    "/en/tools/etsy-fee-calculator/": ("en",
        ["Etsy fee calculator", "calculate your Etsy fees per sale", "this free Etsy fee calculator",
         "work out Etsy fees and real profit"],
        ["/en/etsy-fees-2027/", "/en/etsy-fees-by-country/", "/en/guides/how-to-price-etsy-products/",
         "/en/etsy-pricing-calculator-for-handmade/", "/en/etsy-tax-spreadsheet/", "/en/etsy-fees-by-country/united-states/"],
        ["/en/etsy-profit-calculator-spreadsheet/", "/en/etsy-fees-2027/", "/en/etsy-fees-by-country/",
         "/en/guides/how-to-price-etsy-products/", "/en/etsy-pricing-calculator-for-handmade/", "/en/etsy-tax-spreadsheet/"],
        None, "GC 5 visitas dic"),
    "/en/etsy-profit-calculator-spreadsheet/": ("en",
        ["Etsy profit calculator spreadsheet", "an Etsy fees spreadsheet that counts every fee",
         "track your Etsy profit in a spreadsheet"],
        ["/en/etsy-fees-by-country/united-kingdom/", "/en/etsy-fees-by-country/canada/", "/en/etsy-fees-by-country/australia/",
         "/en/side-hustle-income-tracker/", "/en/small-business-expense-tracker-spreadsheet/"],
        ["/en/tools/etsy-fee-calculator/", "/en/etsy-fees-2027/", "/en/etsy-tax-spreadsheet/",
         "/en/etsy-pricing-calculator-for-handmade/", "/en/small-business-spreadsheet-bundle/"],
        ("/en/etsy-fees-by-country/", "Etsy fees by country"), "GC 5 visitas dic"),
    "/en/budget-spreadsheet-2027/": ("en",
        ["budget spreadsheet 2027", "a 2027 budget spreadsheet for Excel and Google Sheets", "monthly budget spreadsheet"],
        ["/en/2027-budget-template/", "/en/zero-based-budget-template/", "/en/paycheck-budget-template/",
         "/en/budget-by-situation/", "/en/tools/50-30-20-budget-calculator/", "/en/sinking-funds-tracker/"],
        ["/en/2027-budget-template/", "/en/zero-based-budget-template/", "/en/paycheck-budget-template/",
         "/en/tools/50-30-20-budget-calculator/", "/en/budget-by-situation/", "/en/bill-tracker-printable/"],
        ("/en/budget-by-situation/", "Budget templates by situation"), "GC 4 visitas dic"),
    "/en/2027-planners/printable-planner-2027/": ("en",
        ["printable 2027 planner", "2027 planner PDF to print", "the full printable planner for 2027"],
        ["/en/2027-planner-pdf-free/", "/en/free-2027-printables/", "/en/2027-planner-by-use/",
         "/en/printable-2027-calendar/", "/en/january-2027-calendar-printable/", "/en/2027-habit-tracker/"],
        ["/en/2027-planner-pdf-free/", "/en/2027-planners/weekly-planner-2027/", "/en/2027-planners/monthly-planner-2027/",
         "/en/printable-2027-calendar/", "/en/goal-tracker-2027/", "/en/2027-habit-tracker/"],
        None, "GC 3 visitas dic"),
}

HUBS = {"es": ["/", "/plantillas-2027-gratis/", "/herramientas/", "/guias/"],
        "en": ["/en/", "/en/free-2027-printables/", "/en/tools/", "/en/guides/"]}
TXT = {"es": {"ctx": "Te puede servir", "rel": "Relacionados", "top": "Lo más buscado", "home": "Inicio", "y": " y "},
       "en": {"ctx": "Related", "rel": "Related pages", "top": "Most popular", "home": "Home", "y": " and "}}

HREF = re.compile(r'<a\b[^>]*?href="([^"#?]*)[^"]*"', re.I)


def _fichero(raiz, path):
    return os.path.join(raiz, path.strip("/"), "index.html") if path != "/" else os.path.join(raiz, "index.html")


def _norm(h):
    if h.startswith(SITE):
        h = h[len(SITE):]
    if not h.startswith("/") or h.startswith("//"):
        return None
    if re.search(r"\.[a-z0-9]{2,5}$", h, re.I):
        return None   # PDF, XLSX, imágenes
    return h if h.endswith("/") else h + "/"


def paginas(raiz):
    out = {}
    for d, _, fs in os.walk(raiz):
        if "index.html" not in fs or "/." in d or "/_" in d:
            continue
        p = "/" + os.path.relpath(d, raiz).replace(os.sep, "/") + "/"
        p = "/" if p == "/./" else p
        s = open(os.path.join(d, "index.html"), encoding="utf-8").read()
        if 'http-equiv="refresh"' in s:
            continue
        out[p] = s
    return out


def grafo(pags):
    """main_in[p] = páginas que enlazan a p desde su <main>; todo[p] = salientes (incl. menú) para profundidad."""
    main_in = {p: set() for p in pags}
    todo = {}
    for p, s in pags.items():
        m = re.search(r"<main\b.*?</main>", s, re.S)
        cuerpo = m.group(0) if m else ""
        todo[p] = {n for n in map(_norm, HREF.findall(s)) if n in pags and n != p}
        for n in map(_norm, HREF.findall(cuerpo)):
            if n in pags and n != p:
                main_in[n].add(p)
    prof = {"/": 0}
    q = deque(["/"])
    while q:
        a = q.popleft()
        for b in todo.get(a, ()):
            if b not in prof:
                prof[b] = prof[a] + 1
                q.append(b)
    return main_in, prof


def _h1(s):
    m = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
    return html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else ""


def _enlaza(s, destino):
    m = re.search(r"<main\b.*?</main>", s, re.S)
    return bool(m) and any(_norm(h) == destino for h in HREF.findall(m.group(0)))


def _antes_de_main(s, bloque):
    i = s.rfind("</main>")
    return s[:i] + bloque + s[i:] if i >= 0 else s


def _contextual(s, frase):
    """Inserta la frase como párrafo después del primer párrafo que sigue al primer <h2> del <main>."""
    im = s.find("<main")
    ih = s.find("<h2", im) if im >= 0 else -1
    ip = s.find("</p>", ih) if ih >= 0 else -1
    fin = s.find("</main>")
    if ip < 0 or ip > fin:
        return _antes_de_main(s, f'<section data-t96="ctx"><div class="wrap">{frase}</div></section>')
    ip += 4
    return s[:ip] + frase + s[ip:]


def _lista(lang, links):
    a = [f'<a href="{u}">{html.escape(t)}</a>' for u, t in links]
    return a[0] if len(a) == 1 else ", ".join(a[:-1]) + TXT[lang]["y"] + a[-1]


def aplicar(raiz):
    pags = paginas(raiz)
    antes_in, antes_prof = grafo(pags)
    cambios = {}

    def get(p):
        return cambios.get(p, pags[p])

    # 1) contextuales entrantes: agrupar por fuente
    por_fuente = {}
    for dest, (lang, anchors, fuentes, *_r) in TOP.items():
        if dest not in pags:
            continue
        for i, f in enumerate(fuentes):
            if f in pags and f != dest and not _enlaza(pags[f], dest):
                por_fuente.setdefault(f, []).append((dest, anchors[i % len(anchors)]))
    for f, links in por_fuente.items():
        s = get(f)
        if 'data-t96="c"' in s:
            continue
        lang = TOP[links[0][0]][0]
        frase = (f'<p data-t96="c" style="margin:14px 0;padding:10px 14px;border-left:3px solid #2f8f6a;background:#f3faf6;border-radius:6px">'
                 f'<b>{TXT[lang]["ctx"]}:</b> {_lista(lang, links)}.</p>')
        cambios[f] = _contextual(s, frase)

    # 2) relacionados por cluster + migas en cada página fuerte
    for dest, (lang, anchors, fuentes, hermanas, miga, _m) in TOP.items():
        if dest not in pags:
            continue
        s = get(dest)
        if 'data-t96="rel"' not in s:
            items = "".join(f'<li><a href="{h}">{html.escape(_h1(pags[h]) or h)}</a></li>' for h in hermanas if h in pags and h != dest)
            s = _antes_de_main(s, f'<section data-t96="rel" class="alt"><div class="wrap"><h2>{TXT[lang]["rel"]}</h2>'
                                  f'<ul style="columns:2 260px;line-height:1.9">{items}</ul></div></section>')
        if miga and 'class="crumbs"' not in s and 'data-t96="crumbs"' not in s:
            hub, nombre = miga
            home = "/" if lang == "es" else "/en/"
            c = (f'<div class="crumbs" data-t96="crumbs" style="font-size:.85rem;opacity:.8;margin-bottom:6px">'
                 f'<a href="{home}">{TXT[lang]["home"]}</a> › <a href="{hub}">{html.escape(nombre)}</a></div>')
            i = s.find("<h1")
            if i >= 0:
                s = s[:i] + c + s[i:]
            if '"BreadcrumbList"' not in s:
                ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": TXT[lang]["home"], "item": SITE + home},
                    {"@type": "ListItem", "position": 2, "name": nombre, "item": SITE + hub},
                    {"@type": "ListItem", "position": 3, "name": _h1(s), "item": SITE + dest}]}
                s = s.replace("</head>", f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>', 1)
        cambios[dest] = s

    # 3) home y hubs -> páginas fuertes del idioma
    for lang, hubs in HUBS.items():
        tops = [(d, v[1]) for d, v in TOP.items() if v[0] == lang and d in pags]
        for j, hub in enumerate(hubs):
            if hub not in pags:
                continue
            s = get(hub)
            if 'data-t96="top"' in s:
                continue
            links = [(d, a[(j + k) % len(a)]) for k, (d, a) in enumerate(tops) if d != hub]
            items = "".join(f'<li><a href="{u}">{html.escape(t[:1].upper() + t[1:])}</a></li>' for u, t in links)
            cambios[hub] = _antes_de_main(s, f'<section data-t96="top"><div class="wrap"><h2>{TXT[lang]["top"]}</h2>'
                                             f'<ul style="columns:2 260px;line-height:1.9">{items}</ul></div></section>')

    for p, s in cambios.items():
        if s != pags[p]:
            open(_fichero(raiz, p), "w", encoding="utf-8").write(s)

    pags2 = paginas(raiz)
    desp_in, desp_prof = grafo(pags2)
    dest = os.path.normpath(os.path.join(raiz, "../../trafico/enlazado-interno.csv"))
    with open(dest, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["pagina", "fuerte", "motivo", "entrantes_main_antes", "entrantes_main_despues",
                    "profundidad_antes", "profundidad_despues", "fecha_base", "medir_el"])
        for p in sorted(pags2, key=lambda x: (x not in TOP, -len(desp_in[x]), x)):
            w.writerow([p, "si" if p in TOP else "", TOP[p][5] if p in TOP else "",
                        len(antes_in.get(p, ())), len(desp_in[p]),
                        antes_prof.get(p, ""), desp_prof.get(p, ""), "2026-12-28", "2027-01-11"])
    print(f"T96: {len(cambios)} páginas con enlazado interno; CSV {os.path.relpath(dest, raiz)}")
    return dest


if __name__ == "__main__":
    import sys
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if "--auditar" in sys.argv:
        pags = paginas(raiz)
        mi, pr = grafo(pags)
        huerf = [p for p in pags if not mi[p]]
        pocas = [p for p in pags if 0 < len(mi[p]) < 3]
        print(len(pags), "páginas;", len(huerf), "sin entrantes en <main>;", len(pocas), "con 1-2;",
              "inalcanzables:", [p for p in pags if p not in pr], "; prof>3:", [p for p in pags if pr.get(p, 9) > 3])
        print("huérfanas(main):", huerf)
        for d in TOP:
            print(len(mi.get(d, ())), pr.get(d), d)
    else:
        aplicar(raiz)
