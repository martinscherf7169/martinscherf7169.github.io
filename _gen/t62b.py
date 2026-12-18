"""T62b: 6 long tail de finanzas en pareja (ES + EN, con hreflang), elegidos con Google Autocomplete (17/12/2026).
Cada página: calculadora gratis embebida (assets/pareja.js) o descarga gratis real (/descargas/, la genera _gen/t62b_archivos.py),
schema Article + FAQ + breadcrumb (+ DigitalDocument), CTA al checkout de Finanzas en pareja 2027. Llamado desde t62.construir()."""
import t62 as T

FECHA = "2026-12-17"
ARCH = {"pres": {"es": ("presupuesto-de-pareja-2027.xlsx", "Plantilla de presupuesto de pareja (Excel)"), "en": ("couples-budget-template-2027.xlsx", "Couples budget template (Excel)")},
        "reg": {"es": ("gastos-en-pareja-quien-pago.xlsx", "Planilla de gastos en pareja: quién pagó (Excel)"), "en": ("split-expenses-with-partner.xlsx", "Split expenses with partner spreadsheet (Excel)")}}

P = [
    dict(key="cuenta", rec="calc", es=dict(
        slug="cuenta-conjunta-o-separada-pareja",
        title="¿Cuenta conjunta o separada en pareja? Pros, contras y el sistema mixto",
        desc="Cuenta conjunta o separada en pareja: cuándo conviene cada una, el sistema mixto (lo tuyo, lo mío y lo nuestro) y cuánto transferir cada uno, con calculadora gratis.",
        h1="Cuenta conjunta o separada en pareja: cuál conviene",
        lead="No hay una respuesta única, pero sí una que evita la mayoría de las peleas: una cuenta común sólo para lo compartido y una personal para cada uno. Acá van los tres sistemas comparados y cómo calcular cuánto pone cada uno.",
        cuerpo="""<h2>Las 3 opciones, comparadas</h2>
<table><thead><tr><th>Sistema</th><th>Funciona bien si…</th><th>El riesgo</th></tr></thead><tbody>
<tr><td><b>Todo separado</b></td><td>Recién empiezan a convivir o ganan muy parecido.</td><td>Cada gasto común se transforma en una cuenta a dividir; a fin de mes nadie sabe quién debe qué.</td></tr>
<tr><td><b>Todo junto</b></td><td>Tienen metas grandes comunes (casa, hijos) y mucha confianza.</td><td>Cada compra personal se discute; el que gana menos puede sentir que pide permiso.</td></tr>
<tr><td><b>Mixto: lo tuyo, lo mío y lo nuestro</b></td><td>Casi siempre.</td><td>Hay que acordar cuánto transfiere cada uno y revisarlo cuando cambian los ingresos.</td></tr></tbody></table>
<h2>Cómo funciona el sistema mixto</h2><ol><li>Abren una <b>cuenta común</b> (puede ser una cuenta conjunta en el banco o una billetera virtual de uno de los dos usada sólo para esto).</li>
<li>Suman los gastos fijos compartidos del mes: alquiler, expensas, servicios, súper, ahorro común.</li>
<li>Deciden cuánto pone cada uno: mitad y mitad o <a href="/gastos-proporcionales-en-pareja/">proporcional al ingreso</a>.</li>
<li>El día de cobro cada uno transfiere su parte. Todo lo compartido sale de esa cuenta.</li>
<li>Lo que queda en la cuenta personal de cada uno es de cada uno: no se explica ni se pide permiso.</li></ol>
<p>Ejemplo: gastos comunes de $1.300.000, ingresos de $1.400.000 y $900.000. Proporcional, una persona transfiere $791.304 y la otra $508.696, y a las dos les queda el 43 % de su sueldo. Probalo con sus números en la calculadora de abajo.</p>
<h2>Cuenta conjunta en el banco: qué tener en cuenta</h2><ul><li><b>Titularidad:</b> en una cuenta "a la orden recíproca" cualquiera de los dos puede retirar todo el saldo sin la firma del otro. Es práctica, pero exige confianza.</li>
<li><b>Si se separan:</b> el saldo se presume de ambos por partes iguales salvo prueba en contrario. Por eso conviene que la cuenta común tenga sólo el dinero del mes, no los ahorros de cada uno.</li>
<li><b>Alternativa sin trámites:</b> una tarjeta adicional o una billetera virtual compartida sólo para gastos comunes, más un registro de quién puso qué.</li></ul>
<h2>Señales de que tienen que cambiar de sistema</h2><ul><li>Uno de los dos termina el mes sin plata para sí mismo y el otro ahorra mucho.</li><li>Discuten seguido por compras chicas.</li><li>Cambió algo grande: un sueldo, un hijo, una mudanza, una deuda.</li></ul>""",
        faq=[("¿Es mejor tener cuenta conjunta o separada en pareja?", "Para la mayoría de las parejas, lo mejor es combinar: una cuenta común para los gastos compartidos y una cuenta personal para cada uno. Así se cubre lo común sin perder autonomía."),
             ("¿Cuánto tiene que poner cada uno en la cuenta común?", "Mitad y mitad si ganan parecido; si no, proporcional al ingreso: el ingreso de cada uno dividido el total de los dos es el porcentaje que pone. La calculadora de esta página lo hace por ustedes."),
             ("¿Qué pasa con la cuenta conjunta si nos separamos?", "En general el saldo se considera de ambos por partes iguales. Por eso conviene dejar en la cuenta común sólo lo necesario para los gastos del mes. Para casos concretos, consulta a un abogado o a tu banco.")]),
        en=dict(
        slug="joint-or-separate-bank-accounts-couples",
        title="Joint or Separate Bank Accounts as a Couple? Pros, Cons and the Hybrid Setup",
        desc="Joint account or separate accounts as a couple: when each works, the hybrid 'yours, mine and ours' setup and how much each partner should transfer, with a free calculator.",
        h1="Joint or separate bank accounts as a couple: which is better?",
        lead="There's no single right answer, but one setup prevents most money fights: a joint account just for shared bills and a personal account for each of you. Here are the three options compared, and how to work out what each partner puts in.",
        cuerpo="""<h2>The 3 options compared</h2>
<table><thead><tr><th>Setup</th><th>Works well when…</th><th>The risk</th></tr></thead><tbody>
<tr><td><b>Fully separate</b></td><td>You've just moved in together or earn about the same.</td><td>Every shared cost becomes an IOU; by month-end nobody knows who owes whom.</td></tr>
<tr><td><b>Fully joint</b></td><td>You share big goals (house, kids) and a lot of trust.</td><td>Every personal purchase is up for debate; the lower earner can feel like they're asking permission.</td></tr>
<tr><td><b>Hybrid: yours, mine and ours</b></td><td>Almost always.</td><td>You need to agree what each partner transfers and revisit it when incomes change.</td></tr></tbody></table>
<h2>How the hybrid setup works</h2><ol><li>Open a <b>joint account</b> (a joint checking account, or one partner's spare account used only for this).</li>
<li>Add up the shared monthly costs: rent or mortgage, utilities, groceries, joint savings.</li>
<li>Decide each partner's share: 50/50 or <a href="/en/how-to-split-bills-based-on-income/">proportional to income</a>.</li>
<li>On payday each partner transfers their share. All shared bills come out of that account.</li>
<li>What stays in each personal account is that person's to spend, no explanations needed.</li></ol>
<p>Example: $3,180 of shared bills, take-home pay of $5,200 and $3,400. Split by income, one partner transfers $1,923 and the other $1,257, and both keep 63% of their pay. Try your own numbers in the calculator below.</p>
<h2>Joint bank accounts: what to know</h2><ul><li><b>Equal access:</b> in most joint accounts either owner can withdraw the full balance. Convenient, but it takes trust.</li>
<li><b>If you split up:</b> the balance is usually treated as belonging to both of you. Keep only the month's shared money there, not each partner's savings.</li>
<li><b>Credit scores:</b> a joint checking account doesn't merge your credit reports; joint loans and co-signed credit cards do.</li>
<li><b>No-paperwork option:</b> a shared card or payment app used only for joint costs, plus a log of who put in what.</li></ul>
<h2>Signs you need to switch setups</h2><ul><li>One partner ends every month broke while the other saves a lot.</li><li>You argue often about small purchases.</li><li>Something big changed: a salary, a baby, a move, new debt.</li></ul>""",
        faq=[("Should couples have joint or separate accounts?", "For most couples the best answer is both: a joint account for shared bills and a personal account each. You cover shared costs without giving up independence."),
             ("How much should each partner put in the joint account?", "50/50 if you earn about the same; otherwise proportional to income: each partner's income divided by your combined income is their share. The calculator on this page does it for you."),
             ("What happens to a joint account if we break up?", "Typically the balance is treated as jointly owned. That's why it's smart to keep only what you need for the month's shared bills in it. For your specific case, ask your bank or a lawyer.")])),

    dict(key="proporcional", rec="calc", es=dict(
        slug="gastos-proporcionales-en-pareja",
        title="Gastos proporcionales en pareja: cómo dividir si uno gana más (con %)",
        desc="Cómo dividir los gastos en pareja proporcional al sueldo cuando uno gana más: la fórmula del porcentaje, un ejemplo con números y una calculadora gratis.",
        h1="Gastos proporcionales en pareja: cómo dividir si uno gana más",
        lead="Si uno gana el doble que el otro, pagar mitad y mitad deja a uno con mucho menos margen. Dividir en proporción al ingreso hace que los dos aporten el mismo porcentaje de su sueldo. Así se calcula.",
        cuerpo="""<h2>La fórmula del porcentaje</h2><p><b>% que pone cada uno = su ingreso ÷ (ingreso de los dos)</b>. Después, ese porcentaje se aplica al total de gastos comunes.</p>
<h2>Ejemplo: uno gana el doble</h2><p>Lucía cobra $2.000.000 y Tomás $1.000.000. Juntos ganan $3.000.000, así que Lucía pone el 66,7 % y Tomás el 33,3 %. Sus gastos comunes son $1.200.000.</p>
<table><thead><tr><th></th><th class=n>Lucía</th><th class=n>Tomás</th></tr></thead><tbody>
<tr><td>Ingreso neto</td><td class=n>$2.000.000</td><td class=n>$1.000.000</td></tr>
<tr><td>Pone, proporcional (66,7 / 33,3)</td><td class=n>$800.000</td><td class=n>$400.000</td></tr>
<tr><td>Le queda, proporcional</td><td class=n>$1.200.000 (60 %)</td><td class=n>$600.000 (60 %)</td></tr>
<tr><td>Pone, mitad y mitad</td><td class=n>$600.000</td><td class=n>$600.000</td></tr>
<tr><td>Le queda, mitad y mitad</td><td class=n>$1.400.000 (70 %)</td><td class=n>$400.000 (40 %)</td></tr></tbody></table>
<p>Con mitad y mitad, Tomás usa el 60 % de su sueldo en gastos comunes y Lucía sólo el 30 %. Con el reparto proporcional, los dos usan el 40 % y les queda el 60 %.</p>
<h2>Qué ingreso usar</h2><ul><li><b>El neto</b>, lo que cobran en mano después de impuestos y aportes.</li><li>Si alguno cobra variable (freelance, comisiones), usen el promedio de los últimos 3 a 6 meses y revisen cada trimestre.</li><li>Aguinaldo o bonos: o los suman prorrateados, o los dejan fuera y los usan para metas comunes con el mismo porcentaje.</li></ul>
<h2>¿Proporcional a todo o sólo a algunos gastos?</h2><p>Muchas parejas hacen un híbrido: vivienda y servicios proporcional, y salidas o vacaciones mitad y mitad. También sirve <a href="/gastos-equitativos-en-pareja/">dividir para que a los dos les quede lo mismo</a> cuando la diferencia de sueldos es muy grande.</p>
<h2>Cuándo recalcular</h2><p>Cada vez que cambia un sueldo (aumento, cambio de trabajo, licencia) o al menos dos veces al año. Con inflación alta, conviene recalcular el porcentaje cada vez que actualizan los sueldos.</p>""",
        faq=[("¿Cómo se calculan los gastos proporcionales en pareja?", "Se divide el ingreso de cada uno por la suma de los dos ingresos. Ese porcentaje es lo que pone cada uno del total de gastos comunes. Con $2.000.000 y $1.000.000, uno pone el 66,7 % y el otro el 33,3 %."),
             ("¿Es justo pagar mitad y mitad si uno gana más?", "Puede serlo si la diferencia es chica. Si es grande, el que gana menos usa una parte mucho mayor de su sueldo y se queda sin margen; por eso muchas parejas eligen el reparto proporcional."),
             ("¿Se usa el sueldo bruto o el neto?", "El neto: lo que efectivamente cobra cada uno. Es lo que hay disponible para pagar los gastos.")]),
        en=dict(
        slug="how-to-split-bills-based-on-income",
        title="How to Split Bills With Your Partner Based on Income (Formula + Calculator)",
        desc="How to split bills with your partner based on income: the percentage formula, a worked example where one partner earns twice as much, and a free calculator.",
        h1="How to split bills with your partner based on income",
        lead="If one partner earns twice as much, splitting bills 50/50 leaves the other with far less breathing room. Splitting in proportion to income means you both pay the same percentage of your pay. Here's how to work it out.",
        cuerpo="""<h2>The formula</h2><p><b>Each partner's share = their income ÷ your combined income</b>. Apply that percentage to your total shared bills.</p>
<h2>Example: one partner earns twice as much</h2><p>Olivia takes home $6,000 a month and Sam $3,000. Together that's $9,000, so Olivia pays 66.7% and Sam 33.3%. Their shared bills are $3,600.</p>
<table><thead><tr><th></th><th class=n>Olivia</th><th class=n>Sam</th></tr></thead><tbody>
<tr><td>Take-home pay</td><td class=n>$6,000</td><td class=n>$3,000</td></tr>
<tr><td>Pays, proportional (66.7 / 33.3)</td><td class=n>$2,400</td><td class=n>$1,200</td></tr>
<tr><td>Has left, proportional</td><td class=n>$3,600 (60%)</td><td class=n>$1,800 (60%)</td></tr>
<tr><td>Pays, 50/50</td><td class=n>$1,800</td><td class=n>$1,800</td></tr>
<tr><td>Has left, 50/50</td><td class=n>$4,200 (70%)</td><td class=n>$1,200 (40%)</td></tr></tbody></table>
<p>With 50/50, Sam spends 60% of his pay on shared bills and Olivia just 30%. With a proportional split, both spend 40% and keep 60%.</p>
<h2>Which income to use</h2><ul><li><b>Take-home pay</b>, after taxes, retirement contributions and benefits.</li><li>Irregular income (freelance, commission, tips): use the average of the last 3–6 months and revisit every quarter.</li><li>Bonuses and tax refunds: either spread them over the year or leave them out and put them toward joint goals using the same percentage.</li></ul>
<h2>Proportional for everything, or just some bills?</h2><p>Many couples go hybrid: housing and utilities split by income, dates and trips 50/50. If the income gap is very large, consider <a href="/en/fair-way-to-split-household-bills/">splitting so you both keep the same amount</a>.</p>
<h2>If one partner owns the home</h2><p>A common approach: the non-owner pays their proportional share of what an equivalent rent would cost (not the mortgage principal, which builds the owner's equity), plus their share of utilities and groceries. Write it down so it's clear what that money does and doesn't buy.</p>
<h2>When to recalculate</h2><p>Whenever a paycheck changes (raise, new job, parental leave) and at least twice a year.</p>""",
        faq=[("How do you split bills based on income?", "Divide each partner's take-home pay by your combined pay. That percentage is each person's share of the shared bills. With $6,000 and $3,000, one partner pays 66.7% and the other 33.3%."),
             ("Is 50/50 fair if one partner earns more?", "It can be if the gap is small. If it's large, the lower earner spends a much bigger share of their pay and has little left, which is why many couples split proportionally."),
             ("Should we use gross or net income?", "Net (take-home) pay: it's the money actually available to pay the bills.")])),

    dict(key="plantilla", rec="pres", es=dict(
        slug="plantilla-presupuesto-de-pareja-excel",
        title="Plantilla de presupuesto de pareja en Excel gratis (2027)",
        desc="Descarga gratis una plantilla de presupuesto de pareja en Excel: ingresos de los dos, reparto proporcional o mitad y mitad, presupuesto vs gastado y cuánto le queda a cada uno.",
        h1="Plantilla de presupuesto de pareja en Excel (gratis)",
        lead="Una planilla simple para armar el presupuesto mensual de los dos: cargan ingresos y gastos comunes y calcula sola cuánto pone cada uno y cuánto le queda. Funciona en Excel, Google Sheets y LibreOffice.",
        cuerpo="""<h2>Qué trae la plantilla gratis</h2><ul><li><b>Ingresos de los dos</b> y el porcentaje que pone cada uno, calculado solo.</li>
<li><b>Modo P o M:</b> escribes P para dividir proporcional al ingreso o M para mitad y mitad, y todas las filas se recalculan.</li>
<li><b>10 categorías de gastos comunes</b> con lo que pone cada uno, para editar a gusto.</li>
<li><b>Presupuesto vs gastado real</b> con la diferencia por categoría.</li>
<li><b>Cuánto le queda a cada uno</b> para gastos personales, en plata y en % de su sueldo.</li></ul>
<h2>Cómo armar el presupuesto de pareja en 4 pasos</h2><ol><li><b>Ingresos:</b> pongan el sueldo neto de cada uno (si es variable, el promedio de 3 meses).</li>
<li><b>Gastos comunes:</b> empiecen por los fijos (alquiler, expensas, servicios, internet) y después los variables (súper, transporte, salidas). Usen el resumen de la tarjeta y del banco del mes pasado para no inventar números.</li>
<li><b>Ahorro común como gasto fijo:</b> si quieren juntar para vacaciones o un fondo de emergencia, pónganlo como una categoría más. Lo que no se presupuesta, no se ahorra.</li>
<li><b>Fin de mes:</b> completen la columna "Gastado real" y miren dónde se pasaron. Ajusten el presupuesto del mes siguiente.</li></ol>
<h2>Cuánto destinar a cada categoría</h2><p>Una referencia útil es la regla 50/30/20 aplicada a los ingresos de los dos: hasta 50 % a necesidades (vivienda, súper, servicios), 30 % a gustos y 20 % a ahorro o deudas. Pueden probarla con la <a href="/herramientas/calculadora-regla-50-30-20/">calculadora 50/30/20</a>. Si la vivienda sola pasa el 40 %, el ajuste viene por ahí y no por los gastos chicos.</p>
<h2>Gratis vs completa</h2><p>La plantilla gratis es el presupuesto de un mes. La versión completa, Finanzas en pareja 2027, suma el registro de cada gasto con quién lo pagó, el cálculo automático de quién le debe a quién, los 12 meses, metas de ahorro juntos, un tablero con gráfico y el PDF del acuerdo de pareja.</p>""",
        faq=[("¿La plantilla de presupuesto de pareja es gratis de verdad?", "Sí. Se descarga directo, sin registrarte ni dejar tu email. Es un archivo .xlsx que puedes usar y modificar."),
             ("¿Sirve para Google Sheets?", "Sí. Subila a Google Drive y ábrela con Google Sheets: las fórmulas funcionan igual. Así la pueden editar los dos desde el celular."),
             ("¿Sirve en cualquier moneda?", "Sí. Los montos son números sin símbolo de moneda; carga pesos, dólares, euros o la que usen.")]),
        en=dict(
        slug="couples-budget-template-free",
        title="Free Couples Budget Template (Excel & Google Sheets) 2027",
        desc="Free couples budget template for Excel and Google Sheets: both incomes, proportional or 50/50 split, budget vs actual and what each partner has left. Instant download, no sign-up.",
        h1="Free couples budget template (Excel & Google Sheets)",
        lead="A simple spreadsheet to build your monthly budget together: enter both incomes and your shared bills, and it works out what each partner pays and keeps. Works in Excel, Google Sheets and LibreOffice.",
        cuerpo="""<h2>What's in the free template</h2><ul><li><b>Both incomes</b> and each partner's percentage, calculated for you.</li>
<li><b>Mode P or H:</b> type P to split proportionally to income or H for half and half, and every row recalculates.</li>
<li><b>10 shared expense categories</b> with each partner's share, fully editable.</li>
<li><b>Budget vs actual</b> with the difference per category.</li>
<li><b>What each partner has left</b> for personal spending, in money and as a % of their pay.</li></ul>
<h2>How to set up a couples budget in 4 steps</h2><ol><li><b>Income:</b> enter each partner's take-home pay (for irregular income, a 3-month average).</li>
<li><b>Shared bills:</b> start with fixed costs (rent or mortgage, utilities, internet, insurance), then variable ones (groceries, gas, dining out). Use last month's bank and card statements instead of guessing.</li>
<li><b>Joint savings as a bill:</b> if you're saving for a trip or an emergency fund, give it its own line. What isn't budgeted doesn't get saved.</li>
<li><b>Month-end check-in:</b> fill in the "Actual spent" column, see where you went over and adjust next month's numbers.</li></ol>
<h2>How much for each category</h2><p>A handy benchmark is the 50/30/20 rule applied to your combined income: up to 50% for needs (housing, groceries, utilities), 30% for wants and 20% for savings or debt. Try it with the <a href="/en/tools/50-30-20-budget-calculator/">50/30/20 calculator</a>. If housing alone is over 40%, that's where the fix is, not the small stuff.</p>
<h2>Google Sheets tip</h2><p>Upload the file to Google Drive, open it with Google Sheets and share it with your partner. You can both update "Actual spent" from your phones during the month.</p>
<h2>Free vs full version</h2><p>The free template covers one month's budget. The full Couple Finances 2027 spreadsheet adds an expense log with who paid, automatic who-owes-whom, all 12 months, joint savings goals, a dashboard with a chart and a printable couple money agreement.</p>""",
        faq=[("Is the couples budget template really free?", "Yes. It downloads directly, with no sign-up or email required. It's a regular .xlsx file you can use and edit."),
             ("Does it work in Google Sheets?", "Yes. Upload it to Google Drive and open it with Google Sheets; the formulas work the same. Then you can both edit it from your phones."),
             ("Does it work in any currency?", "Yes. Amounts are plain numbers with no currency symbol: use dollars, pounds, euros or anything else.")])),

    dict(key="registro", rec="reg", es=dict(
        slug="dividir-gastos-en-pareja-excel",
        title="Dividir gastos en pareja en Excel: planilla gratis de quién pagó y quién debe",
        desc="Planilla de Excel gratis para dividir gastos en pareja: anotas cada gasto y quién lo pagó, y calcula sola quién le debe a quién y cuánto transferir para quedar a mano.",
        h1="Dividir gastos en pareja en Excel: quién pagó y quién debe",
        lead="El problema no es acordar el porcentaje: es que en el mes uno paga el súper, el otro la luz, alguien paga una cena… Esta planilla gratis registra cada gasto y les dice quién le transfiere cuánto a quién para quedar a mano.",
        cuerpo="""<h2>Cómo funciona la planilla</h2><ol><li>Cada vez que alguien paga un gasto común, carga una fila: fecha, gasto, monto y <b>quién pagó</b>.</li>
<li>En "% que le toca a persona 1" ponen cómo se divide ese gasto: 50 si es mitad y mitad, 60 si dividen proporcional 60/40, 100 si es sólo de esa persona.</li>
<li>La planilla calcula cuánto le tocaba pagar a cada uno, cuánto pagó realmente y el <b>saldo</b>.</li>
<li>Al final del mes, la celda "Para quedar a mano" dice algo como <i>"Sofi le transfiere a Martín 366.200"</i>. Hacen esa transferencia y empiezan de cero.</li></ol>
<h2>Ejemplo</h2><table><thead><tr><th>Gasto</th><th class=n>Monto</th><th>Pagó</th><th class=n>% persona 1</th></tr></thead><tbody>
<tr><td>Supermercado</td><td class=n>$85.000</td><td>Sofi</td><td class=n>60</td></tr><tr><td>Alquiler</td><td class=n>$650.000</td><td>Martín</td><td class=n>60</td></tr>
<tr><td>Luz</td><td class=n>$32.000</td><td>Sofi</td><td class=n>60</td></tr><tr><td>Cena</td><td class=n>$46.000</td><td>Martín</td><td class=n>50</td></tr></tbody></table>
<p>Sofi pagó $117.000 pero le tocaban $483.200; Martín pagó $696.000 y le tocaban $329.800. Resultado: Sofi le transfiere $366.200 a Martín y quedan a mano.</p>
<h2>Por qué en Excel y no en una app</h2><ul><li>No hace falta que los dos instalen nada ni crear cuentas.</li><li>Los datos son suyos: el archivo está en su computadora o en su Google Drive.</li><li>Pueden cambiar cualquier fórmula, sumar columnas o categorías.</li><li>En Google Sheets la comparten y cargan gastos desde el celular.</li></ul>
<h2>Consejos para que no se abandone</h2><ul><li>Carguen el gasto en el momento, o junten los tickets en una foto y cárguenlos el domingo.</li><li>Liquiden siempre el mismo día (por ejemplo, el día de cobro).</li><li>Los gastos personales no van: sólo lo compartido.</li></ul>
<p>¿Todavía no saben qué porcentaje usar? Calcúlenlo con la <a href="/herramientas/calculadora-gastos-en-pareja/">calculadora de gastos en pareja</a>.</p>""",
        faq=[("¿Cómo se calcula quién le debe a quién en pareja?", "Se suma lo que pagó cada uno y se le resta lo que le tocaba pagar según el porcentaje acordado. El que tiene saldo negativo le transfiere esa diferencia al otro."),
             ("¿Puedo usar porcentajes distintos para cada gasto?", "Sí. Cada fila tiene su propio porcentaje: por ejemplo, alquiler 60/40, salidas 50/50 y un regalo para la familia de uno 100 %."),
             ("¿Cuántos gastos entran?", "La planilla gratis trae 60 filas, suficiente para un mes. La versión completa tiene el registro de todo el año con resumen mensual.")]),
        en=dict(
        slug="split-expenses-with-partner-spreadsheet",
        title="Split Expenses With Your Partner: Free Spreadsheet (Who Paid, Who Owes)",
        desc="Free spreadsheet to split expenses with your partner: log each expense and who paid, and it works out who owes whom and how much to transfer to settle up. Excel & Google Sheets.",
        h1="Split expenses with your partner: free who-owes-whom spreadsheet",
        lead="Agreeing on a split is the easy part. The hard part is that one partner buys groceries, the other pays the power bill, someone covers dinner… This free spreadsheet logs every shared expense and tells you exactly who pays whom to settle up.",
        cuerpo="""<h2>How the spreadsheet works</h2><ol><li>Whenever one of you pays a shared expense, add a row: date, expense, amount and <b>who paid</b>.</li>
<li>In "% owed by partner 1" enter how that expense is split: 50 for half and half, 60 for a 60/40 income split, 100 if it's only theirs.</li>
<li>The sheet works out each partner's fair share, what they actually paid and the <b>balance</b>.</li>
<li>At month-end the "To settle up" cell says something like <i>"Emma pays Jake 1,086.80"</i>. Make that one transfer and start fresh.</li></ol>
<h2>Example</h2><table><thead><tr><th>Expense</th><th class=n>Amount</th><th>Paid by</th><th class=n>% partner 1</th></tr></thead><tbody>
<tr><td>Groceries</td><td class=n>$142</td><td>Emma</td><td class=n>60</td></tr><tr><td>Rent</td><td class=n>$1,900</td><td>Jake</td><td class=n>60</td></tr>
<tr><td>Power bill</td><td class=n>$96</td><td>Emma</td><td class=n>60</td></tr><tr><td>Dinner out</td><td class=n>$84</td><td>Jake</td><td class=n>50</td></tr></tbody></table>
<p>Emma paid $238 but her share was $1,324.80; Jake paid $1,984 and his share was $897.20. Result: Emma sends Jake $1,086.80 and you're square.</p>
<h2>Why a spreadsheet instead of an app</h2><ul><li>No accounts, no installs, no subscription.</li><li>Your data stays yours: the file lives on your computer or your Google Drive.</li><li>Change any formula, add columns or categories.</li><li>In Google Sheets you can share it and log expenses from your phones.</li></ul>
<h2>Tips so you actually keep it up</h2><ul><li>Log expenses right away, or snap receipts and enter them on Sunday.</li><li>Settle up on the same day every month (payday works well).</li><li>Only shared costs go in, never personal ones.</li></ul>
<p>Not sure what percentage to use? Work it out with the <a href="/en/tools/split-expenses-couple-calculator/">couple expense split calculator</a>.</p>""",
        faq=[("How do you work out who owes whom as a couple?", "Add up what each partner paid and subtract what their share should have been under your agreed split. Whoever has a negative balance transfers that amount to the other."),
             ("Can I use a different split for each expense?", "Yes. Every row has its own percentage: for example rent 60/40, dates 50/50 and a gift for one partner's family 100%."),
             ("How many expenses does it hold?", "The free spreadsheet has 60 rows, plenty for a month. The full version logs the whole year with a monthly summary.")])),

    dict(key="charla", rec="calc", es=dict(
        slug="como-hablar-de-dinero-con-tu-pareja",
        title="Cómo hablar de dinero con tu pareja: guía, preguntas y cómo empezar",
        desc="Cómo hablar de dinero con tu pareja sin pelear: cuándo y cómo empezar la charla, 10 preguntas para hacerse, errores comunes y una calculadora gratis para decidir cuánto pone cada uno.",
        h1="Cómo hablar de dinero con tu pareja (sin terminar peleando)",
        lead="La plata es uno de los temas que más discusiones genera en una pareja, y casi siempre por no hablarlo a tiempo. Esta guía les da un orden para la charla, las preguntas clave y una calculadora para salir con un número acordado.",
        cuerpo="""<h2>Antes de la charla</h2><ul><li><b>Elijan el momento:</b> un día tranquilo, sin apuro y nunca en medio de una discusión ni justo después de un gasto grande.</li>
<li><b>Avisen el tema:</b> "¿El domingo nos sentamos a ver cómo organizamos la plata?" evita que el otro se sienta emboscado.</li>
<li><b>Traigan números:</b> sueldo neto, gastos fijos, deudas y ahorros de cada uno. Sin números la charla es de sensaciones.</li></ul>
<h2>10 preguntas para hacerse</h2><ol><li>¿Cuánto gana cada uno y qué tan estable es ese ingreso?</li><li>¿Qué deudas tiene cada uno (tarjetas, préstamos, cuotas)?</li><li>¿Qué gastos son de los dos y cuáles de cada uno?</li><li>¿Mitad y mitad o proporcional al ingreso?</li><li>¿Cuenta común, cuentas separadas o las dos?</li><li>¿A partir de qué monto consultamos antes de comprar algo?</li><li>¿Cuánto queremos ahorrar por mes y para qué?</li><li>¿Cómo ayudamos a nuestras familias, si lo hacemos?</li><li>¿Qué pasa si uno se queda sin trabajo?</li><li>¿Cada cuánto revisamos todo esto?</li></ol>
<h2>Cómo hablar para que no termine en pelea</h2><ul><li>Hablen de <b>objetivos</b> ("quiero que podamos irnos de vacaciones en julio") antes que de culpas ("gastas mucho en delivery").</li>
<li>Pregunten qué significaba la plata en la casa de cada uno: el que creció con escasez suele necesitar más colchón.</li>
<li>Prueben juntos los números en la calculadora de abajo: el debate deja de ser "vos contra mí" y pasa a ser "nosotros contra la planilla".</li>
<li>No intenten resolver todo en una charla. Acuerden lo básico y pongan fecha para la próxima.</li></ul>
<h2>Cerrar con un acuerdo escrito</h2><p>Al final anoten: qué gastos son comunes, cuánto pone cada uno (en % o en monto), dónde va ese dinero, el monto a partir del cual se consulta y cuándo revisan. Una nota en el celular alcanza; Finanzas en pareja 2027 trae un PDF de acuerdo para completar juntos.</p>
<h2>Si recién se van a vivir juntos</h2><p>Es el mejor momento: todavía no hay costumbres armadas. Antes de firmar el alquiler, definan cuánto pueden pagar de alquiler entre los dos (idealmente no más de 30 % a 35 % de los ingresos sumados) y cómo dividen los gastos de la mudanza.</p>""",
        faq=[("¿Cuándo es el mejor momento para hablar de dinero en pareja?", "Antes de irse a vivir juntos o de compartir gastos grandes, y siempre en un momento tranquilo, no en medio de una discusión. Después, una revisión breve cada mes o cada pocos meses."),
             ("¿Qué hago si mi pareja no quiere hablar de plata?", "Empiecen por un objetivo concreto y positivo (un viaje, mudarse) en lugar de los problemas, traigan números y propongan una charla corta. Usar juntos una calculadora ayuda a que no se sienta como un reproche."),
             ("¿Hay que contarle a la pareja todas las deudas?", "Si comparten gastos o planes a futuro, sí: las deudas de uno afectan cuánto puede aportar y qué metas son realistas. No significa que el otro tenga que pagarlas.")]),
        en=dict(
        slug="how-to-talk-about-money-with-your-partner",
        title="How to Talk About Money With Your Partner: Questions and a Plan",
        desc="How to talk about money with your partner without fighting: when and how to start, 10 questions to ask each other, common mistakes and a free calculator to agree on who pays what.",
        h1="How to talk about money with your partner (without it turning into a fight)",
        lead="Money is one of the top things couples argue about, usually because they didn't talk about it early enough. This guide gives you an order for the conversation, the key questions and a calculator so you leave with a number you both agree on.",
        cuerpo="""<h2>Before the talk</h2><ul><li><b>Pick your moment:</b> a calm day with time to spare, never mid-argument or right after a big purchase.</li>
<li><b>Give a heads-up:</b> "Can we sit down Sunday and sort out how we handle money?" keeps your partner from feeling ambushed.</li>
<li><b>Bring numbers:</b> take-home pay, fixed bills, debts and savings for each of you. Without numbers it's a conversation about feelings.</li></ul>
<h2>10 questions to ask each other</h2><ol><li>How much do we each earn, and how steady is it?</li><li>What debt do we each have (credit cards, student loans, car loans)?</li><li>Which costs are shared and which are personal?</li><li>50/50 or proportional to income?</li><li>Joint account, separate accounts or both?</li><li>Above what amount do we check in before buying something?</li><li>How much do we want to save each month, and for what?</li><li>Do we help our families financially, and how?</li><li>What happens if one of us loses their job?</li><li>How often do we review all this?</li></ol>
<h2>How to keep it from becoming a fight</h2><ul><li>Talk about <b>goals</b> ("I'd love for us to take a trip in July") before blame ("you spend too much on takeout").</li>
<li>Ask what money meant in each other's home growing up: whoever grew up with scarcity often needs a bigger cushion.</li>
<li>Run the numbers together in the calculator below: it stops being "you vs me" and becomes "us vs the spreadsheet".</li>
<li>Don't try to settle everything in one talk. Agree on the basics and set a date for the next one.</li></ul>
<h2>End with a written agreement</h2><p>Write down which costs are shared, what each partner pays (as a % or an amount), where that money goes, the purchase amount that needs a check-in, and when you'll review. A note on your phone works; Couple Finances 2027 includes a printable couple money agreement to fill in together.</p>
<h2>If you're about to move in together</h2><p>It's the best time: no habits are set yet. Before signing a lease, agree how much rent you can afford together (ideally no more than 30–35% of your combined take-home pay) and how you'll split moving costs.</p>""",
        faq=[("When is the best time to talk about money with your partner?", "Before moving in together or sharing big expenses, and always at a calm moment, not mid-argument. After that, a short check-in monthly or every few months."),
             ("What if my partner doesn't want to talk about money?", "Start with a concrete, positive goal (a trip, moving in) instead of problems, bring numbers and suggest a short conversation. Using a calculator together keeps it from feeling like criticism."),
             ("Should I tell my partner about all my debt?", "If you share expenses or future plans, yes: one partner's debt affects what they can contribute and which goals are realistic. It doesn't mean the other partner has to pay it.")])),

    dict(key="equitativo", rec="calc", es=dict(
        slug="gastos-equitativos-en-pareja",
        title="Gastos equitativos en pareja: 4 formas justas de dividir (con ejemplos)",
        desc="Gastos equitativos en pareja: por qué equitativo no es lo mismo que igual, 4 métodos justos (50/50, proporcional, que a los dos les quede lo mismo e híbrido) con ejemplos y calculadora gratis.",
        h1="Gastos equitativos en pareja: 4 formas justas de dividir",
        lead="Igual no siempre es justo. Equitativo es que el esfuerzo de cada uno sea parecido. Estas son las 4 formas más usadas, con el mismo ejemplo en números para que vean qué cambia en cada una.",
        cuerpo="""<h2>El mismo ejemplo con los 4 métodos</h2><p>Ingresos netos: $2.000.000 y $1.000.000. Gastos comunes: $1.200.000.</p>
<table><thead><tr><th>Método</th><th class=n>Pone A</th><th class=n>Pone B</th><th class=n>Le queda A / B</th></tr></thead><tbody>
<tr><td>1. Mitad y mitad</td><td class=n>$600.000</td><td class=n>$600.000</td><td class=n>$1.400.000 / $400.000</td></tr>
<tr><td>2. Proporcional al ingreso</td><td class=n>$800.000</td><td class=n>$400.000</td><td class=n>$1.200.000 / $600.000</td></tr>
<tr><td>3. Que a los dos les quede lo mismo</td><td class=n>$1.100.000</td><td class=n>$100.000</td><td class=n>$900.000 / $900.000</td></tr>
<tr><td>4. Híbrido (vivienda proporcional, resto 50/50)*</td><td class=n>$700.000</td><td class=n>$500.000</td><td class=n>$1.300.000 / $500.000</td></tr></tbody></table>
<p class=sub>* Con $600.000 de vivienda y servicios y $600.000 de súper y salidas.</p>
<h2>1. Mitad y mitad</h2><p>Lo más simple. Equitativo cuando los ingresos son parecidos (diferencia menor al 20 % o 25 %).</p>
<h2>2. Proporcional al ingreso</h2><p>Cada uno pone el mismo porcentaje de su sueldo. Es el punto medio que eligen la mayoría de las parejas con ingresos distintos. Detalle y fórmula en <a href="/gastos-proporcionales-en-pareja/">gastos proporcionales en pareja</a>.</p>
<h2>3. Que a los dos les quede lo mismo</h2><p>Se suman los ingresos, se restan los gastos comunes y lo que sobra se reparte en partes iguales. Tiene sentido cuando la diferencia de sueldos es muy grande o cuando funcionan como un solo hogar (por ejemplo, con hijos o si uno trabaja menos horas para cuidar).</p>
<h2>4. Híbrido</h2><p>Lo grande y fijo (vivienda, servicios) proporcional; lo cotidiano (súper, salidas) mitad y mitad. Es fácil de llevar si cada uno se encarga de pagar ciertos gastos.</p>
<h2>No todo es plata</h2><p>Si uno aporta menos dinero pero más horas de tareas de la casa, cuidado de hijos o trámites, eso también es aporte. Pónganlo sobre la mesa cuando acuerden el reparto.</p>
<h2>Cómo elegir</h2><ul><li>Prueben los métodos 1, 2 y un porcentaje personalizado en la calculadora de abajo.</li><li>Miren cuánto le queda a cada uno, no sólo cuánto pone.</li><li>Elijan el que a los dos les parezca justo hoy y revísenlo cuando cambien los ingresos.</li></ul>""",
        faq=[("¿Qué significa dividir los gastos de forma equitativa en pareja?", "Que el esfuerzo de cada uno sea parecido en relación a lo que gana, no que pongan exactamente el mismo monto. Si ganan distinto, lo equitativo suele ser el reparto proporcional al ingreso."),
             ("¿Cuál es la forma más justa de dividir gastos si uno gana mucho más?", "Proporcional al ingreso, o directamente que a los dos les quede el mismo monto libre después de los gastos comunes. Depende de cuánto funcionen como un solo hogar."),
             ("¿Cómo se calcula 'que a los dos les quede lo mismo'?", "Ingresos de los dos menos gastos comunes, dividido 2: eso le queda a cada uno. Lo que pone cada uno es su ingreso menos esa cifra. Con $2.000.000 y $1.000.000 y $1.200.000 de gastos, a cada uno le quedan $900.000.")]),
        en=dict(
        slug="fair-way-to-split-household-bills",
        title="Fair Way to Split Household Bills as a Couple: 4 Methods Compared",
        desc="What's a fair way to split household bills with your partner or spouse? Equal isn't always fair: 4 methods (50/50, by income, equal leftover, hybrid) compared with numbers, plus a free calculator.",
        h1="What's a fair way to split household bills as a couple?",
        lead="Equal isn't always fair. Fair means each partner makes a similar effort. Here are the 4 methods couples use most, run on the same example so you can see exactly what changes.",
        cuerpo="""<h2>Same example, 4 methods</h2><p>Take-home pay: $6,000 and $3,000. Shared household bills: $3,600.</p>
<table><thead><tr><th>Method</th><th class=n>A pays</th><th class=n>B pays</th><th class=n>A / B keep</th></tr></thead><tbody>
<tr><td>1. 50/50</td><td class=n>$1,800</td><td class=n>$1,800</td><td class=n>$4,200 / $1,200</td></tr>
<tr><td>2. Proportional to income</td><td class=n>$2,400</td><td class=n>$1,200</td><td class=n>$3,600 / $1,800</td></tr>
<tr><td>3. Equal leftover</td><td class=n>$3,300</td><td class=n>$300</td><td class=n>$2,700 / $2,700</td></tr>
<tr><td>4. Hybrid (housing by income, rest 50/50)*</td><td class=n>$2,100</td><td class=n>$1,500</td><td class=n>$3,900 / $1,500</td></tr></tbody></table>
<p class=sub>* With $1,800 for rent and utilities and $1,800 for groceries and dates.</p>
<h2>1. 50/50</h2><p>The simplest. Fair when your incomes are close (within about 20–25% of each other).</p>
<h2>2. Proportional to income</h2><p>Each partner pays the same percentage of their pay. It's the middle ground most couples with different incomes choose. Formula and details in <a href="/en/how-to-split-bills-based-on-income/">how to split bills based on income</a>.</p>
<h2>3. Equal leftover</h2><p>Add your incomes, subtract shared bills, and split what's left equally. It makes sense with a very large income gap, or when you run as one household (kids, or one partner working fewer hours to handle care).</p>
<h2>4. Hybrid</h2><p>Big fixed costs (housing, utilities) by income; everyday spending (groceries, dates) 50/50. Easy to run if each partner owns paying certain bills.</p>
<h2>Fair isn't only about money</h2><p>If one partner contributes less money but more hours of housework, childcare or life admin, that's a contribution too. Put it on the table when you agree on the split.</p>
<h2>How to choose</h2><ul><li>Try 50/50, proportional and a custom percentage in the calculator below.</li><li>Look at what each partner keeps, not just what they pay.</li><li>Pick the one you both feel is fair today, and revisit it when incomes change.</li></ul>""",
        faq=[("What is a fair way to split bills with a spouse?", "Fair means a similar effort relative to income, not necessarily the same dollar amount. With different incomes, the most common fair method is splitting proportionally to income."),
             ("What's the fairest split if one partner earns a lot more?", "Proportional to income, or an equal-leftover split where you both keep the same amount after shared bills. It depends how much you operate as one household."),
             ("How do you calculate an equal-leftover split?", "Combined income minus shared bills, divided by 2, is what each partner keeps. Each pays their income minus that figure. With $6,000 and $3,000 and $3,600 of bills, each keeps $2,700.")])),
]

REL_T = {"es": ("Más sobre finanzas en pareja", "Guía: cómo dividir gastos en pareja", "Presupuesto en pareja con ejemplo", "Calculadora de gastos en pareja"),
         "en": ("More on couple finances", "Guide: how to split finances as a couple", "Couples budget worked example", "Couple expense split calculator")}
SIT = {"es": "/presupuesto-por-situacion/pareja/", "en": "/en/budget-by-situation/couples/"}


def path(p, lang):
    return ("/" if lang == "es" else "/en/") + p[lang]["slug"] + "/"


def relacionados(lang, actual):
    t = REL_T[lang]
    li = [f'<li><a href="{path(p, lang)}">{p[lang]["h1"]}</a></li>' for p in P if p["key"] != actual]
    li += [f'<li><a href="{u}">{n}</a></li>' for k, u, n in (("land", T.LAND[lang], t[1]), ("tool", T.TOOL[lang], t[3]), ("sit", SIT[lang], t[2])) if k != actual]
    return f'<h2>{t[0]}</h2><ul>{"".join(li)}</ul>'


def enlaces_html(lang):
    """Bloque de enlaces a todas las páginas T62 (para hubs/situación)."""
    return "".join(f'<li><a href="{path(p, lang)}">{p[lang]["h1"]}</a></li>' for p in P)


def construir(B):
    hechos = []
    for p in P:
        alt = {l: path(p, l) for l in ("es", "en")}
        for lang in ("es", "en"):
            x, es = p[lang], lang == "es"
            pth, home, U = alt[lang], ("/" if es else "/en/"), B.I.UI[lang]
            pag = "t62b-" + p["key"]
            guia = (T.TXT[lang]["l_h1"].split(" (")[0], T.LAND[lang])
            sch = [{"@context": "https://schema.org", "@type": "Article", "headline": x["h1"], "description": x["desc"], "inLanguage": lang,
                    "image": [B.SITE + "/img/og-presupuesto.jpg"], "datePublished": FECHA, "dateModified": FECHA,
                    "author": {"@type": "Organization", "name": B.MARCA}, "publisher": {"@type": "Organization", "name": B.MARCA, "logo": {"@type": "ImageObject", "url": B.SITE + "/favicon.svg"}},
                    "mainEntityOfPage": B.SITE + pth},
                   B.faq_ld(x["faq"]), B.crumbs_ld([(B.MARCA, home), guia, (x["h1"], pth)])]
            if p["rec"] == "calc":
                cta = f'<a class="btn big" href="#calc">{T.TXT[lang]["cta_tool"]} <span class="arr">↓</span></a>'
                recurso = f'<section class="tool-sec" id="calc"><div class="wrap"><h2 class="center">{T.TXT[lang]["cta_tool"]}</h2>{T.tool_html(lang)}</div></section>'
                js = '<script src="/assets/pareja.js?v=1" defer></script>'
            else:
                fn, nom = ARCH[p["rec"]][lang]
                furl = "/descargas/" + fn
                sch.append({"@context": "https://schema.org", "@type": "DigitalDocument", "name": nom, "description": x["desc"], "inLanguage": lang, "url": B.SITE + furl,
                            "encodingFormat": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", "isAccessibleForFree": True,
                            "publisher": {"@type": "Organization", "name": B.MARCA, "url": B.SITE + "/"}})
                dl = ("Descargar gratis (.xlsx)" if es else "Download free (.xlsx)")
                cta = f'<a class="btn big" href="{furl}" download data-dl="{p["key"]}-{lang}">{dl} <span class="arr">↓</span></a>'
                nota = "Sin registro · Excel, Google Sheets y LibreOffice · cualquier moneda" if es else "No sign-up · Excel, Google Sheets & LibreOffice · any currency"
                recurso = f'<section class="alt" id="descarga"><div class="wrap center"><h2>{nom}</h2><p class="sub">{nota}</p><p>{cta}</p></div></section>'
                js = ""
            h = B.head(lang, x["title"], x["desc"], pth, "og-presupuesto.jpg", "t-fin", sch, alt, og_type="article", tools_css=True) + T.CSS
            h += B.header(lang, alt)
            upd = f"Actualizado el 17 de diciembre de 2026" if es else "Updated December 17, 2026"
            h += f"""<main><section class="hero"><span class="blob a"></span><span class="blob b"></span><div class="wrap" style="grid-template-columns:1fr">
<div><div class="crumbs"><a href="{home}">{U['home_name']}</a> › <a href="{guia[1]}">{guia[0]}</a></div><h1>{x['h1']}</h1><p class="lead">{x['lead']}</p>
<div class="cta-row">{cta}{T.buy(lang, pag + '-hero', None, 'btn ghost')}</div><p style="margin-top:12px;font-size:.85rem;opacity:.8">{upd}</p></div></div></section>
<section><div class="wrap"><article class="art">{x['cuerpo']}</article></div></section>
{recurso}
<section><div class="wrap"><div class="center"><h2>{T.TXT[lang]['buy_h']}</h2><p>{T.TXT[lang]['buy_p']}</p></div>{T.producto_box(lang, pag + '-medio')}</div></section>
<section class="alt"><div class="wrap"><article class="art"><h2>{U['k_faq']}</h2><div class="faq">{B.faq_html(x['faq'])}</div>{relacionados(lang, p['key'])}</article></div></section></main>"""
            h += B.footer(lang) + js
            B.URLS.append((pth, "0.8", alt))
            hechos.append(B.write(pth, h))
    return hechos
