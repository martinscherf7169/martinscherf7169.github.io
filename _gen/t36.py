"""T36: páginas por tema (es/en) con calculadora o ejemplo resuelto, tabla, FAQ (FAQPage), breadcrumbs,
3 enlaces internos y botón al checkout. Grupos y hubs:
  Etsy por país            /tarifas-etsy-por-pais/<x>/        /en/etsy-fees-by-country/<x>/
  Presupuesto por situación /presupuesto-por-situacion/<x>/   /en/budget-by-situation/<x>/
  Metas y hábitos 2027      /metas-y-habitos-2027/<x>/        /en/2027-goals-and-habits/<x>/
  Planner 2027 por uso      /planner-2027-por-uso/<x>/        /en/2027-planner-by-use/<x>/
Mercado Libre México por categoría: NO se publica. El % por categoría solo se ve con sesión iniciada
(mercadolibre.com.mx/landing/costos-de-venta) y la API listing_prices responde 403; regla: sin tarifa verificada no hay página.
Los números de los ejemplos se calculan aquí, no se escriben a mano. Se llama desde build.py: t36.construir(build)."""
import calendar
import datetime as dt
import html

from herramientas import ETSY_PAISES, ETSY_FUENTES, _etsy_tool, REVISADO as ETSY_REV

E = html.escape
FECHA = "2026-12-16"


# ------------------------------------------------------------------ formato
def nf(v, lang, d=0):
    s = f"{v:,.{d}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".") if lang == "es" else s


def pct(v, lang):
    s = ("%g" % v)
    return s.replace(".", ",") + " %" if lang == "es" else s + "%"


def tabla(cab, filas, num=()):
    th = "".join(f'<th{" class=n" if i in num else ""}>{c}</th>' for i, c in enumerate(cab))
    tb = "".join("<tr>" + "".join(f'<td{" class=n" if i in num else ""}>{c}</td>' for i, c in enumerate(f)) + "</tr>" for f in filas)
    return f'<div class="tblw"><table><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>'


def L(lang, es, en):
    return es if lang == "es" else en


# ------------------------------------------------------------------ herramientas
def tool_reparto(lang, ingreso, filas, titulo):
    rows = "".join(f'<tr data-row><td>{E(n)}</td><td class="n"><input type="number" inputmode="decimal" min="0" max="100" step="any" value="{p:g}" aria-label="% {E(n)}" style="width:5.5em"></td><td class="n" data-c="m"></td><td class="n" data-c="s"></td></tr>' for n, p in filas)
    return f"""<div class="tool" data-tool="t36" data-t36="reparto"><form autocomplete="off" onsubmit="return false">
<label>{L(lang, "Ingreso mensual neto (en tu moneda)", "Monthly take-home income (any currency)")}<input name="income" type="number" inputmode="decimal" min="0" step="any" value="{ingreso:g}">
<small>{L(lang, "Cambia los porcentajes de la tabla para ajustarla a tu caso.", "Edit the percentages in the table to fit your case.")}</small></label>
</form><div class="out" aria-live="polite"><div>{E(titulo)}</div>
<table class="tbl"><thead><tr><th>{L(lang, "Categoría", "Category")}</th><th class="n">%</th><th class="n">{L(lang, "Al mes", "Per month")}</th><th class="n">{L(lang, "A la semana", "Per week")}</th></tr></thead><tbody>{rows}</tbody></table>
<div class="row"><span>{L(lang, "Total asignado", "Total assigned")}</span><b data-o="pct"></b></div>
<div class="row"><span>{L(lang, "Sin asignar", "Unassigned")}</span><b data-o="left"></b></div>
<p class="warn" data-warn hidden>{L(lang, "Los porcentajes no suman 100 %.", "Percentages don't add up to 100%.")}</p>
<p class="note">{L(lang, "Semana = mes ÷ 4,33. Cálculo en tu navegador: no guardamos lo que escribes.", "Week = month ÷ 4.33. Runs in your browser: we don't store what you type.")}</p></div></div>"""


def tool_meta(lang, meta, meses, hecho, unidad, titulo, dec=0):
    return f"""<div class="tool" data-tool="t36" data-t36="meta" data-dec="{dec}"><form autocomplete="off" onsubmit="return false">
<label>{L(lang, "Meta total", "Total goal")} ({E(unidad)})<input name="goal" type="number" inputmode="decimal" min="0" step="any" value="{meta:g}"></label>
<div class="g2"><label>{L(lang, "Ya tienes o llevas", "Already done or saved")}<input name="done" type="number" inputmode="decimal" min="0" step="any" value="{hecho:g}"></label>
<label>{L(lang, "Meses para lograrlo", "Months to get there")}<input name="months" type="number" inputmode="numeric" min="1" max="120" step="1" value="{meses}"></label></div>
</form><div class="out" aria-live="polite"><div>{E(titulo)}</div><div class="res" data-o="month"></div><div class="sub">{L(lang, "por mes", "per month")} ({E(unidad)})</div>
<div class="row"><span>{L(lang, "Te falta", "Still to go")}</span><b data-o="left"></b></div>
<div class="row"><span>{L(lang, "Por semana", "Per week")}</span><b data-o="week"></b></div>
<div class="row"><span>{L(lang, "Por día", "Per day")}</span><b data-o="day"></b></div>
<p class="note">{L(lang, "Mes = 30,4 días; semana = mes ÷ 4,33. Cálculo en tu navegador.", "Month = 30.4 days; week = month ÷ 4.33. Runs in your browser.")}</p></div></div>"""


def tool_bola(lang, deudas, extra):
    rows = "".join(f'<tr data-debt><td>{E(n)}</td><td><input type="number" inputmode="decimal" min="0" step="any" value="{b:g}" aria-label="{E(n)}" style="width:6em"></td><td><input type="number" inputmode="decimal" min="0" step="any" value="{r:g}" aria-label="%" style="width:4.5em"></td><td><input type="number" inputmode="decimal" min="0" step="any" value="{m:g}" aria-label="min" style="width:5em"></td></tr>' for n, b, r, m in deudas)
    return f"""<div class="tool" data-tool="t36" data-t36="bola"><form autocomplete="off" onsubmit="return false">
<table class="tbl"><thead><tr><th>{L(lang, "Deuda", "Debt")}</th><th>{L(lang, "Saldo", "Balance")}</th><th>{L(lang, "Tasa anual %", "APR %")}</th><th>{L(lang, "Pago mínimo", "Min. payment")}</th></tr></thead><tbody>{rows}</tbody></table>
<label>{L(lang, "Dinero extra por mes para deudas", "Extra money per month for debt")}<input name="extra" type="number" inputmode="decimal" min="0" step="any" value="{extra:g}"></label>
</form><div class="out" aria-live="polite"><div>{L(lang, "Comparación de métodos", "Method comparison")}</div>
<table class="tbl"><thead><tr><th></th><th class="n">{L(lang, "Tiempo", "Time")}</th><th class="n">{L(lang, "Intereses pagados", "Interest paid")}</th></tr></thead><tbody>
<tr><td>{L(lang, "Bola de nieve (saldo menor primero)", "Snowball (smallest balance first)")}</td><td class="n" data-o="bola-m"></td><td class="n" data-o="bola-i"></td></tr>
<tr><td>{L(lang, "Avalancha (tasa mayor primero)", "Avalanche (highest rate first)")}</td><td class="n" data-o="avalancha-m"></td><td class="n" data-o="avalancha-i"></td></tr></tbody></table>
<p class="note">{L(lang, "Interés mensual = tasa anual ÷ 12. Al saldar una deuda, su pago mínimo pasa a la siguiente. Estimación: no incluye comisiones ni seguros.", "Monthly interest = APR ÷ 12. When a debt is paid off, its minimum rolls into the next one. Estimate: excludes fees and insurance.")}</p></div></div>"""


def tool_dias(lang, desde, hasta):
    return f"""<div class="tool" data-tool="t36" data-t36="dias"><form autocomplete="off" onsubmit="return false"><div class="g2">
<label>{L(lang, "Desde", "From")}<input name="from" type="date" value="{desde}"></label><label>{L(lang, "Hasta (incluido)", "To (inclusive)")}<input name="to" type="date" value="{hasta}"></label></div>
<small>{L(lang, "No descuenta feriados: réstalos a mano o usa el calendario 2027 con festivos.", "Holidays are not subtracted: take them out by hand or use the 2027 calendar with holidays.")}</small></form>
<div class="out" aria-live="polite"><div>{L(lang, "Días hábiles (lunes a viernes)", "Weekdays (Monday to Friday)")}</div><div class="res" data-o="hab"></div>
<div class="row"><span>{L(lang, "Días de fin de semana", "Weekend days")}</span><b data-o="fin"></b></div>
<div class="row"><span>{L(lang, "Semanas", "Weeks")}</span><b data-o="sem"></b></div></div></div>"""


# ------------------------------------------------------------------ simulación de deudas (igual que t36.js)
def simular(deudas, extra, orden):
    ds = [dict(b=b, r=r / 1200, m=m) for _, b, r, m in deudas if b > 0]
    meses, interes, pres = 0, 0.0, sum(x["m"] for x in ds) + extra
    orden_pago = []
    while any(x["b"] > 0.005 for x in ds) and meses < 600:
        meses += 1
        for x in ds:
            if x["b"] > 0:
                i = x["b"] * x["r"]
                interes += i
                x["b"] += i
        libre = pres
        for x in ds:
            if x["b"] > 0:
                p = min(x["m"], x["b"])
                x["b"] -= p
                libre -= p
        vivas = [x for x in ds if x["b"] > 0.005]
        vivas.sort(key=(lambda x: x["b"]) if orden == "bola" else (lambda x: -x["r"]))
        for x in vivas:
            p = min(libre, x["b"])
            x["b"] -= p
            libre -= p
        for idx, x in enumerate(ds):
            if x["b"] <= 0.005 and idx not in [o[0] for o in orden_pago]:
                orden_pago.append((idx, meses))
    return meses, interes, orden_pago


# =========================================================================== 1) ETSY POR PAÍS
ETSY_SEL = {   # slug es, slug en, VAT/IVA sobre tarifas (UK/UE, tasa general), ejemplo precio, envío, costo, etiqueta, nota es, nota en, ¿página en español?
    "US": ("estados-unidos", "united-states", 0, 25, 6, 8, 5.5,
           "Si tu cuenta bancaria está en Estados Unidos no hay tarifa regulatoria ni IVA sobre tarifas. Etsy sí cobra impuesto de venta al comprador en casi todos los estados, y el procesamiento de pagos se calcula sobre el total con ese impuesto incluido.",
           "With a US bank account there's no regulatory operating fee and no VAT on fees. Etsy does collect sales tax from buyers in almost every state, and payment processing is charged on the total including that tax.", True),
    "CA": ("canada", "canada", 0, 32, 9, 10, 8,
           "Canadá tiene dos tarifas de procesamiento: 3 % + 0,25 CAD en pedidos de Canadá o Estados Unidos y 4 % + 0,25 CAD en el resto. Además pagas una tarifa regulatoria de 0,50 %.",
           "Canada has two processing rates: 3% + CA$0.25 on orders from Canada or the US and 4% + CA$0.25 on everything else. You also pay a 0.50% regulatory operating fee.", False),
    "GB": ("reino-unido", "united-kingdom", 20, 20, 4, 6, 3.5,
           "En el Reino Unido el procesamiento es 4 % + 0,20 GBP, la tarifa regulatoria es 0,48 % y Etsy cobra IVA (20 %) sobre sus tarifas si no tienes un número de IVA válido cargado.",
           "In the UK processing is 4% + £0.20, the regulatory operating fee is 0.48%, and Etsy charges 20% VAT on its fees unless you have a valid VAT number on file.", False),
    "AU": ("australia", "australia", 0, 35, 10, 12, 9,
           "En Australia el procesamiento cambia según el destino: 3 % + 0,25 AUD en pedidos nacionales y 4 % + 0,25 AUD en internacionales. No hay tarifa regulatoria.",
           "In Australia processing depends on where the order goes: 3% + A$0.25 domestic and 4% + A$0.25 international. There's no regulatory operating fee.", False),
    "NZ": ("nueva-zelanda", "new-zealand", 0, 38, 10, 13, 9,
           "En Nueva Zelanda el procesamiento es 3 % + 0,30 NZD en pedidos nacionales y 4 % + 0,30 NZD en internacionales. No hay tarifa regulatoria.",
           "In New Zealand processing is 3% + NZ$0.30 on domestic orders and 4% + NZ$0.30 on international ones. There's no regulatory operating fee.", False),
    "DE": ("alemania", "germany", 19, 22, 5, 7, 4.5,
           "En Alemania el procesamiento es 4 % + 0,30 EUR y no hay tarifa regulatoria. Etsy cobra IVA (19 %) sobre sus tarifas si no tienes un número de IVA válido.",
           "In Germany processing is 4% + €0.30 and there's no regulatory operating fee. Etsy charges 19% VAT on its fees unless you have a valid VAT number.", False),
    "FR": ("francia", "france", 20, 22, 5, 7, 4.5,
           "Francia tiene la tarifa regulatoria más alta de la zona euro en Etsy: 1,14 %, además de 4 % + 0,30 EUR de procesamiento e IVA (20 %) sobre las tarifas.",
           "France has the highest regulatory operating fee in the eurozone on Etsy: 1.14%, on top of 4% + €0.30 processing and 20% VAT on fees.", False),
    "ES": ("espana", "spain", 21, 22, 5, 7, 4.5,
           "En España pagas 4 % + 0,30 EUR de procesamiento, 0,88 % de tarifa regulatoria e IVA (21 %) sobre las tarifas de Etsy si no tienes un NIF-IVA válido cargado.",
           "In Spain you pay 4% + €0.30 processing, a 0.88% regulatory operating fee and 21% VAT on Etsy's fees unless you have a valid VAT number.", True),
    "IT": ("italia", "italy", 22, 22, 5, 7, 4.5,
           "En Italia el procesamiento es 4 % + 0,30 EUR, la tarifa regulatoria 0,80 % y el IVA sobre tarifas 22 %, el más alto de los países de esta lista.",
           "In Italy processing is 4% + €0.30, the regulatory operating fee is 0.80% and VAT on fees is 22%, the highest of the countries on this list.", False),
    "IN": ("india", "india", 0, 1500, 250, 500, 200,
           "En India el procesamiento es 5 % + 25 INR, el porcentaje más alto de la tabla, y la tarifa regulatoria es 0,05 %.",
           "In India processing is 5% + ₹25, the highest percentage in the table, and the regulatory operating fee is 0.05%.", False),
    "MX": ("mexico", "mexico", 0, 450, 120, 150, 110,
           "En México el procesamiento es 4,5 % + 8 MXN y no hay tarifa regulatoria. La tarifa de publicación sigue siendo USD 0,20, que Etsy convierte a pesos.",
           "In Mexico processing is 4.5% + MX$8 and there's no regulatory operating fee. The listing fee is still $0.20, converted to pesos by Etsy.", True),
}
PAIS = {c: (ne, nen, cur, p, fl, r) for c, ne, nen, cur, p, fl, r in ETSY_PAISES}


def etsy_calc(c, precio, envio, vat, intl=False):
    _, _, cur, p, fl, r = PAIS[c + "i" if intl and c + "i" in PAIS else c]
    total = precio + envio
    tr, pr, rg = total * 0.065, total * p / 100 + fl, total * r / 100
    iva = (tr + pr + rg) * vat / 100
    return dict(total=total, tr=tr, pr=pr, rg=rg, iva=iva, fees=tr + pr + rg + iva)


def etsy_precio_margen(c, envio, costo, etiqueta, vat, margen):
    _, _, cur, p, fl, r = PAIS[c]
    k = (0.065 + p / 100 + r / 100) * (1 + vat / 100)
    total = (fl * (1 + vat / 100) + costo + etiqueta) / (1 - k - margen / 100)
    return total - envio


def etsy_page(c, lang):
    s_es, s_en, vat, precio, envio, costo, etiq, n_es, n_en, hay_es = ETSY_SEL[c]
    ne, nen, cur, p, fl, r = PAIS[c]
    nombre = ne.split(" (")[0] if lang == "es" else {"US": "the US", "GB": "the UK"}.get(c, nen.split(" (")[0])
    usd = cur == "USD"
    m = lambda v, d=2: (f"{nf(v, lang, d)} {cur}")
    x = etsy_calc(c, precio, envio, vat)
    lst = 0.20 if usd else 0
    neto = x["total"] - x["fees"] - lst - costo - etiq
    pmin = etsy_precio_margen(c, envio, costo, etiq, vat, 0)
    p30 = etsy_precio_margen(c, envio, costo, etiq, vat, 30)
    filas = []
    for k_ in (0.5, 1, 2.5):
        y = etsy_calc(c, precio * k_, envio, vat)
        filas.append((m(precio * k_), m(y["total"]), m(y["fees"]), pct(round(y["fees"] / y["total"] * 100, 1), lang)))
    tab_esc = tabla([L(lang, "Precio del artículo", "Item price"), L(lang, "Total con envío", "Total with shipping"), L(lang, "Tarifas de Etsy*", "Etsy fees*"), L(lang, "% del pedido", "% of order")], filas, (0, 1, 2, 3))
    hay_intl = c + "i" in PAIS
    rate_rows = [(L(lang, "Publicación", "Listing"), "USD 0,20" if lang == "es" else "$0.20", L(lang, "Por artículo publicado y por unidad vendida", "Per listing and per unit sold")),
                 (L(lang, "Transacción", "Transaction"), pct(6.5, lang), L(lang, "Sobre artículo + envío + envoltorio", "On item + shipping + gift wrap")),
                 (L(lang, "Procesamiento de pagos" + (" (nacional)" if hay_intl else ""), "Payment processing" + (" (domestic)" if hay_intl else "")), f"{pct(p, lang)} + {m(fl, 2 if fl < 1 else 0)}", L(lang, "Sobre el total del pedido", "On the order total"))]
    if hay_intl:
        _, _, _, pi, fli, _ = PAIS[c + "i"]
        rate_rows.append((L(lang, "Procesamiento (internacional)", "Processing (international)"), f"{pct(pi, lang)} + {m(fli, 2 if fli < 1 else 0)}", L(lang, "Pedidos fuera del país" if c != "CA" else "Pedidos fuera de Canadá y EE. UU.", "Orders from abroad" if c != "CA" else "Orders outside Canada and the US")))
    rate_rows.append((L(lang, "Tarifa regulatoria", "Regulatory operating fee"), pct(r, lang) if r else L(lang, "No aplica", "None"), L(lang, "Sobre artículo + envío + envoltorio", "On item + shipping + gift wrap")))
    rate_rows.append((L(lang, "IVA sobre tarifas", "VAT on fees"), pct(vat, lang) if vat else L(lang, "Según tu país", "Depends on your country"), L(lang, "Sin número de IVA válido", "Without a valid VAT number") if vat else L(lang, "Revisa tu cuenta de pagos", "Check your payment account")))
    rate_rows.append(("Offsite Ads", "15 % / 12 %" if lang == "es" else "15% / 12%", L(lang, "Solo ventas que llegan por esos anuncios; tope USD 100", "Only sales from those ads; capped at $100")))
    tab_tar = tabla([L(lang, "Tarifa", "Fee"), L(lang, "Valor", "Rate"), L(lang, "Cómo se aplica", "How it applies")], rate_rows)
    lst_txt = L(lang, f"{m(0.20)} de publicación, " if usd else "", f"{m(0.20)} listing fee, " if usd else "")
    ej = L(lang,
           f"""<p>Vendes un artículo de <b>{m(precio)}</b> y cobras <b>{m(envio)}</b> de envío: el total del pedido es {m(x['total'])}. Etsy cobra {lst_txt}{m(x['tr'])} de transacción (6,5 %), {m(x['pr'])} de procesamiento{f", {m(x['rg'])} de tarifa regulatoria" if r else ""}{f" y {m(x['iva'])} de IVA sobre esas tarifas" if vat else ""}. {"" if usd else "Súmale la publicación de USD 0,20 convertida a tu moneda. "}En total, las tarifas suman <b>{m(x['fees'] + lst)}{"" if usd else " + USD 0,20"}</b>, un {pct(round((x['fees'] + lst) / x['total'] * 100, 1), 'es')} del pedido.</p>
<p>Si el producto y el empaque te cuestan {m(costo)} y la etiqueta de envío {m(etiq)}, tu ganancia es <b>{m(neto)}</b>{"" if usd else " menos la publicación"}. Para no perder necesitas cobrar al menos <b>{m(pmin)}</b> por el artículo, y para quedarte con un margen de 30 % sobre el pedido, unos <b>{m(p30)}</b>.</p>""",
           f"""<p>You sell an item for <b>{m(precio)}</b> and charge <b>{m(envio)}</b> shipping, so the order total is {m(x['total'])}. Etsy charges {lst_txt}{m(x['tr'])} in transaction fees (6.5%), {m(x['pr'])} for payment processing{f", {m(x['rg'])} in regulatory operating fees" if r else ""}{f" and {m(x['iva'])} VAT on those fees" if vat else ""}. {"" if usd else "Add the $0.20 listing fee converted to your currency. "}In total, fees come to <b>{m(x['fees'] + lst)}{"" if usd else " + $0.20"}</b>, {pct(round((x['fees'] + lst) / x['total'] * 100, 1), 'en')} of the order.</p>
<p>If the product and packaging cost you {m(costo)} and the shipping label {m(etiq)}, your profit is <b>{m(neto)}</b>{"" if usd else " before the listing fee"}. To break even you need to charge at least <b>{m(pmin)}</b> for the item, and about <b>{m(p30)}</b> to keep a 30% margin on the order.</p>""")
    intl_txt = ""
    if hay_intl:
        y = etsy_calc(c, precio, envio, vat, True)
        intl_txt = L(lang, f"<p>Si el mismo pedido es internacional, el procesamiento sube a {m(y['pr'])} y las tarifas totales a {m(y['fees'] + lst)}{'' if usd else ' + USD 0,20'}: {m(y['fees'] - x['fees'])} más por pedido.</p>",
                     f"<p>If the same order ships abroad, processing goes up to {m(y['pr'])} and total fees to {m(y['fees'] + lst)}{'' if usd else ' + $0.20'}: {m(y['fees'] - x['fees'])} more per order.</p>")
    cuerpo = L(lang,
               f"""<h2>Tarifas de Etsy si tu banco está en {nombre}</h2><p>{n_es}</p>{tab_tar}
<h2>Ejemplo resuelto</h2>{ej}{intl_txt}
<h2>Cuánto se lleva Etsy según el precio</h2><p>Mismo envío ({m(envio)}), tres precios distintos. Las tarifas pesan más en los artículos baratos por el monto fijo del procesamiento.</p>{tab_esc}
<p class="meta">*Sin publicación{" (USD 0,20)" if not usd else ""} ni Offsite Ads{", con IVA sobre tarifas" if vat else ""}. Tarifas revisadas el {ETSY_REV[8:10]}/{ETSY_REV[5:7]}/{ETSY_REV[:4]} en la ayuda oficial de Etsy.</p>
<h2>Qué no incluye este cálculo</h2><ul><li>Etsy Ads (anuncios dentro de Etsy): es un presupuesto diario que eliges tú.</li><li>Conversión de moneda: 2,5 % si publicas en una moneda distinta de la de tu cuenta bancaria.</li><li>Impuesto sobre tus ganancias: depende de tu situación fiscal.</li></ul>""",
               f"""<h2>Etsy fees with a bank account in {nombre}</h2><p>{n_en}</p>{tab_tar}
<h2>Worked example</h2>{ej}{intl_txt}
<h2>How much Etsy takes at different prices</h2><p>Same shipping ({m(envio)}), three prices. Fees weigh more on cheap items because of the flat processing fee.</p>{tab_esc}
<p class="meta">*Excluding the listing fee{" ($0.20)" if not usd else ""} and Offsite Ads{", including VAT on fees" if vat else ""}. Rates checked on {ETSY_REV} in Etsy's Help Center.</p>
<h2>What this doesn't include</h2><ul><li>Etsy Ads (on-site ads): a daily budget you choose.</li><li>Currency conversion: 2.5% if you list in a currency different from your bank account's.</li><li>Income tax on your profit: depends on your tax situation.</li></ul>""")
    faq = [(L(lang, f"¿Cuánto cobra Etsy por vender en {nombre}?", f"How much does Etsy charge sellers in {nombre}?"),
            L(lang, f"<p>USD 0,20 por publicación, 6,5 % de transacción y {pct(p, 'es')} + {m(fl, 2 if fl < 1 else 0)} de procesamiento{f', más {pct(r, chr(101) + chr(115))} de tarifa regulatoria' if r else ''}. En el ejemplo de esta página, eso es un {pct(round((x['fees'] + lst) / x['total'] * 100, 1), 'es')} del pedido.</p>",
              f"<p>$0.20 per listing, a 6.5% transaction fee and {pct(p, 'en')} + {m(fl, 2 if fl < 1 else 0)} payment processing{f', plus a {pct(r, chr(101) + chr(110))} regulatory operating fee' if r else ''}. In this page's example that's {pct(round((x['fees'] + lst) / x['total'] * 100, 1), 'en')} of the order.</p>")),
           (L(lang, "¿Qué país cuenta para las tarifas: el mío o el del comprador?", "Which country sets the fees: mine or the buyer's?"),
            L(lang, "<p>El procesamiento de pagos y la tarifa regulatoria dependen del país de la cuenta bancaria donde recibes los depósitos. El país del comprador solo cambia la tarifa cuando hay tasa nacional e internacional distinta (Canadá, Australia y Nueva Zelanda).</p>",
              "<p>Payment processing and the regulatory operating fee depend on the country of the bank account where you get your deposits. The buyer's country only matters where there are separate domestic and international rates (Canada, Australia and New Zealand).</p>")),
           (L(lang, "¿Etsy cobra comisión sobre el envío?", "Does Etsy take a fee on shipping?"),
            L(lang, f"<p>Sí. En el ejemplo, los {m(envio)} de envío pagan {m(envio * 0.065)} de transacción más su parte del procesamiento. Por eso conviene sumar las tarifas al calcular cuánto cobrar de envío.</p>",
              f"<p>Yes. In the example, the {m(envio)} shipping charge pays {m(envio * 0.065)} in transaction fees plus its share of processing. Factor that in when you set shipping prices.</p>"))]
    if vat:
        faq.append((L(lang, "¿Puedo evitar el IVA sobre las tarifas de Etsy?", "Can I avoid VAT on Etsy's fees?"),
                    L(lang, "<p>Si estás registrado a efectos de IVA y cargas un número válido en tu cuenta, Etsy deja de cobrarte el IVA sobre sus tarifas y lo declaras tú (inversión del sujeto pasivo). Consulta tu caso con tu asesor fiscal.</p>",
                      "<p>If you're VAT-registered and add a valid VAT number to your account, Etsy stops charging VAT on its fees and you account for it yourself (reverse charge). Check your case with your tax adviser.</p>")))
    tool = _etsy_tool(lang).replace(' selected>', '>').replace(f'<option value="{c}" ', f'<option value="{c}" selected ', 1)
    tool = tool.replace('value="24"', f'value="{precio:g}"').replace('value="5.95"', f'value="{envio:g}"').replace('name="cost" type="number" inputmode="decimal" min="0" step="any" value="7"', f'name="cost" type="number" inputmode="decimal" min="0" step="any" value="{costo:g}"').replace('value="5.10"', f'value="{etiq:g}"')
    tool = tool.replace('name="vat" type="number" inputmode="decimal" min="0" step="any" value="0"', f'name="vat" type="number" inputmode="decimal" min="0" step="any" value="{vat}"')
    if not usd:
        tool = tool.replace('name="listing" type="number" inputmode="decimal" min="0" step="any" value="0.20"', 'name="listing" type="number" inputmode="decimal" min="0" step="any" value="0"')
    return dict(grupo="etsy", lang=lang, slug=s_es if lang == "es" else s_en, prod="etsy",
                title=L(lang, f"Tarifas de Etsy en {nombre} {dt.date.today().year + 1 if False else 2027}: ejemplo y calculadora ({cur})", f"Etsy Fees in {nombre} 2027: Worked Example and Calculator ({cur})"),
                desc=L(lang, f"Tarifas de Etsy para vendedores de {nombre}: procesamiento {pct(p, 'es')} + {m(fl, 2 if fl < 1 else 0)}, transacción 6,5 %{', tarifa regulatoria ' + pct(r, 'es') if r else ''}. Ejemplo con números y precio mínimo.",
                       f"Etsy fees for sellers in {nombre}: {pct(p, 'en')} + {m(fl, 2 if fl < 1 else 0)} processing, 6.5% transaction{', ' + pct(r, 'en') + ' regulatory fee' if r else ''}. Worked example, break-even price and calculator."),
                h1=L(lang, f"Tarifas de Etsy en {nombre}", f"Etsy fees in {nombre}"),
                lead=L(lang, f"Cuánto te cobra Etsy por cada venta si tu cuenta bancaria está en {nombre}, con un ejemplo en {cur} y la calculadora lista con las tarifas del país.",
                       f"What Etsy charges per sale when your bank account is in {nombre}, with a worked example in {cur} and the calculator preset to your country's rates."),
                tool=tool, tools_js=True, cuerpo=cuerpo, faq=faq, fuentes=ETSY_FUENTES["en"], alt_ok=(hay_es or lang == "es"), clave=c, rev=ETSY_REV)


# =========================================================================== 2) PRESUPUESTO POR SITUACIÓN
# clave: (slug es, slug en, ingreso, [(cat es, cat en, %)], prod en)
PRES = {
    "estudiantes": ("estudiantes", "students", 800, [("Vivienda y servicios", "Rent and utilities", 35), ("Comida", "Food", 20), ("Transporte", "Transport", 10), ("Estudios (libros, materiales, cursos)", "Study costs (books, supplies, courses)", 10), ("Salidas y ocio", "Going out and fun", 10), ("Ahorro", "Savings", 10), ("Imprevistos", "Unexpected costs", 5)]),
    "pareja": ("pareja", "couples", 2500, [("Vivienda", "Housing", 40), ("Supermercado", "Groceries", 15), ("Servicios e internet", "Utilities and internet", 8), ("Transporte", "Transport", 7), ("Salidas y viajes juntos", "Dates and trips together", 10), ("Ahorro común", "Joint savings", 15), ("Imprevistos del hogar", "Household surprises", 5)]),
    "freelance": ("freelance", "freelancers", 2667, [("Reserva de impuestos", "Tax reserve", 20), ("Gastos del negocio (software, equipo)", "Business costs (software, gear)", 10), ("Fondo de nivelación (meses flojos)", "Income smoothing fund (slow months)", 10), ("Tu sueldo personal", "Your personal salary", 60)]),
    "familia": ("familia", "families", 3500, [("Vivienda", "Housing", 30), ("Supermercado", "Groceries", 20), ("Educación y cuidado de los hijos", "School and childcare", 12), ("Servicios", "Utilities", 7), ("Transporte", "Transport", 8), ("Salud", "Health", 5), ("Ocio en familia", "Family fun", 5), ("Ahorro", "Savings", 10), ("Imprevistos", "Unexpected costs", 3)]),
    "variable": ("sueldo-variable", "irregular-income", 1200, [("Vivienda y servicios", "Housing and utilities", 45), ("Comida", "Food", 25), ("Transporte", "Transport", 10), ("Deudas y pagos fijos", "Debt and fixed payments", 15), ("Gastos personales", "Personal spending", 5)]),
    "503020": ("50-30-20", "50-30-20", 2000, [("Necesidades: vivienda, comida, servicios, transporte", "Needs: housing, food, utilities, transport", 50), ("Deseos: salidas, compras, suscripciones", "Wants: eating out, shopping, subscriptions", 30), ("Ahorro y pago extra de deudas", "Savings and extra debt payments", 20)]),
    "sobres": ("metodo-sobres", "envelope-method", 2200, [("Supermercado", "Groceries", 22), ("Transporte", "Transport", 8), ("Comidas fuera", "Eating out", 6), ("Ropa y cuidado personal", "Clothing and personal care", 5), ("Regalos y ocio", "Gifts and fun", 4), ("Gastos fijos (débito automático)", "Fixed bills (autopay)", 45), ("Ahorro (transferencia)", "Savings (transfer)", 10)]),
    "bola": ("deudas-bola-de-nieve", "debt-snowball", 2000, [("Gastos esenciales", "Essentials", 54), ("Pagos mínimos de deudas", "Minimum debt payments", 10), ("Pago extra a deudas", "Extra debt payment", 8), ("Gastos personales", "Personal spending", 23), ("Fondo de emergencia inicial", "Starter emergency fund", 5)]),
    "emergencia": ("fondo-de-emergencia", "emergency-fund", 0, []),
    "viaje": ("ahorro-para-viaje", "travel-savings", 0, []),
}
DEUDAS = [("Tarjeta A", "Card A", 600, 45, 30), ("Tarjeta B", "Card B", 1400, 60, 85), ("Préstamo", "Loan", 2500, 20, 90)]
VIAJE = [("Vuelos o pasajes", "Flights or bus/train", 900), ("Alojamiento (7 noches × 60)", "Lodging (7 nights × 60)", 420), ("Comida (7 días × 35)", "Food (7 days × 35)", 245),
         ("Transporte local", "Local transport", 80), ("Actividades y entradas", "Activities and tickets", 150), ("Seguro de viaje", "Travel insurance", 50)]
ESENCIALES = [("Vivienda", "Housing", 650), ("Comida", "Food", 350), ("Servicios", "Utilities", 120), ("Transporte", "Transport", 100), ("Salud y seguros", "Health and insurance", 80), ("Pagos mínimos de deudas", "Minimum debt payments", 100)]


def _filas_monto(lang, filas, ingreso):
    return [(E(L(lang, a, b)), pct(p, lang), nf(ingreso * p / 100, lang), nf(ingreso * p / 100 / (52 / 12), lang)) for a, b, p in filas]


def pres_page(k, lang):
    s_es, s_en, ing, filas = PRES[k]
    W = 52 / 12
    hd = [L(lang, "Categoría", "Category"), "%", L(lang, "Al mes", "Per month"), L(lang, "A la semana", "Per week")]
    rep = lambda t: tool_reparto(lang, ing, [(L(lang, a, b), p) for a, b, p in filas], t)
    prod = "presupuesto" if lang == "es" else "goals"
    d = dict(grupo="pres", lang=lang, slug=s_es if lang == "es" else s_en, prod=prod, fuentes=[], tools_js=False, alt_ok=True, clave=k)
    if k == "estudiantes":
        tab = tabla(hd, _filas_monto(lang, filas, ing), (1, 2, 3))
        d.update(title=L(lang, "Presupuesto para estudiantes: plantilla con ejemplo de 800 al mes", "Student Budget Template: Worked Example on 800 a Month"),
                 desc=L(lang, "Plantilla de presupuesto para estudiantes con porcentajes por categoría, ejemplo con 800 al mes, calculadora por semana y trucos para meses con matrícula.", "Student budget template with percentages per category, a worked example on 800 a month, a weekly calculator and tips for months with tuition or exam costs."),
                 h1=L(lang, "Presupuesto para estudiantes", "Budget for students"),
                 lead=L(lang, "Un reparto pensado para ingresos chicos (beca, ayuda familiar o trabajo de medio tiempo), con montos por semana para que el dinero llegue a fin de mes.", "A split designed for small incomes (scholarship, family help or a part-time job), with weekly amounts so the money lasts all month."),
                 tool=rep(L(lang, "Tu presupuesto de estudiante", "Your student budget")),
                 cuerpo=L(lang, f"""<h2>Ejemplo resuelto: 800 al mes</h2><p>Marta recibe 500 de un trabajo de fin de semana y 300 de ayuda familiar. Comparte departamento, así que vivienda y servicios caben en un 35 %. Con este reparto le quedan <b>{nf(800 * .2 / W, 'es')} por semana para comida</b> y {nf(80, 'es')} al mes para ahorro.</p>{tab}
<h2>Qué cambia en un presupuesto de estudiante</h2><ul><li><b>Gastos de estudio aparte:</b> libros, fotocopias, software y matrículas no son "otros". Si los separas (10 % en el ejemplo), en marzo o septiembre no te comen la comida.</li><li><b>Presupuesto semanal:</b> con ingresos chicos, un error el día 5 arruina el mes. Divide comida y ocio por 4,33 y controla cada lunes.</li><li><b>Gastos de inicio de cuatrimestre:</b> si la matrícula es de 400 dos veces al año, aparta 800 ÷ 12 = {nf(800 / 12, 'es')} cada mes.</li><li><b>Ahorro aunque sea mínimo:</b> 10 % de 800 son 80; en un año, 960 para un imprevisto sin pedir prestado.</li></ul>
<h2>Si no te alcanza</h2><p>Recorta primero lo variable (ocio, comida fuera) y no lo fijo. Si vivienda supera el 45 % del ingreso, el problema es el alquiler y no los gastos chicos: busca compartir o una residencia más barata.</p>""",
                          f"""<h2>Worked example: 800 a month</h2><p>Maya gets 500 from a weekend job and 300 from family. She shares an apartment, so rent and utilities fit in 35%. This split leaves her <b>{nf(800 * .2 / W, 'en')} a week for food</b> and 80 a month for savings.</p>{tab}
<h2>What's different about a student budget</h2><ul><li><b>Study costs get their own line:</b> books, printing, software and fees are not "other". Set them apart (10% here) so the start of term doesn't eat your food money.</li><li><b>Think in weeks:</b> on a small income, one slip on day 5 wrecks the month. Divide food and fun by 4.33 and check every Monday.</li><li><b>Plan for term fees:</b> if fees are 400 twice a year, set aside 800 ÷ 12 = {nf(800 / 12, 'en')} every month.</li><li><b>Save something:</b> 10% of 800 is 80; in a year that's 960 for an emergency without borrowing.</li></ul>
<h2>If it doesn't add up</h2><p>Cut variable spending first (fun, eating out), not fixed costs. If rent is over 45% of your income, the issue is rent, not small expenses: look for a roommate or cheaper housing.</p>"""),
                 faq=[(L(lang, "¿Cuánto debería gastar un estudiante en comida?", "How much should a student spend on food?"), L(lang, "<p>Como referencia, entre 15 % y 25 % del ingreso. En el ejemplo de 800, el 20 % son 160 al mes, unos 37 por semana.</p>", "<p>As a guide, 15% to 25% of income. In the 800 example, 20% is 160 a month, about 37 a week.</p>")),
                      (L(lang, "¿Tiene sentido ahorrar si gano muy poco?", "Is saving worth it on a tiny income?"), L(lang, "<p>Sí: el objetivo no es la cifra sino no endeudarte ante un imprevisto. Empieza con 5 % y súbelo cuando termines de pagar algo.</p>", "<p>Yes: the point is not the amount but avoiding debt when something breaks. Start at 5% and raise it when a payment ends.</p>")),
                      (L(lang, "¿Cómo incluyo la matrícula si se paga una o dos veces al año?", "How do I include tuition paid once or twice a year?"), L(lang, "<p>Divide el total anual por 12 y apártalo cada mes en una cuenta o sobre aparte. Así el mes del pago no se descontrola.</p>", "<p>Divide the yearly total by 12 and set it aside monthly in a separate account or envelope, so the payment month doesn't blow up.</p>"))],
                 rel=["pareja", "503020", "sobres"])
    elif k == "pareja":
        a, b = 2400, 1600
        tot = a + b
        gasto = 2500
        tab_p = tabla([L(lang, "Método", "Method"), L(lang, "Aporta Ana (2.400)" if lang == "es" else "Ana pays (2,400)", "Ana pays (2,400)"), L(lang, "Aporta Leo (1.600)" if lang == "es" else "Leo pays (1,600)", "Leo pays (1,600)"), L(lang, "Le queda a Ana / a Leo", "Left for Ana / Leo")],
                      [(L(lang, "Mitad y mitad", "50/50 split"), nf(gasto / 2, lang), nf(gasto / 2, lang), f"{nf(a - gasto / 2, lang)} / {nf(b - gasto / 2, lang)}"),
                       (L(lang, "Proporcional al ingreso (60/40)", "Proportional to income (60/40)"), nf(gasto * a / tot, lang), nf(gasto * b / tot, lang), f"{nf(a - gasto * a / tot, lang)} / {nf(b - gasto * b / tot, lang)}"),
                       (L(lang, "Todo en común", "Everything pooled"), nf(a, lang), nf(b, lang), f"{nf((tot - gasto) / 2, lang)} / {nf((tot - gasto) / 2, lang)}")], (1, 2, 3))
        tab = tabla(hd, _filas_monto(lang, filas, gasto), (1, 2, 3))
        d.update(title=L(lang, "Presupuesto en pareja: cómo dividir gastos con ejemplo y plantilla", "Couples Budget: How to Split Expenses (Worked Example)"),
                 desc=L(lang, "Cómo armar un presupuesto en pareja: mitad y mitad, proporcional al ingreso o todo en común, comparado con números, y plantilla para la cuenta compartida.", "How to budget as a couple: 50/50, proportional to income or fully pooled, compared with real numbers, plus a template for the shared account."),
                 h1=L(lang, "Presupuesto en pareja", "Budget for couples"),
                 lead=L(lang, "Tres formas de repartir los gastos compartidos, comparadas con el mismo ejemplo, y una plantilla para el dinero en común.", "Three ways to split shared costs, compared on the same example, plus a template for your joint money."),
                 tool=tool_reparto(lang, gasto, [(L(lang, x, y), p) for x, y, p in filas], L(lang, "Reparto del dinero en común", "Your joint money split")),
                 cuerpo=L(lang, f"""<h2>Ejemplo resuelto: ingresos distintos</h2><p>Ana gana 2.400 y Leo 1.600 al mes. Tienen 2.500 de gastos compartidos. Así queda cada método:</p>{tab_p}
<p>Con mitad y mitad, a Leo le quedan 350 y a Ana 1.150: la misma vida en común, pero uno ahorra tres veces más que el otro. Con el reparto proporcional cada uno aporta el 62,5 % de su sueldo y a los dos les queda el mismo porcentaje libre (37,5 %).</p>
<h2>Cómo repartir los 2.500 en común</h2>{tab}
<h2>Reglas que evitan peleas</h2><ul><li><b>Una cuenta común solo para lo compartido:</b> cada uno transfiere su parte el día de cobro.</li><li><b>Un monto personal sin explicaciones:</b> lo que queda en la cuenta de cada uno no se discute.</li><li><b>Revisión mensual de 20 minutos:</b> mirar juntos lo gastado contra la tabla y ajustar porcentajes.</li><li><b>Metas con nombre:</b> "viaje de julio: 1.200" motiva más que "ahorro".</li></ul>""",
                          f"""<h2>Worked example: different incomes</h2><p>Ana earns 2,400 and Leo 1,600 a month. They share 2,500 in costs. Here's each method:</p>{tab_p}
<p>With 50/50, Leo keeps 350 and Ana 1,150: same shared life, but one saves three times more. With the proportional split each puts in 62.5% of their pay and both keep the same share free (37.5%).</p>
<h2>How to split the 2,500 joint budget</h2>{tab}
<h2>Rules that prevent fights</h2><ul><li><b>A joint account only for shared costs:</b> each transfers their part on payday.</li><li><b>Personal money, no questions asked:</b> what's left in each personal account is not up for debate.</li><li><b>A 20-minute monthly check-in:</b> compare spending with the table and adjust percentages.</li><li><b>Named goals:</b> "July trip: 1,200" motivates more than "savings".</li></ul>"""),
                 faq=[(L(lang, "¿Es justo dividir los gastos mitad y mitad?", "Is splitting 50/50 fair?"), L(lang, "<p>Si ganan parecido, sí. Si uno gana bastante más, el reparto proporcional deja a los dos con el mismo porcentaje libre de su sueldo.</p>", "<p>If you earn about the same, yes. If one earns much more, a proportional split leaves both with the same share of their pay free.</p>")),
                      (L(lang, "¿Cómo se calcula el reparto proporcional?", "How do you calculate a proportional split?"), L(lang, "<p>Ingreso de cada uno ÷ suma de ingresos. Con 2.400 y 1.600: 2.400 ÷ 4.000 = 60 % y 40 %. Cada uno aporta ese % del gasto común.</p>", "<p>Each income ÷ combined income. With 2,400 and 1,600: 2,400 ÷ 4,000 = 60% and 40%. Each pays that share of joint costs.</p>")),
                      (L(lang, "¿Conviene juntar todo el dinero?", "Should we pool all our money?"), L(lang, "<p>Funciona bien con metas comunes grandes (casa, hijos) y mucha confianza. Aun así, conviene un monto personal fijo para cada uno.</p>", "<p>It works with big shared goals (home, kids) and lots of trust. Even so, give each person a fixed personal allowance.</p>"))],
                 rel=["familia", "503020", "viaje"])
        import t62b as T62B  # T62: calculadora, guía y long tail de finanzas en pareja
        d["cuerpo"] += T62B.relacionados(lang, "sit")
    elif k == "freelance":
        ingresos = [2100, 3400, 1800, 2900, 2600, 3200]
        prom = sum(ingresos) / 6
        meses = L(lang, ["Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"], ["July", "August", "September", "October", "November", "December"])
        sueldo = 1600
        saldo, f_rows = 0, []
        for mm, i in zip(meses, ingresos):
            imp, neg = i * .2, i * .1
            saldo += i - imp - neg - sueldo
            f_rows.append((mm, nf(i, lang), nf(imp, lang), nf(neg, lang), nf(sueldo, lang), nf(saldo, lang)))
        tab_f = tabla([L(lang, "Mes", "Month"), L(lang, "Cobrado", "Income"), L(lang, "Impuestos 20 %", "Tax 20%"), L(lang, "Negocio 10 %", "Business 10%"), L(lang, "Tu sueldo", "Your salary"), L(lang, "Fondo de nivelación", "Smoothing fund")], f_rows, (1, 2, 3, 4, 5))
        d.update(title=L(lang, "Presupuesto para freelance: sueldo fijo con ingresos variables", "Freelancer Budget: Pay Yourself a Fixed Salary"),
                 desc=L(lang, "Presupuesto para freelance e independientes: reserva de impuestos, gastos del negocio, fondo de nivelación y sueldo fijo, con 6 meses de ejemplo resuelto.", "Freelancer budget: tax reserve, business costs, an income smoothing fund and a fixed salary, with a 6-month worked example."),
                 h1=L(lang, "Presupuesto para freelance", "Budget for freelancers"),
                 lead=L(lang, "Cada cobro se reparte en cuatro partes y tú te pagas un sueldo fijo. Así los meses buenos financian los flojos.", "Split every payment four ways and pay yourself a fixed salary, so good months cover slow ones."),
                 tool=tool_reparto(lang, round(prom), [(L(lang, x, y), p) for x, y, p in filas], L(lang, "Reparto de cada cobro", "How to split each payment")),
                 cuerpo=L(lang, f"""<h2>Ejemplo resuelto: 6 meses de ingresos irregulares</h2><p>Sofía es diseñadora. Cobró entre 1.800 y 3.400 por mes; el promedio fue {nf(prom, 'es')}. De cada cobro aparta 20 % para impuestos (el % real te lo da tu contador) y 10 % para el negocio. Se paga un sueldo fijo de 1.600, el 60 % del promedio, y lo que sobra va al fondo de nivelación.</p>{tab_f}
<p>En septiembre cobró 1.800: después de impuestos y negocio le quedaban 1.260, menos que su sueldo. El fondo cubrió los 340 que faltaban y aun así cerró el semestre con <b>{nf(saldo, 'es')}</b> de colchón.</p>
<h2>Cómo elegir tu sueldo fijo</h2><ol><li>Suma lo cobrado en los últimos 6 o 12 meses y saca el promedio.</li><li>Réstale impuestos y gastos del negocio.</li><li>Empieza con un sueldo cercano al mes más flojo y súbelo cuando el fondo tenga 3 meses de sueldo.</li></ol>
<h2>Tres cuentas separadas</h2><p>Una para cobrar e impuestos, una para el fondo y una personal donde entra el sueldo el mismo día cada mes. Lo que no ves en tu cuenta personal no lo gastas.</p>""",
                          f"""<h2>Worked example: 6 months of uneven income</h2><p>Sofia is a designer. She earned between 1,800 and 3,400 a month; the average was {nf(prom, 'en')}. From each payment she sets aside 20% for taxes (your accountant gives you the real rate) and 10% for the business. She pays herself a fixed 1,600, 60% of the average, and the rest goes to the smoothing fund.</p>{tab_f}
<p>In September she earned 1,800: after tax and business costs she had 1,260, less than her salary. The fund covered the 340 gap and she still ended the half-year with <b>{nf(saldo, 'en')}</b> in reserve.</p>
<h2>How to choose your fixed salary</h2><ol><li>Add up what you earned in the last 6 or 12 months and take the average.</li><li>Subtract taxes and business costs.</li><li>Start near your slowest month and raise it once the fund holds 3 months of salary.</li></ol>
<h2>Three separate accounts</h2><p>One for income and taxes, one for the fund and a personal one where your salary lands on the same day each month. What you don't see in your personal account, you don't spend.</p>"""),
                 faq=[(L(lang, "¿Cuánto debe apartar un freelance para impuestos?", "How much should a freelancer set aside for taxes?"), L(lang, "<p>Depende del país y del régimen. Pide a tu contador tu tasa efectiva y apártala de cada cobro; el 20 % del ejemplo es solo una referencia.</p>", "<p>It depends on your country and tax setup. Ask your accountant for your effective rate and set it aside from each payment; the 20% here is just an example.</p>")),
                      (L(lang, "¿Qué es un fondo de nivelación?", "What is an income smoothing fund?"), L(lang, "<p>Una reserva que recibe lo que sobra en meses buenos y paga tu sueldo en meses flojos. Es distinto del fondo de emergencia, que cubre imprevistos.</p>", "<p>A reserve that takes the surplus in good months and pays your salary in slow ones. It's separate from your emergency fund, which covers surprises.</p>")),
                      (L(lang, "¿Y si un mes no cobro nada?", "What if I earn nothing one month?"), L(lang, "<p>El fondo paga el sueldo. Por eso la meta es tener entre 3 y 6 sueldos en el fondo antes de subirte el sueldo.</p>", "<p>The fund pays your salary. That's why the goal is 3 to 6 salaries in the fund before you give yourself a raise.</p>"))],
                 rel=["variable", "emergencia", "503020"])
    elif k == "familia":
        tab = tabla(hd, _filas_monto(lang, filas, ing), (1, 2, 3))
        anual = [(L(lang, "Útiles e inscripción escolar", "School supplies and enrollment"), 600), (L(lang, "Regalos de cumpleaños y fiestas", "Birthday and holiday gifts"), 480), (L(lang, "Vacaciones", "Vacation"), 1500), (L(lang, "Ropa por cambio de talle", "Clothes as kids grow"), 360)]
        tab_a = tabla([L(lang, "Gasto anual", "Yearly cost"), L(lang, "Total", "Total"), L(lang, "Apartar por mes", "Set aside monthly")], [(E(n), nf(v, lang), nf(v / 12, lang)) for n, v in anual] + [(f"<b>{L(lang, 'Total', 'Total')}</b>", f"<b>{nf(sum(v for _, v in anual), lang)}</b>", f"<b>{nf(sum(v for _, v in anual) / 12, lang)}</b>")], (1, 2))
        d.update(title=L(lang, "Presupuesto familiar mensual: plantilla con ejemplo para 4 personas", "Family Budget Template: Worked Example for a Family of 4"),
                 desc=L(lang, "Presupuesto familiar con porcentajes por categoría, ejemplo para dos adultos y dos hijos con 3.500 al mes y cómo prorratear útiles, regalos y vacaciones.", "Family budget with percentages per category, a worked example for two adults and two kids on 3,500 a month, and how to spread school, gifts and vacation costs."),
                 h1=L(lang, "Presupuesto familiar mensual", "Monthly family budget"),
                 lead=L(lang, "Un reparto para familias con hijos que separa educación y cuidado, y prorratea los gastos grandes del año para que no te tomen por sorpresa.", "A split for families with kids that gives school and childcare their own line and spreads the year's big costs so they don't catch you off guard."),
                 tool=rep(L(lang, "Presupuesto de tu familia", "Your family budget")),
                 cuerpo=L(lang, f"""<h2>Ejemplo resuelto: familia de 4 con 3.500 al mes</h2><p>Dos adultos y dos hijos en edad escolar, con 3.500 de ingreso neto entre los dos sueldos.</p>{tab}
<h2>Los gastos que rompen el presupuesto familiar</h2><p>No son los del mes, sino los que llegan una vez al año. Si los divides por 12 y los apartas, el mes de inicio de clases o de vacaciones se paga solo:</p>{tab_a}
<p>Esos {nf(245, 'es')} por mes salen del 10 % de ahorro y del 5 % de ocio: por eso conviene tener una cuenta aparte para "gastos anuales".</p>
<h2>Cómo ajustarlo a tu familia</h2><ul><li><b>Bebés:</b> sube Salud y baja Ocio; pañales y leche van en Supermercado.</li><li><b>Adolescentes:</b> agrega una línea de "mesada" fija; enseña más que dar dinero suelto.</li><li><b>Un solo ingreso:</b> prioriza el fondo de emergencia (6 meses) antes que otras metas.</li></ul>""",
                          f"""<h2>Worked example: family of 4 on 3,500 a month</h2><p>Two adults and two school-age kids, with 3,500 combined take-home pay.</p>{tab}
<h2>The costs that break family budgets</h2><p>Not the monthly ones, but those that come once a year. Divide them by 12 and set them aside, and back-to-school or vacation month pays for itself:</p>{tab_a}
<p>That 245 a month comes out of the 10% savings and 5% fun lines, which is why a separate "yearly costs" account helps.</p>
<h2>Adjust it to your family</h2><ul><li><b>Babies:</b> raise Health, lower Fun; diapers and formula go under Groceries.</li><li><b>Teens:</b> add a fixed allowance line; it teaches more than handing out cash.</li><li><b>One income:</b> build the emergency fund (6 months) before other goals.</li></ul>"""),
                 faq=[(L(lang, "¿Qué porcentaje del sueldo se va en una familia con hijos?", "How much of income goes to a family with kids?"), L(lang, "<p>En el ejemplo, vivienda 30 %, supermercado 20 % y educación 12 % suman el 62 %. Si esas tres superan el 70 %, queda muy poco margen para ahorrar.</p>", "<p>In the example, housing 30%, groceries 20% and school 12% add up to 62%. If those three go over 70%, there's little room left to save.</p>")),
                      (L(lang, "¿Cómo incluyo gastos que llegan una vez al año?", "How do I include once-a-year costs?"), L(lang, "<p>Suma todos los del año, divide por 12 y aparta ese monto cada mes en una cuenta separada.</p>", "<p>Add up all of them, divide by 12 and move that amount to a separate account every month.</p>")),
                      (L(lang, "¿Cada cuánto revisar el presupuesto familiar?", "How often should we review it?"), L(lang, "<p>Una vez al mes, en 20 minutos, con lo gastado contra lo planeado. Y una revisión grande en enero con los gastos anuales nuevos.</p>", "<p>Once a month for 20 minutes, spending vs plan. Plus a bigger review in January with the new yearly costs.</p>"))],
                 rel=["pareja", "emergencia", "sobres"])
    elif k == "variable":
        base = 1200
        varm = [300, 850, 450, 1100, 600, 700]
        meses = L(lang, ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio"], ["January", "February", "March", "April", "May", "June"])
        acc_c = acc_m = acc_g = 0
        rows = []
        for mm, v in zip(meses, varm):
            c_, m_, g_ = v * .5, v * .3, v * .2
            acc_c += c_; acc_m += m_; acc_g += g_
            rows.append((mm, nf(base, lang), nf(v, lang), nf(c_, lang), nf(m_, lang), nf(g_, lang)))
        rows.append((f"<b>{L(lang, 'Semestre', 'Half-year')}</b>", nf(base * 6, lang), nf(sum(varm), lang), f"<b>{nf(acc_c, lang)}</b>", f"<b>{nf(acc_m, lang)}</b>", f"<b>{nf(acc_g, lang)}</b>"))
        tab_v = tabla([L(lang, "Mes", "Month"), L(lang, "Fijo", "Base"), L(lang, "Variable", "Variable"), L(lang, "50 % colchón", "50% buffer"), L(lang, "30 % metas", "30% goals"), L(lang, "20 % gustos", "20% treats")], rows, (1, 2, 3, 4, 5))
        d.update(title=L(lang, "Presupuesto con sueldo variable: comisiones, propinas y horas extra", "Budget With Irregular Income: Commissions, Tips and Overtime"),
                 desc=L(lang, "Cómo hacer un presupuesto con sueldo variable: gastos fijos con el sueldo base y la parte variable repartida 50/30/20. Ejemplo de 6 meses con números.", "How to budget on irregular pay: cover fixed costs with your base pay and split the variable part 50/30/20. A 6-month worked example."),
                 h1=L(lang, "Presupuesto con sueldo variable", "Budget with irregular income"),
                 lead=L(lang, "Si cobras un fijo más comisiones, propinas u horas extra: vive del fijo y decide de antemano qué hacer con lo variable.", "If you earn a base plus commissions, tips or overtime: live on the base and decide in advance what to do with the rest."),
                 tool=tool_reparto(lang, base, [(L(lang, x, y), p) for x, y, p in filas], L(lang, "Gastos fijos con tu sueldo base", "Fixed costs on your base pay")),
                 cuerpo=L(lang, f"""<h2>La regla: el fijo paga lo fijo</h2><p>Arma el presupuesto del mes solo con tu sueldo base (la calculadora de arriba). La parte variable no se usa para gastos del mes: se reparte cuando llega, siempre igual.</p>
<h2>Ejemplo resuelto: base de 1.200 y variable entre 300 y 1.100</h2><p>Carlos es vendedor. Su base cubre vivienda, comida, transporte y deudas. Cada comisión la divide 50 % colchón, 30 % metas y 20 % gustos:</p>{tab_v}
<p>En seis meses cobró {nf(sum(varm), 'es')} de variable: juntó <b>{nf(acc_c, 'es')} de colchón</b> (casi dos meses de base), {nf(acc_m, 'es')} para metas y gastó {nf(acc_g, 'es')} en gustos sin culpa.</p>
<h2>Cuándo cambiar el reparto</h2><ul><li>Cuando el colchón llegue a 3 meses de base, pasa a 30/50/20: más metas.</li><li>Si tu base no cubre los gastos fijos, ese es el primer problema: baja fijos o usa el promedio de los 3 peores meses como base.</li></ul>""",
                          f"""<h2>The rule: base pay covers fixed costs</h2><p>Build your monthly budget on your base pay only (calculator above). The variable part is never used for monthly bills: it's split the same way every time it arrives.</p>
<h2>Worked example: 1,200 base and 300 to 1,100 variable</h2><p>Carlos works in sales. His base covers housing, food, transport and debt. He splits every commission 50% buffer, 30% goals, 20% treats:</p>{tab_v}
<p>Over six months he earned {nf(sum(varm), 'en')} in variable pay: <b>{nf(acc_c, 'en')} in buffer</b> (almost two months of base), {nf(acc_m, 'en')} for goals and {nf(acc_g, 'en')} spent on treats, guilt-free.</p>
<h2>When to change the split</h2><ul><li>Once the buffer reaches 3 months of base, switch to 30/50/20: more for goals.</li><li>If your base doesn't cover fixed costs, fix that first: cut fixed costs or use the average of your 3 worst months as the base.</li></ul>"""),
                 faq=[(L(lang, "¿Cómo presupuesto si mi sueldo cambia cada mes?", "How do I budget when pay changes every month?"), L(lang, "<p>Usa el sueldo base (o el mes más bajo de los últimos 6) para los gastos fijos y reparte lo variable con una regla fija cuando llegue.</p>", "<p>Use your base (or your lowest month of the last 6) for fixed costs and split the variable part with a fixed rule when it arrives.</p>")),
                      (L(lang, "¿Qué diferencia hay con un presupuesto freelance?", "How is this different from a freelancer budget?"), L(lang, "<p>Con sueldo variable tienes un fijo garantizado y no apartas impuestos (te los retienen). Un freelance no tiene fijo y debe crear su propio sueldo con un fondo.</p>", "<p>With variable pay you have a guaranteed base and taxes are usually withheld. A freelancer has no base and must create one with a fund.</p>")),
                      (L(lang, "¿Puedo usar las comisiones para gastos del mes?", "Can I use commissions for monthly bills?"), L(lang, "<p>Solo la parte de colchón, y solo si un mes la base no alcanza. Si pasa seguido, tus gastos fijos están por encima de tu base.</p>", "<p>Only the buffer part, and only if the base falls short. If that happens often, your fixed costs are higher than your base.</p>"))],
                 rel=["freelance", "503020", "emergencia"])
    elif k == "503020":
        ingresos = [1200, 2000, 4500]
        rows = []
        for i in ingresos:
            for nm, sp in (("50/30/20", (50, 30, 20)), ("60/20/20", (60, 20, 20)), ("70/20/10", (70, 20, 10))):
                rows.append((nf(i, lang), nm, nf(i * sp[0] / 100, lang), nf(i * sp[1] / 100, lang), nf(i * sp[2] / 100, lang)))
        tab_c = tabla([L(lang, "Ingreso", "Income"), L(lang, "Regla", "Rule"), L(lang, "Necesidades", "Needs"), L(lang, "Deseos", "Wants"), L(lang, "Ahorro", "Savings")], rows, (0, 2, 3, 4))
        det = [(L(lang, "Alquiler o hipoteca", "Rent or mortgage"), L(lang, "Necesidad", "Need"), 600), (L(lang, "Supermercado", "Groceries"), L(lang, "Necesidad", "Need"), 250), (L(lang, "Servicios e internet", "Utilities and internet"), L(lang, "Necesidad", "Need"), 90), (L(lang, "Transporte", "Transport"), L(lang, "Necesidad", "Need"), 60),
               (L(lang, "Restaurantes y delivery", "Restaurants and delivery"), L(lang, "Deseo", "Want"), 220), (L(lang, "Suscripciones", "Subscriptions"), L(lang, "Deseo", "Want"), 40), (L(lang, "Ropa y compras", "Clothes and shopping"), L(lang, "Deseo", "Want"), 140), (L(lang, "Salidas", "Going out"), L(lang, "Deseo", "Want"), 200),
               (L(lang, "Fondo de emergencia", "Emergency fund"), L(lang, "Ahorro", "Savings"), 250), (L(lang, "Pago extra de tarjeta", "Extra card payment"), L(lang, "Ahorro", "Savings"), 150)]
        tab_d = tabla([L(lang, "Gasto", "Expense"), L(lang, "Grupo", "Bucket"), L(lang, "Monto", "Amount")], [(E(a), b, nf(c, lang)) for a, b, c in det], (2,))
        d.update(title=L(lang, "Plantilla de presupuesto 50/30/20: ejemplo y variantes 70/20/10", "50/30/20 Budget Template With Example and 60/20/20, 70/20/10"),
                 desc=L(lang, "Plantilla 50/30/20 con un mes completo clasificado gasto por gasto y una tabla que compara 50/30/20, 60/20/20 y 70/20/10 con tres ingresos.", "50/30/20 budget template with a full month sorted expense by expense, and a table comparing 50/30/20, 60/20/20 and 70/20/10 on three incomes."),
                 h1=L(lang, "Plantilla de presupuesto 50/30/20", "50/30/20 budget template"),
                 lead=L(lang, "Cómo clasificar cada gasto real en necesidades, deseos y ahorro, y qué variante usar si con tu ingreso el 50 % no alcanza.", "How to sort each real expense into needs, wants and savings, and which variant to use if 50% isn't enough on your income."),
                 tool=rep(L(lang, "Tu 50/30/20 (cambia los % para probar variantes)", "Your 50/30/20 (edit the % to try variants)")),
                 cuerpo=L(lang, f"""<h2>Ejemplo resuelto: un mes con 2.000</h2><p>Necesidades: 1.000; deseos: 600; ahorro: 400. Así se clasificaron los gastos reales del mes:</p>{tab_d}
<p>Necesidades sumaron {nf(1000, 'es')} (justo 50 %), deseos {nf(600, 'es')} (30 %) y ahorro {nf(400, 'es')} (20 %). Lo que define una necesidad es que no puedes dejar de pagarlo el mes que viene sin consecuencias: el supermercado sí, el delivery no.</p>
<h2>Qué variante usar según tu ingreso</h2>{tab_c}
<p>Con 1.200, el 50 % (600) muchas veces no paga ni el alquiler: ahí 70/20/10 es más realista. Con 4.500, el 50/30/20 deja 900 de ahorro; si tus necesidades son bajas, puedes pasar a 50/20/30 y ahorrar 1.350.</p>
<p>Para un cálculo rápido con tu ingreso usa la <a href="/herramientas/calculadora-regla-50-30-20/">calculadora 50/30/20</a>; esta página es para armar la plantilla completa.</p>""",
                          f"""<h2>Worked example: one month on 2,000</h2><p>Needs: 1,000; wants: 600; savings: 400. Here's how the month's real expenses were sorted:</p>{tab_d}
<p>Needs came to 1,000 (exactly 50%), wants to 600 (30%) and savings to 400 (20%). A need is something you can't skip next month without consequences: groceries yes, delivery no.</p>
<h2>Which variant fits your income</h2>{tab_c}
<p>On 1,200, 50% (600) often doesn't even cover rent: 70/20/10 is more realistic. On 4,500, 50/30/20 saves 900; if your needs are low, switch to 50/20/30 and save 1,350.</p>
<p>For a quick check with your income use the <a href="/en/tools/50-30-20-budget-calculator/">50/30/20 calculator</a>; this page is for building the full template.</p>"""),
                 faq=[(L(lang, "¿Las deudas van en necesidades o en ahorro?", "Do debt payments go in needs or savings?"), L(lang, "<p>El pago mínimo va en necesidades. Lo que pagas por encima del mínimo va en el 20 % de ahorro, porque te ahorra intereses.</p>", "<p>The minimum payment is a need. Anything above the minimum goes in the 20% savings bucket, because it saves you interest.</p>")),
                      (L(lang, "¿Qué hago si mis necesidades superan el 50 %?", "What if my needs are over 50%?"), L(lang, "<p>Usa 60/20/20 o 70/20/10 mientras bajas algún gasto fijo. Lo importante es mantener algo de ahorro cada mes.</p>", "<p>Use 60/20/20 or 70/20/10 while you lower a fixed cost. What matters is saving something every month.</p>")),
                      (L(lang, "¿El 50/30/20 se calcula sobre el sueldo bruto o neto?", "Is 50/30/20 based on gross or net pay?"), L(lang, "<p>Sobre el neto: lo que cobras después de impuestos y aportes.</p>", "<p>On net pay: what you take home after taxes and deductions.</p>"))],
                 rel=["sobres", "estudiantes", "bola"])
    elif k == "sobres":
        tab = tabla(hd, _filas_monto(lang, filas, ing), (1, 2, 3))
        sem = [(L(lang, "Semana 1", "Week 1"), 112, 101), (L(lang, "Semana 2", "Week 2"), 112, 126), (L(lang, "Semana 3", "Week 3"), 112, 98), (L(lang, "Semana 4", "Week 4"), 112, 109)]
        sald = 0
        rows = []
        for n, a, g in sem:
            sald += a - g
            rows.append((n, nf(a, lang), nf(g, lang), nf(sald, lang)))
        tab_s = tabla([L(lang, "Semana", "Week"), L(lang, "Entra al sobre", "Into envelope"), L(lang, "Gastado", "Spent"), L(lang, "Saldo acumulado", "Running balance")], rows, (1, 2, 3))
        d.update(title=L(lang, "Método de los sobres: plantilla, montos por semana y ejemplo", "Envelope Budgeting Method: Template, Weekly Amounts and Example"),
                 desc=L(lang, "Cómo usar el método de los sobres: qué gastos van en sobres, cuánto poner por semana con 2.200 al mes y qué hacer si un sobre se vacía antes de tiempo.", "How to use the envelope method: which expenses go in envelopes, how much per week on 2,200 a month, and what to do when an envelope runs out early."),
                 h1=L(lang, "Método de los sobres", "Envelope budgeting method"),
                 lead=L(lang, "Un sobre (físico o digital) por cada gasto variable. Cuando el sobre se vacía, ese gasto se termina hasta la próxima carga.", "One envelope (cash or digital) for each variable expense. When it's empty, that spending stops until the next refill."),
                 tool=rep(L(lang, "Cuánto va en cada sobre", "How much goes in each envelope")),
                 cuerpo=L(lang, f"""<h2>Ejemplo resuelto: 2.200 al mes</h2><p>Los gastos fijos (alquiler, servicios, cuotas) se pagan por débito automático y el ahorro se transfiere el día de cobro. Solo los gastos variables van en sobres, que se cargan cada semana:</p>{tab}
<h2>Cómo se ve un mes del sobre de supermercado</h2><p>484 al mes son unos 112 por semana. Lo que sobra una semana pasa a la siguiente:</p>{tab_s}
<p>La semana 2 se gastó de más (126), pero el saldo de la semana 1 lo cubrió. Al cierre quedan {nf(sald, 'es')}: van al ahorro o se suman al sobre del mes siguiente.</p>
<h2>Sobres en papel o digitales</h2><ul><li><b>Efectivo:</b> el más efectivo para frenar gastos, porque ves el dinero bajar.</li><li><b>Subcuentas o "apartados" del banco:</b> una por sobre; pagas con la tarjeta y miras el saldo.</li><li><b>Planilla:</b> una columna por sobre y anotas cada gasto el mismo día.</li></ul>
<h2>Si un sobre se vacía</h2><p>No lo recargues del ahorro. Pasa dinero de otro sobre (por ejemplo de Comidas fuera a Supermercado) y anota el cambio: el mes siguiente ajusta los montos.</p>""",
                          f"""<h2>Worked example: 2,200 a month</h2><p>Fixed bills (rent, utilities, loan payments) go out on autopay and savings are transferred on payday. Only variable spending goes in envelopes, refilled weekly:</p>{tab}
<h2>One month of the groceries envelope</h2><p>484 a month is about 112 a week. Whatever's left one week rolls into the next:</p>{tab_s}
<p>Week 2 went over (126), but week 1's leftover covered it. The month ends with {nf(sald, 'en')} left: move it to savings or next month's envelope.</p>
<h2>Cash or digital envelopes</h2><ul><li><b>Cash:</b> the most effective brake, because you see the money go.</li><li><b>Bank sub-accounts or "pots":</b> one per envelope; pay by card and check the balance.</li><li><b>Spreadsheet:</b> one column per envelope, log every purchase the same day.</li></ul>
<h2>If an envelope runs dry</h2><p>Don't refill it from savings. Move money from another envelope (say Eating out to Groceries) and note it: adjust the amounts next month.</p>"""),
                 faq=[(L(lang, "¿Qué gastos van en los sobres?", "Which expenses go in envelopes?"), L(lang, "<p>Los variables que tiendes a pasarte: supermercado, comidas fuera, ropa, regalos, ocio. Los fijos y el ahorro van por débito automático.</p>", "<p>The variable ones you tend to overspend on: groceries, eating out, clothes, gifts, fun. Fixed bills and savings go on autopay.</p>")),
                      (L(lang, "¿Cada cuánto se cargan los sobres?", "How often do I refill envelopes?"), L(lang, "<p>Cada semana o cada cobro. Semanal funciona mejor: un mes = 4,33 semanas, así que divide el monto mensual por 4,33.</p>", "<p>Weekly or every payday. Weekly works best: a month is 4.33 weeks, so divide the monthly amount by 4.33.</p>")),
                      (L(lang, "¿Qué hago con lo que sobra en un sobre?", "What do I do with leftover money?"), L(lang, "<p>Pásalo al ahorro o déjalo en el sobre para el mes siguiente. Lo que no conviene es gastarlo en otra categoría sin anotarlo.</p>", "<p>Move it to savings or keep it in the envelope for next month. Just don't spend it on another category without logging it.</p>"))],
                 rel=["503020", "familia", "estudiantes"])
    elif k == "bola":
        mins = sum(x[4] for x in DEUDAS)
        mb, ib, ob = simular([(a, c, r, m) for a, _, c, r, m in DEUDAS], 150, "bola")
        ma, ia, _ = simular([(a, c, r, m) for a, _, c, r, m in DEUDAS], 150, "avalancha")
        m0, i0, _ = simular([(a, c, r, m) for a, _, c, r, m in DEUDAS], 0, "bola")
        tab_d = tabla([L(lang, "Deuda", "Debt"), L(lang, "Saldo", "Balance"), L(lang, "Tasa anual", "APR"), L(lang, "Pago mínimo", "Min. payment"), L(lang, "Saldada en el mes (bola de nieve)", "Paid off in month (snowball)")],
                      [(L(lang, a, b), nf(c, lang), pct(r, lang), nf(m, lang), str(dict(ob).get(i, "–"))) for i, (a, b, c, r, m) in enumerate(DEUDAS)], (1, 2, 3, 4))
        tab_c = tabla([L(lang, "Estrategia", "Strategy"), L(lang, "Meses", "Months"), L(lang, "Intereses", "Interest")],
                      [(L(lang, f"Solo pagos mínimos ({nf(mins, lang)}/mes)", f"Minimums only ({nf(mins, lang)}/month)"), str(m0), nf(i0, lang)), (L(lang, "Bola de nieve (+150 extra)", "Snowball (+150 extra)"), str(mb), nf(ib, lang)), (L(lang, "Avalancha (+150 extra)", "Avalanche (+150 extra)"), str(ma), nf(ia, lang))], (1, 2))
        d.update(title=L(lang, "Método bola de nieve para deudas: calculadora y ejemplo con 3 deudas", "Debt Snowball Method: Calculator and Example With 3 Debts"),
                 desc=L(lang, "Calcula cuándo terminas de pagar tus deudas con el método bola de nieve y compáralo con la avalancha. Ejemplo resuelto con dos tarjetas y un préstamo.", "Work out when you'll be debt-free with the snowball method and compare it with the avalanche. Worked example with two cards and a loan."),
                 h1=L(lang, "Método bola de nieve para pagar deudas", "Debt snowball method"),
                 lead=L(lang, "Pagas el mínimo en todas y todo el extra a la deuda más chica. Cuando la saldas, su pago se suma a la siguiente: la bola crece.", "Pay the minimum on everything and put all extra money on the smallest debt. When it's gone, its payment rolls into the next: the snowball grows."),
                 tool=tool_bola(lang, [(L(lang, a, b), c, r, m) for a, b, c, r, m in DEUDAS], 150),
                 cuerpo=L(lang, f"""<h2>Ejemplo resuelto: 4.500 en tres deudas</h2><p>Laura tiene dos tarjetas y un préstamo. Paga {nf(mins, 'es')} de mínimos y puede sumar 150 extra por mes ({nf(mins + 150, 'es')} en total).</p>{tab_d}
<p>Primero salda la Tarjeta A (la más chica). Sus 30 de mínimo más los 150 extra pasan a la Tarjeta B, y después todo va al préstamo.</p>
<h2>Bola de nieve, avalancha o solo mínimos</h2>{tab_c}
<p>Con solo los mínimos tardaría {m0} meses y pagaría {nf(i0, 'es')} de intereses. Con 150 extra y bola de nieve termina en {mb} meses. La avalancha (tasa más alta primero) ahorra {nf(ib - ia, 'es')} más de intereses en este caso porque la Tarjeta B, la más cara, es la segunda más chica. La bola de nieve gana en motivación: la primera deuda desaparece en pocos meses.</p>
<h2>Cómo aplicarlo</h2><ol><li>Lista tus deudas de menor a mayor saldo.</li><li>Arma un fondo inicial pequeño (por ejemplo 500) para no volver a endeudarte ante un imprevisto.</li><li>Fija el pago extra con débito automático el día de cobro.</li><li>No uses las tarjetas mientras dure el plan.</li></ol>""",
                          f"""<h2>Worked example: 4,500 across three debts</h2><p>Laura has two cards and a loan. She pays {nf(mins, 'en')} in minimums and can add 150 extra a month ({nf(mins + 150, 'en')} in total).</p>{tab_d}
<p>She clears Card A (the smallest) first. Its 30 minimum plus the 150 extra roll into Card B, then everything goes to the loan.</p>
<h2>Snowball, avalanche or minimums only</h2>{tab_c}
<p>Paying only the minimums would take {m0} months and {nf(i0, 'en')} in interest. With 150 extra and the snowball, she's done in {mb} months. The avalanche (highest rate first) saves {nf(ib - ia, 'en')} more in interest here because Card B, the most expensive, is also the second smallest. The snowball wins on motivation: the first debt is gone within months.</p>
<h2>How to apply it</h2><ol><li>List your debts from smallest to largest balance.</li><li>Build a small starter fund (say 500) so a surprise doesn't push you back into debt.</li><li>Set the extra payment on autopay on payday.</li><li>Don't use the cards while the plan runs.</li></ol>"""),
                 faq=[(L(lang, "¿Qué es mejor, bola de nieve o avalancha?", "Which is better, snowball or avalanche?"), L(lang, f"<p>La avalancha siempre paga igual o menos intereses (en el ejemplo, {nf(ib - ia, 'es')} menos). La bola de nieve da victorias rápidas y ayuda a no abandonar. Elige la que vayas a sostener.</p>", f"<p>The avalanche always pays the same or less interest (here, {nf(ib - ia, 'en')} less). The snowball gives quick wins that keep you going. Pick the one you'll stick with.</p>")),
                      (L(lang, "¿Cuánto dinero extra necesito?", "How much extra do I need?"), L(lang, f"<p>Cualquier monto acelera. En el ejemplo, 150 extra pasan el plazo de {m0} a {mb} meses y ahorran {nf(i0 - ib, 'es')} de intereses. Prueba otros montos en la calculadora.</p>", f"<p>Any amount helps. In the example, 150 extra cuts the time from {m0} to {mb} months and saves {nf(i0 - ib, 'en')} in interest. Try other amounts in the calculator.</p>")),
                      (L(lang, "¿La hipoteca entra en la bola de nieve?", "Does the mortgage go in the snowball?"), L(lang, "<p>Normalmente no: se deja con su pago normal y el método se usa para tarjetas, préstamos personales y compras en cuotas.</p>", "<p>Usually not: keep paying it as normal and use the method for cards, personal loans and installment purchases.</p>"))],
                 rel=["emergencia", "503020", "variable"])
    elif k == "emergencia":
        tot = sum(v for _, _, v in ESENCIALES)
        tab_e = tabla([L(lang, "Gasto esencial", "Essential cost"), L(lang, "Por mes", "Per month")], [(E(L(lang, a, b)), nf(v, lang)) for a, b, v in ESENCIALES] + [(f"<b>{L(lang, 'Total', 'Total')}</b>", f"<b>{nf(tot, lang)}</b>")], (1,))
        rows = []
        for ms in (3, 6):
            for ap in (200, 350, 500):
                rows.append((f"{ms} {L(lang, 'meses', 'months')}", nf(tot * ms, lang), nf(ap, lang), str(-(-tot * ms // ap))))
        tab_p = tabla([L(lang, "Cobertura", "Coverage"), L(lang, "Meta", "Goal"), L(lang, "Ahorro mensual", "Monthly saving"), L(lang, "Meses para llegar", "Months to get there")], rows, (1, 2, 3))
        d.update(title=L(lang, "Fondo de emergencia: cuánto ahorrar y en cuántos meses (calculadora)", "Emergency Fund: How Much to Save and How Fast (Calculator)"),
                 desc=L(lang, "Calcula tu fondo de emergencia: 3 o 6 meses de gastos esenciales, cuánto ahorrar por mes y en cuánto tiempo llegas. Ejemplo con 1.400 de gastos al mes.", "Work out your emergency fund: 3 or 6 months of essential costs, how much to save monthly and how long it takes. Example with 1,400 a month in essentials."),
                 h1=L(lang, "Fondo de emergencia: cuánto y cómo ahorrarlo", "Emergency fund: how much and how to build it"),
                 lead=L(lang, "El fondo se calcula con tus gastos esenciales, no con tu sueldo. Aquí ves cuánto necesitas y cuántos meses tardas según lo que puedas apartar.", "Your fund is based on essential costs, not your salary. See how much you need and how many months it takes at different saving rates."),
                 tool=tool_meta(lang, tot * 3, 12, 0, L(lang, "tu moneda", "your currency"), L(lang, "Tienes que apartar", "You need to set aside")),
                 cuerpo=L(lang, f"""<h2>Paso 1: tus gastos esenciales</h2><p>Solo lo que pagarías sí o sí si mañana te quedas sin ingresos. En el ejemplo:</p>{tab_e}
<h2>Paso 2: cuántos meses cubrir</h2><ul><li><b>3 meses</b> ({nf(tot * 3, 'es')}): sueldo estable, dos ingresos en el hogar, sin hijos.</li><li><b>6 meses</b> ({nf(tot * 6, 'es')}): un solo ingreso, hijos, trabajo independiente o sector con despidos frecuentes.</li></ul>
<h2>Paso 3: en cuánto tiempo llegas</h2>{tab_p}
<p>Ahorrando 350 por mes, el fondo de 3 meses está listo en {-(-tot * 3 // 350)} meses. Si vas a pagar deudas con el método bola de nieve, primero junta un fondo inicial de 500 y después vuelve aquí.</p>
<h2>Dónde guardarlo</h2><p>En una cuenta separada, que puedas retirar en uno o dos días y que no pierda contra la inflación si tu país la tiene alta: cuenta remunerada, depósito con retiro anticipado o un instrumento de liquidez diaria. No en inversiones que puedan bajar justo cuando lo necesites.</p>""",
                          f"""<h2>Step 1: your essential costs</h2><p>Only what you'd have to pay no matter what if your income stopped tomorrow. In the example:</p>{tab_e}
<h2>Step 2: how many months to cover</h2><ul><li><b>3 months</b> ({nf(tot * 3, 'en')}): stable job, two incomes, no kids.</li><li><b>6 months</b> ({nf(tot * 6, 'en')}): single income, kids, self-employed or a field with frequent layoffs.</li></ul>
<h2>Step 3: how long it takes</h2>{tab_p}
<p>Saving 350 a month, the 3-month fund is ready in {-(-tot * 3 // 350)} months. If you're paying off debt with the snowball method, build a 500 starter fund first and come back here after.</p>
<h2>Where to keep it</h2><p>In a separate account you can withdraw from in a day or two, ideally one that earns interest: a high-yield savings account or a money market fund. Not in investments that might drop right when you need the money.</p>"""),
                 faq=[(L(lang, "¿Cuánto dinero debe tener un fondo de emergencia?", "How big should an emergency fund be?"), L(lang, f"<p>Entre 3 y 6 meses de gastos esenciales. Con 1.400 al mes, entre {nf(tot * 3, 'es')} y {nf(tot * 6, 'es')}.</p>", f"<p>3 to 6 months of essential costs. On 1,400 a month, between {nf(tot * 3, 'en')} and {nf(tot * 6, 'en')}.</p>")),
                      (L(lang, "¿Primero fondo de emergencia o pagar deudas?", "Emergency fund or debt first?"), L(lang, "<p>Un fondo inicial pequeño primero (para no endeudarte de nuevo), luego las deudas caras y después el fondo completo.</p>", "<p>A small starter fund first (so you don't borrow again), then high-interest debt, then the full fund.</p>")),
                      (L(lang, "¿Qué cuenta como emergencia?", "What counts as an emergency?"), L(lang, "<p>Perder ingresos, salud, reparaciones urgentes de la casa o el auto. Vacaciones, regalos o un teléfono nuevo no: esos van en metas de ahorro aparte.</p>", "<p>Lost income, health costs, urgent home or car repairs. Vacations, gifts or a new phone don't count: those are separate savings goals.</p>"))],
                 rel=["bola", "freelance", "viaje"])
    elif k == "viaje":
        sub = sum(v for _, _, v in VIAJE)
        imp = round(sub * .1)
        tot = sub + imp
        tab_v = tabla([L(lang, "Concepto", "Item"), L(lang, "Monto", "Amount")], [(E(L(lang, a, b)), nf(v, lang)) for a, b, v in VIAJE] + [(L(lang, "Imprevistos (10 %)", "Contingency (10%)"), nf(imp, lang)), (f"<b>{L(lang, 'Total del viaje', 'Trip total')}</b>", f"<b>{nf(tot, lang)}</b>")], (1,))
        rows = [(str(ms), nf(tot / ms, lang), nf(tot / ms / (52 / 12), lang)) for ms in (4, 6, 8, 12)]
        tab_p = tabla([L(lang, "Meses hasta el viaje", "Months until the trip"), L(lang, "Ahorro por mes", "Save per month"), L(lang, "Por semana", "Per week")], rows, (0, 1, 2))
        d.update(title=L(lang, "Ahorro para un viaje: presupuesto con ejemplo y calculadora por mes", "Saving for a Trip: Travel Budget Example and Monthly Calculator"),
                 desc=L(lang, f"Cuánto ahorrar para un viaje: presupuesto de 7 días con vuelos, alojamiento, comida e imprevistos ({nf(tot, 'es')} en total) y ahorro mensual según la fecha.", f"How much to save for a trip: a 7-day travel budget with flights, lodging, food and contingency ({nf(tot, 'en')} in total) and monthly savings by date."),
                 h1=L(lang, "Ahorro para un viaje", "Saving for a trip"),
                 lead=L(lang, "Primero el presupuesto del viaje, después la fecha. Con esos dos datos sabes cuánto apartar por mes y por semana.", "First the trip budget, then the date. With those two numbers you know how much to set aside each month and week."),
                 tool=tool_meta(lang, tot, 8, 0, L(lang, "tu moneda", "your currency"), L(lang, "Ahorro necesario", "You need to save")),
                 cuerpo=L(lang, f"""<h2>Ejemplo resuelto: viaje de 7 noches</h2>{tab_v}
<p>El 10 % de imprevistos cubre cambios de tarifa, un taxi de más o el tipo de cambio si viajas a otro país.</p>
<h2>Cuánto ahorrar según la fecha</h2>{tab_p}
<p>Si viajas en 8 meses, apartas {nf(tot / 8, 'es')} por mes, unos {nf(tot / 8 / (52 / 12), 'es')} por semana. Con 4 meses el esfuerzo se duplica: conviene definir la fecha con tiempo.</p>
<h2>Trucos que sí mueven la cifra</h2><ul><li><b>Pasajes primero:</b> son el gasto más grande y el que más sube cerca de la fecha. Cómpralos cuando tengas ese monto ahorrado y sigue con el resto.</li><li><b>Cuenta aparte con nombre:</b> "Viaje julio" en una subcuenta o apartado del banco.</li><li><b>Transferencia automática el día de cobro:</b> el monto mensual de la tabla, antes de gastar.</li></ul>""",
                          f"""<h2>Worked example: a 7-night trip</h2>{tab_v}
<p>The 10% contingency covers fare changes, an extra taxi or exchange rates if you travel abroad.</p>
<h2>How much to save by date</h2>{tab_p}
<p>Traveling in 8 months, you set aside {nf(tot / 8, 'en')} a month, about {nf(tot / 8 / (52 / 12), 'en')} a week. With 4 months the effort doubles: set the date early.</p>
<h2>Tips that actually move the number</h2><ul><li><b>Flights first:</b> they're the biggest cost and rise closer to the date. Book once you've saved that amount, then keep going.</li><li><b>A separate, named account:</b> "July trip" as a bank sub-account or pot.</li><li><b>Automatic transfer on payday:</b> the monthly amount from the table, before you spend.</li></ul>"""),
                 faq=[(L(lang, "¿Cuánto ahorrar por mes para un viaje?", "How much should I save monthly for a trip?"), L(lang, f"<p>Costo total ÷ meses que faltan. En el ejemplo, {nf(tot, 'es')} ÷ 8 = {nf(tot / 8, 'es')} por mes.</p>", f"<p>Total cost ÷ months left. In the example, {nf(tot, 'en')} ÷ 8 = {nf(tot / 8, 'en')} a month.</p>")),
                      (L(lang, "¿Qué incluir en el presupuesto de un viaje?", "What goes in a travel budget?"), L(lang, "<p>Transporte, alojamiento, comida por día, transporte local, actividades, seguro y un 10 % de imprevistos.</p>", "<p>Transport, lodging, food per day, local transport, activities, insurance and a 10% contingency.</p>")),
                      (L(lang, "¿Uso el fondo de emergencia para viajar?", "Can I use my emergency fund for a trip?"), L(lang, "<p>No: el viaje es una meta planificada y va en su propia cuenta. El fondo de emergencia queda intacto.</p>", "<p>No: a trip is a planned goal with its own account. Leave the emergency fund alone.</p>"))],
                 rel=["emergencia", "pareja", "sobres"])
    return d


# =========================================================================== 3) METAS Y HÁBITOS 2027
META = {
    "ahorro": ("ahorro", "savings", 3600, 12, 0, "tu moneda", "your currency", 0),
    "ejercicio": ("ejercicio", "exercise", 7800, 12, 0, "minutos", "minutes", 0),
    "lectura": ("lectura", "reading", 7200, 12, 0, "páginas", "pages", 0),
    "negocio": ("negocio-propio", "side-business", 6000, 12, 0, "tu moneda", "your currency", 0),
}
WHO = ("OMS: Actividad física, nota descriptiva", "https://www.who.int/es/news-room/fact-sheets/detail/physical-activity")
WHO_EN = ("WHO: Physical activity fact sheet", "https://www.who.int/news-room/fact-sheets/detail/physical-activity")
LALLY = ("Lally et al. (2010), European Journal of Social Psychology: How are habits formed", "https://doi.org/10.1002/ejsp.674")


def _trimestres(lang, total, unidad, dec=0):
    rows, acc = [], 0
    for q in range(4):
        acc += total / 4
        rows.append((f"T{q + 1}" if lang == "es" else f"Q{q + 1}", L(lang, ["enero a marzo", "abril a junio", "julio a septiembre", "octubre a diciembre"][q], ["Jan to Mar", "Apr to Jun", "Jul to Sep", "Oct to Dec"][q]), nf(total / 4, lang, dec), nf(acc, lang, dec)))
    return tabla([L(lang, "Trimestre", "Quarter"), L(lang, "Meses", "Months"), f"{L(lang, 'Meta del trimestre', 'Quarter target')} ({unidad})", L(lang, "Acumulado", "Running total")], rows, (2, 3))


def meta_page(k, lang):
    s_es, s_en, total, meses, hecho, u_es, u_en, dec = META[k]
    u = L(lang, u_es, u_en)
    prod = "planner" if lang == "es" else "goals"
    d = dict(grupo="metas", lang=lang, slug=s_es if lang == "es" else s_en, prod=prod, tools_js=False, alt_ok=True, clave=k, fuentes=[LALLY])
    tq = _trimestres(lang, total, u, dec)
    tool = tool_meta(lang, total, meses, hecho, u, L(lang, "Tu ritmo para 2027", "Your 2027 pace"), dec)
    W = 52
    if k == "ahorro":
        rows = [(nf(m, lang), nf(m * 12, lang), nf(m * 12 / W, lang, 2), nf(m * 12 / 365, lang, 2)) for m in (100, 200, 300, 500)]
        tab = tabla([L(lang, "Por mes", "Per month"), L(lang, "En 2027", "In 2027"), L(lang, "Por semana", "Per week"), L(lang, "Por día", "Per day")], rows, (0, 1, 2, 3))
        d.update(title=L(lang, "Metas de ahorro 2027: cómo dividir tu meta por mes, semana y día", "2027 Savings Goals: Break Your Goal Into Months, Weeks and Days"),
                 desc=L(lang, "Convierte tu meta de ahorro 2027 en montos por trimestre, mes, semana y día, con ejemplo de 3.600 en el año y hábitos que la sostienen.", "Turn your 2027 savings goal into quarterly, monthly, weekly and daily amounts, with a worked example of 3,600 for the year and habits that keep it on track."),
                 h1=L(lang, "Metas de ahorro para 2027", "2027 savings goals"),
                 lead=L(lang, "Una meta anual se cumple con un monto chico y fijo, repetido. Aquí lo calculas y lo conviertes en hábito.", "A yearly goal is met with a small fixed amount, repeated. Work it out here and turn it into a habit."))
        cuerpo = L(lang, f"""<h2>Ejemplo resuelto: 3.600 en 2027</h2><p>3.600 ÷ 12 = <b>300 por mes</b>, unos 69 por semana o 9,86 por día. Repartido por trimestre:</p>{tq}
<h2>Cuánto juntas con distintos montos</h2>{tab}
<h2>Hábitos que sostienen la meta</h2><ul><li><b>Transferencia automática el día de cobro</b> (no a fin de mes, cuando ya no queda).</li><li><b>Revisión del domingo:</b> 5 minutos para anotar el saldo en tu tracker.</li><li><b>Regla de las 48 horas</b> para compras no planeadas de más de 50.</li></ul>
<h2>Si te atrasas</h2><p>No dupliques el mes siguiente: reparte lo que falta entre los meses que quedan (la calculadora lo hace si escribes lo que ya llevas). Si en junio llevas 1.400 de 1.800, te faltan 2.200 en 6 meses: 367 por mes.</p>""",
                   f"""<h2>Worked example: 3,600 in 2027</h2><p>3,600 ÷ 12 = <b>300 a month</b>, about 69 a week or 9.86 a day. By quarter:</p>{tq}
<h2>What different amounts add up to</h2>{tab}
<h2>Habits that keep the goal alive</h2><ul><li><b>Automatic transfer on payday</b> (not at month end, when nothing's left).</li><li><b>Sunday check-in:</b> 5 minutes to log your balance in your tracker.</li><li><b>48-hour rule</b> for unplanned purchases over 50.</li></ul>
<h2>If you fall behind</h2><p>Don't double up next month: spread what's left over the remaining months (the calculator does it if you enter what you've saved). If by June you have 1,400 of 1,800, you need 2,200 in 6 months: 367 a month.</p>""")
        faq = [(L(lang, "¿Cuánto ahorrar por semana para juntar 3.600 en un año?", "How much a week to save 3,600 in a year?"), L(lang, "<p>3.600 ÷ 52 = 69,23 por semana.</p>", "<p>3,600 ÷ 52 = 69.23 a week.</p>")),
               (L(lang, "¿Meta de ahorro en monto o en porcentaje?", "Savings goal as an amount or a percentage?"), L(lang, "<p>Si tu ingreso es fijo, en monto. Si es variable, en porcentaje de cada cobro (por ejemplo 10 %), con un mínimo mensual.</p>", "<p>Fixed income: an amount. Variable income: a percentage of each payment (say 10%), with a monthly minimum.</p>")),
               (L(lang, "¿Cuántas metas de ahorro tener a la vez?", "How many savings goals at once?"), L(lang, "<p>Dos o tres como máximo, cada una en su cuenta: por ejemplo fondo de emergencia, viaje y un gasto anual.</p>", "<p>Two or three at most, each in its own account: say emergency fund, trip and a yearly expense.</p>"))]
        rel = ["negocio", "ejercicio", "lectura"]
    elif k == "ejercicio":
        rows = [(L(lang, "Mínimo recomendado", "Recommended minimum"), "150", "21,4" if lang == "es" else "21.4", "7.800" if lang == "es" else "7,800"), (L(lang, "Rango alto", "Upper range"), "300", "42,9" if lang == "es" else "42.9", "15.600" if lang == "es" else "15,600"),
                (L(lang, "Plan del ejemplo: 3 × 50 min", "Example plan: 3 × 50 min"), "150", "21,4" if lang == "es" else "21.4", "7.800" if lang == "es" else "7,800")]
        tab = tabla([L(lang, "Nivel", "Level"), L(lang, "Min/semana", "Min/week"), L(lang, "Min/día", "Min/day"), L(lang, "Min en 2027", "Min in 2027")], rows, (1, 2, 3))
        d["fuentes"] = [WHO if lang == "es" else WHO_EN, LALLY]
        d.update(title=L(lang, "Metas de ejercicio 2027: minutos por semana y plan por trimestre", "2027 Exercise Goals: Minutes per Week and a Quarterly Plan"),
                 desc=L(lang, "Meta de ejercicio 2027 basada en la recomendación de la OMS (150 a 300 minutos por semana): 7.800 minutos en el año, plan por trimestre y calculadora.", "A 2027 exercise goal based on WHO guidance (150 to 300 minutes a week): 7,800 minutes in the year, a quarterly plan and a calculator."),
                 h1=L(lang, "Metas de ejercicio para 2027", "2027 exercise goals"),
                 lead=L(lang, "Una meta medible en minutos, con el mínimo que recomienda la OMS como punto de partida.", "A goal you can measure in minutes, using the WHO minimum as the starting point."))
        cuerpo = L(lang, f"""<h2>De dónde sale la meta</h2><p>La OMS recomienda a los adultos entre 150 y 300 minutos semanales de actividad aeróbica moderada (o 75 a 150 de intensa), más dos días de fortalecimiento muscular. Medido en el año:</p>{tab}
<h2>Ejemplo resuelto: 7.800 minutos en 2027</h2><p>150 minutos × 52 semanas = 7.800. Por trimestre:</p>{tq}
<p>Si empiezas desde cero, no arranques con 150: haz 60 minutos por semana en enero, 100 en febrero y 150 desde marzo. La meta anual baja a unos 7.200 minutos y sigue siendo el mínimo recomendado desde el tercer mes.</p>
<h2>Hábitos para sostenerla</h2><ul><li><b>Días y hora fijos</b> (lunes, miércoles y viernes a las 7:30), anotados en el planner como una cita.</li><li><b>Registro en minutos, no en kilos:</b> marcas lo que controlas.</li><li><b>Cuenta con paciencia:</b> en el estudio de Lally (2010) un hábito tardó en promedio 66 días en volverse automático, con un rango de 18 a 254.</li></ul>""",
                   f"""<h2>Where the goal comes from</h2><p>The WHO recommends adults get 150 to 300 minutes of moderate aerobic activity a week (or 75 to 150 vigorous), plus two days of muscle strengthening. Over a year:</p>{tab}
<h2>Worked example: 7,800 minutes in 2027</h2><p>150 minutes × 52 weeks = 7,800. By quarter:</p>{tq}
<p>Starting from zero? Don't open with 150: do 60 minutes a week in January, 100 in February and 150 from March. The yearly total drops to about 7,200 minutes and you're at the recommended minimum from month three.</p>
<h2>Habits that keep it going</h2><ul><li><b>Fixed days and time</b> (Mon, Wed, Fri at 7:30), in your planner like an appointment.</li><li><b>Track minutes, not pounds:</b> log what you control.</li><li><b>Be patient:</b> in Lally's 2010 study a habit took 66 days on average to become automatic, ranging from 18 to 254.</li></ul>""")
        faq = [(L(lang, "¿Cuánto ejercicio por semana recomienda la OMS?", "How much exercise a week does the WHO recommend?"), L(lang, "<p>Entre 150 y 300 minutos de actividad moderada o entre 75 y 150 de intensa, más fortalecimiento muscular dos días por semana.</p>", "<p>150 to 300 minutes of moderate activity or 75 to 150 vigorous, plus muscle strengthening two days a week.</p>")),
               (L(lang, "¿Cuántos minutos por día son 150 por semana?", "How many minutes a day is 150 a week?"), L(lang, "<p>21,4 minutos si entrenas todos los días, o 50 minutos tres veces por semana.</p>", "<p>21.4 minutes if you train daily, or 50 minutes three times a week.</p>")),
               (L(lang, "¿Es mejor meta en kilos o en minutos?", "Goal in pounds or minutes?"), L(lang, "<p>Para el hábito, en minutos o sesiones: dependen de ti. El peso depende de más factores y conviene hablarlo con un profesional de la salud.</p>", "<p>For the habit, minutes or sessions: they depend on you. Weight depends on more factors; talk to a health professional about it.</p>"))]
        rel = ["lectura", "ahorro", "negocio"]
    elif k == "lectura":
        rows = [(str(lb), nf(lb * 300, lang), nf(lb * 300 / 365, lang, 1), nf(lb * 300 / 365 * 1.5, lang)) for lb in (6, 12, 24, 52)]
        tab = tabla([L(lang, "Libros en 2027", "Books in 2027"), L(lang, "Páginas (300 c/u)", "Pages (300 each)"), L(lang, "Páginas por día", "Pages per day"), L(lang, "Minutos por día*", "Minutes per day*")], rows, (0, 1, 2, 3))
        d.update(title=L(lang, "Metas de lectura 2027: cuántas páginas por día para 12, 24 o 52 libros", "2027 Reading Goals: Pages per Day for 12, 24 or 52 Books"),
                 desc=L(lang, "Cuántas páginas por día leer para tu meta de lectura 2027: tabla para 6, 12, 24 y 52 libros, plan por trimestre y calculadora de ritmo.", "How many pages a day to read for your 2027 reading goal: a table for 6, 12, 24 and 52 books, a quarterly plan and a pace calculator."),
                 h1=L(lang, "Metas de lectura para 2027", "2027 reading goals"),
                 lead=L(lang, "Una meta de libros se vuelve fácil cuando la pasas a páginas por día. Aquí tienes el cálculo y un plan por trimestre.", "A books goal gets easy once you turn it into pages per day. Here's the math and a quarterly plan."))
        cuerpo = L(lang, f"""<h2>Cuántas páginas por día según tu meta</h2>{tab}<p class="meta">*Estimado a 1,5 minutos por página; mide tu propio ritmo con un cronómetro durante 10 páginas.</p>
<h2>Ejemplo resuelto: 24 libros (7.200 páginas)</h2><p>7.200 ÷ 365 = <b>19,7 páginas por día</b>, unos 30 minutos. Por trimestre:</p>{tq}
<h2>Hábitos que funcionan</h2><ul><li><b>Anclar la lectura</b> a algo que ya haces: 20 páginas después de cenar o en el transporte.</li><li><b>Contar páginas, no libros:</b> un libro de 600 páginas no te frena la meta si la mides en páginas.</li><li><b>Tener el siguiente libro listo</b> antes de terminar el actual.</li></ul>
<h2>Otras metas de aprendizaje</h2><p>El mismo cálculo sirve para un idioma: 15 minutos por día son 91 horas en el año. O para un curso: 40 horas ÷ 48 semanas = 50 minutos por semana.</p>""",
                   f"""<h2>Pages per day for your goal</h2>{tab}<p class="meta">*Estimated at 1.5 minutes per page; time yourself over 10 pages to get your own pace.</p>
<h2>Worked example: 24 books (7,200 pages)</h2><p>7,200 ÷ 365 = <b>19.7 pages a day</b>, about 30 minutes. By quarter:</p>{tq}
<h2>Habits that work</h2><ul><li><b>Anchor reading</b> to something you already do: 20 pages after dinner or on your commute.</li><li><b>Count pages, not books:</b> a 600-page book won't stall a goal measured in pages.</li><li><b>Have the next book ready</b> before you finish the current one.</li></ul>
<h2>Other learning goals</h2><p>The same math works for a language: 15 minutes a day is 91 hours a year. Or a course: 40 hours ÷ 48 weeks = 50 minutes a week.</p>""")
        faq = [(L(lang, "¿Cuántas páginas por día para leer 52 libros?", "How many pages a day to read 52 books?"), L(lang, "<p>Con libros de 300 páginas, 15.600 ÷ 365 = 42,7 páginas por día, poco más de una hora.</p>", "<p>With 300-page books, 15,600 ÷ 365 = 42.7 pages a day, just over an hour.</p>")),
               (L(lang, "¿Cuántas páginas por día para 12 libros al año?", "How many pages a day for 12 books a year?"), L(lang, "<p>3.600 ÷ 365 = 9,9 páginas por día: unos 15 minutos.</p>", "<p>3,600 ÷ 365 = 9.9 pages a day: about 15 minutes.</p>")),
               (L(lang, "¿Cuentan los audiolibros?", "Do audiobooks count?"), L(lang, "<p>Es tu meta: si cuentan, mídelos en minutos y suma ambos registros en minutos para no mezclar unidades.</p>", "<p>It's your goal: if they count, track them in minutes and log reading in minutes too so units match.</p>"))]
        rel = ["ejercicio", "ahorro", "negocio"]
    else:  # negocio
        rows = [(nf(t, lang), nf(6000 / 12, lang), str(-(-6000 // 12 // t)), str(-(-6000 // t))) for t in (50, 150, 250, 500)]
        tab = tabla([L(lang, "Precio por venta o cliente", "Price per sale or client"), L(lang, "Meta mensual", "Monthly target"), L(lang, "Ventas por mes", "Sales per month"), L(lang, "Ventas en 2027", "Sales in 2027")], rows, (0, 1, 2, 3))
        d["fuentes"] = []
        d.update(title=L(lang, "Metas 2027 para un negocio propio: de ingresos a ventas por semana", "2027 Side Business Goals: From Income Target to Weekly Sales"),
                 desc=L(lang, "Convierte tu meta de ingresos 2027 en ventas y contactos por mes y por semana. Ejemplo resuelto: 6.000 extra en el año con tabla según precio.", "Turn your 2027 income goal into sales and outreach per month and week. Worked example: 6,000 extra in the year, with a table by price."),
                 h1=L(lang, "Metas 2027 para tu negocio propio", "2027 goals for your side business"),
                 lead=L(lang, "Una meta de ingresos no se controla; las acciones que la producen sí. Pasa de \"ganar 6.000\" a \"hablar con 10 clientes por semana\"." if lang == "es" else "", "You can't control an income goal; you can control the actions that drive it. Go from \"earn 6,000\" to \"talk to 10 prospects a week\"."))
        cuerpo = L(lang, f"""<h2>Ejemplo resuelto: 6.000 extra en 2027</h2><p>6.000 ÷ 12 = <b>500 por mes</b>. Cuántas ventas hacen falta depende del precio:</p>{tab}
<p>Con un servicio de 250, son 2 clientes por mes. Si de cada 5 propuestas cierras 1 (20 %), necesitas 10 propuestas por mes, unas 2,3 por semana. <b>Esa es la meta semanal</b>: enviar 3 propuestas.</p>
<h2>Plan por trimestre</h2>{tq}
<p>El primer trimestre suele quedar corto: estás armando oferta y contactos. Si en marzo llevas 900 en lugar de 1.500, la calculadora te muestra el nuevo ritmo: 5.100 en 9 meses = 567 por mes.</p>
<h2>Hábitos de un negocio que crece</h2><ul><li><b>Bloque fijo de ventas</b> (por ejemplo, martes y jueves de 19 a 20) para contactos y propuestas.</li><li><b>Revisión semanal</b> de 3 números: propuestas enviadas, ventas cerradas e ingresos.</li><li><b>Un seguimiento por propuesta</b> a los 3 días: muchas ventas se cierran en el segundo contacto.</li></ul>""",
                   f"""<h2>Worked example: 6,000 extra in 2027</h2><p>6,000 ÷ 12 = <b>500 a month</b>. How many sales that takes depends on price:</p>{tab}
<p>With a 250 service, that's 2 clients a month. If you close 1 in 5 proposals (20%), you need 10 proposals a month, about 2.3 a week. <b>That's the weekly goal</b>: send 3 proposals.</p>
<h2>Quarterly plan</h2>{tq}
<p>Q1 usually falls short while you build your offer and contacts. If by March you have 900 instead of 1,500, the calculator shows the new pace: 5,100 in 9 months = 567 a month.</p>
<h2>Habits of a growing business</h2><ul><li><b>A fixed sales block</b> (say Tue and Thu 7 to 8 pm) for outreach and proposals.</li><li><b>Weekly review</b> of 3 numbers: proposals sent, sales closed and revenue.</li><li><b>One follow-up per proposal</b> after 3 days: many sales close on the second contact.</li></ul>""")
        faq = [(L(lang, "¿Cómo convierto una meta de ingresos en acciones?", "How do I turn an income goal into actions?"), L(lang, "<p>Meta ÷ precio = ventas. Ventas ÷ tasa de cierre = propuestas. Propuestas ÷ semanas = tu meta semanal.</p>", "<p>Goal ÷ price = sales. Sales ÷ close rate = proposals. Proposals ÷ weeks = your weekly goal.</p>")),
               (L(lang, "¿Qué tasa de cierre usar si no la conozco?", "What close rate should I assume?"), L(lang, "<p>Usa una conservadora (10 % a 20 %) y reemplázala por la real después de tus primeras 10 propuestas.</p>", "<p>Use a conservative one (10% to 20%) and replace it with your real rate after your first 10 proposals.</p>")),
               (L(lang, "¿Meta anual o trimestral?", "Yearly or quarterly goal?"), L(lang, "<p>Las dos: la anual da la dirección y la trimestral se revisa y ajusta con lo que aprendiste.</p>", "<p>Both: the yearly one sets direction and the quarterly one gets reviewed and adjusted with what you learn.</p>"))]
        rel = ["ahorro", "lectura", "ejercicio"]
        if lang == "en":
            d["prod"] = "crm"
    d.update(tool=tool, cuerpo=cuerpo, faq=faq, rel=rel)
    return d


# =========================================================================== 4) PLANNER 2027 POR USO
Y = 2027
MES_ES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
MES_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
DIA_ES = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
DIA_EN = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def habiles(a, b):
    n, d = 0, a
    while d <= b:
        if d.weekday() < 5:
            n += 1
        d += dt.timedelta(days=1)
    return n


def mes_tabla(lang):
    rows = []
    for m in range(1, 13):
        ult = calendar.monthrange(Y, m)[1]
        a, b = dt.date(Y, m, 1), dt.date(Y, m, ult)
        hab = habiles(a, b)
        rows.append((L(lang, MES_ES, MES_EN)[m - 1].capitalize(), str(ult), L(lang, DIA_ES, DIA_EN)[a.weekday()], str(hab), str(ult - hab)))
    return tabla([L(lang, "Mes", "Month"), L(lang, "Días", "Days"), L(lang, "Empieza en", "Starts on"), L(lang, "Lun a vie", "Mon to Fri"), L(lang, "Fines de semana", "Weekend days")], rows, (1, 3, 4))


def semanas_tabla(lang):
    rows = []
    for m in range(1, 13):
        ult = calendar.monthrange(Y, m)[1]
        lun = [dt.date(Y, m, d) for d in range(1, ult + 1) if dt.date(Y, m, d).weekday() == 0]
        ws = [x.isocalendar()[1] for x in lun]
        rows.append((L(lang, MES_ES, MES_EN)[m - 1].capitalize(), str(len(lun)), f"{ws[0]}–{ws[-1]}", ", ".join(str(x.day) for x in lun)))
    return tabla([L(lang, "Mes", "Month"), L(lang, "Semanas que empiezan", "Weeks starting"), L(lang, "Semanas ISO", "ISO weeks"), L(lang, "Lunes", "Mondays")], rows, (1,))


def trim_tabla(lang):
    rows = []
    for q in range(4):
        a = dt.date(Y, q * 3 + 1, 1)
        b = dt.date(Y, q * 3 + 3, calendar.monthrange(Y, q * 3 + 3)[1])
        hab = habiles(a, b)
        cierres = []
        for m in range(q * 3 + 1, q * 3 + 4):
            d = dt.date(Y, m, calendar.monthrange(Y, m)[1])
            while d.weekday() > 4:
                d -= dt.timedelta(days=1)
            cierres.append(f"{d.day}/{m}" if lang == "es" else f"{MES_EN[m - 1][:3]} {d.day}")
        rows.append((f"T{q + 1}" if lang == "es" else f"Q{q + 1}", str((b - a).days + 1), str(hab), ", ".join(cierres)))
    return tabla([L(lang, "Trimestre", "Quarter"), L(lang, "Días", "Days"), L(lang, "Días hábiles (lun a vie)", "Weekdays (Mon to Fri)"), L(lang, "Último día hábil de cada mes", "Last weekday of each month")], rows, (1, 2))


PLAN = {"mensual": ("mensual", "monthly"), "semanal": ("semanal", "weekly"), "docente": ("docente", "teachers"), "emprendedor": ("emprendedor", "small-business")}


def plan_page(k, lang):
    s_es, s_en = PLAN[k]
    prod = "planner" if lang == "es" else "planner_en"   # T50: el planner en inglés ya existe
    d = dict(grupo="plan", lang=lang, slug=s_es if lang == "es" else s_en, prod=prod, tools_js=False, alt_ok=True, clave=k, fuentes=[])
    total_hab = habiles(dt.date(Y, 1, 1), dt.date(Y, 12, 31))
    cal = "/herramientas/calendario-2027-para-imprimir/" if lang == "es" else "/en/tools/printable-calendar-2027/"
    if k == "mensual":
        d.update(title=L(lang, "Planner mensual 2027: días hábiles por mes y cómo planificar cada mes", "2027 Monthly Planner: Weekdays per Month and How to Plan Each Month"),
                 desc=L(lang, f"Planner mensual 2027 con datos de cada mes: en qué día empieza, días de lunes a viernes ({total_hab} en el año) y fines de semana, más un ejemplo de mes planificado.", f"2027 monthly planner data for every month: start day, Monday-to-Friday days ({total_hab} in the year) and weekend days, plus a worked example of a planned month."),
                 h1=L(lang, "Planner mensual 2027", "2027 monthly planner"),
                 lead=L(lang, "Lo que necesitas saber de cada mes de 2027 antes de llenar la vista mensual, y un mes planificado de ejemplo.", "What you need to know about each month of 2027 before filling in the monthly view, plus a planned month as an example."),
                 tool=tool_dias(lang, "2027-01-01", "2027-01-31"))
        ej = [(L(lang, "Metas del mes (máx. 3)", "Month goals (max 3)"), L(lang, "Ahorrar 300 · 12 entrenamientos · terminar curso módulo 1", "Save 300 · 12 workouts · finish course module 1")),
              (L(lang, "Fechas fijas", "Fixed dates"), L(lang, "1: cobro · 10: vence tarjeta · 15: cumpleaños de mamá · 29: último día hábil", "1st: payday · 10th: card due · 15th: Mom's birthday · 29th: last weekday")),
              (L(lang, "Semana 1 (4–10)", "Week 1 (4–10)"), L(lang, "Transferir ahorro · inscripción al gimnasio", "Transfer savings · gym sign-up")),
              (L(lang, "Semana 2 (11–17)", "Week 2 (11–17)"), L(lang, "Regalo de mamá (presupuesto 40)", "Mom's gift (budget 40)")),
              (L(lang, "Semana 3 (18–24)", "Week 3 (18–24)"), L(lang, "Revisión de mitad de mes: gastos y entrenamientos", "Mid-month check: spending and workouts")),
              (L(lang, "Semana 4 (25–31)", "Week 4 (25–31)"), L(lang, "Cierre: ¿qué pasa a febrero?", "Wrap-up: what moves to February?"))]
        tab_e = tabla([L(lang, "Bloque", "Block"), L(lang, "Enero 2027", "January 2027")], ej)
        cuerpo = L(lang, f"""<h2>2027 mes por mes</h2><p>2027 empieza un viernes y no es bisiesto: 365 días, <b>{total_hab} días de lunes a viernes</b> y 104 de fin de semana. Antes de descontar los feriados de tu país, así queda cada mes:</p>{mes_tabla('es')}
<p>Marzo y diciembre tienen 23 días hábiles; febrero, solo 20. Si tu trabajo se mide por días, enero y febrero rinden menos de lo que parece. Para descontar feriados usa el <a href="{cal}">calendario 2027 con festivos de tu país</a>.</p>
<h2>Ejemplo resuelto: enero de 2027 planificado</h2>{tab_e}
<h2>Cómo usar la vista mensual</h2><ol><li>El último día del mes anterior, copia las fechas fijas (cobros, vencimientos, cumpleaños).</li><li>Elige como máximo 3 metas del mes, conectadas con tus metas del año.</li><li>Reparte cada meta en las semanas del mes.</li><li>Al cierre, marca lo cumplido y pasa lo pendiente al mes siguiente.</li></ol>""",
                   f"""<h2>2027 month by month</h2><p>2027 starts on a Friday and isn't a leap year: 365 days, <b>{total_hab} Monday-to-Friday days</b> and 104 weekend days. Before subtracting your country's holidays, here's each month:</p>{mes_tabla('en')}
<p>March and December have 23 weekdays; February has only 20. If your work is measured in days, January and February deliver less than they seem. To take out holidays, use the <a href="{cal}">2027 calendar with your country's holidays</a>.</p>
<h2>Worked example: January 2027, planned</h2>{tab_e}
<h2>How to use the monthly view</h2><ol><li>On the last day of the previous month, copy fixed dates (paydays, due dates, birthdays).</li><li>Pick 3 goals for the month at most, tied to your yearly goals.</li><li>Split each goal across the weeks.</li><li>At month end, tick what's done and move the rest forward.</li></ol>""")
        faq = [(L(lang, "¿Cuántos días hábiles tiene 2027?", "How many weekdays are in 2027?"), L(lang, f"<p>{total_hab} días de lunes a viernes, antes de restar los feriados de tu país.</p>", f"<p>{total_hab} Monday-to-Friday days, before your country's holidays.</p>")),
               (L(lang, "¿En qué día empieza 2027?", "What day does 2027 start on?"), L(lang, "<p>El 1 de enero de 2027 es viernes, y el 31 de diciembre también.</p>", "<p>January 1, 2027 is a Friday, and so is December 31.</p>")),
               (L(lang, "¿Planner mensual o semanal?", "Monthly or weekly planner?"), L(lang, "<p>El mensual para fechas y metas; el semanal para tareas. Si solo usas uno, el mensual con una lista de tareas por semana al costado.</p>", "<p>Monthly for dates and goals; weekly for tasks. If you use only one, go monthly with a weekly task list on the side.</p>"))]
        rel = ["semanal", "emprendedor", "docente"]
    elif k == "semanal":
        horas = [(L(lang, "Trabajo o estudio", "Work or study"), 40), (L(lang, "Sueño (7 h × 7)", "Sleep (7 h × 7)"), 49), (L(lang, "Ejercicio", "Exercise"), 3), (L(lang, "Comidas y tareas de casa", "Meals and chores"), 21), (L(lang, "Traslados", "Commute"), 7.5), (L(lang, "Proyecto personal", "Personal project"), 4), (L(lang, "Familia, amigos y descanso", "Family, friends and rest"), 0)]
        horas[-1] = (horas[-1][0], 168 - sum(h for _, h in horas[:-1]))
        tab_h = tabla([L(lang, "Bloque", "Block"), L(lang, "Horas por semana", "Hours per week"), L(lang, "% de la semana", "% of the week")], [(n, nf(h, lang, 1).replace(",0", "").replace(".0", ""), pct(round(h / 168 * 100, 1), lang)) for n, h in horas] + [(f"<b>Total</b>", "<b>168</b>", "100 %" if lang == "es" else "100%")], (1, 2))
        d.update(title=L(lang, "Planner semanal 2027: semanas ISO y plan de 168 horas", "2027 Weekly Planner: ISO Weeks and a 168-Hour Week Plan"),
                 desc=L(lang, "Planner semanal 2027: qué semanas empiezan en cada mes, números de semana ISO (2027 tiene 52) y un ejemplo de semana repartida en 168 horas.", "2027 weekly planner: which weeks start in each month, ISO week numbers (2027 has 52) and a worked example of a week split into 168 hours."),
                 h1=L(lang, "Planner semanal 2027", "2027 weekly planner"),
                 lead=L(lang, "Datos de las semanas de 2027 para armar tu planner semanal, y un método para repartir las 168 horas de la semana.", "2027 week data to set up your weekly planner, plus a way to split the week's 168 hours."),
                 tool=tool_dias(lang, "2027-01-04", "2027-01-10"))
        cuerpo = L(lang, f"""<h2>Las semanas de 2027</h2><p>Con la norma ISO 8601 (semanas de lunes a domingo), la semana 1 de 2027 empieza el lunes 4 de enero y 2027 tiene <b>52 semanas</b>. Del 1 al 3 de enero pertenecen a la semana 53 de 2026. Lunes de cada mes:</p>{semanas_tabla('es')}
<p>Marzo, mayo, agosto y noviembre tienen 5 lunes: son meses de 5 semanas en un planner que empieza en lunes.</p>
<h2>Ejemplo resuelto: una semana en 168 horas</h2>{tab_h}
<p>Después de trabajo, sueño, casa y traslados quedan {nf(horas[-1][1], 'es', 1).replace(',0', '')} horas para familia y descanso, y 4 para un proyecto personal. Si el proyecto no tiene horas asignadas en el planner, no avanza.</p>
<h2>Cómo planificar la semana</h2><ol><li>Domingo, 15 minutos: mira el mes y copia las fechas de la semana.</li><li>Elige 3 prioridades de la semana.</li><li>Asigna un bloque de horario a cada prioridad antes de llenar el resto.</li><li>Viernes: marca lo hecho y pasa lo pendiente.</li></ol>""",
                   f"""<h2>The weeks of 2027</h2><p>Under ISO 8601 (Monday-to-Sunday weeks), week 1 of 2027 starts on Monday, January 4, and 2027 has <b>52 weeks</b>. January 1 to 3 belong to week 53 of 2026. Mondays in each month:</p>{semanas_tabla('en')}
<p>March, May, August and November have 5 Mondays: they're 5-week months in a Monday-start planner.</p>
<h2>Worked example: one week in 168 hours</h2>{tab_h}
<p>After work, sleep, chores and commuting, {nf(horas[-1][1], 'en', 1).replace('.0', '')} hours are left for family and rest, plus 4 for a personal project. If the project has no hours in your planner, it doesn't move.</p>
<h2>How to plan the week</h2><ol><li>Sunday, 15 minutes: check the month and copy this week's dates.</li><li>Pick 3 priorities for the week.</li><li>Give each priority a time block before filling in the rest.</li><li>Friday: tick what's done and move what's left.</li></ol>""")
        faq = [(L(lang, "¿Cuántas semanas tiene 2027?", "How many weeks are in 2027?"), L(lang, "<p>52 semanas ISO. La semana 1 va del lunes 4 al domingo 10 de enero de 2027.</p>", "<p>52 ISO weeks. Week 1 runs from Monday, January 4 to Sunday, January 10, 2027.</p>")),
               (L(lang, "¿Qué meses de 2027 tienen 5 semanas?", "Which 2027 months have 5 weeks?"), L(lang, "<p>En un planner que empieza en lunes: marzo, mayo, agosto y noviembre (tienen 5 lunes).</p>", "<p>In a Monday-start planner: March, May, August and November (they have 5 Mondays).</p>")),
               (L(lang, "¿Semana que empieza en lunes o en domingo?", "Monday or Sunday start?"), L(lang, "<p>En la mayoría de los países de habla hispana y en Europa, lunes. En Estados Unidos y México es común el domingo. Elige la que use tu calendario de trabajo.</p>", "<p>Most of Europe and Latin America start on Monday; the US commonly starts on Sunday. Match the calendar you use at work.</p>"))]
        rel = ["mensual", "docente", "emprendedor"]
    elif k == "docente":
        sesiones = [(L(lang, "Unidad 1: diagnóstico y repaso", "Unit 1: baseline and review"), 3), (L(lang, "Unidad 2", "Unit 2"), 8), (L(lang, "Unidad 3", "Unit 3"), 8), (L(lang, "Evaluación y recuperación 1", "Assessment and catch-up 1"), 2), (L(lang, "Unidad 4", "Unit 4"), 8), (L(lang, "Unidad 5", "Unit 5"), 7), (L(lang, "Evaluación final y cierre", "Final assessment and wrap-up"), 2)]
        acc, rows = 0, []
        for n, s in sesiones:
            acc += s
            rows.append((n, str(s), str(s * 3), f"{acc - s + 1}–{acc}"))
        tab_u = tabla([L(lang, "Bloque", "Block"), L(lang, "Semanas", "Weeks"), L(lang, "Clases (3 por semana)", "Lessons (3 a week)"), L(lang, "Semanas del curso", "Course weeks")], rows, (1, 2))
        a1, b1 = habiles(dt.date(Y, 3, 1), dt.date(Y, 12, 10)), habiles(dt.date(Y, 9, 6), dt.date(Y, 12, 17))
        d.update(title=L(lang, "Planner docente 2027: semanas de clase, unidades y plan por trimestre", "2027 Teacher Planner: Teaching Weeks, Units and Term Plan"),
                 desc=L(lang, "Planner docente 2027: cómo repartir 38 semanas de clase en unidades, cuántas clases tiene cada una y días hábiles de 2027 por mes para tu calendario escolar.", "2027 teacher planner: how to split 38 teaching weeks into units, lessons per unit and 2027 weekdays per month for your school calendar."),
                 h1=L(lang, "Planner docente 2027", "2027 teacher planner"),
                 lead=L(lang, "Sirve para calendarios de febrero a diciembre o de septiembre a junio: cuentas tus días de clase reales y repartes las unidades con margen para evaluar y recuperar.", "Works for February-to-December and September-to-June school years: count your real teaching days and spread units with room for assessment and catch-up."),
                 tool=tool_dias(lang, "2027-03-01", "2027-07-09"))
        cuerpo = L(lang, f"""<h2>Paso 1: cuenta tus días de clase reales</h2><p>Escribe en la calculadora la fecha de inicio y fin de cada período de tu calendario escolar. Por ejemplo, del 1 de marzo al 10 de diciembre de 2027 hay {a1} días de lunes a viernes; del 6 de septiembre al 17 de diciembre, {b1}. Después resta feriados y recesos de tu calendario oficial.</p>
<h2>Paso 2: reparte las unidades (ejemplo resuelto)</h2><p>Un curso de 38 semanas efectivas con 3 clases por semana tiene 114 clases. Con 5 unidades y dos bloques de evaluación:</p>{tab_u}
<p>Las semanas de evaluación y recuperación son las que más se pierden por actos, salidas o paros: si no las planificas, el programa se atrasa a fin de año.</p>
<h2>Paso 3: días hábiles de 2027 por mes</h2>{mes_tabla('es')}
<h2>Qué anotar en el planner docente</h2><ul><li><b>Vista anual:</b> períodos, recesos, cierres de notas y reuniones.</li><li><b>Vista mensual:</b> unidad en curso, evaluaciones y entregas.</li><li><b>Vista semanal:</b> una fila por curso y una columna por día, con el tema de cada clase.</li></ul>""",
                   f"""<h2>Step 1: count your real teaching days</h2><p>Enter the start and end date of each term in the calculator. For example, March 1 to December 10, 2027 has {a1} Monday-to-Friday days; September 6 to December 17, {b1}. Then subtract holidays and breaks from your official school calendar.</p>
<h2>Step 2: split the units (worked example)</h2><p>A course with 38 effective weeks and 3 lessons a week has 114 lessons. With 5 units and two assessment blocks:</p>{tab_u}
<p>Assessment and catch-up weeks are the ones lost to events, trips or closures: if you don't plan them, the syllabus slips at the end of the year.</p>
<h2>Step 3: 2027 weekdays per month</h2>{mes_tabla('en')}
<h2>What to put in a teacher planner</h2><ul><li><b>Year view:</b> terms, breaks, grading deadlines and meetings.</li><li><b>Month view:</b> current unit, tests and due dates.</li><li><b>Week view:</b> one row per class and one column per day, with each lesson's topic.</li></ul>""")
        faq = [(L(lang, "¿Cuántas semanas de clase tiene un año escolar?", "How many teaching weeks in a school year?"), L(lang, "<p>Depende del país, pero suele estar entre 36 y 40 semanas. Cuenta las tuyas con las fechas oficiales y resta feriados.</p>", "<p>It depends on the country, usually 36 to 40 weeks. Count yours from the official dates and subtract holidays.</p>")),
               (L(lang, "¿Cuánto margen dejar para imprevistos?", "How much buffer should I leave?"), L(lang, "<p>En el ejemplo, 4 de 38 semanas (un 10 %) son de evaluación y recuperación. Es un buen punto de partida.</p>", "<p>In the example, 4 of 38 weeks (about 10%) are for assessment and catch-up. A good starting point.</p>")),
               (L(lang, "¿Sirve para calendarios de septiembre a junio?", "Does it work for September-to-June calendars?"), L(lang, "<p>Sí: la calculadora cuenta días entre cualquier par de fechas, aunque crucen de año.</p>", "<p>Yes: the calculator counts days between any two dates, even across years.</p>"))]
        rel = ["semanal", "mensual", "emprendedor"]
    else:  # emprendedor
        meta = 24000
        tab_q = trim_tabla(lang)
        rows = []
        for q, peso in enumerate((0.20, 0.24, 0.26, 0.30)):
            rows.append((f"T{q + 1}" if lang == "es" else f"Q{q + 1}", pct(peso * 100, lang), nf(meta * peso, lang), nf(meta * peso / 3, lang)))
        tab_m = tabla([L(lang, "Trimestre", "Quarter"), L(lang, "Peso", "Share"), L(lang, "Meta de ventas", "Sales target"), L(lang, "Por mes", "Per month")], rows, (1, 2, 3))
        d.update(title=L(lang, "Planner 2027 para emprendedores: trimestres, cierres y metas", "2027 Small Business Planner: Quarters, Month-End and Sales Targets"),
                 desc=L(lang, "Planner 2027 para emprendedores: días hábiles por trimestre, último día hábil de cada mes para facturar y una meta de ventas de 24.000 repartida por trimestre.", "2027 planner for small business owners: weekdays per quarter, the last weekday of each month for invoicing and a 24,000 sales target split by quarter."),
                 h1=L(lang, "Planner 2027 para emprendedores", "2027 planner for small business owners"),
                 lead=L(lang, "Las fechas que ordenan un negocio en 2027 (trimestres y cierres de mes) y cómo repartir la meta de ventas del año.", "The dates that run a business in 2027 (quarters and month-end) and how to split the year's sales target."),
                 tool=tool_dias(lang, "2027-01-01", "2027-03-31"))
        cuerpo = L(lang, f"""<h2>Trimestres y cierres de 2027</h2><p>El último día hábil de cada mes es el día de facturar, conciliar cuentas y revisar números. En 2027 (antes de feriados):</p>{tab_q}
<h2>Ejemplo resuelto: 24.000 de ventas en 2027</h2><p>En vez de 2.000 fijos por mes, la meta crece con el año: el primer trimestre suele ser más flojo y el último más fuerte. Con pesos de 20 %, 24 %, 26 % y 30 %:</p>{tab_m}
<p>El T1 pide 1.600 por mes y el T4, 2.400. Si en marzo llevas 4.200 en lugar de 4.800, la diferencia (600) se reparte en los 9 meses que quedan: 67 más por mes.</p>
<h2>Rutina de planificación del negocio</h2><ul><li><b>Lunes (30 min):</b> ventas de la semana pasada, 3 prioridades y llamadas de seguimiento.</li><li><b>Último día hábil del mes:</b> facturar, cobrar pendientes, anotar ingresos y gastos.</li><li><b>Fin de trimestre:</b> comparar con la meta, ajustar precio, oferta o canales.</li></ul>""",
                   f"""<h2>2027 quarters and month-end dates</h2><p>The last weekday of each month is for invoicing, reconciling accounts and reviewing numbers. In 2027 (before holidays):</p>{tab_q}
<h2>Worked example: 24,000 in sales in 2027</h2><p>Instead of a flat 2,000 a month, the target grows through the year: Q1 is usually slower and Q4 stronger. With weights of 20%, 24%, 26% and 30%:</p>{tab_m}
<p>Q1 asks for 1,600 a month and Q4 for 2,400. If by March you have 4,200 instead of 4,800, the 600 gap is spread over the 9 months left: 67 more a month.</p>
<h2>A business planning routine</h2><ul><li><b>Monday (30 min):</b> last week's sales, 3 priorities and follow-up calls.</li><li><b>Last weekday of the month:</b> invoice, chase payments, log income and costs.</li><li><b>Quarter end:</b> compare with the target, adjust price, offer or channels.</li></ul>""")
        faq = [(L(lang, "¿Cuántos días hábiles tiene cada trimestre de 2027?", "How many weekdays in each 2027 quarter?"), L(lang, "<p>T1: 64, T2: 65, T3: 66 y T4: 66 días de lunes a viernes, antes de feriados.</p>", "<p>Q1: 64, Q2: 65, Q3: 66 and Q4: 66 Monday-to-Friday days, before holidays.</p>")),
               (L(lang, "¿Meta de ventas igual todos los meses?", "Same sales target every month?"), L(lang, "<p>Solo si tu negocio no tiene temporadas. Si las tiene, reparte la meta según las ventas de cada trimestre del año anterior.</p>", "<p>Only if your business isn't seasonal. If it is, split the target using last year's sales per quarter.</p>")),
               (L(lang, "¿Qué revisar al cierre de cada mes?", "What should I review at month end?"), L(lang, "<p>Ventas contra meta, cobros pendientes, gastos del mes y caja disponible para el mes siguiente.</p>", "<p>Sales vs target, unpaid invoices, the month's costs and cash available for next month.</p>"))]
        rel = ["mensual", "semanal", "docente"]
        if lang == "en":
            d["prod"] = "crm"
    d.update(cuerpo=cuerpo, faq=faq, rel=rel)
    return d


# =========================================================================== hubs
GRUPOS = {
    "etsy": dict(es=("/tarifas-etsy-por-pais/", "Tarifas de Etsy por país", "Tarifas de Etsy por país 2027: procesamiento, tarifa regulatoria e IVA",
                     "Tarifas de Etsy para vendedores de 11 países: procesamiento de pagos, tarifa regulatoria e IVA sobre tarifas, con ejemplo resuelto en la moneda de cada país.",
                     "Elige el país de tu cuenta bancaria: cada página trae la tabla de tarifas, un ejemplo con números en tu moneda y la calculadora lista.", "🌍"),
                 en=("/en/etsy-fees-by-country/", "Etsy fees by country", "Etsy Fees by Country 2027: Processing, Regulatory Fees and VAT",
                     "Etsy fees for sellers in 11 countries: payment processing, regulatory operating fee and VAT on fees, with a worked example in each local currency.",
                     "Pick your bank account's country: each page has the fee table, a worked example in your currency and a preset calculator.", "🌍")),
    "pres": dict(es=("/presupuesto-por-situacion/", "Presupuesto por situación", "Presupuesto por situación: estudiantes, pareja, familia y más",
                     "Presupuestos con ejemplo resuelto para estudiantes, parejas, familias, freelance, sueldo variable, 50/30/20, sobres, deudas, fondo de emergencia y viajes.",
                     "Diez situaciones, cada una con su reparto, un ejemplo con números y una calculadora para tu ingreso.", "💰"),
                 en=("/en/budget-by-situation/", "Budget by situation", "Budget Templates by Situation: Students, Couples, Families and More",
                     "Budgets with worked examples for students, couples, families, freelancers, irregular income, 50/30/20, envelopes, debt, emergency funds and travel.",
                     "Ten situations, each with its own split, a worked example with numbers and a calculator for your income.", "💰")),
    "metas": dict(es=("/metas-y-habitos-2027/", "Metas y hábitos 2027", "Metas y hábitos 2027 por tipo: ahorro, ejercicio, lectura y negocio",
                      "Metas 2027 convertidas en ritmo por mes, semana y día: ahorro, ejercicio, lectura y negocio propio, con plan por trimestre y hábitos.",
                      "Cada tipo de meta con su cálculo, un plan por trimestre y los hábitos que la sostienen.", "🎯"),
                  en=("/en/2027-goals-and-habits/", "2027 goals and habits", "2027 Goals and Habits by Type: Savings, Exercise, Reading, Business",
                      "2027 goals turned into a monthly, weekly and daily pace: savings, exercise, reading and a side business, with a quarterly plan and habits.",
                      "Each goal type with its math, a quarterly plan and the habits that keep it going.", "🎯")),
    "plan": dict(es=("/planner-2027-por-uso/", "Planner 2027 por uso", "Planner 2027 por uso: mensual, semanal, docente y emprendedor",
                     "Cómo usar un planner 2027 según tu caso: datos de cada mes y semana de 2027, días hábiles, plan docente y calendario de cierres para emprendedores.",
                     "Datos reales del calendario 2027 y un ejemplo resuelto para cada forma de usar el planner.", "📅"),
                 en=("/en/2027-planner-by-use/", "2027 planner by use", "2027 Planner by Use: Monthly, Weekly, Teachers and Small Business",
                     "How to use a 2027 planner for your case: data for every month and week of 2027, weekdays, a teacher plan and month-end dates for small businesses.",
                     "Real 2027 calendar data and a worked example for each way to use a planner.", "📅")),
}


def todas():
    out = []
    for c in ETSY_SEL:
        out.append(etsy_page(c, "en"))
        if ETSY_SEL[c][-1]:
            out.append(etsy_page(c, "es"))
    for k in PRES:
        for lang in ("es", "en"):
            out.append(pres_page(k, lang))
    for k in META:
        for lang in ("es", "en"):
            out.append(meta_page(k, lang))
    for k in PLAN:
        for lang in ("es", "en"):
            out.append(plan_page(k, lang))
    return out


def hub_path(g, lang):
    return GRUPOS[g][lang][0]


def ppath_t36(p):
    return hub_path(p["grupo"], p["lang"]) + p["slug"] + "/"


# =========================================================================== render
def construir(B):
    """B = módulo build. Escribe páginas y hubs, agrega URLs al sitemap. Devuelve lista de archivos."""
    pags = todas()
    idx = {(p["grupo"], p["lang"], p["clave"]): p for p in pags}
    hechos = []
    ver = B._ver("assets/t36.js")
    for p in pags:
        lang, U = p["lang"], B.I.UI[p["lang"]]
        path = ppath_t36(p)
        otro = "en" if lang == "es" else "es"
        alt = {lang: path}
        q = idx.get((p["grupo"], otro, p["clave"]))
        if q:
            alt[otro] = ppath_t36(q)
        p["_path"], p["_alt"] = path, alt
    for p in pags:
        lang, U, path, alt = p["lang"], B.I.UI[p["lang"]], p["_path"], p["_alt"]
        home = "/" if lang == "es" else "/en/"
        hp, hn = hub_path(p["grupo"], lang), GRUPOS[p["grupo"]][lang][1]
        k = p["prod"]
        P = B.P[k]
        pag = "t36-" + p["grupo"] + "-" + p["slug"][:30] + "-" + lang
        schemas = [{"@context": "https://schema.org", "@type": "Article", "headline": p["h1"], "description": p["desc"], "image": [f"{B.SITE}/img/{P['og']}"],
                    "datePublished": FECHA, "dateModified": p.get("rev", FECHA), "inLanguage": lang,
                    "author": {"@type": "Organization", "name": B.MARCA, "url": B.SITE + home},
                    "publisher": {"@type": "Organization", "name": B.MARCA, "logo": {"@type": "ImageObject", "url": B.SITE + "/favicon.svg"}}, "mainEntityOfPage": B.SITE + path},
                   B.crumbs_ld([(B.MARCA, home), (hn, hp), (p["h1"], path)]), B.faq_ld(p["faq"])]
        h = B.head(lang, p["title"], p["desc"], path, P["og"], P["tema"], schemas, alt, og_type="article", tools_css=True)
        h += B.header(lang, alt)
        rel = [idx[(p["grupo"], lang, r)] for r in p.get("rel", []) if (p["grupo"], lang, r) in idx]
        if len(rel) < 3:   # Etsy: los 3 países más cercanos de la lista en el mismo idioma
            mism = [x for x in pags if x["grupo"] == p["grupo"] and x["lang"] == lang and x is not p]
            i0 = [x["clave"] for x in pags if x["grupo"] == p["grupo"] and x["lang"] == lang].index(p["clave"])
            mism.sort(key=lambda x: abs([y["clave"] for y in pags if y["grupo"] == p["grupo"] and y["lang"] == lang].index(x["clave"]) - i0))
            rel = (rel + mism)[:3]
        rel_html = "".join(f'<a class="card rv d{i % 3}" href="{r["_path"]}" style="text-decoration:none;color:inherit"><h3>{E(r["h1"])}</h3><p>{E(r["desc"])}</p></a>' for i, r in enumerate(rel[:3]))
        misma = P["lang"] == lang
        cta_p = P["resumen"] + ("" if misma else (" (en inglés)" if lang == "es" else " (in Spanish)"))
        fuentes = "".join(f'<li><a href="{E(u)}" rel="nofollow noopener" target="_blank">{E(t)}</a></li>' for t, u in p.get("fuentes", []))
        f = B.fecha_txt(p.get("rev", FECHA), lang)
        meta = f"Actualizado el {B.fecha_txt(FECHA, 'es')}" + (f" · tarifas revisadas el {f}" if p["grupo"] == "etsy" else "") if lang == "es" else f"Updated {B.fecha_txt(FECHA, 'en')}" + (f" · fees checked {f}" if p["grupo"] == "etsy" else "")
        h += f"""<main>
<section class="tool-hero"><div class="wrap"><div class="crumbs"><a href="{home}">{U['home_name']}</a> › <a href="{hp}">{E(hn)}</a></div>
<h1>{E(p['h1'])}</h1><p class="lead">{E(p['lead'])}</p><p class="meta">{meta}</p></div></section>
<section class="tool-sec"><div class="wrap">{p['tool']}</div></section>
<section><div class="wrap"><article class="art" style="padding-top:0">{p['cuerpo']}
<aside class="promo"><img src="/img/{P['img']}.webp" alt="{E(P['nombre'])}" width="960" height="540" loading="lazy">
<div><h3>{E(P['nombre'])}</h3><p>{E(cta_p)}</p>{B.btn(k, pag + '-medio', None, 'btn')} <a href="{B.ppath(k)}" style="margin-left:10px">{U['ver_detalles']}</a></div></aside>
<h2>{U['k_faq']}</h2><div class="faq">{B.faq_html(p['faq'])}</div>
{f'<h2>{"Fuentes" if lang == "es" else "Sources"}</h2><ul class="src">{fuentes}</ul>' if fuentes else ''}
</article></div></section>
<section class="alt"><div class="wrap"><div class="center"><div class="kicker">{L(lang, "Páginas relacionadas", "Related pages")}</div></div><div class="grid">{rel_html}</div>
<p class="center" style="margin-top:20px"><a class="btn ghost" href="{hp}">{E(hn)} →</a></p></div></section>
</main><script src="/assets/t36.js?v={ver}" defer></script>"""
        h += B.footer(lang, B.sticky(k, pag, P["corto"]), tools_js=p.get("tools_js", False))
        B.URLS.append((path, "0.7", alt))
        hechos.append(B.write(path, h))
    # hubs
    for g, G in GRUPOS.items():
        for lang in ("es", "en"):
            hp, hn, t, d, sub, ico = G[lang]
            U = B.I.UI[lang]
            home = "/" if lang == "es" else "/en/"
            alt = {l: G[l][0] for l in ("es", "en")}
            ps = [p for p in pags if p["grupo"] == g and p["lang"] == lang]
            schemas = [B.crumbs_ld([(B.MARCA, home), (hn, hp)]), {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "url": B.SITE + p["_path"], "name": p["h1"]} for i, p in enumerate(ps)]}]
            k = ps[0]["prod"]
            h = B.head(lang, t, d, hp, B.P[k]["og"], "", schemas, alt) + B.header(lang, alt)
            cards = "".join(f'<a class="card rv d{i % 3}" href="{p["_path"]}" style="text-decoration:none;color:inherit"><div class="ico">{ico}</div><h3>{E(p["h1"])}</h3><p>{E(p["desc"])}</p></a>' for i, p in enumerate(ps))
            otros = "".join(f'<a class="btn ghost" style="margin:6px" href="{GRUPOS[o][lang][0]}">{E(GRUPOS[o][lang][1])}</a>' for o in GRUPOS if o != g)
            h += f"""<main><section><div class="wrap"><div class="crumbs"><a href="{home}">{U['home_name']}</a> › {E(hn)}</div><h1>{E(t.split(':')[0])}</h1>
<p class="sub">{E(sub)}</p><div class="grid" style="margin-top:30px">{cards}</div>
<p class="center" style="margin-top:40px">{otros}</p></div></section></main>"""
            h += B.footer(lang)
            B.URLS.append((hp, "0.8", alt))
            hechos.append(B.write(hp, h))
    return hechos


def hubs_html(lang):
    """Bloque para la home: tarjetas a los 4 hubs."""
    cards = "".join(f'<a class="card rv d{i % 3}" href="{G[lang][0]}" style="text-decoration:none;color:inherit"><div class="ico">{G[lang][5]}</div><h3>{E(G[lang][1])}</h3><p>{E(G[lang][3])}</p></a>' for i, G in enumerate(GRUPOS.values()))
    h2, sub = (("Calculadoras y plantillas por tema", "Ejemplos resueltos con números para tu situación, tu meta o tu país.") if lang == "es"
               else ("Calculators and templates by topic", "Worked examples with real numbers for your situation, goal or country."))
    return f'<section id="por-tema"><div class="wrap"><div class="center"><h2 class="rv">{h2}</h2><p class="sub rv">{sub}</p></div><div class="grid">{cards}</div></div></section>'


def footer_col(lang):
    return f'<div><p class="fh">{"Por tema" if lang == "es" else "By topic"}</p>' + "".join(f'<a href="{G[lang][0]}">{E(G[lang][1])}</a>' for G in GRUPOS.values()) + "</div>"
