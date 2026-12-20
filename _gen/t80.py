"""T80 (20/12/2026): tanda SEO 5, long tail de Año Nuevo / enero ES neutro + EN, sin página previa (revisado contra sitemap y seo-sprint.md).
Reusa t78.construir. Descargas en /descargas/ generadas por _gen/t80_archivos.py. Calculadora propia: presupuesto de enero (cuesta de enero)."""
import t78

Q = t78.Q
PDF = "application/pdf"
F = dict(fecha="2026-12-20")
UPD = {"es": "Actualizado el 20 de diciembre de 2026", "en": "Updated December 20, 2026"}

CALC = {"es": """<div class="tool" id="calc-fe"><form autocomplete="off" oninput="enCalc(this)" style="display:grid;gap:10px">
<label>Ingreso total de enero<input name="i" type="number" min="0" step="any" value="900000"></label>
<label>Gastos fijos (alquiler, servicios, cuotas)<input name="f" type="number" min="0" step="any" value="420000"></label>
<label>Resumen de tarjeta con compras de diciembre<input name="t" type="number" min="0" step="any" value="250000"></label>
<label>Gastos extra de enero (vacaciones, útiles, impuestos anuales)<input name="x" type="number" min="0" step="any" value="80000"></label>
<label>Ahorro que quieres separar<input name="a" type="number" min="0" step="any" value="45000"></label></form>
<div class="out" aria-live="polite"><div>Te queda para el día a día</div><div class="res" data-o="d"></div><div class="row"><span>Por semana</span><b data-o="s"></b></div><div class="row"><span>Por día (31 días)</span><b data-o="p"></b></div><div class="row"><span>Diagnóstico</span><b data-o="m"></b></div></div></div>"""}
CALC_JS = """<script>function enCalc(f){var v=function(k){return +f[k].value||0},d=v('i')-v('f')-v('t')-v('x')-v('a'),o=function(k){return f.parentNode.querySelector('[data-o='+k+']')},
n=function(x){return (x<0?'-':'')+'$'+Math.abs(Math.round(x)).toLocaleString('es')};o('d').textContent=n(d);o('s').textContent=n(d/31*7);o('p').textContent=n(d/31);
o('m').textContent=d<0?'Faltan '+n(-d)+': recorta extras o paga la tarjeta en 2 meses':(v('i')&&d<v('i')*0.15?'Ajustado: activa el reto de no gastar':'Bien: enero cubierto');
if(window.goatcounter&&!f._c){f._c=1;goatcounter.count({path:'calc-cuesta-de-enero',event:true})}}
document.addEventListener('DOMContentLoaded',function(){var f=document.querySelector('#calc-fe form');if(f){f._c=1;enCalc(f);f._c=0}})</script>"""

NES = "Sin registro · A4 / carta · PDF para imprimir o completar"
NEN = "No sign-up · US Letter / A4 · printable PDF"

P = [
    dict(F, lang="es", upd=UPD["es"], slug="presupuesto-enero-2027-cuesta-de-enero", prod="plantilla-presupuesto-personal-2027", kw="presupuesto enero / cuesta de enero 2027 / cómo sobrevivir enero",
         title="Cuesta de enero 2027: calculadora de presupuesto para llegar a fin de mes",
         desc="Calcula cuánto te queda por día en enero de 2027 después de gastos fijos, la tarjeta de diciembre y los extras del mes. Gratis, con plan de 5 pasos para la cuesta de enero.",
         h1="Cuesta de enero 2027: calculadora de presupuesto",
         lead="Pon tu ingreso de enero, los gastos fijos, lo que llega en la tarjeta por las fiestas y los extras del mes: la calculadora te dice cuánto puedes gastar por semana y por día sin llegar en rojo a febrero.",
         calc=True, cta_calc="Calcular mi enero",
         cuerpo="""<h2>Por qué enero se hace tan largo</h2><p>En enero se juntan tres cosas: el resumen de la tarjeta con regalos y cenas de diciembre, gastos que llegan una vez al año (vacaciones, útiles, seguros, impuestos o patentes) y, muchas veces, un ingreso que se cobró antes de las fiestas y ya se gastó. El resultado: cinco semanas con la plata de cuatro.</p>
<h2>Plan de 5 pasos para la cuesta de enero</h2><ol><li><b>Haz la cuenta antes del 1 de enero</b> con la calculadora: saber el número diario quita ansiedad.</li><li><b>Paga primero lo que genera interés:</b> si no llegas al total de la tarjeta, prioriza no pagar solo el mínimo; usa la <a href="/herramientas/calculadora-salir-de-deudas/">calculadora para salir de deudas</a> si quedó saldo.</li><li><b>Separa el ahorro aunque sea chico</b>, el mismo día que cobras.</li><li><b>Pasa a efectivo o a una cuenta aparte</b> el monto semanal del día a día.</li><li><b>Activa un <a href="/reto-no-gastar-enero-2027/">reto de no gastar</a></b> las semanas en que el diagnóstico sale ajustado.</li></ol>
<h2>Ejemplo</h2><table><thead><tr><th>Concepto</th><th>Monto</th></tr></thead><tbody><tr><td>Ingreso de enero</td><td>$900.000</td></tr><tr><td>Gastos fijos</td><td>−$420.000</td></tr><tr><td>Tarjeta de diciembre</td><td>−$250.000</td></tr><tr><td>Extras de enero</td><td>−$80.000</td></tr><tr><td>Ahorro</td><td>−$45.000</td></tr><tr><td><b>Día a día</b></td><td><b>$105.000 (≈ $3.400 por día)</b></td></tr></tbody></table>
<h2>Después de enero</h2><p>Arma el presupuesto del año con la <a href="/presupuesto-2027-excel/">plantilla de presupuesto 2027</a> y anota lo que gastas con el <a href="/plantilla-registro-gastos-diarios-excel/">registro de gastos diarios</a>: así diciembre de 2027 no vuelve a dejarte una cuesta.</p>""",
         faq=[Q("¿Qué es la cuesta de enero?", "Es el desajuste de enero: llegan los gastos de las fiestas en la tarjeta y gastos anuales, mientras el ingreso suele ser el de un mes normal o ya se adelantó en diciembre."),
              Q("¿Cómo calculo cuánto puedo gastar por día en enero?", "Ingreso de enero menos gastos fijos, tarjeta, extras y ahorro, dividido por 31. La calculadora lo hace y también muestra el monto semanal."),
              Q("¿Qué hago si el resultado da negativo?", "Recorta extras que se pueden postergar, negocia o divide en cuotas sin interés los gastos anuales y evita pagar solo el mínimo de la tarjeta; si no alcanza, reparte el saldo en 2 meses con un plan."),
              Q("¿La calculadora guarda mis datos?", "No. Todo se calcula en tu navegador y no se envía nada.")]),
    dict(F, lang="es", upd=UPD["es"], slug="planner-enero-2027-para-imprimir", prod="planner-2027-pdf", kw="planner enero 2027 / calendario enero 2027 para imprimir",
         title="Planner enero 2027 para imprimir gratis (PDF mensual + semanal)",
         desc="Planner de enero 2027 gratis en PDF: calendario del mes con feriados de Año Nuevo, metas del mes, 5 semanas para planificar y hábitos. A4 y carta.",
         h1="Planner de enero 2027 para imprimir (gratis)",
         lead="Empieza el año con el mes armado: calendario de enero 2027, metas y prioridades, una hoja por semana y un tracker de hábitos de 31 días. PDF listo para imprimir.",
         archivo=("planner-enero-2027.pdf", "Planner enero 2027 (PDF)", PDF), nota="Sin registro · A4 / carta · 8 páginas: mes, metas, 5 semanas, hábitos",
         cuerpo="""<h2>Qué trae el planner de enero</h2><ul><li><b>Calendario mensual</b> de enero 2027 (empieza el viernes 1, feriado de Año Nuevo; el 6 es Reyes en varios países).</li><li><b>Metas del mes:</b> 3 prioridades, lo que quiero empezar y lo que quiero dejar.</li><li><b>5 hojas semanales</b> (lunes a domingo) con tareas, comidas y gastos.</li><li><b>Tracker de hábitos</b> de 31 días para 8 hábitos.</li></ul>
<h2>Cómo planificar enero en 30 minutos</h2><ol><li>Marca en el calendario lo fijo: trabajo, vacaciones, vencimientos, cumpleaños.</li><li>Elige 3 metas del mes, chicas y medibles (por ejemplo, “caminar 3 veces por semana”, no “ponerme en forma”).</li><li>Cada domingo completa la semana siguiente: 3 tareas importantes por día como máximo.</li><li>El 31 revisa los hábitos y decide cuál sigue en febrero.</li></ol>
<h2>Enero es el mes de prueba del año</h2><p>Lo que funcione en enero se vuelve sistema para todo 2027. Si buscas el año completo, mira el <a href="/planner-2027-para-imprimir-gratis/">planner 2027 para imprimir</a> y el <a href="/calendario-2027-para-imprimir-pdf/">calendario 2027 en PDF</a>; para las metas largas, la <a href="/rueda-de-la-vida-plantilla-2027/">rueda de la vida</a> y la <a href="/propositos-ano-nuevo-2027-plantilla/">plantilla de propósitos</a>.</p>""",
         faq=[Q("¿El planner de enero 2027 es gratis?", "Sí, es un PDF de 8 páginas sin registro, en tamaño A4 que también se imprime bien en carta."),
              Q("¿Qué día empieza enero de 2027?", "El viernes 1 de enero de 2027, feriado de Año Nuevo. El mes termina el domingo 31."),
              Q("¿Puedo completarlo en la tablet?", "Sí: ábrelo en GoodNotes, Notability o cualquier app que permita escribir sobre PDF."),
              Q("¿Hay planner para los demás meses?", "Sí, el planner 2027 completo tiene los 12 meses; la versión paga suma semanas de todo el año y páginas de finanzas.")]),
    dict(F, lang="es", upd=UPD["es"], slug="propositos-ano-nuevo-2027-plantilla", prod="kit-organizacion-2027", kw="propósitos de año nuevo 2027 plantilla / lista de propósitos para imprimir",
         title="Propósitos de Año Nuevo 2027: plantilla para imprimir y cumplirlos",
         desc="Plantilla gratis de propósitos de Año Nuevo 2027 (PDF): de propósito a plan con primer paso, fecha y seguimiento mensual. Ideas por área y por qué fallan.",
         h1="Propósitos de Año Nuevo 2027: plantilla para cumplirlos",
         lead="Escribir “ahorrar más” el 31 de diciembre no alcanza. Esta plantilla convierte cada propósito en una meta con número, un primer paso para la primera semana y un control mes a mes.",
         archivo=("propositos-2027.pdf", "Propósitos de Año Nuevo 2027 (PDF)", PDF), nota="Sin registro · A4 / carta · 3 páginas",
         cuerpo="""<h2>Por qué la mayoría de los propósitos se abandonan en febrero</h2><ul><li>Son vagos (“comer mejor”) y no se puede saber si se cumplen.</li><li>Son demasiados: diez cambios a la vez no los sostiene nadie.</li><li>No tienen primer paso: empiezan “el lunes” y el lunes nunca llega.</li><li>Nadie los revisa hasta el diciembre siguiente.</li></ul>
<h2>Cómo usar la plantilla</h2><ol><li><b>Página 1:</b> escribe hasta 10 ideas sin filtro y elige 3.</li><li><b>Página 2:</b> para cada una, la meta con número y fecha, por qué te importa, el primer paso de esta semana y el obstáculo más probable con su plan B.</li><li><b>Página 3:</b> control mensual: 12 casilleros por propósito para marcar avance (✓, a medias, nada).</li></ol>
<h2>Ideas de propósitos 2027 por área</h2><table><thead><tr><th>Área</th><th>Propósito vago</th><th>Versión que se cumple</th></tr></thead><tbody>
<tr><td>Dinero</td><td>Ahorrar más</td><td>Separar 10 % del sueldo el día de cobro; <a href="/reto-100-sobres-ahorro/">reto de 100 sobres</a></td></tr><tr><td>Deudas</td><td>Salir de deudas</td><td>Pagar la tarjeta completa antes de junio con el <a href="/guias/metodo-bola-de-nieve-deudas-excel/">método bola de nieve</a></td></tr>
<tr><td>Salud</td><td>Hacer ejercicio</td><td>Caminar 30 minutos lunes, miércoles y viernes</td></tr><tr><td>Lectura</td><td>Leer más</td><td>12 libros: 20 páginas por noche</td></tr><tr><td>Trabajo</td><td>Emprender</td><td>Primera venta online antes del 31 de marzo</td></tr></tbody></table>
<p>Para hacer el seguimiento con más detalle, usa la <a href="/plantilla-metas-2027/">plantilla de metas 2027</a> o el <a href="/habit-tracker-2027-para-imprimir/">habit tracker 2027</a>.</p>""",
         faq=[Q("¿Cuántos propósitos de Año Nuevo conviene tener?", "Tres como máximo. Con más, la energía se reparte y es común abandonar todos en pocas semanas."),
              Q("¿Cómo hago para cumplir mis propósitos?", "Escríbelos con número y fecha, define un primer paso para la primera semana y revísalos una vez por mes. La plantilla tiene un espacio para cada cosa."),
              Q("¿La plantilla es gratis?", "Sí, es un PDF de 3 páginas sin registro, A4 y compatible con carta."),
              Q("¿Qué diferencia hay entre propósito y meta?", "El propósito es la intención (“ahorrar”); la meta es medible (“ahorrar $600.000 al 31/12/2027”). La plantilla te ayuda a pasar de uno a otro.")]),
    dict(F, lang="es", upd=UPD["es"], slug="reto-100-sobres-ahorro", prod="plantilla-presupuesto-personal-2027", kw="reto de los 100 sobres / reto ahorro 100 sobres para imprimir",
         title="Reto de los 100 sobres: plantilla para imprimir gratis (2027)",
         desc="Cómo funciona el reto de ahorro de los 100 sobres, cuánto se junta, versiones más cortas y plantilla gratis para imprimir con los 100 casilleros (PDF).",
         h1="Reto de los 100 sobres para ahorrar (plantilla gratis)",
         lead="100 sobres numerados del 1 al 100: cada día eliges uno al azar y guardas ese monto. La plantilla trae los 100 casilleros para tachar y versiones adaptadas a tu moneda.",
         archivo=("reto-100-sobres.pdf", "Reto de los 100 sobres (PDF)", PDF), nota="Sin registro · A4 / carta · 2 páginas: tablero de 100 y versión × multiplicador",
         cuerpo="""<h2>Cómo funciona</h2><p>Numeras 100 sobres del 1 al 100. Cada día (o cada vez que puedas) sacas uno al azar y guardas ese número en dinero. Al tachar los 100 casilleros juntaste la suma de 1 + 2 + … + 100 = <b>5.050 unidades</b>.</p>
<h2>Adaptarlo a tu moneda: el multiplicador</h2><p>5.050 dólares es mucho para la mayoría; 5.050 pesos puede ser muy poco. Por eso la plantilla tiene un casillero “× multiplicador”: cada sobre vale su número × lo que elijas.</p>
<table><thead><tr><th>Multiplicador</th><th>Total al terminar</th><th>Ejemplo</th></tr></thead><tbody><tr><td>× 1</td><td>5.050</td><td>dólares o euros</td></tr><tr><td>× 10</td><td>50.500</td><td>pesos mexicanos</td></tr><tr><td>× 100</td><td>505.000</td><td>pesos argentinos o colombianos (ajusta según inflación)</td></tr><tr><td>× 0,5</td><td>2.525</td><td>versión más liviana en dólares</td></tr></tbody></table>
<h2>Reglas que lo hacen sostenible</h2><ul><li>Si un día te toca un número alto y no llegas, vuelve a sacar: lo importante es no abandonar.</li><li>Guarda en una cuenta aparte en vez de efectivo si te tienta gastarlo.</li><li>No hace falta hacerlo en 100 días seguidos: hacerlo en 2027 completo también vale.</li></ul>
<p>¿Prefieres montos crecientes y previsibles? Mira el <a href="/reto-ahorro-52-semanas-2027/">reto de ahorro de 52 semanas</a>. Si vas a ahorrar para algo concreto, calcula el plazo con la <a href="/herramientas/calculadora-de-ahorro/">calculadora de ahorro</a>.</p>""",
         faq=[Q("¿Cuánto se ahorra con el reto de los 100 sobres?", "5.050 unidades de tu moneda (la suma del 1 al 100). Con un multiplicador puedes ajustarlo: × 10 son 50.500, × 100 son 505.000."),
              Q("¿Cuánto dura el reto?", "100 días si sacas un sobre por día, pero puedes hacerlo a tu ritmo, por ejemplo 2 por semana durante 2027."),
              Q("¿Necesito sobres de verdad?", "No. La plantilla trae los 100 casilleros para tachar; puedes sortear el número con papelitos o con el celular."),
              Q("¿Qué hago con lo ahorrado?", "Lo ideal es destinarlo antes de empezar: fondo de emergencia, pagar una deuda o una compra concreta.")]),
    dict(F, lang="es", upd=UPD["es"], slug="rueda-de-la-vida-plantilla-2027", prod="kit-organizacion-2027", kw="rueda de la vida plantilla / rueda de la vida para imprimir",
         title="Rueda de la vida: plantilla para imprimir gratis y cómo usarla en 2027",
         desc="Plantilla gratis de la rueda de la vida (PDF) con 8 áreas, cómo puntuarlas, cómo leer el resultado y cómo convertirlo en 3 metas para 2027.",
         h1="Rueda de la vida: plantilla gratis para planificar 2027",
         lead="Puntúa del 1 al 10 ocho áreas de tu vida, une los puntos y verás tu “rueda”. En 15 minutos sabes dónde poner la energía este año. Plantilla con la rueda en blanco y una hoja para pasar a metas.",
         archivo=("rueda-de-la-vida-2027.pdf", "Rueda de la vida 2027 (PDF)", PDF), nota="Sin registro · A4 / carta · 2 páginas: rueda y plan",
         cuerpo="""<h2>Las 8 áreas</h2><p>Salud · Dinero · Trabajo o carrera · Pareja · Familia y amigos · Crecimiento personal · Ocio y diversión · Entorno (casa, orden). Si alguna no aplica, cámbiala: la plantilla tiene los nombres en blanco.</p>
<h2>Cómo completarla</h2><ol><li>Para cada área pregúntate: “¿qué tan satisfecho estoy hoy, del 1 al 10?”. Responde rápido, sin pensar en lo que “debería”.</li><li>Marca el puntaje en cada rayo (el centro es 1, el borde es 10) y une los puntos.</li><li>Mira la forma: una rueda chica pero pareja suele ser mejor punto de partida que una grande con pozos.</li></ol>
<h2>De la rueda a las metas de 2027</h2><p>Elige las 2 o 3 áreas con menor puntaje <em>que más te importan</em> (no siempre son las más bajas). En la página 2, para cada una escribe: qué puntaje quieres en diciembre, qué tendría que pasar para subir 2 puntos y el primer paso de enero.</p>
<h2>Repetirla cada trimestre</h2><p>Completa la rueda en enero, abril, julio y octubre con un color distinto: verás el avance sobre la misma hoja. Para el detalle, usa la <a href="/propositos-ano-nuevo-2027-plantilla/">plantilla de propósitos 2027</a>, el <a href="/planner-enero-2027-para-imprimir/">planner de enero</a> y la guía <a href="/guias/como-planificar-el-ano-2027/">cómo planificar el año 2027</a>.</p>""",
         faq=[Q("¿Para qué sirve la rueda de la vida?", "Para ver de un vistazo qué áreas de tu vida están bien y cuáles necesitan atención, y elegir dónde poner metas."),
              Q("¿Cuáles son las áreas de la rueda de la vida?", "Las más usadas son salud, dinero, trabajo, pareja, familia y amigos, crecimiento personal, ocio y entorno. Puedes adaptarlas."),
              Q("¿Cada cuánto conviene hacerla?", "Al empezar el año y luego cada 3 meses, para medir el avance."),
              Q("¿La plantilla es gratis?", "Sí, PDF de 2 páginas sin registro, para imprimir en A4 o carta.")]),
    dict(F, lang="en", upd=UPD["en"], slug="new-years-resolutions-2027-template", prod="goal-tracker-2027", kw="new year's resolutions 2027 template / printable",
         title="New Year's Resolutions 2027 Template (Free Printable PDF)",
         desc="Free 2027 New Year's resolutions template: turn each resolution into a measurable goal with a first step, a plan B and a monthly check-in. Printable PDF.",
         h1="New Year's resolutions 2027 template (free printable)",
         lead="Writing “save more” on December 31 isn't a plan. This printable turns each resolution into a goal with a number, a first step for week one and a 12-month check-in grid.",
         archivo=("new-years-resolutions-2027.pdf", "New Year's resolutions 2027 (PDF)", PDF), nota="No sign-up · US Letter / A4 · 3 pages",
         cuerpo="""<h2>Why most resolutions are dead by February</h2><ul><li>They're vague (“eat better”), so you never know if you're winning.</li><li>There are too many: nobody changes ten habits at once.</li><li>There's no first step, so they start “next Monday”.</li><li>Nobody looks at them again until next December.</li></ul>
<h2>How the template works</h2><ol><li><b>Page 1 — brain dump:</b> list up to 10 ideas, then circle 3.</li><li><b>Page 2 — plan:</b> for each one, the measurable goal and deadline, why it matters, this week's first step, the likely obstacle and your plan B.</li><li><b>Page 3 — monthly check-in:</b> 12 boxes per resolution (done, partly, not yet).</li></ol>
<h2>Resolution ideas, rewritten to stick</h2><table><thead><tr><th>Vague</th><th>Version you can keep</th></tr></thead><tbody>
<tr><td>Save more money</td><td>Auto-transfer 10% on payday; try the <a href="/en/100-envelope-challenge-printable/">100 envelope challenge</a></td></tr><tr><td>Get out of debt</td><td>Pay off the credit card by June with the <a href="/en/guides/debt-snowball-spreadsheet-free/">debt snowball</a></td></tr>
<tr><td>Exercise</td><td>Walk 30 minutes Mon/Wed/Fri</td></tr><tr><td>Read more</td><td>12 books: 20 pages a night</td></tr><tr><td>Start a side hustle</td><td>First sale by March 31 (<a href="/en/side-hustle-income-tracker/">track it here</a>)</td></tr></tbody></table>
<p>Want to go deeper? Break goals down with the <a href="/en/smart-goals-template-2027/">SMART goals template</a> and track daily habits with the <a href="/en/2027-habit-tracker/">2027 habit tracker</a>.</p>""",
         faq=[Q("How many New Year's resolutions should I make?", "Three at most. More than that splits your energy and makes it likely you'll drop all of them."),
              Q("How do I actually keep my resolutions?", "Make them measurable with a deadline, schedule a first step for the first week and review them monthly. The template has a space for each."),
              Q("Is the template free?", "Yes, it's a 3-page PDF with no sign-up, sized for US Letter and A4."),
              Q("Can I fill it in on an iPad?", "Yes, open it in GoodNotes, Notability or any PDF annotation app.")]),
    dict(F, lang="en", upd=UPD["en"], slug="january-2027-calendar-printable", prod="2027-planner-english", kw="january 2027 calendar printable / january 2027 planner",
         title="January 2027 Calendar Printable (Free PDF with US Holidays)",
         desc="Free printable January 2027 calendar with US holidays (New Year's Day, MLK Day), monthly goals, weekly pages and a 31-day habit tracker. Letter and A4.",
         h1="January 2027 calendar printable (free)",
         lead="A full January 2027 kit: monthly calendar with US holidays, a goals page, five weekly spreads and a 31-day habit tracker. Print it or write on it in a PDF app.",
         archivo=("january-2027-calendar.pdf", "January 2027 calendar & planner (PDF)", PDF), nota="No sign-up · US Letter / A4 · 8 pages: month, goals, 5 weeks, habits",
         cuerpo="""<h2>Key dates in January 2027</h2><table><thead><tr><th>Date</th><th>Day</th></tr></thead><tbody><tr><td>Friday, January 1</td><td>New Year's Day (federal holiday)</td></tr><tr><td>Monday, January 18</td><td>Martin Luther King Jr. Day (federal holiday)</td></tr><tr><td>Sunday, January 31</td><td>Last day of the month</td></tr></tbody></table>
<h2>What's in the PDF</h2><ul><li><b>Month view</b> (Sunday start, US style) with holidays marked.</li><li><b>January goals:</b> top 3 priorities, start/stop lists, money goal.</li><li><b>5 weekly pages</b> with to-dos, meals and spending.</li><li><b>Habit tracker</b> for 8 habits × 31 days.</li></ul>
<h2>Plan January in 30 minutes</h2><ol><li>Add fixed dates: work, school, bills, birthdays.</li><li>Pick 3 small, measurable goals for the month.</li><li>Every Sunday, fill next week's page: max 3 important tasks per day.</li><li>On January 31, review the habit tracker and keep what worked for February.</li></ol>
<p>Need the whole year? Get the <a href="/en/printable-2027-calendar/">printable 2027 calendar</a> and the <a href="/en/2027-planner-pdf-free/">free 2027 planner PDF</a>. Starting a money reset this month? Pair it with the <a href="/en/no-spend-challenge-2027-printable/">no spend challenge</a>.</p>""",
         faq=[Q("What day does January 2027 start on?", "Friday, January 1, 2027 (New Year's Day). The month ends on Sunday, January 31."),
              Q("When is MLK Day 2027?", "Monday, January 18, 2027, the third Monday of January."),
              Q("Is this January 2027 calendar free?", "Yes, it's a 8-page PDF with no sign-up, for US Letter and A4."),
              Q("Does the calendar start on Sunday or Monday?", "The month view starts on Sunday, as most US calendars do; the weekly pages run Monday to Sunday.")]),
    dict(F, lang="en", upd=UPD["en"], slug="100-envelope-challenge-printable", prod="money-reset-2027", kw="100 envelope challenge printable / chart",
         title="100 Envelope Challenge Printable (Free Chart PDF, 2027)",
         desc="Free 100 envelope challenge printable: a chart with all 100 envelopes to cross off, how it works, how much you save ($5,050) and easier half and double versions.",
         h1="100 envelope challenge printable (free chart)",
         lead="Number 100 envelopes from 1 to 100, pick one at random each day and save that amount. The free chart has all 100 boxes plus a half version ($2,525) for tighter budgets.",
         archivo=("100-envelope-challenge.pdf", "100 envelope challenge chart (PDF)", PDF), nota="No sign-up · US Letter / A4 · 2 pages: full and half version",
         cuerpo="""<h2>How the 100 envelope challenge works</h2><p>Label 100 envelopes 1–100 and shuffle them. Each day, draw one and put that many dollars inside. When all 100 are crossed off you've saved 1 + 2 + … + 100 = <b>$5,050</b>.</p>
<h2>Pick the version that fits your budget</h2><table><thead><tr><th>Version</th><th>Per envelope</th><th>Total</th><th>Average per day (100 days)</th></tr></thead><tbody><tr><td>Half</td><td>$0.50–$50</td><td>$2,525</td><td>$25</td></tr><tr><td>Classic</td><td>$1–$100</td><td>$5,050</td><td>$50</td></tr><tr><td>Year-long (2 per week)</td><td>$1–$100</td><td>$5,050</td><td>≈ $97 per week</td></tr></tbody></table>
<h2>Tips to finish it</h2><ul><li>Drew a big number on a tight week? Put it back and draw again: finishing matters more than order.</li><li>Cash tempting you? Use the chart only and transfer each amount to a high-yield savings account.</li><li>Decide the goal before day 1: emergency fund, debt or a planned purchase.</li></ul>
<p>Prefer predictable amounts? Try the <a href="/en/2027-savings-challenge-printable/">52-week savings challenge</a>. See how fast your fund grows with the <a href="/en/tools/savings-goal-calculator/">savings goal calculator</a> and whether $5,050 covers your <a href="/en/emergency-fund-calculator/">emergency fund</a>.</p>""",
         faq=[Q("How much do you save with the 100 envelope challenge?", "$5,050 with the classic version (the sum of 1 to 100). The half version saves $2,525."),
              Q("How long does the 100 envelope challenge take?", "100 days if you do one envelope a day, but many people spread it over a year with two envelopes a week."),
              Q("Do I need real envelopes?", "No. The printable chart has all 100 boxes; you can draw numbers from slips of paper or a random number app and transfer the money."),
              Q("Is the printable free?", "Yes, it's a 2-page PDF with no sign-up.")]),
    dict(F, lang="en", upd=UPD["en"], slug="smart-goals-template-2027", prod="goal-tracker-2027", kw="smart goals template printable / smart goals worksheet",
         title="SMART Goals Template 2027 (Free Printable Worksheet + Examples)",
         desc="Free SMART goals template for 2027: a printable worksheet to make goals Specific, Measurable, Achievable, Relevant and Time-bound, with examples and quarterly milestones.",
         h1="SMART goals template 2027 (free printable worksheet)",
         lead="Turn a fuzzy goal into one you can track: the worksheet walks you through each SMART letter, splits the goal into quarterly milestones and ends with weekly actions.",
         archivo=("smart-goals-2027.pdf", "SMART goals worksheet 2027 (PDF)", PDF), nota="No sign-up · US Letter / A4 · 3 pages",
         cuerpo="""<h2>What SMART means</h2><table><thead><tr><th>Letter</th><th>Question</th></tr></thead><tbody><tr><td>S — Specific</td><td>What exactly will I do?</td></tr><tr><td>M — Measurable</td><td>What number tells me I'm done?</td></tr><tr><td>A — Achievable</td><td>Is it realistic with my time and money?</td></tr><tr><td>R — Relevant</td><td>Why does it matter to me this year?</td></tr><tr><td>T — Time-bound</td><td>By when?</td></tr></tbody></table>
<h2>SMART goal examples for 2027</h2><ul><li><b>Money:</b> “Build a $3,000 emergency fund by September 30, 2027 by saving $335 a month.”</li><li><b>Debt:</b> “Pay off my $4,200 credit card by July 31 using the avalanche method.”</li><li><b>Health:</b> “Run a 5K by May 1, training 3 days a week.”</li><li><b>Career:</b> “Finish a certification by June 30, studying 4 hours a week.”</li></ul>
<h2>How to use the worksheet</h2><ol><li><b>Page 1:</b> write the goal, then answer each SMART question.</li><li><b>Page 2:</b> split it into 4 quarterly milestones with dates.</li><li><b>Page 3:</b> weekly actions and a 52-box progress tracker.</li></ol>
<p>Start with the big picture in the <a href="/en/new-years-resolutions-2027-template/">New Year's resolutions template</a>, then track daily habits with the <a href="/en/2027-habit-tracker/">2027 habit tracker</a>. For money goals, the <a href="/en/compound-interest-calculator-monthly-contributions/">compound interest calculator</a> shows what monthly saving adds up to.</p>""",
         faq=[Q("What is a SMART goal?", "A goal that is Specific, Measurable, Achievable, Relevant and Time-bound, so you can plan it and know when it's done."),
              Q("What's an example of a SMART goal?", "“Save $3,000 for an emergency fund by September 30, 2027 by setting aside $335 a month.”"),
              Q("How many SMART goals should I set for the year?", "Two or three big ones, each split into quarterly milestones, is a load most people can sustain."),
              Q("Is the worksheet free?", "Yes, a 3-page PDF with no sign-up, for US Letter and A4.")]),
    dict(F, lang="en", upd=UPD["en"], slug="2026-year-in-review-template", prod="2027-planner-english", kw="year in review template / 2026 reflection questions printable",
         title="2026 Year in Review Template: Free Printable + 30 Reflection Questions",
         desc="Free printable 2026 year in review template with 30 reflection questions: highlights, lessons, money, habits and what to carry into 2027. PDF, Letter and A4.",
         h1="2026 year in review template (free printable)",
         lead="Before you set 2027 goals, look back. This printable guides a one-hour review of 2026: month-by-month highlights, 30 reflection questions, a money snapshot and the 3 things you're carrying into 2027.",
         archivo=("2026-year-in-review.pdf", "2026 year in review (PDF)", PDF), nota="No sign-up · US Letter / A4 · 4 pages",
         cuerpo="""<h2>Why review the year first</h2><p>Goals written without looking back tend to repeat last year's. A short review shows what actually gave you energy, what drained it and what you keep promising yourself. It's the best input for 2027 goals.</p>
<h2>What's inside</h2><ul><li><b>Month by month:</b> one highlight and one low point for each month of 2026.</li><li><b>30 reflection questions</b> in five groups: wins, lessons, people, health & habits, work & money.</li><li><b>Money snapshot:</b> what you earned, saved and paid off, and your net worth now vs. January.</li><li><b>Carry / leave:</b> 3 things to bring into 2027 and 3 to leave in 2026.</li></ul>
<h2>10 of the 30 questions</h2><ol><li>What am I most proud of in 2026?</li><li>What took more time than it deserved?</li><li>Which habit made the biggest difference?</li><li>Who did I enjoy spending time with most?</li><li>What did I spend money on that was worth it, and what wasn't?</li><li>What did I learn the hard way?</li><li>What would I do differently if I could redo one month?</li><li>What did I say yes to that I should have declined?</li><li>What made me feel healthiest?</li><li>What one word do I want for 2027?</li></ol>
<p>Then plan forward: <a href="/en/smart-goals-template-2027/">SMART goals template</a>, <a href="/en/new-years-resolutions-2027-template/">resolutions template</a> and the <a href="/en/january-2027-calendar-printable/">January 2027 calendar</a>. For the money snapshot, the <a href="/en/net-worth-tracker-spreadsheet/">net worth tracker</a> helps.</p>""",
         faq=[Q("How do I do a year in review?", "Block an hour, go month by month through your calendar and photos, answer reflection questions and end with what you'll carry into next year. The template guides each step."),
              Q("What are good year-end reflection questions?", "What am I proud of, what drained me, which habit helped most, what was money well spent and what do I want to leave behind. The PDF has 30."),
              Q("When should I do my 2026 year in review?", "Between Christmas and the first week of January, before setting 2027 goals."),
              Q("Is it free?", "Yes, a 4-page PDF with no sign-up, for US Letter and A4.")]),
]


def construir(B):
    t = {"es": "Año Nuevo 2027: planificar enero, metas y ahorro (gratis)", "en": "New Year 2027: January, goals & savings printables (free)"}
    return t78.construir(B, P, "t80", CALC, CALC_JS, t)
