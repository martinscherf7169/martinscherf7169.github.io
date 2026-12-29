"""T98 (T60, 29/12/2026): páginas NUEVAS, sin tocar páginas en medición hasta el 11/01/2027.
- 5 landings de los kits de dolor fuerte con checkout (precios y URLs desde productos/_checkouts.json; contenidos de productos/kits-dolor-fuerte/).
  Finanzas en pareja ya tiene landing (/como-dividir-gastos-en-pareja/) y couple-finances-2027 redirige al producto en español: se saltean.
- /semana-santa-2027-fechas/ y /feriados-puente-2027-argentina/ (Ley 27.399; puentes 2027 sin decreto publicado al 29/12/2026).
Solo se suman enlaces a las nuevas desde los hubs /dinero-y-vida/, /en/money-and-life/ y /guias/ (permitido) + sitemap."""
import html
import json
import os

E = html.escape
FECHA = "2026-12-29"
CK = os.path.normpath(os.path.join(os.path.dirname(__file__), "../../../productos/_checkouts.json"))


def _ck():
    return {d["slug"]: d for d in json.load(open(CK, encoding="utf-8"))}


Q = lambda q, a: (q, f"<p>{a}</p>")

KITS = [
    dict(slug="kit-despido-argentina", prod="kit-despido-argentina-2027", lang="es", hub=("Dinero y vida", "/dinero-y-vida/"),
         title="Kit Despido Argentina: telegramas, carta documento y planilla de liquidación final",
         desc="Kit para despido en Argentina: 5 modelos de telegrama laboral, 3 de carta documento, checklist de 30 días y planilla Excel de liquidación final (art. 245, preaviso, SAC, vacaciones).",
         h1="Kit Despido Argentina",
         lead="Te despidieron y no sabes por dónde empezar: qué responder, qué plazos corren y cuánto te tienen que pagar. Este kit reúne los modelos y la planilla para ordenar los próximos pasos sin perder tiempo.",
         problema="""<p>Después de un despido aparecen varias urgencias a la vez: revisar la liquidación final, intimar por escrito si falta algo, pedir el certificado de trabajo y no dejar vencer plazos. Los modelos sueltos de internet suelen estar desactualizados o mezclan situaciones distintas, y un telegrama mal redactado puede complicar un reclamo.</p>
<p>El kit te da textos listos para adaptar y una planilla que hace las cuentas con tus fechas y tu sueldo, para que llegues a la consulta con el abogado, el sindicato o la conciliación con todo ordenado.</p>""",
         incluye=[("5 modelos de telegrama laboral (Word editable)", "Intimación de pago de la liquidación, entrega de certificados (art. 80), aclaración de situación laboral, registración y rechazo de despido con causa."),
                  ("3 modelos de carta documento (Word editable)", "Para reclamos más extensos o cuando necesitas detallar conceptos y montos."),
                  ("Checklist de los primeros 30 días (PDF)", "Qué hacer y cuándo: documentos a juntar, plazos y a quién consultar."),
                  ("Planilla de liquidación final (Excel y Google Sheets)", "Completas las celdas amarillas y calcula indemnización por antigüedad (art. 245 LCT), preaviso, integración del mes de despido, SAC proporcional y vacaciones no gozadas.")],
         gratis=[("/calculadora-indemnizacion-despido-argentina-2027/", "Calculadora de indemnización por despido 2027"), ("/telegrama-de-despido-modelo/", "Modelo de telegrama de despido"),
                 ("/liquidacion-final-como-se-calcula/", "Cómo se calcula la liquidación final"), ("/plazos-para-reclamar-despido-argentina/", "Plazos para reclamar un despido")],
         aviso="Material informativo y general: no es asesoramiento legal ni reemplaza la consulta con un abogado laboralista, tu sindicato o el servicio de conciliación de tu jurisdicción. Verifica los textos vigentes de la Ley de Contrato de Trabajo antes de actuar.",
         faq=[Q("¿Sirve si me despidieron sin causa?", "Sí. La planilla calcula los rubros habituales del despido sin causa y los telegramas cubren la intimación de pago y la entrega de certificados. Si el despido fue con causa, incluye un modelo para rechazarla."),
              Q("¿Necesito Excel?", "No. La planilla funciona en Excel, Google Sheets y LibreOffice. Los modelos están en Word y se abren también en Google Docs."),
              Q("¿Reemplaza a un abogado?", "No. Te ayuda a ordenar la información y a no perder plazos, pero cada caso tiene particularidades (convenio, antigüedad, fallos). Consulta con un profesional antes de firmar o reclamar."),
              Q("¿Cómo recibo el kit?", "Después del pago recibes el enlace de descarga por correo y en la pantalla de confirmación. Es un archivo ZIP con los 4 materiales.")]),
    dict(slug="kit-separacion-con-hijos", prod="kit-separacion-con-hijos", lang="es", hub=("Dinero y vida", "/dinero-y-vida/"),
         title="Kit Separación con Hijos: plan de parentalidad y planilla de gastos y bienes",
         desc="Kit para separarse con hijos: plantilla editable de plan de parentalidad (calendario, fiestas, vacaciones, comunicación) y planilla de gastos de los hijos y división de bienes.",
         h1="Kit Separación con Hijos",
         lead="Separarse con hijos obliga a acordar muchas cosas a la vez: con quién están cada día, cómo se reparten las fiestas, quién paga qué y cómo se dividen los bienes. Este kit te da la estructura para ponerlo por escrito.",
         problema="""<p>Los desacuerdos más comunes después de una separación no son por lo grande sino por lo cotidiano: un cambio de fin de semana, un gasto escolar que nadie anotó, las vacaciones de invierno. Sin un plan escrito y un registro de gastos claro, cada conversación empieza de cero.</p>
<p>El kit te ayuda a armar un plan de parentalidad completo y a llevar las cuentas con un saldo que muestra quién le debe a quién, para llegar a la mediación o al abogado con una propuesta concreta.</p>""",
         incluye=[("Plan de parentalidad editable (Word)", "Calendario habitual, fiestas, vacaciones, comunicación, decisiones importantes y reglas de convivencia, con cláusulas para completar."),
                  ("Calendario anual automático (Excel y Google Sheets)", "Eliges el esquema (semanas alternas, 2-2-3, fines de semana alternos) y se arma el año completo."),
                  ("División de gastos de los hijos", "Registra cada gasto, el porcentaje de cada progenitor y muestra el saldo de quién debe a quién."),
                  ("División de bienes con compensación", "Lista de bienes y deudas comunes con el monto de compensación para que el reparto quede parejo.")],
         gratis=[("/plan-de-parentalidad-modelo/", "Modelo de plan de parentalidad"), ("/como-dividir-gastos-de-los-hijos/", "Cómo dividir los gastos de los hijos"),
                 ("/cuota-alimentaria-calculo-orientativo/", "Cuota alimentaria: cálculo orientativo")],
         aviso="Información general y orientativa: no es asesoramiento legal. Para homologar un acuerdo o fijar alimentos consulta con un abogado de familia o un servicio de patrocinio gratuito.",
         faq=[Q("¿Sirve para cualquier país?", "Sí. El plan y la planilla no dependen de una ley en particular; solo tienes que ajustar la terminología que use tu juzgado o mediación."),
              Q("¿Lo podemos completar entre los dos?", "Sí. Si suben la planilla a Google Sheets, ambos progenitores pueden ver y cargar gastos desde el celular."),
              Q("¿Tiene validez legal el plan?", "Es un borrador ordenado para presentar o negociar. Para que sea obligatorio debe homologarse según las reglas de tu país; consulta con un profesional."),
              Q("¿Cómo recibo el kit?", "Después del pago recibes el enlace de descarga por correo y en la pantalla de confirmación.")]),
    dict(slug="co-parenting-kit", prod="co-parenting-kit", lang="en", hub=("Money & life", "/en/money-and-life/"),
         title="Co-Parenting & Separation Kit: Parenting Plan Template + Expense Tracker",
         desc="Co-parenting kit: editable parenting plan template (schedule, holidays, communication, decisions) plus a spreadsheet with an automatic custody calendar, child expense tracker and asset split.",
         h1="Co-Parenting & Separation Kit",
         lead="Splitting up with kids means agreeing on a lot at once: the weekly schedule, holidays, who pays for what and how to divide what you own. This kit gives you the structure to put it all in writing.",
         problema="""<p>Most co-parenting fights aren't about the big decisions. They're about a swapped weekend, a school fee nobody logged, or whose turn it is for Thanksgiving. Without a written plan and a shared expense record, every conversation starts from scratch.</p>
<p>The kit helps you draft a complete parenting plan and keep a running balance of who owes whom, so you walk into mediation or your lawyer's office with a concrete proposal.</p>""",
         incluye=[("Editable co-parenting plan (Word)", "Regular schedule, holidays, vacations, communication rules, major decisions and house rules, with fill-in clauses."),
                  ("Automatic yearly custody calendar (Excel and Google Sheets)", "Pick a schedule (alternating weeks, 2-2-3, every other weekend) and the whole year fills in."),
                  ("Child expense tracker", "Log each expense and each parent's share; it shows the running balance of who owes whom."),
                  ("Asset division sheet", "List shared assets and debts and get the equalization amount for a fair split.")],
         gratis=[("/en/co-parenting-plan-template/", "Free co-parenting plan template"), ("/en/parenting-plan-holiday-schedule/", "Parenting plan holiday schedule"),
                 ("/en/how-to-split-child-expenses-after-divorce/", "How to split child expenses after divorce")],
         aviso="General information only, not legal advice. Custody and support rules vary by state and country; have any agreement reviewed by a family lawyer or legal aid office before you file it.",
         faq=[Q("Does it work in my state?", "Yes. The plan and spreadsheet aren't tied to one state's law; adjust the wording to what your court or mediator uses."),
              Q("Can both parents use the spreadsheet?", "Yes. Upload it to Google Sheets and share it so both of you can log expenses from your phones."),
              Q("Is the plan legally binding?", "It's an organized draft to negotiate or file. It becomes binding only once a court approves it; check with a family lawyer."),
              Q("How do I get the kit?", "Right after payment you get the download link by email and on the confirmation screen.")]),
    dict(slug="kit-negociar-deudas", prod="kit-negociar-deudas", lang="es", hub=("Dinero y vida", "/dinero-y-vida/"),
         title="Kit para negociar deudas: cartas modelo, guion de llamadas y plan de pagos",
         desc="Kit para negociar deudas: 6 cartas modelo editables (plan de pagos, quita, libre deuda), guion para llamadas, guía de historial crediticio y planilla bola de nieve vs. avalancha.",
         h1="Kit para negociar deudas",
         lead="Cuando las cuotas ya no entran en el sueldo, esperar empeora todo: suben los intereses y la deuda pasa a un estudio de cobranzas. Negociar por escrito y con un plan claro suele conseguir mejores condiciones.",
         problema="""<p>Llamar al banco sin saber qué pedir termina casi siempre en una refinanciación cara o en una promesa telefónica que después nadie recuerda. Lo que funciona es tener los números claros, proponer por escrito y exigir el acuerdo firmado.</p>
<p>El kit te da las cartas para cada etapa, un guion para las llamadas y una planilla que muestra en cuántos meses sales de deudas y cuánto pagas de intereses con cada método.</p>""",
         incluye=[("6 cartas modelo editables (Word)", "Pedido de detalle de la deuda, propuesta de plan de pagos, oferta de quita, acuerdo por escrito, pedido de libre deuda y reclamo por dato erróneo."),
                  ("Guion para llamadas (Word)", "Qué decir, qué preguntar y qué no aceptar por teléfono."),
                  ("Guía para mejorar tu historial crediticio (PDF)", "Pasos después de regularizar y cómo revisar tus informes."),
                  ("Planilla bola de nieve vs. avalancha (Excel y Google Sheets)", "Cargas tus deudas y ves meses hasta salir de deudas e intereses totales con cada método.")],
         gratis=[("/carta-para-negociar-deuda-de-tarjeta/", "Carta para negociar una deuda de tarjeta"), ("/plan-de-pagos-de-deudas/", "Cómo armar un plan de pagos de deudas"),
                 ("/herramientas/calculadora-salir-de-deudas/", "Calculadora para salir de deudas"), ("/como-salir-del-veraz/", "Cómo salir del Veraz")],
         aviso="Información general, no es asesoramiento legal ni financiero. Los resultados dependen de cada acreedor: nadie puede garantizar una quita.",
         faq=[Q("¿Garantiza que me hagan una quita?", "No. Ningún modelo puede garantizarlo: depende de cada acreedor y de tu situación. El kit te ayuda a pedir bien y a dejar constancia de todo."),
              Q("¿Sirve fuera de Argentina?", "Sí. Las cartas y la planilla son generales; la guía de historial menciona Veraz y la Central de Deudores del BCRA, y en otros países aplica el buró de crédito local."),
              Q("¿Necesito Excel?", "No. La planilla funciona en Excel, Google Sheets y LibreOffice."),
              Q("¿Cómo recibo el kit?", "Después del pago recibes el enlace de descarga por correo y en la pantalla de confirmación.")]),
    dict(slug="debt-negotiation-kit", prod="debt-negotiation-kit", lang="en", hub=("Money & life", "/en/money-and-life/"),
         title="Debt Settlement Letters & Payoff Plan: Debt Negotiation Kit",
         desc="Debt negotiation kit: 6 editable letters (debt validation, hardship plan, settlement offer, goodwill, dispute), a phone script, a credit rebuilding guide and a snowball vs. avalanche planner.",
         h1="Debt Negotiation Kit: Settlement Letters & Payoff Plan",
         lead="When the minimum payments stop fitting your budget, waiting only makes it worse: interest piles up and the account goes to collections. Negotiating in writing, with a clear plan, usually gets you better terms.",
         problema="""<p>Calling a creditor without knowing what to ask for often ends in an expensive hardship plan or a phone promise nobody remembers later. What works is knowing your numbers, making your offer in writing and getting the agreement signed before you pay.</p>
<p>The kit gives you a letter for each stage, a script for the calls and a planner that shows your debt-free date and total interest with each payoff method.</p>""",
         incluye=[("6 editable letters (Word)", "Debt validation, hardship payment plan, lump-sum settlement offer, settlement agreement in writing, goodwill letter and credit report dispute."),
                  ("Phone negotiation script (Word)", "What to say, what to ask and what not to agree to on the phone."),
                  ("Credit rebuilding guide (PDF)", "Steps after you settle and how to check your reports."),
                  ("Snowball vs. avalanche payoff planner (Excel and Google Sheets)", "Enter your debts and see months to debt-free and total interest with each method.")],
         gratis=[("/en/debt-settlement-letter-template/", "Free debt settlement letter template"), ("/en/how-to-negotiate-credit-card-debt/", "How to negotiate credit card debt"),
                 ("/en/pay-for-delete-letter/", "Pay for delete letter")],
         aviso="General information only, not legal, tax or credit-repair advice. Results depend on your creditors; nobody can guarantee a settlement.",
         faq=[Q("Will this guarantee a settlement?", "No. No letter can guarantee it; results depend on each creditor and your situation. The kit helps you ask the right way and keep a paper trail."),
              Q("Do I need Excel?", "No. The planner works in Excel, Google Sheets and LibreOffice."),
              Q("Is settled debt taxable?", "In the US, forgiven debt of $600 or more may be reported on a 1099-C. Check with a tax professional."),
              Q("How do I get the kit?", "Right after payment you get the download link by email and on the confirmation screen.")]),
]

TXT = {"es": dict(inc="Qué incluye", prob="El problema", gr="Herramientas gratis relacionadas", buy="Comprar el kit", precio="Precio de lanzamiento",
                  hasta="hasta el 15/01/2027", reg="Precio regular", gar="Garantía de 7 días: si el kit no te sirve, escríbenos dentro de los 7 días de la compra y te devolvemos el dinero.",
                  gar_t="Garantía de 7 días", pago="Pago seguro en Impultienda · descarga inmediata", aviso="Aviso", upd="Actualizado el 29 de diciembre de 2026", gr_p="Antes de comprar, puedes empezar con estos recursos gratis:"),
       "en": dict(inc="What's included", prob="The problem", gr="Related free tools", buy="Buy the kit", precio="Launch price",
                  hasta="until 01/15/2027", reg="Regular price", gar="7-day guarantee: if the kit isn't useful to you, email us within 7 days of purchase and we'll refund you.",
                  gar_t="7-day guarantee", pago="Secure checkout on Impultienda · instant download", aviso="Disclaimer", upd="Updated December 29, 2026", gr_p="Before you buy, you can start with these free resources:")}


def path_kit(k):
    return ("/" if k["lang"] == "es" else "/en/") + k["slug"] + "/"


def href(d, k, pos):
    u = d["checkout_url"]
    return u + ("&" if "?" in u else "?") + f"utm_source=sitio&utm_medium=organico&utm_campaign=landing-kit&utm_content={k['slug']}-{pos}"


def caja(d, k, pos):
    t = TXT[k["lang"]]
    p, r = float(d["precio"]), float(d["precio_regular"])
    return f"""<div class="t98-buy" style="margin:16px 0;padding:16px;border:2px solid rgba(0,0,0,.12);border-radius:12px;background:rgba(255,255,255,.75)">
<p style="margin:0 0 6px"><b>{t['precio']}:</b> <span style="font-size:1.5rem;font-weight:800">USD {p:g}</span> <s style="opacity:.65">USD {r:g}</s> <span style="font-size:.9rem">· {t['hasta']}</span></p>
<p style="margin:0 0 10px;font-size:.85rem;opacity:.8">{t['reg']}: USD {r:g}. {t['pago']}.</p>
<a class="btn big" href="{E(href(d, k, pos))}" rel="nofollow noopener" data-buy="t98-{k['slug']}">{t['buy']} · USD {p:g} <span class="arr">→</span></a>
<p style="margin:10px 0 0;font-size:.85rem">✔ {t['gar']}</p></div>"""


X = {'kit-despido-argentina': ('Te despidieron: qué responder, qué plazos corren y cuánto te tienen que pagar', ['Telegramas y cartas documento listos para completar y enviar', 'Planilla que calcula tu liquidación final con tu sueldo y tus fechas', 'Checklist de 30 días para no dejar vencer plazos'], [('1-modelos-telegrama-laboral', 'Modelos de telegrama laboral (Word)'), ('4-planilla-liquidacion-final', 'Planilla de liquidación final (Excel)'), ('3-checklist-primeros-30-dias', 'Checklist de los primeros 30 días (PDF)')]), 'kit-separacion-con-hijos': ('Te separas con hijos: organiza tiempos, gastos y bienes sin pelear cada detalle', ['Plan de parentalidad editable para acordar días, vacaciones y decisiones', 'Planilla de calendario, gastos compartidos y bienes', 'Todo ordenado para llevar a la mediación o al abogado'], [('1-plan-de-parentalidad', 'Plan de parentalidad (Word)'), ('2-planilla-calendario-gastos-y-bienes', 'Planilla de calendario, gastos y bienes (Excel)')]), 'co-parenting-kit': ('Separating with kids? Agree on schedules, expenses and assets without fighting over every detail', ['Editable co-parenting plan: schedules, holidays and decisions', 'Spreadsheet for the calendar, shared child expenses and assets', 'Everything organized to bring to mediation or your lawyer'], [('1-co-parenting-plan', 'Co-parenting plan (Word)'), ('2-calendar-expenses-and-assets-spreadsheet', 'Calendar, expenses & assets spreadsheet (Excel)')]), 'kit-negociar-deudas': ('No llegas a pagar tus deudas: negocia quitas y planes de pago con un método claro', ['Cartas modelo para pedir quita, plan de pagos o validación de la deuda', 'Guion para las llamadas con acreedores y cobradores', 'Planilla bola de nieve y avalancha para salir de deudas en orden'], [('1-cartas-modelo', 'Cartas modelo (Word)'), ('4-planilla-bola-de-nieve-y-avalancha', 'Planilla bola de nieve y avalancha (Excel)')]), 'debt-negotiation-kit': ("Can't keep up with your debts? Negotiate settlements and payment plans with a clear method", ['Letter templates to request a settlement, payment plan or debt validation', 'Phone script for calls with creditors and collectors', 'Snowball & avalanche payoff planner to get out of debt in order'], [('1-debt-letter-templates', 'Debt letter templates (Word)'), ('4-debt-payoff-planner-snowball-avalanche', 'Debt payoff planner (Excel)')])}


def prev(k):
    es = k['lang'] == 'es'
    _, _, ims = X[k['slug']]
    figs = ''.join(f'<figure style="margin:0"><img src="/img/kits/{f}.webp" alt="{E(c)}" loading="lazy" width="700" style="width:100%;height:320px;object-fit:cover;object-position:top;border:1px solid rgba(0,0,0,.15);border-radius:8px;background:#fff"><figcaption style="font-size:.85rem;margin-top:4px">{E(c)}</figcaption></figure>' for f, c in ims)
    t = 'Vista previa: así son los archivos' if es else 'Preview: what the files look like'
    n = 'Capturas reales de los archivos del kit (los datos son de ejemplo).' if es else 'Real screenshots of the kit files (sample data).'
    return f'<h2>{t}</h2><p style="font-size:.9rem">{n}</p><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin:12px 0">{figs}</div>'


def kit_page(B, k, d):
    lang, es, pth = k["lang"], k["lang"] == "es", path_kit(k)
    t, U, home = TXT[lang], B.I.UI[lang], ("/" if k["lang"] == "es" else "/en/")
    faq = k["faq"] + [Q(t["gar_t"] + ("?" if not es else ""), t["gar"]) if not es else Q("¿Tiene garantía?", t["gar"])]
    sch = [{"@context": "https://schema.org", "@type": "Product", "name": d["nombre"], "description": k["desc"], "image": B.SITE + "/img/og-presupuesto.jpg",
            "brand": {"@type": "Brand", "name": B.MARCA}, "url": B.SITE + pth,
            "offers": {"@type": "Offer", "price": f'{float(d["precio"]):.2f}', "priceCurrency": "USD", "priceValidUntil": d.get("lanzamiento_hasta", "2027-01-15"),
                       "availability": "https://schema.org/InStock", "url": B.SITE + pth}},
           B.faq_ld(faq), B.crumbs_ld([(B.MARCA, home), k["hub"], (k["h1"], pth)])]
    alt = {lang: pth}
    h = B.head(lang, k["title"], k["desc"], pth, "og-presupuesto.jpg", "t-fin", sch, alt, tools_css=True) + B.header(lang, alt)
    inc = "".join(f"<li><b>{E(a)}</b>: {E(b)}</li>" for a, b in k["incluye"])
    gr = "".join(f'<li><a href="{u}">{E(n)}</a></li>' for u, n in k["gratis"])
    av = f'<p class="dv-aviso" style="font-size:.85rem;padding:10px 12px;border-left:4px solid #b45309;background:rgba(180,83,9,.07);margin:14px 0"><b>{t["aviso"]}:</b> {E(k["aviso"])}</p>'
    h += f"""<main><section class="hero"><span class="blob a"></span><span class="blob b"></span><div class="wrap" style="grid-template-columns:1fr"><div>
<div class="crumbs"><a href="{home}">{U['home_name']}</a> › <a href="{k['hub'][1]}">{k['hub'][0]}</a></div><h1>{E(X[k['slug']][0])}</h1><p style="margin:4px 0 8px;font-weight:700">{E(k['h1'])}</p><ul style="margin:0 0 4px;padding-left:1.2em">{''.join(f'<li>{E(b)}</li>' for b in X[k['slug']][1])}</ul>
{caja(d, k, 'hero')}<p class="lead" style="font-size:1rem">{E(k['lead'])}</p><p style="margin-top:8px;font-size:.85rem;opacity:.8">{t['upd']}</p></div></div></section>
<section><div class="wrap"><article class="art"><h2>{t['prob']}</h2>{k['problema']}{prev(k)}<h2>{t['inc']}</h2><ul>{inc}</ul>{caja(d, k, 'medio')}
<h2>{t['gr']}</h2><p>{t['gr_p']}</p><ul>{gr}<li><a href="{k['hub'][1]}">{k['hub'][0]}</a></li></ul>{av}</article></div></section>
<section class="alt"><div class="wrap"><article class="art"><h2>{U['k_faq']}</h2><div class="faq">{B.faq_html(faq)}</div>{caja(d, k, 'final')}</article></div></section></main>"""
    h += B.footer(lang)
    B.URLS.append((pth, "0.9", alt))
    return B.write(pth, h)


# ------------------------------------------------------------------ feriados
FUENTE = '<a href="https://www.argentina.gob.ar/interior/feriados-nacionales" rel="noopener">argentina.gob.ar (Ministerio del Interior)</a>'
LEY = '<a href="https://servicios.infoleg.gob.ar/infolegInternet/anexos/285000-289999/287145/norma.htm" rel="noopener">Ley 27.399</a>'

SS = dict(path="/semana-santa-2027-fechas/",
          title="Semana Santa 2027: fechas (Jueves y Viernes Santo, Pascua) y feriados",
          desc="Semana Santa 2027 es del domingo 21 al domingo 28 de marzo. Jueves Santo 25/3, Viernes Santo 26/3 y Pascua 28/3. Feriados en Argentina y fin de semana largo de hasta 5 días.",
          h1="Semana Santa 2027: fechas y feriados",
          lead="En 2027 la Semana Santa cae a fines de marzo: empieza el Domingo de Ramos 21 de marzo y termina el Domingo de Pascua 28 de marzo. En Argentina se junta con el feriado del 24 de marzo.",
          faq=[Q("¿Cuándo es Semana Santa 2027?", "Del domingo 21 de marzo (Domingo de Ramos) al domingo 28 de marzo de 2027 (Domingo de Pascua)."),
               Q("¿Qué día cae Pascua 2027?", "El domingo 28 de marzo de 2027."),
               Q("¿Jueves Santo 2027 es feriado en Argentina?", "No: el jueves 25 de marzo es día no laborable. Cada empleador decide si se trabaja; en el sector público no se trabaja. El Viernes Santo 26 de marzo sí es feriado nacional."),
               Q("¿Cuántos días libres hay en Semana Santa 2027 en Argentina?", "El miércoles 24 (feriado), el jueves 25 (no laborable) y el viernes 26 (feriado) se unen con el fin de semana: hasta 5 días seguidos, del miércoles 24 al domingo 28 de marzo, para quien no trabaja el jueves."),
               Q("¿Por qué cambia la fecha de Semana Santa cada año?", "Pascua se celebra el primer domingo después de la primera luna llena que sigue al equinoccio de marzo (fecha fijada en el 21 de marzo). Por eso puede caer entre el 22 de marzo y el 25 de abril.")])

PU = dict(path="/feriados-puente-2027-argentina/",
          title="Feriados puente 2027 Argentina: días no laborables turísticos y fines de semana largos",
          desc="Feriados puente 2027 en Argentina: estado del decreto de días no laborables con fines turísticos, qué fechas podrían ser puente y los 8 fines de semana largos que ya fija la Ley 27.399.",
          h1="Feriados puente 2027 en Argentina",
          lead="Los “puentes” son días no laborables con fines turísticos que fija el Poder Ejecutivo. Al 29 de diciembre de 2026 todavía no se publicó el decreto para 2027: acá tienes qué dice la ley, qué fechas podrían elegirse y los fines de semana largos que ya están confirmados.",
          faq=[Q("¿Ya están los feriados puente 2027?", "No. Al 29 de diciembre de 2026 el Gobierno no había publicado en el Boletín Oficial el decreto con los días no laborables con fines turísticos de 2027. Actualizaremos esta página cuando salga."),
               Q("¿Cuántos feriados puente puede haber por año?", "Hasta tres, según el artículo 7 de la Ley 27.399, y deben caer lunes o viernes."),
               Q("¿Un día puente es feriado?", "No. Es día no laborable: en el sector público no se trabaja y en el privado decide cada empleador. Si se trabaja, se paga como un día normal."),
               Q("¿Qué fechas podrían ser puente en 2027?", "La candidata más lógica es el lunes 24 de mayo, porque el 25 de Mayo cae martes. Los demás feriados de 2027 ya forman fines de semana largos o caen miércoles, así que el resto dependerá del criterio del Gobierno. Ninguna fecha está confirmada."),
               Q("¿Cuántos fines de semana largos tiene 2027?", "Con los feriados que ya fija la ley, 8 fines de semana largos de 3 días o más, sin contar los puentes.")])

FINDES = [("Viernes 1/1 al domingo 3/1", "Año Nuevo", "3 días"), ("Sábado 6/2 al martes 9/2", "Carnaval", "4 días"),
          ("Miércoles 24/3 al domingo 28/3", "24 de marzo + Jueves Santo (no laborable) + Viernes Santo", "3 a 5 días"),
          ("Viernes 2/4 al domingo 4/4", "Malvinas", "3 días"), ("Sábado 19/6 al lunes 21/6", "Belgrano y Güemes (trasladado)", "3 días"),
          ("Viernes 9/7 al domingo 11/7", "Independencia", "3 días"), ("Sábado 14/8 al lunes 16/8", "San Martín (trasladado)", "3 días"),
          ("Sábado 9/10 al lunes 11/10", "Diversidad Cultural (trasladado)", "3 días")]


def tabla(filas, cab):
    th = "".join(f"<th>{c}</th>" for c in cab)
    return "<table><thead><tr>" + th + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in f) + "</tr>" for f in filas) + "</tbody></table>"


ENL = """<h2>Calendario 2027 para planificar</h2><p>Anota estas fechas en el <a href="/calendario-2027-feriados-argentina-pdf/">calendario 2027 con feriados de Argentina (PDF gratis)</a>,
mira la lista completa en <a href="/guias/feriados-2027-argentina/">feriados 2027 en Argentina</a> o descarga el <a href="/calendario-2027-para-imprimir-pdf/">calendario 2027 para imprimir</a>.
Si organizas el año con agenda, el <a href="/planner-2027/">Planner 2027</a> trae vista anual, mensual y semanal.</p>"""

CUERPO_SS = f"""<h2>Fechas de Semana Santa 2027</h2>{tabla([
    ("Domingo 21 de marzo", "Domingo de Ramos", "—"), ("Miércoles 24 de marzo", "(Argentina) Día de la Memoria por la Verdad y la Justicia", "Feriado inamovible"),
    ("Jueves 25 de marzo", "Jueves Santo", "Día no laborable en Argentina"), ("Viernes 26 de marzo", "Viernes Santo", "Feriado nacional en Argentina"),
    ("Sábado 27 de marzo", "Sábado Santo", "—"), ("Domingo 28 de marzo", "Domingo de Pascua", "—"), ("Lunes 29 de marzo", "Lunes de Pascua", "No es feriado en Argentina")],
    ("Fecha", "Día", "En Argentina"))}
<p>Fuente de feriados: {FUENTE} y {LEY}. Las fechas litúrgicas surgen del cálculo de Pascua 2027 (domingo 28 de marzo).</p>
<h2>Fin de semana largo de Semana Santa 2027 en Argentina</h2><p>En 2027 el 24 de marzo cae miércoles y es inamovible. Con el Jueves Santo no laborable y el Viernes Santo feriado, quien no trabaja el jueves tiene <b>5 días seguidos, del miércoles 24 al domingo 28 de marzo</b>. Si el jueves se trabaja, quedan el miércoles libre y un fin de semana largo de 3 días (viernes 26 a domingo 28).</p>
<h2>¿Jueves Santo es feriado o no laborable?</h2><p>La {LEY} lo define como <b>día no laborable</b>: en la administración pública no se trabaja y en el sector privado lo decide cada empleador. Si trabajas ese día, se paga como un día normal. El Viernes Santo, en cambio, es feriado nacional inamovible: si trabajas, corresponde el pago doble.</p>
<h2>Semana Santa 2027 en otros países</h2><p>Las fechas religiosas son las mismas en todo el mundo católico. En la mayoría de los países de América Latina y en España el Jueves y el Viernes Santo son festivos; revisa los calendarios por país: <a href="/calendario-2027-mexico-dias-festivos/">México</a>, <a href="/calendario-2027-espana-festivos/">España</a>, <a href="/calendario-2027-colombia-festivos/">Colombia</a>, <a href="/calendario-2027-chile-feriados/">Chile</a> y <a href="/calendario-2027-peru-feriados/">Perú</a>.</p>
<h2>Cómo se calcula la fecha de Pascua</h2><p>Pascua cae el primer domingo después de la primera luna llena posterior al 21 de marzo. En 2027 esa luna llena es el 22 de marzo, así que Pascua es el domingo 28. En 2026 fue el 5 de abril y en 2028 será el 16 de abril.</p>
{ENL}<p>Si buscas otros días libres del año, mira los <a href="/feriados-puente-2027-argentina/">feriados puente 2027</a>.</p>"""

CUERPO_PU = f"""<h2>Estado de los puentes 2027</h2><p>El artículo 7 de la {LEY} permite al Poder Ejecutivo fijar <b>hasta tres días no laborables con fines turísticos por año</b>, siempre en lunes o viernes. Al <b>29 de diciembre de 2026</b> no se publicó en el Boletín Oficial el decreto para 2027 (fuente oficial a consultar: {FUENTE}). Esta página se actualizará cuando se publique.</p>
<h2>Qué fechas podrían ser puente en 2027</h2><p>Un puente tiene sentido cuando un feriado cae martes o jueves y queda un día suelto entre el feriado y el fin de semana. En 2027 los feriados inamovibles caen así:</p>
{tabla([("Miércoles 24/3", "Memoria", "Ya forma fin de semana largo con Semana Santa"), ("Martes 25/5", "Revolución de Mayo", "<b>Lunes 24/5</b> sería el puente lógico"),
        ("Miércoles 8/12", "Inmaculada Concepción", "No hay día suelto lunes/viernes que una con el fin de semana"), ("Viernes 2/4 y 9/7", "Malvinas, Independencia", "Ya son fin de semana largo")],
       ("Feriado", "Motivo", "Posible puente"))}
<p><b>Importante:</b> son posibilidades calculadas con el calendario, no fechas confirmadas. El Gobierno puede elegir otras fechas o no fijar puentes.</p>
<h2>Fines de semana largos 2027 ya confirmados</h2><p>Con los feriados de la ley (sin puentes) hay 8 fines de semana largos:</p>{tabla(FINDES, ("Fechas", "Motivo", "Duración"))}
<p>El de Semana Santa puede llegar a 5 días: mira las <a href="/semana-santa-2027-fechas/">fechas de Semana Santa 2027</a>.</p>
<h2>Día no laborable vs. feriado</h2><p>En un <b>feriado</b>, si trabajas, cobras doble. En un <b>día no laborable</b> (puentes, Jueves Santo) el empleador decide si se trabaja y, si se trabaja, se paga simple. En la administración pública nacional no se trabaja.</p>
{ENL}"""


def feriado_page(B, x, cuerpo):
    pth, U = x["path"], B.I.UI["es"]
    sch = [{"@context": "https://schema.org", "@type": "Article", "headline": x["h1"], "description": x["desc"], "inLanguage": "es", "image": [B.SITE + "/img/og-presupuesto.jpg"],
            "datePublished": FECHA, "dateModified": FECHA, "author": {"@type": "Organization", "name": B.MARCA},
            "publisher": {"@type": "Organization", "name": B.MARCA, "logo": {"@type": "ImageObject", "url": B.SITE + "/favicon.svg"}}, "mainEntityOfPage": B.SITE + pth},
           B.faq_ld(x["faq"]), B.crumbs_ld([(B.MARCA, "/"), ("Guías", "/guias/"), (x["h1"], pth)])]
    alt = {"es": pth}
    h = B.head("es", x["title"], x["desc"], pth, "og-presupuesto.jpg", "", sch, alt, og_type="article", tools_css=True) + B.header("es", alt)
    h += f"""<main><section class="hero"><span class="blob a"></span><span class="blob b"></span><div class="wrap" style="grid-template-columns:1fr"><div>
<div class="crumbs"><a href="/">{U['home_name']}</a> › <a href="/guias/">Guías</a></div><h1>{E(x['h1'])}</h1><p class="lead">{E(x['lead'])}</p>
<div class="cta-row"><a class="btn big" href="/calendario-2027-feriados-argentina-pdf/">Calendario 2027 con feriados (PDF gratis) <span class="arr">→</span></a></div>
<p style="margin-top:12px;font-size:.85rem;opacity:.8">Actualizado el 29 de diciembre de 2026</p></div></div></section>
<section><div class="wrap"><article class="art">{cuerpo}<h2>{U['k_faq']}</h2><div class="faq">{B.faq_html(x['faq'])}</div></article></div></section></main>"""
    h += B.footer("es")
    B.URLS.append((pth, "0.8", alt))
    return B.write(pth, h)


def _hub_add(raiz, rel, marca, html_sec):
    f = os.path.join(raiz, rel, "index.html")
    if not os.path.exists(f):
        return
    s = open(f, encoding="utf-8").read()
    if marca not in s and "</main>" in s:
        open(f, "w", encoding="utf-8").write(s.replace("</main>", html_sec + "</main>", 1))


def construir(B):
    ck, hechos = _ck(), []
    for k in KITS:
        d = ck.get(k["prod"], {})
        if not (d.get("checkout_url") and d.get("precio") and d.get("precio_regular")):
            print("T98: sin checkout, salteo", k["slug"])
            continue
        k["ok"] = True
        hechos.append(kit_page(B, k, d))
    hechos.append(feriado_page(B, SS, CUERPO_SS))
    hechos.append(feriado_page(B, PU, CUERPO_PU))
    # enlaces desde los hubs Dinero y vida (los escribe dinero_vida.construir antes)
    for lang, rel, t in (("es", "dinero-y-vida", "Kits completos"), ("en", "en/money-and-life", "Complete kits")):
        li = "".join(f'<li><a href="{path_kit(k)}"><b>{E(k["h1"])}</b></a> — {E(k["desc"])}</li>' for k in KITS if k["lang"] == lang and k.get("ok"))
        _hub_add(B.RAIZ, rel, "data-t98", f'<section class="alt" data-t98><div class="wrap"><article class="art"><h2>{t}</h2><ul>{li}</ul></article></div></section>')
    return hechos


def aplicar(raiz):
    """Después de t96/t97: suma el enlace a las 2 páginas de feriados en el hub /guias/ (permitido: hubs)."""
    _hub_add(raiz, "guias", "data-t98", '<section class="alt" data-t98><div class="wrap"><article class="art"><h2>Feriados 2027</h2><ul>'
             f'<li><a href="{SS["path"]}">{SS["h1"]}</a></li><li><a href="{PU["path"]}">{PU["h1"]}</a></li></ul></article></div></section>')
