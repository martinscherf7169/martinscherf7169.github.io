"""T79 (18/12/2026): tanda SEO 4, long tail ES neutro + EN que no existían en el sitio (revisado contra sitemap y seo-sprint.md).
Reusa el motor de t78.construir (schema Article + FAQ + breadcrumb + DigitalDocument/WebApplication, línea de compra t77,
bloque en los hubs gratis con data-t79). Descargas en /descargas/ generadas por _gen/t79_archivos.py.
Calculadora propia: interés compuesto con aporte mensual (ES/EN)."""
import t78

XLSX = t78.XLSX
Q = t78.Q

CALC = {"es": """<div class="tool" id="calc-fe"><form autocomplete="off" oninput="ciCalc(this)" style="display:grid;gap:10px">
<label>Capital inicial<input name="c" type="number" min="0" step="any" value="500000"></label>
<label>Aporte mensual<input name="a" type="number" min="0" step="any" value="100000"></label>
<label>Rendimiento anual estimado (%)<input name="r" type="number" min="0" step="any" value="8"></label>
<label>Años<input name="n" type="number" min="1" max="60" step="1" value="10"></label></form>
<div class="out" aria-live="polite"><div>Valor final estimado</div><div class="res" data-o="t"></div><div class="row"><span>Total que aportaste</span><b data-o="p"></b></div><div class="row"><span>Ganado por interés compuesto</span><b data-o="i"></b></div></div></div>""",
        "en": """<div class="tool" id="calc-fe"><form autocomplete="off" oninput="ciCalc(this)" style="display:grid;gap:10px">
<label>Starting amount<input name="c" type="number" min="0" step="any" value="5000"></label>
<label>Monthly contribution<input name="a" type="number" min="0" step="any" value="300"></label>
<label>Estimated annual return (%)<input name="r" type="number" min="0" step="any" value="7"></label>
<label>Years<input name="n" type="number" min="1" max="60" step="1" value="20"></label></form>
<div class="out" aria-live="polite"><div>Estimated future value</div><div class="res" data-o="t"></div><div class="row"><span>Total you put in</span><b data-o="p"></b></div><div class="row"><span>Earned from compound interest</span><b data-o="i"></b></div></div></div>"""}
CALC_JS = """<script>function ciCalc(f){var es=document.documentElement.lang=='es',c=+f.c.value||0,a=+f.a.value||0,r=(+f.r.value||0)/1200,m=Math.round((+f.n.value||0)*12),
t=r>0?c*Math.pow(1+r,m)+a*(Math.pow(1+r,m)-1)/r:c+a*m,p=c+a*m,o=function(k){return f.parentNode.querySelector('[data-o='+k+']')},
n=function(v){return '$'+Math.round(v).toLocaleString(es?'es':'en-US')};o('t').textContent=n(t);o('p').textContent=n(p);o('i').textContent=n(t-p);
if(window.goatcounter&&!f._c){f._c=1;goatcounter.count({path:'calc-interes-compuesto',event:true})}}
document.addEventListener('DOMContentLoaded',function(){var f=document.querySelector('#calc-fe form');if(f){f._c=1;ciCalc(f);f._c=0}})</script>"""

P = [
    dict(lang="es", slug="plantilla-registro-gastos-diarios-excel", prod="plantilla-presupuesto-personal-2027", kw="registro de gastos diarios excel / plantilla gastos diarios",
         title="Plantilla de registro de gastos diarios en Excel (gratis, 2027)",
         desc="Planilla gratis para anotar tus gastos diarios: fecha, categoría y monto, con resumen automático por categoría y por mes. Excel y Google Sheets.",
         h1="Registro de gastos diarios: plantilla Excel gratis",
         lead="Anota cada gasto en una fila (fecha, categoría, monto) y la planilla suma sola cuánto gastaste por categoría y por mes. Sin macros, funciona en Excel, Google Sheets y LibreOffice.",
         archivo=("registro-gastos-diarios-2027.xlsx", "Registro de gastos diarios 2027 (Excel)", XLSX),
         cuerpo="""<h2>Por qué anotar los gastos de todos los días</h2><p>El presupuesto mensual dice cuánto <em>pensabas</em> gastar; el registro diario dice cuánto gastaste de verdad. Casi siempre la diferencia está en compras chicas y frecuentes (café, delivery, apps, kiosco) que no aparecen en ningún resumen de tarjeta como un rubro.</p>
<h2>Cómo usar la plantilla</h2><ol><li><b>Hoja Registro:</b> una fila por gasto. Elige la categoría de la lista (supermercado, transporte, comida fuera, servicios, salud, ocio, compras, otros) y escribe el monto.</li>
<li><b>Hoja Resumen:</b> se completa sola con SUMIFS: total por categoría y por mes, sin tocar nada.</li>
<li><b>Revisión semanal:</b> los domingos mira el resumen 5 minutos y decide un solo ajuste para la semana siguiente.</li></ol>
<h2>Tres reglas para no abandonarlo</h2><ul><li>Anota en el momento o, como máximo, a la noche: después de 2 días se olvida la mitad.</li><li>No crees más de 10 categorías: si una categoría tiene menos del 2 % del gasto, júntala con “otros”.</li><li>Redondea: $4.750 se anota 4.800. La precisión no importa, la constancia sí.</li></ul>
<h2>Del registro al presupuesto</h2><p>Después de un mes de registro ya tienes tu gasto real por categoría: úsalo como punto de partida del presupuesto del mes siguiente. Si quieres verlo con más detalle, combina esta planilla con la <a href="/plantilla-gastos-mensuales-excel-gratis/">plantilla de gastos mensuales</a> o la <a href="/herramientas/calculadora-regla-50-30-20/">calculadora 50/30/20</a>.</p>""",
         faq=[Q("¿Cuál es la mejor forma de registrar gastos diarios?", "La que vas a sostener: una planilla simple con fecha, categoría y monto, completada el mismo día. Lo importante es revisar el resumen una vez por semana."),
              Q("¿Sirve en Google Sheets?", "Sí. Súbela a Google Drive y ábrela con Google Sheets: las fórmulas SUMIFS funcionan igual y puedes anotar desde el celular."),
              Q("¿Tengo que anotar también los gastos con tarjeta?", "Sí, el día de la compra y no cuando llega el resumen. Así ves el gasto real del mes y no te sorprende el cierre."),
              Q("¿Cuántas categorías conviene usar?", "Entre 6 y 10. Con más se vuelve tedioso y con menos no sabes en qué se va la plata.")]),
    dict(lang="es", slug="gastos-hormiga-plantilla", prod="plantilla-presupuesto-personal-2027", kw="gastos hormiga ejemplos / cómo calcular / plantilla",
         title="Gastos hormiga: ejemplos, cuánto suman al año y plantilla gratis",
         desc="Qué son los gastos hormiga, 12 ejemplos comunes, cuánto suman en un año y una plantilla Excel gratis que calcula tu costo anual y lo que podrías ahorrar.",
         h1="Gastos hormiga: cuánto te cuestan al año (con plantilla gratis)",
         lead="Un café diario parece poco hasta que lo multiplicas por 365. La plantilla convierte cada gasto hormiga en su costo mensual y anual, y te muestra cuánto ahorrarías si lo reduces a la mitad.",
         archivo=("gastos-hormiga-calculadora.xlsx", "Calculadora de gastos hormiga (Excel)", XLSX),
         cuerpo="""<h2>Qué son los gastos hormiga</h2><p>Son gastos chicos, frecuentes y casi automáticos: no los decides, los repites. Por separado no pesan, pero juntos suelen llevarse entre el 5 % y el 15 % del ingreso.</p>
<h2>12 ejemplos comunes</h2><table><thead><tr><th>Gasto</th><th>Frecuencia típica</th></tr></thead><tbody>
<tr><td>Café o desayuno fuera</td><td>5 veces por semana</td></tr><tr><td>Delivery de comida</td><td>2 veces por semana</td></tr><tr><td>Snacks y bebidas del kiosco</td><td>4 veces por semana</td></tr>
<tr><td>Apps y suscripciones que no usas</td><td>mensual</td></tr><tr><td>Taxi o app de viajes por apuro</td><td>2 veces por semana</td></tr><tr><td>Comisiones bancarias y de cajero</td><td>mensual</td></tr>
<tr><td>Compras impulsivas online</td><td>2 veces por mes</td></tr><tr><td>Cigarrillos</td><td>diario</td></tr><tr><td>Recargas y datos extra</td><td>mensual</td></tr>
<tr><td>Agua o gaseosa embotellada</td><td>diario</td></tr><tr><td>Microtransacciones en juegos</td><td>mensual</td></tr><tr><td>Intereses por pagar el mínimo de la tarjeta</td><td>mensual</td></tr></tbody></table>
<h2>Cómo calcular cuánto suman</h2><p>Costo anual = precio × veces por semana × 52 (o × 12 si es mensual). Ejemplo: un café de $2.500, 5 veces por semana, son <b>$650.000 al año</b>. La plantilla hace la cuenta para cada fila y suma el total.</p>
<h2>Cómo reducirlos sin vivir a dieta</h2><ul><li>No los elimines todos: elige los 2 que menos disfrutas y córtalos a la mitad.</li><li>Pon un tope semanal en efectivo o en una tarjeta prepaga solo para “gustos”.</li><li>Lo que ahorres, muévelo el mismo día a tu <a href="/cuanto-debe-ser-el-fondo-de-emergencia/">fondo de emergencia</a> o a tu <a href="/plantilla-de-ahorro-mensual-excel/">plan de ahorro mensual</a>; si queda en la cuenta, se gasta.</li></ul>""",
         faq=[Q("¿Qué son los gastos hormiga?", "Gastos pequeños y repetidos (café, delivery, snacks, suscripciones) que pasan desapercibidos pero suman mucho a fin de año."),
              Q("¿Cuánto representan los gastos hormiga?", "Depende de cada persona, pero es común que sumen entre el 5 % y el 15 % del ingreso mensual."),
              Q("¿Cómo detecto mis gastos hormiga?", "Anota todos tus gastos durante 2 semanas, incluso los de efectivo. Los que se repiten más de una vez por semana y no planeaste son gastos hormiga."),
              Q("¿Hay que eliminarlos por completo?", "No. Funciona mejor reducir los que menos valoras y conservar los que de verdad disfrutas, con un tope semanal.")]),
    dict(lang="es", slug="plantilla-control-de-ventas-excel-gratis", prod="rentabilidad-mercado-libre", kw="plantilla control de ventas excel gratis / emprendedores",
         title="Plantilla de control de ventas en Excel gratis para emprendedores",
         desc="Planilla gratis para registrar ventas diarias: producto, canal, cantidad, precio, costo y ganancia, con resumen por mes y por producto. Excel y Google Sheets.",
         h1="Control de ventas en Excel: plantilla gratis para emprendedores",
         lead="Registra cada venta (fecha, producto, canal, cantidad, precio y costo) y la planilla calcula la ganancia por venta, el total por mes y qué productos y canales te dejan más.",
         archivo=("control-de-ventas-2027.xlsx", "Control de ventas 2027 (Excel)", XLSX),
         cuerpo="""<h2>Qué columnas necesita un control de ventas</h2><table><thead><tr><th>Columna</th><th>Para qué sirve</th></tr></thead><tbody>
<tr><td>Fecha</td><td>Ver ventas por mes y estacionalidad</td></tr><tr><td>Producto</td><td>Saber qué se vende y qué no</td></tr><tr><td>Canal</td><td>Comparar Mercado Libre, Instagram, local, web</td></tr>
<tr><td>Cantidad y precio unitario</td><td>Total facturado</td></tr><tr><td>Costo unitario</td><td>Lo que te costó el producto</td></tr><tr><td>Comisión y envío</td><td>Lo que se lleva la plataforma</td></tr><tr><td>Ganancia</td><td>Se calcula sola: total − costo − comisión − envío</td></tr></tbody></table>
<h2>El error más común: mirar solo la facturación</h2><p>Vender $2.000.000 en un mes no dice nada si comisiones, envíos y costo se llevan $1.800.000. Por eso la plantilla muestra la <b>ganancia neta</b> y el <b>margen %</b> de cada venta, no solo el total.</p>
<h2>Cómo usarla</h2><ol><li>Carga tus productos con su costo en la hoja Productos.</li><li>En Ventas, una fila por venta: el costo se trae solo con BUSCARV.</li><li>La hoja Resumen muestra ventas y ganancia por mes, por producto y por canal.</li></ol>
<p>Si vendes en Mercado Libre, calcula primero cuánto te cobra por venta con la <a href="/herramientas/calculadora-costos-mercado-libre/">calculadora de costos de Mercado Libre</a> y lee <a href="/guias/como-calcular-ganancia-mercado-libre/">cómo calcular la ganancia real</a>.</p>""",
         faq=[Q("¿Cómo llevar el control de ventas de un emprendimiento?", "Con una fila por venta que incluya producto, canal, precio, costo y comisiones. Así ves la ganancia real y no solo lo que facturaste."),
              Q("¿La plantilla sirve para varios canales de venta?", "Sí: tiene una columna Canal y el resumen separa las ventas y la ganancia de cada uno."),
              Q("¿Calcula el margen de ganancia?", "Sí, calcula la ganancia y el margen % de cada venta y del total del mes."),
              Q("¿Funciona en Google Sheets?", "Sí, todas las fórmulas son estándar (SUMIFS, BUSCARV) y funcionan en Excel, Google Sheets y LibreOffice.")]),
    dict(lang="es", slug="calculadora-interes-compuesto-aporte-mensual", prod="finanzas-personales-2027", kw="calculadora interés compuesto con aporte mensual",
         title="Calculadora de interés compuesto con aporte mensual (gratis)",
         desc="Calcula cuánto crece tu dinero con interés compuesto: capital inicial, aporte mensual, tasa anual y años. Resultado al instante y explicación con ejemplos.",
         h1="Calculadora de interés compuesto con aporte mensual",
         lead="Escribe cuánto tienes hoy, cuánto puedes sumar por mes, una tasa anual estimada y el plazo: la calculadora muestra el valor final, cuánto pusiste tú y cuánto ganaste por interés compuesto.",
         calc=True,
         cuerpo="""<h2>Cómo funciona el interés compuesto</h2><p>Cada mes el interés se suma al capital, y el mes siguiente ganas interés también sobre ese interés. Por eso el crecimiento es lento al principio y se acelera con los años: el factor más poderoso no es la tasa, es el <b>tiempo</b>.</p>
<h2>La fórmula</h2><p>Valor final = C × (1 + r)<sup>n</sup> + A × ((1 + r)<sup>n</sup> − 1) / r, donde C es el capital inicial, A el aporte mensual, r la tasa mensual (tasa anual ÷ 12) y n la cantidad de meses.</p>
<h2>Ejemplo</h2><p>Con $500.000 iniciales, $100.000 por mes, 8 % anual durante 10 años: aportas $12.500.000 y terminas con unos $19.400.000. Casi $7.000.000 son interés compuesto.</p>
<h2>Cuidado con la inflación</h2><p>Si tu moneda tiene inflación alta, usa una <b>tasa real</b> (rendimiento menos inflación) para ver el poder de compra futuro. Una tasa nominal de 60 % con 55 % de inflación es apenas un 3 % real.</p>
<h2>Antes de invertir</h2><p>Primero arma tu <a href="/cuanto-debe-ser-el-fondo-de-emergencia/">fondo de emergencia</a> y paga las deudas caras: ninguna inversión le gana de forma segura al interés de una tarjeta. Usa la <a href="/herramientas/calculadora-salir-de-deudas/">calculadora para salir de deudas</a> y la <a href="/herramientas/calculadora-de-ahorro/">calculadora de ahorro</a>.</p>""",
         faq=[Q("¿Qué es el interés compuesto?", "Es ganar interés sobre el capital y también sobre los intereses que ya ganaste. Con el tiempo, el crecimiento se acelera."),
              Q("¿Cómo se calcula el interés compuesto con aportes mensuales?", "Valor final = C×(1+r)^n + A×((1+r)^n−1)/r, con r = tasa anual/12 y n = meses. La calculadora lo hace por ti."),
              Q("¿Qué tasa debo poner?", "Una estimación conservadora del rendimiento anual de tu inversión. Si hay inflación alta, usa la tasa real (rendimiento menos inflación)."),
              Q("¿La calculadora guarda mis datos?", "No. Todo se calcula en tu navegador y no se envía nada.")]),
    dict(lang="es", slug="reto-no-gastar-enero-2027", prod="plantilla-presupuesto-personal-2027", kw="reto no gastar / reto sin gastos enero 2027 para imprimir",
         title="Reto de no gastar enero 2027: reglas y calendario para imprimir",
         desc="Cómo hacer el reto de no gastar en enero de 2027: reglas, qué sí se permite, ideas para los días difíciles y calendario de 31 días gratis para imprimir (PDF).",
         h1="Reto de no gastar en enero 2027 (calendario gratis para imprimir)",
         lead="31 días sin gastos no esenciales para empezar 2027 con la cuenta en orden. Descarga el calendario, define tus reglas y tacha cada día que cumples.",
         archivo=("reto-no-gastar-enero-2027.pdf", "Reto de no gastar · enero 2027 (PDF)", "application/pdf"),
         nota="Sin registro · A4 / carta · 2 páginas: calendario y reglas",
         cuerpo="""<h2>Qué es el reto de no gastar</h2><p>Durante un período (un fin de semana, un mes) solo pagas lo esencial: vivienda, servicios, comida del supermercado, transporte, salud y deudas. Todo lo demás espera. Enero es ideal: venimos de los gastos de fin de año y el resumen de la tarjeta llega pesado.</p>
<h2>Reglas sugeridas</h2><table><thead><tr><th>Sí se permite</th><th>No se permite</th></tr></thead><tbody>
<tr><td>Alquiler, servicios, cuotas</td><td>Ropa, gadgets, decoración</td></tr><tr><td>Supermercado con lista</td><td>Delivery y comida fuera</td></tr><tr><td>Transporte para trabajar</td><td>Taxis por comodidad</td></tr>
<tr><td>Medicamentos</td><td>Suscripciones nuevas</td></tr><tr><td>Un regalo ya comprometido</td><td>Compras “porque estaba en oferta”</td></tr></tbody></table>
<h2>Cómo usar el calendario</h2><ol><li>Escribe en el PDF tus 3 excepciones antes de empezar.</li><li>Cada día sin gastos no esenciales, tacha el casillero.</li><li>Si gastas, anota qué fue y por qué: es información, no culpa.</li><li>El 31, suma lo que no gastaste y muévelo a ahorro o a pagar deuda.</li></ol>
<h2>Ideas para los días difíciles</h2><ul><li>Cocina en tanda el domingo: el delivery aparece cuando no hay nada listo. Usa la <a href="/herramientas/lista-de-compras-desde-menu/">lista de compras desde el menú</a>.</li><li>Borra las tarjetas guardadas en apps de compra durante el mes.</li><li>Haz planes gratis: parque, biblioteca, juegos de mesa.</li></ul>
<p>Para el resto del año, combínalo con el <a href="/reto-ahorro-52-semanas-2027/">reto de ahorro de 52 semanas</a> y la <a href="/gastos-hormiga-plantilla/">plantilla de gastos hormiga</a>.</p>""",
         faq=[Q("¿En qué consiste el reto de no gastar?", "En pagar solo gastos esenciales durante un período definido y evitar todo lo demás, para cortar hábitos de compra y ahorrar."),
              Q("¿Qué gastos se permiten?", "Vivienda, servicios, supermercado con lista, transporte necesario, salud y deudas. Puedes definir hasta 3 excepciones propias antes de empezar."),
              Q("¿Qué hago si fallo un día?", "Anota qué compraste y por qué, y sigue al día siguiente. El objetivo es aprender de tus disparadores, no ser perfecto."),
              Q("¿Cuánto se puede ahorrar?", "Depende de tus hábitos; mucha gente descubre que sus gastos no esenciales eran del 10 % al 20 % del ingreso.")]),
    dict(lang="en", slug="no-spend-challenge-2027-printable", prod="money-reset-2027", kw="no spend challenge printable / no spend january 2027",
         title="No Spend Challenge 2027 Printable (Free PDF) + Rules",
         desc="Free printable no spend challenge for January 2027: a 31-day tracker, simple rules, what's allowed and ideas to get through the hard days. PDF, Letter and A4.",
         h1="No Spend Challenge 2027: free printable tracker",
         lead="31 days of only spending on essentials to start 2027 with breathing room. Print the tracker, write your rules and cross off every no-spend day.",
         archivo=("no-spend-challenge-2027.pdf", "No spend challenge 2027 (PDF)", "application/pdf"),
         nota="No sign-up · US Letter / A4 · 2 pages: tracker and rules",
         cuerpo="""<h2>What a no spend challenge is</h2><p>For a set time (a weekend, a month) you only pay for essentials: rent, utilities, groceries, transport, medicine and debt payments. Everything else waits. January works best: holiday spending is fresh and the credit card statement is heavy.</p>
<h2>Simple rules</h2><table><thead><tr><th>Allowed</th><th>Not allowed</th></tr></thead><tbody>
<tr><td>Rent, utilities, bills</td><td>Clothes, gadgets, decor</td></tr><tr><td>Groceries from a list</td><td>Takeout and eating out</td></tr><tr><td>Gas and commuting</td><td>Rideshares for convenience</td></tr>
<tr><td>Medicine</td><td>New subscriptions</td></tr><tr><td>One pre-planned gift</td><td>“It was on sale” buys</td></tr></tbody></table>
<h2>How to use the printable</h2><ol><li>Write your 3 exceptions on page 2 before day 1.</li><li>Cross off each day you stick to essentials.</li><li>If you slip, write what and why: it's data, not failure.</li><li>On the 31st, add up what you didn't spend and move it to savings or debt the same day.</li></ol>
<h2>Getting through the hard days</h2><ul><li>Batch-cook on Sunday: takeout happens when nothing is ready. Try the <a href="/en/tools/grocery-list-from-meal-plan/">grocery list from meal plan</a> tool.</li><li>Delete saved cards from shopping apps for the month.</li><li>Plan free fun: parks, library, game night.</li></ul>
<p>Keep the momentum with the <a href="/en/2027-savings-challenge-printable/">2027 savings challenge</a> and a <a href="/en/sinking-funds-tracker/">sinking funds tracker</a>.</p>""",
         faq=[Q("What is a no spend challenge?", "A set period where you only spend on essentials (housing, bills, groceries, transport, debt) to break spending habits and free up cash."),
              Q("What counts as essential?", "Rent or mortgage, utilities, groceries from a list, commuting, medicine and debt payments. Set up to 3 personal exceptions before you start."),
              Q("What if I slip up?", "Write down what you bought and why, then keep going. The point is learning your triggers, not a perfect streak."),
              Q("Is the printable really free?", "Yes. It's a 2-page PDF with no sign-up, sized for US Letter and A4.")]),
    dict(lang="en", slug="compound-interest-calculator-monthly-contributions", prod="money-reset-2027", kw="compound interest calculator with monthly contributions",
         title="Compound Interest Calculator with Monthly Contributions (Free)",
         desc="See how your money grows with compound interest: starting amount, monthly contribution, annual rate and years. Instant results, formula and examples.",
         h1="Compound interest calculator with monthly contributions",
         lead="Enter what you have today, what you can add each month, an estimated annual return and the time frame: see your future value, how much you put in and how much came from compound interest.",
         calc=True,
         cuerpo="""<h2>How compound interest works</h2><p>Each month, interest is added to your balance, and next month you earn interest on that interest too. Growth feels slow at first and speeds up over the years: the strongest lever isn't the rate, it's <b>time</b>.</p>
<h2>The formula</h2><p>Future value = P × (1 + r)<sup>n</sup> + PMT × ((1 + r)<sup>n</sup> − 1) / r, where P is the starting amount, PMT the monthly contribution, r the monthly rate (annual rate ÷ 12) and n the number of months.</p>
<h2>Example</h2><p>Start with $5,000, add $300 a month at 7% for 20 years: you contribute $77,000 and end with about $176,000. Roughly $99,000 is compound interest.</p>
<h2>Before you invest</h2><p>Build an emergency fund first (<a href="/en/emergency-fund-calculator/">emergency fund calculator</a>) and pay off high-interest debt: no investment reliably beats a 25% credit card APR. Use the <a href="/en/tools/debt-payoff-calculator/">debt payoff calculator</a> and the <a href="/en/tools/savings-goal-calculator/">savings goal calculator</a>.</p>""",
         faq=[Q("What is compound interest?", "Earning interest on your original money and on the interest it has already earned, so growth accelerates over time."),
              Q("How do monthly contributions change the result?", "A lot: regular contributions usually matter more than the starting amount, because each deposit starts compounding as soon as it's made."),
              Q("What rate should I use?", "A conservative estimate of your annual return. Many people use 5–7% for a diversified long-term portfolio; use an inflation-adjusted rate to see real buying power."),
              Q("Is my data saved?", "No. Everything runs in your browser and nothing is sent anywhere.")]),
    dict(lang="en", slug="small-business-expense-tracker-spreadsheet", prod="small-business-spreadsheet-bundle", kw="small business expense tracker spreadsheet free",
         title="Small Business Expense Tracker Spreadsheet (Free Excel 2027)",
         desc="Free small business expense tracker for 2027: log expenses by category, see monthly and yearly totals and get tax-time summaries. Excel and Google Sheets.",
         h1="Small business expense tracker spreadsheet (free 2027)",
         lead="One row per expense (date, vendor, category, amount, payment method) and the summary tab totals every category by month, ready for tax time. No macros, works in Excel and Google Sheets.",
         archivo=("small-business-expense-tracker-2027.xlsx", "Small business expense tracker 2027 (Excel)", XLSX),
         cuerpo="""<h2>Categories that match tax time</h2><p>The tracker comes with categories that map to common small-business deduction groups: advertising, software &amp; subscriptions, supplies, shipping &amp; postage, platform fees, contract labor, travel, meals, home office, phone &amp; internet, professional services and other. Rename them to fit your business.</p>
<h2>How to use it</h2><ol><li><b>Expenses tab:</b> one row per expense. Add the receipt number or a link so you can find it later.</li><li><b>Summary tab:</b> SUMIFS totals by category and month, plus the year total.</li><li><b>Monthly habit:</b> on the first of each month, match the sheet against your bank and card statements.</li></ol>
<h2>Three habits that save hours in April</h2><ul><li>Use a separate card or account for business only.</li><li>Log expenses weekly, not once a year.</li><li>Keep digital copies of receipts in one folder named by month.</li></ul>
<p>Selling on Etsy? Check your real margin with the <a href="/en/tools/etsy-fee-calculator/">Etsy fee calculator</a> and read <a href="/en/guides/how-to-price-etsy-products/">how to price Etsy products</a>. This is a record-keeping tool, not tax advice: ask your accountant how to treat each category.</p>""",
         faq=[Q("How do I track small business expenses in a spreadsheet?", "Log one row per expense with date, vendor, category, amount and payment method, then summarize by category and month with SUMIFS."),
              Q("Does it work in Google Sheets?", "Yes. Upload it to Google Drive and open it with Google Sheets; all formulas are standard."),
              Q("Which categories should I use?", "Start with the ones included (advertising, software, supplies, shipping, fees, contractors, travel, meals, home office, phone, professional services) and rename to match your accountant's list."),
              Q("Is this tax advice?", "No. It's a free record-keeping template; check with a tax professional how to report your expenses.")]),
    dict(lang="en", slug="net-worth-tracker-spreadsheet", prod="money-reset-2027", kw="net worth tracker spreadsheet free",
         title="Net Worth Tracker Spreadsheet (Free Excel Template 2027)",
         desc="Free net worth tracker spreadsheet: list assets and debts, update once a month and watch your net worth change through 2027. Excel and Google Sheets.",
         h1="Net worth tracker spreadsheet (free 2027 template)",
         lead="List what you own and what you owe, update the balances once a month, and the sheet shows your net worth for each month of 2027 and how much it changed.",
         archivo=("net-worth-tracker-2027.xlsx", "Net worth tracker 2027 (Excel)", XLSX),
         cuerpo="""<h2>What net worth is</h2><p>Net worth = everything you own (assets) − everything you owe (liabilities). It's the single number that shows whether your finances are moving forward, even when a month's budget looks messy.</p>
<h2>What to include</h2><table><thead><tr><th>Assets</th><th>Liabilities</th></tr></thead><tbody>
<tr><td>Checking and savings</td><td>Credit cards</td></tr><tr><td>Emergency fund</td><td>Car loan</td></tr><tr><td>Retirement accounts</td><td>Student loans</td></tr>
<tr><td>Brokerage / investments</td><td>Mortgage</td></tr><tr><td>Home and car (conservative value)</td><td>Personal loans, BNPL</td></tr></tbody></table>
<h2>How to use the template</h2><ol><li>Write each account once in column A.</li><li>On the same day each month, fill in the balances for that month's column.</li><li>The bottom rows calculate total assets, total liabilities, net worth and the change from last month.</li></ol>
<h2>Don't panic about negative numbers</h2><p>With student loans or a fresh mortgage, a negative net worth is normal. What matters is the trend: paying down debt raises it just as much as saving. Plan your payoff with the <a href="/en/tools/debt-payoff-calculator/">debt payoff calculator</a> and project growth with the <a href="/en/compound-interest-calculator-monthly-contributions/">compound interest calculator</a>.</p>""",
         faq=[Q("How often should I update my net worth?", "Once a month, on the same day, is enough to see the trend without obsessing over daily market moves."),
              Q("Should I include my house and car?", "You can, at a conservative value. Some people track net worth with and without them to see liquid wealth separately."),
              Q("Is a negative net worth bad?", "Not by itself. It's common with student loans or a new mortgage; focus on whether it rises month after month."),
              Q("Does it work in Google Sheets?", "Yes, it's a plain .xlsx with standard formulas that open in Excel, Google Sheets and LibreOffice.")]),
    dict(lang="en", slug="side-hustle-income-tracker", prod="small-business-spreadsheet-bundle", kw="side hustle income tracker spreadsheet",
         title="Side Hustle Income Tracker Spreadsheet (Free 2027)",
         desc="Free side hustle income and expense tracker: log income by gig or platform, subtract expenses and set aside tax money automatically. Excel and Google Sheets.",
         h1="Side hustle income tracker (free spreadsheet)",
         lead="Track every payment from each gig or platform, subtract what it cost you, and see your real profit per month plus a suggested amount to set aside for taxes.",
         archivo=("side-hustle-income-tracker-2027.xlsx", "Side hustle income tracker 2027 (Excel)", XLSX),
         cuerpo="""<h2>Why track side income separately</h2><p>Side income feels like “extra” money, so it disappears fast. Tracking it separately shows which hustle actually pays per hour, and keeps you from a surprise tax bill.</p>
<h2>What the tracker does</h2><ul><li><b>Income tab:</b> date, source (Etsy, freelance, rideshare, tutoring…), gross amount, platform fees.</li><li><b>Expenses tab:</b> supplies, mileage, software, ads.</li><li><b>Summary:</b> monthly gross, fees, expenses, profit, and a tax set-aside at the % you choose (25% by default).</li><li><b>Hours column:</b> profit per hour for each source, so you know which gig to keep.</li></ul>
<h2>A simple money system</h2><ol><li>Every payment lands in a separate account.</li><li>Move the tax % to a savings bucket the same day.</li><li>Pay yourself the rest monthly, with a goal: debt, emergency fund or investing.</li></ol>
<p>Pair it with the <a href="/en/small-business-expense-tracker-spreadsheet/">small business expense tracker</a> if your hustle is growing into a business, and check <a href="/en/etsy-fees-by-country/">Etsy fees by country</a> if you sell there. The tax % is an estimate, not tax advice.</p>""",
         faq=[Q("How much of my side hustle income should I save for taxes?", "Many US freelancers set aside 25–30% of profit; the tracker lets you pick your own %. Confirm with a tax professional."),
              Q("Can I track several side hustles?", "Yes. Each row has a Source column and the summary splits income, expenses and profit per source."),
              Q("Does it calculate profit per hour?", "Yes, if you log hours: it divides profit by hours for each source."),
              Q("Does it work in Google Sheets?", "Yes. It's a plain .xlsx with standard formulas.")]),
]


def construir(B):
    t = {"es": "Más plantillas y calculadoras gratis 2027", "en": "More free 2027 templates & calculators"}
    return t78.construir(B, P, "t79", CALC, CALC_JS, t)
