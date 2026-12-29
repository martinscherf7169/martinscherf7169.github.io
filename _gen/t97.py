"""T97 (T60): potenciar páginas en posición 5-20 de Google (GSC 28d al 26/12/2026, trafico/gsc-oportunidades.csv).
aplicar(root): post-proceso del HTML ya escrito (después de t90/t95, antes de t91 que solo toca title/meta):
  1) sección nueva con H2 = consulta real que ya da impresiones + tabla/ejemplo + preguntas, antes del bloque t90 o de </main>;
     las preguntas se suman al JSON-LD FAQPage de la página (o se crea uno).
  2) 2-3 enlaces contextuales hacia cada página desde páginas relacionadas (párrafo antes del primer <h2> del <main>).
  3) enlaces contextuales a /acerca/ y /en/about/ desde la home y los hubs.
No toca <title> ni meta description (en medición hasta 10/01/2027)."""
import html
import json
import os
import re


def n_es(x):
    return f"{x:,.0f}".replace(",", ".")


def n_en(x):
    return f"{x:,.0f}"


def tabla(cab, filas):
    th = "".join(f"<th>{c}</th>" for c in cab)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in f) + "</tr>" for f in filas)
    return f'<div style="overflow-x:auto"><table class="t97-t"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


# ---------- contenido por página: (h2, cuerpo html, [(pregunta, respuesta)]) ----------
C = {}

semanal = [1000, 1500, 2000, 5000, 10000, 20000]
C["herramientas/calculadora-de-ahorro"] = (
    "Si ahorro por semana, ¿cuánto junto en un año?",
    "<p>Un año tiene 52 semanas, así que el ahorro anual es <b>lo que apartás por semana × 52</b>. En 6 meses son 26 semanas. "
    "La tabla no suma intereses (si el dinero rinde, junta un poco más).</p>"
    + tabla(["Ahorro semanal", "En 6 meses (26 sem.)", "En 1 año (52 sem.)", "Equivale por mes"],
            [[f"${n_es(s)}", f"${n_es(s * 26)}", f"<b>${n_es(s * 52)}</b>", f"${n_es(s * 52 / 12)}"] for s in semanal])
    + "<p>Ejemplo: si ahorrás <b>1.500 pesos semanales</b>, en un año juntás <b>78.000 pesos</b>; con <b>10.000 pesos semanales</b>, <b>520.000 pesos</b>. "
      "Para programar un ahorro mensual hacé la cuenta al revés: meta ÷ meses, o usá la calculadora de arriba con tu fecha objetivo.</p>"
      "<h3>¿Cuánto ahorrar al mes?</h3><p>Una referencia común es la regla 50/30/20: 50 % del ingreso para necesidades, 30 % para gustos y <b>20 % para ahorro</b>. "
      "Si hoy no llegás, empezá con 5 % o 10 % automático el día de cobro y subilo cada trimestre.</p>",
    [("Si ahorro 1.500 pesos semanales, ¿cuánto es en un año?", "1.500 × 52 semanas = 78.000 pesos en un año (39.000 en 6 meses), sin contar intereses."),
     ("Si ahorro 10.000 pesos semanales, ¿cuánto es en un año?", "10.000 × 52 = 520.000 pesos en un año, unos 43.333 por mes."),
     ("¿Cómo programo un ahorro mensual?", "Dividí la meta por los meses que faltan y programá una transferencia automática a una cuenta aparte el día que cobrás, antes de gastar."),
     ("¿Un círculo de ahorro es lo mismo que ahorrar?", "No. Un plan o círculo de ahorro (por ejemplo, de autos) es un sistema de grupos con cuotas para adjudicar un bien: no es una cuenta donde se acumula tu dinero. Para una meta propia, la calculadora te da la cuota mensual.")])

C["en/budget-spreadsheet-2027"] = (
    "How to set up a 2027 budget spreadsheet in 5 steps",
    "<ol><li><b>Income:</b> enter monthly take-home pay (after tax), plus side income.</li>"
    "<li><b>Fixed bills:</b> rent or mortgage, utilities, insurance, phone, subscriptions, minimum debt payments.</li>"
    "<li><b>Variable spending:</b> groceries, transport, eating out, personal care, fun.</li>"
    "<li><b>Savings and debt goals:</b> emergency fund, sinking funds, extra debt payments.</li>"
    "<li><b>Track and compare:</b> log spending weekly and check budget vs actual at month end.</li></ol>"
    "<p>Worked example with the 50/30/20 rule on a $4,000 monthly take-home pay:</p>"
    + tabla(["Bucket", "Share", "Per month", "Per year (2027)"],
            [["Needs", "50%", "$2,000", "$24,000"], ["Wants", "30%", "$1,200", "$14,400"], ["Savings and debt", "20%", "$800", "$9,600"], ["<b>Total</b>", "100%", "<b>$4,000</b>", "<b>$48,000</b>"]])
    + "<p>If needs take more than 50%, trim wants first and keep at least a small automatic transfer to savings.</p>",
    [("What should a 2027 budget spreadsheet include?", "Monthly income, fixed bills, variable spending categories, savings and debt goals, and a budget-vs-actual summary for each month of 2027."),
     ("Is there a free 2027 budget spreadsheet?", "Yes: the free 2027 budget template on this site downloads as an .xlsx that opens in Excel and Google Sheets, no sign-up.")])

C["guias/como-calcular-aguinaldo-2027"] = (
    "Aguinaldo 2027: tabla con ejemplos por sueldo",
    "<p>Cuota del aguinaldo = mejor sueldo bruto del semestre ÷ 2. Neto aproximado = bruto − 17 % de aportes (11 % jubilación, 3 % PAMI, 3 % obra social), sin Ganancias.</p>"
    + tabla(["Mejor sueldo bruto", "Aguinaldo bruto (1 cuota)", "Neto aprox.", "Proporcional 90 días (1.er sem.)"],
            [[f"${n_es(s)}", f"${n_es(s / 2)}", f"${n_es(s / 2 * .83)}", f"${n_es(s / 2 * 90 / 181)}"] for s in [800000, 1000000, 1500000, 2000000, 3000000]])
    + "<p>El proporcional usa 181 días para el primer semestre de 2027 (enero a junio). Para el segundo semestre se divide por 184.</p>",
    [("¿Cuánto es el aguinaldo 2027 con un sueldo de $1.000.000?", "Si fue tu mejor sueldo bruto del semestre, la cuota es $500.000 brutos, unos $415.000 netos después del 17 % de aportes."),
     ("¿Cuándo se paga el aguinaldo 2027?", "La primera cuota vence el 30 de junio de 2027 y la segunda el 18 de diciembre de 2027.")])

C["plantilla-metas-2027"] = (
    "Ejemplos de metas 2027 por área (con número y fecha)",
    "<p>Una meta sirve cuando tiene número, fecha y un primer paso semanal. Ejemplos listos para copiar en la plantilla:</p>"
    + tabla(["Área", "Meta 2027", "Por mes", "Primer paso esta semana"],
            [["Ahorro", "Juntar 3.600 para el fondo de emergencia", "300", "Transferencia automática el día de cobro"],
             ["Deudas", "Cancelar la tarjeta antes del 31/12/2027", "1/12 del saldo + intereses", "Listar deudas por tasa"],
             ["Salud", "150 minutos de actividad por semana", "≈ 650 minutos", "3 caminatas de 50 minutos agendadas"],
             ["Lectura", "12 libros en el año", "1 libro", "20 páginas por día"],
             ["Trabajo", "Terminar un curso y pedir una revisión de sueldo", "1 módulo", "Elegir el curso"],
             ["Negocio", "6.000 de ingresos extra", "500", "Publicar la primera oferta"]])
    + "<p>Elegí 3 metas como máximo para 2027 y revisalas una vez por mes: es la parte que más se abandona.</p>",
    [("¿Cómo escribir metas 2027 que se cumplan?", "Con el formato SMART: específica, medible, alcanzable, relevante y con fecha. Ejemplo: «ahorrar 3.600 antes del 31/12/2027 apartando 300 por mes»."),
     ("¿Cuántas metas poner para 2027?", "Entre 1 y 3 metas grandes. Con más, el tiempo y la atención se reparten y es más fácil abandonarlas en febrero.")])

C["presupuesto-por-situacion/ahorro-para-viaje"] = (
    "Presupuesto de vacaciones: cuánto cuesta por día y por persona",
    "<p>Para armar el presupuesto de vacaciones, separá lo que se paga una vez (pasajes, seguro) de lo que se paga por día. Con el ejemplo de arriba (7 noches, una persona):</p>"
    + tabla(["Concepto", "Total", "Por día (7 días)"],
            [["Pasajes + seguro (una vez)", "950", "136"], ["Alojamiento", "420", "60"], ["Comida", "245", "35"], ["Transporte local + actividades", "230", "33"],
             ["Imprevistos 10 %", "184", "26"], ["<b>Total</b>", "<b>2.029</b>", "<b>290</b>"]])
    + "<p>Para dos personas, los pasajes, la comida y las actividades se duplican, pero el alojamiento muchas veces no: una habitación doble baja el costo por persona.</p>",
    [("¿Cómo armar un presupuesto de vacaciones?", "Sumá pasajes, alojamiento por noche, comida por día, transporte local, actividades, seguro y un 10 % de imprevistos. Después dividí el total por los meses que faltan para saber cuánto ahorrar por mes."),
     ("¿Cuánto cuesta por día un viaje?", "En el ejemplo, unos 290 por día y por persona incluyendo pasajes; sin pasajes ni seguro, unos 154 por día.")])

C["en/guides/how-to-price-etsy-products"] = (
    "How to cost a product for Etsy: a quick costing sheet",
    "<p>Costing comes before pricing: list every cost of one unit, then run the formula above. A costing sheet for three typical handmade items (US shop, 30% target margin, $5.10 label, free shipping):</p>"
    + tabla(["Item", "Materials + packaging", "Labor", "Unit cost", "Price for 30% margin"],
            [[n, f"${m:.2f}", f"${l:.2f}", f"${m + l:.2f}", f"${(m + l + 5.10 + 0.45) / (1 - 0.095 - 0.30):.2f}"]
             for n, m, l in [("Candle", 6.50, 5.00), ("Earrings", 3.20, 6.67), ("Printed tote bag", 7.80, 3.33)]])
    + "<p>Price = (unit cost + label + $0.45 flat fees) ÷ (1 − 9.5% − 30%). Round to a price ending your buyers expect, then check the result in the Etsy fee calculator.</p>",
    [("How do I cost a product for Etsy?", "Add materials, packaging and your labor per unit (time per item × hourly rate). Add the shipping label if you offer free shipping, then add Etsy's $0.45 flat fees and divide by 1 minus 9.5% fees minus your margin."),
     ("What margin should an Etsy product have?", "Many sellers aim for 25-40% after all costs and fees, and leave extra room if Offsite Ads (12-15%) may apply to their shop.")])

C["herramientas/calculadora-gastos-en-pareja"] = (
    "Cómo calcular los gastos mensuales del hogar",
    "<p>Antes de dividir, hay que saber cuánto suman. Listá los gastos fijos y un promedio de los variables de los últimos 3 meses. Ejemplo de un hogar de dos personas:</p>"
    + tabla(["Gasto mensual", "Monto", "Tipo"],
            [["Alquiler y expensas", "600.000", "Fijo"], ["Luz, gas, agua e internet", "120.000", "Fijo"], ["Supermercado", "400.000", "Variable (promedio)"],
             ["Transporte", "100.000", "Variable"], ["Salidas", "80.000", "Variable"], ["<b>Total</b>", "<b>1.300.000</b>", ""]])
    + "<p>Con ingresos de 1.800.000 y 1.200.000 (60 % y 40 % del total), el reparto proporcional queda en <b>780.000 y 520.000</b>; con 50/50, 650.000 cada uno. "
      "Cargá estos montos en la calculadora de arriba para ver tu caso.</p>",
    [("¿Cómo calcular los gastos mensuales?", "Sumá los gastos fijos del mes y el promedio de los variables de los últimos 3 meses (supermercado, transporte, salidas). Ese total es lo que después se divide."),
     ("¿Cómo se calcula el reparto proporcional?", "Cada uno paga el porcentaje que representa su ingreso sobre el total del hogar. Con 60 % y 40 %, de 1.300.000 de gastos corresponden 780.000 y 520.000.")])

C["en/goal-tracker-2027"] = (
    "Goal tracker examples for 2027",
    "<p>Each goal in the tracker gets a yearly target, a monthly milestone and one weekly habit that feeds it:</p>"
    + tabla(["Goal", "2027 target", "Monthly milestone", "Weekly habit"],
            [["Emergency fund", "$3,600", "$300", "Auto-transfer every payday"], ["Pay off credit card", "$2,400", "$200 + interest", "No-spend weekday"],
             ["Read more", "24 books", "2 books", "30 minutes, 5 days a week"], ["Get fit", "150 min activity / week", "≈ 650 minutes", "3 workouts scheduled"],
             ["Side business", "$6,000 extra income", "$500", "Publish one new listing"]])
    + "<p>Progress bars fill as you log the monthly numbers, so you see in March whether the year is on track.</p>",
    [("What is a goal tracker?", "A sheet where each goal has a target, a deadline and regular check-ins; it shows progress as a percentage so you can adjust early."),
     ("How do I track goals for 2027?", "Write 1-3 goals with numbers and dates, split them into monthly milestones, attach one weekly habit to each and review once a month.")])

C["plantilla-presupuesto-personal"] = (
    "Plantilla para presupuesto personal: ejemplo completo de un mes",
    "<p>Así queda un mes cargado en una plantilla de presupuesto personal con ingreso neto de 1.200.000, usando 50/30/20 como guía:</p>"
    + tabla(["Categoría", "Presupuesto", "Gastado", "Diferencia"],
            [["Vivienda y servicios", "480.000", "470.000", "+10.000"], ["Supermercado", "180.000", "195.000", "−15.000"], ["Transporte", "60.000", "58.000", "+2.000"],
             ["Gustos y salidas", "240.000", "250.000", "−10.000"], ["Ahorro y deudas", "240.000", "240.000", "0"], ["<b>Total</b>", "<b>1.200.000</b>", "<b>1.213.000</b>", "<b>−13.000</b>"]])
    + "<p>La columna diferencia muestra dónde se fue el mes: acá supermercado y salidas se pasaron 25.000 y se compensaron en parte. El mes siguiente se ajusta el presupuesto de esas dos categorías.</p>",
    [("¿Qué debe tener una plantilla de presupuesto personal?", "Ingresos, categorías de gasto con monto presupuestado, lo gastado real, la diferencia y un resumen anual. Si tenés cuotas, una pestaña de pagos a plazos."),
     ("¿Hay una plantilla de presupuesto personal gratis?", "Sí: el Presupuesto 2027 en Excel se descarga gratis desde este sitio y funciona en Excel y Google Sheets.")])

C["en/tools/split-expenses-couple-calculator"] = (
    "How to split bills with a spouse: worked example",
    "<p>Proportional split: each partner pays the same percentage of their income. Example with $1,600 of shared monthly bills:</p>"
    + tabla(["", "Partner A", "Partner B", "Total"],
            [["Take-home pay", "$4,500", "$3,000", "$7,500"], ["Share of income", "60%", "40%", "100%"], ["Pays (proportional)", "<b>$960</b>", "<b>$640</b>", "$1,600"],
             ["Pays (50/50)", "$800", "$800", "$1,600"], ["Left after bills (proportional)", "$3,540", "$2,360", ""]])
    + "<p>With proportional, both keep 78.7% of their pay; with 50/50, Partner B keeps only 73.3% while A keeps 82.2%.</p>",
    [("How do I split bills with my spouse fairly?", "Add up shared bills, work out each partner's share of combined take-home pay and pay that percentage. With $4,500 and $3,000, that is 60/40."),
     ("Should married couples split bills 50/50?", "50/50 works when incomes are similar. When one earns much more, a proportional split leaves both with the same share of their paycheck.")])

C["planner-2027"] = (
    "Planner anual 2027: impreso o digital",
    "<p>El mismo planner 2027 se usa de dos formas. Qué conviene según cómo te organizás:</p>"
    + tabla(["", "Planner 2027 para imprimir", "Digital planner 2027 (tablet)"],
            [["Formato", "PDF A4 o Carta", "PDF con enlaces para GoodNotes, Notability o Xodo"], ["Vista anual", "Sí, 2027 en una página", "Sí, con saltos a cada mes"],
             ["Mensual y semanal", "Imprimís solo las hojas que usás", "Tocás el día y vas a la semana"], ["Feriados", "Marcados según tu país", "Marcados según tu país"],
             ["Ideal para", "Escritorio, heladera, carpeta", "Llevar todo el año en la tablet"]])
    + "<p>Con la compra recibís las dos versiones, así que podés usar la anual impresa en la pared y la semanal en la tablet.</p>",
    [("¿Qué es un planner anual 2027?", "Una agenda que muestra todo 2027 en vistas anual, mensual y semanal para planificar fechas, metas y pendientes del año."),
     ("¿Sirve como digital planner 2027?", "Sí: incluye una versión PDF con hipervínculos para usar en tablet con apps como GoodNotes o Notability.")])

C["en/budget-by-situation/envelope-method"] = (
    "Envelope method calculator: how the math works",
    "<p>The calculator above does three steps: <b>envelope = income × category %</b>, <b>weekly refill = monthly envelope ÷ 4.33</b>, and <b>unassigned = income − all envelopes</b>. "
    "Same 2,200 income, three ways to set the groceries envelope:</p>"
    + tabla(["Groceries %", "Per month", "Per week", "Left for other envelopes"],
            [[f"{p}%", n_en(2200 * p / 100), n_en(2200 * p / 100 / 4.33), n_en(2200 - 2200 * p / 100)] for p in (15, 22, 30)])
    + "<p>Start with last month's real spending per category, convert it to a percentage of income and adjust until the total is exactly 100%.</p>",
    [("What is an envelope method calculator?", "A tool that splits your monthly income into envelopes by percentage and tells you how much to put in each one per month and per week."),
     ("How do you calculate envelope budgeting?", "Multiply take-home income by each category's percentage; divide by 4.33 for the weekly amount. The percentages must add up to 100%.")])

C["calendario-2027-feriados-argentina-pdf"] = (
    "Feriados 2027 en Argentina por mes",
    "<p>Resumen rápido de los feriados nacionales 2027 según la Ley 27.399 (la lista completa con día de la semana está arriba):</p>"
    + tabla(["Mes", "Feriados 2027", "Cantidad"],
            [["Enero", "1 (Año Nuevo)", "1"], ["Febrero", "8 y 9 (Carnaval)", "2"], ["Marzo", "24 (Memoria), 25 Jueves Santo no laborable, 26 Viernes Santo", "2 + 1 no laborable"],
             ["Abril", "2 (Malvinas)", "1"], ["Mayo", "1 (Trabajador), 25 (Revolución de Mayo)", "2"], ["Junio", "20 (Belgrano), 21 (Güemes, trasladado)", "2"],
             ["Julio", "9 (Independencia)", "1"], ["Agosto", "16 (San Martín, trasladado)", "1"], ["Octubre", "11 (Diversidad Cultural, trasladado)", "1"],
             ["Noviembre", "20 (Soberanía Nacional, traslado a confirmar)", "1"], ["Diciembre", "8 (Inmaculada Concepción), 25 (Navidad)", "2"]])
    + "<p>Septiembre es el único mes sin feriados nacionales en 2027. Los días no laborables con fines turísticos se agregan cuando se publique el decreto.</p>",
    [("¿Hay calendario 2027 con feriados de Argentina en Excel?", "El calendario de esta página es PDF para imprimir. Para planificar en Excel, la plantilla Presupuesto 2027 gratis trae los meses de 2027; los feriados están en la tabla de esta página."),
     ("¿Cuántos feriados hay en 2027 en Argentina?", "17 fechas marcadas en el calendario: 16 feriados nacionales más el Jueves Santo no laborable, sin contar los días turísticos que fije el decreto.")])

C["metas-y-habitos-2027"] = (
    "Metas 2027: ejemplos para empezar el año",
    "<p>Las metas 2027 más buscadas se pueden escribir con número y fecha. Elegí una por área y abrí su página para ver el plan por trimestre:</p>"
    + tabla(["Meta 2027", "Número", "Por semana"],
            [['<a href="/metas-y-habitos-2027/ahorro/">Ahorrar para un fondo</a>', "3.600 en el año", "≈ 69"],
             ['<a href="/metas-y-habitos-2027/ejercicio/">Hacer ejercicio</a>', "7.800 minutos (OMS: 150/semana)", "150 minutos"],
             ['<a href="/metas-y-habitos-2027/lectura/">Leer más</a>', "12 libros", "≈ 0,23 libros (unas 20 páginas por día)"],
             ['<a href="/metas-y-habitos-2027/negocio-propio/">Ingresos de un negocio propio</a>', "6.000 extra", "≈ 115"]])
    + "<p>Para anotarlas y medir el avance mes a mes, usá la <a href=\"/plantilla-metas-2027/\">plantilla de metas 2027</a> o los <a href=\"/propositos-ano-nuevo-2027-plantilla/\">propósitos de año nuevo 2027</a> para imprimir.</p>",
    [("¿Qué metas poner para 2027?", "Una o dos por área importante (dinero, salud, aprendizaje, trabajo), cada una con un número y una fecha: por ejemplo, ahorrar 3.600 en el año o leer 12 libros."),
     ("¿Cómo cumplir las metas del 2027?", "Dividí cada meta en montos por mes y por semana, asociala a un hábito concreto y revisá el avance una vez por mes.")])

# ---------- enlaces contextuales entrantes: destino -> [(origen, frase html)] ----------
L = {
    "herramientas/calculadora-de-ahorro": [
        ("reto-ahorro-52-semanas-2027", 'Si preferís un monto fijo por semana, la <a href="/herramientas/calculadora-de-ahorro/">calculadora de ahorro</a> te muestra cuánto juntás en 6 meses y en un año.'),
        ("plantilla-de-ahorro-mensual-excel", '¿No sabés cuánto apartar? Calculalo primero con la <a href="/herramientas/calculadora-de-ahorro/">calculadora de ahorro mensual</a> y después cargalo en la plantilla.'),
        ("cuanto-debe-ser-el-fondo-de-emergencia", 'Cuando tengas el monto del fondo, la <a href="/herramientas/calculadora-de-ahorro/">calculadora de ahorro</a> lo convierte en una cuota por mes o por semana.')],
    "en/budget-spreadsheet-2027": [
        ("en/2027-budget-template", 'Want the step-by-step setup and a 50/30/20 example? See the <a href="/en/budget-spreadsheet-2027/">2027 budget spreadsheet</a> guide.'),
        ("en/paycheck-budget-template", 'For a full-year view beyond each paycheck, use the <a href="/en/budget-spreadsheet-2027/">2027 budget spreadsheet</a>.'),
        ("en/money-reset-2027", 'Once the reset is done, track every month in a <a href="/en/budget-spreadsheet-2027/">2027 budget spreadsheet</a>.')],
    "guias/como-calcular-aguinaldo-2027": [
        ("presupuesto-enero-2027-cuesta-de-enero", 'Si cobraste el medio aguinaldo de diciembre, mirá <a href="/guias/como-calcular-aguinaldo-2027/">cómo se calcula el aguinaldo 2027</a> para planificar la próxima cuota de junio.'),
        ("plantilla-presupuesto-personal", 'Para cargar el ingreso extra de junio y diciembre, calculá antes <a href="/guias/como-calcular-aguinaldo-2027/">cuánto es tu aguinaldo 2027</a>.'),
        ("cuanto-debe-ser-el-fondo-de-emergencia", 'Una forma rápida de armar el fondo es destinarle parte del <a href="/guias/como-calcular-aguinaldo-2027/">aguinaldo 2027</a>.')],
    "plantilla-metas-2027": [
        ("propositos-ano-nuevo-2027-plantilla", 'Para pasar los propósitos a números y seguir el avance mes a mes, usá la <a href="/plantilla-metas-2027/">plantilla de metas 2027</a>.'),
        ("rueda-de-la-vida-plantilla-2027", 'Con las áreas más bajas de la rueda, definí 1 a 3 objetivos en la <a href="/plantilla-metas-2027/">plantilla de metas 2027</a>.'),
        ("metas-y-habitos-2027/ahorro", 'Para anotar esta meta junto a las demás del año, usá la <a href="/plantilla-metas-2027/">plantilla de metas 2027</a> con ejemplos por área.')],
    "presupuesto-por-situacion/ahorro-para-viaje": [
        ("herramientas/calculadora-de-ahorro", 'Si la meta es un viaje, primero armá el <a href="/presupuesto-por-situacion/ahorro-para-viaje/">presupuesto de vacaciones</a> por día y por persona.'),
        ("plantilla-de-ahorro-mensual-excel", 'Ejemplo de meta concreta: el <a href="/presupuesto-por-situacion/ahorro-para-viaje/">ahorro para un viaje</a>, con tabla de cuánto apartar según los meses que faltan.')],
    "en/guides/how-to-price-etsy-products": [
        ("en/etsy-pricing-calculator-for-handmade", 'For the full costing sheet and formula behind it, read <a href="/en/guides/how-to-price-etsy-products/">how to price Etsy products</a>.'),
        ("en/etsy-fees-2027", 'Knowing the fees is half the job: see <a href="/en/guides/how-to-price-etsy-products/">how to price Etsy products</a> with a worked costing example.'),
        ("en/etsy-profit-calculator-spreadsheet", 'New to pricing? Start with <a href="/en/guides/how-to-price-etsy-products/">how to cost and price a product for Etsy</a>.')],
    "herramientas/calculadora-gastos-en-pareja": [
        ("gastos-proporcionales-en-pareja", 'Para hacer la cuenta con tus números, usá la <a href="/herramientas/calculadora-gastos-en-pareja/">calculadora de gastos en pareja</a>.'),
        ("como-dividir-gastos-en-pareja", 'Si primero necesitás calcular los gastos mensuales del hogar, la <a href="/herramientas/calculadora-gastos-en-pareja/">calculadora de gastos en pareja</a> trae un ejemplo completo.'),
        ("presupuesto-familiar-mensual-ejemplo", 'Si el hogar son dos personas con ingresos distintos, repartí este total con la <a href="/herramientas/calculadora-gastos-en-pareja/">calculadora de gastos en pareja</a>.')],
    "en/goal-tracker-2027": [
        ("en/smart-goals-template-2027", 'To track these SMART goals with monthly progress bars, use the <a href="/en/goal-tracker-2027/">2027 goal tracker</a>.'),
        ("en/new-years-resolutions-2027-template", 'Turn resolutions into numbers you can check every month with the <a href="/en/goal-tracker-2027/">2027 goal tracker</a>.'),
        ("en/2027-goals-and-habits", 'See filled-in examples for savings, debt, reading and fitness in the <a href="/en/goal-tracker-2027/">2027 goal tracker</a>.')],
    "plantilla-presupuesto-personal": [
        ("presupuesto-2027-excel", 'Para ver un mes completo cargado (presupuesto, gastado y diferencia), mirá la <a href="/plantilla-presupuesto-personal/">plantilla para presupuesto personal</a>.'),
        ("planilla-gastos-mensuales-excel" if os.path.exists("planilla-gastos-mensuales-excel") else "plantilla-gastos-mensuales-excel-gratis", 'Cuando ya registres tus gastos, el paso siguiente es una <a href="/plantilla-presupuesto-personal/">plantilla de presupuesto personal</a> para comparar contra lo planeado.'),
        ("presupuesto-familiar-mensual-ejemplo", 'Si vivís solo o querés tu propio presupuesto, usá la <a href="/plantilla-presupuesto-personal/">plantilla de presupuesto personal</a>.')],
    "en/tools/split-expenses-couple-calculator": [
        ("en/how-to-split-bills-based-on-income", 'Run your own numbers in the <a href="/en/tools/split-expenses-couple-calculator/">split expenses couple calculator</a>.'),
        ("en/fair-way-to-split-household-bills", 'To split bills with your spouse in seconds, try the <a href="/en/tools/split-expenses-couple-calculator/">couple expenses calculator</a>.'),
        ("en/how-to-split-finances-as-a-couple", 'For the math on any bill, use the <a href="/en/tools/split-expenses-couple-calculator/">split bills calculator for couples</a> with a worked example.')],
    "planner-2027": [
        ("planner-2027-para-imprimir-gratis", 'La versión completa es un <a href="/planner-2027/">planner anual 2027</a> para imprimir y digital, con vistas mensual y semanal.'),
        ("agenda-2027-semanal-para-imprimir", 'Si querés año, meses y semanas en un mismo archivo, mirá el <a href="/planner-2027/">planner 2027</a> (también como digital planner para tablet).'),
        ("planner-enero-2027-para-imprimir", 'Para seguir después de enero, el <a href="/planner-2027/">planner anual 2027</a> trae los 12 meses y 52 semanas.')],
    "en/budget-by-situation/envelope-method": [
        ("en/100-envelope-challenge-printable", 'For a monthly budget with envelopes (not a challenge), use the <a href="/en/budget-by-situation/envelope-method/">envelope method calculator</a>.'),
        ("en/sinking-funds-tracker", 'Sinking funds and envelopes work together: set the monthly envelopes with the <a href="/en/budget-by-situation/envelope-method/">envelope budgeting calculator</a>.'),
        ("en/budget-spreadsheet-2027", 'Prefer cash for variable spending? Size each envelope with the <a href="/en/budget-by-situation/envelope-method/">envelope method calculator</a>.')],
    "calendario-2027-feriados-argentina-pdf": [
        ("calendario-2027-para-imprimir-pdf", 'Si estás en Argentina, descargá el <a href="/calendario-2027-feriados-argentina-pdf/">calendario 2027 con feriados de Argentina</a>, con la lista por mes.'),
        ("agenda-2027-semanal-para-imprimir", 'Para ver todos los <a href="/calendario-2027-feriados-argentina-pdf/">feriados 2027 de Argentina</a> y los fines de semana largos, mirá el calendario en PDF.'),
        ("calendario-2027-con-semanas-numeradas", 'Con los feriados nacionales marcados: <a href="/calendario-2027-feriados-argentina-pdf/">calendario 2027 Argentina con feriados</a> para imprimir.')],
    "metas-y-habitos-2027": [
        ("plantilla-metas-2027", '¿Buscás ideas? Mirá las <a href="/metas-y-habitos-2027/">metas 2027 por tipo</a>: ahorro, ejercicio, lectura y negocio, con plan por trimestre.'),
        ("propositos-ano-nuevo-2027-plantilla", 'Para convertir cada propósito en números, mirá las <a href="/metas-y-habitos-2027/">metas 2027 con ejemplos</a>.'),
        ("habit-tracker-2027-para-imprimir", 'Los hábitos sostienen metas: mirá <a href="/metas-y-habitos-2027/">metas y hábitos 2027</a> para elegir cuáles seguir.')],
}

# ---------- enlaces a Acerca de / About desde home y hubs ----------
ACERCA_ES = '<p class="t97-about" style="max-width:760px;margin:18px auto;padding:0 16px;font-size:.95rem">tukit es un sitio independiente hecho en Argentina: <a href="/acerca/">quiénes somos, qué es gratis y cómo funciona la garantía de 7 días</a>.</p>'
ACERCA_EN = '<p class="t97-about" style="max-width:760px;margin:18px auto;padding:0 16px;font-size:.95rem">tukit is an independent site made in Argentina: <a href="/en/about/">who we are, what\'s free and how the 7-day guarantee works</a>.</p>'
HUBS = {"": ACERCA_ES, "herramientas": ACERCA_ES, "guias": ACERCA_ES, "plantillas-2027-gratis": ACERCA_ES, "presupuesto-por-situacion": ACERCA_ES,
        "metas-y-habitos-2027": ACERCA_ES, "planner-2027-por-uso": ACERCA_ES,
        "en": ACERCA_EN, "en/tools": ACERCA_EN, "en/guides": ACERCA_EN, "en/free-2027-printables": ACERCA_EN, "en/budget-by-situation": ACERCA_EN,
        "en/2027-goals-and-habits": ACERCA_EN, "en/2027-planner-by-use": ACERCA_EN}

CSS = "<style>.t97 table.t97-t{border-collapse:collapse;width:100%;margin:10px 0 14px;font-size:.95rem}.t97 .t97-t th,.t97 .t97-t td{border:1px solid #e5e7eb;padding:6px 8px;text-align:left}.t97 .t97-t th{background:#f3f4f6}</style>"


def _faq_jsonld(s, faqs):
    items = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, flags=re.S):
        try:
            d = json.loads(m.group(1))
        except ValueError:
            continue
        if isinstance(d, dict) and d.get("@type") == "FAQPage":
            nombres = {x.get("name") for x in d["mainEntity"]}
            d["mainEntity"] += [x for x in items if x["name"] not in nombres]
            return s[:m.start(1)] + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + s[m.end(1):]
    tag = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": items}, ensure_ascii=False, separators=(",", ":")) + "</script>"
    return s.replace("</head>", tag + "</head>", 1)


def seccion(pag, lang):
    h2, body, faqs = C[pag]
    qs = "".join(f'<details class="rv"><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in faqs)
    tq = "Preguntas sobre este tema" if lang == "es" else "Questions on this topic"
    return (f'<section class="t97"><div class="wrap" style="max-width:760px;margin:28px auto">{CSS}<h2>{html.escape(h2)}</h2>{body}'
            f'<h3>{tq}</h3><div class="faq">{qs}</div></div></section>')


def _leer(root, pag):
    f = os.path.join(root, pag, "index.html")
    return f, (open(f, encoding="utf-8").read() if os.path.exists(f) else None)


def aplicar(root):
    n = e = a = dup = 0
    for pag in C:
        f, s = _leer(root, pag)
        if s is None:
            print("T97 AVISO: falta", pag)
            continue
        lang = "en" if pag.startswith("en/") else "es"
        if 'class="t97"' not in s:
            i = s.find('<section class="t90-bot"')
            if i < 0:
                i = s.rindex("</main>")
            s = s[:i] + seccion(pag, lang) + s[i:]
            s = _faq_jsonld(s, C[pag][2])
        open(f, "w", encoding="utf-8").write(s)
        n += 1
    for dest, origenes in L.items():
        for org, frase in origenes:
            f, s = _leer(root, org)
            if s is None or "</main>" not in s:
                print("T97 AVISO: origen inexistente o redirección", org)
                continue
            href = f'href="/{dest}/"'
            if f'data-t97="{dest}"' in s:
                continue
            main = s[s.find("<main"):s.rfind("</main>")]
            if href in main:
                dup += 1
                continue
            p = f'<p class="t97-ctx" data-t97="{dest}">{frase}</p>'
            m0 = s.find("<main")
            j = s.find("<h2", m0)
            if j < 0:
                j = s.rindex("</main>")
            s = s[:j] + p + s[j:]
            open(f, "w", encoding="utf-8").write(s)
            e += 1
    for hub, p in HUBS.items():
        f, s = _leer(root, hub)
        if s is None:
            print("T97 AVISO: hub inexistente", hub)
            continue
        if "t97-about" not in s:
            i = s.rindex("</main>")
            s = s[:i] + p + s[i:]
            open(f, "w", encoding="utf-8").write(s)
            a += 1
    print(f"T97: {n} páginas ampliadas, {e} enlaces contextuales nuevos ({dup} ya existían), {a} enlaces a Acerca/About")
