"""T9: mejoras de valor percibido en páginas de producto (se aplica después de generar las páginas).
1) "Así se ve por dentro": capturas reales de la planilla (finanzas en pareja y planificador de comidas, ES/EN).
   Capturas: scripts/t9_capturas.py (xlsx -> LibreOffice -> chrome-headless-shell), en img/{pareja,couple,comidas,meal}-*.webp
2) "Lo que reciben al comprar": lista clara de archivos, formato, entrega y garantía (pareja y comidas, ES/EN).
3) "Pruébalo gratis antes de comprar": demo gratis enlazada en la página del plan para salir de deudas (ES/EN).
"""
import os

GAL = {
    "pareja": {"es": [("pareja-tablero", "Tablero: cuánto gastaron, quién le debe a quién y cómo dividen"),
                      ("pareja-gastos", "Gastos: cada gasto con quién pagó y cómo se divide"),
                      ("pareja-saldo", "Saldo: cuánto le tocaba a cada uno y cuánto pagó"),
                      ("pareja-acuerdo", "Acuerdo: ingresos y porcentaje de cada uno")],
               "en": [("couple-dashboard", "Dashboard: spent so far, who owes whom and your split"),
                      ("couple-expenses", "Expenses: every expense with who paid and how it is split"),
                      ("couple-balance", "Balance: each partner's share vs. what they paid"),
                      ("couple-agreement", "Agreement: incomes and each partner's percentage")]},
    "comidas": {"es": [("comidas-menu", "Menú de 4 semanas: desayuno, almuerzo, merienda y cena"),
                       ("comidas-lista-de-compras", "Lista de compras que se arma sola desde el menú, con costo estimado"),
                       ("comidas-presupuesto", "Presupuesto de comida por semana")],
                "en": [("meal-menu", "4-week menu: breakfast, lunch, snack and dinner"),
                       ("meal-grocery-list", "Grocery list built automatically from the menu, with estimated cost"),
                       ("meal-budget", "Weekly food budget")]},
}

INCLUYE = {
    "pareja": {
        "es": ("Finanzas en pareja 2027", "/herramientas/calculadora-gastos-en-pareja/", "lp-pareja-incluye",
               ["Planilla vacía: Tablero, Acuerdo, Presupuesto, Gastos, Saldo y Metas",
                "La misma planilla con 2 meses de ejemplo cargados, para ver cómo queda",
                "Acuerdo financiero de pareja en PDF para imprimir y completar juntos",
                "Versión en español y en inglés",
                "Funciona en Excel y Google Sheets"]),
        "en": ("Couple Finances 2027", "/en/tools/split-expenses-couple-calculator/", "lp-pareja-incluye",
               ["Blank spreadsheet: Dashboard, Agreement, Budget, Expenses, Balance and Goals",
                "The same spreadsheet with 2 example months filled in",
                "Printable couple money agreement (PDF) to fill in together",
                "English and Spanish versions",
                "Works in Excel and Google Sheets"]),
    },
    "comidas": {
        "es": ("Planificador de comidas 2027", "/herramientas/lista-de-compras-desde-menu/", "lp-comidas-incluye",
               ["Menú de 4 semanas editable, con 40 comidas cargadas para elegir",
                "Lista de compras automática por semana, ajustada a cuántas personas comen",
                "Presupuesto de comida y seguimiento de hábitos",
                "Planificador imprimible en PDF",
                "Versión en español y en inglés · Excel y Google Sheets"]),
        "en": ("Meal Planner 2027", "/en/tools/grocery-list-from-meal-plan/", "lp-comidas-incluye",
               ["Editable 4-week menu with 40 meals ready to pick",
                "Automatic weekly grocery list, scaled to how many people eat",
                "Food budget and habit tracker",
                "Printable meal planner (PDF)",
                "English and Spanish versions · Excel and Google Sheets"]),
    },
}
import precios as PR  # noqa: E402  (T73)
CHK = {"pareja": "finanzas-en-pareja-2027", "comidas": "planificador-de-comidas-2027"}
PAGINAS = {"pareja": {"es": "/como-dividir-gastos-en-pareja/", "en": "/en/how-to-split-finances-as-a-couple/"},
           "comidas": {"es": "/planificador-de-comidas-2027/", "en": "/en/meal-planner-2027/"}}
TX = {"es": dict(k1="Por dentro", h1="Así se ve por dentro", p1="Capturas reales de la planilla de ejemplo (abierta en LibreOffice). Toca una imagen para verla grande.",
                 k2="Qué reciben", h2="Lo que reciben al comprar", pago="Pago único en el checkout seguro de Impultienda. El enlace de descarga llega por email al instante.",
                 gar="✓ Garantía de 7 días: si no les sirve, se devuelve el dinero respondiendo el email de compra.", gratis="Antes, prueben gratis la calculadora →",
                 comprar="Comprar · {p}"),
      "en": dict(k1="Inside", h1="See what is inside", p1="Real screenshots of the example spreadsheet (opened in LibreOffice). Tap an image to enlarge it.",
                 k2="What you get", h2="What you get", pago="One-time payment on the secure Impultienda checkout. The download link arrives by email right away.",
                 gar="✓ 7-day guarantee: if it does not work for you, reply to your purchase email for a refund.", gratis="Try the free calculator first →",
                 comprar="Buy · {p}")}
MARCA = "<!--t9-->"


def galeria(prod, lang):
    t = TX[lang]
    figs = "".join(f'<figure class="rv" style="margin:0"><a href="/img/{f}.webp" target="_blank" rel="noopener"><img src="/img/{f}.webp" alt="{c}" loading="lazy" '
                   f'style="width:100%;height:auto;border-radius:10px;border:1px solid #dde3ea;box-shadow:0 2px 10px rgba(0,0,0,.06)"></a>'
                   f'<figcaption style="font-size:.9rem;margin-top:6px">{c}</figcaption></figure>' for f, c in GAL[prod][lang])
    return (f'<section class="alt" id="por-dentro"><div class="wrap"><div class="center"><div class="kicker">{t["k1"]}</div><h2>{t["h1"]}</h2><p>{t["p1"]}</p></div>'
            f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:18px;margin-top:18px">{figs}</div></div></section>')


def incluye(prod, lang):
    t = TX[lang]
    nombre, tool, utm, items = INCLUYE[prod][lang]
    url = (f"https://planillas-agendas-ar.impultienda.ar/checkout/{CHK[prod]}?utm_source=sitio&amp;utm_medium=organico"
           f"&amp;utm_campaign=planisheets-{lang}&amp;utm_content={utm}")
    li = "".join(f"<li>{i}</li>" for i in items)
    return (f'<section id="que-incluye"><div class="wrap grid two" style="align-items:center"><div class="rv"><div class="kicker">{t["k2"]}</div><h2>{t["h2"]}</h2>'
            f'<ul class="check">{li}</ul></div><div class="card rv d1"><h3>{nombre}</h3><p class="price" style="font-size:2rem;color:var(--fg)">{PR.html(CHK[prod], lang)}</p>'
            f'<p style="margin-bottom:8px">{t["pago"]}</p><p style="margin-bottom:16px"><b>{t["gar"]}</b></p>'
            f'<a class="btn big" href="{url}" rel="nofollow noopener" data-buy="{prod}">{t["comprar"].format(p=PR.usd(CHK[prod]))} <span class="arr">→</span></a>'
            f'<p style="margin-top:12px"><a href="{tool}">{t["gratis"]}</a></p></div></div></section>')


DEMO = {
    "es": ("/plan-para-salir-de-deudas-2027/", "/herramientas/calculadora-salir-de-deudas/",
           '<section id="prueba-gratis"><div class="wrap"><div class="final rv" style="text-align:left"><div class="kicker">Gratis</div>'
           '<h2>Pruébalo gratis antes de comprar</h2><p>La calculadora online hace el mismo cálculo que la planilla: carga tus deudas y compara '
           'bola de nieve vs. avalancha, con la fecha en que terminas de pagar y el interés total. No pide registro.</p>'
           '<p>La planilla agrega el plan mes a mes para hasta 10 deudas, el seguimiento de pagos y queda guardada en tu Excel o Google Sheets.</p>'
           '<div class="cta-row"><a class="btn big" href="/herramientas/calculadora-salir-de-deudas/">Probar la calculadora gratis <span class="arr">→</span></a></div></div></div></section>'),
    "en": ("/en/debt-payoff-planner-2027/", "/en/tools/debt-payoff-calculator/",
           '<section id="try-free"><div class="wrap"><div class="final rv" style="text-align:left"><div class="kicker">Free</div>'
           '<h2>Try it free before you buy</h2><p>The online calculator runs the same math as the spreadsheet: enter your debts and compare '
           'snowball vs. avalanche, with your debt-free date and total interest. No sign-up.</p>'
           '<p>The spreadsheet adds the month-by-month plan for up to 10 debts, payment tracking, and it stays saved in your Excel or Google Sheets.</p>'
           '<div class="cta-row"><a class="btn big" href="/en/tools/debt-payoff-calculator/">Try the free calculator <span class="arr">→</span></a></div></div></div></section>'),
}


def _editar(B, path, fn):
    f = os.path.join(B.RAIZ, path.strip("/"), "index.html")
    h = open(f, encoding="utf-8").read()
    if MARCA in h:
        return None
    n = fn(h)
    if n == h:
        raise SystemExit(f"T9: no encontré dónde insertar en {path}")
    open(f, "w", encoding="utf-8").write(n.replace("<main>", "<main>" + MARCA, 1))
    return f


def aplicar(B):
    hechos = []
    for prod in ("pareja", "comidas"):
        for lang in ("es", "en"):
            extra = galeria(prod, lang) + incluye(prod, lang)
            # antes de la sección de preguntas frecuentes (la última <section class="alt"> de <main>)
            def fn(h, extra=extra):
                i = h.rfind('<section class="alt">', 0, h.find("</main>"))
                return h if i < 0 else h[:i] + extra + h[i:]
            hechos.append(_editar(B, PAGINAS[prod][lang], fn))
    for lang, (path, tool, html) in DEMO.items():
        def fn(h, html=html, tool=tool):
            i = h.find('<section><div class="wrap grid two"')  # bloque "Lo que recibes al comprar"
            return h if i < 0 else h[:i] + html + h[i:]
        hechos.append(_editar(B, path, fn))
    return [h for h in hechos if h]
