"""T95 (T60 tanda 6, 27/12/2026): calendarios 2027 con feriados oficiales de más países (ES + EN), copiando el formato
de /calendario-2027-feriados-argentina-pdf/ (la página que más trae Google). Cada país: PDF gratis (anual + 12 meses,
lo genera _gen/t95_archivos.py), FAQ + schema (los arma t60.construir), línea de compra y bloque final hacia el Planner 2027
con precio tachado (t90.PAGINAS) y un bloque «Calendarios 2027 por país» inyectado en los hubs y en todas las páginas de calendario.
Los feriados viven en t95_datos.py (verificados contra la fuente oficial que figura en cada página)."""
import html
import os

from t95_datos import PAISES

E = html.escape

ES_EXISTENTES = [("Argentina", "/calendario-2027-feriados-argentina-pdf/"), ("México", "/calendario-2027-mexico-dias-festivos/"),
                 ("España", "/calendario-2027-espana-festivos/"), ("Colombia", "/calendario-2027-colombia-festivos/"),
                 ("Perú", "/calendario-2027-peru-feriados/"), ("Chile", "/calendario-2027-chile-feriados/")]
EN_EXISTENTES = [("United States", "/en/printable-2027-calendar/"), ("UK", "/en/uk-2027-calendar-bank-holidays/"),
                 ("Canada", "/en/canada-2027-calendar-holidays/")]


def _path(p):
    return ("/" if p["lang"] == "es" else "/en/") + p["slug"] + "/"


def paginas():
    import t60 as T
    D, Y = T.dt.date, T.Y
    tabla, f_es, f_en, tabla_meses, finde_largos, dias = T.tabla, T.f_es, T.f_en, T.tabla_meses, T.finde_largos, T.dias
    Q = lambda q, a: (q, f"<p>{a}</p>")
    tot_wd = sum(1 for d in dias(D(Y, 1, 1), D(Y, 12, 31)) if d.weekday() < 5)
    imp = {"es": ["Descarga el PDF (no pide registro).", "Ábrelo con el lector de PDF o el navegador y elige Imprimir.",
                  "Elige tamaño Carta o A4 y «Ajustar a la página».", "Imprime todo o solo los meses que necesites (páginas 2 a 13)."],
           "en": ["Download the PDF (no sign-up).", "Open it in your PDF reader or browser and choose Print.",
                  "Pick A4 or US Letter and “Fit to page”.", "Print everything or only the pages you need (2–13 are the months)."]}
    hermanos = {"es": ES_EXISTENTES + [(c["nombre"], _path(c)) for c in PAISES if c["lang"] == "es"],
                "en": EN_EXISTENTES + [(c["nombre"], _path(c)) for c in PAISES if c["lang"] == "en"]}
    out = []
    for c in PAISES:
        es = c["lang"] == "es"
        fer, nombre, f = c["fer"], c["nombre"], (f_es if es else f_en)
        lab = sum(1 for d in fer if d.weekday() < 5)
        hab = tot_wd - lab
        lg = finde_largos(fer)
        t_fer = tabla(["Fecha", "Feriado"] if es else ["Date", "Holiday"], [(f(d), E(n)) for d, n in sorted(fer.items())])
        t_lg = tabla(["Desde", "Hasta", "Días", "Motivo"] if es else ["From", "To", "Days", "Why"],
                     [(f(a), f(b), str(n), E(" + ".join(fer[x] for x in dias(a, b) if x in fer))) for a, b, n in lg], (2,))
        otros = " · ".join(f'<a href="{u}">{E(n)}</a>' for n, u in hermanos[c["lang"]] if u != _path(c))
        archivo = (c["archivo"], ("PDF · 13 páginas · " if es else "PDF · 13 pages · ") + c["tam_txt"])
        if es:
            pl = c.get("termino", "feriados")
            cuerpo = f"""<h2>{pl.capitalize()} de {nombre} 2027</h2><p>{c['intro']}</p>{t_fer}
<p>De esos {len(fer)}, <b>{lab} caen entre lunes y viernes</b>; el resto cae en fin de semana.</p>
<h2>Fines de semana largos 2027 en {nombre}</h2><p>Bloques de 3 días o más sin trabajo para la mayoría (sábados y domingos incluidos):</p>{t_lg}
<h2>Días hábiles por mes en {nombre}</h2><p>En 2027 hay <b>{hab} días hábiles</b> (lunes a viernes menos {pl} nacionales). Sirve para plazos, sueldos y metas de ventas:</p>
{tabla_meses("es", fer)}{c.get('extra_html', '')}
<h2>Calendarios 2027 de otros países</h2><p>{otros}. Sin feriados: <a href="/calendario-2027-para-imprimir-pdf/">calendario 2027 para imprimir</a> · <a href="/calendario-2027-con-semanas-numeradas/">con semanas numeradas</a>.</p>"""
            p = dict(slug=c["slug"], lang="es", par=None, key=c["key"], kw=c["kw"],
                     title=f"Calendario 2027 {nombre} con {pl} para imprimir (PDF gratis)",
                     desc=f"Calendario 2027 de {nombre} con los {len(fer)} {pl} oficiales marcados, fines de semana largos y días hábiles por mes. PDF gratis para imprimir: anual + 12 meses.",
                     h1=f"Calendario 2027 {nombre} con {pl} (PDF)",
                     lead=f"Los {pl} oficiales de {nombre} 2027 marcados en la hoja anual y en cada mes, con la lista completa al pie. {c['tam_txt']} horizontal, semana de lunes a domingo. Descarga directa y gratis.",
                     archivo=archivo, img=None, pasos=imp["es"], prod="planner",
                     chips=[f"{len(fer)} {pl}", f"{len(lg)} fines de semana largos", "Lunes a domingo", "Gratis"], cuerpo=cuerpo,
                     faq=[Q("¿Es gratis?", "Sí. Es un PDF de descarga directa, sin email ni registro, para uso personal."),
                          Q(f"¿Cuántos {pl} tiene {nombre} en 2027?", f"{len(fer)} {pl} nacionales; {lab} caen en día de semana.")]
                         + [Q(a, b) for a, b in c["faq"]]
                         + [Q("¿Qué pasa si cambia algún feriado?", "Si el gobierno publica un cambio o un traslado, actualizamos el PDF en esta misma dirección.")],
                     fuentes=[c["fuente"]])
        else:
            cuerpo = f"""<h2>{nombre} public holidays 2027</h2><p>{c['intro']}</p>{t_fer}
<p>Of those {len(fer)}, <b>{lab} fall on a weekday</b>.</p>
<h2>Long weekends in {nombre} 2027</h2><p>Breaks of 3+ days off for most workers (weekends included):</p>{t_lg}
<h2>Working days per month</h2><p>2027 has about <b>{hab} working days</b> in {nombre} (Monday to Friday minus the holidays above):</p>
{tabla_meses("en", fer)}{c.get('extra_html', '')}
<h2>2027 calendars for other countries</h2><p>{otros}. No holidays: <a href="/en/2027-calendar-one-page/">2027 calendar on one page</a> · <a href="/en/2027-calendar-with-week-numbers/">with week numbers</a>.</p>"""
            p = dict(slug=c["slug"], lang="en", par=None, key=c["key"], kw=c["kw"],
                     title=f"{nombre} 2027 Calendar with Public Holidays (Free Printable PDF)",
                     desc=f"Free printable {nombre} 2027 calendar with all {len(fer)} public holidays marked, long weekends and working days per month. {c['tam_txt']} landscape, yearly page + 12 months.",
                     h1=f"{nombre} 2027 calendar with public holidays (printable PDF)",
                     lead=f"{c['tam_txt']} landscape, Monday start, with {nombre}'s 2027 public holidays marked on a yearly page and 12 monthly pages, plus the full list. Free, no sign-up.",
                     archivo=archivo, img=None, pasos=imp["en"], prod="planner_en",
                     chips=[f"{len(fer)} holidays", f"{len(lg)} long weekends", "Monday start", "Free"], cuerpo=cuerpo,
                     faq=[Q("Is it free?", "Yes. Direct PDF download, no email or sign-up, for personal use."),
                          Q(f"How many public holidays does {nombre} have in 2027?", f"{len(fer)} on this list; {lab} fall on a weekday.")]
                         + [Q(a, b) for a, b in c["faq"]]
                         + [Q("What if a holiday changes?", "If the government announces a change, we update the PDF at this same address.")],
                     fuentes=[c["fuente"]])
        out.append(p)
    return out


def bloque(lang):
    es = lang == "es"
    ls = (ES_EXISTENTES if es else EN_EXISTENTES) + [(c["nombre"], _path(c)) for c in PAISES if c["lang"] == lang]
    otros = [(c["nombre"], _path(c)) for c in PAISES if c["lang"] != lang]
    li = " · ".join(f'<a href="{u}">{E(n)}</a>' for n, u in ls)
    lo = " · ".join(f'<a href="{u}">{E(n)}</a>' for n, u in otros)
    h = "Calendarios 2027 con feriados por país (PDF gratis)" if es else "2027 calendars with public holidays by country (free PDF)"
    o = "En inglés" if es else "In Spanish"
    return (f'<section class="alt t95-hub" data-t95="1"><div class="wrap center"><h2>{h}</h2><p>{li}</p>'
            f'<p style="font-size:.9rem;opacity:.85">{o}: {lo}</p></div></section>')


def aplicar(root):
    """Bloque de calendarios por país en los hubs gratis, el calendario interactivo y todas las páginas de calendario por país."""
    dest = {"es": ["plantillas-2027-gratis", "herramientas/calendario-2027-para-imprimir", "calendario-2027-para-imprimir-pdf"] + [u.strip("/") for _, u in ES_EXISTENTES],
            "en": ["en/free-2027-printables", "en/tools/printable-calendar-2027", "en/printable-2027-calendar", "en/2027-calendar-one-page"] + [u.strip("/") for _, u in EN_EXISTENTES[1:]]}
    for c in PAISES:
        dest[c["lang"]].append(_path(c).strip("/"))
    n = 0
    for lang, pags in dest.items():
        b = bloque(lang)
        for pag in dict.fromkeys(pags):
            f = os.path.join(root, pag, "index.html")
            s = open(f, encoding="utf-8").read()
            if "t95-hub" in s:
                continue
            i = s.rindex("</main>")
            open(f, "w", encoding="utf-8").write(s[:i] + b + s[i:])
            n += 1
    print("T95 bloque calendarios por país en", n, "páginas")


BEN = {"es": "El calendario es para la pared; el Planner 2027 es para organizar el año: vistas anual, mensual y semanal enlazadas, páginas de metas y espacio para marcar los feriados de {p}, en A4, Carta y versión para tablet. Lo imprimís o lo usás en GoodNotes desde hoy.",
       "en": "The calendar goes on the wall; the 2027 Planner runs your year: linked yearly, monthly and weekly pages, goal pages and room for {p}'s holidays, in A4, US Letter and a GoodNotes tablet version. Print it or use it today."}


def t90_paginas():
    """Entradas para t90.PAGINAS: línea de compra arriba + bloque final con precio tachado hasta lanzamiento_hasta."""
    out = {}
    for c in PAISES:
        es = c["lang"] == "es"
        sis = ([("/calendario-2027-feriados-argentina-pdf/", "Calendario 2027 Argentina"), ("/planner-2027-para-imprimir-gratis/", "Planner 2027 gratis"),
                ("/calendario-2027-con-semanas-numeradas/", "Calendario 2027 con semanas numeradas"), ("/plantillas-2027-gratis/", "Todas las plantillas 2027 gratis")] if es else
               [("/en/2027-planner-pdf-free/", "Free 2027 planner PDF"), ("/en/2027-calendar-with-week-numbers/", "2027 calendar with week numbers"),
                ("/en/january-2027-calendar-printable/", "January 2027 calendar"), ("/en/free-2027-printables/", "All free 2027 printables")])
        out[_path(c).strip("/")] = ("planner-2027-pdf" if es else "2027-planner-english", BEN[c["lang"]].format(p=c["nombre"]), sis)
    return out
