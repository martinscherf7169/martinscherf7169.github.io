"""T78 (18/12/2026): tanda SEO 3, long tail de intención alta elegidos con Google Autocomplete.
Cada página: descarga gratis real (/descargas/, la genera _gen/t78_archivos.py) o calculadora propia (fondo de emergencia),
schema Article + FAQ + breadcrumb (+ DigitalDocument), línea de compra del producto pago (precio regular tachado → lanzamiento,
desde productos/_checkouts.json vía t77.linea) y enlaces a hubs. Llamado desde build.py: T78.construir(build).
El calendario de Perú vive en t60b (feriados por país)."""
import html
import os

import t77

E = html.escape
FECHA = "2026-12-18"
HUB = {"es": ("Plantillas 2027 gratis", "/plantillas-2027-gratis/"), "en": ("Free 2027 printables", "/en/free-2027-printables/")}
XLSX = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"

CALC = {"es": """<div class="tool" id="calc-fe"><form autocomplete="off" oninput="feCalc(this)" style="display:grid;gap:10px">
<label>Gastos esenciales por mes (vivienda, comida, servicios, transporte, deudas mínimas)<input name="g" type="number" min="0" step="any" value="900000"></label>
<label>Estabilidad de tu ingreso<select name="m"><option value="3">Sueldo fijo, dos ingresos en casa (3 meses)</option><option value="6" selected>Sueldo fijo, un solo ingreso (6 meses)</option><option value="9">Independiente o ingreso variable (9 meses)</option><option value="12">Ingreso muy irregular o dependientes a cargo (12 meses)</option></select></label>
<label>Ya tienes ahorrado<input name="y" type="number" min="0" step="any" value="500000"></label>
<label>Puedes ahorrar por mes<input name="a" type="number" min="0" step="any" value="150000"></label></form>
<div class="out" aria-live="polite"><div>Tu fondo de emergencia ideal</div><div class="res" data-o="t"></div><div class="row"><span>Te falta</span><b data-o="f"></b></div><div class="row"><span>Lo completas en</span><b data-o="n"></b></div></div></div>""",
        "en": """<div class="tool" id="calc-fe"><form autocomplete="off" oninput="feCalc(this)" style="display:grid;gap:10px">
<label>Essential monthly expenses (housing, food, utilities, transport, minimum debt payments)<input name="g" type="number" min="0" step="any" value="3200"></label>
<label>How stable is your income?<select name="m"><option value="3">Steady job, two incomes (3 months)</option><option value="6" selected>Steady job, single income (6 months)</option><option value="9">Self-employed or variable pay (9 months)</option><option value="12">Very irregular income or dependents (12 months)</option></select></label>
<label>Already saved<input name="y" type="number" min="0" step="any" value="1500"></label>
<label>You can save per month<input name="a" type="number" min="0" step="any" value="400"></label></form>
<div class="out" aria-live="polite"><div>Your emergency fund target</div><div class="res" data-o="t"></div><div class="row"><span>Still needed</span><b data-o="f"></b></div><div class="row"><span>Fully funded in</span><b data-o="n"></b></div></div></div>"""}
CALC_JS = """<script>function feCalc(f){var es=document.documentElement.lang=='es',g=+f.g.value||0,m=+f.m.value,y=+f.y.value||0,a=+f.a.value||0,t=g*m,x=Math.max(t-y,0),
q=x==0?(es?'¡Ya lo tienes!':'Already there!'):a>0?Math.ceil(x/a)+(es?' meses':' months'):'—',o=function(k){return f.parentNode.querySelector('[data-o='+k+']')},
n=function(v){return (es?'$':'$')+Math.round(v).toLocaleString(es?'es':'en-US')};o('t').textContent=n(t);o('f').textContent=n(x);o('n').textContent=q;
if(window.goatcounter&&!f._c){f._c=1;goatcounter.count({path:'calc-fondo-emergencia',event:true})}}
document.addEventListener('DOMContentLoaded',function(){var f=document.querySelector('#calc-fe form');if(f){f._c=1;feCalc(f);f._c=0}})</script>"""

Q = lambda q, a: (q, f"<p>{a}</p>")

P = [
    dict(lang="es", slug="presupuesto-familiar-mensual-ejemplo", prod="plantilla-presupuesto-personal-2027", kw="presupuesto familiar mensual ejemplo / excel gratis",
         title="Presupuesto familiar mensual: ejemplo real y plantilla Excel gratis",
         desc="Ejemplo de presupuesto familiar mensual para 4 personas con montos y porcentajes, cómo armarlo en 5 pasos y plantilla Excel gratis lista para completar.",
         h1="Presupuesto familiar mensual: ejemplo y plantilla Excel gratis",
         lead="Un ejemplo completo de presupuesto de una familia de 4, con cuánto va a cada rubro y qué porcentaje del ingreso representa, más la misma planilla en Excel para cambiar los números por los tuyos.",
         archivo=("presupuesto-familiar-mensual.xlsx", "Presupuesto familiar mensual (Excel)", XLSX),
         cuerpo="""<h2>Ejemplo: familia de 4 con dos ingresos</h2><p>Ingresos netos: $900.000 + $650.000 = <b>$1.550.000</b> por mes. Los montos son de ejemplo: lo que importa es la proporción.</p>
<table><thead><tr><th>Rubro</th><th class=n>Monto</th><th class=n>% del ingreso</th></tr></thead><tbody>
<tr><td>Vivienda</td><td class=n>$450.000</td><td class=n>29 %</td></tr><tr><td>Supermercado</td><td class=n>$330.000</td><td class=n>21 %</td></tr>
<tr><td>Colegio y útiles</td><td class=n>$120.000</td><td class=n>8 %</td></tr><tr><td>Transporte</td><td class=n>$90.000</td><td class=n>6 %</td></tr>
<tr><td>Deudas y tarjetas</td><td class=n>$80.000</td><td class=n>5 %</td></tr><tr><td>Servicios</td><td class=n>$70.000</td><td class=n>5 %</td></tr>
<tr><td>Salidas y ocio</td><td class=n>$60.000</td><td class=n>4 %</td></tr><tr><td>Salud y farmacia</td><td class=n>$50.000</td><td class=n>3 %</td></tr>
<tr><td>Internet y celulares</td><td class=n>$45.000</td><td class=n>3 %</td></tr><tr><td>Ropa</td><td class=n>$40.000</td><td class=n>3 %</td></tr>
<tr><td>Imprevistos</td><td class=n>$40.000</td><td class=n>3 %</td></tr><tr><td><b>Ahorro / fondo de emergencia</b></td><td class=n><b>$150.000</b></td><td class=n><b>10 %</b></td></tr>
<tr><td><b>Total</b></td><td class=n><b>$1.525.000</b></td><td class=n><b>98 %</b></td></tr></tbody></table>
<p>Sobran $25.000 de margen. Si en tu caso no sobra nada, los primeros rubros a revisar son supermercado, salidas y suscripciones.</p>
<h2>Cómo armar tu presupuesto familiar en 5 pasos</h2><ol><li><b>Suma los ingresos netos</b> del hogar (lo que efectivamente cobran).</li><li><b>Anota los gastos fijos</b>: vivienda, servicios, colegio, cuotas.</li>
<li><b>Estima los variables</b> mirando 2 o 3 meses de resúmenes de tarjeta y cuenta: súper, transporte, salidas.</li><li><b>Separa el ahorro primero</b>, aunque sea 5 %, el día que cobras.</li>
<li><b>Compara presupuesto contra real</b> a fin de mes. La plantilla calcula la diferencia sola.</li></ol>
<h2>Referencias rápidas</h2><ul><li>Vivienda: idealmente no más de 30 % a 35 % del ingreso.</li><li>Ahorro: 10 % o más; empieza por el <a href="/cuanto-debe-ser-el-fondo-de-emergencia/">fondo de emergencia</a>.</li>
<li>Si prefieres una regla simple, prueba la <a href="/herramientas/calculadora-regla-50-30-20/">calculadora 50/30/20</a>.</li></ul>
<p>Más ideas para familias en <a href="/presupuesto-por-situacion/familia/">presupuesto familiar por situación</a> y, si quieren repartir gastos entre dos sueldos distintos, la <a href="/herramientas/calculadora-gastos-en-pareja/">calculadora de gastos en pareja</a>.</p>""",
         faq=[Q("¿Qué porcentaje del sueldo debe ir a cada gasto en una familia?", "Una guía útil: vivienda hasta 30 %–35 %, comida 15 %–25 %, transporte 5 %–10 %, ahorro 10 % o más. La regla 50/30/20 resume todo en necesidades, gustos y ahorro."),
              Q("¿La plantilla funciona en Google Sheets?", "Sí. Es un .xlsx sin macros: ábrelo en Excel, Google Sheets o LibreOffice. Cambia los montos de ejemplo y los totales se recalculan."),
              Q("¿Es gratis?", "Sí, descarga directa sin registro. La versión paga suma 12 meses, gráficos y control de deudas.")]),

    dict(lang="es", slug="plantilla-control-de-deudas-excel-gratis", prod="plan-para-salir-de-deudas-2027", kw="plantilla control de deudas excel gratis",
         title="Plantilla de control de deudas en Excel gratis (bola de nieve y avalancha)",
         desc="Plantilla gratis de control de deudas en Excel y Google Sheets: saldo, tasa, pago mínimo, interés del mes, meses para pagar y orden bola de nieve o avalancha. Sin registro.",
         h1="Plantilla de control de deudas en Excel (gratis)",
         lead="Anota cada tarjeta y préstamo una sola vez y la planilla te dice cuánto interés pagas este mes, en cuántos meses terminas con el pago mínimo y en qué orden conviene atacarlas.",
         archivo=("control-de-deudas.xlsx", "Control de deudas (Excel)", XLSX),
         cuerpo="""<h2>Qué calcula la plantilla</h2><table><thead><tr><th>Columna</th><th>Para qué sirve</th></tr></thead><tbody>
<tr><td>Interés del mes</td><td>Saldo × tasa anual ÷ 12. Es lo que pierdes cada mes por no pagar.</td></tr>
<tr><td>Meses para pagar</td><td>Cuánto tardas si solo pagas el mínimo. Si queda vacío, el mínimo no cubre ni el interés: esa deuda crece.</td></tr>
<tr><td>Orden bola de nieve</td><td>1 = la de menor saldo. Ganas motivación cerrando deudas rápido.</td></tr>
<tr><td>Orden avalancha</td><td>1 = la de mayor tasa. Pagas menos interés en total.</td></tr>
<tr><td>Registro de pagos</td><td>12 meses de 2027 para anotar cuánto pagaste a cada una.</td></tr></tbody></table>
<h2>Cómo usarla en 4 pasos</h2><ol><li>Busca en tus resúmenes el saldo, la tasa (TNA o TEA) y el pago mínimo de cada deuda.</li><li>Cárgalos en una fila por deuda.</li>
<li>Elige método: paga el mínimo en todas y todo lo extra a la que tenga orden 1.</li><li>Cuando cierres una, suma su cuota a la siguiente (efecto bola de nieve).</li></ol>
<h2>Bola de nieve o avalancha</h2><p>La avalancha ahorra más intereses; la bola de nieve se sostiene mejor en el tiempo. La comparación completa con números está en <a href="/guias/bola-de-nieve-o-avalancha/">bola de nieve o avalancha</a>, y puedes simular tu fecha de libertad en la <a href="/herramientas/calculadora-salir-de-deudas/">calculadora para salir de deudas</a>.</p>
<p>Si la deuda principal es la tarjeta, mira <a href="/guias/como-pagar-la-tarjeta-de-credito-mas-rapido/">cómo pagar la tarjeta de crédito más rápido</a>.</p>""",
         faq=[Q("¿Cómo hago un control de deudas en Excel?", "Una fila por deuda con saldo, tasa y pago mínimo; una columna de interés mensual (saldo × tasa ÷ 12) y otra de orden de pago. Esta plantilla ya trae las fórmulas."),
              Q("¿Qué tasa pongo si mi tarjeta tiene TNA y TEA?", "Pon la TNA (tasa nominal anual): la planilla la divide por 12 para el interés del mes."),
              Q("¿Sirve para Google Sheets?", "Sí, súbela a Drive y ábrela con Google Sheets. No tiene macros.")]),

    dict(lang="es", slug="cuanto-debe-ser-el-fondo-de-emergencia", prod="finanzas-personales-2027", kw="fondo de emergencia cuánto debe ser / cuántos meses",
         title="¿De cuánto debe ser el fondo de emergencia? Calculadora y cuántos meses",
         desc="Calcula cuánto debe ser tu fondo de emergencia: de 3 a 12 meses de gastos esenciales según tu tipo de ingreso, cuánto te falta y en cuántos meses lo completas. Gratis.",
         h1="¿Cuánto debe ser tu fondo de emergencia?",
         lead="La respuesta corta: entre 3 y 12 meses de gastos esenciales, según qué tan estable sea tu ingreso. La calculadora te da el monto exacto, cuánto te falta y en cuánto tiempo llegas.",
         calc=True,
         cuerpo="""<h2>Cuántos meses necesitas</h2><table><thead><tr><th>Tu situación</th><th class=n>Meses de gastos</th></tr></thead><tbody>
<tr><td>Empleo estable y dos ingresos en el hogar</td><td class=n>3</td></tr><tr><td>Empleo estable, un solo ingreso</td><td class=n>6</td></tr>
<tr><td>Independiente, comisiones o ingreso variable</td><td class=n>9</td></tr><tr><td>Ingreso muy irregular, hijos u otras personas a cargo</td><td class=n>12</td></tr></tbody></table>
<h2>Qué cuenta como gasto esencial</h2><p>Solo lo que seguirías pagando si perdieras el ingreso mañana: vivienda, comida, servicios, transporte, salud, seguros y los pagos mínimos de deudas. Salidas, ropa y suscripciones quedan afuera.</p>
<h2>Dónde guardarlo</h2><ul><li>Separado de la cuenta del día a día, para no gastarlo sin querer.</li><li>Con liquidez inmediata o en 24–48 h (cuenta remunerada, plazo fijo precancelable, fondo de liquidez).</li>
<li>En una moneda que no pierda valor si en tu país hay mucha inflación.</li></ul>
<h2>Cómo llegar más rápido</h2><ol><li>Primera meta: 1 mes de gastos. Después ve por el total.</li><li>Ahorra apenas cobras con una transferencia automática.</li>
<li>Destina aguinaldos, bonos y devoluciones de impuestos.</li><li>Lleva el registro en la <a href="/plantilla-de-ahorro-mensual-excel/">plantilla de ahorro mensual</a> o simula metas en la <a href="/herramientas/calculadora-de-ahorro/">calculadora de ahorro</a>.</li></ol>
<p>Más detalle por perfil en <a href="/presupuesto-por-situacion/fondo-de-emergencia/">presupuesto para armar un fondo de emergencia</a>.</p>""",
         faq=[Q("¿Cuántos meses debe cubrir un fondo de emergencia?", "Entre 3 y 6 meses de gastos esenciales con ingreso estable; 9 a 12 si eres independiente o tu ingreso varía mucho."),
              Q("¿Conviene pagar deudas o armar el fondo primero?", "Lo habitual es armar un mini fondo de 1 mes, luego atacar las deudas caras (tarjetas) y después completar el fondo."),
              Q("¿El fondo de emergencia se invierte?", "Solo en instrumentos con liquidez rápida y bajo riesgo. Su objetivo es estar disponible, no rendir mucho.")]),

    dict(lang="es", slug="plantilla-de-ahorro-mensual-excel", prod="plantilla-presupuesto-personal-2027", kw="plantilla de ahorro mensual",
         title="Plantilla de ahorro mensual 2027 en Excel gratis (con metas por sobre)",
         desc="Plantilla de ahorro mensual 2027 gratis: escribe tu meta anual y te calcula cuánto ahorrar por mes, el acumulado y el % logrado, más sobres para vacaciones y emergencias.",
         h1="Plantilla de ahorro mensual 2027 (Excel gratis)",
         lead="Escribe cuánto quieres juntar en 2027 y la plantilla reparte la meta en 12 meses, suma lo que vas ahorrando y te muestra qué porcentaje llevas. Incluye sobres para metas separadas.",
         archivo=("plantilla-ahorro-mensual-2027.xlsx", "Plantilla de ahorro mensual 2027 (Excel)", XLSX),
         cuerpo="""<h2>Qué trae</h2><ul><li><b>Meta anual</b> y ahorro sugerido por mes (meta ÷ 12).</li><li><b>12 meses de 2027</b> con planeado, real, acumulado y % de la meta.</li>
<li><b>Sobres</b>: fondo de emergencia, vacaciones, regalos de fin de año y uno libre, cada uno con su meta y lo que falta.</li></ul>
<h2>Ejemplo</h2><p>Meta: $1.200.000 → $100.000 por mes. Si en marzo llevas $280.000 en lugar de $300.000, sabes que te faltan $20.000 para volver al plan, no que "vas mal".</p>
<h2>Trucos para cumplirla</h2><ol><li>Ahorra el día de cobro, no lo que sobra a fin de mes.</li><li>Redondea: si te sobran $7.300 del súper, pasa $10.000 al ahorro.</li>
<li>Si te cuesta empezar, prueba el <a href="/reto-ahorro-52-semanas-2027/">reto de ahorro de 52 semanas</a>: arranca con montos chicos.</li>
<li>Decide primero cuánto necesitas de <a href="/cuanto-debe-ser-el-fondo-de-emergencia/">fondo de emergencia</a>.</li></ol>
<p>Para ver ahorro, ingresos y gastos juntos, usa el <a href="/presupuesto-familiar-mensual-ejemplo/">presupuesto familiar mensual</a> o el <a href="/presupuesto-2027-excel/">presupuesto 2027 en Excel</a>.</p>""",
         faq=[Q("¿Cuánto debería ahorrar por mes?", "Una referencia es el 10 %–20 % del ingreso neto. Si hoy no llegas, empieza con 5 % y súbelo un punto cada pocos meses."),
              Q("¿Funciona en el celular?", "Sí, ábrela con Google Sheets desde el celular. Es un .xlsx sin macros."),
              Q("¿Puedo usarla en cualquier moneda?", "Sí, los montos no tienen símbolo de moneda fijo.")]),

    dict(lang="en", slug="sinking-funds-tracker", prod="money-reset-2027", kw="sinking funds tracker / categories",
         title="Sinking Funds Tracker 2027 (Free Spreadsheet) + Categories List",
         desc="Free sinking funds tracker spreadsheet for 2027: set a goal and due month for each fund and it calculates how much to save per month. Plus 12 sinking fund categories with examples.",
         h1="Sinking funds tracker 2027 (free spreadsheet)",
         lead="Sinking funds turn big “surprise” expenses into small monthly amounts. This free tracker works out how much to set aside for each one and shows how funded you are.",
         archivo=("sinking-funds-tracker-2027.xlsx", "Sinking funds tracker 2027 (Excel)", XLSX),
         cuerpo="""<h2>What is a sinking fund?</h2><p>Money you save a little at a time for a <b>known, non-monthly</b> expense: car registration, Christmas, annual subscriptions. Unlike an <a href="/en/emergency-fund-calculator/">emergency fund</a>, you know it's coming and roughly when.</p>
<h2>The formula</h2><p><b>Goal ÷ months until due = save per month.</b> Christmas in 12 months with a $900 goal → $75 a month. The tracker does this for every fund and adds them up, so you budget one line.</p>
<h2>12 sinking fund categories</h2><table><thead><tr><th>Category</th><th>Example</th></tr></thead><tbody>
<tr><td>Car</td><td>Repairs, tires, registration</td></tr><tr><td>Christmas &amp; gifts</td><td>Holidays, birthdays, weddings</td></tr><tr><td>Subscriptions</td><td>Amazon Prime, software, memberships</td></tr>
<tr><td>Vacation</td><td>Flights, hotels, travel spending</td></tr><tr><td>Medical &amp; dental</td><td>Deductibles, glasses, dental work</td></tr><tr><td>Home</td><td>Repairs, appliances, HOA</td></tr>
<tr><td>Insurance</td><td>Yearly or 6-month premiums</td></tr><tr><td>Back to school</td><td>Clothes, supplies, fees</td></tr><tr><td>Pets</td><td>Vet visits, grooming</td></tr>
<tr><td>Tech</td><td>New phone or laptop</td></tr><tr><td>Taxes</td><td>Property tax, self-employment tax</td></tr><tr><td>Clothing</td><td>Seasonal wardrobe</td></tr></tbody></table>
<h2>Sinking funds vs emergency fund</h2><p>Emergency fund = unknown events (job loss, ER visit). Sinking funds = planned costs. Keep them separate so a planned expense never drains your safety net.</p>
<p>Put the monthly total into your <a href="/en/zero-based-budget-template/">zero-based budget</a> or <a href="/en/paycheck-budget-template/">paycheck budget</a>.</p>""",
         faq=[Q("How many sinking funds should I have?", "Start with 3–5 for your biggest irregular costs (car, Christmas, insurance). Add more once those are on autopilot."),
              Q("Where should I keep sinking funds?", "A high-yield savings account, ideally one that lets you create sub-accounts or 'buckets' for each fund."),
              Q("Does it work in Google Sheets?", "Yes. It's a macro-free .xlsx that opens in Excel, Google Sheets, Numbers and LibreOffice.")]),

    dict(lang="en", slug="zero-based-budget-template", prod="money-reset-2027", kw="zero based budget template",
         title="Zero-Based Budget Template 2027 (Free Excel & Google Sheets)",
         desc="Free zero-based budget template: list your income, give every dollar a job until 'left to assign' hits zero, then track planned vs spent. Worked example and step-by-step guide.",
         h1="Zero-based budget template 2027 (free)",
         lead="In a zero-based budget, income minus everything you assign equals zero: every dollar has a job, including savings. Download the template, then follow the example below.",
         archivo=("zero-based-budget-template-2027.xlsx", "Zero-based budget template 2027 (Excel)", XLSX),
         cuerpo="""<h2>Worked example</h2><p>Income: two paychecks of $2,600 = <b>$5,200</b>.</p>
<table><thead><tr><th>Job for the money</th><th class=n>Planned</th></tr></thead><tbody>
<tr><td>Rent</td><td class=n>$1,600</td></tr><tr><td>Groceries</td><td class=n>$650</td></tr><tr><td>Retirement</td><td class=n>$520</td></tr><tr><td>Debt payments</td><td class=n>$450</td></tr>
<tr><td>Emergency fund</td><td class=n>$400</td></tr><tr><td>Sinking funds</td><td class=n>$300</td></tr><tr><td>Gas &amp; transit</td><td class=n>$240</td></tr><tr><td>Utilities</td><td class=n>$220</td></tr>
<tr><td>Insurance</td><td class=n>$210</td></tr><tr><td>Personal &amp; fun</td><td class=n>$200</td></tr><tr><td>Dining out</td><td class=n>$180</td></tr><tr><td>Phone &amp; internet</td><td class=n>$130</td></tr>
<tr><td>Giving</td><td class=n>$100</td></tr><tr><td><b>Left to assign</b></td><td class=n><b>$0</b></td></tr></tbody></table>
<h2>How to do a zero-based budget in 5 steps</h2><ol><li>Write next month's take-home income.</li><li>List fixed bills first (rent, utilities, insurance, minimum debt payments).</li>
<li>Assign savings goals: emergency fund, <a href="/en/sinking-funds-tracker/">sinking funds</a>, retirement.</li><li>Split what's left among variable spending until “left to assign” is $0.</li>
<li>Track spending during the month and move money between categories when you overspend, so the total stays at zero.</li></ol>
<h2>Zero-based vs 50/30/20</h2><p>50/30/20 sets three big buckets; zero-based plans every category. Many people start with the <a href="/en/tools/50-30-20-budget-calculator/">50/30/20 calculator</a> to set targets and then plan the details zero-based.</p>
<p>Paid every two weeks? The <a href="/en/paycheck-budget-template/">paycheck budget template</a> splits your bills by paycheck.</p>""",
         faq=[Q("Does zero-based budgeting mean I spend everything?", "No. Savings and debt payoff are categories too. Zero means every dollar is assigned, not spent."),
              Q("What if my income varies?", "Budget on your lowest expected month, then assign any extra to savings or debt when it arrives."),
              Q("Is the template free?", "Yes: a direct .xlsx download, no email required.")]),

    dict(lang="en", slug="paycheck-budget-template", prod="money-reset-2027", kw="paycheck budget template",
         title="Paycheck Budget Template (Free): Split Bills Between Paychecks",
         desc="Free paycheck to paycheck budget template: assign each bill to paycheck 1 or 2, see what's left from each and stop running short before payday. Excel & Google Sheets.",
         h1="Paycheck budget template (free spreadsheet)",
         lead="A monthly budget can look fine and still leave you short when rent and the car payment land on the same paycheck. This template assigns each bill to the paycheck that pays it.",
         archivo=("paycheck-budget-template-2027.xlsx", "Paycheck budget template 2027 (Excel)", XLSX),
         cuerpo="""<h2>How it works</h2><ol><li>Enter the amount of each paycheck (1st–14th and 15th–31st if you're paid twice a month or biweekly).</li>
<li>List bills with their amounts and type <b>1</b> or <b>2</b> for the paycheck that will cover each one: usually the paycheck that arrives just before the due date.</li>
<li>Split variable costs (groceries, gas, savings) in half across both paychecks.</li><li>Check “Left over” for each paycheck. If one is negative, move a bill or ask the lender to change the due date.</li></ol>
<h2>Example</h2><table><thead><tr><th>Paycheck</th><th class=n>Income</th><th class=n>Bills assigned</th><th class=n>Left over</th></tr></thead><tbody>
<tr><td>1 (rent, car, phone, half of groceries, gas, savings)</td><td class=n>$2,600</td><td class=n>$2,725</td><td class=n>−$125</td></tr>
<tr><td>2 (internet, utilities, insurance, card, streaming, half of groceries, gas, savings)</td><td class=n>$2,600</td><td class=n>$1,380</td><td class=n>$1,220</td></tr></tbody></table>
<p>Moving savings and the credit card from paycheck 1 to paycheck 2 fixes it. That's the whole point: see it before it happens.</p>
<h2>Biweekly tip</h2><p>Paid every two weeks? Two months a year have three paychecks. Budget on two and send the third to your <a href="/en/emergency-fund-calculator/">emergency fund</a> or <a href="/en/tools/debt-payoff-calculator/">debt payoff</a>.</p>
<p>Want every dollar planned? See the <a href="/en/zero-based-budget-template/">zero-based budget template</a>. Keep due dates in view with the <a href="/en/bill-tracker-printable/">printable bill tracker</a>.</p>""",
         faq=[Q("What is a paycheck budget?", "A budget planned per paycheck instead of per month, so each bill is matched with the paycheck that will pay it."),
              Q("How do I budget if I'm paid weekly?", "Add rows and use 1–4 (or 1–5) in the paycheck column; the totals work the same way."),
              Q("Does it work in Google Sheets?", "Yes, it's a macro-free .xlsx.")]),

    dict(lang="en", slug="bill-tracker-printable", prod="money-reset-2027", kw="bill tracker printable free pdf",
         title="Bill Tracker Printable 2027 (Free PDF): Monthly + Yearly",
         desc="Free printable bill tracker for 2027: 12 monthly pages (bill, due date, amount, autopay, paid) plus a yearly checklist. US Letter PDF, no sign-up.",
         h1="Bill tracker printable 2027 (free PDF)",
         lead="Never miss a due date again: 12 monthly bill trackers plus a one-page yearly checklist, ready to print on US Letter or A4.",
         archivo=("bill-tracker-2027-printable.pdf", "Bill tracker 2027 printable (PDF, 13 pages)", "application/pdf"),
         cuerpo="""<h2>What's inside</h2><ul><li><b>12 monthly pages</b> (January–December 2027): bill, due date, amount, autopay, date paid and a check box, with space for paycheck, total bills and what's left.</li>
<li><b>Yearly tracker</b>: write each bill once and tick the month when it's paid.</li></ul>
<h2>How to use it</h2><ol><li>Pull a list of every recurring bill from last month's bank and card statements.</li><li>Write them in due-date order on the month's page.</li>
<li>Mark which are on autopay: those still need a balance check before the date.</li><li>Tick each bill the day you pay it, and copy the totals into your <a href="/en/paycheck-budget-template/">paycheck budget</a>.</li></ol>
<h2>Bills people forget</h2><p>Annual subscriptions, car registration, insurance premiums paid every 6 months, property tax, domain and software renewals. Those belong in <a href="/en/sinking-funds-tracker/">sinking funds</a>, so the money is there when the bill arrives.</p>
<p>More free printables: the <a href="/en/printable-2027-calendar/">2027 calendar</a> and the <a href="/en/2027-savings-challenge-printable/">2027 savings challenge</a>.</p>""",
         faq=[Q("Is the bill tracker free?", "Yes, a direct PDF download with no sign-up, for personal use."),
              Q("What paper size is it?", "US Letter landscape; choose “Fit to page” to print on A4."),
              Q("Is there a spreadsheet version?", "The paid Money Reset 2027 includes a digital bill and budget tracker; the free zero-based and paycheck templates on this site are spreadsheets too.")]),

    dict(lang="en", slug="emergency-fund-calculator", prod="money-reset-2027", kw="emergency fund calculator",
         title="Emergency Fund Calculator: How Much You Need and How Long It Takes",
         desc="Free emergency fund calculator: 3 to 12 months of essential expenses based on how stable your income is, how much you still need and how many months to get there.",
         h1="Emergency fund calculator",
         lead="Enter your essential expenses and how steady your income is: you'll get your emergency fund target, the gap and how many months it takes at your savings rate.",
         calc=True,
         cuerpo="""<h2>How many months do you need?</h2><table><thead><tr><th>Your situation</th><th class=n>Months of expenses</th></tr></thead><tbody>
<tr><td>Stable job, two-income household</td><td class=n>3</td></tr><tr><td>Stable job, single income</td><td class=n>6</td></tr>
<tr><td>Self-employed, commission or gig income</td><td class=n>9</td></tr><tr><td>Very irregular income or dependents</td><td class=n>12</td></tr></tbody></table>
<h2>What counts as an essential expense</h2><p>Only what you'd keep paying if your income stopped tomorrow: housing, groceries, utilities, transportation, insurance, healthcare and minimum debt payments. Dining out and subscriptions stay out.</p>
<h2>Where to keep it</h2><p>A high-yield savings account or money market account, separate from checking, so it earns something and stays one transfer away.</p>
<h2>Build it faster</h2><ol><li>First milestone: $1,000 or one month of expenses.</li><li>Automate a transfer on payday.</li><li>Send tax refunds, bonuses and the third biweekly paycheck straight to it.</li>
<li>Plan the money in a <a href="/en/zero-based-budget-template/">zero-based budget</a> and keep planned costs in <a href="/en/sinking-funds-tracker/">sinking funds</a>.</li></ol>
<p>For other savings goals use the <a href="/en/tools/savings-goal-calculator/">savings goal calculator</a>; more by profile in <a href="/en/budget-by-situation/emergency-fund/">emergency fund budget</a>.</p>""",
         faq=[Q("How much should an emergency fund be?", "3–6 months of essential expenses with steady income; 9–12 months if you're self-employed or your income varies a lot."),
              Q("Should I pay off debt or build an emergency fund first?", "A common approach: a starter fund of $1,000 or one month, then high-interest debt, then the full fund."),
              Q("Is the calculator free?", "Yes, it runs in your browser and nothing is saved or sent.")]),
]


def path(p):
    return ("/" if p["lang"] == "es" else "/en/") + p["slug"] + "/"


def relacionados(p, P=P):
    li = "".join(f'<li><a href="{path(o)}">{E(o["h1"])}</a></li>' for o in P if o["lang"] == p["lang"] and o is not p)
    t = "Más plantillas y calculadoras gratis" if p["lang"] == "es" else "More free templates and calculators"
    nom, url = HUB[p["lang"]]
    return f'<h2>{t}</h2><ul>{li}<li><a href="{url}">{nom}</a></li></ul>'


def bloque_hub(lang, P=P, tag="t78", t=None):
    t = (t or {"es": "Presupuesto, ahorro y deudas: plantillas gratis", "en": "Budget, savings & debt: free templates"})[lang]
    li = "".join(f'<li><a href="{path(p)}">{E(p["h1"])}</a></li>' for p in P if p["lang"] == lang)
    return f'<section class="alt" data-{tag}><div class="wrap"><h2 class="center">{t}</h2><ul>{li}</ul></div></section>'


def construir(B, P=P, tag="t78", CALC=CALC, CALC_JS=CALC_JS, titulo_hub=None):
    hechos = []
    for p in P:
        lang, es, pth = p["lang"], p["lang"] == "es", path(p)
        home, U = ("/" if es else "/en/"), B.I.UI[lang]
        hub = HUB[lang]
        sch = [{"@context": "https://schema.org", "@type": "Article", "headline": p["h1"], "description": p["desc"], "inLanguage": lang,
                "image": [B.SITE + "/img/og-presupuesto.jpg"], "datePublished": p.get("fecha", FECHA), "dateModified": p.get("fecha", FECHA),
                "author": {"@type": "Organization", "name": B.MARCA}, "publisher": {"@type": "Organization", "name": B.MARCA, "logo": {"@type": "ImageObject", "url": B.SITE + "/favicon.svg"}},
                "mainEntityOfPage": B.SITE + pth}, B.faq_ld(p["faq"]), B.crumbs_ld([(B.MARCA, home), hub, (p["h1"], pth)])]
        if p.get("calc"):
            cta = f'<a class="btn big" href="#calc-fe">{p.get("cta_calc") or ("Calcular mi fondo" if es else "Calculate my fund")} <span class="arr">↓</span></a>'
            recurso = f'<section class="tool-sec" id="calc"><div class="wrap">{CALC[lang]}</div></section>'
            js = CALC_JS
            sch.append({"@context": "https://schema.org", "@type": "WebApplication", "name": p["h1"], "applicationCategory": "FinanceApplication", "operatingSystem": "Any",
                        "url": B.SITE + pth, "inLanguage": lang, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}})
        else:
            fn, nom, mime = p["archivo"]
            furl = "/descargas/" + fn
            sch.append({"@context": "https://schema.org", "@type": "DigitalDocument", "name": nom, "description": p["desc"], "inLanguage": lang, "url": B.SITE + furl,
                        "encodingFormat": mime, "isAccessibleForFree": True, "publisher": {"@type": "Organization", "name": B.MARCA, "url": B.SITE + "/"}})
            ext = fn.rsplit(".", 1)[1]
            cta = f'<a class="btn big" href="{furl}" download data-dl="{tag}-{p["slug"]}">{"Descargar gratis" if es else "Download free"} (.{ext}) <span class="arr">↓</span></a>'
            nota = p.get("nota") or ("Sin registro · Excel, Google Sheets y LibreOffice · cualquier moneda" if es else "No sign-up · Excel, Google Sheets & LibreOffice · any currency") if ext == "xlsx" \
                else (p.get("nota") or "No sign-up · US Letter / A4 · 13 pages")
            recurso = f'<section class="alt" id="descarga"><div class="wrap center"><h2>{E(nom)}</h2><p class="sub">{nota}</p><p>{cta}</p></div></section>'
            js = ""
        alt = {lang: pth}
        h = B.head(lang, p["title"], p["desc"], pth, "og-presupuesto.jpg", "t-fin", sch, alt, og_type="article", tools_css=True)
        h += B.header(lang, alt)
        upd = p.get("upd") or ("Actualizado el 18 de diciembre de 2026" if es else "Updated December 18, 2026")
        compra = t77.linea(p["prod"], lang)
        h += f"""<main><section class="hero"><span class="blob a"></span><span class="blob b"></span><div class="wrap" style="grid-template-columns:1fr">
<div><div class="crumbs"><a href="{home}">{U['home_name']}</a> › <a href="{hub[1]}">{hub[0]}</a></div><h1>{E(p['h1'])}</h1><p class="lead">{E(p['lead'])}</p>{compra}
<div class="cta-row">{cta}</div><p style="margin-top:12px;font-size:.85rem;opacity:.8">{upd}</p></div></div></section>
{recurso}
<section><div class="wrap"><article class="art">{p['cuerpo']}</article></div></section>
<section class="alt"><div class="wrap"><article class="art"><h2>{U['k_faq']}</h2><div class="faq">{B.faq_html(p['faq'])}</div>{compra}{relacionados(p, P)}</article></div></section></main>"""
        h += B.footer(lang) + js
        B.URLS.append((pth, "0.8", alt))
        hechos.append(B.write(pth, h))
    # enlazado desde los hubs de descargas gratis (T60) y guías
    for lang in ("es", "en"):
        f = os.path.join(B.RAIZ, HUB[lang][1].strip("/"), "index.html")
        s = open(f, encoding="utf-8").read()
        if f"data-{tag}" not in s:
            s = s.replace("</main>", bloque_hub(lang, P, tag, titulo_hub) + "</main>", 1)
            open(f, "w", encoding="utf-8").write(s)
    return hechos
