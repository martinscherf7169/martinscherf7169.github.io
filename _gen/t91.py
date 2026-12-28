"""T91 (T60 CTR): títulos y meta descriptions reescritos para las 40 páginas con más potencial.
Se aplica al final del build sobre el HTML generado (title, description, og:*, twitter:*).
Antes/después: trafico/ctr-titulos.csv (medir a los 14 días, desde el 27/12/2026)."""
import os, re, html

T = {
 "/calendario-2027-para-imprimir-pdf/": ("Calendario 2027 para imprimir PDF gratis: anual y mensual",
   "Calendario 2027 para imprimir gratis en PDF: 1 hoja anual y 12 meses con espacio para notas. A4 horizontal, descarga directa, sin registro."),
 "/calendario-2027-feriados-argentina-pdf/": ("Calendario 2027 con feriados Argentina: PDF gratis",
   "Calendario 2027 de Argentina con los 17 feriados y días no laborables marcados. PDF gratis para imprimir, hoja anual y mes a mes, sin registro."),
 "/calendario-2027-mexico-dias-festivos/": ("Calendario 2027 México con días festivos: PDF gratis",
   "Calendario 2027 de México con días festivos oficiales y puentes marcados. PDF gratis para imprimir en Carta: anual + 12 meses, sin registro."),
 "/calendario-2027-espana-festivos/": ("Calendario 2027 España con festivos: PDF gratis A4",
   "Calendario laboral 2027 de España con los festivos nacionales y puentes marcados. PDF gratis para imprimir en A4: anual + 12 meses."),
 "/calendario-2027-colombia-festivos/": ("Calendario 2027 Colombia con festivos: PDF gratis",
   "Calendario 2027 de Colombia con los 18 festivos (Ley Emiliani) y puentes marcados. PDF gratis para imprimir: anual + 12 meses."),
 "/calendario-2027-chile-feriados/": ("Calendario 2027 Chile con feriados: PDF gratis",
   "Calendario 2027 de Chile con los 16 feriados y fines de semana largos marcados. PDF gratis para imprimir: hoja anual + 12 meses."),
 "/calendario-2027-peru-feriados/": ("Calendario 2027 Perú con feriados: PDF gratis",
   "Calendario 2027 de Perú con los 16 feriados y puentes marcados. PDF gratis para imprimir: hoja anual y mes a mes, sin registro."),
 "/calendario-2027-con-semanas-numeradas/": ("Calendario 2027 con semanas numeradas: PDF gratis",
   "Calendario 2027 con número de semana ISO en cada fila, de lunes a domingo. PDF gratis para imprimir: hoja anual + 12 meses."),
 "/herramientas/calendario-2027-para-imprimir/": ("Calendario 2027 para imprimir con feriados: gratis",
   "Calendario 2027 para imprimir gratis con los feriados de tu país: elegí país y mes y bajalo en PDF. Argentina, México, España y más."),
 "/planner-2027-para-imprimir-gratis/": ("Planner 2027 para imprimir gratis: PDF de 17 páginas",
   "Planner 2027 gratis en PDF: metas del año, calendario mensual, semana tipo y habit tracker. 17 páginas para imprimir en A4, sin registro."),
 "/planner-enero-2027-para-imprimir/": ("Planner enero 2027 para imprimir gratis (PDF)",
   "Planner de enero 2027 gratis en PDF: vista mensual con feriados, 5 semanas y lista de metas del mes. Imprimilo y arrancá el año ordenado."),
 "/habit-tracker-2027-para-imprimir/": ("Habit tracker 2027 para imprimir gratis: PDF 12 meses",
   "Habit tracker 2027 gratis en PDF con los 12 meses ya fechados: 10 hábitos por mes y año en píxeles. Para imprimir, sin registro."),
 "/presupuesto-2027-excel/": ("Presupuesto 2027 Excel gratis: plantilla con fórmulas",
   "Presupuesto personal 2027 en Excel gratis: ingresos, gastos por categoría y ahorro con fórmulas listas. Funciona en Google Sheets."),
 "/plantilla-de-ahorro-mensual-excel/": ("Plantilla de ahorro mensual 2027 Excel gratis",
   "Plantilla de ahorro mensual 2027 en Excel gratis: metas por sobre, aporte por mes y avance automático. Descarga directa, también Sheets."),
 "/reto-ahorro-52-semanas-2027/": ("Reto ahorro 52 semanas 2027: Excel gratis",
   "Reto de ahorro de 52 semanas 2027 en Excel gratis: elegí el monto base, modo inverso opcional y fechas reales de cada semana."),
 "/reto-100-sobres-ahorro/": ("Reto 100 sobres ahorro 2027: plantilla gratis PDF",
   "Reto de los 100 sobres para imprimir gratis en PDF: tabla para tachar, total a ahorrar y versión por semana. Ideal para empezar 2027."),
 "/reto-no-gastar-enero-2027/": ("Reto no gastar enero 2027: calendario PDF gratis",
   "Reto de no gastar en enero 2027: reglas simples y calendario gratis en PDF para marcar cada día sin gastos. Ideal para la cuesta de enero."),
 "/presupuesto-enero-2027-cuesta-de-enero/": ("Cuesta de enero 2027: calculadora de presupuesto gratis",
   "Calculadora gratis para la cuesta de enero 2027: cargá ingresos y gastos fijos y mirá cuánto te queda por día hasta fin de mes."),
 "/plantilla-control-de-deudas-excel-gratis/": ("Plantilla control de deudas Excel gratis 2027",
   "Plantilla de control de deudas en Excel gratis: método bola de nieve y avalancha, fecha de salida e intereses ahorrados. Lista para 2027."),
 "/herramientas/calculadora-salir-de-deudas/": ("Calculadora para salir de deudas 2027: gratis online",
   "Calculadora gratis para salir de deudas: compará bola de nieve vs avalancha, mes de salida e intereses. Sin registro, en tu moneda."),
 "/herramientas/calculadora-de-ahorro/": ("Calculadora de ahorro 2027: cuánto ahorrar por mes",
   "Calculadora de ahorro gratis: poné tu meta y la fecha y te dice cuánto ahorrar por mes, semana y día en 2027. Sin registro."),
 "/calculadora-interes-compuesto-aporte-mensual/": ("Calculadora interés compuesto con aporte mensual gratis",
   "Calculadora de interés compuesto gratis: capital inicial, aporte mensual y tasa. Mirá cuánto crece tu dinero año a año, con tabla."),
 "/herramientas/calculadora-comisiones-etsy/": ("Calculadora comisiones Etsy 2027: ganancia real gratis",
   "Calculadora de comisiones de Etsy 2027 gratis: listing, transacción, procesamiento y envío. Ganancia neta y precio mínimo al instante."),
 "/herramientas/calculadora-costos-mercado-libre/": ("Calculadora Mercado Libre 2027: comisiones y envío gratis",
   "Calculadora gratis de costos de Mercado Libre 2027: comisión, cuotas y envío por país. Mirá tu ganancia real antes de publicar."),
 "/metas-y-habitos-2027/": ("Metas 2027: ejemplos por tipo y plantilla gratis",
   "Metas 2027 con ejemplos reales de ahorro, ejercicio, lectura y negocio: cómo dividir cada una por mes y semana. Plantilla gratis."),
 "/propositos-ano-nuevo-2027-plantilla/": ("Propósitos de Año Nuevo 2027: plantilla PDF gratis",
   "Plantilla gratis en PDF para tus propósitos de Año Nuevo 2027: elegí 3 metas, pasos por mes y seguimiento. Para imprimir y cumplirlos."),
 "/lista-de-compras-para-la-cena-de-ano-nuevo/": ("Lista de compras cena de Año Nuevo: PDF gratis",
   "Lista de compras para la cena de Año Nuevo gratis en PDF: cantidades por persona, por categoría y checklist para imprimir."),
 # EN
 "/en/printable-2027-calendar/": ("Printable 2027 Calendar with US Holidays: Free PDF",
   "Free printable 2027 calendar PDF with US holidays: a yearly page plus 12 monthly pages with room for notes. US Letter, no sign-up."),
 "/en/2027-calendar-one-page/": ("2027 Calendar on One Page: Free Printable PDF",
   "Free 2027 calendar on one page: the whole year at a glance in a printable PDF, US Letter landscape, with week numbers."),
 "/en/2027-calendar-with-week-numbers/": ("2027 Calendar with Week Numbers: Free PDF",
   "Free 2027 calendar with ISO week numbers on every row, Monday start. Printable PDF: yearly page plus 12 months, no sign-up."),
 "/en/january-2027-calendar-printable/": ("January 2027 Calendar Printable: Free PDF",
   "Free January 2027 calendar printable PDF with US holidays marked and space for notes. Print it in US Letter or A4, no sign-up."),
 "/en/uk-2027-calendar-bank-holidays/": ("UK 2027 Calendar with Bank Holidays: Free PDF",
   "Free UK 2027 calendar with all bank holidays and week numbers. Printable A4 PDF: yearly page plus 12 months, instant download."),
 "/en/canada-2027-calendar-holidays/": ("2027 Canada Calendar with Holidays: Free PDF",
   "Free 2027 Canada calendar with statutory holidays marked. Printable PDF in US Letter: yearly page plus 12 monthly pages."),
 "/en/2027-planner-pdf-free/": ("2027 Planner PDF Free: Goals, Monthly & Weekly",
   "Free 2027 planner PDF: yearly goals, monthly calendars, a weekly page and a habit tracker. US Letter, no sign-up."),
 "/en/2027-habit-tracker/": ("2027 Habit Tracker Printable: Free PDF, Dated",
   "Free 2027 habit tracker printable with all 12 months already dated. 10 habits per month plus a year-in-pixels page. No sign-up."),
 "/en/2027-budget-template/": ("2027 Budget Template: Free Excel & Google Sheets",
   "Free 2027 budget template for Excel and Google Sheets: income, expenses by category and savings with formulas ready. Any currency."),
 "/en/2027-savings-challenge-printable/": ("2027 Savings Challenge Printable: Free 52-Week PDF",
   "Free 2027 52-week savings challenge printable with real dates: $1, $5 and $10 versions plus a reverse mode. Instant PDF download."),
 "/en/100-envelope-challenge-printable/": ("100 Envelope Challenge Printable 2027: Free PDF",
   "Free 100 envelope challenge printable chart PDF: cross off each envelope and save $5,050. Weekly version included. Start in 2027."),
 "/en/tools/debt-payoff-calculator/": ("Debt Payoff Calculator 2027: Snowball vs Avalanche, Free",
   "Free debt payoff calculator: compare snowball vs avalanche, see your debt-free date and the interest you save. No sign-up."),
 "/en/new-years-resolutions-2027-template/": ("New Year's Resolutions 2027 Template: Free PDF",
   "Free New Year's resolutions 2027 template: pick 3 goals, break them into monthly steps and track progress. Printable PDF."),
}

def _esc(s): return html.escape(s, quote=True)

def _set_meta(h, attr, key, val):
    pat = re.compile(r'(<meta\s+%s="%s"\s+content=")[^"]*(")' % (attr, re.escape(key)))
    return pat.sub(lambda m: m.group(1) + _esc(val) + m.group(2), h)

def actuales(raiz):
    out = {}
    for p in T:
        f = os.path.join(raiz, p.strip("/"), "index.html")
        h = open(f, encoding="utf-8").read()
        t = re.search(r"<title>(.*?)</title>", h, re.S).group(1)
        d = re.search(r'<meta name="description" content="([^"]*)"', h).group(1)
        out[p] = (html.unescape(t), html.unescape(d))
    return out

def aplicar(raiz):
    for p, (t, d) in T.items():
        assert len(t) < 60 and len(d) < 155, (p, len(t), len(d))
        f = os.path.join(raiz, p.strip("/"), "index.html")
        h = open(f, encoding="utf-8").read()
        h = re.sub(r"<title>.*?</title>", lambda m: "<title>%s</title>" % _esc(t), h, count=1, flags=re.S)
        h = _set_meta(h, "name", "description", d)
        for a, k, v in (("property", "og:title", t), ("property", "og:description", d),
                        ("name", "twitter:title", t), ("name", "twitter:description", d)):
            h = _set_meta(h, a, k, v)
        open(f, "w", encoding="utf-8").write(h)
