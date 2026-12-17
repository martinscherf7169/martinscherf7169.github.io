"""Guías universales del sitio (T29): 3 en español neutro y 3 en inglés, cada una con su keyword.
Cada cuerpo recibe h = ayudas de build.py: h.tool(id), h.gratis(), h.promo(pos), h.img(archivo, alt), h.prod (URL de la landing).
Los números de los ejemplos se calculan acá mismo y se comprueban con assert: si cambia un dato, no puede quedar un total viejo."""

FECHA = "2026-12-16"
VIDEO_PRESUPUESTO = "https://youtu.be/WfKXH4FB5Rk"


def _tabla(cab, filas, num=()):
    th = "".join(f"<th>{c}</th>" for c in cab)
    trs = "".join("<tr>" + "".join(f'<td{" class=n" if i in num else ""}>{c}</td>' for i, c in enumerate(f)) + "</tr>" for f in filas)
    return f'<div class="tblw"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'


def _es(n, d=0):
    return f"{n:,.{d}f}".replace(",", "_").replace(".", ",").replace("_", ".")


# ====================================================================== ES 1: cómo organizar gastos mensuales
def g_gastos(h):
    ingreso = 2400
    fijos = [("Vivienda", 780, 1), ("Internet y teléfono", 60, 5), ("Luz, agua y gas", 130, 16), ("Transporte", 120, 16), ("Seguro de salud", 90, 18), ("Pago mínimo de deuda", 60, 20)]
    anuales = [("Seguro del auto", 360), ("Regalos y fiestas", 300), ("Útiles y matrícula", 240), ("Mantenimiento del auto", 180)]
    variables = [("Supermercado", 460), ("Salidas", 150), ("Ropa y otros", 100)]
    ahorro = 360
    tf, ta, tv = sum(x[1] for x in fijos), sum(x[1] for x in anuales), sum(x[1] for x in variables)
    apartado = ta / 12
    assert (tf, ta, apartado, tv) == (1240, 1080, 90, 710) and ingreso == tf + apartado + ahorro + tv
    semana = tv * 12 / 52
    c1 = 780 + 60 + tv / 2
    c2 = 130 + 120 + 90 + 60 + tv / 2 + ahorro + apartado
    assert (c1, c2) == (1195, 1205)
    pct = lambda x: _es(x / ingreso * 100, 1) + " %"  # noqa: E731
    return f"""<p>Para <b>organizar tus gastos mensuales</b>, separa tu ingreso en cuatro partes apenas lo cobras: gastos fijos, una doceava parte de los gastos anuales, ahorro y gastos variables. Lo que queda para variables lo divides por semana, y ese es el único número que tienes que vigilar día a día.</p>
<p>Aquí está el método completo con un ejemplo de {_es(ingreso)} al mes. Los montos son inventados y no tienen símbolo de moneda: cámbialos por los tuyos.</p>
<h2>1. Anota tu ingreso neto y tus gastos fijos con su fecha</h2>
<p>Usa el ingreso neto, es decir, lo que de verdad llega a tu cuenta. Si cambia cada mes, toma el más bajo de los últimos seis. Después busca en los movimientos del banco todo lo que se repite y apunta el monto y el día de vencimiento.</p>
{_tabla(["Gasto fijo", "Vence el día", "Monto"], [(n, d, _es(m)) for n, m, d in fijos] + [("<b>Total</b>", "", f"<b>{_es(tf)}</b>")], (1, 2))}
<h2>2. Divide los gastos anuales entre 12</h2>
<p>Los seguros, los regalos de fin de año y la matrícula no son imprevistos: sabes que llegan. Súmalos y aparta una parte cada mes.</p>
{_tabla(["Gasto anual", "Al año", "Por mes"], [(n, _es(m), _es(m / 12)) for n, m in anuales] + [("<b>Total</b>", f"<b>{_es(ta)}</b>", f"<b>{_es(apartado)}</b>")], (1, 2))}
<p>Con {_es(apartado)} al mes en una cuenta aparte, el seguro de 360 deja de arruinarte el mes en que vence.</p>
<h2>3. Separa el ahorro y calcula lo que queda</h2>
<div class="box"><p><b>Para gastos variables = ingreso − fijos − apartado anual − ahorro</b></p><p>{_es(ingreso)} − {_es(tf)} − {_es(apartado)} − {_es(ahorro)} = <b>{_es(tv)}</b></p></div>
<p>Esos {_es(tv)} cubren el supermercado ({variables[0][1]}), las salidas ({variables[1][1]}) y la ropa y otros ({variables[2][1]}). Si el resultado te da negativo, el problema está en los gastos fijos o en la meta de ahorro, y ningún control del café lo va a resolver.</p>
<h2>4. Convierte lo variable en un límite por semana</h2>
<p>Un mes es demasiado largo para controlarlo de memoria. Multiplica por 12 y divide entre las 52 semanas del año: {_es(tv)} × 12 ÷ 52 = <b>{_es(semana)} por semana</b>. Si una semana te pasas 30, la siguiente tiene 30 menos.</p>
<h2>5. Reparte los pagos según cuándo cobras</h2>
<p>Muchas veces el dinero alcanza en el total del mes, pero no en la fecha. Si cobras dos veces al mes, asigna cada pago a un cobro. Con dos cobros de {_es(ingreso / 2)}:</p>
{_tabla(["", "Cobro del día 1", "Cobro del día 15"], [("Fijos que vencen después", "Vivienda e internet: 840", "Servicios, transporte, seguro y deuda: 400"), ("Gastos variables", _es(tv / 2), _es(tv / 2)), ("Ahorro y apartado anual", "0", _es(ahorro + apartado)), ("<b>Total</b>", f"<b>{_es(c1)}</b>", f"<b>{_es(c2)}</b>")], (1, 2))}
<p>El segundo cobro se pasa por 5, justo lo que sobra del primero. Si el tuyo no cuadra, pide cambiar la fecha de vencimiento de algún servicio: muchas empresas lo permiten.</p>
<h2>6. Compara con una referencia</h2>
<p>La regla 50/30/20 sugiere 50 % para necesidades, 30 % para gustos y 20 % para ahorro. En el ejemplo, los fijos más el supermercado suman {pct(tf + 460)}, las salidas, la ropa y otros {pct(250)}, el apartado anual {pct(apartado)} y el ahorro {pct(ahorro)}. Las necesidades pesan mucho más que la guía, algo común cuando la vivienda es cara. Sirve para saber dónde buscar: bajar la vivienda o el transporte cambia más que cancelar una suscripción.</p>
<p>Prueba tus números en la {h.tool("b503020")}. Para fijar cuánto apartar para una meta, usa la {h.tool("savings")}.</p>
{h.gratis()}
<h2>7. Revisa 15 minutos por semana</h2>
<p>Elige un día fijo, abre los movimientos del banco y haz tres cosas: anota los gastos con su categoría, compara con el límite de la semana y mira qué vence en los próximos siete días. Al cerrar el mes, ajusta un solo monto de tu presupuesto, el que más se desvió.</p>
<h2>¿Papel, Excel o una app?</h2>
<p>Da igual mientras lo abras cada semana. En Excel o Google Sheets las sumas por categoría se hacen solas. Si quieres armar el archivo desde cero, sigue la guía de <a href="/guias/como-hacer-planilla-de-gastos-mensuales-excel/">planilla de gastos en Excel</a> o mira el <a href="{VIDEO_PRESUPUESTO}" target="_blank" rel="noopener">video paso a paso para hacer un presupuesto mensual</a> en nuestro canal de YouTube.</p>
{h.img("presupuesto-02-resumen-anual", "Resumen anual de la plantilla Presupuesto Personal 2027, con ingresos y gastos de cada mes")}
<p>La plantilla <a href="{h.prod}">Presupuesto Personal 2027</a> aplica este método a los 12 meses: presupuesto contra gasto real por categoría, compras a plazos repartidas en el mes en que se pagan y hasta 8 metas de ahorro.</p>"""


# ====================================================================== ES 2: cómo planificar el año 2027
def g_anio(h):
    import datetime as dt
    assert dt.date(2027, 1, 1).weekday() == 4 and dt.date(2027, 2, 1).weekday() == 0 and dt.date(2027, 3, 1).weekday() == 0
    meta, llevo = 2400, 450
    falta = (meta - llevo) / 9
    assert round(falta, 2) == 216.67 and 52 * 3 == 156
    return f"""<p>Para <b>planificar el año 2027</b> haz cinco cosas en este orden: marca las fechas que ya conoces, elige tres metas que se puedan medir, divídelas en trimestres, pasa al calendario solo el primer trimestre y reserva 20 minutos por semana para revisar. Se hace en una tarde.</p>
<p>Planificar los 12 meses al detalle en enero casi nunca funciona, porque en abril ya cambió todo. Por eso aquí el año se define en grande y solo los próximos tres meses en concreto.</p>
<h2>Cómo cae el calendario 2027</h2>
<ul><li>El 1 de enero es <b>viernes</b>: la primera semana completa empieza el lunes 4.</li>
<li>Febrero empieza en <b>lunes</b> y tiene 28 días: cuatro semanas exactas, un buen mes para probar un hábito.</li>
<li>Los trimestres tienen 90, 91, 92 y 92 días. Para hacer cuentas, usa 13 semanas por trimestre.</li></ul>
<p>Los días festivos cambian según el país. En el {h.tool("cal")} eliges el tuyo entre varios y lo imprimes con los festivos marcados, o sin ninguno.</p>
<h2>Paso 1: marca lo que ya tiene fecha</h2>
<p>Antes de las metas, anota lo que no se mueve: festivos, vacaciones, cumpleaños, exámenes, entregas, renovaciones de seguros y documentos, consultas médicas. Así ves qué meses están cargados. Si en noviembre tienes una mudanza, no pongas ahí el cierre de un curso.</p>
<h2>Paso 2: elige tres metas con número y fecha</h2>
<p>"Ahorrar más" no se puede revisar. "Ahorrar {_es(meta)} antes del 31 de diciembre" sí. Escribe cada meta con una cantidad, una fecha y el motivo. Con tres metas hay espacio para el resto de tu vida; con diez, ninguna avanza.</p>
<h2>Paso 3: divide cada meta por trimestre</h2>
<p>Este es un ejemplo con tres metas comunes:</p>
{_tabla(["Meta 2027", "Cada trimestre", "Cada mes o semana"], [(f"Ahorrar {_es(meta)} para un viaje", _es(meta / 4), f"{_es(meta / 12)} al mes"), ("Leer 12 libros", "3 libros", "1 al mes"), ("Hacer ejercicio 3 veces por semana (156 sesiones)", "39 sesiones", "3 por semana")])}
<p>Al final de cada trimestre comparas y corriges. Si a fines de marzo ahorraste {llevo} en lugar de 600, te faltan {_es(meta - llevo)} en nueve meses: {_es(meta - llevo)} ÷ 9 = <b>{_es(falta, 2)} al mes</b>. La meta sigue siendo posible con unos 17 más por mes, y lo sabes en marzo, no en diciembre. La {h.tool("savings")} hace esta cuenta con tus números.</p>
<h2>Paso 4: baja al calendario solo el primer trimestre</h2>
<p>Para cada meta, escribe la próxima acción y ponle día. "Abrir la cuenta de ahorro el martes 5 de enero" se hace; "organizar mis finanzas" se posterga. Esta es una forma simple de repartir el año:</p>
{_tabla(["Trimestre", "Para qué usarlo", "Qué revisar al cierre"], [("Enero a marzo", "Arrancar las tres metas y crear la rutina semanal", "¿El ritmo es realista? Ajusta cantidades"), ("Abril a junio", "Avanzar en la meta más difícil", "Mitad del año: cambia o elimina lo que ya no importa"), ("Julio a septiembre", "Recuperar lo atrasado", "¿Qué falta para cerrar cada meta?"), ("Octubre a diciembre", "Cerrar, sin empezar metas nuevas", "Balance del año y primeras fechas de 2028")])}
<h2>Paso 5: revisa 20 minutos por semana</h2>
<p>Elige un momento fijo, por ejemplo el domingo por la tarde, y responde:</p>
<ol><li>¿Qué quedó pendiente y a qué día lo paso?</li><li>¿Qué tengo con fecha en los próximos siete días?</li><li>¿Cuáles son mis tres prioridades de la semana?</li><li>¿Qué acción mueve cada meta?</li></ol>
<p>Si una semana no lo haces, retoma en la siguiente sin intentar completar lo anterior.</p>
{h.gratis()}
<h2>Dónde escribirlo: papel o digital</h2>
<p>En papel lo tienes siempre a la vista. En la tablet o el teléfono lo llevas siempre contigo. Lo que importa es que el año, el mes y la semana estén en el mismo lugar, para que la meta de enero no quede en un cuaderno que no vuelves a abrir.</p>
{h.img("planner-03-vistas", "Páginas del Planner 2027: calendario anual y vista del mes de marzo")}
<p>El <a href="{h.prod}">Planner 2027</a> trae ese recorrido armado en PDF: año de un vistazo, metas, 12 meses con hábitos y finanzas, y 53 semanas de lunes a domingo. Hay una edición neutra y otras con los festivos de varios países. Si quieres seguir un hábito por mes, lee también <a href="/guias/como-hacer-un-habit-tracker/">cómo hacer un habit tracker</a>.</p>"""


# ====================================================================== ES 3: cómo hacer un habit tracker
def _racha(marcas):
    mejor = act = 0
    for m in marcas:
        act = act + 1 if m == "x" else 0
        mejor = max(mejor, act)
    return mejor


MARCAS = {"Leer 10 páginas": "xxxxx-xxxx-xxx", "Caminar 30 min": "x-x-x--x-x-x--", "Dormir antes de las 23": "xx-xxxx--xxxxx"}


def g_habit_es(h):
    filas = []
    for (n, m), meta in zip(MARCAS.items(), (14, 6, 12)):
        assert len(m) == 14
        hecho = m.count("x")
        filas.append((n, m.replace("x", "✓").replace("-", "·"), hecho, meta, f"{round(hecho / meta * 100)} %", _racha(m)))
    assert [(f[2], f[4], f[5]) for f in filas] == [(12, "86 %", 5), (6, "100 %", 1), (11, "92 %", 5)]
    return f"""<p>Un <b>habit tracker</b> (o registro de hábitos) es una cuadrícula con un hábito por fila y un día por columna. Para hacerlo, escribe de tres a cinco hábitos que se puedan responder con sí o no, dibuja 31 columnas, marca cada día que cumples y al final del mes cuenta las marcas. Puedes hacerlo en papel en cinco minutos o en Excel y Google Sheets con tres fórmulas.</p>
<p>Si solo quieres la hoja lista, el {h.tool("habits")} te deja escribir hasta 10 hábitos y descargar el mes en PDF, gratis y sin registrarte.</p>
<h2>Elige hábitos que se puedan marcar</h2>
<p>La casilla solo admite dos respuestas, así que el hábito tiene que ser concreto:</p>
{_tabla(["En lugar de", "Escribe", "Versión mínima para días difíciles"], [("Leer más", "Leer 10 páginas", "Leer 1 página"), ("Hacer ejercicio", "Caminar 30 minutos", "Caminar 5 minutos"), ("Dormir mejor", "Acostarme antes de las 23", "Dejar el teléfono fuera del cuarto"), ("Gastar menos", "Anotar los gastos del día", "Anotar solo el gasto más grande"), ("Tomar más agua", "Tomar 6 vasos de agua", "Un vaso al despertar")])}
<p>Decide también la <b>meta de días</b>. Caminar tres veces por semana es una meta de unos 13 días al mes, no de 31. Si mides contra 31, parece que fallas aunque cumplas.</p>
<h2>Cómo hacer un habit tracker en papel</h2>
<ol><li>Usa una hoja cuadriculada en horizontal. Deja unos 6 cm a la izquierda para los nombres.</li>
<li>Numera los días del 1 al 31 en la primera fila (28 en febrero de 2027).</li>
<li>Agrega dos columnas al final: "Total" y "Meta".</li>
<li>Pégala donde ya estás todos los días a la misma hora: junto al cepillo de dientes o la cafetera.</li></ol>
<h2>Cómo hacer un habit tracker en Excel o Google Sheets</h2>
<p>Pon los hábitos en la columna A, desde la fila 2, y los días 1 a 31 en las columnas B a AF. Marca con una <b>x</b>. Luego agrega estas columnas:</p>
{_tabla(["Columna", "Qué calcula", "Fórmula en la fila 2"], [("AG", "Días cumplidos", '<code>=CONTAR.SI(B2:AF2;"x")</code>'), ("AH", "Meta de días", "La escribes tú, por ejemplo 13"), ("AI", "% de la meta", "<code>=SI(AH2&gt;0;AG2/AH2;0)</code>")])}
<p>Para que las celdas se pinten solas, selecciona B2:AF6 y crea una regla de formato condicional: el texto es exactamente <b>x</b>, relleno verde. Si tu versión separa los argumentos con coma, cambia cada punto y coma por una coma.</p>
<h3>Fórmula para la racha más larga</h3>
<p>Necesitas una fila auxiliar por hábito. Para el de la fila 2, usa la fila 20:</p>
<div class="box"><p>En B20: <code>=SI(B2="x";1;0)</code></p><p>En C20, y arrastra hasta AF20: <code>=SI(C2="x";B20+1;0)</code></p><p>Racha más larga del mes: <code>=MAX(B20:AF20)</code></p></div>
<p>Cada día cumplido suma uno al anterior y cada día vacío vuelve a cero, así que el máximo de la fila es tu mejor racha.</p>
<p><b>Con casillas de verificación:</b> en Google Sheets puedes usar Insertar → Casilla de verificación. En ese caso cuenta con <code>=CONTAR.SI(B2:AF2;VERDADERO)</code> y en la racha reemplaza <code>B2="x"</code> por <code>B2=VERDADERO</code>.</p>
<h2>Ejemplo: dos semanas con tres hábitos</h2>
<p>Así quedan los primeros 14 días de un mes de ejemplo:</p>
{_tabla(["Hábito", "Días 1 a 14", "Cumplidos", "Meta", "% de la meta", "Mejor racha"], filas, (2, 3, 4, 5))}
<p>Caminar tiene la racha más corta y el mejor porcentaje, porque su meta es de tres días por semana. Por eso conviene mirar las dos columnas: la racha sirve para hábitos diarios y el porcentaje para todos.</p>
{h.gratis()}
<h2>Cómo leerlo al final del mes</h2>
<ul><li><b>80 % de la meta o más:</b> el hábito funciona. Mantenlo y, si quieres, agrega otro.</li><li><b>Entre 50 % y 80 %:</b> busca el patrón. Si fallas siempre los sábados, cambia la hora o quita ese día de la meta.</li><li><b>Menos de 50 %:</b> pásalo a su versión mínima o elimínalo un mes.</li></ul>
<p>Estos cortes son una guía práctica nuestra, no una regla científica. Sobre cuánto tarda un hábito en volverse automático, un estudio de University College London siguió a 96 personas durante 12 semanas y encontró un promedio de 66 días, con mucha diferencia entre personas. Así que un mes flojo no significa que el hábito fracasó.</p>
<h2>Del mes suelto a todo el año</h2>
{h.img("planner-01-portada", "Planner 2027 en PDF con seguimiento de hábitos en cada mes")}
<p>Si prefieres tener los hábitos junto a tus metas y tu agenda, el <a href="{h.prod}">Planner 2027</a> incluye una página de metas y hábitos en cada mes, en A4, Carta y versión para tablet. Para ordenar primero las metas, lee <a href="/guias/como-planificar-el-ano-2027/">cómo planificar el año 2027</a>.</p>"""


# ====================================================================== EN 1: how to price Etsy products
def g_price(h):
    mat, pack, labor = 5.20, 1.30, 20 * 15 / 60
    cost, label, ship, pct, flat = mat + pack + labor, 5.10, 5.95, .065 + .03, .20 + .25
    out = cost + label + flat

    def profit(p, ads=0):
        t = p + ship
        return t * (1 - pct - ads) - out

    be = out / (1 - pct) - ship
    tgt = out / (1 - pct - .25) - ship
    tgt_ads = out / (1 - pct - .25 - .15) - ship
    assert round(cost, 2) == 11.5 and round(out, 2) == 17.05 and round(be, 2) == 12.89 and round(tgt, 2) == 20.08 and round(tgt_ads, 2) == 27.81
    money = lambda x: f"-${-x:,.2f}" if round(x, 2) < 0 else f"${x:,.2f}"  # noqa: E731
    filas = [(money(p), money((p + ship) * pct + flat), money(profit(p)), f"{profit(p) / (p + ship) * 100:.1f}%", money(profit(p, .15))) for p in (12, 16, 20, 24, 28)]
    return f"""<p><b>To price an Etsy product, add up materials, packaging, labor, the shipping label and Etsy's flat fees, then divide by 1 minus Etsy's percentage fees minus the profit margin you want. Subtract the shipping you charge and you have the item price.</b> For a US shop, Etsy's percentage fees are 9.5% of the order and the flat fees are $0.45.</p>
<div class="box"><p><b>Item price = (costs + label + flat fees) ÷ (1 − fee % − margin %) − shipping charged</b></p></div>
<p>Below is the whole calculation with a candle, what changes when Offsite Ads kick in, and how to adjust it for digital products. To skip the algebra, the {h.tool("etsy")} solves it for 20 country settings.</p>
<h2>Step 1: add up what one item costs you</h2>
{_tabla(["Cost per candle (example)", "Amount"], [("Wax, wick, fragrance and jar", money(mat)), ("Box and filler", money(pack)), ("Labor: 15 minutes at $20 an hour", money(labor)), ("<b>Product cost</b>", f"<b>{money(cost)}</b>"), ("Shipping label you pay", money(label))], (1,))}
<p>Pay yourself for the time. If you leave labor out, the price only works while you work for free, and it breaks the day you hire help. Time a batch and divide: 8 candles in 2 hours is 15 minutes each.</p>
<h2>Step 2: list the Etsy fees</h2>
<p>These are the standard fees for a shop with a US bank account, from Etsy's Help Center:</p>
{_tabla(["Fee", "Amount", "Charged on"], [("Listing fee", "$0.20", "Each unit sold"), ("Transaction fee", "6.5%", "Item price + shipping + gift wrap"), ("Payment processing (US)", "3% + $0.25", "Order total, including sales tax"), ("Offsite Ads, only if the ad made the sale", "15% or 12%", "Order total, capped at $100")])}
<p>So the percentages add up to 9.5% and the flat part to $0.45. Outside the US, the processing rate changes and some countries add a regulatory operating fee. Sales tax is left out of this example; it only adds a few cents of processing.</p>
<h2>Step 3: find your break-even price</h2>
<p>With $5.95 shipping charged to the buyer:</p>
<div class="box"><p>($11.50 + $5.10 + $0.45) ÷ (1 − 0.095) = $17.05 ÷ 0.905 = $18.84</p><p>$18.84 − $5.95 shipping = <b>{money(be)} break-even item price</b></p></div>
<p>Anything under {money(be)} loses money, even though materials are only $5.20.</p>
<h2>Step 4: add the margin you want</h2>
<p>For a 25% margin on the order total:</p>
<div class="box"><p>$17.05 ÷ (1 − 0.095 − 0.25) = $17.05 ÷ 0.655 = $26.03</p><p>$26.03 − $5.95 = <b>{money(tgt)} item price</b></p></div>
<p>Check it: the order is $26.03, Etsy takes $2.92, you spend $16.60 on the product and label, and $6.51 is left. That's 25%.</p>
<h2>What each price really leaves you</h2>
{_tabla(["Item price", "Etsy fees", "Profit", "Margin", "Profit if Offsite Ads made the sale"], filas, (0, 1, 2, 3, 4))}
<p>Going from $16 to $20 is a 25% increase for the buyer, but your profit goes from {money(profit(16))} to {money(profit(20))}. Small price changes matter more than cheaper jars.</p>
<h2>Leave room for Offsite Ads and sales</h2>
<p>If your shop has never made $10,000 in any 365-day period, the Offsite Ads fee is 15% and you can opt out. Once it reaches that amount, the fee is 12% and you can't. To keep a 25% margin even on ad sales, this candle would need to cost {money(tgt_ads)}. Most sellers don't price every item that way. A practical check is that an ad sale should at least not lose money, and at {money(tgt)} it still leaves {money(profit(tgt, .15))}.</p>
<p>Do the same with discounts. At $20 with a 20% off coupon, the buyer pays $16, so look at the $16 row before you announce the sale.</p>
{h.gratis()}
<h2>How to price digital products on Etsy</h2>
<p>There's no label or materials per sale, so the flat $0.45 is what hurts. On a $3 printable, fees are $0.20 + $0.195 + $0.34 = <b>$0.74, about 25% of the price</b>. On a $9 printable they're $1.31, about 15%. That's why bundles tend to work better than very cheap single files. Your design time is a one-time cost: divide it by the sales you expect in a year.</p>
<h2>Should you copy competitor prices?</h2>
<p>Use them as a ceiling check, not as the formula. Open ten similar listings, add item price plus shipping, and see where yours falls. If your number is far above, look for savings in labor or the label first, or make the product easier to justify with better photos, a set or personalization. If it's below your break-even, that product doesn't belong in your shop at that price.</p>
{h.img("etsy-03-catalog", "Etsy Seller Profit Calculator: sample product catalog with fees, net profit, margin and suggested price per item")}
<p>The <a href="{h.prod}">Etsy Seller Profit Calculator</a> runs this math for a catalog of up to 100 products and flags the ones that lose money or fall under your target margin.</p>"""


# ====================================================================== EN 2: how to keep track of clients in Excel
def g_clients(h):
    deals = [("Maya Ortiz", "Website redesign", "Negotiation", 3000, .6, "Jan 12", "Overdue"), ("Leo Grant", "Logo + brand guide", "Proposal sent", 1200, .3, "Jan 13", "Today"),
             ("Priya Shah", "Landing page", "Lead", 800, .1, "Jan 20", "Scheduled")]
    tot, exp = sum(d[3] for d in deals), sum(d[3] * d[4] for d in deals)
    assert (tot, round(exp)) == (5000, 2240)
    return f"""<p><b>To keep track of clients in Excel, use one row per client with eight columns: name, contact, stage, deal value, last contact, next step, next follow-up date and status. Make the status a formula that compares the follow-up date with today, then sort by it every morning.</b> The date column is the one that matters, because a client list without a next step is just an address book.</p>
<p>The steps below work the same in Excel and Google Sheets, and take about 15 minutes.</p>
<h2>1. Set up the columns</h2>
{_tabla(["Column", "What goes in it", "Example"], [("A · Client", "Person or company, one row each", "Maya Ortiz"), ("B · Contact", "Email or phone, whichever they answer", "maya@example.com"), ("C · Stage", "Pick from a list", "Negotiation"), ("D · Value", "What the deal is worth", "3000"), ("E · Last contact", "Date you last talked", "2027-01-05"), ("F · Next step", "A verb: send, call, ask", "Send revised scope"), ("G · Next follow-up", "The date you'll do it", "2027-01-12"), ("H · Status", "Formula, never typed", "Overdue")])}
<p>Freeze the first row and turn the range into a table (Ctrl + T in Excel) so formulas fill down on their own.</p>
<h2>2. Make the stage a dropdown</h2>
<p>If you type stages by hand, "Proposal", "proposal sent" and "Sent proposal" become three different things and nothing adds up. In Excel use <b>Data → Data Validation → List</b>; in Google Sheets, <b>Insert → Dropdown</b>. Five stages are enough for most freelancers: <b>Lead, Proposal sent, Negotiation, Won, Lost</b>.</p>
<h2>3. Let a formula tell you who to contact</h2>
<p>Put this in H2 and fill it down:</p>
<div class="box"><p><code>=IF(OR(G2="",C2="Won",C2="Lost"),"",IF(G2&lt;TODAY(),"Overdue",IF(G2=TODAY(),"Today","Scheduled")))</code></p></div>
<p>Then add conditional formatting: red when the cell says Overdue, yellow when it says Today. On January 13, 2027, a small list looks like this:</p>
{_tabla(["Client", "Deal", "Stage", "Value", "Next follow-up", "Status"], [(d[0], d[1], d[2], f"${d[3]:,}", d[5], d[6]) for d in deals], (3,))}
<p>Maya gets the first message today, Leo the second, and Priya can wait a week. These clients are made up, but the order is what you want to see when you open the file.</p>
<h2>4. Catch the clients with no next step</h2>
<p>The expensive mistake is the client with an empty date, because nothing turns red. Count them with:</p>
<div class="box"><p><code>=COUNTIFS(A2:A200,"&lt;&gt;",G2:G200,"",C2:C200,"&lt;&gt;Won",C2:C200,"&lt;&gt;Lost")</code></p></div>
<p>If the result isn't zero, give each of those clients a date or mark them Lost.</p>
<h2>5. Estimate what's coming in</h2>
<p>Adding up every open deal makes you feel richer than you are. Multiply each value by its chance to close. With 10% for leads, 30% for proposals and 60% for negotiations:</p>
<div class="box"><p>$3,000 × 60% + $1,200 × 30% + $800 × 10% = $1,800 + $360 + $80 = <b>${exp:,.0f} expected</b>, out of ${tot:,} open</p></div>
<p>The percentages are only an example. After 20 or 30 closed deals, replace them with your own: deals won divided by deals that reached that stage. Try it with your numbers:</p>
{h.demo}
<h2>6. Keep notes and invoices apart</h2>
<p>When the notes cell turns into a paragraph, start a second sheet with one row per conversation: date, client, channel and what was agreed. Do the same for invoices: number, client, amount, issued, due and paid. To see what a client still owes you, with the client in column B, the amount in C and the paid date in F:</p>
<div class="box"><p><code>=SUMIFS(Invoices!C:C,Invoices!B:B,A2,Invoices!F:F,"")</code></p></div>
{h.gratis()}
<h2>The 10-minute weekly routine</h2>
<ol><li>Every morning: sort by status and clear Overdue and Today.</li><li>After each call: update last contact, next step and next date before you close the file.</li><li>Fridays: fix clients with no date, mark dead deals as Lost and check unpaid invoices.</li></ol>
<h2>When a spreadsheet stops being enough</h2>
<p>A spreadsheet is fine while one or two people use it and you have up to a few hundred contacts. Move to a CRM app when several people edit the same clients all day, when you need emails logged automatically, or when you store sensitive data that requires access controls. Whatever you use, collect only the client details you need and don't leave the file on a public link.</p>
{h.img("crm-03-follow-ups", "Follow-ups tab of Simple CRM for Freelancers with overdue tasks in red, sample data")}
<p>If you'd rather not build it, <a href="{h.prod}">Simple CRM for Freelancers</a> has contacts, deals, follow-ups and invoices already connected, plus a dashboard with expected revenue and win rate. If you sell products as well as services, see <a href="/en/guides/how-to-price-etsy-products/">how to price Etsy products</a>.</p>"""


# ====================================================================== EN 3: habit tracker ideas
IDEAS = [
    ("Health and movement", [("Walk 30 minutes", "Walk to the corner"), ("Stretch for 10 minutes", "One stretch"), ("Drink 6 glasses of water", "One glass on waking"), ("Strength workout", "5 push-ups"), ("Eat a vegetable at lunch", "One bite-size portion"), ("Take the stairs", "One floor"), ("Cook dinner at home", "Cook one side"), ("Take medication or vitamins", "Set it next to your toothbrush")]),
    ("Sleep", [("In bed by 11 pm", "Alarm to start winding down"), ("No phone in bed", "Charge it across the room"), ("No caffeine after 2 pm", "Switch one cup to decaf"), ("Same wake-up time", "Within 30 minutes"), ("Read before sleep", "One page")]),
    ("Money", [("Log every expense", "Log the biggest one"), ("No-spend day", "No online shopping"), ("Bring lunch from home", "Bring a snack"), ("Move money to savings", "Move $1"), ("Check your bank balance", "Open the app")]),
    ("Work and study", [("Write tomorrow's top 3", "Write one"), ("One hour of focused work", "10 minutes"), ("Inbox to zero", "Answer one hard email"), ("Practice a language", "One lesson"), ("Follow up with one client", "Send one line"), ("Study 45 minutes", "Open the notes")]),
    ("Home", [("Make the bed", "Pull up the covers"), ("10-minute tidy", "Clear one surface"), ("Dishes done before bed", "Rinse them"), ("One load of laundry", "Fold five items"), ("Water the plants", "Check one")]),
    ("Mind and mood", [("Meditate 10 minutes", "Three slow breaths"), ("Journal", "One sentence"), ("Write 3 things you're grateful for", "One thing"), ("Go outside in daylight", "Two minutes"), ("30 minutes without a screen", "One meal")]),
    ("People and fun", [("Call or text someone you love", "Send a photo"), ("Phone-free dinner", "First 10 minutes"), ("Play with the kids or the dog", "5 minutes"), ("Work on a hobby", "Set out the materials"), ("Practice an instrument", "One song")]),
]


def g_ideas(h):
    n = sum(len(x[1]) for x in IDEAS)
    assert n == 39
    bloques = "".join(f"<h3>{t}</h3>" + _tabla(["Habit", "Tiny version for bad days"], it) for t, it in IDEAS)
    ej = [("Read 10 pages", 25, 21), ("Walk 30 minutes", 21, 16), ("Log every expense", 31, 30), ("Meditate 10 minutes", 20, 8)]
    filas = [(a, g, d, f"{round(d / g * 100)}%", "Keep it" if d / g >= .8 else "Find the pattern" if d / g >= .5 else "Shrink it") for a, g, d in ej]
    assert [f[3] for f in filas] == ["84%", "76%", "97%", "40%"]
    return f"""<p><b>Good habit tracker ideas are small, specific and answerable with yes or no: walk 30 minutes, read 10 pages, log every expense, be in bed by 11 pm.</b> Below are {n} of them by area, each with a tiny version for bad days. Pick three to five, not all {n}.</p>
<p>When you've picked, type them into the {h.tool("habits")}. It gives you a one-page grid for any month of 2027, free and with no sign-up.</p>
<h2>{n} habit tracker ideas by category</h2>
{bloques}
<h2>Habit tracker ideas for adults, students and work</h2>
<p>If choosing is the hard part, start from one of these sets of four and change what doesn't fit:</p>
{_tabla(["If you are…", "Start with"], [("A busy adult", "Walk 30 minutes · Log every expense · 10-minute tidy · In bed by 11 pm"), ("A student", "Study 45 minutes · Read before sleep · No phone in bed · Write tomorrow's top 3"), ("A freelancer", "One hour of focused work · Follow up with one client · Move money to savings · Take a daylight walk"), ("Starting from zero", "One glass of water on waking · Make the bed · One page · One sentence in a journal")])}
<h2>How to choose without overloading yourself</h2>
<ol><li><b>Pick at most one from each area.</b> Five health habits at once compete for the same hour.</li>
<li><b>Set a goal in days.</b> Three walks a week is about 13 days a month. Measured against 31, it would look like failure.</li>
<li><b>Attach it to something you already do.</b> "After I pour my coffee, I write tomorrow's top 3."</li>
<li><b>Skip outcomes.</b> "Lose 5 pounds" isn't a box you can tick today. "Cook dinner at home" is.</li></ol>
<p>For movement, a useful reference is the World Health Organization's recommendation for adults: at least 150 minutes of moderate activity a week. That's a 30-minute walk on five days, or about 21 days in a month.</p>
<h2>Example: reading your tracker at the end of January</h2>
{_tabla(["Habit", "Goal (days)", "Done", "% of goal", "Next month"], filas, (1, 2, 3))}
<p>The cutoffs are ours and easy to remember: 80% or more, keep it; 50% to 79%, look for the day or time that fails; under 50%, switch to the tiny version. In this example, ten minutes of meditation becomes three slow breaths in February.</p>
<p>Don't quit because of one blank week. In a University College London study that followed 96 people for 12 weeks, it took 66 days on average for a habit to feel automatic, with big differences between people. Missing a single day didn't hurt the process.</p>
{h.gratis()}
<h2>Paper, spreadsheet or app?</h2>
<ul><li><b>Paper</b> is the easiest to see. Tape it next to the coffee maker. You count totals by hand.</li><li><b>A spreadsheet</b> counts percentages and streaks for you, and shows the whole year.</li><li><b>An app</b> sends reminders, but many limit the number of habits on the free plan.</li></ul>
<p>To count a row yourself in Excel or Google Sheets, with an x on the days you did it: <code>=COUNTIF(B2:AF2,"x")</code>.</p>
{h.img("goals-03-habit-tracker", "Sample month of the 2027 Goal and Habit Tracker with eight habits, percentages and best streaks")}
<p>The <a href="{h.prod}">2027 Goal &amp; Habit Tracker</a> does this for 12 months and up to 12 habits, carries streaks from one month to the next and links each habit to a yearly goal. If one of your goals is money, the {h.tool("savings")} tells you how much to set aside each month.</p>"""


UCL = ("University College London: Busting the 21 days habit formation myth", "https://blogs.ucl.ac.uk/bsh/2012/06/29/busting-the-21-days-habit-formation-myth/")
LALLY = ("Lally et al. (2010), European Journal of Social Psychology: How are habits formed", "https://doi.org/10.1002/ejsp.674")

# ====================================================================== ES 4 (T61): cómo salir de deudas 2027
def g_deudas(h):
    return f"""<p>Para <b>salir de deudas en 2027</b> necesitas tres cosas: la lista completa de lo que debes, un monto fijo por mes para pagar y un orden. El orden lo eliges entre dos métodos probados, <b>bola de nieve</b> y <b>avalancha</b>, y una plantilla te muestra cada mes cuánto pagar de cada deuda y cuándo terminas.</p>
<h2>1. Haz la lista completa de tus deudas</h2>
<p>Tarjetas, préstamos, cuotas sin interés, adelantos, lo que le debes a un familiar. De cada una anota tres datos: <b>saldo</b>, <b>tasa anual</b> (la TNA del resumen; si tienes la mensual, multiplícala por 12) y <b>pago mínimo</b>. Las deudas sin interés también van: ocupan parte de tu pago mensual.</p>
<h2>2. Define cuánto pagas por mes, en total</h2>
<p>Suma los mínimos. Tu monto mensual para deudas tiene que ser mayor: la diferencia es lo que acelera todo. Págalo el mismo día que cobras, antes de gastar en otra cosa. Si un mes recibes un extra (aguinaldo, bono, una venta), va completo a la deuda objetivo.</p>
<h2>3. Elige el orden: bola de nieve o avalancha</h2>
{_tabla(["", "Bola de nieve", "Avalancha"], [("Primero pagas", "La deuda con menor saldo", "La deuda con mayor tasa"), ("Ventaja", "Cierras deudas rápido y te motiva", "Pagas menos intereses"), ("Conviene si", "Necesitas ver avances pronto", "Tienes una tarjeta con tasa muy alta")])}
<p>En los dos pagas el mínimo de todo y el resto va a una sola deuda. Cuando la terminas, su pago pasa a la siguiente. Prueba tus números gratis en la {h.tool("debt")}: te dice tu fecha libre de deudas con cada método y cuánto interés te ahorras.</p>
<h2>4. Ejemplo con números</h2>
<p>Tarjeta de 3.000 al 60 % anual (mínimo 90), préstamo de 5.000 al 35 % (mínimo 180) y celular en 12 cuotas de 50 sin interés. Pagando 500 por mes en total:</p>
{_tabla(["Método", "Libre de deudas en", "Intereses"], [("Avalancha", "26 meses", "≈ 4.370"), ("Bola de nieve", "27 meses", "≈ 4.690"), ("Solo mínimos", "Nunca: el interés de la tarjeta (150) supera su mínimo (90)", "–")], (1, 2))}
<p>La lección: con tarjetas de tasa alta, pagar solo el mínimo no es un plan. Subir el pago mensual, aunque sea un poco, cambia la fecha final en años.</p>
<h2>5. Pon el plan en una plantilla y márcalo cada mes</h2>
<p>Un plan que no ves se abandona en marzo. Lo que funciona es una planilla con un <b>tablero</b> que muestre tu fecha libre de deudas y cuánto llevas pagado, un <b>calendario de pagos</b> mes a mes con cuánto pagar de cada deuda, un <b>gráfico de progreso</b> de la deuda total y un <b>tracker imprimible</b> para pintar un casillero cada vez que pagas.</p>
{h.img("deudas-02-resumen", "Tablero de la plantilla Plan para salir de deudas 2027 con fecha libre de deudas y comparación de métodos")}
<p>La plantilla <a href="{h.prod}">Plan para salir de deudas 2027</a> trae todo eso para Excel y Google Sheets: hasta 10 deudas, bola de nieve vs. avalancha, calendario mes a mes, gráfico y tracker en PDF para imprimir. Pago único.</p>
{h.comprar()}
<h2>6. Evita volver a endeudarte</h2>
<ul>
<li>Deja de usar la tarjeta que estás pagando: guárdala o bájale el límite.</li>
<li>Arma un fondo de emergencia chico (aunque sea un mes de gastos fijos) en paralelo.</li>
<li>Compra en cuotas solo lo que ya entra en tu presupuesto de este mes. La {h.tool("b503020")} te ayuda a ver cuánto te queda.</li>
<li>Revisa el plan una vez por mes: marca los pagos y actualiza los saldos.</li>
</ul>"""


GUIAS = [
    dict(lang="es", slug="como-salir-de-deudas-2027", prod="deudas", tools=["debt", "b503020"], ico="❄️", menu="Salir de deudas en 2027", min=6, cuerpo=g_deudas,
         kw="como salir de deudas 2027 plantilla",
         title="Cómo salir de deudas en 2027: método y plantilla",
         h1="Cómo salir de deudas en 2027: método paso a paso y plantilla",
         desc="Cómo salir de deudas en 2027: lista tus deudas, fija un pago mensual y elige bola de nieve o avalancha. Ejemplo con números, calculadora gratis y plantilla.",
         faq=[("¿Qué deuda pago primero?", "Con bola de nieve, la de menor saldo; con avalancha, la de mayor tasa. Avalancha cuesta menos intereses; bola de nieve da victorias rápidas. Las dos pagan el mínimo de todas."),
              ("¿Cuánto tardo en salir de deudas?", "Depende del saldo, las tasas y cuánto pagas por mes. Carga tus datos en la calculadora gratis y ves tu fecha exacta con cada método."),
              ("¿Conviene refinanciar o consolidar?", "Solo si la nueva tasa es menor y no vuelves a usar la tarjeta. Carga la deuda nueva en la calculadora y compara la fecha y los intereses."),
              ("¿La plantilla sirve en Google Sheets?", "Sí. Funciona en Excel y en Google Sheets (Archivo > Importar), y el tracker viene en PDF para imprimir.")]),
    dict(lang="es", slug="como-organizar-gastos-mensuales", prod="presupuesto", tools=["b503020", "savings"], ico="🗂️", menu="Organizar gastos mensuales", min=6, cuerpo=g_gastos,
         kw="cómo organizar gastos mensuales",
         title="Cómo organizar gastos mensuales en 7 pasos (con ejemplo)",
         h1="Cómo organizar tus gastos mensuales: método en 7 pasos con ejemplo",
         desc="Separa fijos, gastos anuales, ahorro y variables, y quédate con un límite por semana. Método para organizar tus gastos mensuales con un ejemplo completo.",
         faq=[("¿Cuál es la mejor forma de organizar los gastos del mes?", "Separar el dinero el mismo día en que cobras: primero los fijos, luego una doceava parte de los gastos anuales y el ahorro, y al final los variables, divididos en un límite por semana."),
              ("¿Qué hago si mis ingresos cambian cada mes?", "Arma el presupuesto con el ingreso más bajo de los últimos seis meses. Lo que cobres por encima va a ahorro, a gastos anuales o a deudas."),
              ("¿Cómo organizo mis gastos si cobro cada quincena?", "Asigna cada pago al cobro anterior a su vencimiento y reparte los gastos variables en partes iguales. Si un cobro no alcanza, pasa el ahorro al otro o pide cambiar una fecha de vencimiento."),
              ("¿Cuánto debería ahorrar por mes?", "La regla 50/30/20 sugiere el 20 % del ingreso neto. Si hoy no llegas, empieza con un monto que puedas repetir y súbelo cuando baje un gasto fijo.")]),
    dict(lang="es", slug="como-planificar-el-ano-2027", prod="planner", tools=["cal", "savings"], ico="🧭", menu="Planificar el año 2027", min=6, cuerpo=g_anio,
         kw="cómo planificar el año 2027",
         title="Cómo planificar el año 2027 paso a paso (con ejemplo)",
         h1="Cómo planificar el año 2027 en 5 pasos, con ejemplo de metas",
         desc="Planifica tu 2027 en una tarde: fechas fijas, tres metas medibles, división por trimestre y revisión semanal. Con tabla de ejemplo y calendario gratis.",
         faq=[("¿Cuándo conviene planificar el año?", "Entre diciembre y la primera semana de enero, aunque puedes empezar en cualquier mes: planificas el trimestre en curso y sigues igual."),
              ("¿Cuántas metas debería poner para 2027?", "Tres es un buen número. Si tienes más, elige las tres primeras y deja el resto en una lista para revisar a mitad de año."),
              ("¿Qué hago si me atraso con el plan?", "Vuelve a calcular con lo que falta y el tiempo que queda. Si el nuevo ritmo no es realista, cambia la cantidad o la fecha en la revisión del trimestre."),
              ("¿En qué día empieza 2027?", "El 1 de enero de 2027 es viernes. El año tiene 365 días y termina también en viernes.")]),
    dict(lang="es", slug="como-hacer-un-habit-tracker", prod="planner", tools=["habits", "cal"], ico="✅", menu="Hacer un habit tracker", min=6, cuerpo=g_habit_es,
         kw="cómo hacer un habit tracker",
         title="Cómo hacer un habit tracker en papel, Excel o Google Sheets",
         h1="Cómo hacer un habit tracker en papel, Excel o Google Sheets",
         desc="Haz tu habit tracker en 5 minutos: qué hábitos elegir, plantilla en papel y fórmulas para contar días, porcentaje y racha más larga en Excel y Sheets.",
         faq=[("¿Qué es un habit tracker?", "Es un registro de hábitos: una cuadrícula con un hábito por fila y un día por columna, donde marcas los días que cumpliste."),
              ("¿Cuántos hábitos conviene seguir?", "De tres a cinco para empezar. Cuando uno pasa del 80 % de su meta durante un mes, puedes agregar otro."),
              ("¿Qué pasa si fallo un día?", "Deja la casilla vacía y sigue al día siguiente. No la completes después: el registro sirve para ver el patrón real."),
              ("¿Cómo cuento los días cumplidos en Excel?", "Marca con una x y usa CONTAR.SI sobre la fila del hábito. Para el porcentaje, divide ese total por tu meta de días.")],
         fuentes=[UCL, LALLY, ("Google: casillas de verificación en Hojas de cálculo", "https://support.google.com/docs/answer/7684717?hl=es")]),
    dict(lang="en", slug="how-to-price-etsy-products", prod="etsy", tools=["etsy", "savings"], ico="🏷️", menu="How to price Etsy products", min=7, cuerpo=g_price,
         kw="how to price etsy products",
         title="How to Price Etsy Products: Formula, Fees & Example",
         h1="How to price Etsy products: the formula, with fees and a worked example",
         desc="The Etsy pricing formula with every fee included: break-even price, target margin, Offsite Ads and digital products, worked out with real numbers.",
         faq=[("What is a good profit margin on Etsy?", "There's no official number. Calculate it on the order total after fees, materials, label and your labor, and check that an Offsite Ads sale (15% or 12% extra) doesn't turn it negative."),
              ("Should I include shipping in the price?", "Etsy's 6.5% transaction fee applies to shipping too, so the fees are the same either way. Compare the total the buyer pays, and choose whichever looks clearer for your product."),
              ("How do I price handmade items for my time?", "Set an hourly rate, time a full batch and divide by the number of pieces. Add that amount to the cost of each item before fees and margin."),
              ("How much does Etsy take from a $20 sale?", "For a US shop with no shipping charged and no ads: $0.20 + $1.30 + $0.85 = $2.35, or 11.75%. With shipping the fees are charged on the total.")],
         fuentes=[("Etsy Help: What are the Fees and Taxes for Selling on Etsy?", "https://help.etsy.com/hc/en-us/articles/115014483627"),
                  ("Etsy Help: What are Payment Processing Fees for Selling on Etsy?", "https://help.etsy.com/hc/en-us/articles/115015628847"),
                  ("Etsy Help: How Etsy's Offsite Ads Work", "https://help.etsy.com/hc/en-us/articles/360000338367")]),
    dict(lang="en", slug="how-to-keep-track-of-clients-in-excel", prod="crm", tools=["savings", "b503020"], ico="📇", menu="Keep track of clients in Excel", min=6, cuerpo=g_clients,
         kw="how to keep track of clients in excel",
         title="How to Keep Track of Clients in Excel (Formulas Included)",
         h1="How to keep track of clients in Excel or Google Sheets",
         desc="Set up a client tracker in 15 minutes: the 8 columns you need, a formula that flags overdue follow-ups, expected revenue and a 10-minute weekly routine.",
         faq=[("Can I use Excel as a CRM?", "Yes, for one or two people and up to a few hundred contacts. You need a stage list, a next follow-up date and a formula that flags what's overdue."),
              ("What information should I track for each client?", "Name, best contact, stage, deal value, last contact, next step, next follow-up date and status. Add invoices in a separate sheet."),
              ("How often should I follow up with a client?", "Set the date during the conversation itself. If you didn't agree on one, three to five business days after sending a proposal is a reasonable default."),
              ("Does this work in Google Sheets?", "Yes. The formulas in this guide are the same in Excel and Google Sheets.")],
         fuentes=[("Google Docs Editors Help: COUNTIFS", "https://support.google.com/docs/answer/3256550"),
                  ("Google Docs Editors Help: Create a dropdown list", "https://support.google.com/docs/answer/186103")]),
    dict(lang="en", slug="habit-tracker-ideas", prod="goals", tools=["habits", "savings"], ico="💡", menu="Habit tracker ideas", min=6, cuerpo=g_ideas,
         kw="habit tracker ideas",
         title="39 Habit Tracker Ideas for 2027 (With Tiny Versions)",
         h1="39 habit tracker ideas for 2027, each with a tiny version",
         desc="39 habit tracker ideas by area: health, sleep, money, work, home, mind and people. Each has a tiny version for bad days, plus a free printable grid.",
         faq=[("What should I put in a habit tracker?", "Three to five actions you can answer with yes or no at the end of the day, such as read 10 pages, walk 30 minutes or log every expense."),
              ("How many habits should I track at once?", "Start with three to five. Add one only after another has stayed above 80% of its goal for a month."),
              ("What are good habits to track daily?", "Water, sleep time, a short walk, reading, logging expenses and writing tomorrow's priorities all work well, because you either did them or you didn't."),
              ("How long does it take to build a habit?", "In a University College London study of 96 people, 66 days on average, with wide differences between people and habits.")],
         fuentes=[UCL, LALLY, ("World Health Organization: Physical activity", "https://www.who.int/news-room/fact-sheets/detail/physical-activity")]),
]


# T61: paquete SEO long tail de deudas
from t61_guias import GUIAS_T61  # noqa: E402
GUIAS += GUIAS_T61
