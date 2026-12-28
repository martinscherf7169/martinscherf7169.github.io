"""T60/T90: conversión en las 9 páginas (todas las que tuvieron) con más visitas de Google (GoatCounter 20-27/12/2026) + página Acerca de / About.
aplicar(root): post-proceso del HTML ya escrito -> línea de compra arriba (t77.linea), bloque final con beneficio concreto,
precio tachado de lanzamiento (precios.py, se apaga solo después de lanzamiento_hasta) y enlaces a páginas hermanas.
construir(B): /acerca/ y /en/about/ (la vieja /about-us/ redirige a /en/about/ desde build.py)."""
import html
import os

import precios as PR
import t77
from datos import UTM

# página -> (producto, beneficio concreto, [(ruta hermana, texto)])
PAGINAS = {
    "calendario-2027-feriados-argentina-pdf": ("planner-2027-pdf",
        "El calendario es para la pared; el Planner 2027 es para organizar el año: vistas anual, mensual y semanal con los feriados de Argentina ya marcados, en A4, Carta y versión para tablet. Lo imprimís o lo usás en GoodNotes desde hoy.",
        [("/agenda-2027-semanal-para-imprimir/", "Agenda 2027 semanal para imprimir"), ("/planner-2027-para-imprimir-gratis/", "Planner 2027 gratis para imprimir"),
         ("/calendario-2027-con-semanas-numeradas/", "Calendario 2027 con semanas numeradas"), ("/planner-enero-2027-para-imprimir/", "Planner enero 2027")]),
    "planner-2027": ("planner-2027-pdf",
        "Un solo PDF con todo 2027: año, 12 meses y 52 semanas enlazados, con los feriados de tu país, en A4, Carta y tablet. Imprimís solo las hojas que usás.",
        [("/planner-2027-para-imprimir-gratis/", "Versión gratis para imprimir"), ("/planner-2027-por-uso/", "Planner 2027 según el uso"),
         ("/calendario-2027-feriados-argentina-pdf/", "Calendario 2027 con feriados"), ("/habit-tracker-2027-para-imprimir/", "Habit tracker 2027")]),
    "metas-y-habitos-2027/ahorro": ("planner-2027-pdf",
        "Metas sin agenda se olvidan en febrero: el Planner 2027 trae páginas de metas, revisión mensual y semanal para que la meta de ahorro tenga fecha y seguimiento.",
        [("/reto-ahorro-52-semanas-2027/", "Reto de ahorro 52 semanas"), ("/reto-100-sobres-ahorro/", "Reto de los 100 sobres"),
         ("/plantilla-de-ahorro-mensual-excel/", "Plantilla de ahorro mensual"), ("/herramientas/calculadora-de-ahorro/", "Calculadora de ahorro")]),
    "herramientas/calculadora-de-ahorro": ("plantilla-presupuesto-personal-2027",
        "La calculadora te da el número; la plantilla lo sostiene todo el año: presupuesto mensual, gastos, pagos a plazos y metas de ahorro con avance automático, en Excel y Google Sheets.",
        [("/plantilla-de-ahorro-mensual-excel/", "Plantilla de ahorro mensual gratis"), ("/reto-ahorro-52-semanas-2027/", "Reto 52 semanas 2027"),
         ("/cuanto-debe-ser-el-fondo-de-emergencia/", "¿Cuánto debe ser el fondo de emergencia?"), ("/presupuesto-2027-excel/", "Presupuesto 2027 en Excel")]),
    "en/tools/printable-habit-tracker": ("goal-tracker-2027",
        "Paper trackers get lost by March. The spreadsheet tracks habits and yearly, quarterly and monthly goals with automatic progress, in Google Sheets and Excel.",
        [("/en/budget-spreadsheet-2027/", "2027 budget spreadsheet"), ("/en/2027-planner-by-use/", "2027 planner by use"),
         ("/en/goal-tracker-2027/", "2027 goal tracker"), ("/en/tools/", "All free tools")]),
    "en/etsy-fees-by-country/united-kingdom": ("etsy-profit-calculator",
        "Stop guessing your margin: enter cost and price once and the spreadsheet applies Etsy listing, transaction, payment processing and offsite ads fees to show real profit per order.",
        [("/en/tools/etsy-fee-calculator/", "Free Etsy fee calculator"), ("/en/etsy-fees-by-country/", "Etsy fees by country"),
         ("/en/etsy-profit-calculator-spreadsheet/", "Etsy profit calculator spreadsheet")]),
    "en/christmas-dinner-shopping-list": ("planificador-de-comidas-2027",
        "After the holidays, keep the habit: weekly menu, automatic shopping list and food budget in one file (Excel, Google Sheets and PDF, English and Spanish).",
        [("/en/budget-spreadsheet-2027/", "2027 budget spreadsheet"), ("/en/2027-planner-by-use/", "2027 planner by use"), ("/en/tools/", "Free tools")]),
    "en/budget-spreadsheet-2027": ("plantilla-presupuesto-personal-2027",
        "Ready in 10 minutes: monthly budget, expense log, installment payments and savings goals that update themselves, in Excel and Google Sheets.",
        [("/en/2027-budget-template/", "2027 budget template"), ("/en/tools/50-30-20-budget-calculator/", "50/30/20 budget calculator"),
         ("/en/tools/savings-goal-calculator/", "Savings goal calculator"), ("/en/tools/debt-payoff-calculator/", "Debt payoff calculator")]),
    "en/2027-planner-by-use/teachers": ("2027-planner-english",
        "Plan the school year in one PDF: yearly, monthly and weekly pages linked together, in A4, US Letter and a GoodNotes tablet version.",
        [("/en/2027-planner-by-use/", "2027 planner by use"), ("/en/2027-planners/printable-planner-2027/", "Printable 2027 planner"),
         ("/en/tools/printable-habit-tracker/", "Printable habit tracker")]),
}
PAGINAS.update(__import__("t95").t90_paginas())  # T95: calendarios por país
TX = {"es": ("Lo que ganás con la versión paga", "Comprar ahora", "Páginas relacionadas", "Pago único · descarga inmediata · garantía de 7 días"),
      "en": ("What the paid version gets you", "Buy now", "Related pages", "One-time payment · instant download · 7-day money-back guarantee")}


def bloque(pag, lang):
    slug, ben, sis = PAGINAS[pag]
    d = t77._D[slug]
    h, cta, rel, garan = TX[lang]
    url = d["checkout_url"] + "?" + UTM.format(lang=lang, pagina="final")
    links = " · ".join(f'<a href="{r}">{html.escape(t)}</a>' for r, t in sis)
    return (f'<section class="t90-bot" data-t90="{slug}"><div class="wrap" style="max-width:760px;margin:28px auto;padding:18px;border:2px solid #b45309;border-radius:12px;background:#fffaf3">'
            f'<p style="margin:0 0 6px;font-weight:700">{h}: {html.escape(d["nombre"])}</p><p style="margin:0 0 10px">{html.escape(ben)}</p>'
            f'<p style="margin:0 0 10px;font-size:1.3rem;font-weight:700">{PR.html(slug, lang)}</p>'
            f'<a class="btn big" href="{html.escape(url)}" rel="nofollow noopener" data-buy="final-{slug}">{cta} →</a>'
            f'<p style="margin:8px 0 0;font-size:.85rem;opacity:.8">{garan}</p></div>'
            f'<div class="wrap" style="max-width:760px;margin:0 auto 20px"><p style="font-weight:600;margin:0 0 4px">{rel}</p><p style="margin:0">{links}</p></div></section>')


def aplicar(root):
    n = 0
    for pag, (slug, _, _) in PAGINAS.items():
        f = os.path.join(root, pag, "index.html")
        s = open(f, encoding="utf-8").read()
        lang = "en" if pag.startswith("en/") else "es"
        if "t77-top" not in s:
            h1 = s.index("</h1>")
            s = s[:h1 + 5] + t77.linea(slug, lang) + s[h1 + 5:]
        if "t90-bot" not in s:
            i = s.rindex("</main>")
            s = s[:i] + bloque(pag, lang) + s[i:]
        open(f, "w", encoding="utf-8").write(s)
        n += 1
    print("T90 conversión en", n, "páginas")


ABOUT = {
    "es": ("/acerca/", "Acerca de tukit", "Quiénes somos y qué hacemos en tukit.com.ar: plantillas de Excel y Google Sheets, planners imprimibles y herramientas gratis.",
           """<p>tukit.com.ar es un sitio independiente hecho desde Argentina que publica plantillas de Excel y Google Sheets, planners imprimibles y calculadoras gratis para organizar el dinero, el tiempo y los pequeños negocios, en español y en inglés.</p>
<p><b>Qué es gratis:</b> las calculadoras, los calendarios y muchas plantillas se usan o descargan sin registrarte. <b>Qué es pago:</b> las versiones completas, con pago único en el checkout seguro de Impultienda y descarga inmediata.</p>
<p><b>Garantía:</b> 7 días. Si la plantilla no te sirve, respondé el email de tu compra y te devolvemos el importe completo.</p>
<p>Son herramientas de organización: no somos asesores financieros, contables ni fiscales. Mercado Libre y Etsy son marcas de sus titulares; no tenemos relación con esas empresas.</p>
<p><a href="/plantillas-2027-gratis/">Ver plantillas gratis</a> · <a href="/herramientas/">Herramientas</a> · <a href="/guias/">Guías</a></p>"""),
    "en": ("/en/about/", "About tukit", "Who we are and what tukit.com.ar does: Excel and Google Sheets templates, printable planners and free tools.",
           """<p>tukit.com.ar is an independent site made in Argentina. It publishes Excel and Google Sheets templates, printable planners and free calculators to organize money, time and small businesses, in English and Spanish.</p>
<p><b>What's free:</b> the calculators, calendars and many templates, with no sign-up. <b>What's paid:</b> the full versions, a one-time payment in Impultienda's secure checkout with instant download.</p>
<p><b>Guarantee:</b> 7 days. If a template doesn't work for you, reply to your purchase email and we refund the full amount.</p>
<p>These are planning tools, not financial, accounting or tax advice. Etsy and Mercado Libre are trademarks of their owners; we are not affiliated with them.</p>
<p><a href="/en/tools/">Free tools</a> · <a href="/en/guides/">Guides</a> · <a href="/en/">Home</a></p>"""),
}


def construir(B):
    hechos = []
    alt = {l: v[0] for l, v in ABOUT.items()}
    for lang, (path, h1, desc, body) in ABOUT.items():
        h = B.head(lang, h1 + " | " + B.MARCA, desc, path, B.P["presupuesto"]["og"], alt=alt)
        h += B.header(lang, alt) + f'<main><section><div class="wrap" style="max-width:760px"><h1>{h1}</h1>{body}</div></section></main>' + B.footer(lang)
        B.URLS.append((path, "0.4", alt))
        hechos.append(B.write(path, h))
    return hechos
