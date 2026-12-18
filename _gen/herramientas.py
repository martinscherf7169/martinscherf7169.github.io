"""Free in-browser tools (T20). Each entry of HERRAMIENTAS is one tool, in Spanish (neutral, tú) and English.

The builder wraps es/en fragments with header, footer, hreflang, schema and the product CTA:
  Spanish  /herramientas/<es.slug>/      English  /en/tools/<en.slug>/
tool_html goes inside <section class="tool-sec">; assets/herramientas.js + herramientas.css make it work.

Data rule: only official sources, all listed in `fuentes`, reviewed on REVISADO. Fee tables live here (as
data-* attributes in the HTML) and the math lives in assets/herramientas.js (tested by
scripts/test-herramientas.js).
Run `python3 _gen/herramientas.py` to check lengths, weekdays of the holiday data and banned voseo forms.
"""
import datetime as _dt
import html as _html
import json as _json
import re as _re

REVISADO = "2026-12-15"
REV = {"es": "Revisado el 15/12/2026", "en": "Reviewed Dec 15, 2026"}


def _e(s):
    return _html.escape(str(s), quote=True)


def _num(v):
    return ("%g" % v)


def _out_row(label, key, cls="row"):
    return f'<div class="{cls}"><span>{label}</span><span data-o="{key}"></span></div>'


def _note(lang, extra=""):
    return f'<p class="note">{extra} {REV[lang]}.</p>'


# =========================================================================== a) ETSY
# help.etsy.com/hc/en-us/articles/115015628847 (payment processing, % + flat, by bank location)
# help.etsy.com/hc/en-us/articles/1500011073202 (regulatory operating fee)
# code, Spanish name, English name, currency, processing %, processing flat, regulatory %
ETSY_PAISES = [
    ("US", "Estados Unidos", "United States", "USD", 3, 0.25, 0),
    ("CA", "Canadá (pedidos de Canadá o EE. UU.)", "Canada (domestic or US orders)", "CAD", 3, 0.25, 0.50),
    ("CAi", "Canadá (pedidos internacionales)", "Canada (international orders)", "CAD", 4, 0.25, 0.50),
    ("GB", "Reino Unido", "United Kingdom", "GBP", 4, 0.20, 0.48),
    ("AU", "Australia (pedidos nacionales)", "Australia (domestic orders)", "AUD", 3, 0.25, 0),
    ("AUi", "Australia (pedidos internacionales)", "Australia (international orders)", "AUD", 4, 0.25, 0),
    ("NZ", "Nueva Zelanda (pedidos nacionales)", "New Zealand (domestic orders)", "NZD", 3, 0.30, 0),
    ("NZi", "Nueva Zelanda (pedidos internacionales)", "New Zealand (international orders)", "NZD", 4, 0.30, 0),
    ("DE", "Alemania", "Germany", "EUR", 4, 0.30, 0),
    ("AT", "Austria", "Austria", "EUR", 4, 0.30, 0),
    ("BE", "Bélgica", "Belgium", "EUR", 4, 0.30, 0),
    ("ES", "España", "Spain", "EUR", 4, 0.30, 0.88),
    ("FR", "Francia", "France", "EUR", 4, 0.30, 1.14),
    ("HU", "Hungría", "Hungary", "EUR", 4, 0.30, 1.97),
    ("IE", "Irlanda", "Ireland", "EUR", 4, 0.30, 0),
    ("IT", "Italia", "Italy", "EUR", 4, 0.30, 0.80),
    ("NL", "Países Bajos", "Netherlands", "EUR", 4, 0.30, 0),
    ("PT", "Portugal", "Portugal", "EUR", 4, 0.30, 0),
    ("IN", "India", "India", "INR", 5, 25, 0.05),
    ("MX", "México", "Mexico", "MXN", 4.5, 8, 0),
]
ETSY_FUENTES = {
    "es": [("Etsy Help: What are the Fees and Taxes for Selling on Etsy?", "https://help.etsy.com/hc/en-us/articles/115014483627"),
           ("Etsy Help: What are Payment Processing Fees for Selling on Etsy?", "https://help.etsy.com/hc/en-us/articles/115015628847"),
           ("Etsy Help: What is a Regulatory Operating Fee?", "https://help.etsy.com/hc/en-us/articles/1500011073202"),
           ("Etsy Help: How VAT Is Collected on Seller Fees", "https://help.etsy.com/hc/en-us/articles/360040584433")],
}
ETSY_FUENTES["en"] = ETSY_FUENTES["es"]


def _etsy_tool(lang):
    es = lang == "es"
    L = (lambda a, b: a if es else b)
    opts = "".join(
        f'<option value="{c}" data-cur="{cur}" data-pct="{_num(p)}" data-flat="{_num(f)}" data-reg="{_num(r)}"'
        f'{" selected" if c == "US" else ""}>{_e(ne if es else nen)}</option>'
        for c, ne, nen, cur, p, f, r in ETSY_PAISES)
    cur = '<span data-cur>USD</span>'
    return f"""<div class="tool" data-tool="etsy">
<form autocomplete="off">
<label>{L("País de tu cuenta bancaria", "Your bank account country")}<select name="country">{opts}</select>
<small>{L("Define la tarifa de procesamiento de pagos y la tarifa regulatoria.", "Sets the payment processing and regulatory operating fees.")}</small></label>
<div class="g2">
<label>{L("Precio del artículo", "Item price")} ({cur})<input name="price" type="number" inputmode="decimal" min="0" step="any" value="24"></label>
<label>{L("Cantidad", "Quantity")}<input name="qty" type="number" inputmode="numeric" min="1" step="1" value="1"></label>
<label>{L("Envío que cobras", "Shipping you charge")} ({cur})<input name="ship" type="number" inputmode="decimal" min="0" step="any" value="5.95"></label>
<label>{L("Envoltorio de regalo que cobras", "Gift wrap you charge")} ({cur})<input name="gift" type="number" inputmode="decimal" min="0" step="any" value="0"></label>
<label>{L("Descuento o cupón (%)", "Discount or coupon (%)")}<input name="disc" type="number" inputmode="decimal" min="0" max="100" step="any" value="0"></label>
<label>{L("Tarifa de publicación", "Listing fee")} ({cur})<input name="listing" type="number" inputmode="decimal" min="0" step="any" value="0.20">
<small>{L("USD 0,20 por artículo vendido; si tu moneda no es USD, escríbela convertida.", "USD 0.20 per item sold; if your currency is not USD, type it converted.")}</small></label>
<label>{L("Costo del producto y empaque", "Product and packaging cost")} ({cur})<input name="cost" type="number" inputmode="decimal" min="0" step="any" value="7"></label>
<label>{L("Etiqueta de envío que pagas", "Shipping label you pay")} ({cur})<input name="label" type="number" inputmode="decimal" min="0" step="any" value="5.10"></label>
</div>
<label class="chk"><input type="checkbox" name="offsite"> {L("La venta llegó por Offsite Ads (anuncios externos)", "The sale came from an Offsite Ad")}</label>
<label data-if-offsite hidden>{L("Tarifa de Offsite Ads", "Offsite Ads fee")}<select name="orate"><option value="15">{L("15 % (menos de USD 10.000 de ventas en 12 meses)", "15% (under $10,000 in sales in the last 365 days)")}</option><option value="12">{L("12 % (USD 10.000 o más en 12 meses)", "12% ($10,000 or more in the last 365 days)")}</option></select></label>
<div class="g3">
<label>{L("IVA sobre tarifas (%)", "VAT on fees (%)")}<input name="vat" type="number" inputmode="decimal" min="0" step="any" value="0"><small>{L("Si Etsy te cobra IVA", "If Etsy charges you VAT")}</small></label>
<label>{L("Impuesto de venta (%)", "Sales tax (%)")}<input name="tax" type="number" inputmode="decimal" min="0" step="any" value="0"><small>{L("Solo suma al procesamiento", "Only adds to processing")}</small></label>
<label>{L("Margen objetivo (%)", "Target margin (%)")}<input name="goal" type="number" inputmode="decimal" min="0" max="95" step="any" value="30"></label>
</div>
</form>
<div class="out" aria-live="polite">
<div>{L("Tu ganancia neta por pedido", "Your net profit per order")}</div>
<div class="res" data-o="net"></div><div class="sub" data-o="margin"></div>
<div class="bar"></div>
<div class="legend"><span><b class="c1"></b>{L("Tarifas de Etsy", "Etsy fees")}</span><span><b class="c3"></b>{L("Tus costos", "Your costs")}</span><span><b class="c4"></b>{L("Ganancia", "Profit")}</span></div>
{_out_row(L("Total del pedido", "Order total"), "total", "row hl")}
{_out_row(L("− Tarifa de publicación", "− Listing fee"), "listing")}
{_out_row(L("− Tarifa de transacción (6,5 %)", "− Transaction fee (6.5%)"), "transaction")}
{_out_row(L("− Procesamiento de pagos", "− Payment processing"), "processing")}
{_out_row(L("− Tarifa regulatoria", "− Regulatory operating fee"), "regulatory")}
{_out_row(L("− Offsite Ads", "− Offsite Ads"), "offsite")}
{_out_row(L("− IVA sobre tarifas", "− VAT on fees"), "vat")}
<div class="row tot"><span>{L("Tarifas de Etsy", "Total Etsy fees")}</span><span><span data-o="fees"></span> · <span data-o="feeshare"></span></span></div>
{_out_row(L("− Tus costos y etiqueta", "− Your costs and label"), "costs")}
{_out_row(L("Precio para no perder", "Break-even item price"), "breakeven", "row hl")}
{_out_row(L("Precio para tu margen objetivo", "Price for your target margin"), "target", "row hl")}
{_note(lang, L("Tarifas de la ayuda oficial de Etsy (help.etsy.com). El tope de Offsite Ads es de USD 100 por pedido. No incluye Etsy Ads, conversión de moneda (2,5 %) ni tarifas de depósito.", "Fees from Etsy's official Help Center (help.etsy.com). Offsite Ads are capped at $100 per order. Etsy Ads, currency conversion (2.5%) and deposit fees are not included."))}
</div></div>"""


def _etsy_rates_table(lang):
    es = lang == "es"
    rows = "".join(
        f"<tr><td>{_e(ne if es else nen)}</td><td class='n'>{_fmt_pct(p, es)} + {_fmt_flat(f, cur, es)}</td>"
        f"<td class='n'>{_fmt_pct(r, es) if r else '–'}</td></tr>"
        for c, ne, nen, cur, p, f, r in ETSY_PAISES)
    h = ("País", "Procesamiento de pagos", "Tarifa regulatoria") if es else ("Country", "Payment processing", "Regulatory operating fee")
    return (f'<div class="tblw"><table><thead><tr><th>{h[0]}</th><th>{h[1]}</th><th>{h[2]}</th></tr></thead>'
            f"<tbody>{rows}</tbody></table></div>")


def _fmt_pct(v, es):
    s = ("%g" % v)
    return (s.replace(".", ",") + " %") if es else s + "%"


def _fmt_flat(v, cur, es):
    s = ("%.2f" % v) if v < 1 else ("%g" % v)
    return f"{s.replace('.', ',') if es else s} {cur}"


def _etsy(lang):
    es = lang == "es"
    if es:
        cuerpo = f"""<h2>Cómo cobra Etsy en cada venta</h2>
<p>Etsy no se queda con un solo porcentaje: suma varias tarifas y casi todas se calculan sobre el <b>total del pedido</b> (precio del artículo + envío + envoltorio de regalo), no solo sobre el precio. Estas son las que usa la calculadora, tomadas de la ayuda oficial de Etsy:</p>
<ul>
<li><b>Tarifa de publicación:</b> USD 0,20 por publicación. Cuando vendes, la publicación se renueva y se cobra de nuevo USD 0,20 por cada unidad vendida.</li>
<li><b>Tarifa de transacción:</b> 6,5 % del total del pedido, incluido el envío y el envoltorio de regalo que cobras.</li>
<li><b>Procesamiento de pagos:</b> un porcentaje más un monto fijo por pedido, según el país de tu cuenta bancaria (tabla de abajo). Se calcula sobre el total, con el impuesto de venta si corresponde.</li>
<li><b>Tarifa regulatoria:</b> solo en algunos países (Reino Unido, Francia, Italia, España, Hungría, Canadá, India y otros).</li>
<li><b>Offsite Ads:</b> si la venta llega por un anuncio de Etsy en otros sitios, pagas 15 % del total (12 % si vendiste USD 10.000 o más en los últimos 365 días), con un tope de USD 100 por pedido.</li>
</ul>
<h3>Tarifas de procesamiento por país</h3>
{_etsy_rates_table("es")}
<h2>Ejemplo: un artículo de USD 24 con envío de USD 5,95</h2>
<p>Con una cuenta bancaria en Estados Unidos, el total del pedido es USD 29,95. Etsy cobra USD 0,20 de publicación, USD 1,95 de transacción (6,5 %) y USD 1,15 de procesamiento (3 % + USD 0,25): <b>USD 3,30 en total, un 11 % del pedido</b>. Si la venta vino de Offsite Ads, se suman USD 4,49 (15 %) y las tarifas llegan a USD 7,79, más del 26 %.</p>
<h2>Cómo usar el precio para no perder</h2>
<p>La calculadora despeja el precio del artículo que cubre todas las tarifas y tus costos (precio para no perder) y el que te deja el margen que elijas sobre el total del pedido. Si vendes con Offsite Ads con frecuencia, marca la casilla para ver el peor caso. El cálculo no aplica el tope de USD 100 en ese despeje, así que en pedidos muy caros el precio sugerido queda un poco alto.</p>
<p>Los montos fijos (USD 0,20 de publicación y el tope de USD 100) están publicados en dólares. Si tu tienda vende en otra moneda, escribe la tarifa de publicación convertida al tipo de cambio del día.</p>"""
        faq = [
            ("¿Cuánto cobra Etsy por vender?", "<p>En una venta normal en Estados Unidos: USD 0,20 de publicación, 6,5 % de transacción y 3 % + USD 0,25 de procesamiento, sobre el total del pedido con envío. En la práctica suele quedar entre 10 % y 12 % del pedido. Con Offsite Ads se suma 15 % (o 12 %).</p>"),
            ("¿Etsy cobra comisión sobre el envío?", "<p>Sí. La tarifa de transacción de 6,5 % y el procesamiento de pagos se calculan sobre el total del pedido, que incluye el envío y el envoltorio de regalo que cobras al comprador.</p>"),
            ("¿Qué es la tarifa regulatoria de Etsy?", "<p>Es un porcentaje extra para vendedores de algunos países: 0,48 % en Reino Unido, 0,50 % en Canadá, 0,88 % en España, 0,80 % en Italia, 1,14 % en Francia y 1,97 % en Hungría, entre otros. Se cobra sobre el artículo, el envío y el envoltorio.</p>"),
            ("¿Puedo evitar la tarifa de Offsite Ads?", "<p>Si vendiste menos de USD 10.000 en los últimos 365 días puedes desactivar Offsite Ads desde tu tienda. Si superaste esa cifra, la participación es obligatoria y pagas 12 % en las ventas que lleguen por esos anuncios.</p>"),
            ("¿La calculadora incluye impuestos sobre mis ganancias?", "<p>No. Muestra las tarifas de Etsy y tus costos. El impuesto sobre la renta depende de tu país; consúltalo con tu contador.</p>"),
        ]
        return dict(slug="calculadora-comisiones-etsy", kw="calculadora comisiones etsy",
                    title="Calculadora de comisiones de Etsy: tarifas y ganancia",
                    desc="Calcula gratis las comisiones de Etsy: publicación, 6,5 % de transacción, procesamiento por país, Offsite Ads y tarifa regulatoria. Ve tu ganancia real.",
                    h1="Calculadora de comisiones de Etsy",
                    lead="Escribe el precio, el envío y tus costos: ves cada tarifa de Etsy, tu ganancia neta y el precio mínimo para no perder. Funciona en tu navegador, sin registrarte.",
                    tool_html=_etsy_tool("es"), cuerpo_html=cuerpo, faq=faq, fuentes=ETSY_FUENTES["es"], revisado=REVISADO)
    cuerpo = f"""<h2>How Etsy charges you on every sale</h2>
<p>Etsy doesn't take a single percentage. It adds several fees, and almost all of them are charged on the <b>order total</b> (item price + shipping + gift wrap), not just the item price. These are the fees this calculator uses, taken from Etsy's Help Center:</p>
<ul>
<li><b>Listing fee:</b> $0.20 per listing. When an item sells, the listing auto-renews and you pay $0.20 again for each unit sold.</li>
<li><b>Transaction fee:</b> 6.5% of the order total, including the shipping and gift wrap you charge.</li>
<li><b>Payment processing:</b> a percentage plus a flat fee per order, set by the country of your bank account (table below). It's charged on the order total, plus sales tax where it applies.</li>
<li><b>Regulatory operating fee:</b> only in some countries (UK, France, Italy, Spain, Hungary, Canada, India and a few others).</li>
<li><b>Offsite Ads:</b> if the sale came from an Etsy ad on another site, you pay 15% of the order total (12% if you made $10,000 or more in the last 365 days), capped at $100 per order.</li>
</ul>
<h3>Payment processing fees by country</h3>
{_etsy_rates_table("en")}
<h2>Example: a $24 item with $5.95 shipping</h2>
<p>With a US bank account, the order total is $29.95. Etsy charges $0.20 to list, $1.95 in transaction fees (6.5%) and $1.15 for payment processing (3% + $0.25): <b>$3.30 in total, about 11% of the order</b>. If the sale came from Offsite Ads, add $4.49 (15%) and fees reach $7.79, over 26%.</p>
<h2>Using the break-even and target prices</h2>
<p>The calculator solves for the item price that covers every fee and your costs (break-even), and for the price that leaves your target margin on the order total. If many of your sales come from Offsite Ads, tick the box to see the worst case. That price math ignores the $100 Offsite Ads cap, so on very expensive orders the suggested price runs slightly high.</p>
<p>The flat amounts ($0.20 listing fee and the $100 cap) are published in US dollars. If your shop sells in another currency, type the listing fee converted at today's rate.</p>"""
    faq = [
        ("How much does Etsy take per sale?", "<p>For a typical US sale: $0.20 to list, a 6.5% transaction fee and 3% + $0.25 payment processing, all on the order total including shipping. In practice that's usually 10% to 12% of the order. Offsite Ads add 15% (or 12%).</p>"),
        ("Does Etsy charge fees on shipping?", "<p>Yes. The 6.5% transaction fee and payment processing are both charged on the order total, which includes the shipping and gift wrap you charge the buyer.</p>"),
        ("What is Etsy's regulatory operating fee?", "<p>An extra percentage for sellers in some countries: 0.48% in the UK, 0.50% in Canada, 0.88% in Spain, 0.80% in Italy, 1.14% in France and 1.97% in Hungary, among others. It's charged on the item price, shipping and gift wrap.</p>"),
        ("Can I opt out of Offsite Ads?", "<p>If you made less than $10,000 in the last 365 days, you can turn Offsite Ads off in your shop settings. Above that, participation is required and you pay 12% on sales that come from those ads.</p>"),
        ("Does this include income tax?", "<p>No. It shows Etsy's fees and your costs. Income tax depends on where you live, so check with your accountant.</p>"),
    ]
    return dict(slug="etsy-fee-calculator", kw="etsy fee calculator",
                title="Etsy Fee Calculator: Fees, Profit & Break-Even Price",
                desc="Free Etsy fee calculator: listing fee, 6.5% transaction fee, payment processing by country, Offsite Ads and regulatory fees. See your real profit per sale.",
                h1="Etsy Fee Calculator",
                lead="Type your price, shipping and costs to see every Etsy fee, your net profit and your break-even price. It runs in your browser, no sign-up.",
                tool_html=_etsy_tool("en"), cuerpo_html=cuerpo, faq=faq, fuentes=ETSY_FUENTES["en"], revisado=REVISADO)


# =========================================================================== b) MERCADO LIBRE
ML_FUENTES = {
    "es": [("Mercado Libre México: ¿Cuánto pago por vender un producto? (ayuda/870)", "https://www.mercadolibre.com.mx/ayuda/870"),
           ("Mercado Libre México: Costos de envío con reputación verde (ayuda/40538)", "https://www.mercadolibre.com.mx/ayuda/40538"),
           ("Mercado Libre México: Envíos gratis (ayuda/3287)", "https://www.mercadolibre.com.mx/ayuda/costos-envios-gratis_3287"),
           ("Mercado Pago México: Retenciones de ISR e IVA en ventas en línea", "https://www.mercadopago.com.mx/blog/rfc-actualizado-ventas-en-linea"),
           ("Mercado Libre Argentina: Costos por vender un producto y opciones de cuotas (ayuda/870)", "https://www.mercadolibre.com.ar/ayuda/870"),
           ("Mercado Libre Argentina: Costos de envío con reputación verde (ayuda/40538)", "https://www.mercadolibre.com.ar/ayuda/40538")],
}
ML_FUENTES["en"] = ML_FUENTES["es"]


def _ml_tool(lang):
    es = lang == "es"
    L = (lambda a, b: a if es else b)
    cuotas = [(0, L("Sin cuotas", "No installments")), (5, L("Cuotas con interés bajo (3 a 12)", "Low-interest installments (3 to 12)")),
              (8.5, L("3 cuotas sin interés", "3 interest-free installments")), (12.9, L("6 cuotas sin interés", "6 interest-free installments")),
              (17.3, L("9 cuotas sin interés", "9 interest-free installments")), (20.8, L("12 cuotas sin interés", "12 interest-free installments"))]
    copts = "".join(f'<option value="{_num(v)}">{_e(n)} (+{_fmt_pct(v, es)})</option>' for v, n in cuotas)
    m = lambda cur: f' ({cur})'
    return f"""<div class="tool" data-tool="ml">
<form autocomplete="off">
<label>{L("País", "Country")}<select name="country">
<option value="MX" selected>{L("México", "Mexico")}</option>
<option value="AR" data-max="17.75" data-range="{L("Entre 11,62 % y 17,75 % según la categoría y la provincia.", "Between 11.62% and 17.75%, depending on category and province.")}">Argentina</option>
</select><small>{L("Solo países con tarifas oficiales verificadas.", "Only countries with verified official fees.")}</small></label>
<fieldset data-only="MX">
<label>{L("Tipo de publicación", "Listing type")}<select name="tipo">
<option value="clasica" data-max="17" data-range="{L("Clásica: entre 3 % y 17 % según la categoría.", "Clásica: between 3% and 17%, depending on category.")}">{L("Clásica", "Clásica (classic)")}</option>
<option value="premium" data-max="21.5" data-range="{L("Premium: entre 7.5 % y 21.5 % según la categoría (incluye meses sin intereses).", "Premium: between 7.5% and 21.5%, depending on category (includes interest-free months).")}">Premium</option>
</select></label>
</fieldset>
<label>{L("Comisión de tu categoría (%)", "Your category's commission (%)")}<input name="com" type="number" inputmode="decimal" min="0" max="100" step="any" value="17">
<small data-o="range"></small><small>{L("Por defecto usamos el máximo. Busca el % exacto de tu categoría en tu cuenta.", "We default to the maximum. Look up your category's exact % in your account.")}</small></label>
<div class="g2">
<label>{L("Precio de venta", "Selling price")}<input name="price" type="number" inputmode="decimal" min="0" step="any" value="499"></label>
<label>{L("Costo del producto", "Product cost")}<input name="cost" type="number" inputmode="decimal" min="0" step="any" value="200"></label>
</div>
<fieldset data-only="AR" hidden>
<label>{L("Cuotas que ofreces", "Installments you offer")}<select name="cuo">{copts}</select></label>
<label>{L("Logística", "Shipping method")}<select name="log">
<option value="flex">{L("Flex, acordar con el comprador o retiro", "Flex, arrange with buyer or pickup")}</option>
<option value="me">{L("Mercado Envíos (Full, colecta, correo)", "Mercado Envíos (Full, colecta, carrier)")}</option>
</select></label>
<label>{L("Costo por unidad vendida", "Per-unit fee")}<input name="unit" type="number" inputmode="decimal" min="0" step="any" value="0">
<small>{L("Con Flex, acordar o retiro se completa solo según el precio. Con Mercado Envíos depende del peso: escríbelo.", "With Flex, arrange or pickup it fills in from the price. With Mercado Envíos it depends on weight: type it.")}</small></label>
</fieldset>
<label>{L("Costo de envío que pagas", "Shipping cost you pay")}<input name="ship" type="number" inputmode="decimal" min="0" step="any" value="66">
<small data-only="MX">{L("Tabla oficial según peso, precio y reputación. Ejemplo: hasta 0.3 kg, $499 a $998.99, reputación verde = $66.", "Official table by weight, price and reputation. Example: up to 0.3 kg, $499 to $998.99, green reputation = $66.")}</small>
<small data-only="AR" hidden>{L("Ejemplo oficial: hasta 0,3 kg, reputación verde: $6.190 (de $33.000 a $49.999) o $6.790 (más de $50.000).", "Official example: up to 0.3 kg, green reputation: $6,190 ($33,000 to $49,999) or $6,790 (over $50,000).")}</small></label>
<p class="warn" data-warn="MX" hidden>{L("En México el costo de envío de Mercado Envíos aplica a todas las ventas, aun si el comprador paga el envío. Escribe tu costo.", "In Mexico the Mercado Envíos shipping cost applies to every sale, even when the buyer pays for shipping. Type your cost.")}</p>
<p class="warn" data-warn="AR" hidden>{L("Desde $33.000 el envío gratis es obligatorio y lo pagas tú. Escribe tu costo de envío.", "From $33,000 free shipping is mandatory and you pay it. Type your shipping cost.")}</p>
<fieldset data-only="MX">
<label>{L("Retenciones de ISR e IVA", "ISR and VAT withholding")}<select name="ret">
<option value="rfc" selected>{L("Con RFC: 2.5 % ISR + 8 % IVA", "With RFC: 2.5% ISR + 8% VAT")}</option>
<option value="norfc">{L("Sin RFC: 20 % ISR + 16 % IVA", "Without RFC: 20% ISR + 16% VAT")}</option>
<option value="none">{L("No aplica", "Not applicable")}</option>
</select><small>{L("Se calculan sobre el precio sin IVA (16 %).", "Calculated on the price before VAT (16%).")}</small></label>
</fieldset>
<div class="g3">
<label>{L("Publicidad (%)", "Ads (%)")}<input name="ads" type="number" inputmode="decimal" min="0" step="any" value="0"></label>
<label>{L("Otros impuestos (%)", "Other taxes (%)")}<input name="other" type="number" inputmode="decimal" min="0" step="any" value="0"><small data-only="AR" hidden>{L("Ej.: Ingresos Brutos", "E.g. Ingresos Brutos")}</small></label>
<label>{L("Empaque", "Packaging")}<input name="pack" type="number" inputmode="decimal" min="0" step="any" value="0"></label>
</div>
</form>
<div class="out" aria-live="polite">
<div>{L("Tu ganancia neta por venta", "Your net profit per sale")}</div>
<div class="res" data-o="net"></div><div class="sub" data-o="margin"></div>
<div class="bar"></div>
<div class="legend"><span><b class="c1"></b>{L("Cargos de Mercado Libre", "Mercado Libre fees")}</span><span><b class="c2"></b>{L("Impuestos, publicidad, empaque", "Taxes, ads, packaging")}</span><span><b class="c3"></b>{L("Costo", "Cost")}</span><span><b class="c4"></b>{L("Ganancia", "Profit")}</span></div>
{_out_row(L("− Comisión (cargo por venta)", "− Commission (selling fee)"), "commission")}
<div class="row" data-only="AR" hidden><span>{L("− Costo por ofrecer cuotas", "− Installments fee")}</span><span data-o="installments"></span></div>
<div class="row" data-only="AR" hidden><span>{L("− Costo por unidad vendida", "− Per-unit fee")}</span><span data-o="unit"></span></div>
{_out_row(L("− Envío a tu cargo", "− Shipping you pay"), "ship")}
<div class="row" data-only="MX"><span>{L("− Retenciones de ISR e IVA", "− ISR and VAT withholding")}</span><span data-o="ret"></span></div>
{_out_row(L("Te deposita Mercado Libre (aprox.)", "Mercado Libre pays you (approx.)"), "deposit", "row tot")}
{_out_row(L("− Publicidad, otros impuestos y empaque", "− Ads, other taxes and packaging"), "others")}
{_out_row(L("− Costo del producto", "− Product cost"), "cost")}
{_out_row(L("Precio mínimo para no perder", "Break-even price"), "breakeven", "row hl")}
{_note(lang, L("Rangos y cargos de la ayuda oficial de Mercado Libre de cada país. Confirma el % de tu categoría y tu costo de envío en tu cuenta.", "Ranges and fees from Mercado Libre's official help pages for each country. Confirm your category % and shipping cost in your account."))}
</div></div>"""


def _ml(lang):
    es = lang == "es"
    if es:
        cuerpo = """<h2>Qué te cobra Mercado Libre en cada venta</h2>
<p>La calculadora resta, en este orden, la comisión de tu categoría, los cargos extra de cada país, el envío a tu cargo y los impuestos que te retienen. Lo que queda es lo que te deposita Mercado Libre; si además le restas publicidad, empaque y el costo del producto, ves tu <b>ganancia real</b>. Elige tu país en el selector: por ahora están México y Argentina, los dos con tarifas verificadas en la ayuda oficial.</p>
<h3>México</h3>
<ul>
<li><b>Cargo por venta:</b> publicación Clásica entre 3 % y 17 %; Premium entre 7.5 % y 21.5 %, con meses sin intereses. El % exacto depende de la categoría.</li>
<li><b>Envío:</b> el costo de Mercado Envíos se descuenta en todas las ventas, aun si el comprador paga el envío. Depende del peso, del precio y de tu reputación. Desde $299 el envío gratis es obligatorio.</li>
<li><b>Retenciones:</b> con RFC, 2.5 % de ISR y 8 % de IVA; sin RFC, 20 % de ISR y 16 % de IVA. Se calculan sobre el precio sin IVA.</li>
</ul>
<h3>Argentina</h3>
<ul>
<li><b>Cargo por vender:</b> entre 11,62 % y 17,75 % según la categoría y la provincia.</li>
<li><b>Costo por ofrecer cuotas:</b> 5 % (cuotas con interés bajo), 8,5 % (3 cuotas sin interés), 12,9 % (6), 17,3 % (9) o 20,8 % (12).</li>
<li><b>Costo por unidad vendida:</b> solo en productos de menos de $33.000. Con Flex, acordar con el comprador o retiro: $1.330 hasta $14.999, $2.740 de $15.000 a $23.999 y $3.320 de $24.000 a $32.999. Con Mercado Envíos depende del peso.</li>
<li><b>Envío:</b> desde $33.000 el envío gratis es obligatorio y lo pagas tú.</li>
</ul>
<h2>Ejemplo en México</h2>
<p>Un producto de $499 en publicación Clásica con 17 %, hasta 0.3 kg y reputación verde ($66 de envío), vendido por una persona física con RFC: comisión $84.83, envío $66 y retenciones $45.17. Mercado Libre te deposita unos <b>$303</b>. Si el producto te cuesta $200, ganas unos $103, un 21 % del precio.</p>
<h2>Ejemplo en Argentina</h2>
<p>Un producto de $52.900 con 16 % de cargo por vender, 6 cuotas sin interés (12,9 %) y $6.790 de envío: te depositan $30.821,90, el 58 % del precio, antes del costo del producto y de los impuestos provinciales.</p>
<h2>Por qué no están otros países</h2>
<p>Solo sumamos un país cuando podemos verificar todas sus tarifas en la ayuda oficial. En Colombia y Chile encontramos datos contradictorios sobre el envío gratis obligatorio y no pudimos confirmar las retenciones, así que por ahora no los incluimos.</p>"""
        faq = [
            ("¿Cuánto cobra Mercado Libre por vender?", "<p>Depende del país y de la categoría. En México, entre 3 % y 17 % en Clásica y entre 7.5 % y 21.5 % en Premium. En Argentina, entre 11,62 % y 17,75 %, más el costo por ofrecer cuotas si lo eliges. A eso se suma el envío y, en algunos casos, un costo por unidad.</p>"),
            ("¿Dónde veo el porcentaje exacto de mi categoría?", "<p>En tu cuenta de vendedor, en la sección de costos de venta o al simular una publicación. Mercado Libre muestra el % exacto antes de publicar. Escríbelo en el campo de comisión.</p>"),
            ("¿Por qué la calculadora no completa el envío sola?", "<p>Porque depende del peso y las medidas de tu paquete, del precio y de tu reputación. Mostramos un ejemplo oficial y enlazamos la tabla de cada país para que copies tu valor.</p>"),
            ("¿Las retenciones de México son un costo?", "<p>Las retenciones de ISR e IVA no son un impuesto adicional: son pagos provisionales que puedes acreditar en tus declaraciones. Pero salen de tu depósito, por eso la calculadora las resta para mostrarte el dinero que recibes.</p>"),
            ("¿Sirve para Colombia, Chile u otros países?", "<p>Todavía no. Solo incluimos países con tarifas oficiales que pudimos verificar por completo. Si vendes en otro país, puedes usar la calculadora con México seleccionado y escribir tu comisión y tu envío a mano, sin retenciones.</p>"),
        ]
        return dict(slug="calculadora-costos-mercado-libre", kw="calculadora de costos mercado libre",
                    title="Calculadora de costos de Mercado Libre por país",
                    desc="Calcula gratis tus costos de Mercado Libre en México o Argentina: comisión por categoría, envío, cuotas, retenciones y tu ganancia neta por venta.",
                    h1="Calculadora de costos de Mercado Libre",
                    lead="Elige tu país, escribe el precio, la comisión de tu categoría y tu costo de envío: ves cuánto te deposita Mercado Libre, tu ganancia neta y el precio mínimo para no perder.",
                    tool_html=_ml_tool("es"), cuerpo_html=cuerpo, faq=faq, fuentes=ML_FUENTES["es"], revisado=REVISADO)
    cuerpo = """<h2>What Mercado Libre charges on each sale</h2>
<p>The calculator subtracts your category commission, each country's extra fees, the shipping you pay and the taxes withheld from you. What's left is what Mercado Libre deposits; subtract ads, packaging and product cost and you see your <b>real profit</b>. Pick your country in the selector: for now it covers Mexico and Argentina, both with fees verified on Mercado Libre's official help pages.</p>
<h3>Mexico</h3>
<ul>
<li><b>Selling fee:</b> Clásica listings 3% to 17%; Premium 7.5% to 21.5%, with interest-free months. The exact % depends on the category.</li>
<li><b>Shipping:</b> the Mercado Envíos cost is deducted from every sale, even when the buyer pays for shipping. It depends on weight, price and your reputation. Free shipping is mandatory from MXN 299.</li>
<li><b>Withholding:</b> with an RFC (tax ID), 2.5% ISR and 8% VAT; without one, 20% ISR and 16% VAT. Both are calculated on the price before VAT.</li>
</ul>
<h3>Argentina</h3>
<ul>
<li><b>Selling fee:</b> 11.62% to 17.75%, depending on category and province.</li>
<li><b>Installments fee:</b> 5% (low-interest), 8.5% (3 interest-free installments), 12.9% (6), 17.3% (9) or 20.8% (12).</li>
<li><b>Per-unit fee:</b> only on items under ARS 33,000. With Flex, arranged delivery or pickup: ARS 1,330 up to 14,999, ARS 2,740 from 15,000 to 23,999 and ARS 3,320 from 24,000 to 32,999. With Mercado Envíos it depends on weight.</li>
<li><b>Shipping:</b> from ARS 33,000 free shipping is mandatory and you pay it.</li>
</ul>
<h2>Example in Mexico</h2>
<p>A MXN 499 item in a Clásica listing at 17%, up to 0.3 kg with green reputation (MXN 66 shipping), sold by an individual with an RFC: commission MXN 84.83, shipping MXN 66 and withholding MXN 45.17. Mercado Libre deposits about <b>MXN 303</b>. If the item costs you MXN 200, you make about MXN 103, 21% of the price.</p>
<h2>Example in Argentina</h2>
<p>An ARS 52,900 item with a 16% selling fee, 6 interest-free installments (12.9%) and ARS 6,790 shipping: you receive ARS 30,821.90, 58% of the price, before product cost and provincial taxes.</p>
<h2>Why other countries aren't included</h2>
<p>We only add a country when we can verify all of its fees on the official help pages. For Colombia and Chile we found conflicting information about mandatory free shipping and couldn't confirm tax withholding, so they're not included yet.</p>"""
    faq = [
        ("How much does Mercado Libre charge sellers?", "<p>It depends on the country and category. In Mexico, 3% to 17% for Clásica and 7.5% to 21.5% for Premium listings. In Argentina, 11.62% to 17.75%, plus an installments fee if you offer them. Shipping and, in some cases, a per-unit fee come on top.</p>"),
        ("Where do I find my category's exact percentage?", "<p>In your seller account, under selling costs or when you simulate a new listing. Mercado Libre shows the exact % before you publish. Type it in the commission field.</p>"),
        ("Why doesn't the calculator fill in shipping?", "<p>Because it depends on your package's weight and size, the price and your reputation. We show an official example and link each country's table so you can copy your amount.</p>"),
        ("Is Mexico's tax withholding a cost?", "<p>ISR and VAT withholding isn't an extra tax: it's a prepayment you can credit on your tax returns. But it comes out of your deposit, so the calculator subtracts it to show the cash you receive.</p>"),
        ("Does it work for Colombia, Chile or other countries?", "<p>Not yet. We only include countries whose official fees we could fully verify. If you sell elsewhere, select Mexico, type your own commission and shipping, and set withholding to not applicable.</p>"),
    ]
    return dict(slug="mercado-libre-fee-calculator", kw="mercado libre fee calculator",
                title="Mercado Libre Fee Calculator: commissions, shipping, profit",
                desc="Free Mercado Libre fee calculator for Mexico and Argentina: category commission, shipping, installments, tax withholding and your net profit per sale.",
                h1="Mercado Libre Fee Calculator",
                lead="Pick your country, type the price, your category's commission and your shipping cost to see what Mercado Libre deposits, your net profit and your break-even price.",
                tool_html=_ml_tool("en"), cuerpo_html=cuerpo, faq=faq, fuentes=ML_FUENTES["en"], revisado=REVISADO)


# =========================================================================== c) AMAZON (amazon.com referral fees)
# sell.amazon.com/pricing, reviewed 2026-12-15. rule: t=flat|marg (by portion)|whole (whole price), min, close
AMZ = [
    ("3D Printers", "Impresoras 3D", dict(t="marg", tiers=[[200, 12], [None, 5]], min=0.30)),
    ("Amazon Device Accessories", "Accesorios para dispositivos Amazon", dict(t="flat", p=45, min=0.30)),
    ("Appliances - Compact", "Electrodomésticos compactos", dict(t="marg", tiers=[[300, 15], [None, 8]], min=0.30)),
    ("Appliances - Full-size", "Electrodomésticos grandes", dict(t="flat", p=8, min=0.30)),
    ("Automotive and Powersports", "Automotriz y vehículos deportivos", dict(t="flat", p=12, min=0.30)),
    ("Baby Products", "Productos para bebé", dict(t="whole", tiers=[[10, 8], [None, 15]], min=0.30)),
    ("Backpacks, Handbags, and Luggage", "Mochilas, bolsos y equipaje", dict(t="flat", p=15, min=0.30)),
    ("Base Equipment Power Tools", "Herramientas eléctricas básicas", dict(t="flat", p=12, min=0.30)),
    ("Beauty, Health, and Personal Care", "Belleza, salud y cuidado personal", dict(t="whole", tiers=[[10, 8], [None, 15]], min=0.30)),
    ("Business, Industrial, and Scientific Supplies", "Suministros industriales, científicos y de negocios", dict(t="flat", p=12, min=0.30)),
    ("Clothing and Accessories", "Ropa y accesorios", dict(t="whole", tiers=[[15, 5], [20, 10], [None, 17]], min=0.30)),
    ("Computers", "Computadoras", dict(t="flat", p=8, min=0.30)),
    ("Consumer Electronics", "Electrónica de consumo", dict(t="flat", p=8, min=0.30)),
    ("Electronics Accessories", "Accesorios de electrónica", dict(t="marg", tiers=[[100, 15], [None, 8]], min=0.30)),
    ("Eyewear", "Lentes y gafas", dict(t="flat", p=15, min=0.30)),
    ("Fine Art", "Arte", dict(t="marg", tiers=[[100, 20], [1000, 15], [5000, 10], [None, 5]], min=1.00)),
    ("Footwear", "Calzado", dict(t="flat", p=15, min=0.30)),
    ("Furniture", "Muebles", dict(t="marg", tiers=[[200, 15], [None, 10]], min=0.30)),
    ("Gift Cards", "Tarjetas de regalo", dict(t="flat", p=20)),
    ("Grocery and Gourmet", "Alimentos y gourmet", dict(t="whole", tiers=[[15, 8], [None, 15]])),
    ("Home and Kitchen", "Hogar y cocina", dict(t="flat", p=15, min=0.30)),
    ("Jewelry", "Joyería", dict(t="marg", tiers=[[250, 20], [None, 5]], min=0.30)),
    ("Lawn and Garden", "Césped y jardín", dict(t="flat", p=15, min=0.30)),
    ("Lawn Mowers and Snow Throwers", "Cortadoras de césped y quitanieves", dict(t="whole", tiers=[[500, 15], [None, 8]], min=0.30)),
    ("Mattresses", "Colchones", dict(t="flat", p=15, min=0.30)),
    ("Media - Books, DVD, Music, Software, Video", "Medios: libros, DVD, música, software, video", dict(t="flat", p=15, close=1.80)),
    ("Musical Instruments and AV Production", "Instrumentos musicales y producción audiovisual", dict(t="flat", p=15, min=0.30)),
    ("Office Products", "Productos de oficina", dict(t="flat", p=15, min=0.30)),
    ("Pet Supplies", "Productos para mascotas", dict(t="flat", p=15, min=0.30)),
    ("Pet Supplies - veterinary diets", "Mascotas: dietas veterinarias", dict(t="flat", p=22, min=0.30)),
    ("Sports and Outdoors", "Deportes y aire libre", dict(t="flat", p=15, min=0.30)),
    ("Tires", "Llantas", dict(t="flat", p=10, min=0.30)),
    ("Tools and Home Improvement", "Herramientas y mejoras del hogar", dict(t="flat", p=15, min=0.30)),
    ("Toys and Games", "Juguetes y juegos", dict(t="flat", p=15, min=0.30)),
    ("Video Game Consoles", "Consolas de videojuegos", dict(t="flat", p=8)),
    ("Video Games and Gaming Accessories", "Videojuegos y accesorios", dict(t="flat", p=15)),
    ("Watches", "Relojes", dict(t="marg", tiers=[[1500, 16], [None, 3]], min=0.30)),
    ("Everything Else", "Todo lo demás", dict(t="flat", p=15, min=0.30)),
]
AMZ_FUENTES = [("Amazon: Selling on Amazon fees (selling plans and referral fees)", "https://sell.amazon.com/pricing")]


def _amz_rule_text(rule, es):
    pc = lambda v: _fmt_pct(v, es)
    usd = lambda v: ("USD %s" % (("%.2f" % v).replace(".", ","))) if es else "$%.2f" % v
    if rule["t"] == "flat":
        s = pc(rule["p"])
    else:
        parts, prev = [], 0
        for cap, p in rule["tiers"]:
            if rule["t"] == "marg":
                if cap is None:
                    parts.append(f"{pc(p)} " + ("sobre lo que pase de " if es else "above ") + usd(prev))
                else:
                    parts.append(f"{pc(p)} " + ("hasta " if es else "up to ") + usd(cap))
            else:
                if cap is None:
                    parts.append(f"{pc(p)} " + ("si el total supera " if es else "if total is over ") + usd(prev))
                else:
                    parts.append(f"{pc(p)} " + ("si el total es de hasta " if es else "if total is up to ") + usd(cap))
            prev = cap
        s = "; ".join(parts)
    if rule.get("min"):
        s += (" · mínimo " if es else " · minimum ") + usd(rule["min"])
    if rule.get("close"):
        s += (" · + cargo de cierre " if es else " · + closing fee ") + usd(rule["close"])
    return s


def _amz_tool(lang):
    es = lang == "es"
    L = (lambda a, b: a if es else b)
    items = sorted(AMZ, key=lambda r: (r[0] == "Everything Else", (r[1] if es else r[0]).lower()))
    opts = "".join(
        f'<option value="{_e(en)}" data-rule="{_e(_json.dumps(rule, separators=(",", ":")))}"'
        f'{" selected" if en == "Home and Kitchen" else ""}>{_e(esn if es else en)}</option>'
        for en, esn, rule in items)
    return f"""<div class="tool" data-tool="amazon">
<form autocomplete="off">
<label>{L("Categoría de comisión", "Fee category")}<select name="cat">{opts}</select>
<small>{L("Amazon.com (Estados Unidos). La categoría de comisión puede no coincidir con la que ve el comprador.", "Amazon.com (US). The fee category may differ from the one shoppers see.")}</small></label>
<div class="g2">
<label>{L("Precio del artículo (USD)", "Item price ($)")}<input name="price" type="number" inputmode="decimal" min="0" step="any" value="25"></label>
<label>{L("Envío que cobras (USD)", "Shipping you charge ($)")}<input name="ship" type="number" inputmode="decimal" min="0" step="any" value="0"></label>
<label>{L("Envoltorio de regalo (USD)", "Gift wrap ($)")}<input name="gift" type="number" inputmode="decimal" min="0" step="any" value="0"></label>
<label>{L("Plan de vendedor", "Selling plan")}<select name="plan"><option value="ind">{L("Individual (USD 0,99 por artículo vendido)", "Individual ($0.99 per item sold)")}</option><option value="pro">{L("Professional (USD 39,99 al mes)", "Professional ($39.99 per month)")}</option></select></label>
<label data-if-pro hidden>{L("Artículos vendidos al mes", "Items sold per month")}<input name="units" type="number" inputmode="numeric" min="1" step="1" value="100"><small>{L("Para repartir la cuota mensual", "To spread the monthly fee")}</small></label>
<label>{L("Costo del producto (USD)", "Product cost ($)")}<input name="cost" type="number" inputmode="decimal" min="0" step="any" value="8"></label>
<label>{L("Envío que pagas (USD)", "Shipping you pay ($)")}<input name="shipcost" type="number" inputmode="decimal" min="0" step="any" value="5"></label>
</div>
</form>
<div class="out" aria-live="polite">
<div>{L("Tu ganancia neta por venta", "Your net profit per sale")}</div>
<div class="res" data-o="net"></div><div class="sub" data-o="margin"></div>
<div class="bar"></div>
<div class="legend"><span><b class="c1"></b>{L("Tarifas de Amazon", "Amazon fees")}</span><span><b class="c3"></b>{L("Tus costos", "Your costs")}</span><span><b class="c4"></b>{L("Ganancia", "Profit")}</span></div>
{_out_row(L("Total de la venta", "Total sales price"), "total", "row hl")}
<div class="row"><span>{L("− Comisión por referencia", "− Referral fee")} (<span data-o="refpct"></span>)</span><span data-o="referral"></span></div>
{_out_row(L("− Cargo de cierre (medios)", "− Closing fee (media)"), "closing")}
{_out_row(L("− Plan de vendedor por artículo", "− Selling plan per item"), "plan")}
{_out_row(L("Tarifas de Amazon", "Total Amazon fees"), "fees", "row tot")}
{_out_row(L("− Costo y envío que pagas", "− Cost and shipping you pay"), "costs")}
{_note(lang, L("Comisiones por referencia y planes de sell.amazon.com/pricing. No incluye FBA, almacenamiento, publicidad ni impuestos.", "Referral fees and plans from sell.amazon.com/pricing. FBA, storage, advertising and taxes are not included."))}
</div></div>"""


def _amz_table(es):
    items = sorted(AMZ, key=lambda r: (r[0] == "Everything Else", (r[1] if es else r[0]).lower()))
    rows = "".join(f"<tr><td>{_e(esn if es else en)}</td><td>{_e(_amz_rule_text(rule, es))}</td></tr>" for en, esn, rule in items)
    h = ("Categoría", "Comisión por referencia") if es else ("Category", "Referral fee")
    return f'<div class="tblw"><table><thead><tr><th>{h[0]}</th><th>{h[1]}</th></tr></thead><tbody>{rows}</tbody></table></div>'


def _amazon(lang):
    es = lang == "es"
    if es:
        cuerpo = f"""<h2>Cómo calcula Amazon sus comisiones</h2>
<p>Esta calculadora es para vender en <b>Amazon.com</b> (Estados Unidos) enviando tú los pedidos. Incluye las dos tarifas de venta estándar que publica Amazon:</p>
<ul>
<li><b>Plan de vendedor:</b> Individual cuesta USD 0,99 por artículo vendido; Professional cuesta USD 39,99 al mes, sin cargo por artículo. Con Professional, la calculadora reparte la cuota entre los artículos que vendes al mes.</li>
<li><b>Comisión por referencia:</b> un porcentaje del precio total de venta, que incluye el precio, el envío y el envoltorio de regalo que cobras. Pagas ese porcentaje o el mínimo de la categoría (en general USD 0,30), el que sea mayor.</li>
</ul>
<p>Algunas categorías cobran por tramos: por ejemplo, Accesorios de electrónica cobra 15 % sobre los primeros USD 100 y 8 % sobre lo que pase de ese monto. Otras cambian el porcentaje de todo el precio según un umbral: en Belleza, un artículo de hasta USD 10 paga 8 % y uno de más paga 15 %. Los libros, la música y otros medios suman un cargo de cierre de USD 1,80 por artículo.</p>
<h2>Ejemplo</h2>
<p>Un artículo de Hogar y cocina de USD 25 con plan Individual: comisión por referencia de USD 3,75 (15 %) más USD 0,99 del plan, en total <b>USD 4,74</b>. Si el producto te cuesta USD 8 y el envío USD 5, ganas USD 7,26, un 29 % de la venta.</p>
<h2>Qué no incluye</h2>
<p>No calcula las tarifas de Logística de Amazon (FBA), el almacenamiento, la publicidad ni los impuestos, porque dependen del tamaño, el peso y la temporada. Para eso Amazon tiene su propia calculadora de ingresos dentro de Seller Central.</p>
<h2>Revisa la categoría antes de poner el precio</h2>
<p>La categoría de comisión define tu porcentaje y no siempre coincide con la que ve el comprador. Un accesorio y el aparato al que acompaña pueden caer en categorías distintas, como Accesorios de electrónica (15 % hasta USD 100) y Electrónica de consumo (8 %). Las guías de categorías de Amazon indican dónde va cada producto. Ojo también con los umbrales: un artículo de belleza de USD 10,01 paga 15 % sobre todo el precio.</p>
<h2>Comisiones por categoría en Amazon.com</h2>
{_amz_table(True)}"""
        faq = [
            ("¿Cuánto cobra Amazon por vender?", "<p>En Amazon.com, la comisión por referencia va de 8 % a 15 % en la mayoría de las categorías (hay casos de 5 % a 45 %), con un mínimo de USD 0,30. A eso se suma el plan: USD 0,99 por artículo (Individual) o USD 39,99 al mes (Professional).</p>"),
            ("¿Qué plan me conviene, Individual o Professional?", "<p>Individual cuesta USD 0,99 por artículo y Professional USD 39,99 al mes. Si vendes más de unos 40 artículos al mes, Professional sale más barato (40 × 0,99 = 39,60).</p>"),
            ("¿La comisión se cobra sobre el envío?", "<p>Sí. Amazon calcula la comisión por referencia sobre el precio total de venta, que incluye el envío y el envoltorio de regalo que cobras.</p>"),
            ("¿Incluye las tarifas de FBA?", "<p>No. Las tarifas de Logística de Amazon dependen del tamaño, el peso y la temporada. Esta calculadora es para pedidos que envías tú.</p>"),
            ("¿Sirve para Amazon México o España?", "<p>No. Las tarifas son las de Amazon.com (Estados Unidos). Cada tienda de Amazon publica sus propias comisiones.</p>"),
        ]
        return dict(slug="calculadora-comisiones-amazon", kw="calculadora comisiones amazon",
                    title="Calculadora de comisiones de Amazon.com por categoría",
                    desc="Calcula gratis la comisión por referencia de Amazon.com por categoría, el plan Individual o Professional y tu ganancia neta por venta.",
                    h1="Calculadora de comisiones de Amazon",
                    lead="Elige la categoría, escribe el precio y tus costos: ves la comisión por referencia de Amazon.com, el costo del plan y tu ganancia por venta.",
                    tool_html=_amz_tool("es"), cuerpo_html=cuerpo, faq=faq, fuentes=AMZ_FUENTES, revisado=REVISADO)
    cuerpo = f"""<h2>How Amazon's selling fees work</h2>
<p>This calculator is for selling on <b>Amazon.com</b> (US) and shipping orders yourself. It covers Amazon's two standard selling fees:</p>
<ul>
<li><b>Selling plan:</b> Individual costs $0.99 per item sold; Professional costs $39.99 per month with no per-item fee. With Professional, the calculator spreads the monthly fee over the items you sell each month.</li>
<li><b>Referral fee:</b> a percentage of the total sales price, which includes the item price, shipping and gift wrap you charge. You pay that percentage or the category minimum (usually $0.30), whichever is greater.</li>
</ul>
<p>Some categories are tiered by portion: Electronics Accessories charges 15% on the first $100 and 8% on the rest. Others switch the rate for the whole price at a threshold: in Beauty, an item up to $10 pays 8% and one above pays 15%. Books, music and other media add a $1.80 closing fee per item.</p>
<h2>Example</h2>
<p>A $25 Home and Kitchen item on the Individual plan: $3.75 referral fee (15%) plus $0.99 for the plan, <b>$4.74 in total</b>. If the item costs you $8 and shipping $5, you make $7.26, 29% of the sale.</p>
<h2>What it doesn't include</h2>
<p>It doesn't calculate Fulfillment by Amazon (FBA), storage, advertising or taxes, because those depend on size, weight and season. Amazon's own revenue calculator in Seller Central covers FBA.</p>
<h2>Check your category before you price</h2>
<p>The fee category decides your percentage, and it isn't always the category shoppers see. An accessory and the device it goes with can land in different fee categories, such as Electronics Accessories (15% up to $100) and Consumer Electronics (8%). Amazon's fee category guidelines list which products go where. Also watch the thresholds: a $10.01 beauty item pays 15% on the whole price, so pricing at $9.99 can cost you less in fees than you lose on price.</p>
<h2>Referral fees by category on Amazon.com</h2>
{_amz_table(False)}"""
    faq = [
        ("How much does Amazon take per sale?", "<p>On Amazon.com, referral fees are 8% to 15% in most categories (from 5% up to 45% in a few), with a $0.30 minimum. On top of that is the selling plan: $0.99 per item (Individual) or $39.99 per month (Professional).</p>"),
        ("Individual or Professional plan?", "<p>Individual costs $0.99 per item and Professional $39.99 a month. If you sell more than about 40 items a month, Professional is cheaper (40 × $0.99 = $39.60).</p>"),
        ("Is the referral fee charged on shipping?", "<p>Yes. Amazon charges the referral fee on the total sales price, which includes the shipping and gift wrap you charge.</p>"),
        ("Does it include FBA fees?", "<p>No. Fulfillment by Amazon fees depend on size, weight and season. This calculator is for orders you ship yourself.</p>"),
        ("Does it work for Amazon UK, Canada or other stores?", "<p>No. These are Amazon.com (US) fees. Each Amazon store publishes its own fee schedule.</p>"),
    ]
    return dict(slug="amazon-fee-calculator", kw="amazon fee calculator",
                title="Amazon Fee Calculator: Referral Fees by Category",
                desc="Free Amazon fee calculator for Amazon.com: referral fee by category, Individual or Professional plan, and your net profit per sale. No FBA guesswork.",
                h1="Amazon Fee Calculator",
                lead="Pick the category, type your price and costs to see the Amazon.com referral fee, the selling plan cost and your profit per sale.",
                tool_html=_amz_tool("en"), cuerpo_html=cuerpo, faq=faq, fuentes=AMZ_FUENTES, revisado=REVISADO)


# =========================================================================== d) 50/30/20
def _b_tool(lang):
    es = lang == "es"
    L = (lambda a, b: a if es else b)
    return f"""<div class="tool" data-tool="b503020">
<form autocomplete="off">
<label>{L("Ingreso mensual neto", "Monthly take-home income")}<input name="income" type="number" inputmode="decimal" min="0" step="any" value="3000">
<small>{L("Lo que cobras después de impuestos, en tu moneda.", "What you get paid after taxes, in your currency.")}</small></label>
<fieldset><legend>{L("Opcional: lo que gastas hoy", "Optional: what you spend today")}</legend>
<div class="g3">
<label>{L("Necesidades", "Needs")}<input name="needs" type="number" inputmode="decimal" min="0" step="any" placeholder="1800"></label>
<label>{L("Deseos", "Wants")}<input name="wants" type="number" inputmode="decimal" min="0" step="any" placeholder="700"></label>
<label>{L("Ahorro y deudas", "Savings and debt")}<input name="savings" type="number" inputmode="decimal" min="0" step="any" placeholder="300"></label>
</div></fieldset>
</form>
<div class="out" aria-live="polite">
<div>{L("Tu presupuesto 50/30/20", "Your 50/30/20 budget")}</div>
<div class="bar"></div>
<div class="legend"><span><b class="c1"></b>{L("Necesidades", "Needs")}</span><span><b class="c2"></b>{L("Deseos", "Wants")}</span><span><b class="c4"></b>{L("Ahorro", "Savings")}</span><span data-if-actual hidden><b class="c5"></b>{L("Sin asignar", "Unassigned")}</span></div>
<table class="tbl"><thead><tr><th></th><th class="n">{L("Objetivo", "Target")}</th><th class="n" data-if-actual hidden>{L("Hoy", "Today")}</th></tr></thead><tbody>
<tr><td>{L("Necesidades (50 %)", "Needs (50%)")}</td><td class="n" data-o="t-needs"></td><td class="n" data-if-actual hidden data-o="a-needs"></td></tr>
<tr><td>{L("Deseos (30 %)", "Wants (30%)")}</td><td class="n" data-o="t-wants"></td><td class="n" data-if-actual hidden data-o="a-wants"></td></tr>
<tr><td>{L("Ahorro y deudas (20 %)", "Savings and debt (20%)")}</td><td class="n" data-o="t-savings"></td><td class="n" data-if-actual hidden data-o="a-savings"></td></tr>
</tbody></table>
<div class="sub" data-o="msg"></div>
<p class="note">{L("Cálculo en tu navegador: no guardamos lo que escribes.", "Calculated in your browser: we don't store what you type.")}</p>
</div></div>"""


def _b(lang):
    if lang == "es":
        cuerpo = """<h2>Qué es la regla 50 30 20</h2>
<p>Es una forma simple de repartir tu ingreso mensual neto (lo que cobras después de impuestos) en tres partes:</p>
<ul>
<li><b>50 % para necesidades:</b> lo que tienes que pagar sí o sí. Vivienda, servicios, comida del súper, transporte, salud, seguros y los pagos mínimos de tus deudas.</li>
<li><b>30 % para deseos:</b> lo que mejora tu vida pero podrías recortar. Salidas, delivery, ropa que no necesitas, suscripciones, viajes y hobbies.</li>
<li><b>20 % para ahorro y deudas:</b> fondo de emergencia, ahorro para metas, inversión y todo lo que pagues de deuda por encima del mínimo.</li>
</ul>
<h2>Cómo se calcula</h2>
<p>Multiplica tu ingreso neto por 0,5, 0,3 y 0,2. Con un ingreso de 3.000 al mes: 1.500 para necesidades, 900 para deseos y 600 para ahorro. La calculadora lo hace al instante y, si escribes lo que gastas hoy en cada grupo, te muestra cuánto te pasas o te falta en cada uno y lo que queda sin asignar.</p>
<h2>Ejemplo con gastos reales</h2>
<p>Ingreso: 3.000. Gastos actuales: 1.800 en necesidades (60 %), 600 en deseos (20 %) y 300 en ahorro (10 %). Las necesidades se pasan 300 del objetivo y el ahorro queda 300 por debajo. Además hay 300 sin asignar: si los mandas al ahorro, llegas al 20 %.</p>
<h2>Cuándo ajustar los porcentajes</h2>
<p>La regla es un punto de partida, no una ley. Si la vivienda se lleva más de la mitad de tu ingreso, empieza con 60/20/20 o 70/20/10 y ve acercándote a 50/30/20 a medida que bajen tus gastos fijos. Si tienes deudas con interés alto, usa parte de los deseos para pagarlas antes. Lo importante es que el ahorro sea lo primero que separas al cobrar, no lo que sobra a fin de mes.</p>
<p>La calculadora funciona con cualquier moneda: escribe los montos en la tuya.</p>"""
        faq = [
            ("¿Qué entra en necesidades y qué en deseos?", "<p>Necesidades: lo que no puedes dejar de pagar sin un problema serio (vivienda, servicios, comida básica, transporte al trabajo, salud, pagos mínimos de deudas). Deseos: todo lo demás que es opcional, aunque te guste mucho.</p>"),
            ("¿El 50/30/20 se calcula sobre el sueldo bruto o neto?", "<p>Sobre el neto: lo que efectivamente cobras después de impuestos y aportes.</p>"),
            ("¿Dónde pongo el pago de mis deudas?", "<p>El pago mínimo va en necesidades. Lo que pagas por encima del mínimo para terminar antes cuenta dentro del 20 % de ahorro y deudas.</p>"),
            ("¿Qué hago si mis necesidades pasan del 50 %?", "<p>Es común. Usa una proporción temporal como 60/20/20 y revisa los gastos fijos más grandes (vivienda, transporte, servicios) para bajarlos con el tiempo.</p>"),
            ("¿Se guardan mis datos?", "<p>No. El cálculo se hace en tu navegador y no se envía nada a ningún servidor.</p>"),
        ]
        return dict(slug="calculadora-regla-50-30-20", kw="regla 50 30 20 calculadora",
                    title="Regla 50 30 20: calculadora de presupuesto gratis",
                    desc="Calcula tu presupuesto con la regla 50 30 20: cuánto destinar a necesidades, deseos y ahorro según tu ingreso, y compáralo con lo que gastas hoy.",
                    h1="Calculadora de la regla 50 30 20",
                    lead="Escribe tu ingreso mensual neto y ves al instante cuánto destinar a necesidades, deseos y ahorro. Si quieres, compáralo con lo que gastas hoy.",
                    tool_html=_b_tool("es"), cuerpo_html=cuerpo, faq=faq, fuentes=[], revisado=REVISADO)
    cuerpo = """<h2>What the 50/30/20 rule is</h2>
<p>It's a simple way to split your monthly take-home pay (what you get after taxes) into three buckets:</p>
<ul>
<li><b>50% for needs:</b> bills you have to pay no matter what. Rent or mortgage, utilities, groceries, transportation, health care, insurance and minimum debt payments.</li>
<li><b>30% for wants:</b> things that make life better but could be cut. Dining out, takeout, extra clothes, subscriptions, travel and hobbies.</li>
<li><b>20% for savings and debt:</b> emergency fund, savings goals, investing and any debt payments above the minimum.</li>
</ul>
<h2>How to calculate it</h2>
<p>Multiply your take-home pay by 0.5, 0.3 and 0.2. On $3,000 a month: $1,500 for needs, $900 for wants and $600 for savings. The calculator does it instantly, and if you type what you spend today in each bucket it shows how far over or under you are and what's left unassigned.</p>
<h2>Example with real spending</h2>
<p>Income: $3,000. Current spending: $1,800 on needs (60%), $600 on wants (20%) and $300 on savings (10%). Needs run $300 over target and savings are $300 short. There's also $300 unassigned: send it to savings and you hit 20%.</p>
<h2>When to adjust the percentages</h2>
<p>The rule is a starting point, not a law. If housing takes more than half your income, start with 60/20/20 or 70/20/10 and move toward 50/30/20 as your fixed costs come down. If you carry high-interest debt, use part of your wants budget to pay it off faster. What matters is that savings come out first, on payday, not from whatever is left at the end of the month.</p>
<p>The calculator works with any currency: type amounts in yours.</p>"""
    faq = [
        ("What counts as needs vs. wants?", "<p>Needs are what you can't skip without real trouble (housing, utilities, basic groceries, getting to work, health care, minimum debt payments). Wants are everything else that's optional, even if you love it.</p>"),
        ("Is 50/30/20 based on gross or net income?", "<p>Net: your take-home pay after taxes and payroll deductions.</p>"),
        ("Where do debt payments go?", "<p>Minimum payments go under needs. Anything extra you pay to get out of debt faster counts toward the 20% savings and debt bucket.</p>"),
        ("What if my needs are over 50%?", "<p>That's common. Use a temporary split like 60/20/20 and work on your biggest fixed costs (housing, transportation, utilities) over time.</p>"),
        ("Is my data saved?", "<p>No. Everything is calculated in your browser and nothing is sent to a server.</p>"),
    ]
    return dict(slug="50-30-20-budget-calculator", kw="50/30/20 budget calculator",
                title="50/30/20 Budget Calculator: Needs, Wants & Savings",
                desc="Free 50/30/20 budget calculator: split your take-home pay into needs, wants and savings, then compare it with what you spend today.",
                h1="50/30/20 Budget Calculator",
                lead="Type your monthly take-home pay to see how much goes to needs, wants and savings. Add what you spend today to compare.",
                tool_html=_b_tool("en"), cuerpo_html=cuerpo, faq=faq, fuentes=[], revisado=REVISADO)


# =========================================================================== e) SAVINGS GOAL
def _s_tool(lang):
    es = lang == "es"
    L = (lambda a, b: a if es else b)
    return f"""<div class="tool" data-tool="savings">
<form autocomplete="off">
<label>{L("¿Qué quieres calcular?", "What do you want to work out?")}<select name="mode">
<option value="months">{L("Cuánto ahorrar por mes para llegar en X meses", "How much to save per month to get there in X months")}</option>
<option value="date">{L("Cuánto ahorrar por mes para llegar a una fecha", "How much to save per month to get there by a date")}</option>
<option value="amount">{L("En cuánto tiempo llego ahorrando un monto fijo", "How long it takes saving a fixed amount")}</option>
</select></label>
<div class="g2">
<label>{L("Meta de ahorro", "Savings goal")}<input name="goal" type="number" inputmode="decimal" min="0" step="any" value="10000"></label>
<label>{L("Lo que ya tienes ahorrado", "Already saved")}<input name="current" type="number" inputmode="decimal" min="0" step="any" value="1000"></label>
<label data-mode="months">{L("Plazo (meses)", "Time frame (months)")}<input name="months" type="number" inputmode="numeric" min="1" step="1" value="12"></label>
<label data-mode="date" hidden>{L("Fecha objetivo", "Target date")}<input name="date" type="date"></label>
<label data-mode="amount" hidden>{L("Ahorro por mes", "Monthly savings")}<input name="monthly" type="number" inputmode="decimal" min="0" step="any" value="500"></label>
<label>{L("Interés anual (%)", "Annual interest rate (%)")}<input name="rate" type="number" inputmode="decimal" min="0" step="any" value="0"><small>{L("Opcional. Capitalización mensual.", "Optional. Compounded monthly.")}</small></label>
</div>
</form>
<div class="out" aria-live="polite">
<div data-mode="months date">{L("Necesitas ahorrar por mes", "You need to save per month")}</div>
<div data-mode="amount" hidden>{L("Tiempo para llegar a tu meta", "Time to reach your goal")}</div>
<div class="res" data-o="big"></div><div class="sub" data-o="detail"></div>
<div class="bar"></div>
<div class="legend"><span><b class="c3"></b>{L("Ya ahorrado", "Already saved")}</span><span><b class="c1"></b>{L("Tus depósitos", "Your deposits")}</span><span><b class="c4"></b>{L("Intereses", "Interest")}</span></div>
{_out_row(L("Total que depositas", "Total you deposit"), "deposits")}
{_out_row(L("Intereses ganados", "Interest earned"), "interest")}
{_out_row(L("Saldo final", "Final balance"), "final", "row tot")}
<p class="note">{L("Supone depósitos al final de cada mes y una tasa fija. Cálculo en tu navegador.", "Assumes deposits at the end of each month and a fixed rate. Calculated in your browser.")}</p>
</div></div>"""


def _s(lang):
    if lang == "es":
        cuerpo = """<h2>Cómo usar la calculadora de ahorro</h2>
<p>Elige qué quieres saber. Si tienes un plazo, escribe tu meta, lo que ya tienes ahorrado y la cantidad de meses (o una fecha): la calculadora te dice cuánto separar cada mes. Si ya sabes cuánto puedes ahorrar por mes, elige la tercera opción y te dice en cuántos meses llegas y en qué mes y año.</p>
<h2>La fórmula</h2>
<p>Sin interés, la cuenta es directa: <b>(meta − lo ahorrado) ÷ meses</b>. Para juntar 10.000 en 12 meses, empezando con 1.000, necesitas 750 por mes.</p>
<p>Con interés, el dinero que ya tienes y cada depósito crecen mes a mes. La calculadora usa la tasa anual dividida entre 12 (capitalización mensual) y supone que depositas al final de cada mes. La cuota mensual sale de despejar el valor futuro de una serie de depósitos:</p>
<p><b>cuota = (meta − ahorrado × (1 + i)<sup>n</sup>) × i ÷ ((1 + i)<sup>n</sup> − 1)</b>, donde <i>i</i> es la tasa mensual y <i>n</i> la cantidad de meses.</p>
<h2>Ejemplo</h2>
<p>Meta: 12.000 en 12 meses, sin ahorro previo. Sin interés necesitas 1.000 por mes. Con una cuenta que paga 6 % anual (0,5 % por mes) alcanza con unos <b>972,80 por mes</b>: depositas 11.673,60 y los 326,40 restantes los ponen los intereses.</p>
<h2>Consejos para llegar a la meta</h2>
<ul>
<li>Programa una transferencia automática el día que cobras, por el monto que te dio la calculadora.</li>
<li>Usa una cuenta separada para cada meta grande, así no la mezclas con tus gastos.</li>
<li>Si la cuota no te alcanza, alarga el plazo o baja la meta en lugar de abandonarla.</li>
<li>Revisa la tasa: la calculadora supone que no cambia. Si es variable, recalcula cada tanto.</li>
</ul>
<p>Funciona con cualquier moneda: escribe los montos en la tuya.</p>"""
        faq = [
            ("¿Cómo calculo cuánto ahorrar por mes?", "<p>Resta lo que ya tienes a tu meta y divide entre los meses que faltan. Si tu ahorro genera intereses, la cuota baja un poco: la calculadora lo considera si escribes la tasa anual.</p>"),
            ("¿Qué tasa de interés pongo?", "<p>La tasa anual de tu cuenta de ahorro o inversión. Si no sabes o el dinero no genera intereses, deja 0.</p>"),
            ("¿Incluye la inflación?", "<p>No. Si quieres considerarla, sube la meta a lo que crees que costará lo que quieres comprar en la fecha objetivo.</p>"),
            ("¿Por qué el resultado en meses se redondea hacia arriba?", "<p>Porque con menos meses no llegarías a la meta: el último mes completa lo que falta.</p>"),
            ("¿Se guardan mis datos?", "<p>No. El cálculo se hace en tu navegador.</p>"),
        ]
        return dict(slug="calculadora-de-ahorro", kw="calculadora de ahorro",
                    title="Calculadora de ahorro: cuánto ahorrar por mes",
                    desc="Calculadora de ahorro gratis: cuánto ahorrar por mes para llegar a tu meta en un plazo o fecha, con interés opcional, o en cuánto tiempo llegas.",
                    h1="Calculadora de ahorro para tu meta",
                    lead="Escribe tu meta, lo que ya tienes y el plazo: ves cuánto ahorrar por mes. O escribe cuánto puedes ahorrar y ves en cuánto tiempo llegas.",
                    tool_html=_s_tool("es"), cuerpo_html=cuerpo, faq=faq, fuentes=[], revisado=REVISADO)
    cuerpo = """<h2>How to use the savings goal calculator</h2>
<p>Pick what you want to know. If you have a deadline, type your goal, what you've already saved and the number of months (or a date): the calculator tells you how much to set aside each month. If you already know how much you can save per month, choose the third option to see how many months it takes and the month you'll get there.</p>
<h2>The formula</h2>
<p>Without interest it's simple: <b>(goal − already saved) ÷ months</b>. To reach $10,000 in 12 months starting from $1,000, you need $750 a month.</p>
<p>With interest, the money you already have and every deposit grow month by month. The calculator uses the annual rate divided by 12 (monthly compounding) and assumes you deposit at the end of each month. The monthly amount comes from solving the future value of a series of deposits:</p>
<p><b>payment = (goal − saved × (1 + i)<sup>n</sup>) × i ÷ ((1 + i)<sup>n</sup> − 1)</b>, where <i>i</i> is the monthly rate and <i>n</i> the number of months.</p>
<h2>Example</h2>
<p>Goal: $12,000 in 12 months with nothing saved yet. Without interest you need $1,000 a month. In an account paying 6% a year (0.5% a month), about <b>$972.80 a month</b> is enough: you deposit $11,673.60 and interest covers the remaining $326.40.</p>
<h2>Tips to hit your goal</h2>
<ul>
<li>Set up an automatic transfer on payday for the amount the calculator gives you.</li>
<li>Use a separate account for each big goal so it doesn't mix with spending money.</li>
<li>If the monthly amount is too high, extend the deadline or lower the goal instead of giving up.</li>
<li>Check the rate: the calculator assumes it stays the same. If it's variable, recalculate now and then.</li>
</ul>
<p>It works with any currency: type amounts in yours.</p>"""
    faq = [
        ("How do I calculate how much to save each month?", "<p>Subtract what you have from your goal and divide by the months left. If your savings earn interest, the monthly amount drops a little: the calculator handles that when you type the annual rate.</p>"),
        ("What interest rate should I use?", "<p>The annual rate (APY) of your savings or investment account. If you're not sure or the money earns nothing, leave it at 0.</p>"),
        ("Does it account for inflation?", "<p>No. To factor it in, raise your goal to what you expect the thing you're saving for to cost by the target date.</p>"),
        ("Why is the number of months rounded up?", "<p>Because with one month less you wouldn't reach the goal: the last month tops up what's missing.</p>"),
        ("Is my data saved?", "<p>No. Everything is calculated in your browser.</p>"),
    ]
    return dict(slug="savings-goal-calculator", kw="savings goal calculator",
                title="Savings Goal Calculator: How Much to Save a Month",
                desc="Free savings goal calculator: how much to save per month to reach your goal by a date, with optional interest, or how long it takes at a fixed amount.",
                h1="Savings Goal Calculator",
                lead="Type your goal, what you've saved and your deadline to see how much to save each month. Or type a monthly amount to see how long it takes.",
                tool_html=_s_tool("en"), cuerpo_html=cuerpo, faq=faq, fuentes=[], revisado=REVISADO)


# =========================================================================== f) CALENDAR 2027 + HOLIDAYS
# Data reused from productos/_build/agenda_intl.py (PAISES, sources in productos/planner-2027-intl/
# fuentes-feriados-2027.md, reviewed 2026-12-14) and sitio assets/app.js (Argentina, Ley 27.399).
# (month, day, Spanish, English)
FERIADOS = {
    "AR": dict(es="Argentina", en="Argentina", dias=[
        (1, 1, "Año Nuevo", "New Year's Day"),
        (2, 8, "Carnaval", "Carnival"), (2, 9, "Carnaval", "Carnival"),
        (3, 24, "Día Nacional de la Memoria por la Verdad y la Justicia", "National Day of Remembrance for Truth and Justice"),
        (3, 25, "Jueves Santo (día no laborable)", "Maundy Thursday (non-working day)"),
        (3, 26, "Viernes Santo", "Good Friday"),
        (4, 2, "Día del Veterano y de los Caídos en la Guerra de Malvinas", "Malvinas War Veterans and Fallen Day"),
        (5, 1, "Día del Trabajador", "Workers' Day"),
        (5, 25, "Día de la Revolución de Mayo", "May Revolution Day"),
        (6, 20, "Paso a la Inmortalidad del Gral. Manuel Belgrano", "General Manuel Belgrano Day (Flag Day)"),
        (6, 21, "Paso a la Inmortalidad del Gral. Güemes (se traslada del jueves 17/6)", "General Güemes Day (moved from Thu, Jun 17)"),
        (7, 9, "Día de la Independencia", "Independence Day"),
        (8, 16, "Paso a la Inmortalidad del Gral. San Martín (se traslada del martes 17/8)", "General San Martín Day (moved from Tue, Aug 17)"),
        (10, 11, "Día del Respeto a la Diversidad Cultural (se traslada del martes 12/10)", "Day of Respect for Cultural Diversity (moved from Tue, Oct 12)"),
        (11, 20, "Día de la Soberanía Nacional (cae sábado; traslado a confirmar)", "National Sovereignty Day (falls on a Saturday; any move to be confirmed)"),
        (12, 8, "Inmaculada Concepción de María", "Immaculate Conception"),
        (12, 25, "Navidad", "Christmas Day")],
        nota_es="Feriados nacionales según la Ley 27.399. Al 14/12/2026 no estaba publicado el decreto de días no laborables con fines turísticos (puentes) de 2027.",
        nota_en="National holidays under Law 27,399. As of Dec 14, 2026 the decree with 2027's extra tourism bridge days had not been published.",
        fuentes=[("Ley 27.399 de feriados nacionales (InfoLEG)", "https://servicios.infoleg.gob.ar/infolegInternet/anexos/280000-284999/281835/norma.htm")]),
    "CL": dict(es="Chile", en="Chile", dias=[
        (1, 1, "Año Nuevo", "New Year's Day"), (3, 26, "Viernes Santo", "Good Friday"), (3, 27, "Sábado Santo", "Holy Saturday"),
        (5, 1, "Día Nacional del Trabajo", "Labor Day"), (5, 21, "Día de las Glorias Navales", "Navy Day"),
        (6, 21, "Día Nacional de los Pueblos Indígenas", "National Indigenous Peoples Day"),
        (6, 28, "San Pedro y San Pablo (se traslada del 29/6)", "Saints Peter and Paul (moved from Jun 29)"),
        (7, 16, "Día de la Virgen del Carmen", "Our Lady of Mount Carmel"), (8, 15, "Asunción de la Virgen", "Assumption Day"),
        (9, 17, "Feriado adicional de Fiestas Patrias (Ley 20.983)", "Extra national holiday (Law 20,983)"),
        (9, 18, "Independencia Nacional", "Independence Day"), (9, 19, "Día de las Glorias del Ejército", "Army Day"),
        (10, 11, "Encuentro de Dos Mundos (se traslada del 12/10)", "Meeting of Two Worlds (moved from Oct 12)"),
        (10, 31, "Día de las Iglesias Evangélicas y Protestantes", "Evangelical and Protestant Churches Day"),
        (11, 1, "Día de Todos los Santos", "All Saints' Day"), (12, 8, "Inmaculada Concepción", "Immaculate Conception"),
        (12, 25, "Navidad", "Christmas Day")],
        nota_es="Feriados nacionales (Leyes 2.977, 19.668, 20.299, 20.983 y 21.357). No incluye feriados regionales.",
        nota_en="National holidays (Laws 2,977, 19,668, 20,299, 20,983 and 21,357). Regional holidays are not included.",
        fuentes=[("Ley 19.668 (BCN Ley Chile)", "https://www.bcn.cl/leychile/navegar?idLey=19668"),
                 ("Ley 20.983 (BCN Ley Chile)", "https://www.bcn.cl/leychile/navegar?idNorma=1098384"),
                 ("Ley 21.357 (BCN Ley Chile)", "https://www.bcn.cl/leychile/navegar?idLey=21357"),
                 ("Ley 20.215 (BCN Ley Chile)", "https://www.bcn.cl/leychile/navegar?idLey=20215")]),
    "CO": dict(es="Colombia", en="Colombia", dias=[
        (1, 1, "Año Nuevo", "New Year's Day"), (1, 11, "Día de los Reyes Magos (se traslada del 6/1)", "Epiphany (moved from Jan 6)"),
        (3, 22, "San José (se traslada del 19/3)", "Saint Joseph's Day (moved from Mar 19)"),
        (3, 25, "Jueves Santo", "Maundy Thursday"), (3, 26, "Viernes Santo", "Good Friday"), (5, 1, "Día del Trabajo", "Labor Day"),
        (5, 10, "Ascensión del Señor (se traslada del 6/5)", "Ascension Day (moved from May 6)"),
        (5, 31, "Corpus Christi (se traslada del 27/5)", "Corpus Christi (moved from May 27)"),
        (6, 7, "Sagrado Corazón de Jesús (se traslada del 4/6)", "Sacred Heart (moved from Jun 4)"),
        (7, 5, "San Pedro y San Pablo (se traslada del 29/6)", "Saints Peter and Paul (moved from Jun 29)"),
        (7, 12, "Nuestra Señora del Rosario de Chiquinquirá (se traslada del 9/7)", "Our Lady of the Rosary of Chiquinquirá (moved from Jul 9)"),
        (7, 20, "Día de la Independencia", "Independence Day"), (8, 7, "Batalla de Boyacá", "Battle of Boyacá"),
        (8, 16, "Asunción de la Virgen (se traslada del 15/8)", "Assumption Day (moved from Aug 15)"),
        (10, 18, "Día de la Diversidad Étnica y Cultural (se traslada del 12/10)", "Day of Ethnic and Cultural Diversity (moved from Oct 12)"),
        (11, 1, "Todos los Santos", "All Saints' Day"),
        (11, 15, "Independencia de Cartagena (se traslada del 11/11)", "Independence of Cartagena (moved from Nov 11)"),
        (12, 8, "Inmaculada Concepción", "Immaculate Conception"), (12, 25, "Navidad", "Christmas Day")],
        nota_es="Festivos según la Ley 51 de 1983 (Ley Emiliani) y la Ley 2578 de 2026. El festivo del 12/7 tiene una demanda en la Corte Constitucional: revisa si sigue vigente.",
        nota_en="Holidays under Law 51 of 1983 (Emiliani Law) and Law 2578 of 2026. The Jul 12 holiday faces a Constitutional Court challenge: check that it still applies.",
        fuentes=[("Ley 51 de 1983 (Secretaría del Senado)", "http://www.secretariasenado.gov.co/senado/basedoc/ley_0051_1983.html"),
                 ("Ley 2578 de 2026 (MinCultura)", "https://normograma.mincultura.gov.co/mincultura/compilacion/docs/pdf/2026/leyes_pdf/LEY-2578-DE-2026.pdf")]),
    "ES": dict(es="España", en="Spain", dias=[
        (1, 1, "Año Nuevo", "New Year's Day"), (1, 6, "Epifanía del Señor", "Epiphany"), (3, 26, "Viernes Santo", "Good Friday"),
        (5, 1, "Fiesta del Trabajo", "Labor Day"), (10, 12, "Fiesta Nacional de España", "National Day of Spain"),
        (11, 1, "Todos los Santos", "All Saints' Day"), (12, 6, "Día de la Constitución Española", "Constitution Day"),
        (12, 8, "Inmaculada Concepción", "Immaculate Conception"), (12, 25, "Natividad del Señor", "Christmas Day")],
        nota_es="Solo las 9 fiestas comunes a todo el país (BOE 13/10/2026). Las fiestas de cada comunidad autónoma y municipio no están incluidas.",
        nota_en="Only the 9 holidays common to the whole country (BOE, Oct 13, 2026). Regional and local holidays are not included.",
        fuentes=[("BOE-A-2026-21254: fiestas laborales 2027", "https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-21254")]),
    "US": dict(es="Estados Unidos", en="United States", dias=[
        (1, 1, "Año Nuevo", "New Year's Day"), (1, 18, "Natalicio de Martin Luther King Jr.", "Birthday of Martin Luther King, Jr."),
        (2, 15, "Día de los Presidentes (Natalicio de Washington)", "Washington's Birthday (Presidents Day)"),
        (5, 31, "Día de los Caídos (Memorial Day)", "Memorial Day"),
        (6, 18, "Juneteenth (se observa del sábado 19/6)", "Juneteenth (observed; falls on Sat, Jun 19)"),
        (7, 5, "Día de la Independencia (se observa del domingo 4/7)", "Independence Day (observed; falls on Sun, Jul 4)"),
        (9, 6, "Día del Trabajo (Labor Day)", "Labor Day"), (10, 11, "Día de Colón (Columbus Day)", "Columbus Day"),
        (11, 11, "Día de los Veteranos", "Veterans Day"), (11, 25, "Día de Acción de Gracias", "Thanksgiving Day"),
        (12, 24, "Navidad (se observa del sábado 25/12)", "Christmas Day (observed; falls on Sat, Dec 25)"),
        (12, 31, "Año Nuevo 2028 (se observa del sábado 1/1/2028)", "New Year's Day 2028 (observed)")],
        nota_es="Feriados federales (5 U.S.C. 6103, calendario de OPM). Cada estado puede tener feriados propios.",
        nota_en="Federal holidays (5 U.S.C. 6103, OPM calendar). States may have their own holidays.",
        fuentes=[("OPM: Federal Holidays", "https://www.opm.gov/policy-data-oversight/pay-leave/federal-holidays/")]),
    "MX": dict(es="México", en="Mexico", dias=[
        (1, 1, "Año Nuevo", "New Year's Day"),
        (2, 1, "Día de la Constitución (primer lunes de febrero)", "Constitution Day (first Monday of February)"),
        (3, 15, "Natalicio de Benito Juárez (tercer lunes de marzo)", "Benito Juárez's Birthday (third Monday of March)"),
        (5, 1, "Día del Trabajo", "Labor Day"), (6, 6, "Jornada electoral federal", "Federal Election Day"),
        (9, 16, "Día de la Independencia", "Independence Day"),
        (11, 15, "Día de la Revolución (tercer lunes de noviembre)", "Revolution Day (third Monday of November)"),
        (12, 25, "Navidad", "Christmas Day")],
        nota_es="Días de descanso obligatorio de la Ley Federal del Trabajo, art. 74. El 6/6/2027 es jornada electoral federal.",
        nota_en="Mandatory rest days under the Federal Labor Law, art. 74. Jun 6, 2027 is a federal election day.",
        fuentes=[("Ley Federal del Trabajo (Cámara de Diputados)", "https://www.diputados.gob.mx/LeyesBiblio/pdf/LFT.pdf"),
                 ("Reforma al art. 74 LFT, DOF 30/09/2024", "https://gaceta.diputados.gob.mx/PDF/66/2024/sep/DOF30sep2024-Art74LeyFedTrabajo.pdf"),
                 ("Calendario electoral federal (TEPJF)", "https://www.te.gob.mx/RepoJED/Calendarios/Calendario_Electoral_Federal.pdf")]),
    "PE": dict(es="Perú", en="Peru", dias=[
        (1, 1, "Año Nuevo", "New Year's Day"), (3, 25, "Jueves Santo", "Maundy Thursday"), (3, 26, "Viernes Santo", "Good Friday"),
        (5, 1, "Día del Trabajo", "Labor Day"), (6, 7, "Batalla de Arica y Día de la Bandera", "Battle of Arica and Flag Day"),
        (6, 29, "San Pedro y San Pablo", "Saints Peter and Paul"), (7, 23, "Día de la Fuerza Aérea del Perú", "Peruvian Air Force Day"),
        (7, 28, "Día de la Independencia", "Independence Day"), (7, 29, "Día de la Gran Parada Militar", "Great Military Parade Day"),
        (8, 6, "Batalla de Junín", "Battle of Junín"), (8, 30, "Santa Rosa de Lima", "Saint Rose of Lima"),
        (10, 8, "Combate de Angamos", "Battle of Angamos"), (11, 1, "Todos los Santos", "All Saints' Day"),
        (12, 8, "Inmaculada Concepción", "Immaculate Conception"), (12, 9, "Batalla de Ayacucho", "Battle of Ayacucho"),
        (12, 25, "Navidad", "Christmas Day")],
        nota_es="Fechas de la ley vigente al 14/12/2026 (D. Leg. 713 y Leyes 31381, 31530, 31788 y 31822). El Gobierno anunció un proyecto para pasar feriados a lunes desde 2027, sin ley aprobada.",
        nota_en="Dates under the law in force on Dec 14, 2026 (Leg. Decree 713 and Laws 31381, 31530, 31788 and 31822). The government announced a bill to move holidays to Mondays from 2027; it has not been passed.",
        fuentes=[("Ley 31530, texto consolidado (Congreso del Perú)", "https://leyes.congreso.gob.pe/Documentos/2021_2026/ADLP/Texto_Consolidado/31530-TXM.pdf"),
                 ("Diario oficial El Peruano (normas legales)", "https://busquedas.elperuano.pe")]),
}
CAL_ORDEN = {"es": ["AR", "CL", "CO", "ES", "US", "MX", "PE"], "en": ["AR", "CL", "CO", "MX", "PE", "ES", "US"]}


def _cal_data(lang):
    out = {}
    for code, p in FERIADOS.items():
        h = {f"2027-{m:02d}-{d:02d}": (es if lang == "es" else en) for m, d, es, en in p["dias"]}
        links = " · ".join(f'<a href="{_e(u)}" rel="noopener" target="_blank">{_e(n)}</a>' for n, u in p["fuentes"])
        out[code] = dict(name=p[lang], h=h, note=_e(p["nota_" + lang]) + " " + links)
    return out


def _paper_sel(L):
    return (f'<label>{L("Papel", "Paper")}<select name="paper"><option value="a4">A4</option>'
            f'<option value="letter">{L("Carta", "Letter")}</option></select></label>')


def _cal_tool(lang):
    es = lang == "es"
    L = (lambda a, b: a if es else b)
    opts = f'<option value="" selected>{L("Sin feriados", "No holidays")}</option>' + "".join(
        f'<option value="{c}">{_e(FERIADOS[c][lang])}</option>' for c in CAL_ORDEN[lang])
    data = _json.dumps(_cal_data(lang), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f"""<div class="tool tool-print" data-tool="cal">
<form autocomplete="off">
<div class="g3">
<label>{L("Feriados de", "Holidays for")}<select name="country">{opts}</select></label>
<label>{L("La semana empieza el", "Week starts on")}<select name="week"><option value="mon">{L("Lunes", "Monday")}</option><option value="sun">{L("Domingo", "Sunday")}</option></select></label>
{_paper_sel(L)}
</div>
<label class="chk"><input type="checkbox" name="months"> {L("Agregar una página por mes (13 páginas en total)", "Add one page per month (13 pages in total)")}</label>
<div class="actions"><button class="btn" type="submit">{L("Imprimir o guardar en PDF", "Print or save as PDF")}</button>
<span class="hint">{L("En el cuadro de impresión elige orientación horizontal y \"Guardar como PDF\" si lo quieres en archivo.", "In the print dialog choose landscape, and \"Save as PDF\" if you want a file.")}</span></div>
</form>
<p class="src" data-o="src" aria-live="polite"></p>
<div class="preview"><div class="print-area" aria-label="{L("Vista previa del calendario 2027", "2027 calendar preview")}"></div></div>
<script type="application/json" class="tool-data">{data}</script>
</div>"""


def _cal_fuentes(lang):
    out = []
    for c in CAL_ORDEN[lang]:
        p = FERIADOS[c]
        out += [(f"{p[lang]}: {n}", u) for n, u in p["fuentes"]]
    return out


def _cal(lang):
    if lang == "es":
        cuerpo = """<h2>Cómo imprimir tu calendario 2027</h2>
<ol>
<li>Elige si quieres ver los feriados de un país o un calendario limpio, <b>sin feriados</b>.</li>
<li>Elige si la semana empieza el lunes o el domingo y el tamaño de papel (A4 o Carta).</li>
<li>Si quieres, marca la opción de páginas por mes: además de la vista anual, se imprime un mes por hoja con casilleros grandes para escribir.</li>
<li>Toca <b>Imprimir o guardar en PDF</b>. En el cuadro de impresión elige orientación horizontal. Para tener el archivo, elige "Guardar como PDF" como impresora.</li>
</ol>
<p>La vista anual entra en una sola hoja horizontal, con los 12 meses y la lista de feriados del país que elegiste abajo.</p>
<h2>Feriados incluidos</h2>
<p>Solo cargamos feriados nacionales de países donde pudimos verificar las fechas de 2027 en fuentes oficiales: Argentina, Chile, Colombia, España, Estados Unidos, México y Perú. Cada país muestra su base legal y el enlace a la fuente debajo de las opciones. Algunos datos pueden cambiar:</p>
<ul>
<li><b>Argentina:</b> los días no laborables con fines turísticos (puentes) de 2027 todavía no se publicaron.</li>
<li><b>Perú:</b> hay un proyecto para pasar feriados a lunes desde 2027 que todavía no es ley.</li>
<li><b>Colombia:</b> el festivo del 12 de julio tiene una demanda en la Corte Constitucional.</li>
<li><b>España y Estados Unidos:</b> solo fiestas nacionales o federales; las de cada comunidad, estado o municipio no están.</li>
</ul>
<p>Si tu país no está, elige "Sin feriados" y márcalos a mano después de imprimir.</p>
<h2>Datos útiles de 2027</h2>
<p>2027 no es bisiesto: tiene 365 días y febrero tiene 28. El 1 de enero cae viernes y el 31 de diciembre también. La Pascua es el 28 de marzo, así que el Jueves Santo es el 25 y el Viernes Santo el 26 de marzo.</p>"""
        faq = [
            ("¿El calendario 2027 para imprimir es gratis?", "<p>Sí. Lo armas en esta página y lo imprimes o guardas en PDF desde tu navegador, sin registrarte.</p>"),
            ("¿Cómo lo guardo en PDF?", "<p>Toca el botón de imprimir y, en el cuadro de impresión, elige \"Guardar como PDF\" (o \"Microsoft Print to PDF\") como impresora y orientación horizontal.</p>"),
            ("¿Puedo empezar la semana el domingo?", "<p>Sí. Elige \"Domingo\" en la opción de inicio de semana y el calendario se reacomoda al instante.</p>"),
            ("¿Por qué mi país no aparece en los feriados?", "<p>Solo incluimos países con fechas 2027 verificadas en fuentes oficiales. Elige \"Sin feriados\" y anótalos a mano.</p>"),
            ("¿Incluye feriados regionales o locales?", "<p>No. Solo feriados nacionales (o federales en Estados Unidos).</p>"),
        ]
        return dict(slug="calendario-2027-para-imprimir", kw="calendario 2027 para imprimir",
                    title="Calendario 2027 para imprimir con feriados por país",
                    desc="Calendario 2027 para imprimir gratis en A4 o Carta: vista anual en una hoja, páginas por mes, semana de lunes o domingo y feriados de tu país.",
                    h1="Calendario 2027 para imprimir",
                    lead="Arma tu calendario 2027 en segundos: elige los feriados de tu país (o ninguno), si la semana empieza el lunes o el domingo, y lo imprimes o guardas en PDF.",
                    tool_html=_cal_tool("es"), cuerpo_html=cuerpo, faq=faq, fuentes=_cal_fuentes("es"), revisado=REVISADO)
    cuerpo = """<h2>How to print your 2027 calendar</h2>
<ol>
<li>Choose a country to show its holidays, or keep a clean calendar with <b>no holidays</b>.</li>
<li>Pick whether weeks start on Monday or Sunday, and your paper size (Letter or A4).</li>
<li>Optionally tick the monthly pages box: besides the year view, you get one month per sheet with big boxes to write in.</li>
<li>Click <b>Print or save as PDF</b>. In the print dialog choose landscape. To keep a file, pick "Save as PDF" as the printer.</li>
</ol>
<p>The year view fits on a single landscape page, with all 12 months and the holiday list for the country you chose underneath.</p>
<h2>Holidays included</h2>
<p>We only include national holidays for countries where we could verify the 2027 dates in official sources: the United States, Mexico, Spain, Argentina, Chile, Colombia and Peru. Each country shows its legal basis and source link under the options. A few dates may still change:</p>
<ul>
<li><b>United States:</b> federal holidays only (OPM calendar). Juneteenth, Independence Day and Christmas fall on weekends in 2027, so the calendar marks the observed weekday.</li>
<li><b>Argentina:</b> 2027's extra tourism bridge days haven't been published yet.</li>
<li><b>Peru:</b> a bill to move holidays to Mondays from 2027 hasn't been passed.</li>
<li><b>Colombia:</b> the July 12 holiday faces a Constitutional Court challenge.</li>
<li><b>Spain:</b> national holidays only; regional and local ones aren't included.</li>
</ul>
<p>If your country isn't listed, choose "No holidays" and mark yours by hand after printing.</p>
<h2>Quick facts about 2027</h2>
<p>2027 isn't a leap year: it has 365 days and February has 28. January 1 falls on a Friday, and so does December 31. Easter Sunday is March 28.</p>"""
    faq = [
        ("Is this 2027 printable calendar free?", "<p>Yes. You build it on this page and print it or save it as a PDF from your browser, no sign-up.</p>"),
        ("How do I save it as a PDF?", "<p>Click the print button and, in the print dialog, choose \"Save as PDF\" (or \"Microsoft Print to PDF\") as the printer and landscape orientation.</p>"),
        ("Can weeks start on Monday?", "<p>Yes. Choose Monday or Sunday in the week start option and the calendar updates instantly.</p>"),
        ("Why isn't my country in the holiday list?", "<p>We only include countries whose 2027 dates we verified in official sources. Choose \"No holidays\" and write yours in.</p>"),
        ("Does it include state or local holidays?", "<p>No. Only national holidays (federal holidays in the US).</p>"),
    ]
    return dict(slug="printable-calendar-2027", kw="printable calendar 2027",
                title="Printable Calendar 2027: Free, With Holidays",
                desc="Free printable 2027 calendar in Letter or A4: year on one page, optional monthly pages, Monday or Sunday start, and holidays for your country.",
                h1="Printable Calendar 2027",
                lead="Build your 2027 calendar in seconds: pick your country's holidays (or none), Monday or Sunday start, then print it or save it as a PDF.",
                tool_html=_cal_tool("en"), cuerpo_html=cuerpo, faq=faq, fuentes=_cal_fuentes("en"), revisado=REVISADO)


# =========================================================================== g) HABIT TRACKER
def _h_tool(lang):
    es = lang == "es"
    L = (lambda a, b: a if es else b)
    meses = (["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]
             if es else ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"])
    mopts = "".join(f'<option value="{i}">{m} 2027</option>' for i, m in enumerate(meses))
    ej = (["Tomar 2 litros de agua", "Leer 20 minutos", "Caminar 30 minutos", "Dormir antes de las 23"] if es
          else ["Drink 8 glasses of water", "Read 20 minutes", "Walk 30 minutes", "In bed by 11 pm"])
    inputs = "".join(
        f'<label><span class="sr">{L("Hábito", "Habit")} {i + 1}</span><input name="habit" maxlength="40" '
        f'placeholder="{L("Hábito", "Habit")} {i + 1}" value="{_e(ej[i]) if i < len(ej) else ""}"></label>' for i in range(10))
    return f"""<div class="tool tool-print" data-tool="habits">
<form autocomplete="off">
<div class="g3">
<label>{L("Mes", "Month")}<select name="month">{mopts}</select></label>
<label>{L("Título (opcional)", "Title (optional)")}<input name="title" maxlength="40" placeholder="{L("Mis hábitos", "My habits")}"></label>
{_paper_sel(L)}
</div>
<fieldset><legend>{L("Tus hábitos (hasta 10)", "Your habits (up to 10)")}</legend><div class="habit-in">{inputs}</div></fieldset>
<div class="actions"><button class="btn" type="submit">{L("Imprimir o guardar en PDF", "Print or save as PDF")}</button>
<span class="hint">{L("Se imprime en una hoja horizontal.", "Prints on one landscape page.")}</span></div>
</form>
<div class="preview"><div class="print-area" aria-label="{L("Vista previa del habit tracker", "Habit tracker preview")}"></div></div>
</div>"""


def _h(lang):
    if lang == "es":
        cuerpo = """<h2>Cómo usar este habit tracker para imprimir</h2>
<ol>
<li>Elige el mes de 2027 que quieres seguir.</li>
<li>Escribe hasta 10 hábitos. Los que dejes vacíos quedan como filas en blanco para completar a mano.</li>
<li>Toca <b>Imprimir o guardar en PDF</b> y elige orientación horizontal. Sale en una sola hoja, con una columna por día y los fines de semana sombreados.</li>
</ol>
<p>Pega la hoja donde la veas todos los días (la heladera, el escritorio o tu agenda) y marca una casilla cada vez que cumples un hábito.</p>
<h2>Cómo elegir hábitos que sí vas a cumplir</h2>
<ul>
<li><b>Empieza con pocos.</b> Tres o cuatro hábitos bien cumplidos valen más que diez abandonados en la segunda semana.</li>
<li><b>Hazlos concretos y medibles.</b> "Leer 20 minutos" se puede marcar; "leer más" no.</li>
<li><b>Hazlos pequeños.</b> Si un día cuesta, que la versión mínima sea tan fácil que no haya excusa: una página, cinco minutos, un vaso de agua.</li>
<li><b>Ancla cada hábito a algo que ya haces.</b> Por ejemplo: después del café, escribo tres prioridades del día.</li>
</ul>
<h2>Qué hacer cuando fallas un día</h2>
<p>Deja la casilla vacía y sigue. Lo que cuenta es el patrón del mes, no la racha perfecta. Una regla útil es no fallar dos días seguidos. Al final del mes, mira qué hábitos completaste más del 80 % de los días: esos ya están instalados y puedes sumar uno nuevo. Los que quedaron por debajo del 50 % quizá necesiten una versión más pequeña.</p>
<h2>Ideas de hábitos</h2>
<p>Tomar agua, caminar, estirar, meditar cinco minutos, leer, dormir a la misma hora, no usar el celular en la cama, cocinar en casa, anotar los gastos del día, estudiar un idioma, escribir un diario o agradecer tres cosas antes de dormir.</p>"""
        faq = [
            ("¿El habit tracker para imprimir es gratis?", "<p>Sí. Escribes tus hábitos, eliges el mes y lo imprimes o guardas en PDF desde tu navegador, sin registrarte.</p>"),
            ("¿Cuántos hábitos puedo poner?", "<p>Hasta 10 por hoja. Si quieres seguir más, imprime una segunda hoja con otros hábitos.</p>"),
            ("¿Sirve para cualquier mes?", "<p>Sí, para cualquier mes de 2027. Cada hoja tiene la cantidad de días justa y los fines de semana marcados.</p>"),
            ("¿Cómo lo guardo en PDF?", "<p>Toca el botón de imprimir y elige \"Guardar como PDF\" como impresora, con orientación horizontal.</p>"),
            ("¿Se guardan mis hábitos?", "<p>No. Todo pasa en tu navegador; si cierras la página, se borran.</p>"),
        ]
        return dict(slug="habit-tracker-para-imprimir", kw="habit tracker para imprimir",
                    title="Habit tracker para imprimir gratis: 2027 por mes",
                    desc="Habit tracker para imprimir gratis: elige el mes de 2027, escribe hasta 10 hábitos y descarga una hoja horizontal en A4 o Carta para marcar cada día.",
                    h1="Habit tracker para imprimir",
                    lead="Escribe hasta 10 hábitos, elige el mes de 2027 y lo imprimes en una hoja con una casilla por día. Gratis, sin registrarte.",
                    tool_html=_h_tool("es"), cuerpo_html=cuerpo, faq=faq, fuentes=[], revisado=REVISADO)
    cuerpo = """<h2>How to use this printable habit tracker</h2>
<ol>
<li>Pick the 2027 month you want to track.</li>
<li>Type up to 10 habits. Any you leave empty print as blank rows to fill in by hand.</li>
<li>Click <b>Print or save as PDF</b> and choose landscape. It fits on one page, with a column for each day and weekends shaded.</li>
</ol>
<p>Put the sheet somewhere you'll see it every day (the fridge, your desk or your planner) and tick a box each time you complete a habit.</p>
<h2>How to pick habits you'll actually keep</h2>
<ul>
<li><b>Start small.</b> Three or four habits done well beat ten abandoned in week two.</li>
<li><b>Make them specific and measurable.</b> "Read 20 minutes" can be ticked off; "read more" can't.</li>
<li><b>Keep the minimum tiny.</b> On hard days, the smallest version should be too easy to skip: one page, five minutes, one glass of water.</li>
<li><b>Stack each habit on something you already do.</b> For example: after my morning coffee, I write down three priorities.</li>
</ul>
<h2>What to do when you miss a day</h2>
<p>Leave the box empty and keep going. The monthly pattern matters more than a perfect streak. A useful rule is never to miss twice in a row. At the end of the month, look at which habits you hit on more than 80% of days: those are sticking, so you can add a new one. Anything under 50% probably needs a smaller version.</p>
<h2>Habit ideas</h2>
<p>Drink water, walk, stretch, meditate for five minutes, read, keep a regular bedtime, no phone in bed, cook at home, log your spending, practice a language, journal, or write down three things you're grateful for before sleep.</p>"""
    faq = [
        ("Is this printable habit tracker free?", "<p>Yes. Type your habits, pick the month and print it or save it as a PDF from your browser, no sign-up.</p>"),
        ("How many habits can I track?", "<p>Up to 10 per sheet. To track more, print a second sheet with other habits.</p>"),
        ("Does it work for any month?", "<p>Yes, any month of 2027. Each sheet has the right number of days with weekends marked.</p>"),
        ("How do I save it as a PDF?", "<p>Click the print button and choose \"Save as PDF\" as the printer, in landscape.</p>"),
        ("Are my habits saved?", "<p>No. Everything happens in your browser; close the page and they're gone.</p>"),
    ]
    return dict(slug="printable-habit-tracker", kw="habit tracker printable",
                title="Printable Habit Tracker 2027: Free Monthly PDF",
                desc="Free printable habit tracker: pick a 2027 month, type up to 10 habits and print a one-page landscape grid in Letter or A4 to tick off every day.",
                h1="Printable Habit Tracker",
                lead="Type up to 10 habits, pick a 2027 month and print a one-page grid with a box for every day. Free, no sign-up.",
                tool_html=_h_tool("en"), cuerpo_html=cuerpo, faq=faq, fuentes=[], revisado=REVISADO)


# =========================================================================== g) DEBT PAYOFF (T61)
def _d_row(L, name="", bal="", apr="", mn=""):
    v = lambda x: f' value="{x}"' if x != "" else ""
    return f"""<div class="debt-row">
<label class="dn">{L("Deuda", "Debt")}<input name="dname" type="text" maxlength="40" placeholder="{L("Tarjeta Visa", "Visa card")}"{v(name)}></label>
<label>{L("Saldo", "Balance")}<input name="dbal" type="number" inputmode="decimal" min="0" step="any"{v(bal)}></label>
<label>{L("Tasa anual %", "APR %")}<input name="dapr" type="number" inputmode="decimal" min="0" step="any"{v(apr)}></label>
<label>{L("Pago mínimo", "Min. payment")}<input name="dmin" type="number" inputmode="decimal" min="0" step="any"{v(mn)}></label>
<button type="button" data-del aria-label="{L("Quitar deuda", "Remove debt")}">×</button></div>"""


def _d_tool(lang):
    es = lang == "es"
    L = (lambda a, b: a if es else b)
    ej = [(L("Tarjeta de crédito", "Credit card"), 3000, 60, 90), (L("Préstamo personal", "Personal loan"), 5000, 35, 180), (L("Celular en cuotas", "Phone plan"), 600, 0, 50)]
    return f"""<div class="tool" data-tool="debt">
<form autocomplete="off">
<fieldset><legend>{L("Tus deudas (hasta 10)", "Your debts (up to 10)")}</legend>
<div class="debts">{"".join(_d_row(L, *x) for x in ej)}</div>
<template>{_d_row(L)}</template>
<div class="actions"><button type="button" class="btn ghost" data-add>+ {L("Agregar deuda", "Add a debt")}</button></div>
</fieldset>
<label>{L("Cuánto puedes pagar por mes en total", "Total you can pay each month")}<input name="budget" type="number" inputmode="decimal" min="0" step="any" value="500"><small>{L("Incluye los mínimos. Lo que sobra va a la deuda objetivo.", "Includes the minimums. The rest goes to the target debt.")}</small></label>
</form>
<div class="out" aria-live="polite">
<p class="dmsg"></p>
<div class="dres">
<div>{L("Fecha libre de deudas", "Debt-free date")}</div>
<div class="res" data-o="big"></div><div class="sub" data-o="detail"></div>
<table class="tbl"><thead><tr><th></th><th class="n">{L("Libre en", "Debt-free")}</th><th class="n">{L("Intereses", "Interest")}</th></tr></thead><tbody>
<tr><td>{L("Bola de nieve", "Snowball")}</td><td class="n" data-o="s-date"></td><td class="n" data-o="s-int"></td></tr>
<tr><td>{L("Avalancha", "Avalanche")}</td><td class="n" data-o="a-date"></td><td class="n" data-o="a-int"></td></tr>
<tr><td>{L("Solo mínimos", "Minimums only")}</td><td class="n" data-o="m-date"></td><td class="n" data-o="m-int"></td></tr>
</tbody></table>
<p class="row hl" data-o="save"></p><p class="sub" data-o="vsmin"></p>
<div class="dchart"></div>
<div class="legend"><span><b class="ls"></b>{L("Bola de nieve", "Snowball")}</span><span><b class="la"></b>{L("Avalancha", "Avalanche")}</span><span><b class="lm"></b>{L("Solo mínimos", "Minimums only")}</span></div>
<div><b>{L("Orden de pago (método más barato)", "Payoff order (cheapest method)")}</b><ol class="dorder"></ol></div>
</div>
<p class="note">{L("Interés mensual = tasa anual ÷ 12, pagos al final de cada mes, tasas fijas. Cálculo en tu navegador: no se guarda nada.", "Monthly interest = APR ÷ 12, payments at the end of each month, fixed rates. Calculated in your browser: nothing is saved.")}</p>
</div></div>"""


def _d(lang):
    if lang == "es":
        cuerpo = """<h2>Bola de nieve o avalancha: cuál conviene</h2>
<p>Los dos métodos pagan el mínimo de todas tus deudas y ponen todo lo que sobra en una sola, la <b>deuda objetivo</b>. Cuando la terminas, lo que pagabas en ella pasa a la siguiente: el pago crece como una bola de nieve. Cambia solo el orden.</p>
<ul>
<li><b>Bola de nieve:</b> primero la deuda con el saldo más chico. Cierras deudas rápido y eso motiva a seguir.</li>
<li><b>Avalancha:</b> primero la deuda con la tasa más alta. Matemáticamente pagas menos intereses y casi siempre terminas antes.</li>
</ul>
<p>La calculadora simula los dos métodos mes a mes y te muestra cuál te sale más barato con tus números. Si la diferencia es chica, elige bola de nieve: terminar es más importante que ahorrar unos pesos.</p>
<h2>Cómo salir de deudas en 2027, paso a paso</h2>
<ol>
<li>Haz la lista completa: tarjetas, préstamos, cuotas, lo que le debes a la familia. Saldo, tasa anual y pago mínimo de cada una.</li>
<li>Define un monto mensual fijo para deudas, mayor que la suma de los mínimos, y págalo el día que cobras.</li>
<li>Deja de usar la tarjeta que estás pagando. Si no, la bola de nieve nunca baja.</li>
<li>Arma un fondo chico de emergencia para no volver a endeudarte con el primer imprevisto.</li>
<li>Todo ingreso extra (aguinaldo, bono, devolución) va a la deuda objetivo.</li>
</ol>
<h2>Ejemplo</h2>
<p>Tarjeta de 3.000 al 60 % anual (mínimo 90), préstamo de 5.000 al 35 % (mínimo 180) y celular en cuotas de 600 sin interés (50 por mes), pagando 500 por mes en total. Con avalancha quedas libre en 26 meses y pagas unos 4.370 de intereses; con bola de nieve, 27 meses y unos 4.690. Pagando solo los mínimos la tarjeta nunca baja: su interés (150 por mes) es mayor que el mínimo.</p>"""
        faq = [
            ("¿Qué tasa pongo para la tarjeta de crédito?", "<p>La tasa nominal anual (TNA) que figura en tu resumen. Si solo tienes la tasa mensual, multiplícala por 12.</p>"),
            ("¿Qué pasa si mi pago no alcanza para los mínimos?", "<p>La calculadora te avisa. Primero hay que llegar a cubrir todos los mínimos; si no se puede, conviene hablar con el banco para refinanciar.</p>"),
            ("¿Sirve para cualquier moneda?", "<p>Sí. Escribe los montos en tu moneda; el cálculo es el mismo.</p>"),
            ("¿Incluye la inflación?", "<p>No. Usa tasas fijas. Con inflación alta, una deuda en pesos a tasa fija pesa menos con el tiempo; las deudas a tasa variable conviene recalcularlas cada mes.</p>"),
            ("¿Se guardan mis datos?", "<p>No. Todo se calcula en tu navegador.</p>"),
        ]
        return dict(slug="calculadora-salir-de-deudas", kw="calculadora para salir de deudas",
                    title="Calculadora para salir de deudas: bola de nieve vs avalancha",
                    desc="Calculadora gratis para salir de deudas: carga tus deudas, tasas y pago mensual y ve tu fecha libre de deudas, intereses ahorrados y orden de pago.",
                    h1="Calculadora para salir de deudas (bola de nieve vs. avalancha)",
                    lead="Carga tus deudas, la tasa y cuánto puedes pagar por mes: ves en qué mes quedas libre, cuántos intereses ahorras y qué deuda pagar primero.",
                    tool_html=_d_tool("es"), cuerpo_html=cuerpo, faq=faq, fuentes=[], revisado="2026-12-17")
    cuerpo = """<h2>Snowball vs. avalanche: which is better?</h2>
<p>Both methods pay the minimum on every debt and put everything left over into one <b>target debt</b>. When it's gone, what you were paying on it rolls into the next one, so the payment grows like a snowball. Only the order changes.</p>
<ul>
<li><b>Debt snowball:</b> smallest balance first. You close debts fast, which keeps you motivated.</li>
<li><b>Debt avalanche:</b> highest interest rate first. Mathematically you pay less interest and usually finish sooner.</li>
</ul>
<p>The calculator simulates both month by month and shows which one is cheaper with your numbers. If the gap is small, pick the snowball: finishing matters more than saving a few dollars.</p>
<h2>How to get out of debt in 2027, step by step</h2>
<ol>
<li>List every debt: cards, loans, buy-now-pay-later, money owed to family. Balance, APR and minimum payment for each.</li>
<li>Pick a fixed monthly amount for debt, higher than the sum of the minimums, and pay it on payday.</li>
<li>Stop using the card you're paying off, or the snowball never shrinks.</li>
<li>Build a small emergency fund so the next surprise doesn't go on a card.</li>
<li>Send every windfall (tax refund, bonus) to the target debt.</li>
</ol>
<h2>Example</h2>
<p>A $3,000 credit card at 60% APR (minimum $90), a $5,000 loan at 35% (minimum $180) and a $600 0% phone plan ($50 a month), paying $500 a month in total. Avalanche makes you debt-free in 26 months with about $4,370 of interest; snowball takes 27 months and about $4,690. Paying only minimums the card never goes down: its interest ($150 a month) is more than the minimum.</p>"""
    faq = [
        ("What APR should I enter?", "<p>The annual percentage rate on your statement. If you only have a monthly rate, multiply it by 12.</p>"),
        ("What if my payment doesn't cover the minimums?", "<p>The calculator tells you. You need to cover every minimum first; if you can't, ask your lender about a hardship plan or consolidation.</p>"),
        ("Does it work in any currency?", "<p>Yes. Type amounts in your currency; the math is the same.</p>"),
        ("Is the debt avalanche always cheaper?", "<p>It never costs more interest than the snowball, but the gap is often small. When rates are similar, the snowball's quick wins can be worth it.</p>"),
        ("Is my data saved?", "<p>No. Everything is calculated in your browser.</p>"),
    ]
    return dict(slug="debt-payoff-calculator", kw="debt payoff calculator snowball vs avalanche",
                title="Debt Payoff Calculator: Snowball vs Avalanche (Free)",
                desc="Free debt payoff calculator, snowball vs avalanche: enter your debts, APRs and monthly payment to see your debt-free date, interest saved and payoff order.",
                h1="Debt Payoff Calculator: Snowball vs Avalanche",
                lead="Enter your debts, APRs and what you can pay each month to see your debt-free date, the interest you save and which debt to pay first.",
                tool_html=_d_tool("en"), cuerpo_html=cuerpo, faq=faq, fuentes=[], revisado="2026-12-17")


# =========================================================================== list
def _tool(id_, producto, fn):
    return dict(id=id_, producto=producto, es=fn("es"), en=fn("en"))


HERRAMIENTAS = [
    _tool("etsy", {"es": "etsy", "en": "etsy"}, _etsy),
    _tool("ml", {"es": "ml", "en": "ml"}, _ml),
    _tool("amazon", {"es": "ml", "en": "etsy"}, _amazon),
    _tool("b503020", {"es": "presupuesto", "en": "goals"}, _b),
    _tool("debt", {"es": "deudas", "en": "debt"}, _d),
    _tool("savings", {"es": "presupuesto", "en": "goals"}, _s),
    _tool("cal", {"es": "planner", "en": "planner"}, _cal),
    _tool("habits", {"es": "goals", "en": "goals"}, _h),
]


# =========================================================================== self-check
def _check():
    errs = []
    voseo = _re.compile(r"\b(calcula|elige|puedes|tienes|quieres|sabes|vos|carga|mira|fíjate|prueba|escribe|toca|usa|"
                        r"anota|marca|imprime|guarda|empieza|haz|pon|pagas|cobras|vendes|ganas|gastas|ofreces|"
                        r"necesitas|llegas|recibes|eliges|sos)\b", _re.I)
    for t in HERRAMIENTAS:
        for lang in ("es", "en"):
            d = t[lang]
            for k in ("slug", "title", "desc", "h1", "kw", "lead", "tool_html", "cuerpo_html", "faq", "fuentes", "revisado"):
                if k not in d:
                    errs.append(f"{t['id']}/{lang}: missing {k}")
            if len(d["title"]) > 60:
                errs.append(f"{t['id']}/{lang}: title {len(d['title'])} chars")
            if len(d["desc"]) > 155:
                errs.append(f"{t['id']}/{lang}: desc {len(d['desc'])} chars")
            if f'data-tool="{t["id"]}"' not in d["tool_html"]:
                errs.append(f"{t['id']}/{lang}: data-tool attribute")
            if "<h1" in d["tool_html"] + d["cuerpo_html"]:
                errs.append(f"{t['id']}/{lang}: contains h1")
            words = len(_re.sub(r"<[^>]+>", " ", _re.sub(r"<table.*?</table>", " ", d["cuerpo_html"], flags=_re.S)).split())
            if not 250 <= words <= 520:
                errs.append(f"{t['id']}/{lang}: body {words} words")
            if not 4 <= len(d["faq"]) <= 6:
                errs.append(f"{t['id']}/{lang}: {len(d['faq'])} faq")
            if lang == "es":
                txt = " ".join([d["title"], d["desc"], d["h1"], d["lead"], d["tool_html"], d["cuerpo_html"]] +
                               [q + " " + a for q, a in d["faq"]])
                for m in voseo.finditer(txt):
                    errs.append(f"{t['id']}/es: voseo '{m.group(0)}'")
            print(f"{t['id']:8} {lang} /{'herramientas' if lang == 'es' else 'en/tools'}/{d['slug']}/  "
                  f"title={len(d['title'])} desc={len(d['desc'])} words={words}")
    slugs = [t[l]["slug"] for t in HERRAMIENTAS for l in ("es", "en")]
    if len(set(slugs)) != len(slugs):
        errs.append("duplicate slugs")
    # holiday sanity: valid 2027 dates, unique, and "moved to Monday" entries really are Mondays
    for code, p in FERIADOS.items():
        seen = set()
        for m, d, es, en in p["dias"]:
            day = _dt.date(2027, m, d)
            if day in seen:
                errs.append(f"{code}: duplicate {day}")
            seen.add(day)
            if ("se traslada" in es or "lunes de" in es) and code in ("AR", "CO", "CL", "MX") and day.weekday() != 0:
                errs.append(f"{code}: {day} '{es}' is not a Monday")
    print("\n".join(errs) if errs else "OK: all checks passed")
    return not errs


if __name__ == "__main__":
    import sys
    sys.exit(0 if _check() else 1)
