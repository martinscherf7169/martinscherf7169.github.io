"""T62: Finanzas en pareja. Calculadora GRATIS de gastos en pareja (ES/EN) + 2 landings SEO (ES/EN) con el producto pago
'Finanzas en pareja 2027' (USD 6). JS propio: assets/pareja.js (no depende de herramientas.js).
Llamado desde build.py: T62.construir(build)."""
import html

import t1conv as T1

E = html.escape
CHECKOUT = "https://planillas-agendas-ar.impultienda.ar/checkout/finanzas-en-pareja-2027"
import precios as PR  # noqa: E402  (T73)
SLUG = "finanzas-en-pareja-2027"
PRECIO = PR.usd(SLUG)
TOOL = {"es": "/herramientas/calculadora-gastos-en-pareja/", "en": "/en/tools/split-expenses-couple-calculator/"}
LAND = {"es": "/como-dividir-gastos-en-pareja/", "en": "/en/how-to-split-finances-as-a-couple/"}
PROD = {"es": "Finanzas en pareja 2027", "en": "Couple Finances 2027"}
FORMATO = ("Planilla .xlsx (vacía y de ejemplo) + PDF imprimible, en español e inglés. Funciona en Excel 2010 o posterior, Google Sheets y LibreOffice, sin macros; en Google Sheets la pueden compartir y usar desde el celular.",
           "An .xlsx spreadsheet (blank and filled-in example) + a printable PDF, in English and Spanish. Works in Excel 2010 or later, Google Sheets and LibreOffice, no macros; in Google Sheets you can share it and use it on your phones.")


def buy(lang, pag, texto=None, cls="btn big"):
    u = f"{CHECKOUT}?utm_source=sitio&utm_medium=organico&utm_campaign=planisheets-{lang}&utm_content={pag}"
    t = texto or (f"Quiero la planilla · {PRECIO}" if lang == "es" else f"Get the spreadsheet · {PRECIO}")
    return f'<a class="{cls}" href="{E(u)}" rel="nofollow" data-buy="pareja">{t} <span class="arr">→</span></a>'


def tool_html(lang):
    es = lang == "es"
    L = lambda a, b: a if es else b
    filas = [("Alquiler / hipoteca", "Rent / mortgage", 650000, 1900), ("Supermercado", "Groceries", 380000, 650),
             ("Servicios (luz, gas, agua)", "Utilities", 90000, 230), ("Internet y celulares", "Internet & phones", 60000, 150),
             ("Salidas y delivery", "Dining out", 120000, 250)]
    gast = "".join(f'<div class="pj-g"><input name="gn" value="{E(L(a, b))}" aria-label="{L("Gasto", "Expense")}"><input name="gv" type="number" inputmode="decimal" min="0" step="any" value="{c if es else d}" aria-label="{L("Monto", "Amount")}"><button type="button" class="pj-x" aria-label="{L("Quitar", "Remove")}">×</button></div>' for a, b, c, d in filas)
    return f"""<div class="tool" data-pareja data-lang="{lang}">
<form autocomplete="off">
<div class="pj-2"><label>{L("Nombre 1", "Partner 1")}<input name="na" value="{L("Sofi", "Emma")}"></label><label>{L("Ingreso mensual neto", "Monthly take-home pay")}<input name="ia" type="number" inputmode="decimal" min="0" step="any" value="{L(1400000, 5200)}"></label></div>
<div class="pj-2"><label>{L("Nombre 2", "Partner 2")}<input name="nb" value="{L("Martín", "Jake")}"></label><label>{L("Ingreso mensual neto", "Monthly take-home pay")}<input name="ib" type="number" inputmode="decimal" min="0" step="any" value="{L(900000, 3400)}"></label></div>
<fieldset class="pj-modo"><legend>{L("¿Cómo dividen?", "How do you split?")}</legend>
<label class="pj-r"><input type="radio" name="modo" value="prop" checked> {L("Proporcional al ingreso", "Proportional to income")}</label>
<label class="pj-r"><input type="radio" name="modo" value="mitad"> 50/50</label>
<label class="pj-r"><input type="radio" name="modo" value="pers"> {L("Personalizado", "Custom")}</label>
<label data-pers hidden>{L("% que pone", "% paid by")} <span data-o="na1"></span>: <b data-o="pv"></b><input name="pp" type="range" min="0" max="100" step="1" value="60"></label></fieldset>
<fieldset><legend>{L("Gastos comunes por mes", "Shared monthly expenses")}</legend><div data-gastos>{gast}</div>
<button type="button" class="btn ghost" data-add style="justify-self:start">+ {L("Agregar gasto", "Add expense")}</button></fieldset>
</form>
<div class="out" aria-live="polite">
<div>{L("Gastos comunes del mes", "Shared expenses per month")}</div><div class="res" data-o="tot"></div>
<div class="pj-bar"><span class="c1" data-o="ba"></span><span class="c2" data-o="bb"></span></div>
<div class="row hl"><span data-o="la"></span><span data-o="pa"></span></div>
<div class="row hl"><span data-o="lb"></span><span data-o="pb"></span></div>
<div class="row"><span data-o="ea"></span><span data-o="xa"></span></div>
<div class="row"><span data-o="eb"></span><span data-o="xb"></span></div>
<div class="row"><span data-o="ra"></span><span data-o="ya"></span></div>
<div class="row"><span data-o="rb"></span><span data-o="yb"></span></div>
<p class="sub" data-o="nota"></p>
<label style="font-weight:600;font-size:.9rem">{L("Resumen para compartir", "Summary to share")}<textarea data-o="txt" rows="7" readonly style="font:inherit;font-size:.85rem;padding:10px;border-radius:12px;border:1.5px solid var(--line);width:100%;resize:vertical"></textarea></label>
<div class="actions" style="display:flex;gap:10px;flex-wrap:wrap"><button type="button" class="btn" data-copy>{L("Copiar resumen", "Copy summary")}</button><a class="btn ghost" data-wa target="_blank" rel="noopener">WhatsApp</a></div>
</div></div>"""


CSS = """<style>.pj-2{display:grid;grid-template-columns:1fr 1fr;gap:12px}.pj-modo{border:0;padding:0;margin:0;display:grid;gap:8px}.pj-modo legend,[data-pareja] legend{font-weight:700;margin-bottom:6px}
[data-pareja] fieldset{border:0;padding:0;margin:0;display:grid;gap:10px;min-width:0}.pj-r{display:flex!important;align-items:center;gap:10px}.pj-r input{width:20px!important;height:20px}
[data-pareja] input[type=range]{padding:0}.pj-g{display:grid;grid-template-columns:minmax(0,1fr) 130px 36px;gap:8px;margin-bottom:8px}.pj-g input[name=gv]{padding:12px 8px}.pj-x{border:0;background:var(--soft);border-radius:10px;font-size:1.2rem;cursor:pointer;color:inherit}
.pj-bar{display:flex;height:14px;border-radius:8px;overflow:hidden;background:var(--line);margin:6px 0}.pj-bar .c1{background:#c2185b}.pj-bar .c2{background:#f59e0b}
[data-pareja] [hidden]{display:none!important}@media(max-width:520px){.pj-2{grid-template-columns:1fr}.pj-g{grid-template-columns:minmax(0,1fr) 118px 34px;gap:6px}}</style>"""

TXT = {
    "es": dict(
        t_title="Calculadora de gastos en pareja: cuánto pone cada uno (gratis)",
        t_desc="Calculadora gratis para dividir gastos en pareja: proporcional al ingreso, 50/50 o personalizado. Ves cuánto pone cada uno, cuánto le queda y un resumen para compartir por WhatsApp.",
        t_h1="Calculadora de gastos en pareja", t_lead="Carga los ingresos de cada uno y los gastos comunes. Elige 50/50, proporcional al ingreso o un porcentaje propio y mira al instante cuánto pone cada uno y cuánto le queda.",
        t_body="""<h2>Cómo usar la calculadora</h2><ol><li>Escribe el nombre y el <b>ingreso mensual neto</b> de cada uno (lo que cobran en mano).</li><li>Elige el modo: <b>proporcional</b>, <b>50/50</b> o <b>personalizado</b>.</li><li>Carga los gastos comunes del mes: alquiler, súper, servicios, salidas. Puedes agregar o quitar filas.</li><li>Copia el resumen o mandalo por WhatsApp para que los dos estén de acuerdo.</li></ol>
<h2>¿50/50 o proporcional al ingreso?</h2><p>Con <b>50/50</b> cada uno pone la mitad. Es simple, pero si uno gana bastante menos, termina usando una parte mucho mayor de su sueldo. Con el modo <b>proporcional</b> cada uno pone el mismo porcentaje de su ingreso: si entre los dos ganan $2.300.000 y Sofi gana $1.400.000, ella pone el 61 % de los gastos comunes y Martín el 39 %. A los dos les queda la misma proporción de su sueldo libre.</p>
<p>El modo <b>personalizado</b> sirve cuando acuerdan otra cosa, por ejemplo 70/30 porque uno además paga la cuota del auto.</p>
<p>La guía completa con pros, contras y ejemplos está en <a href="/como-dividir-gastos-en-pareja/">cómo dividir gastos en pareja</a>.</p>""",
        faq=[("¿Cuál es la forma más justa de dividir los gastos en pareja?", "Si los ingresos son parecidos, 50/50 funciona bien. Si son distintos, la división proporcional al ingreso suele sentirse más justa: cada uno aporta el mismo porcentaje de lo que gana."),
             ("¿Se guardan mis datos?", "No. La calculadora funciona en tu navegador; los números no se envían a ningún servidor."),
             ("¿Cómo llevo el registro de quién pagó qué durante el mes?", f"La planilla <a href=\"/como-dividir-gastos-en-pareja/\">{PROD['es']}</a> registra cada gasto, quién lo pagó y calcula sola quién le debe a quién.")],
        l_title="Cómo dividir gastos en pareja: 50/50, proporcional o cuenta común",
        l_desc="Cómo dividir los gastos en pareja de forma justa: 50/50, proporcional al ingreso o cuenta común, con ejemplos en números, calculadora gratis y una planilla que calcula quién le debe a quién.",
        l_h1="Cómo dividir gastos en pareja (sin pelear por plata)", l_lead="Los 3 métodos que usan la mayoría de las parejas, con ejemplos en números, una calculadora gratis y una planilla que hace las cuentas por ustedes.",
        chips=["50/50 vs proporcional", "Calculadora gratis", "Planilla Excel + Google Sheets"],
        p_nombre=PROD["es"], p_sub="Excel + Google Sheets + PDF imprimible · pago único",
        p_items=["Presupuesto compartido por categoría con la parte de cada uno", "División automática: proporcional al ingreso, 50/50 o personalizada (y por gasto)", "Registro de gastos: quién pagó y <b>quién le debe a quién</b>, mes a mes", "Metas de ahorro juntos: cuánto ahorrar por mes y cuánto aporta cada uno", "Tablero mensual: presupuesto vs gastado, con gráfico", "PDF de <b>acuerdo financiero de pareja</b> para completar juntos + revisión mensual", "Versión de ejemplo completa, y también en inglés"],
        cuerpo="""<h2>Los 3 métodos para dividir gastos en pareja</h2>
<h3>1. Mitad y mitad (50/50)</h3><p>Cada uno pone lo mismo. Es el método más fácil de explicar y de controlar. Funciona bien cuando ganan parecido. El problema aparece cuando la diferencia de ingresos es grande: el que gana menos se queda sin margen para sus gastos personales o su ahorro.</p>
<h3>2. Proporcional al ingreso</h3><p>Cada uno aporta el mismo <b>porcentaje</b> de lo que gana. Se calcula así: <b>ingreso de A ÷ (ingreso de A + ingreso de B)</b>. Ese es el porcentaje de los gastos comunes que pone A.</p>
<table><thead><tr><th>Ejemplo</th><th class=n>Sofi</th><th class=n>Martín</th></tr></thead><tbody>
<tr><td>Ingreso neto</td><td class=n>$1.400.000</td><td class=n>$900.000</td></tr><tr><td>Porcentaje</td><td class=n>61 %</td><td class=n>39 %</td></tr>
<tr><td>Pone de $1.300.000 de gastos comunes (proporcional)</td><td class=n>$791.304</td><td class=n>$508.696</td></tr><tr><td>Le queda (proporcional)</td><td class=n>$608.696</td><td class=n>$391.304</td></tr>
<tr><td>Le queda si fuera 50/50</td><td class=n>$750.000</td><td class=n>$250.000</td></tr></tbody></table>
<p>Con 50/50, a Martín le quedaría el 28 % de su sueldo y a Sofi el 54 %. Con el método proporcional, a los dos les queda el 43 %.</p>
<h3>3. Cuenta común + cuentas personales</h3><p>Cada uno transfiere su parte (50/50 o proporcional) a una cuenta común de la que salen el alquiler, el súper y los servicios. Lo que queda en las cuentas personales es de cada uno, sin dar explicaciones. Es el método que más discusiones evita, porque separa "lo nuestro" de "lo mío".</p>
<h2>El problema real: quién pagó qué</h2><p>Aunque acuerden el porcentaje, en la práctica uno paga el súper con su tarjeta, el otro paga la luz, alguien paga una cena 50/50... A fin de mes nadie sabe quién le debe a quién. Para eso hay que anotar cada gasto común con quién lo pagó y cómo se divide, y sumar.</p>
<h2>Qué gastos se comparten y cuáles no</h2><ul><li><b>Comunes:</b> vivienda, servicios, supermercado, limpieza, mascotas, hijos, salidas juntos, viajes juntos.</li><li><b>Personales:</b> ropa, hobbies, regalos para la propia familia, deudas anteriores a la pareja (salvo que acuerden otra cosa).</li><li><b>Ahorro común:</b> tratenlo como un gasto fijo más (fondo de emergencia, vacaciones, mudanza).</li></ul>
<h2>Cómo tener la charla de plata</h2><ol><li>Elijan un momento tranquilo, no en medio de una discusión.</li><li>Pongan los números sobre la mesa: ingresos, gastos fijos y deudas.</li><li>Prueben juntos los 3 métodos en la calculadora y elijan uno.</li><li>Escriban el acuerdo (cuánto pone cada uno, qué es común, cada cuánto liquidan).</li><li>Revísenlo cada 6 meses o cuando cambien los ingresos.</li></ol>""",
        faq_l=[("¿Es mejor dividir 50/50 o proporcional?", "Depende de la diferencia de ingresos. Si ganan parecido, 50/50. Si uno gana bastante más, proporcional suele ser más justo porque a los dos les queda el mismo porcentaje de su sueldo."),
             ("¿Qué pasa si uno no tiene ingresos?", "Con el método proporcional, quien no tiene ingresos aporta 0 % en dinero. Muchas parejas lo compensan con tareas de la casa o cuidado; lo importante es hablarlo y escribirlo."),
             ("¿La planilla sirve en Google Sheets?", "Sí. Funciona en Excel, Google Sheets y LibreOffice, sin macros. En Google Sheets la pueden compartir y cargar gastos los dos desde el celular."),
             ("¿Cómo recibo la planilla?", "Después del pago te llega el enlace de descarga al email. Incluye la planilla vacía, una de ejemplo y el PDF del acuerdo, en español e inglés."),
             ("¿Tiene reembolso?", "Sí, 7 días. Responde el email de tu compra.")],
        cta_tool="Prueba la calculadora gratis", rel="Llevar el registro todo el año", buy_h="¿Quieren que las cuentas se hagan solas?",
        buy_p="La calculadora te dice cuánto pone cada uno. La planilla además registra quién pagó qué, calcula quién le debe a quién y les arma el tablero del mes.",
        home="Inicio", tools="Herramientas", guias="Guías"),
    "en": dict(
        t_title="Split Expenses Couple Calculator: Fair Share by Income (Free)",
        t_desc="Free couple expense split calculator: proportional to income, 50/50 or custom. See what each partner pays, what each has left, and copy a summary to share.",
        t_h1="Split Expenses Couple Calculator", t_lead="Enter each partner's income and your shared bills. Pick 50/50, proportional to income or a custom split and instantly see what each of you pays and keeps.",
        t_body="""<h2>How to use the calculator</h2><ol><li>Enter each partner's name and <b>monthly take-home pay</b>.</li><li>Pick a split: <b>proportional</b>, <b>50/50</b> or <b>custom</b>.</li><li>List your shared monthly expenses: rent, groceries, utilities, dining out. Add or remove rows.</li><li>Copy the summary or send it on WhatsApp so you're both on the same page.</li></ol>
<h2>50/50 or proportional to income?</h2><p>With <b>50/50</b> each partner pays half. Simple, but if one earns much less, they spend a far bigger share of their paycheck. With a <b>proportional</b> split each partner pays the same percentage of their income: if you earn $8,600 together and Emma earns $5,200, she covers 60% of shared expenses and Jake 40%. You both keep the same share of your pay.</p>
<p>The <b>custom</b> split is for anything else you agree on, like 70/30 because one partner also pays the car loan.</p>
<p>The full guide with pros, cons and examples: <a href="/en/how-to-split-finances-as-a-couple/">how to split finances as a couple</a>.</p>""",
        faq=[("What is the fairest way to split expenses as a couple?", "If your incomes are similar, 50/50 works well. If they differ, splitting proportionally to income usually feels fairer: each partner contributes the same percentage of what they earn."),
             ("Is my data saved?", "No. The calculator runs in your browser; nothing is sent to a server."),
             ("How do we track who paid what during the month?", f"The <a href=\"/en/how-to-split-finances-as-a-couple/\">{PROD['en']}</a> spreadsheet logs every expense, who paid it, and works out who owes whom automatically.")],
        l_title="How to Split Finances as a Couple: 50/50 vs Proportional",
        l_desc="How to split finances as a couple fairly: 50/50, proportional to income or a joint account, with worked examples, a free calculator and a spreadsheet that tracks who owes whom.",
        l_h1="How to Split Finances as a Couple (Without Fighting About Money)", l_lead="The 3 methods most couples use, with real numbers, a free calculator and a spreadsheet that does the math for you.",
        chips=["50/50 vs proportional", "Free calculator", "Excel + Google Sheets"],
        p_nombre=PROD["en"], p_sub="Excel + Google Sheets + printable PDF · one-time payment",
        p_items=["Shared budget by category with each partner's share", "Automatic split: proportional to income, 50/50 or custom (and per expense)", "Expense log: who paid and <b>who owes whom</b>, month by month", "Joint savings goals: monthly target and what each partner puts in", "Monthly dashboard: budget vs spent, with a chart", "Printable <b>couple money agreement</b> PDF + monthly review page", "Filled-in example file, plus a Spanish version"],
        cuerpo="""<h2>3 ways to split finances as a couple</h2>
<h3>1. Split everything 50/50</h3><p>Each partner pays the same amount. Easy to explain and track, and it works when you earn about the same. When incomes are far apart, the lower earner is left with little for personal spending or savings.</p>
<h3>2. Split proportionally to income</h3><p>Each partner pays the same <b>percentage</b> of what they earn. The formula: <b>A's income ÷ (A's income + B's income)</b> = the share of shared expenses A pays.</p>
<table><thead><tr><th>Example</th><th class=n>Emma</th><th class=n>Jake</th></tr></thead><tbody>
<tr><td>Take-home pay</td><td class=n>$5,200</td><td class=n>$3,400</td></tr><tr><td>Share</td><td class=n>60%</td><td class=n>40%</td></tr>
<tr><td>Pays of $3,180 shared expenses (proportional)</td><td class=n>$1,923</td><td class=n>$1,257</td></tr><tr><td>Has left (proportional)</td><td class=n>$3,277</td><td class=n>$2,143</td></tr>
<tr><td>Has left with 50/50</td><td class=n>$3,610</td><td class=n>$1,810</td></tr></tbody></table>
<p>With 50/50, Jake keeps 53% of his pay and Emma 69%. Proportionally, both keep 63%.</p>
<h3>3. Joint account + personal accounts ("yours, mine and ours")</h3><p>Each partner transfers their share (50/50 or proportional) into a joint account that pays rent, groceries and bills. Whatever stays in personal accounts is each partner's to spend, no questions asked. It's the method that prevents the most arguments.</p>
<h2>The real problem: who paid for what</h2><p>Even with an agreed split, one partner puts groceries on their card, the other pays the power bill, someone covers a dinner you meant to split... By the end of the month nobody knows who owes whom. The fix is to log each shared expense with who paid and how it's split, and add it up.</p>
<h2>What's shared and what isn't</h2><ul><li><b>Shared:</b> housing, utilities, groceries, household, pets, kids, dates, trips together.</li><li><b>Personal:</b> clothes, hobbies, gifts for your own family, debt from before the relationship (unless you agree otherwise).</li><li><b>Joint savings:</b> treat it as one more fixed bill (emergency fund, vacation, down payment).</li></ul>
<h2>How to have the money talk</h2><ol><li>Pick a calm moment, not the middle of an argument.</li><li>Put the numbers on the table: income, fixed bills and debt.</li><li>Try all 3 methods in the calculator together and pick one.</li><li>Write down the agreement (who pays what, what's shared, how often you settle up).</li><li>Review it every 6 months or when incomes change.</li></ol>""",
        faq_l=[("Is it better to split 50/50 or proportionally?", "It depends on the income gap. Similar incomes: 50/50. If one partner earns much more, proportional is usually fairer because you both keep the same share of your pay."),
             ("What if one partner has no income?", "With a proportional split, the partner with no income contributes 0% in money. Many couples balance it with housework or care; the key is to talk about it and write it down."),
             ("Does the spreadsheet work in Google Sheets?", "Yes. It works in Excel, Google Sheets and LibreOffice, no macros. In Google Sheets you can share it and both log expenses from your phones."),
             ("How do I get the file?", "Right after payment you get a download link by email: blank spreadsheet, example spreadsheet and the agreement PDF, in English and Spanish."),
             ("Is there a refund?", "Yes, 7 days. Just reply to your purchase email.")],
        cta_tool="Try the free calculator", rel="Track it all year", buy_h="Want the math done for you?",
        buy_p="The calculator tells you what each partner pays. The spreadsheet also logs who paid what, works out who owes whom and builds your monthly dashboard.",
        home="Home", tools="Tools", guias="Guides"),
}


def producto_box(lang, pag):
    x = TXT[lang]
    li = "".join(f"<li>{i}</li>" for i in x["p_items"])
    return f"""<div class="final rv t-fin" style="text-align:left"><h2>{x['p_nombre']}</h2><p>{x['p_sub']}</p><ul>{li}</ul>
<div class="cta-row">{buy(lang, pag)}<div class="price"><b>{PR.html(SLUG, lang)}</b></div></div>{T1.confianza(lang)}</div>"""


def card(lang):
    """Tarjeta de la calculadora para los hubs de herramientas y la home (build.tool_cards)."""
    x = TXT[lang]
    return (f'<a class="card rv d0" href="{TOOL[lang]}" style="text-decoration:none;color:inherit"><div class="ico">💑</div>'
            f'<h3>{E(x["t_h1"])}</h3><p>{E(x["t_desc"])}</p></a>')


def construir(B):
    import t62b as T62B
    hechos = []
    for lang in ("es", "en"):
        x, es = TXT[lang], lang == "es"
        home = "/" if es else "/en/"
        U = B.I.UI[lang]
        # ---- herramienta
        path = TOOL[lang]
        sch = [{"@context": "https://schema.org", "@type": "WebApplication", "name": x["t_h1"], "description": x["t_desc"], "url": B.SITE + path,
                "applicationCategory": "FinanceApplication", "operatingSystem": "Any", "inLanguage": lang, "isAccessibleForFree": True,
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}},
               B.crumbs_ld([(B.MARCA, home), (U["tools_name"], U["tools_path"]), (x["t_h1"], path)]), B.faq_ld(x["faq"])]
        h = B.head(lang, x["t_title"], x["t_desc"], path, "og-presupuesto.jpg", "t-fin", sch, dict(TOOL), tools_css=True) + CSS
        h += B.header(lang, dict(TOOL))
        h += f"""<main><section class="tool-hero"><div class="wrap"><div class="crumbs"><a href="{home}">{U['home_name']}</a> › <a href="{U['tools_path']}">{U['tools_name']}</a></div>
<h1>{x['t_h1']}</h1><p class="lead">{x['t_lead']}</p></div></section>
<section class="tool-sec"><div class="wrap">{tool_html(lang)}</div></section>
<section><div class="wrap">{producto_box(lang, 'tool-pareja-medio')}</div></section>
<section><div class="wrap"><article class="art" style="padding-top:0">{x['t_body']}<h2>{U['k_faq']}</h2><div class="faq">{B.faq_html(x['faq'])}</div>{T62B.relacionados(lang, 'tool')}</article></div></section></main>"""
        h += B.footer(lang) + '<script src="/assets/pareja.js?v=2" defer></script>'
        B.URLS.append((path, "0.9", dict(TOOL)))
        hechos.append(B.write(path, h))
        # ---- landing SEO
        path = LAND[lang]
        sch = [{"@context": "https://schema.org", "@type": "Product", "name": x["p_nombre"], "description": x["buy_p"], "image": B.SITE + "/img/og-presupuesto.jpg",
                "brand": {"@type": "Brand", "name": B.MARCA}, "offers": {"@type": "Offer", "price": PR.precio(SLUG), "priceCurrency": "USD", **PR.offer_extra(SLUG), "availability": "https://schema.org/InStock", "url": B.SITE + path}},
               B.crumbs_ld([(B.MARCA, home), (x["l_h1"], path)])]
        h = B.head(lang, x["l_title"], x["l_desc"], path, "og-presupuesto.jpg", "t-fin", sch, dict(LAND), tools_css=True) + CSS
        h += B.header(lang, dict(LAND))
        lf = [q for q in x["faq_l"] if not q[0].startswith(("¿Cómo recibo", "How do I get", "¿Tiene reembolso", "Is there a refund"))]
        lf += T1.faq_compra(lang, PRECIO, *FORMATO)
        h += f"""<main><section class="hero"><span class="blob a"></span><span class="blob b"></span><div class="wrap" style="grid-template-columns:1fr">
<div><div class="crumbs"><a href="{home}">{U['home_name']}</a></div><h1>{x['l_h1']}</h1><p class="lead">{x['l_lead']}</p>
<ul class="chips">{''.join(f'<li>{c}</li>' for c in x['chips'])}</ul><div class="cta-row"><a class="btn big" href="#calc">{x['cta_tool']} <span class="arr">↓</span></a>{buy(lang, 'lp-pareja-hero', None, 'btn ghost')}</div></div></div></section>
<section><div class="wrap"><article class="art">{x['cuerpo']}</article></div></section>
<section class="tool-sec" id="calc"><div class="wrap"><h2 class="center">{x['cta_tool']}</h2>{tool_html(lang)}</div></section>
<section><div class="wrap"><div class="center"><div class="kicker">{x['rel']}</div><h2>{x['buy_h']}</h2><p>{x['buy_p']}</p></div>{producto_box(lang, 'lp-pareja-medio')}</div></section>
<section class="alt"><div class="wrap"><h2 class="center">{U['k_faq']}</h2><div class="faq">{B.faq_html(lf)}</div>
<p class="center" style="margin-top:20px">{buy(lang, 'lp-pareja-final')}</p><p class="center" style="margin-top:12px"><a class="btn ghost" href="{TOOL[lang]}">{x['cta_tool']} →</a></p><article class="art">{T62B.relacionados(lang, 'land')}</article></div></section></main>"""
        h += B.footer(lang, T1.sticky(lang, buy(lang, 'lp-pareja-sticky', PRECIO, 'btn'), PROD[lang])) + '<script src="/assets/pareja.js?v=2" defer></script>'
        B.URLS.append((path, "0.9", dict(LAND)))
        hechos.append(B.write(path, h))
    return hechos + T62B.construir(B)
