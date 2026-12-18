"""T64: Planificador de comidas 2027 (USD 6). Herramienta GRATIS 'lista de compras desde el menú' (ES/EN), landing del producto,
freebie 'planificador de cena de Navidad y Año Nuevo' (PDF en /descargas, hecho por t64_archivos.py) y 10 long tail ES/EN.
Datos: _gen/t64_datos.json (t64_archivos.py). JS: assets/comidas.js. Llamado desde build.py: T64.construir(build)."""
import html, json, os

import t1conv as T1

E = html.escape
AQUI = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(AQUI, "t64_datos.json")))
FECHA = "2026-12-17"
CHECKOUT = "https://planillas-agendas-ar.impultienda.ar/checkout/planificador-de-comidas-2027"
import precios as PR  # noqa: E402  (T73)
SLUG = "planificador-de-comidas-2027"
PRECIO = PR.usd(SLUG)
TOOL = {"es": "/herramientas/lista-de-compras-desde-menu/", "en": "/en/tools/grocery-list-from-meal-plan/"}
LAND = {"es": "/planificador-de-comidas-2027/", "en": "/en/meal-planner-2027/"}
FREE = {"es": "/planificador-cena-de-navidad-y-ano-nuevo/", "en": "/en/christmas-dinner-planner-printable/"}
PDF = {"es": "/descargas/planificador-cena-navidad-ano-nuevo.pdf", "en": "/descargas/christmas-dinner-planner-printable.pdf"}
OG = "og-presupuesto.jpg"
JS = '<script src="/assets/comidas.js?v=2" defer></script>'
L = lambda lang, a, b: a if lang == "es" else b

CSS = """<style>[data-comidas] .cm-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:6px 14px}
[data-comidas] .cm-m{display:grid;grid-template-columns:minmax(0,1fr) 64px;gap:8px;align-items:center;font-size:.9rem;font-weight:400}
[data-comidas] .cm-m input{padding:8px}[data-comidas] fieldset{border:0;padding:0;margin:0 0 10px;min-width:0}[data-comidas] legend{font-weight:700;margin-bottom:6px}
.cm-cat{font-size:1rem;margin:14px 0 4px}.cm-ul{list-style:none;padding:0;margin:0;display:grid;gap:4px}.cm-ul label{display:flex!important;gap:8px;align-items:center;font-weight:400}
.cm-ul input{width:18px!important;height:18px}.cm-ul b{margin-left:auto}.cm-ul input:checked~span{text-decoration:line-through;opacity:.6}
table.cm-t td,table.cm-t th{text-align:center}table.cm-t td:first-child,table.cm-t th:first-child{text-align:left}</style>"""

DEF = {0: 3, 7: 2, 10: 2, 11: 2, 12: 2, 14: 1, 16: 2}  # índice de comida -> veces por defecto


def buy(lang, pag, texto=None, cls="btn big"):
    u = f"{CHECKOUT}?utm_source=sitio&utm_medium=organico&utm_campaign=planisheets-{lang}&utm_content={pag}"
    t = texto or L(lang, f"Quiero el planificador · {PRECIO}", f"Get the meal planner · {PRECIO}")
    return f'<a class="{cls}" href="{E(u)}" rel="nofollow" data-buy="comidas">{t} <span class="arr">→</span></a>'


def tool_html(lang):
    li = 0 if lang == "es" else 1
    grupos = ""
    for tipo, nom in enumerate(L(lang, ["Desayunos y meriendas", "Almuerzos y cenas"], ["Breakfasts & snacks", "Lunches & dinners"])):
        ms = "".join(f'<label class="cm-m"><span>{E(c[li])}</span><input type="number" min="0" max="14" step="1" inputmode="numeric" value="{DEF.get(i, 0)}" data-i="{i}" aria-label="{E(c[li])}"></label>'
                     for i, c in enumerate(D["comidas"]) if c[2] == tipo)
        grupos += f"<fieldset><legend>{nom} <small style='font-weight:400'>({L(lang, 'veces en la semana', 'times this week')})</small></legend><div class='cm-grid'>{ms}</div></fieldset>"
    data = json.dumps({"ing": D["ing"], "cats": D["cats"], "comidas": D["comidas"]}, ensure_ascii=False).replace("</", "<\\/")
    return f"""<div class="tool" data-comidas data-lang="{lang}"><script type="application/json" id="cm-data">{data}</script>
<form autocomplete="off" onsubmit="return false"><label style="max-width:240px">{L(lang, "¿Para cuántas personas?", "How many people?")}<input name="personas" type="number" min="1" max="20" value="2" inputmode="numeric"></label>
{grupos}<button type="button" class="btn ghost" data-clear style="justify-self:start">{L(lang, "Vaciar menú", "Clear menu")}</button></form>
<div class="out" aria-live="polite"><div>{L(lang, "Costo estimado de la semana", "Estimated cost for the week")}</div><div class="res" data-o="tot"></div>
<p class="sub">{L(lang, "Precios de referencia de supermercado en Argentina (dic-2026). En la planilla cargas los tuyos.", "Average US grocery prices (Dec 2026). Enter your own in the spreadsheet.")}</p>
<div data-o="lista"></div>
<label style="font-weight:600;font-size:.9rem;margin-top:10px">{L(lang, "Lista para copiar", "List to copy")}<textarea data-o="txt" rows="6" readonly style="font:inherit;font-size:.85rem;padding:10px;border-radius:12px;border:1.5px solid var(--line);width:100%;resize:vertical"></textarea></label>
<div style="display:flex;gap:10px;flex-wrap:wrap"><button type="button" class="btn" data-copy>{L(lang, "Copiar lista", "Copy list")}</button><a class="btn ghost" data-wa target="_blank" rel="noopener">WhatsApp</a></div></div></div>"""


def cena_tabla(lang):
    cab = "".join(f"<th>{g}</th>" for g in D["inv"])
    filas = "".join(f"<tr><td>{E(n)}</td>" + "".join(f"<td>{x}</td>" for x in xs) + "</tr>" for n, xs, _ in D["cena"][lang])
    return f'<div style="overflow-x:auto"><table class="cm-t"><thead><tr><th>{L(lang, "Producto · invitados →", "Item · guests →")}</th>{cab}</tr></thead><tbody>{filas}</tbody></table></div>'


def crono_html(lang):
    return "<ul>" + "".join(f"<li><b>{E(a)}:</b> {E(b)}</li>" for a, b in D["crono"][lang]) + "</ul>"


PROD = {
    "es": dict(nombre="Planificador de comidas 2027", sub="Excel + Google Sheets + PDF imprimible · pago único · español e inglés",
               items=["Menú semanal de 7 días × 4 semanas (desayuno, almuerzo, merienda y cena)", "<b>Lista de compras automática</b> por categoría (verdulería, carnicería, almacén...) según el menú y la cantidad de personas",
                      "Presupuesto del súper: costo estimado por semana vs lo que quieres gastar", "Banco de 40 comidas con ingredientes, editable: agrega las tuyas",
                      "Seguimiento de 12 semanas: peso, vasos de agua y hábitos, con gráfico", "PDF imprimible: menú semanal, lista de compras y seguimiento para la heladera"],
               buy_h="¿Quieres que la lista de compras se arme sola todas las semanas?",
               buy_p="La herramienta gratis arma la lista de una semana. El planificador guarda 4 semanas de menú, suma el presupuesto del súper y te deja tus propias comidas y precios."),
    "en": dict(nombre="Meal Planner 2027", sub="Excel + Google Sheets + printable PDF · one-time payment · English & Spanish",
               items=["Weekly menu for 7 days × 4 weeks (breakfast, lunch, snack and dinner)", "<b>Automatic grocery list</b> by aisle (produce, meat, dairy, pantry...) from your menu and household size",
                      "Grocery budget: estimated weekly cost vs what you want to spend", "Bank of 40 meals with ingredients, fully editable: add your own",
                      "12-week tracker: weight, water and habits, with a chart", "Printable PDF: weekly menu, grocery list and tracker for the fridge"],
               buy_h="Want your grocery list built automatically every week?",
               buy_p="The free tool builds one week's list. The planner keeps 4 weeks of menus, adds up your grocery budget and lets you use your own meals and prices."),
}


def producto_box(lang, pag):
    x = PROD[lang]
    li = "".join(f"<li>{i}</li>" for i in x["items"])
    return f"""<div class="final rv t-fin" style="text-align:left"><h2>{x['nombre']}</h2><p>{x['sub']}</p><ul>{li}</ul>
<div class="cta-row">{buy(lang, pag)}<div class="price"><b>{PR.html(SLUG, lang)}</b></div></div>{T1.confianza(lang)}</div>"""


def card(lang):
    t = L(lang, "Lista de compras desde el menú semanal", "Grocery List from Meal Plan")
    d = L(lang, "Elige las comidas de la semana y arma la lista del súper por categoría, con costo estimado. Gratis.", "Pick this week's meals and get a grocery list by aisle with an estimated cost. Free.")
    c2 = L(lang, "Planificador de cena de Navidad y Año Nuevo (PDF)", "Christmas Dinner Planner (free PDF)")
    d2 = L(lang, "Menú, lista de compras según invitados, cronograma y presupuesto. Gratis para imprimir.", "Menu, shopping list by number of guests, timeline and budget. Free printable.")
    return (f'<a class="card rv d1" href="{TOOL[lang]}" style="text-decoration:none;color:inherit"><div class="ico">🛒</div><h3>{t}</h3><p>{d}</p></a>'
            f'<a class="card rv d2" href="{FREE[lang]}" style="text-decoration:none;color:inherit"><div class="ico">🎄</div><h3>{c2}</h3><p>{d2}</p></a>')


# ---------------- long tail: (key, recurso 'free'|'calc', {es, en}) — fiestas primero
P = [
    dict(key="porpersona", rec="free",
         es=dict(path="/cuanta-comida-por-persona-cena-de-navidad/", title="Cuánta comida por persona para la cena de Navidad y Año Nuevo (tabla)",
                 desc="Cuánta carne, picada, ensalada, pan dulce, bebida y hielo calcular por persona para Nochebuena y Año Nuevo, con tabla para 6, 8, 10, 12 y 15 invitados y PDF gratis.",
                 h1="Cuánta comida por persona para Navidad y Año Nuevo", lead="La tabla rápida para no quedarte corto ni tirar comida: cantidades por persona y totales para 6 a 15 invitados.",
                 cuerpo="""<h2>La regla rápida</h2><p>Para una cena completa (picada, plato principal, guarniciones y postre) calcula por adulto: <b>100 g de picada</b>, <b>400 g de carne cruda</b> (cerdo, pollo o lechón; con hueso un poco más), <b>200 g de ensalada rusa</b> y <b>100 g de ensalada verde</b>, <b>1/6 de pan dulce</b>, <b>50 g de turrones y garrapiñadas</b>, <b>750 ml de gaseosa o agua</b>, <b>1/3 de botella de vino</b> y <b>1/3 de sidra o espumante</b> para el brindis. El hielo: <b>1 kg por persona</b>, porque en diciembre hace calor.</p>
<h2>Tabla para 6 a 15 invitados</h2>TABLA<p>Los chicos comen más o menos la mitad. Si hay mucha picada, baja la carne a 300 g por persona; si la cena empieza tarde y la picada es liviana, subila a 450 g.</p>
<h2>Cómo evitar que sobre (o que falte)</h2><ul><li>Confirma cuántos son 3 días antes y pide que avisen quién lleva qué.</li><li>Lo que más sobra en las fiestas: pan, ensalada rusa y postre. Lo que más falta: hielo y bebida fría.</li><li>Compra lo de almacén y bebidas con tiempo; la carne y el pan, 1 o 2 días antes.</li></ul>""",
                 faq=[("¿Cuánta carne por persona para Navidad?", "Unos 400 g de carne cruda por adulto si hay picada y guarniciones. Si es la única comida fuerte, 500 g."),
                      ("¿Cuánto pan dulce por persona?", "Un pan dulce de 500 g alcanza para unas 6 personas, junto con turrones y garrapiñadas."),
                      ("¿Cuántas botellas de sidra para el brindis?", "Una botella cada 3 personas para el brindis de medianoche.")]),
         en=dict(path="/en/how-much-food-per-person-christmas-dinner/", title="How Much Food per Person for Christmas Dinner (Chart for 6-15 Guests)",
                 desc="How much turkey, ham, potatoes, sides, rolls, pie, wine and ice to buy per person for Christmas or New Year's Eve dinner, with a chart for 6 to 15 guests and a free printable.",
                 h1="How Much Food per Person for Christmas Dinner", lead="A quick chart so you don't run short or throw food away: per-person amounts and totals for 6 to 15 guests.",
                 cuerpo="""<h2>The rule of thumb</h2><p>For a full dinner (appetizers, a main, sides and dessert) plan per adult: <b>1.5 lb of whole raw turkey</b> (or 3/4 lb bone-in ham), <b>3 oz of cheese and charcuterie</b>, <b>1/2 lb of potatoes</b>, <b>1/3 lb of green beans or vegetables</b>, <b>2 dinner rolls</b>, <b>1/8 of a pie</b>, <b>1 quart of soda or water</b>, <b>1/3 bottle of wine</b> and <b>1/4 bottle of sparkling wine</b> for the toast.</p>
<h2>Chart for 6 to 15 guests</h2>TABLA<p>Kids eat about half. If you're serving both turkey and ham, cut each to about two thirds. Want leftovers? Add 25% to the turkey.</p>
<h2>How to avoid running short (or wasting food)</h2><ul><li>Confirm your headcount 3 days ahead and ask who's bringing what.</li><li>What's usually left over: rolls, stuffing and dessert. What runs out: ice and cold drinks.</li><li>Buy pantry items and drinks early; buy the turkey with enough time to thaw (1 day per 4-5 lb in the fridge).</li></ul>""",
                 faq=[("How much turkey per person?", "About 1.5 lb of whole raw turkey per adult, or 2 lb if you want leftovers."),
                      ("How much ham per person?", "About 3/4 lb of bone-in ham or 1/2 lb of boneless ham per adult."),
                      ("How many bottles of wine for 10 guests?", "Plan about 1/3 bottle per adult for dinner (4 bottles for 10) plus 2-3 bottles of sparkling for the toast.")])),
    dict(key="listafiestas", rec="free",
         es=dict(path="/lista-de-compras-para-la-cena-de-ano-nuevo/", title="Lista de compras para la cena de Navidad y Año Nuevo (PDF gratis)",
                 desc="Lista de compras completa para la cena de Nochebuena y Año Nuevo por rubro (carnicería, verdulería, panadería, bebidas), con cantidades según invitados y cronograma. PDF gratis.",
                 h1="Lista de compras para la cena de Navidad y Año Nuevo", lead="Todo lo que hay que comprar, ordenado por rubro y con cantidades según cuántos son, más el cronograma de qué hacer cada día.",
                 cuerpo="""<h2>La lista por rubro</h2><ul><li><b>Carnicería y fiambrería:</b> carne principal (cerdo, pollo, lechón o vacío), peceto para el vitel toné, fiambres y quesos para la picada.</li><li><b>Verdulería:</b> papa, zanahoria y arvejas para la rusa, lechuga, tomate, cebolla, limones, frutas para la ensalada de frutas.</li><li><b>Almacén:</b> mayonesa, atún y alcaparras (vitel toné), aceite, sal, especias, aceitunas, maní, garrapiñadas.</li><li><b>Panadería:</b> pan para sándwiches de miga o pan de pancho, pan dulce.</li><li><b>Bebidas:</b> agua, gaseosas, vino, sidra o espumante, hielo.</li><li><b>Otros:</b> servilletas, vasos, papel aluminio, bolsas de residuos.</li></ul>
<h2>Cantidades según invitados</h2>TABLA
<h2>Cronograma: qué comprar y qué hacer cada día</h2>CRONO""",
                 faq=[("¿Con cuánta anticipación compro para Navidad?", "Lo de almacén y bebidas, una semana antes. La carne y el pan, 1 o 2 días antes. El hielo, el mismo día."),
                      ("¿Qué no puede faltar en la mesa de Año Nuevo?", "Picada, una carne fría o caliente, ensaladas, pan dulce, turrones, sidra o espumante para el brindis y mucho hielo."),
                      ("¿El PDF es gratis?", "Sí, se descarga sin registro y es para uso personal.")]),
         en=dict(path="/en/christmas-dinner-shopping-list/", title="Christmas Dinner Shopping List (Free Printable PDF)",
                 desc="Complete Christmas dinner shopping list by aisle (meat, produce, bakery, drinks), with amounts by number of guests and a day-by-day timeline. Free printable PDF.",
                 h1="Christmas Dinner Shopping List", lead="Everything to buy, sorted by aisle with amounts for your number of guests, plus a timeline of what to do each day.",
                 cuerpo="""<h2>The list by aisle</h2><ul><li><b>Meat & deli:</b> turkey or ham, bacon, cheese and charcuterie for appetizers.</li><li><b>Produce:</b> potatoes, green beans, carrots, onions, celery, salad greens, cranberries, lemons, fresh herbs.</li><li><b>Dairy:</b> butter, milk, heavy cream, sour cream, eggs.</li><li><b>Pantry:</b> stuffing mix or bread cubes, chicken broth, flour, sugar, spices, gravy mix.</li><li><b>Bakery:</b> dinner rolls, pies.</li><li><b>Drinks:</b> water, soda, wine, sparkling wine, ice.</li><li><b>Other:</b> foil, roasting pan, napkins, storage containers for leftovers.</li></ul>
<h2>Amounts by number of guests</h2>TABLA
<h2>Timeline: what to buy and prep each day</h2>CRONO""",
                 faq=[("When should I buy groceries for Christmas dinner?", "Pantry items and drinks a week ahead, a frozen turkey 4-5 days ahead so it can thaw, fresh produce and rolls 1-2 days ahead, ice on the day."),
                      ("What do I need for a basic Christmas dinner?", "A main (turkey or ham), mashed potatoes, a green vegetable, stuffing, rolls, gravy, a dessert and drinks."),
                      ("Is the PDF free?", "Yes, it downloads with no sign-up, for personal use.")])),
    dict(key="economico", rec="calc",
         es=dict(path="/menu-semanal-economico-para-familia/", title="Menú semanal económico para la familia (con lista de compras)",
                 desc="Menú semanal económico para 4 personas con lista de compras por categoría y costo estimado. Ideas baratas, cómo ahorrar en el súper y herramienta gratis para armar tu lista.",
                 h1="Menú semanal económico para la familia", lead="Un menú de 7 días barato y rendidor, con la lista de compras armada sola y el costo estimado. Cambia las comidas y mira cómo baja el total.",
                 cuerpo="""<h2>Las 5 reglas de un menú barato</h2><ol><li><b>Repite ingredientes:</b> si compras zapallo, usalo en el puré del lunes y en la tarta del miércoles.</li><li><b>Cocina doble:</b> guiso, lentejas o salsa para dos días (o para el freezer).</li><li><b>Proteínas baratas:</b> huevo, legumbres, pollo entero y carne picada rinden más que los cortes.</li><li><b>Verdura de estación:</b> en verano tomate, zapallito y berenjena; en invierno zapallo, acelga y papa.</li><li><b>Una sola compra grande por semana,</b> con lista. Cada visita extra al súper suma gastos que no planeabas.</li></ol>
<h2>Un menú económico de ejemplo</h2><table><thead><tr><th>Día</th><th>Almuerzo</th><th>Cena</th></tr></thead><tbody><tr><td>Lunes</td><td>Fideos con salsa de tomate</td><td>Tortilla de papa y ensalada</td></tr><tr><td>Martes</td><td>Lentejas guisadas</td><td>Tarta de zapallito</td></tr><tr><td>Miércoles</td><td>Pollo al horno con papas</td><td>Sándwich de pollo (lo que sobró)</td></tr><tr><td>Jueves</td><td>Arroz con verduras y huevo</td><td>Sopa de verduras</td></tr><tr><td>Viernes</td><td>Hamburguesas caseras</td><td>Pizza casera</td></tr><tr><td>Sábado</td><td>Guiso de arroz</td><td>Omelette de verduras</td></tr><tr><td>Domingo</td><td>Milanesas con puré</td><td>Lo que sobró de la semana</td></tr></tbody></table>
<p>Usa la herramienta de abajo: marca cuántas veces comes cada plato, pon cuántos son y sale la lista con el costo aproximado.</p>""",
                 faq=[("¿Cuánto gasta en comida por semana una familia de 4?", "Depende mucho de qué compran; con un menú casero como el de esta página, la herramienta te da el costo estimado con precios de referencia."),
                      ("¿Qué comidas son más baratas?", "Las que se basan en legumbres, huevo, arroz, fideos, papa y verdura de estación."),
                      ("¿Cómo dejo de gastar de más en el súper?", "Planificando el menú, comprando con lista una vez por semana y fijando un presupuesto semanal.")]),
         en=dict(path="/en/cheap-weekly-meal-plan-for-family/", title="Cheap Weekly Meal Plan for a Family (with Grocery List)",
                 desc="A cheap weekly meal plan for a family of 4 with an automatic grocery list by aisle and estimated cost. Budget meal ideas, grocery-saving rules and a free list maker.",
                 h1="Cheap Weekly Meal Plan for a Family", lead="A budget-friendly 7-day menu with the grocery list built for you and an estimated cost. Swap meals and watch the total change.",
                 cuerpo="""<h2>5 rules for a cheap meal plan</h2><ol><li><b>Reuse ingredients:</b> the squash in Monday's soup goes into Wednesday's pasta.</li><li><b>Cook double:</b> chili, lentils or sauce for two nights (or the freezer).</li><li><b>Cheap proteins:</b> eggs, beans, whole chicken and ground meat stretch further than cuts.</li><li><b>Seasonal produce</b> and frozen vegetables are cheaper and keep longer.</li><li><b>One big shop a week</b> with a list. Every extra trip adds unplanned spending.</li></ol>
<h2>A sample budget menu</h2><table><thead><tr><th>Day</th><th>Lunch</th><th>Dinner</th></tr></thead><tbody><tr><td>Mon</td><td>Pasta with tomato sauce</td><td>Potato omelette and salad</td></tr><tr><td>Tue</td><td>Lentil stew</td><td>Zucchini pie</td></tr><tr><td>Wed</td><td>Roast chicken and potatoes</td><td>Leftover chicken sandwiches</td></tr><tr><td>Thu</td><td>Veggie fried rice with egg</td><td>Vegetable soup</td></tr><tr><td>Fri</td><td>Homemade burgers</td><td>Homemade pizza</td></tr><tr><td>Sat</td><td>Rice stew</td><td>Veggie omelette</td></tr><tr><td>Sun</td><td>Breaded chicken and mash</td><td>Leftovers night</td></tr></tbody></table>
<p>Use the tool below: set how many times you eat each meal and how many people, and you get the list with an approximate cost.</p>""",
                 faq=[("How much should a family of 4 spend on groceries per week?", "It varies a lot by state and diet; with a home-cooked menu like this one, the tool gives you an estimate using average US prices."),
                      ("What are the cheapest meals to make?", "Meals built on beans, lentils, eggs, rice, pasta, potatoes and seasonal vegetables."),
                      ("How do I stop overspending on groceries?", "Plan the menu, shop once a week with a list and set a weekly grocery budget.")])),
    dict(key="plantilla", rec="calc",
         es=dict(path="/plantilla-menu-semanal-excel/", title="Plantilla de menú semanal en Excel con lista de compras automática",
                 desc="Plantilla de menú semanal en Excel y Google Sheets: eliges las comidas y la lista de compras se arma sola por categoría, con presupuesto del súper. Herramienta gratis online.",
                 h1="Plantilla de menú semanal en Excel (con lista de compras)", lead="Qué tiene que tener una buena plantilla de menú semanal, cómo armarla y una versión online gratis para probar ahora.",
                 cuerpo="""<h2>Qué tiene que tener la plantilla</h2><ul><li><b>Grilla de 7 días</b> con desayuno, almuerzo, merienda y cena.</li><li><b>Banco de comidas</b> con sus ingredientes, para elegir de una lista en vez de escribir.</li><li><b>Lista de compras automática:</b> que sume los ingredientes de todo el menú y los multiplique por la cantidad de personas.</li><li><b>Categorías del súper</b> (verdulería, carnicería, lácteos, almacén) para recorrerlo una sola vez.</li><li><b>Presupuesto:</b> precio de cada ingrediente y costo total de la semana.</li></ul>
<h2>Cómo se arma en Excel</h2><p>La lista automática se hace con una hoja de ingredientes por comida y una fórmula <code>SUMAPRODUCTO</code> que cuenta cuántas veces aparece cada comida en el menú. Es el paso donde la mayoría abandona: hay que mantener los rangos al agregar comidas. Si no quieres armarla, prueba la herramienta gratis de abajo o usa la planilla lista.</p>""",
                 faq=[("¿Funciona en Google Sheets?", "Sí, la planilla del planificador funciona en Excel, Google Sheets y LibreOffice, sin macros."),
                      ("¿Puedo agregar mis propias comidas?", "Sí, en la planilla el banco tiene 40 comidas y lugar para agregar las tuyas con sus ingredientes."),
                      ("¿Cómo recibo la planilla?", "Después del pago te llega el enlace de descarga al email.")]),
         en=dict(path="/en/weekly-meal-planner-template-excel/", title="Weekly Meal Planner Template for Excel with Automatic Grocery List",
                 desc="Weekly meal planner template for Excel and Google Sheets: pick meals and the grocery list builds itself by aisle, with a grocery budget. Free online version to try now.",
                 h1="Weekly Meal Planner Template for Excel (with Grocery List)", lead="What a good weekly meal planner template needs, how it works, and a free online version you can try right now.",
                 cuerpo="""<h2>What the template should include</h2><ul><li><b>A 7-day grid</b> with breakfast, lunch, snack and dinner.</li><li><b>A meal bank</b> with ingredients, so you pick from a list instead of typing.</li><li><b>An automatic grocery list</b> that adds up every ingredient in the menu and multiplies by household size.</li><li><b>Store aisles</b> (produce, meat, dairy, pantry) so you walk the store once.</li><li><b>A budget:</b> price per ingredient and the total cost of the week.</li></ul>
<h2>How it works in Excel</h2><p>The automatic list uses an ingredients-per-meal sheet and a <code>SUMPRODUCT</code> formula that counts how often each meal appears in the menu. That's where most DIY templates break: ranges must be kept up to date as you add meals. Try the free tool below or use the ready-made spreadsheet.</p>""",
                 faq=[("Does it work in Google Sheets?", "Yes, the planner spreadsheet works in Excel, Google Sheets and LibreOffice, with no macros."),
                      ("Can I add my own meals?", "Yes, the bank has 40 meals and room to add yours with their ingredients."),
                      ("How do I get the file?", "Right after payment you get a download link by email.")])),
    dict(key="organizar", rec="calc",
         es=dict(path="/como-organizar-las-comidas-de-la-semana/", title="Cómo organizar las comidas de la semana en 30 minutos",
                 desc="Cómo organizar las comidas de la semana paso a paso: elegir el menú, armar la lista de compras, cocinar el domingo y no tirar comida. Con herramienta gratis de lista de compras.",
                 h1="Cómo organizar las comidas de la semana", lead="El método de 5 pasos para dejar de pensar todos los días \"¿qué cocinamos hoy?\" y gastar menos en el súper.",
                 cuerpo="""<h2>El método en 5 pasos</h2><ol><li><b>Mira la semana:</b> qué días comen afuera, quién llega tarde, si hay algún cumpleaños.</li><li><b>Elige 5 cenas y 2 comodines</b> (sobras o algo rápido). Repite desayunos y meriendas: no hace falta variedad ahí.</li><li><b>Arma la lista de compras</b> desde el menú, por categoría del súper, y revisa la heladera antes de salir.</li><li><b>Prep del domingo (1 hora):</b> lava y corta verdura, cocina un cereal o legumbre, deja una salsa lista.</li><li><b>Pega el menú en la heladera</b> y anota qué funcionó para repetir el mes siguiente.</li></ol>
<h2>Errores comunes</h2><ul><li>Planificar comidas demasiado elaboradas para un martes.</li><li>No contar con las sobras: tiran comida y vuelven al súper.</li><li>Comprar sin lista "porque ya sé lo que falta".</li></ul>""",
                 faq=[("¿Cuánto tiempo lleva planificar el menú?", "La primera vez, unos 30 minutos. Con un banco de comidas y la lista automática, después son 10 minutos por semana."),
                      ("¿Conviene planificar para el mes entero?", "Con 4 menús semanales que rotan alcanza: es lo que trae el planificador."),
                      ("¿Sirve para una persona sola?", "Sí, pones 1 persona y la lista se ajusta.")]),
         en=dict(path="/en/how-to-meal-plan-for-the-week/", title="How to Meal Plan for the Week (in 30 Minutes)",
                 desc="How to meal plan for the week step by step: pick the menu, build the grocery list, Sunday prep and less food waste. With a free grocery list maker.",
                 h1="How to Meal Plan for the Week", lead="A 5-step method to stop asking \"what's for dinner?\" every day and spend less at the grocery store.",
                 cuerpo="""<h2>The 5-step method</h2><ol><li><b>Check your week:</b> nights out, late workdays, birthdays.</li><li><b>Pick 5 dinners and 2 flex nights</b> (leftovers or something quick). Repeat breakfasts and snacks: you don't need variety there.</li><li><b>Build the grocery list</b> from the menu, by aisle, and check the fridge before you go.</li><li><b>Sunday prep (1 hour):</b> wash and chop vegetables, cook a grain or beans, make one sauce.</li><li><b>Stick the menu on the fridge</b> and note what worked so you can repeat it next month.</li></ol>
<h2>Common mistakes</h2><ul><li>Planning elaborate meals for a Tuesday.</li><li>Ignoring leftovers: food gets thrown out and you shop again.</li><li>Shopping without a list "because I know what we need".</li></ul>""",
                 faq=[("How long does meal planning take?", "About 30 minutes the first time. With a meal bank and an automatic list, about 10 minutes a week after that."),
                      ("Should I plan a whole month?", "4 rotating weekly menus are enough: that's what the planner includes."),
                      ("Does it work for one person?", "Yes, set 1 person and the list adjusts.")])),
]


def lt_path(p, lang):
    return p[lang]["path"]


def relacionados(lang, actual):
    h = L(lang, "Más sobre comidas y fiestas", "More on meal planning and holidays")
    links = [(FREE[lang], L(lang, "Planificador de cena de Navidad y Año Nuevo (PDF gratis)", "Christmas dinner planner (free PDF)")),
             (TOOL[lang], L(lang, "Lista de compras desde el menú (gratis)", "Grocery list from meal plan (free)")),
             (LAND[lang], PROD[lang]["nombre"])] + [(lt_path(p, lang), p[lang]["h1"]) for p in P]
    return f"<h2>{h}</h2><ul>" + "".join(f'<li><a href="{u}">{E(t)}</a></li>' for u, t in links if u != actual) + "</ul>"


def _page(B, lang, alt, path, title, desc, h1, lead, cta, cuerpo_html, recurso, faq, sch_extra, pag, og_type="website", tool_bc=False, producto=False):
    home = "/" if lang == "es" else "/en/"
    U = B.I.UI[lang]
    bc = [(B.MARCA, home)] + ([(U["tools_name"], U["tools_path"])] if tool_bc else []) + [(h1, path)]
    sch = sch_extra + [B.crumbs_ld(bc), B.faq_ld(faq)]
    h = B.head(lang, title, desc, path, OG, "t-fin", sch, alt, og_type=og_type, tools_css=True) + CSS + B.header(lang, alt)
    cr = f'<a href="{home}">{U["home_name"]}</a>' + (f' › <a href="{U["tools_path"]}">{U["tools_name"]}</a>' if tool_bc else "")
    x = PROD[lang]
    h += f"""<main><section class="hero"><span class="blob a"></span><span class="blob b"></span><div class="wrap" style="grid-template-columns:1fr">
<div><div class="crumbs">{cr}</div><h1>{E(h1)}</h1><p class="lead">{lead}</p><div class="cta-row">{cta}{'' if producto else buy(lang, pag + '-hero', None, 'btn ghost')}</div>{T1.confianza(lang) if producto else ''}</div></div></section>
{f'<section><div class="wrap"><article class="art">{cuerpo_html}</article></div></section>' if cuerpo_html else ''}
{recurso}
<section><div class="wrap"><div class="center"><h2>{x['buy_h']}</h2><p>{x['buy_p']}</p></div>{producto_box(lang, pag + '-medio')}</div></section>
<section class="alt"><div class="wrap"><article class="art"><h2>{U['k_faq']}</h2><div class="faq">{B.faq_html(faq)}</div>{f'<p class="center" style="margin-top:20px">{buy(lang, pag + "-final")}</p>' if producto else ''}{relacionados(lang, path)}</article></div></section></main>"""
    h += B.footer(lang, T1.sticky(lang, buy(lang, pag + '-sticky', PRECIO, 'btn'), x['nombre']) if producto else '') + JS
    return B.write(path, h)


def construir(B):
    hechos = []
    for lang in ("es", "en"):
        es = lang == "es"
        calc_t = L(lang, "Arma tu lista de compras gratis", "Build your grocery list free")
        recurso_calc = f'<section class="tool-sec" id="calc"><div class="wrap"><h2 class="center">{calc_t}</h2>{tool_html(lang)}</div></section>'
        cta_calc = f'<a class="btn big" href="#calc">{calc_t} <span class="arr">↓</span></a>'
        dl_t = L(lang, "Descargar PDF gratis", "Download free PDF")
        cta_pdf = f'<a class="btn big" href="{PDF[lang]}" download data-dl="navidad-{lang}">{dl_t} <span class="arr">↓</span></a>'
        pdf_ld = {"@context": "https://schema.org", "@type": "DigitalDocument", "name": L(lang, "Planificador de cena de Navidad y Año Nuevo", "Christmas & New Year's Eve Dinner Planner"),
                  "inLanguage": lang, "url": B.SITE + PDF[lang], "encodingFormat": "application/pdf", "isAccessibleForFree": True,
                  "publisher": {"@type": "Organization", "name": B.MARCA, "url": B.SITE + "/"}}
        recurso_pdf = (f'<section class="alt" id="descarga"><div class="wrap center"><h2>{pdf_ld["name"]}</h2><p class="sub">'
                       f'{L(lang, "4 páginas A4: menú, lista de compras según invitados, cronograma y presupuesto · sin registro", "4 printable pages: menu, shopping list by guests, timeline and budget · no sign-up")}</p><p>{cta_pdf}</p></div></section>')
        # ---- herramienta
        t_desc = L(lang, "Herramienta gratis: elige las comidas de la semana y la cantidad de personas, y se arma la lista de compras por categoría con el costo estimado. Cópiala o mándala por WhatsApp.",
                   "Free tool: pick this week's meals and household size and get a grocery list by aisle with an estimated cost. Copy it or send it on WhatsApp.")
        app = {"@context": "https://schema.org", "@type": "WebApplication", "name": L(lang, "Lista de compras desde el menú", "Grocery List from Meal Plan"), "url": B.SITE + TOOL[lang],
               "applicationCategory": "LifestyleApplication", "operatingSystem": "Any", "inLanguage": lang, "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}
        tfaq = [(L(lang, "¿Se guardan mis datos?", "Is my data saved?"), L(lang, "No. Todo se calcula en tu navegador.", "No. Everything runs in your browser.")),
                (L(lang, "¿Puedo usar mis propias comidas y precios?", "Can I use my own meals and prices?"), L(lang, f'En la herramienta gratis no; en el <a href="{LAND[lang]}">Planificador de comidas 2027</a> sí, y guarda 4 semanas.', f'Not in the free tool; the <a href="{LAND[lang]}">Meal Planner 2027</a> spreadsheet lets you, and keeps 4 weeks.')),
                (L(lang, "¿Cómo se calculan las cantidades?", "How are amounts calculated?"), L(lang, "Cada comida tiene sus ingredientes por porción; se multiplican por las veces que la eliges y por la cantidad de personas, y se suman.", "Each meal has per-serving ingredients; they're multiplied by how often you pick it and by household size, then added up."))]
        hechos.append(_page(B, lang, dict(TOOL), TOOL[lang], L(lang, "Lista de compras desde el menú semanal (gratis, por categoría)", "Grocery List from Meal Plan: Free Generator by Aisle"), t_desc,
                            L(lang, "Lista de compras desde el menú semanal", "Grocery List from Meal Plan"),
                            L(lang, "Marca cuántas veces comes cada plato esta semana y para cuántos son: la lista del súper sale sola, por categoría y con el costo estimado.", "Set how many times you'll eat each meal this week and how many people: your grocery list builds itself, sorted by aisle with an estimated cost."),
                            "", "", recurso_calc.replace('<section class="tool-sec" id="calc">', '<section class="tool-sec" id="calc" style="padding-top:0">'), tfaq, [app], "tool-comidas", tool_bc=True))
        B.URLS.append((TOOL[lang], "0.9", dict(TOOL)))
        # ---- landing producto
        prod_ld = {"@context": "https://schema.org", "@type": "Product", "name": PROD[lang]["nombre"], "description": PROD[lang]["buy_p"], "image": B.SITE + "/img/" + OG,
                   "brand": {"@type": "Brand", "name": B.MARCA}, "offers": {"@type": "Offer", "price": PR.precio(SLUG), "priceCurrency": "USD", **PR.offer_extra(SLUG), "availability": "https://schema.org/InStock", "url": B.SITE + LAND[lang]}}
        lfaq = [(L(lang, "¿Funciona en Google Sheets?", "Does it work in Google Sheets?"), L(lang, "Sí: Excel, Google Sheets y LibreOffice, sin macros.", "Yes: Excel, Google Sheets and LibreOffice, no macros.")),
                (L(lang, "¿Sirve para dieta o para bajar de peso?", "Is it a diet plan?"), L(lang, "Es una herramienta de organización: tú eliges las comidas. Trae un seguimiento de peso, agua y hábitos, pero no es un plan nutricional.", "It's an organizing tool: you choose the meals. It includes a weight, water and habit tracker, but it isn't a nutrition plan.")),
] + T1.faq_compra(lang, PRECIO, "Planilla .xlsx + PDF imprimible, en español e inglés. Funciona en Excel 2010 o posterior, Google Sheets y LibreOffice, sin macros; la lista de compras se puede abrir en el celular.",
                                  "An .xlsx spreadsheet + a printable PDF, in English and Spanish. Works in Excel 2010 or later, Google Sheets and LibreOffice, no macros; you can open the grocery list on your phone.")
        cuerpo = L(lang, """<h2>Qué resuelve</h2><p>Planificar el menú es fácil; lo que cansa es pasar el menú a una lista de compras, sumar cantidades para toda la familia y adivinar cuánto vas a gastar. El planificador lo hace solo: eliges las comidas de cada día de una lista desplegable y la hoja <b>Lista de compras</b> suma los ingredientes de la semana, los ordena por categoría del súper y calcula el costo.</p>
<h2>Cómo se usa</h2><ol><li>Pon cuántos son en casa y tus precios (vienen precios de referencia).</li><li>Elige las comidas en el menú de la semana 1 a 4.</li><li>Elige la semana e imprime o pasa al celular la lista de compras.</li><li>Anota lo que gastaste y compara con el presupuesto.</li></ol>""",
                   """<h2>What it solves</h2><p>Planning a menu is easy; the tiring part is turning it into a grocery list, scaling amounts for the whole household and guessing what you'll spend. The planner does it for you: pick each day's meals from a dropdown and the <b>Grocery list</b> sheet adds up the week's ingredients, sorts them by aisle and works out the cost.</p>
<h2>How it works</h2><ol><li>Set your household size and your prices (reference prices included).</li><li>Pick meals for weeks 1 to 4.</li><li>Choose the week and print the grocery list or open it on your phone.</li><li>Log what you spent and compare with your budget.</li></ol>""")
        hechos.append(_page(B, lang, dict(LAND), LAND[lang], L(lang, "Planificador de comidas 2027: menú semanal y lista de compras", "Meal Planner 2027: Weekly Menu + Auto Grocery List (Excel)"),
                            L(lang, "Planificador de comidas 2027 en Excel y Google Sheets: menú de 4 semanas, lista de compras automática, presupuesto del súper y 40 comidas. " + PR.usd(SLUG) + ".",
                              "Meal Planner 2027 for Excel and Google Sheets: 4-week menu, automatic grocery list by aisle, grocery budget, habit tracker and 40 meals. Printable PDF included."),
                            L(lang, "Planificador de comidas 2027", "Meal Planner 2027"),
                            L(lang, "Menú semanal, lista de compras que se arma sola y presupuesto del súper, en una planilla para Excel y Google Sheets + PDF para la heladera.", "Weekly menu, a grocery list that builds itself and a grocery budget, in one spreadsheet for Excel and Google Sheets + a PDF for the fridge."),
                            buy(lang, "lp-comidas-top") + cta_calc.replace('btn big', 'btn ghost'), cuerpo + producto_box(lang, "lp-comidas-inicio"), recurso_calc, lfaq, [prod_ld], "lp-comidas", producto=True))
        B.URLS.append((LAND[lang], "0.9", dict(LAND)))
        # ---- freebie navidad
        ffaq = [(L(lang, "¿Es gratis?", "Is it free?"), L(lang, "Sí, sin registro, para uso personal.", "Yes, no sign-up, for personal use.")),
                (L(lang, "¿En qué tamaño se imprime?", "What paper size?"), L(lang, "A4; también sale bien en carta.", "A4; it prints fine on US Letter too.")),
                (L(lang, "¿Sirve para Año Nuevo?", "Does it work for New Year's Eve?"), L(lang, "Sí, es para Nochebuena y para la cena del 31.", "Yes, it covers Christmas Eve, Christmas Day and New Year's Eve."))]
        fcuerpo = L(lang, "<h2>Qué trae el PDF</h2><ol><li><b>Menú</b> de la cena: picada, principal, guarniciones, postre, dulces, bebidas y opciones para chicos o sin TACC.</li><li><b>Lista de compras</b> con cantidades para 6, 8, 10, 12 y 15 invitados.</li><li><b>Cronograma</b> desde 3 días antes hasta el brindis.</li><li><b>Presupuesto</b> por rubro y quién pone qué.</li></ol><h2>Cantidades según invitados</h2>",
                        "<h2>What's in the PDF</h2><ol><li><b>Menu</b> page: appetizers, main, sides, rolls, dessert, drinks and kids or dietary options.</li><li><b>Shopping list</b> with amounts for 6, 8, 10, 12 and 15 guests.</li><li><b>Timeline</b> from 4 days before to the midnight toast.</li><li><b>Budget</b> by category and who pays for what.</li></ol><h2>Amounts by number of guests</h2>") + cena_tabla(lang) + "<h2>" + L(lang, "Cronograma", "Timeline") + "</h2>" + crono_html(lang)
        hechos.append(_page(B, lang, dict(FREE), FREE[lang], L(lang, "Planificador de cena de Navidad y Año Nuevo: PDF gratis para imprimir", "Free Christmas Dinner Planner Printable (PDF): Menu, List & Timeline"),
                            L(lang, "Planificador gratis para la cena de Navidad y Año Nuevo: menú, lista de compras con cantidades para 6 a 15 invitados, cronograma y presupuesto. PDF para imprimir, sin registro.",
                              "Free Christmas and New Year's Eve dinner planner: menu, shopping list with amounts for 6 to 15 guests, timeline and budget. Printable PDF, no sign-up."),
                            L(lang, "Planificador de cena de Navidad y Año Nuevo (PDF gratis)", "Christmas Dinner Planner Printable (Free PDF)"),
                            L(lang, "Menú, lista de compras según invitados, cronograma del día y presupuesto en 4 páginas para imprimir. Gratis.", "Menu, shopping list by number of guests, day-of timeline and budget on 4 printable pages. Free."),
                            cta_pdf, fcuerpo, recurso_pdf, ffaq, [pdf_ld], "free-navidad"))
        B.URLS.append((FREE[lang], "0.9", dict(FREE)))
        # ---- long tail
        for p in P:
            x = p[lang]; alt = {l: lt_path(p, l) for l in ("es", "en")}
            art = {"@context": "https://schema.org", "@type": "Article", "headline": x["h1"], "description": x["desc"], "inLanguage": lang, "image": [B.SITE + "/img/" + OG],
                   "datePublished": FECHA, "dateModified": FECHA, "author": {"@type": "Organization", "name": B.MARCA},
                   "publisher": {"@type": "Organization", "name": B.MARCA, "logo": {"@type": "ImageObject", "url": B.SITE + "/favicon.svg"}}, "mainEntityOfPage": B.SITE + x["path"]}
            cu = x["cuerpo"].replace("TABLA", cena_tabla(lang)).replace("CRONO", crono_html(lang))
            free = p["rec"] == "free"
            hechos.append(_page(B, lang, alt, x["path"], x["title"], x["desc"], x["h1"], x["lead"], cta_pdf if free else cta_calc, cu,
                                recurso_pdf if free else recurso_calc, x["faq"], [art] + ([pdf_ld] if free else []), "t64-" + p["key"], og_type="article"))
            B.URLS.append((x["path"], "0.8", alt))
    return hechos
