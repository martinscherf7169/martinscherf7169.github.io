"""T61: paquete SEO long tail de deudas (5 guías ES + 5 EN). Se suman a guias.GUIAS.
Los números de los ejemplos se calculan con sim() acá mismo (mismo modelo que la calculadora: interés mensual = tasa anual / 12,
se pagan todos los mínimos y el resto va a la deuda objetivo; al cerrar una deuda su pago pasa a la siguiente)."""


def _tabla(cab, filas, num=()):
    th = "".join(f"<th>{c}</th>" for c in cab)
    trs = "".join("<tr>" + "".join(f'<td{" class=n" if i in num else ""}>{c}</td>' for i, c in enumerate(f)) + "</tr>" for f in filas)
    return f'<div class="tblw"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'


def sim(deudas, pago, metodo):
    """deudas: [(nombre, saldo, tasa_anual_%, minimo)]. Devuelve (meses, intereses, orden de cierre)."""
    d = [[n, float(s), t / 1200, m] for n, s, t, m in deudas]
    key = (lambda x: x[1]) if metodo == "nieve" else (lambda x: -x[2])
    meses, inter, orden = 0, 0.0, []
    while any(x[1] > 0.005 for x in d):
        meses += 1
        if meses > 600:
            return None, None, orden
        for x in d:
            if x[1] > 0:
                i = x[1] * x[2]; x[1] += i; inter += i
        disp = pago
        for x in d:
            if x[1] > 0:
                p = min(x[3], x[1]); x[1] -= p; disp -= p
        for x in sorted([x for x in d if x[1] > 0], key=key):
            p = min(disp, x[1]); x[1] -= p; disp -= p
        for x in d:
            if x[1] <= 0.005 and x[0] not in orden:
                x[1] = 0; orden.append(x[0])
    return meses, inter, orden


def fijo(saldo, tasa, pago):
    m, s, i = 0, float(saldo), 0.0
    while s > 0.005:
        m += 1; x = s * tasa / 1200; i += x; s += x - pago
        if m > 600:
            return None, None
    return m, i


def _es(n):
    return f"{n:,.0f}".replace(",", ".")


def _en(n):
    return f"{n:,.0f}"


# ------------------------------------------------------------------ ejemplos
ES_D = [("Tarjeta A", 3000, 60, 90), ("Préstamo personal", 5000, 35, 180), ("Tarjeta B", 1200, 70, 40), ("Celular en cuotas", 600, 0, 50)]
ES_P = 550
EN_D = [("Visa card", 4200, 24.99, 105), ("Store card", 1100, 29.99, 40), ("Personal loan", 3500, 12, 110), ("Car loan", 9800, 7.9, 250)]
EN_P = 700
ESn, ESa = sim(ES_D, ES_P, "nieve"), sim(ES_D, ES_P, "avalancha")
ENn, ENa = sim(EN_D, EN_P, "nieve"), sim(EN_D, EN_P, "avalancha")
assert ESn[0] and ESa[0] and ENn[0] and ENa[0]
ES_MIN = sum(x[3] for x in ES_D)
EN_MIN = sum(x[3] for x in EN_D)
TJ_ES = [(p, *fijo(3000, 60, p)) for p in (160, 250, 400)]
TJ_EN = [(p, *fijo(5000, 24, p)) for p in (125, 200, 350)]
assert all(t[1] for t in TJ_ES + TJ_EN)


def _lista(d, f):
    return _tabla(["Deuda" if f is _es else "Debt", "Saldo" if f is _es else "Balance", "Tasa anual" if f is _es else "APR", "Mínimo" if f is _es else "Minimum"],
                  [(n, f(s), f"{t:g} %" if f is _es else f"{t:g}%", f(m)) for n, s, t, m in d], (1, 2, 3))


def _comp_es():
    return _tabla(["Método", "Orden en que cierras", "Libre en", "Intereses"],
                  [("Bola de nieve", " → ".join(ESn[2]), f"{ESn[0]} meses", _es(ESn[1])), ("Avalancha", " → ".join(ESa[2]), f"{ESa[0]} meses", _es(ESa[1]))], (2, 3))


def _comp_en():
    return _tabla(["Method", "Payoff order", "Debt-free in", "Interest"],
                  [("Snowball", " → ".join(ENn[2]), f"{ENn[0]} months", "$" + _en(ENn[1])), ("Avalanche", " → ".join(ENa[2]), f"{ENa[0]} months", "$" + _en(ENa[1]))], (2, 3))


def _cierre_es(h):
    return f"""<h2>Llévalo a una plantilla</h2>
<p>La <a href="{h.prod}">plantilla Plan para salir de deudas 2027</a> (Excel y Google Sheets) hace estas cuentas para hasta 10 deudas: compara bola de nieve y avalancha, te da la fecha libre de deudas, un calendario de pagos mes a mes, un gráfico de progreso y un tracker en PDF para imprimir.</p>
{h.comprar()}
<p>Más contexto: <a href="/guias/como-salir-de-deudas-2027/">cómo salir de deudas en 2027</a> · {h.tool("debt")}.</p>"""


def _cierre_en(h):
    return f"""<h2>Put it in a spreadsheet</h2>
<p>The <a href="{h.prod}">Debt Payoff Planner 2027</a> (Google Sheets + Excel) runs these numbers for up to 10 debts: Snowball vs. Avalanche side by side, your debt-free date, a month-by-month payment schedule and a progress chart.</p>
{h.comprar()}
<p>Run your own numbers first in the free {h.tool("debt")}.</p>"""


# ------------------------------------------------------------------ ES
def es_nieve_excel(h):
    return f"""<p>El <b>método bola de nieve</b> paga primero la deuda de <b>menor saldo</b>, sin mirar la tasa. Pagas el mínimo de todas y todo lo que sobra va a la más chica. Cuando la cierras, ese pago "rueda" a la siguiente y la bola crece. Hacerlo en Excel es simple si armas bien la tabla.</p>
<h2>1. La tabla de deudas</h2>
<p>Una fila por deuda con cuatro columnas: nombre, saldo, tasa anual y pago mínimo. Ordénala de menor a mayor saldo (Datos → Ordenar por la columna Saldo). Ejemplo:</p>
{_lista(ES_D, _es)}
<h2>2. El pago mensual total</h2>
<p>Los mínimos suman {_es(ES_MIN)}. Si destinas {_es(ES_P)} por mes, te sobran {_es(ES_P - ES_MIN)} para la deuda objetivo. En una celda aparte pon el total (por ejemplo <code>H1</code>) y calcula el extra con <code>=H1-SUMA(D2:D5)</code>.</p>
<h2>3. La hoja mes a mes</h2>
<p>Cada mes, por deuda: <b>interés</b> = saldo anterior × tasa / 12; <b>pago</b> = mínimo (o el saldo, si es menor) + el extra si es la deuda objetivo; <b>saldo nuevo</b> = saldo anterior + interés − pago. La deuda objetivo es la primera de la lista con saldo mayor a cero. Con fórmulas: <code>=MIN(saldo+interés; mínimo + SI(es_objetivo; extra; 0))</code>.</p>
<p>El detalle que más falla en las planillas caseras: cuando una deuda se cierra a mitad de mes, lo que sobró de su pago tiene que pasar a la siguiente ese mismo mes. Si no, la fecha final se corre.</p>
<h2>4. Resultado del ejemplo</h2>
{_comp_es()}
<p>Con bola de nieve cierras la primera deuda muy rápido, y esa victoria temprana es la razón por la que mucha gente no abandona el plan.</p>
<p>Si no quieres armar las fórmulas, prueba tus números en la {h.tool("debt")} (gratis, sin registrarte).</p>
{_cierre_es(h)}"""


def es_tarjeta(h):
    filas = [(_es(p), f"{m} meses", _es(i)) for p, m, i in TJ_ES]
    return f"""<p>Para <b>pagar la tarjeta de crédito más rápido</b> hay una sola palanca que importa: pagar más que el mínimo, todos los meses, y dejar de sumarle compras. El resto (fecha de pago, refinanciar, ordenar varias tarjetas) ayuda, pero no reemplaza eso.</p>
<h2>Cuánto cambia pagar un poco más</h2>
<p>Tarjeta con saldo de 3.000 y tasa anual del 60 % (5 % por mes), sin compras nuevas:</p>
{_tabla(["Pago fijo por mes", "Terminas en", "Intereses pagados"], filas, (0, 1, 2))}
<p>Pasar de {_es(TJ_ES[0][0])} a {_es(TJ_ES[2][0])} por mes te ahorra {_es(TJ_ES[0][2] - TJ_ES[2][2])} de intereses. Con tasas así, el interés de un mes (150) se come casi todo un pago chico.</p>
<h2>7 pasos para pagarla más rápido</h2>
<ol>
<li><b>Congela la tarjeta.</b> Sácala de la billetera y de las apps de compra. Cada compra nueva genera interés desde el cierre.</li>
<li><b>Fija un pago mensual mayor al mínimo</b> y prográmalo el día que cobras.</li>
<li><b>Si tienes varias tarjetas</b>, mínimo en todas y el extra a una sola: la de tasa más alta (avalancha) o la de menor saldo (bola de nieve). Mira <a href="/guias/bola-de-nieve-o-avalancha/">bola de nieve o avalancha</a>.</li>
<li><b>Paga antes del vencimiento</b>, nunca después: el punitorio y el interés por mora suben el costo.</li>
<li><b>Manda los extras a la tarjeta</b>: aguinaldo, bonos, devoluciones, ventas de cosas que no usas.</li>
<li><b>Compara refinanciar</b> solo si la tasa nueva es menor y no vuelves a usar la tarjeta.</li>
<li><b>Mira el avance cada mes.</b> Ver bajar el saldo es lo que sostiene el plan.</li>
</ol>
<p>Calcula tu caso con varias tarjetas y préstamos en la {h.tool("debt")}.</p>
{_cierre_es(h)}"""


def es_plan(h):
    return f"""<p>Un <b>plan para pagar deudas</b> tiene cinco partes: la lista de deudas, un pago mensual fijo, un orden, un calendario y una revisión mensual. Con eso sabes qué pagar cada mes y en qué fecha terminas.</p>
<h2>1. Lista todo lo que debes</h2>
{_lista(ES_D, _es)}
<p>Saldo actual, tasa anual (TNA del resumen) y pago mínimo de cada una. Las cuotas sin interés también van.</p>
<h2>2. Define un pago mensual fijo</h2>
<p>Los mínimos de este ejemplo suman {_es(ES_MIN)}. El plan usa {_es(ES_P)} por mes: {_es(ES_P - ES_MIN)} extra que van siempre a una sola deuda. Sale de tu presupuesto; la {h.tool("b503020")} te ayuda a encontrarlo.</p>
<h2>3. Elige el orden</h2>
<p><b>Avalancha</b>: primero la tasa más alta, pagas menos intereses. <b>Bola de nieve</b>: primero el saldo más chico, cierras deudas antes. Con los números del ejemplo:</p>
{_comp_es()}
<h2>4. Arma el calendario de pagos</h2>
<p>Mes a mes, cuánto pagar de cada deuda. Cuando una se cierra, su pago se suma a la siguiente. Así ves la fecha final desde el día uno y cada mes sabes exactamente qué transferir.</p>
<h2>5. Revisa una vez por mes</h2>
<p>Marca los pagos hechos, actualiza saldos y suma cualquier extra. Si un mes no llegas, paga los mínimos y retoma el siguiente: el plan se recalcula.</p>
{_cierre_es(h)}"""


def es_avalancha(h):
    return f"""<p>El <b>método avalancha</b> ordena tus deudas por <b>tasa de interés, de mayor a menor</b>. Pagas el mínimo de todas y el resto va a la más cara. Es el método que menos intereses paga en total, matemáticamente.</p>
<h2>Cómo funciona, paso a paso</h2>
<ol><li>Lista tus deudas con saldo, tasa anual y mínimo.</li><li>Ordénalas por tasa, la más alta primero.</li><li>Paga el mínimo de todas.</li><li>Todo lo que sobra de tu pago mensual va a la primera de la lista.</li><li>Cuando la cierras, su pago se suma a la siguiente.</li></ol>
<h2>Ejemplo</h2>
{_lista(ES_D, _es)}
<p>Pagando {_es(ES_P)} por mes en total:</p>
{_comp_es()}
<p>La avalancha ataca primero a la {ESa[2][0]}, la de tasa más alta. La diferencia de intereses frente a bola de nieve es de {_es(ESn[1] - ESa[1])} en este ejemplo; crece cuanto más distintas son las tasas y más grandes los saldos caros.</p>
<h2>¿Cuándo no conviene?</h2>
<p>Si la deuda más cara es también la más grande, puedes pasar muchos meses sin cerrar ninguna. Si eso te desanima, bola de nieve puede funcionar mejor para ti aunque cueste algo más. Lo compara la {h.tool("debt")} con tus números.</p>
{_cierre_es(h)}"""


def es_vs(h):
    return f"""<p><b>¿Bola de nieve o avalancha?</b> Respuesta corta: avalancha paga menos intereses; bola de nieve cierra deudas antes y te mantiene motivado. Los dos funcionan si pagas más que el mínimo todos los meses.</p>
{_tabla(["", "Bola de nieve", "Avalancha"], [("Primero pagas", "Menor saldo", "Mayor tasa"), ("Intereses", "Algo más", "Los mínimos posibles"), ("Primera deuda cerrada", "Muy pronto", "Puede tardar"), ("Ideal si", "Te cuesta sostener hábitos", "Tienes tasas muy distintas")])}
<h2>Con números</h2>
{_lista(ES_D, _es)}
{_comp_es()}
<p>En este caso la diferencia es de {_es(ESn[1] - ESa[1])} de intereses y {ESn[0] - ESa[0]} mes(es). Si la diferencia es chica, elige el que vayas a sostener. Si es grande, avalancha.</p>
<h2>Una regla práctica</h2>
<p>Corre los dos con tus deudas reales en la {h.tool("debt")}. Si avalancha te ahorra poco, ve por bola de nieve. Si te ahorra mucho, avalancha, y celebra cada pago aunque no cierres una deuda.</p>
{_cierre_es(h)}"""


# ------------------------------------------------------------------ EN
def en_snowball_sheet(h):
    return f"""<p>A <b>debt snowball spreadsheet</b> lists your debts from the <b>smallest balance to the largest</b>, pays the minimum on all of them and sends every extra dollar to the smallest one. When it's gone, its payment rolls into the next debt. Here's how to build one for free, and what to watch out for.</p>
<h2>1. The debt list</h2>
{_lista(EN_D, _en)}
<p>Sort by balance (Data → Sort range in Google Sheets). The smallest balance is your first target.</p>
<h2>2. Your monthly debt budget</h2>
<p>Minimums here add up to ${_en(EN_MIN)}. Paying ${_en(EN_P)} a month leaves ${_en(EN_P - EN_MIN)} extra for the target debt: <code>=H1-SUM(D2:D5)</code>.</p>
<h2>3. The month-by-month sheet</h2>
<p>For each debt and month: <b>interest</b> = last balance × APR / 12; <b>payment</b> = minimum (or the balance, if smaller) + the extra if it's the target; <b>new balance</b> = last balance + interest − payment. The most common bug in free templates: when a debt is paid off mid-month, the leftover must roll to the next debt that same month.</p>
<h2>4. The result</h2>
{_comp_en()}
<p>The snowball clears the {ENn[2][0].lower()} first, a quick win that keeps you going.</p>
<p>Don't want to build formulas? Use the free {h.tool("debt")}: it runs Snowball and Avalanche in your browser.</p>
{_cierre_en(h)}"""


def en_avalanche_calc(h):
    return f"""<p>A <b>debt avalanche calculator</b> tells you how long it takes to pay off all your debts if you attack the <b>highest interest rate first</b>, and how much interest you save compared with the snowball. Our free {h.tool("debt")} does both; here's how to read the results.</p>
<h2>What to enter</h2>
<ul><li>Each debt's <b>balance</b>, <b>APR</b> and <b>minimum payment</b>.</li><li>Your <b>total monthly payment</b> for debt (more than the sum of minimums).</li></ul>
<h2>Worked example</h2>
{_lista(EN_D, _en)}
<p>Total payment ${_en(EN_P)}/month:</p>
{_comp_en()}
<p>The avalanche goes after the {ENa[2][0].lower()} first (highest APR) and saves ${_en(ENn[1] - ENa[1])} in interest here. The gap grows when rates are far apart and the expensive balances are large.</p>
<h2>How the math works</h2>
<p>Each month every debt accrues APR / 12 interest, every minimum is paid, and the rest goes to the highest-APR debt with a balance. When it hits zero, its payment rolls to the next one. That's exactly what the calculator simulates month by month.</p>
{_cierre_en(h)}"""


def en_credit_card(h):
    filas = [("$" + _en(p), f"{m} months", "$" + _en(i)) for p, m, i in TJ_EN]
    return f"""<p>The fastest way to <b>pay off credit card debt</b> is boring but it works: stop adding to it and pay well over the minimum every month. Here's how much that changes, and seven steps to get there.</p>
<h2>How much a bigger payment saves</h2>
<p>$5,000 balance at 24% APR, no new charges:</p>
{_tabla(["Monthly payment", "Paid off in", "Interest paid"], filas, (0, 1, 2))}
<p>Going from ${_en(TJ_EN[0][0])} to ${_en(TJ_EN[2][0])} a month saves ${_en(TJ_EN[0][2] - TJ_EN[2][2])} in interest.</p>
<h2>7 steps</h2>
<ol><li><b>Freeze the card</b>: remove it from wallets and shopping apps.</li><li><b>Set a fixed payment</b> above the minimum and automate it on payday.</li><li><b>Several cards?</b> Minimums on all, extra to one: highest APR (avalanche) or smallest balance (snowball). See <a href="/en/guides/debt-snowball-vs-avalanche/">snowball vs avalanche</a>.</li><li><b>Consider a 0% balance transfer</b> only if you can clear it before the promo ends and the fee is worth it.</li><li><b>Call and ask for a lower APR</b>: it works more often than people think.</li><li><b>Send windfalls</b> (tax refund, bonus) straight to the card.</li><li><b>Track progress monthly</b>: seeing the balance drop keeps you on plan.</li></ol>
<p>Model all your cards and loans together in the free {h.tool("debt")}.</p>
{_cierre_en(h)}"""


def en_vs(h):
    return f"""<p><b>Debt snowball vs avalanche</b>: the avalanche (highest APR first) always costs the least interest; the snowball (smallest balance first) gets you quick wins. Both work as long as you pay more than the minimums.</p>
{_tabla(["", "Snowball", "Avalanche"], [("Pay first", "Smallest balance", "Highest APR"), ("Interest", "A bit more", "Lowest possible"), ("First debt gone", "Fast", "Can take a while"), ("Best if", "Motivation is the issue", "Rates are very different")])}
<h2>Same debts, both methods</h2>
{_lista(EN_D, _en)}
{_comp_en()}
<p>Here the avalanche saves ${_en(ENn[1] - ENa[1])} and {ENn[0] - ENa[0]} month(s). Small gap? Pick the one you'll stick with. Big gap? Avalanche.</p>
<p>Compare both with your real debts in the free {h.tool("debt")}.</p>
{_cierre_en(h)}"""


def en_plan(h):
    return f"""<p>A <b>debt payoff plan</b> has five parts: a full debt list, one fixed monthly payment, a payoff order, a month-by-month schedule and a monthly check-in.</p>
<h2>1. List every debt</h2>
{_lista(EN_D, _en)}
<h2>2. Pick a fixed monthly payment</h2>
<p>Minimums total ${_en(EN_MIN)}; this plan pays ${_en(EN_P)} so ${_en(EN_P - EN_MIN)} goes to one target debt every month. Find room for it with the {h.tool("b503020")}.</p>
<h2>3. Choose the order</h2>
{_comp_en()}
<h2>4. Build the schedule</h2>
<p>Month by month, how much goes to each debt. When one is paid off, its payment rolls into the next, so your debt-free date is visible from day one.</p>
<h2>5. Check in monthly</h2>
<p>Tick off payments, update balances and add any extra money. Missed a month? Pay minimums and pick it back up; the plan recalculates.</p>
{_cierre_en(h)}"""


def _g(lang, slug, prod, ico, menu, cuerpo, kw, title, h1, desc, faq):
    return dict(lang=lang, slug=slug, prod=prod, tools=["debt", "b503020"], ico=ico, menu=menu, min=5, cuerpo=cuerpo, kw=kw, title=title, h1=h1, desc=desc, faq=faq)


FAQ_ES_GS = ("¿La plantilla sirve en Google Sheets?", "Sí. Funciona en Excel, Google Sheets (Archivo > Importar) y LibreOffice, sin macros. Trae además un tracker en PDF para imprimir.")
FAQ_EN_GS = ("Does the spreadsheet work in Google Sheets?", "Yes. It works in Google Sheets, Excel and LibreOffice, no macros or add-ons.")

GUIAS_T61 = [
    _g("es", "metodo-bola-de-nieve-deudas-excel", "deudas", "⛄", "Bola de nieve en Excel", es_nieve_excel, "método bola de nieve deudas excel",
       "Método bola de nieve para deudas en Excel: fórmulas y ejemplo",
       "Método bola de nieve para pagar deudas en Excel (con fórmulas)",
       "Cómo armar el método bola de nieve para deudas en Excel o Google Sheets: tabla, fórmulas mes a mes, ejemplo con números y calculadora gratis.",
       [("¿Qué es el método bola de nieve?", "Pagar primero la deuda de menor saldo mientras pagas el mínimo de las demás. Al cerrarla, su pago pasa a la siguiente."), FAQ_ES_GS,
        ("¿Bola de nieve paga más intereses que avalancha?", "Sí, en general algo más, porque no ataca primero la tasa más alta. A cambio cierras deudas antes.")]),
    _g("es", "como-pagar-la-tarjeta-de-credito-mas-rapido", "deudas", "💳", "Pagar la tarjeta más rápido", es_tarjeta, "cómo pagar la tarjeta de crédito más rápido",
       "Cómo pagar la tarjeta de crédito más rápido: 7 pasos y ejemplo",
       "Cómo pagar la tarjeta de crédito más rápido (y pagar menos intereses)",
       "Cómo pagar la tarjeta de crédito más rápido: cuánto cambia pagar más que el mínimo, 7 pasos concretos, varias tarjetas y calculadora gratis.",
       [("¿Conviene pagar solo el mínimo?", "No. Con tasas altas casi todo el mínimo se va en intereses y la deuda puede tardar años o no bajar nunca."),
        ("¿Qué tarjeta pago primero si tengo varias?", "La de tasa más alta si quieres pagar menos intereses, o la de menor saldo si necesitas ver avances rápido."), FAQ_ES_GS]),
    _g("es", "plan-para-pagar-deudas", "deudas", "🗓️", "Plan para pagar deudas", es_plan, "plan para pagar deudas",
       "Plan para pagar deudas: 5 pasos con ejemplo y plantilla",
       "Cómo armar un plan para pagar deudas en 5 pasos",
       "Arma tu plan para pagar deudas: lista, pago mensual fijo, orden (bola de nieve o avalancha), calendario de pagos y revisión mensual. Con ejemplo.",
       [("¿Cuánto debería destinar a deudas por mes?", "Más que la suma de los mínimos. Cualquier extra que vaya siempre a la misma deuda acorta el plan."), FAQ_ES_GS,
        ("¿Qué hago si un mes no llego?", "Paga los mínimos y retoma el plan al mes siguiente. Lo importante es no sumar deuda nueva.")]),
    _g("es", "metodo-avalancha-deudas", "deudas", "🏔️", "Método avalancha", es_avalancha, "método avalancha deudas",
       "Método avalancha para pagar deudas: cómo funciona y ejemplo",
       "Método avalancha para pagar deudas: pagar menos intereses",
       "El método avalancha paga primero la deuda de mayor tasa: cómo aplicarlo paso a paso, ejemplo con números y cuándo conviene más que bola de nieve.",
       [("¿El método avalancha es el que menos intereses paga?", "Sí: al atacar primero la tasa más alta, minimiza el interés total pagando lo mismo por mes."), FAQ_ES_GS]),
    _g("es", "bola-de-nieve-o-avalancha", "deudas", "⚖️", "Bola de nieve o avalancha", es_vs, "bola de nieve o avalancha deudas",
       "¿Bola de nieve o avalancha? Cuál conviene para tus deudas",
       "Bola de nieve o avalancha: qué método conviene para salir de deudas",
       "Bola de nieve vs avalancha con un ejemplo real: cuánto interés y cuántos meses ahorra cada método, y cómo elegir el tuyo con una calculadora gratis.",
       [("¿Cuál es mejor, bola de nieve o avalancha?", "Avalancha paga menos intereses; bola de nieve te da victorias rápidas. Si la diferencia es chica, elige el que vas a sostener."), FAQ_ES_GS]),
    _g("en", "debt-snowball-spreadsheet-free", "debt", "⛄", "Debt snowball spreadsheet", en_snowball_sheet, "debt snowball spreadsheet free",
       "Free Debt Snowball Spreadsheet: How to Build It (+ Formulas)",
       "Debt snowball spreadsheet: build it free in Google Sheets or Excel",
       "How to build a free debt snowball spreadsheet in Google Sheets or Excel: debt list, monthly formulas, a worked example and a free calculator.",
       [("Is there a free debt snowball spreadsheet?", "You can build one with the steps above, or use our free debt payoff calculator, which runs Snowball and Avalanche in your browser."), FAQ_EN_GS,
        ("What is the debt snowball method?", "Pay minimums on everything and put all extra money on the smallest balance; when it's paid off, roll its payment to the next.")]),
    _g("en", "debt-avalanche-calculator", "debt", "🏔️", "Debt avalanche calculator", en_avalanche_calc, "debt avalanche calculator",
       "Debt Avalanche Calculator: Payoff Date and Interest Saved",
       "Debt avalanche calculator: your payoff date and interest saved",
       "Use a free debt avalanche calculator to see your debt-free date and how much interest you save vs. the snowball. Worked example and how the math works.",
       [("How does the debt avalanche method work?", "Pay minimums on all debts and put every extra dollar on the highest-APR debt. When it's gone, roll its payment into the next highest."), FAQ_EN_GS]),
    _g("en", "how-to-pay-off-credit-card-debt-fast", "debt", "💳", "Pay off credit card debt fast", en_credit_card, "how to pay off credit card debt fast",
       "How to Pay Off Credit Card Debt Fast: 7 Steps + Example",
       "How to pay off credit card debt fast (7 steps)",
       "How to pay off credit card debt fast: what a bigger payment saves, 7 practical steps, handling several cards and a free payoff calculator.",
       [("Is paying only the minimum a bad idea?", "Yes. At typical APRs most of the minimum goes to interest, so the balance barely moves."),
        ("Should I do a balance transfer?", "Only if you can clear the balance before the 0% promo ends and the transfer fee is lower than the interest you'd save."), FAQ_EN_GS]),
    _g("en", "debt-snowball-vs-avalanche", "debt", "⚖️", "Snowball vs avalanche", en_vs, "debt snowball vs avalanche",
       "Debt Snowball vs Avalanche: Which Saves More? (Example)",
       "Debt snowball vs avalanche: which one should you use?",
       "Debt snowball vs avalanche with a real example: interest and months saved by each, and how to choose with a free calculator.",
       [("Which is better, snowball or avalanche?", "Avalanche costs less interest; snowball gives faster wins. If the gap is small, pick the one you'll stick with."), FAQ_EN_GS]),
    _g("en", "how-to-make-a-debt-payoff-plan", "debt", "🗓️", "Make a debt payoff plan", en_plan, "debt payoff plan",
       "How to Make a Debt Payoff Plan in 5 Steps (Example)",
       "How to make a debt payoff plan in 5 steps",
       "Make a debt payoff plan: list debts, set a fixed monthly payment, pick snowball or avalanche, build a schedule and check in monthly. With a worked example.",
       [("How much should I put toward debt each month?", "More than the sum of the minimums; any fixed extra aimed at one debt shortens the plan."), FAQ_EN_GS]),
]
