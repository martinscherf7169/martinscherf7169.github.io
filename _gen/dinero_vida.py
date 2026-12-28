"""Sección 'Dinero y vida' (T60, 28/12/2026): posicionamiento previo de 3 productos de dolor fuerte que arma Creador de productos.
Grupos: despido (ES, con calculadora de indemnización y liquidación final), separación con hijos (ES+EN) y deudas (ES+EN).
Cada página: checklist PDF gratis (/descargas/dv-*.pdf, lo genera _gen/dinero_vida_archivos.py), FAQ, schema, aviso legal, enlaces internos.
Botón de compra: lee productos/_checkouts.json por slug (PROD). Mientras "checkout_url" esté vacío, el bloque se escribe con `hidden`.
Para activarlo: completar checkout_url (y precio) del slug en _checkouts.json y correr build.py.
Fuentes del cálculo de despido: LCT t.o. Infoleg (arts. 92 bis, 128, 150, 155, 156, 231-233, 245 según Ley 27.802 de 2026, 255 bis, 256, 257)."""
import html
import json
import os

E = html.escape
FECHA = "2026-12-28"
CK = os.path.normpath(os.path.join(os.path.dirname(__file__), "../../../productos/_checkouts.json"))
HUB = {"es": ("Dinero y vida", "/dinero-y-vida/"), "en": ("Money & life", "/en/money-and-life/")}
# producto pago de cada grupo (slug en _checkouts.json)
PROD = {("despido", "es"): "kit-despido-argentina-2027", ("hijos", "es"): "kit-separacion-con-hijos", ("hijos", "en"): "co-parenting-kit",
        ("deudas", "es"): "kit-negociar-deudas", ("deudas", "en"): "debt-negotiation-kit"}
GRUPO = {"despido": {"es": "Despido y liquidación final"}, "hijos": {"es": "Separación con hijos", "en": "Co-parenting after separation"},
         "deudas": {"es": "Deudas y Veraz", "en": "Debt negotiation"}}
Q = lambda q, a: (q, f"<p>{a}</p>")

AVISO = {"despido": "<b>Aviso:</b> esta página es información general y orientativa, no es asesoramiento legal. El resultado de la calculadora es una estimación: convenios colectivos, adicionales, sumas no remunerativas, fallos judiciales y la fecha exacta de cada concepto pueden cambiar los montos. Antes de firmar o reclamar, consultá con un abogado laboralista, tu sindicato o el servicio gratuito de asesoramiento del Ministerio de Trabajo.",
         "hijos_es": "<b>Aviso:</b> información general y orientativa, no es asesoramiento legal. Cada familia y cada juzgado son distintos; para homologar un acuerdo o fijar alimentos consultá con un abogado de familia o un servicio de patrocinio gratuito (colegios de abogados, defensorías).",
         "hijos_en": "<b>Disclaimer:</b> general information only, not legal advice. Custody and support rules vary by state and country; have any agreement reviewed by a family lawyer or your local legal aid office before you file it.",
         "deudas_es": "<b>Aviso:</b> información general, no es asesoramiento legal ni financiero. Las condiciones dependen de cada banco o acreedor; ante abusos podés reclamar en Defensa del Consumidor o en Usuarios Financieros del BCRA.",
         "deudas_en": "<b>Disclaimer:</b> general information only, not legal, tax or credit-repair advice. Rules vary by state; check your state's statute of limitations and talk to a nonprofit credit counselor or attorney if you're being sued."}

CALC = """<div class="tool" id="calc-dv"><form autocomplete="off" oninput="dvCalc(this)" style="display:grid;gap:10px">
<label>Fecha de ingreso<input name="ing" type="date" value="2021-03-01"></label>
<label>Fecha de despido (último día trabajado)<input name="egr" type="date" value="2027-02-12"></label>
<label>Mejor remuneración mensual, normal y habitual del último año (bruta, sin aguinaldo)<input name="s" type="number" min="0" step="any" value="1200000"></label>
<label>Tope del convenio: promedio de remuneraciones del CCT (opcional; dejá 0 si no sabés o estás fuera de convenio)<input name="c" type="number" min="0" step="any" value="0"></label>
<label>Días de vacaciones de este año ya gozados<input name="vg" type="number" min="0" step="1" value="0"></label>
<label>¿Te dieron preaviso por escrito?<select name="p"><option value="0" selected>No (despido sin preaviso)</option><option value="1">Sí, trabajé el preaviso</option></select></label></form>
<div class="out" aria-live="polite"><div>Total estimado (bruto)</div><div class="res" data-o="t"></div>
<div class="row"><span>Antigüedad</span><b data-o="a"></b></div>
<div class="row"><span>Indemnización por antigüedad (art. 245)</span><b data-o="i"></b></div>
<div class="row"><span>Preaviso omitido (arts. 231/232) + SAC</span><b data-o="pr"></b></div>
<div class="row"><span>Integración mes de despido (art. 233) + SAC</span><b data-o="in"></b></div>
<div class="row"><span>Días trabajados del mes</span><b data-o="d"></b></div>
<div class="row"><span>SAC proporcional del semestre</span><b data-o="sac"></b></div>
<div class="row"><span>Vacaciones no gozadas (art. 156) + SAC</span><b data-o="v"></b></div>
<p data-o="m" style="font-size:.85rem;margin:.6em 0 0"></p></div></div>"""

CALC_JS = r"""<script>function dvCalc(f){var o=function(k){return f.parentNode.querySelector('[data-o='+k+']')},n=function(x){return '$'+Math.round(x).toLocaleString('es-AR')},
I=new Date(f.ing.value+'T12:00'),X=new Date(f.egr.value+'T12:00'),s=+f.s.value||0,c=+f.c.value||0,vg=+f.vg.value||0,pre=f.p.value=='1';
if(isNaN(I)||isNaN(X)||X<I){o('t').textContent='—';o('m').textContent='Revisá las fechas.';return}
var y=X.getFullYear()-I.getFullYear(),mm=X.getMonth()-I.getMonth(),dd=X.getDate()-I.getDate();if(dd<0){mm--;dd+=30}if(mm<0){y--;mm+=12}
var prueba=(y==0&&mm<6),anios=y+((mm>3||(mm==3&&dd>0))?1:0);anios=Math.max(anios,1);
var base=c>0?Math.min(s,Math.max(3*c,0.67*s)):s,ind=prueba?0:anios*base;
var dm=new Date(X.getFullYear(),X.getMonth()+1,0).getDate(),dia=X.getDate(),diario=s/30;
var prm=prueba||pre?0:(y>=5&&(y>5||mm>0||dd>0)?2:1),prv=prm*s*13/12;
var inv=(prueba||pre||dia==dm)?0:diario*(dm-dia)*13/12;
var trab=dia==dm?s:diario*Math.min(dia,30);
var sem0=new Date(X.getFullYear(),X.getMonth()<6?0:6,1),ini=I>sem0?I:sem0,dsem=X.getMonth()<6?181:184,dtrab=Math.floor((X-ini)/864e5)+1,sac=s/2*dtrab/dsem;
var a31=new Date(X.getFullYear(),11,31),ya=(a31-I)/(365.25*864e5),dv=ya<=5?14:ya<=10?21:ya<=20?28:35;
var ia=new Date(X.getFullYear(),0,1),ini2=I>ia?I:ia,dan=Math.floor((X-ini2)/864e5)+1,vd=Math.max(dv*dan/365-vg,0),vac=s/25*vd*13/12;
var t=ind+prv+inv+trab+sac+vac;o('t').textContent=n(t);o('a').textContent=y+' años, '+mm+' meses, '+dd+' días';o('i').textContent=prueba?'No corresponde (período de prueba)':n(ind)+' ('+anios+' × '+n(base)+')';
o('pr').textContent=prm?n(prv)+' ('+prm+(prm>1?' meses':' mes')+')':'No corresponde';o('in').textContent=inv?n(inv)+' ('+(dm-dia)+' días)':'No corresponde';
o('d').textContent=n(trab);o('sac').textContent=n(sac);o('v').textContent=n(vac)+' ('+vd.toFixed(1)+' días)';
o('m').textContent=(prueba?'Estás dentro de los 6 meses de período de prueba (art. 92 bis): no corresponden art. 245, preaviso ni integración; sí lo trabajado, SAC y vacaciones proporcionales. ':'')+(c>0&&base<s?'Se aplicó el tope del convenio (con el piso del 67 % de tu sueldo). ':'')+'Montos brutos: el recibo descuenta aportes de los conceptos remunerativos.';
if(window.goatcounter&&!f._c){f._c=1;goatcounter.count({path:'calc-indemnizacion-despido',event:true})}}
document.addEventListener('DOMContentLoaded',function(){var f=document.querySelector('#calc-dv form');if(f){f._c=1;dvCalc(f);f._c=0}})</script>"""

SPLIT = {"es": """<div class="tool" id="calc-sp"><form autocomplete="off" oninput="spCalc(this)" style="display:grid;gap:10px">
<label>Gastos mensuales de los hijos (comida, escuela, salud, ropa, vivienda proporcional, actividades)<input name="g" type="number" min="0" step="any" value="600000"></label>
<label>Ingreso neto mensual del progenitor A<input name="a" type="number" min="0" step="any" value="1500000"></label>
<label>Ingreso neto mensual del progenitor B<input name="b" type="number" min="0" step="any" value="900000"></label></form>
<div class="out" aria-live="polite"><div>Aporte proporcional de A / B</div><div class="res" data-o="r"></div><div class="row"><span>A (% de los ingresos)</span><b data-o="pa"></b></div><div class="row"><span>B (% de los ingresos)</span><b data-o="pb"></b></div></div></div>""",
         "en": """<div class="tool" id="calc-sp"><form autocomplete="off" oninput="spCalc(this)" style="display:grid;gap:10px">
<label>Monthly child expenses (food, school, health, clothes, share of housing, activities)<input name="g" type="number" min="0" step="any" value="1800"></label>
<label>Parent A monthly net income<input name="a" type="number" min="0" step="any" value="5200"></label>
<label>Parent B monthly net income<input name="b" type="number" min="0" step="any" value="3400"></label></form>
<div class="out" aria-live="polite"><div>Proportional share A / B</div><div class="res" data-o="r"></div><div class="row"><span>A (% of combined income)</span><b data-o="pa"></b></div><div class="row"><span>B (% of combined income)</span><b data-o="pb"></b></div></div></div>"""}
SPLIT_JS = """<script>function spCalc(f){var es=document.documentElement.lang=='es',g=+f.g.value||0,a=+f.a.value||0,b=+f.b.value||0,t=a+b,pa=t?a/t:.5,o=function(k){return f.parentNode.querySelector('[data-o='+k+']')},
n=function(v){return '$'+Math.round(v).toLocaleString(es?'es-AR':'en-US')};o('r').textContent=n(g*pa)+' / '+n(g*(1-pa));o('pa').textContent=Math.round(pa*100)+' %';o('pb').textContent=Math.round((1-pa)*100)+' %';
if(window.goatcounter&&!f._c){f._c=1;goatcounter.count({path:'calc-gastos-hijos',event:true})}}
document.addEventListener('DOMContentLoaded',function(){var f=document.querySelector('#calc-sp form');if(f){f._c=1;spCalc(f);f._c=0}})</script>"""

P = [
    # ------------------------------------------------------------------ DESPIDO (ES)
    dict(g="despido", lang="es", slug="calculadora-indemnizacion-despido-argentina-2027", calc="dv",
         title="Calculadora de indemnización por despido 2027 Argentina (liquidación final)",
         desc="Calculá gratis tu indemnización por despido sin causa y liquidación final 2027: art. 245 LCT con tope, preaviso, integración, SAC proporcional y vacaciones no gozadas.",
         h1="Calculadora de indemnización por despido y liquidación final 2027",
         lead="Cargá tus fechas y tu mejor sueldo del último año: la calculadora estima la indemnización por antigüedad (art. 245 LCT, con tope de convenio), el preaviso, la integración del mes, el aguinaldo proporcional y las vacaciones no gozadas. Se calcula en tu navegador; no se guarda nada.",
         pdf="dv-checklist-liquidacion-final.pdf", pdf_t="Checklist: revisá tu liquidación final antes de firmar",
         check=["Fecha de ingreso y de egreso correctas en el recibo", "Mejor remuneración mensual normal y habitual del último año (sin aguinaldo)", "Años computados: un año por cada año o fracción mayor de 3 meses", "Tope de convenio aplicado correctamente (nunca menos del 67 % de tu sueldo)", "Preaviso: 1 mes (hasta 5 años) o 2 meses (más de 5 años) si no lo trabajaste", "Integración: días que faltaban para terminar el mes", "SAC sobre preaviso e integración", "Días trabajados del mes", "Aguinaldo proporcional del semestre", "Vacaciones no gozadas proporcionales + SAC", "Pago dentro de los 4 días hábiles", "Certificado de trabajo (art. 80) y constancia de aportes", "Si no estás de acuerdo: firmar 'en disconformidad / a cuenta de mayor cantidad'", "Guardar telegrama, recibos y comunicaciones"],
         cuerpo="""<h2>Qué conceptos entran en un despido sin causa</h2><table><thead><tr><th>Concepto</th><th>Cómo se calcula</th><th>Norma</th></tr></thead><tbody>
<tr><td>Indemnización por antigüedad</td><td>1 mejor sueldo mensual, normal y habitual del último año por cada año trabajado o fracción mayor de 3 meses. Mínimo: 1 sueldo. Sin aguinaldo ni conceptos no mensuales.</td><td>Art. 245 LCT</td></tr>
<tr><td>Tope</td><td>La base no puede superar 3 veces el promedio de remuneraciones del convenio colectivo, pero tampoco puede quedar por debajo del 67 % de tu remuneración.</td><td>Art. 245 LCT</td></tr>
<tr><td>Preaviso omitido</td><td>1 mes de sueldo si tenés hasta 5 años de antigüedad; 2 meses si tenés más. No corresponde en período de prueba.</td><td>Arts. 231 y 232</td></tr>
<tr><td>Integración mes de despido</td><td>Si no te preavisaron y el despido no fue el último día del mes, los días que faltaban hasta fin de mes. No procede en período de prueba.</td><td>Art. 233</td></tr>
<tr><td>Días trabajados</td><td>Sueldo proporcional a los días del mes.</td><td>—</td></tr>
<tr><td>SAC proporcional</td><td>Medio sueldo × días trabajados en el semestre / días del semestre.</td><td>Ley 23.041</td></tr>
<tr><td>Vacaciones no gozadas</td><td>Días que te correspondían (14, 21, 28 o 35 según antigüedad) proporcionales a lo trabajado en el año, a valor sueldo / 25, más su SAC.</td><td>Arts. 150, 155 y 156</td></tr></tbody></table>
<h2>Ejemplo con los valores de la calculadora</h2><p>Ingreso 1/3/2021, despido 12/2/2027 sin preaviso, sueldo $1.200.000, sin tope: antigüedad de 5 años, 11 meses y 11 días → 6 sueldos de indemnización ($7.200.000), 2 meses de preaviso porque supera los 5 años, 16 días de integración, 12 días trabajados, aguinaldo de 43 días del semestre y vacaciones proporcionales de 21 días por 43 días del año.</p>
<h2>Cuándo cambia el cálculo</h2><ul><li><b>Período de prueba:</b> los primeros 6 meses (art. 92 bis; algunos convenios lo amplían). Se puede terminar sin indemnización por antigüedad, sin preaviso y sin integración, pero se paga lo trabajado, el SAC y las vacaciones proporcionales.</li><li><b>Despido con causa:</b> si el empleador invoca una causa grave, solo paga los conceptos de liquidación final; si la causa no se prueba en un juicio, debe la indemnización completa.</li><li><b>Renuncia:</b> solo liquidación final (días trabajados, SAC y vacaciones proporcionales).</li><li><b>Protecciones especiales</b> (embarazo, matrimonio, representante gremial, discriminación) suman indemnizaciones agravadas que esta calculadora no incluye.</li><li><b>Fondo o sistema de cese</b> pactado en tu convenio: puede reemplazar total o parcialmente la indemnización del art. 245.</li></ul>
<h2>Si no te pagan o el monto no coincide</h2><p>El pago vence a los 4 días hábiles de la extinción (arts. 255 bis y 128). Si no llega o está mal, mandá un <a href="/telegrama-de-despido-modelo/">telegrama laboral</a> intimando el pago y mirá los <a href="/plazos-para-reclamar-despido-argentina/">plazos para reclamar</a>. Para entender cada línea del recibo, leé <a href="/liquidacion-final-como-se-calcula/">cómo se calcula la liquidación final</a> y <a href="/despido-sin-causa-que-me-corresponde/">qué te corresponde en un despido sin causa</a>. Mientras tanto, armá un <a href="/cuanto-debe-ser-el-fondo-de-emergencia/">fondo de emergencia</a> con la indemnización y ajustá tu <a href="/presupuesto-2027-excel/">presupuesto 2027</a>.</p>
<p style="font-size:.85rem">Fuente: texto actualizado de la Ley de Contrato de Trabajo en <a href="https://servicios.infoleg.gob.ar/infolegInternet/anexos/25000-29999/25552/texact.htm" rel="noopener">Infoleg</a> (art. 245 según Ley 27.802 de 2026; período de prueba según Ley 27.742).</p>""",
         faq=[Q("¿Cómo se calcula la indemnización por despido en 2027?", "Mejor remuneración mensual, normal y habitual del último año × años de antigüedad (contando como año entero toda fracción mayor de 3 meses), con el tope del convenio y un mínimo de un sueldo. A eso se suman preaviso, integración, SAC y vacaciones si corresponden."),
              Q("¿El aguinaldo entra en la base de la indemnización?", "No. El texto vigente del art. 245 excluye los conceptos de pago no mensual como el SAC. Sí se paga SAC proporcional aparte, y habitualmente también sobre el preaviso y la integración."),
              Q("¿Qué es el tope de la indemnización?", "La base no puede superar 3 veces el promedio de remuneraciones del convenio colectivo que te aplica. Pero desde la última reforma el propio artículo fija que no puede ser menor al 67 % de tu remuneración."),
              Q("¿Cuánto tiempo tienen para pagarme?", "4 días hábiles desde el despido (arts. 255 bis y 128 LCT)."),
              Q("¿La calculadora es exacta?", "Es una estimación orientativa con las reglas generales de la LCT. Adicionales de convenio, comisiones variables o fallos judiciales pueden cambiar el resultado. No es asesoramiento legal.")]),
    dict(g="despido", lang="es", slug="telegrama-de-despido-modelo",
         title="Telegrama de despido modelo 2027: textos para intimar y reclamar (gratis)",
         desc="Modelos de telegrama laboral gratuito para intimar aclaración de situación laboral, rechazar un despido, reclamar la liquidación final y los certificados del art. 80.",
         h1="Telegrama de despido: modelos para el trabajador",
         lead="El telegrama laboral es gratis para el trabajador y deja prueba de fecha y contenido. Acá tenés cuándo mandarlo, qué no puede faltar y modelos para adaptar con tus datos.",
         pdf="dv-checklist-telegrama-laboral.pdf", pdf_t="Checklist: antes de mandar un telegrama laboral",
         check=["Nombre completo y DNI / CUIL", "Razón social y domicilio exacto del empleador (el del recibo o el de AFIP/ARCA)", "Fecha de ingreso, categoría y convenio", "Hechos concretos y fechas, sin insultos ni opiniones", "Qué intimás y en qué plazo (por ejemplo, 48 horas)", "Bajo qué apercibimiento (considerarte despedido, iniciar acciones)", "Domicilio donde querés recibir respuestas", "Copia para vos y comprobante de envío", "Seguimiento online del envío y del acuse", "Consultar con un abogado antes de darte por despedido"],
         cuerpo="""<h2>Cuándo se manda un telegrama</h2><ul><li>Te dijeron “no vengas más” de palabra y no recibiste nada por escrito.</li><li>Recibiste una carta documento de despido y querés rechazar la causa o reclamar el pago.</li><li>Pasaron los 4 días hábiles y no te pagaron la liquidación final.</li><li>No te entregan el certificado de trabajo (art. 80 LCT).</li></ul>
<p>El telegrama laboral del trabajador es gratuito (Ley 23.789) y se envía en Correo Argentino con DNI. El empleador responde por carta documento. Lo escrito queda como prueba, por eso conviene que lo revise un abogado o tu sindicato: un telegrama mal redactado puede hacerte perder derechos (por ejemplo, darte por despedido antes de tiempo).</p>
<h2>Modelo 1: intimación a aclarar situación laboral</h2><blockquote><p>Ante negativa de tareas verbal del día [fecha], intimo plazo 48 horas aclare situación laboral y otorgue tareas, bajo apercibimiento de considerarme injuriado y despedido por su exclusiva culpa. Hago saber fecha de ingreso [fecha], categoría [categoría], CCT [número], jornada [horario] y remuneración [monto]. Queda Ud. debidamente notificado.</p></blockquote>
<h2>Modelo 2: rechazo de despido con causa</h2><blockquote><p>Rechazo su carta documento [número] del [fecha] por falsa, maliciosa e improcedente. Niego los hechos imputados. Intimo plazo legal abone indemnización por antigüedad (art. 245 LCT), preaviso (arts. 231/232), integración mes de despido (art. 233), SAC y vacaciones proporcionales, días trabajados, y haga entrega de certificados art. 80 LCT, bajo apercibimiento de iniciar acciones legales.</p></blockquote>
<h2>Modelo 3: reclamo de liquidación final impaga</h2><blockquote><p>Vencido el plazo del art. 255 bis LCT, intimo plazo 48 horas abone liquidación final e indemnizaciones derivadas del despido sin causa dispuesto el [fecha], bajo apercibimiento de reclamarlas judicialmente con más intereses.</p></blockquote>
<h2>Modelo 4: certificados del art. 80</h2><p>Pasados 30 días corridos desde el despido sin que te entreguen el certificado de trabajo y la constancia de aportes, podés intimar su entrega en 2 días hábiles.</p>
<h2>Después del telegrama</h2><p>Calculá cuánto te corresponde con la <a href="/calculadora-indemnizacion-despido-argentina-2027/">calculadora de indemnización</a>, revisá <a href="/despido-sin-causa-que-me-corresponde/">qué te corresponde</a> y anotá los <a href="/plazos-para-reclamar-despido-argentina/">plazos para reclamar</a>.</p>""",
         faq=[Q("¿El telegrama laboral es gratis?", "Sí, para el trabajador es gratuito por la Ley 23.789. Se envía desde Correo Argentino presentando el DNI."),
              Q("¿Qué diferencia hay entre telegrama y carta documento?", "Ambos son comunicaciones fehacientes. El telegrama laboral gratuito es para el trabajador; el empleador suele usar carta documento, que es paga."),
              Q("¿Puedo copiar estos modelos tal cual?", "Son orientativos. Adaptá datos y hechos y, si vas a darte por despedido o rechazar una causa, hacelo revisar por un abogado o tu sindicato."),
              Q("¿Qué pasa si el empleador no responde?", "El silencio ante una intimación puede jugar en su contra (art. 57 LCT). Guardá el acuse y consultá antes del siguiente paso.")]),
    dict(g="despido", lang="es", slug="liquidacion-final-como-se-calcula",
         title="Liquidación final: cómo se calcula en 2027 (renuncia, despido y ejemplo)",
         desc="Qué incluye la liquidación final en Argentina, cómo se calcula cada concepto (días trabajados, SAC, vacaciones no gozadas) y en qué cambia si renunciás o te despiden.",
         h1="Liquidación final: cómo se calcula paso a paso",
         lead="La liquidación final es lo que el empleador te paga siempre que termina la relación laboral, renuncies o te despidan. Las indemnizaciones se suman solo en algunos casos. Acá está cada fórmula con un ejemplo.",
         pdf="dv-checklist-liquidacion-final-conceptos.pdf", pdf_t="Checklist: conceptos de la liquidación final",
         check=["Días trabajados del mes", "SAC proporcional del semestre", "Vacaciones no gozadas proporcionales", "SAC sobre vacaciones no gozadas", "Horas extra o comisiones pendientes", "Indemnizaciones (solo si es despido sin causa o indirecto)", "Descuentos: aportes solo sobre conceptos remunerativos", "Recibo firmado con copia", "Certificado art. 80 y constancia de aportes"],
         cuerpo="""<h2>Qué incluye siempre</h2><ol><li><b>Días trabajados del mes:</b> sueldo / 30 × días trabajados.</li><li><b>Aguinaldo (SAC) proporcional:</b> mejor sueldo del semestre / 2 × días trabajados en el semestre / días del semestre (181 o 184).</li><li><b>Vacaciones no gozadas:</b> días anuales que te corresponden según antigüedad × días trabajados en el año / 365, menos los ya tomados, a valor sueldo / 25 (art. 155). Llevan su SAC.</li></ol>
<h2>Días de vacaciones según antigüedad (art. 150)</h2><table><thead><tr><th>Antigüedad al 31/12</th><th>Días corridos</th></tr></thead><tbody><tr><td>Hasta 5 años</td><td>14</td></tr><tr><td>Más de 5 y hasta 10</td><td>21</td></tr><tr><td>Más de 10 y hasta 20</td><td>28</td></tr><tr><td>Más de 20</td><td>35</td></tr></tbody></table>
<h2>Ejemplo: renuncia el 20 de marzo de 2027</h2><p>Sueldo $1.000.000, 3 años de antigüedad, sin vacaciones tomadas en 2027.</p><table><tbody><tr><td>20 días trabajados</td><td>$1.000.000 / 30 × 20 = $666.667</td></tr><tr><td>SAC proporcional (79 días de 181)</td><td>$500.000 × 79 / 181 = $218.232</td></tr><tr><td>Vacaciones (14 × 79 / 365 = 3,03 días)</td><td>$1.000.000 / 25 × 3,03 = $121.205</td></tr><tr><td>SAC sobre vacaciones</td><td>$10.100</td></tr><tr><td><b>Total bruto</b></td><td><b>$1.016.204</b></td></tr></tbody></table>
<h2>Qué se suma si te despiden sin causa</h2><p>Indemnización por antigüedad, preaviso e integración del mes. Hacé la cuenta completa con la <a href="/calculadora-indemnizacion-despido-argentina-2027/">calculadora de indemnización y liquidación final</a> y mirá <a href="/despido-sin-causa-que-me-corresponde/">qué te corresponde en un despido sin causa</a>.</p>
<h2>Plazo de pago</h2><p>4 días hábiles desde la extinción. Si no llega, <a href="/telegrama-de-despido-modelo/">intimá por telegrama</a>. Para organizar el mes siguiente, usá la <a href="/plantilla-gastos-mensuales-excel-gratis/">planilla de gastos mensuales</a>.</p>""",
         faq=[Q("¿Si renuncio me pagan liquidación final?", "Sí: días trabajados, aguinaldo proporcional y vacaciones no gozadas proporcionales. No corresponden indemnización, preaviso ni integración."),
              Q("¿Cómo se calculan las vacaciones no gozadas?", "Días anuales según antigüedad × días trabajados en el año / 365, menos los ya gozados, multiplicado por sueldo / 25."),
              Q("¿La liquidación final tiene descuentos?", "Los conceptos remunerativos (días trabajados, SAC, vacaciones) llevan aportes. Las indemnizaciones por despido no."),
              Q("¿Tengo que firmar el recibo?", "Firmá recibiendo copia. Si no estás de acuerdo con el monto, podés agregar 'en disconformidad' o 'a cuenta de mayor cantidad'.")]),
    dict(g="despido", lang="es", slug="despido-sin-causa-que-me-corresponde",
         title="Despido sin causa: qué me corresponde en 2027 (lista completa)",
         desc="Qué te corresponde si te despiden sin causa en Argentina: indemnización art. 245, preaviso, integración, SAC, vacaciones y certificados, con plazos y qué hacer primero.",
         h1="Despido sin causa: qué me corresponde",
         lead="Si te despidieron sin causa y pasaste el período de prueba, te corresponden siete conceptos y dos certificados. Esta es la lista, con lo que tenés que hacer en los primeros días.",
         pdf="dv-checklist-despido-sin-causa.pdf", pdf_t="Checklist: primeros 10 días después de un despido",
         check=["Guardar la comunicación de despido (carta documento, mail, mensaje)", "No firmar renuncias ni acuerdos sin leerlos", "Calcular la indemnización estimada", "Esperar el pago (4 días hábiles) y revisar el recibo", "Pedir certificado de trabajo y constancia de aportes", "Intimar por telegrama si no pagan", "Consultar abogado laboralista o sindicato", "Pedir la prestación por desempleo en ANSES si corresponde", "Revisar obra social: cobertura extendida tras el despido", "Rearmar el presupuesto con la indemnización"],
         cuerpo="""<h2>La lista</h2><ol><li><b>Indemnización por antigüedad</b> (art. 245): un sueldo por año o fracción mayor de 3 meses, con tope de convenio.</li><li><b>Preaviso</b> (si no te lo dieron): 1 o 2 meses según tengas hasta 5 años o más.</li><li><b>Integración del mes de despido</b> (si no hubo preaviso).</li><li><b>Días trabajados del mes.</b></li><li><b>SAC proporcional</b> y, habitualmente, SAC sobre preaviso e integración.</li><li><b>Vacaciones no gozadas</b> proporcionales con su SAC.</li><li><b>Certificado de trabajo y constancia de aportes</b> (art. 80).</li></ol>
<h2>Qué hacer primero</h2><ul><li>No firmes nada que diga “renuncia” ni un acuerdo por menos sin asesorarte. Los acuerdos válidos se homologan ante la autoridad (SECLO en CABA, ministerios provinciales).</li><li>Calculá el monto esperado con la <a href="/calculadora-indemnizacion-despido-argentina-2027/">calculadora de indemnización 2027</a>.</li><li>Si el despido fue verbal, mandá un <a href="/telegrama-de-despido-modelo/">telegrama intimando aclaración</a>.</li><li>Averiguá en ANSES la prestación por desempleo y en tu obra social la cobertura posterior al despido.</li></ul>
<h2>Despido con causa, indirecto o en período de prueba</h2><p>Con causa: solo liquidación final, salvo que la causa no se pruebe. Despido indirecto: si te das por despedido por un incumplimiento grave del empleador (por ejemplo, no registrarte o no pagarte), corresponden las mismas indemnizaciones que sin causa, pero tenés que intimar antes. Período de prueba (6 meses): solo liquidación final.</p>
<p>Cómo se arma cada número: <a href="/liquidacion-final-como-se-calcula/">liquidación final paso a paso</a>. Plazos: <a href="/plazos-para-reclamar-despido-argentina/">cuánto tiempo tenés para reclamar</a>. Si la indemnización tiene que durar varios meses, armá un <a href="/plan-para-salir-de-deudas-2027/">plan de deudas</a> y un <a href="/cuanto-debe-ser-el-fondo-de-emergencia/">fondo de emergencia</a>.</p>""",
         faq=[Q("¿Cuánto me corresponde por un despido sin causa?", "Un sueldo por año trabajado (o fracción mayor de 3 meses) más preaviso, integración, días trabajados, SAC y vacaciones proporcionales. La calculadora lo estima con tus datos."),
              Q("¿Me corresponde indemnización si tenía menos de 6 meses?", "En el período de prueba (6 meses, o más si el convenio lo amplía) no corresponden indemnización por antigüedad, preaviso ni integración; sí la liquidación final."),
              Q("¿Puedo cobrar el seguro de desempleo?", "Si fuiste despedido sin causa y tenés los aportes mínimos, podés pedir la prestación por desempleo en ANSES dentro de los plazos que fija el organismo."),
              Q("¿Conviene aceptar un acuerdo?", "Puede convenir si el monto es razonable y se homologa ante la autoridad laboral. Compará antes con lo que te correspondería y asesorate.")]),
    dict(g="despido", lang="es", slug="plazos-para-reclamar-despido-argentina",
         title="Plazos para reclamar un despido en Argentina: prescripción y fechas clave",
         desc="Cuánto tiempo tenés para reclamar un despido o una liquidación final: prescripción de 2 años (art. 256 LCT), 4 días hábiles de pago, certificados y conciliación previa.",
         h1="Plazos para reclamar un despido en Argentina",
         lead="Los créditos laborales prescriben a los 2 años, pero hay plazos mucho más cortos que conviene no dejar pasar. Esta es la línea de tiempo desde el día del despido.",
         pdf="dv-checklist-plazos-despido.pdf", pdf_t="Checklist: calendario de plazos después del despido",
         check=["Día 0: fecha de despido anotada", "Día 4 hábil: vence el pago de la liquidación", "Día 5–10: telegrama si no pagaron", "Día 30 corrido: pedir certificados art. 80 si no los entregaron", "Pedir turno de conciliación previa (SECLO u organismo provincial)", "Junta toda la prueba: recibos, chats, testigos", "Anotar fecha límite: 2 años desde que cada crédito es exigible", "Consultar abogado mucho antes del vencimiento"],
         cuerpo="""<h2>Línea de tiempo</h2><table><thead><tr><th>Plazo</th><th>Qué pasa</th><th>Norma</th></tr></thead><tbody>
<tr><td>4 días hábiles</td><td>Vence el pago de la liquidación final e indemnizaciones</td><td>Arts. 255 bis y 128 LCT</td></tr>
<tr><td>30 días corridos</td><td>Si no te dieron el certificado de trabajo, podés intimar su entrega</td><td>Art. 80 LCT y su reglamentación</td></tr>
<tr><td>Durante el trámite administrativo</td><td>El reclamo ante la autoridad del trabajo interrumpe la prescripción, por no más de 6 meses</td><td>Art. 257 LCT</td></tr>
<tr><td>2 años</td><td>Prescriben las acciones por créditos laborales</td><td>Art. 256 LCT</td></tr></tbody></table>
<h2>Conciliación previa</h2><p>En la Ciudad de Buenos Aires, antes de un juicio laboral hay que pasar por el SECLO (Ley 24.635), donde las partes intentan un acuerdo con un conciliador. Varias provincias tienen instancias parecidas. Es gratis para el trabajador y un acuerdo homologado ahí tiene valor de cosa juzgada.</p>
<h2>Errores que hacen perder plata</h2><ul><li>Esperar meses a que “se arregle” y dejar correr la prescripción.</li><li>Darse por despedido sin haber intimado antes.</li><li>Firmar un acuerdo privado sin homologar.</li><li>Perder recibos y chats: la prueba se junta al principio.</li></ul>
<p>Para saber cuánto reclamar usá la <a href="/calculadora-indemnizacion-despido-argentina-2027/">calculadora de indemnización</a>; para el primer paso, los <a href="/telegrama-de-despido-modelo/">modelos de telegrama</a>. Repasá también <a href="/despido-sin-causa-que-me-corresponde/">qué te corresponde</a>.</p>""",
         faq=[Q("¿Cuánto tiempo tengo para reclamar una indemnización por despido?", "Dos años desde que el crédito es exigible (art. 256 LCT). No esperes al final: la prueba y las intimaciones se hacen al principio."),
              Q("¿El reclamo en el SECLO frena la prescripción?", "El reclamo ante la autoridad administrativa del trabajo interrumpe la prescripción mientras dura el trámite, por un máximo de 6 meses (art. 257)."),
              Q("¿Cuándo tienen que pagarme la liquidación?", "Dentro de los 4 días hábiles desde la extinción del contrato."),
              Q("¿Necesito abogado para reclamar?", "Para la conciliación y el juicio es lo recomendable. Hay patrocinio gratuito en el Ministerio de Trabajo, colegios de abogados y sindicatos.")]),
    # ------------------------------------------------------------------ SEPARACIÓN CON HIJOS (ES)
    dict(g="hijos", lang="es", slug="plan-de-parentalidad-modelo",
         title="Plan de parentalidad modelo 2027 (Argentina y genérico) para completar",
         desc="Modelo de plan de parentalidad para padres separados: qué debe incluir según el art. 655 del Código Civil, calendario, comunicación, vacaciones y fechas especiales. Checklist PDF gratis.",
         h1="Plan de parentalidad: modelo para completar",
         lead="El plan de parentalidad es el acuerdo que ordena la vida de los hijos después de la separación: dónde viven, cuándo están con cada uno, cómo se reparten las responsabilidades y cómo se comunican. Este modelo sigue el art. 655 del Código Civil y Comercial y sirve como guía en cualquier país.",
         pdf="dv-checklist-plan-de-parentalidad.pdf", pdf_t="Checklist: qué tiene que decir tu plan de parentalidad",
         check=["Modalidad de cuidado (compartido alternado, indistinto o unipersonal)", "Domicilio de referencia de los hijos", "Calendario semanal: días, horarios, quién busca y lleva", "Vacaciones de verano e invierno", "Fiestas, cumpleaños, Día del Padre / de la Madre", "Escuela: inscripción, reuniones, actos", "Salud: obra social, turnos, urgencias", "Actividades extra y quién las paga", "Comunicación entre padres (canal, frecuencia)", "Comunicación de los hijos con el otro progenitor", "Viajes y autorizaciones", "Nuevas parejas y mudanzas", "Revisión del plan (cada 6 o 12 meses)", "Cómo resolver desacuerdos (mediación)"],
         cuerpo="""<h2>Qué tiene que incluir (art. 655 CCyC)</h2><ul><li>Lugar y tiempo en que el hijo permanece con cada progenitor.</li><li>Responsabilidades que cada uno asume.</li><li>Régimen de vacaciones, días festivos y otras fechas significativas para la familia.</li><li>Régimen de relación y comunicación con el hijo cuando reside con el otro progenitor.</li></ul><p>El código prefiere el cuidado personal compartido (art. 651) y establece que el plan puede modificarse según las necesidades del grupo familiar y del hijo en sus distintas etapas, y que los hijos deben participar según su edad y grado de madurez.</p>
<h2>Modelo de cláusulas</h2><ol><li><b>Cuidado:</b> “Las partes acuerdan el cuidado personal compartido en modalidad [alternada/indistinta]. El domicilio de referencia de [nombres] será [domicilio].”</li><li><b>Calendario:</b> “Los hijos estarán con [A] de lunes a miércoles y con [B] de jueves a domingo, alternando fines de semana. Quien recibe, busca en la escuela.”</li><li><b>Vacaciones:</b> “Las vacaciones de verano se dividen en dos quincenas por progenitor; las de invierno, una semana cada uno. En años pares elige primero [A]; en impares, [B].”</li><li><b>Fiestas:</b> “24/12 con [A] y 25/12 con [B] en años pares, a la inversa en impares. Cumpleaños de cada hijo: compartido o la mitad del día con cada uno.”</li><li><b>Comunicación:</b> “Los hijos podrán comunicarse por videollamada con el otro progenitor todos los días entre las 19 y las 20.”</li><li><b>Decisiones:</b> “Escuela, salud no urgente, religión y viajes al exterior se deciden de común acuerdo.”</li><li><b>Revisión:</b> “Las partes revisarán este plan cada 12 meses o ante un cambio importante.”</li></ol>
<h2>Para que funcione</h2><p>Sumá un acuerdo de gastos claro (mirá <a href="/como-dividir-gastos-de-los-hijos/">cómo dividir los gastos de los hijos</a> y la <a href="/cuota-alimentaria-calculo-orientativo/">cuota alimentaria orientativa</a>) y un calendario compartido; para el año completo te sirve el <a href="/calendario-2027-feriados-argentina-pdf/">calendario 2027 con feriados</a>. Para homologarlo, presentalo con patrocinio letrado ante el juzgado de familia o en la mediación previa.</p>""",
         faq=[Q("¿Qué es un plan de parentalidad?", "Es el acuerdo entre progenitores separados que organiza el cuidado de los hijos: tiempos con cada uno, responsabilidades, vacaciones, fechas especiales y comunicación (art. 655 CCyC)."),
              Q("¿Es obligatorio homologarlo?", "Para que sea exigible conviene homologarlo judicialmente. Sin homologar sirve como acuerdo entre las partes, pero es más difícil hacerlo cumplir."),
              Q("¿Los hijos opinan?", "Sí: el código establece que deben participar en el plan y en su modificación según su edad y grado de madurez."),
              Q("¿Se puede cambiar después?", "Sí, el plan es modificable cuando cambian las necesidades de la familia o la etapa de los hijos.")]),
    dict(g="hijos", lang="es", slug="como-dividir-gastos-de-los-hijos", calc="sp",
         title="Cómo dividir los gastos de los hijos entre padres separados (calculadora)",
         desc="Cómo repartir los gastos de los hijos después de la separación: método proporcional a los ingresos, qué gastos incluir, cómo registrarlos y calculadora gratis.",
         h1="Cómo dividir los gastos de los hijos después de separarse",
         lead="La forma más usada y más justa es repartir en proporción a los ingresos de cada progenitor, teniendo en cuenta también quién hace las tareas de cuidado. Cargá los números y mirá cuánto pone cada uno.",
         pdf="dv-checklist-gastos-de-los-hijos.pdf", pdf_t="Checklist: gastos de los hijos para acordar",
         check=["Alimentos y artículos de limpieza", "Vivienda (parte proporcional de alquiler y servicios)", "Escuela: cuota, matrícula, útiles, uniforme", "Salud: obra social, prepaga, medicamentos, ortodoncia", "Ropa y calzado", "Transporte", "Actividades (deporte, idiomas, música)", "Cumpleaños y regalos", "Celular e internet", "Vacaciones", "Cuidado (niñera, guardería)", "Gastos extraordinarios: cómo se aprueban", "Fecha y forma de pago", "Registro compartido de gastos"],
         cuerpo="""<h2>El método proporcional</h2><p>Se suman los ingresos netos de los dos, se calcula qué porcentaje aporta cada uno y se aplica ese porcentaje a los gastos de los hijos. Ejemplo: A gana $1.500.000 y B $900.000; A aporta el 62,5 % y B el 37,5 %. Con $600.000 de gastos, A pone $375.000 y B $225.000.</p>
<h2>Gastos ordinarios y extraordinarios</h2><p><b>Ordinarios</b> son los de todos los meses (comida, escuela, salud, ropa, transporte). <b>Extraordinarios</b> son imprevistos o grandes (una cirugía, un viaje de estudios, ortodoncia): conviene acordar que se consultan antes y se reparten con el mismo porcentaje.</p>
<h2>Las tareas de cuidado también cuentan</h2><p>En Argentina el Código Civil reconoce que las tareas cotidianas de cuidado del progenitor que convive con el hijo tienen valor económico y constituyen un aporte a su manutención (art. 660). Por eso el que convive más tiempo suele aportar menos dinero en efectivo.</p>
<h2>Cómo evitar peleas</h2><ul><li>Una sola planilla compartida con fecha, concepto, monto, quién pagó y comprobante.</li><li>Un día fijo de ajuste mensual.</li><li>Actualizar montos con la inflación cada trimestre o semestre.</li></ul><p>La lógica es la misma que en una pareja: mirá <a href="/gastos-proporcionales-en-pareja/">gastos proporcionales</a> y la <a href="/dividir-gastos-en-pareja-excel/">planilla para dividir gastos</a>. Si hay que fijar un monto formal, leé <a href="/cuota-alimentaria-calculo-orientativo/">cuota alimentaria: cálculo orientativo</a> y ordená los tiempos con el <a href="/plan-de-parentalidad-modelo/">plan de parentalidad</a>.</p>""",
         faq=[Q("¿Cómo se dividen los gastos de los hijos si los padres ganan distinto?", "En proporción a los ingresos: cada uno aporta el porcentaje que su ingreso representa sobre el total de los dos."),
              Q("¿El que vive con los hijos tiene que poner plata?", "Sí, ambos progenitores tienen obligación alimentaria, pero las tareas de cuidado del conviviente tienen valor económico y cuentan como aporte (art. 660 CCyC)."),
              Q("¿Qué es un gasto extraordinario?", "Un gasto imprevisto o no periódico, como una cirugía o un viaje escolar. Conviene acordar que se consulten antes y se repartan en la misma proporción."),
              Q("¿La calculadora guarda mis datos?", "No, todo se calcula en tu navegador.")]),
    dict(g="hijos", lang="es", slug="cuota-alimentaria-calculo-orientativo", calc="sp",
         title="Cuota alimentaria 2027: cálculo orientativo y qué tiene en cuenta el juez",
         desc="Cómo se calcula de forma orientativa la cuota alimentaria en Argentina: necesidades del hijo, ingresos de ambos padres, canasta de crianza del INDEC y tareas de cuidado.",
         h1="Cuota alimentaria: cálculo orientativo",
         lead="En Argentina no hay un porcentaje fijo por ley. La cuota surge de las necesidades del hijo y de los recursos de cada progenitor. Este método te da un número razonable para empezar a negociar o para llevar a la mediación.",
         pdf="dv-checklist-cuota-alimentaria.pdf", pdf_t="Checklist: datos para calcular la cuota alimentaria",
         check=["Lista de gastos mensuales reales del hijo con comprobantes", "Canasta de crianza INDEC del mes como referencia", "Ingresos netos de ambos progenitores (recibos, facturación)", "Quién convive y cuánto tiempo pasa con cada uno", "Gastos de salud y obra social", "Escuela y actividades", "Vivienda: parte proporcional", "Forma de pago y fecha", "Mecanismo de actualización (trimestral, por índice)", "Gastos extraordinarios: cómo se reparten", "Mediación previa obligatoria (según jurisdicción)"],
         cuerpo="""<h2>Qué dice la ley</h2><ul><li>Ambos progenitores tienen la obligación de alimentar a sus hijos según su condición y fortuna (art. 658 CCyC), hasta los 21 años (y hasta los 25 si estudian, con ciertas condiciones).</li><li>Los alimentos incluyen manutención, educación, esparcimiento, vestimenta, habitación, asistencia, gastos de enfermedad y para adquirir una profesión u oficio (art. 659).</li><li>Las tareas de cuidado del progenitor conviviente tienen valor económico (art. 660).</li></ul>
<h2>Cálculo orientativo en 3 pasos</h2><ol><li><b>Necesidades del hijo:</b> sumá los gastos reales del mes. Como referencia, el INDEC publica cada mes la <em>canasta de crianza</em> por franja de edad (bienes, servicios y costo del tiempo de cuidado).</li><li><b>Proporción de ingresos:</b> calculá qué porcentaje del ingreso total de los dos aporta el progenitor no conviviente (la calculadora lo hace).</li><li><b>Ajuste por cuidado:</b> el conviviente aporta en especie y en tiempo; por eso la cuota en dinero suele acercarse a la parte proporcional del no conviviente sobre los gastos.</li></ol>
<p>Ejemplo: gastos de $600.000; el no conviviente gana $1.500.000 y el conviviente $900.000 → 62,5 % → cuota orientativa cercana a $375.000 por mes, más la mitad o la parte proporcional de los extraordinarios.</p>
<h2>Cómo se fija formalmente</h2><p>Por acuerdo homologado o por sentencia. En muchas jurisdicciones antes hay una mediación obligatoria. Si hay urgencia se puede pedir una cuota provisoria. Acordá también cómo se actualiza: con inflación alta, una cuota fija pierde valor en pocos meses.</p>
<p>Ordená el resto del acuerdo con el <a href="/plan-de-parentalidad-modelo/">plan de parentalidad modelo</a> y el método de <a href="/como-dividir-gastos-de-los-hijos/">división de gastos de los hijos</a>; para tu propio presupuesto, la <a href="/plantilla-presupuesto-personal/">plantilla de presupuesto personal</a>.</p>""",
         faq=[Q("¿Qué porcentaje del sueldo es la cuota alimentaria?", "La ley no fija un porcentaje. El juez evalúa necesidades del hijo y recursos de ambos padres; los porcentajes que circulan son solo referencias de la práctica."),
              Q("¿Qué es la canasta de crianza del INDEC?", "Es un valor mensual que publica el INDEC con el costo de bienes, servicios y tiempo de cuidado de niños y adolescentes por franja de edad. Se usa como referencia en acuerdos y juicios."),
              Q("¿Hasta qué edad se paga?", "Hasta los 21 años, y hasta los 25 si el hijo estudia o se capacita y eso le impide mantenerse (art. 663 CCyC)."),
              Q("¿Este cálculo es el que va a fijar el juez?", "No necesariamente. Es una estimación para negociar con datos. No es asesoramiento legal.")]),
    # ------------------------------------------------------------------ SEPARACIÓN CON HIJOS (EN)
    dict(g="hijos", lang="en", slug="co-parenting-plan-template",
         title="Co-Parenting Plan Template 2027 (Free Printable Checklist)",
         desc="Free co-parenting plan template: custody schedule, decision-making, communication rules, holidays, expenses and how to resolve disputes. Printable PDF checklist.",
         h1="Co-parenting plan template",
         lead="A good co-parenting plan answers the questions that cause fights before they come up: where the kids sleep, who decides what, how you talk to each other and who pays for what. Use this outline to draft yours.",
         pdf="dv-co-parenting-plan-checklist.pdf", pdf_t="Checklist: what your co-parenting plan should cover",
         check=["Custody type (joint / sole, legal / physical)", "Regular weekly schedule and exchange times", "Exchange location and who drives", "Holiday and school-break schedule", "Birthdays, Mother's Day, Father's Day", "Decision-making: education, health, religion", "Communication method between parents", "Kids' calls/video with the other parent", "Child expenses and how they're split", "Travel and passports", "New partners and introductions", "Relocation notice", "Dispute resolution (mediation first)", "Review date"],
         cuerpo="""<h2>The 8 sections every plan needs</h2><ol><li><b>Custody:</b> legal custody (who makes major decisions) and physical custody (where the children live).</li><li><b>Parenting time:</b> the regular schedule, e.g. 2-2-3, alternating weeks or every other weekend.</li><li><b>Exchanges:</b> time, place and who transports.</li><li><b>Holidays and breaks:</b> see the <a href="/en/parenting-plan-holiday-schedule/">holiday schedule guide</a>.</li><li><b>Decisions:</b> which are joint (school, non-emergency medical, religion) and which each parent makes alone during their time.</li><li><b>Communication:</b> one channel (a co-parenting app or email), response time, no messages through the kids.</li><li><b>Money:</b> child support plus how extra costs are split — see <a href="/en/how-to-split-child-expenses-after-divorce/">how to split child expenses</a>.</li><li><b>Changes and disputes:</b> how much notice for schedule swaps or a move, and mediation before court.</li></ol>
<h2>Common weekly schedules</h2><table><thead><tr><th>Schedule</th><th>How it works</th><th>Works best when</th></tr></thead><tbody><tr><td>Alternating weeks</td><td>One full week with each parent</td><td>Older kids, parents live close to school</td></tr><tr><td>2-2-3</td><td>2 days A, 2 days B, 3 days A, then flip</td><td>Younger kids who shouldn't go a week without a parent</td></tr><tr><td>Every other weekend</td><td>Weekdays with one parent, alternating weekends with the other</td><td>Parents live far apart</td></tr></tbody></table>
<p>Courts in the US decide on the “best interests of the child,” and most will approve a plan both parents agree on. Keep a shared calendar — the <a href="/en/printable-2027-calendar/">printable 2027 calendar</a> works for marking exchanges.</p>""",
         faq=[Q("What should a co-parenting plan include?", "Custody type, the weekly schedule, exchanges, holidays, decision-making, communication rules, how expenses are split and how you'll handle changes and disputes."),
              Q("Do I need a lawyer to make a parenting plan?", "Not to draft one, but have it reviewed before filing so it matches your state's forms and rules."),
              Q("What's the best custody schedule for young children?", "Many families use 2-2-3 or 2-2-5-5 so kids don't go long without seeing either parent. Age, distance and work schedules matter most."),
              Q("Is the template free?", "Yes — the checklist is a free PDF with no sign-up.")]),
    dict(g="hijos", lang="en", slug="parenting-plan-holiday-schedule",
         title="Parenting Plan Holiday Schedule: Even/Odd Year Examples (2027)",
         desc="How to write a parenting plan holiday schedule: even/odd year alternation, splitting the day, Thanksgiving, Christmas, spring break and summer, with 2027 dates.",
         h1="Parenting plan holiday schedule (with 2027 dates)",
         lead="Holidays are where most co-parenting conflicts start. The fix is a schedule written in advance — usually alternating even and odd years — that overrides the regular weekly plan.",
         pdf="dv-holiday-schedule-checklist.pdf", pdf_t="Checklist: holidays to put in your parenting plan",
         check=["New Year's Eve / Day", "MLK Day weekend", "Presidents' Day weekend", "Spring break", "Easter", "Mother's Day / Father's Day", "Memorial Day weekend", "Fourth of July", "Summer vacation weeks + notice deadline", "Labor Day weekend", "Halloween", "Thanksgiving", "Christmas Eve / Day", "Winter break split", "Children's birthdays", "Exchange times for each holiday"],
         cuerpo="""<h2>Three ways to split holidays</h2><ul><li><b>Alternate by year:</b> Parent A has Thanksgiving in odd years, Parent B in even years. Simple and fair over time.</li><li><b>Split the day:</b> Christmas Eve with one parent, Christmas Day with the other (swap each year). Works when parents live close.</li><li><b>Fixed holidays:</b> Mother's Day always with Mom, Father's Day always with Dad; each parent's own birthday with that parent.</li></ul>
<h2>Example schedule (2027 is an odd year)</h2><table><thead><tr><th>Holiday (2027 date)</th><th>Odd years</th><th>Even years</th></tr></thead><tbody>
<tr><td>Easter (Sun, Mar 28)</td><td>Parent A</td><td>Parent B</td></tr><tr><td>Mother's Day (Sun, May 9)</td><td colspan="2">Mother, 9 a.m.–7 p.m.</td></tr><tr><td>Memorial Day weekend (May 29–31)</td><td>Parent B</td><td>Parent A</td></tr><tr><td>Father's Day (Sun, Jun 20)</td><td colspan="2">Father, 9 a.m.–7 p.m.</td></tr><tr><td>Fourth of July (Sun)</td><td>Parent A</td><td>Parent B</td></tr><tr><td>Labor Day weekend (Sep 4–6)</td><td>Parent B</td><td>Parent A</td></tr><tr><td>Thanksgiving (Thu, Nov 25) Wed 6 p.m.–Sun 6 p.m.</td><td>Parent A</td><td>Parent B</td></tr><tr><td>Christmas Eve (Dec 24) noon–Dec 25 noon</td><td>Parent B</td><td>Parent A</td></tr><tr><td>Christmas Day (Dec 25) noon–Dec 26 noon</td><td>Parent A</td><td>Parent B</td></tr></tbody></table>
<h2>Write it so it can't be misread</h2><ul><li>State exact start and end times, not just “the holiday”.</li><li>Say that holiday time overrides the regular schedule and the regular schedule resumes afterwards.</li><li>Set a deadline (e.g. April 1) to choose summer vacation weeks.</li><li>Define school breaks by the school district calendar.</li></ul>
<p>Put the rest of the plan together with the <a href="/en/co-parenting-plan-template/">co-parenting plan template</a> and mark every exchange on the <a href="/en/printable-2027-calendar/">2027 printable calendar</a>.</p>""",
         faq=[Q("What is a typical holiday schedule in a parenting plan?", "Most plans alternate major holidays by even and odd years, keep Mother's Day and Father's Day fixed, and split winter break in half."),
              Q("Does the holiday schedule override the regular schedule?", "It should — write that holiday time takes priority and the regular rotation resumes afterward."),
              Q("How do we split Christmas?", "Common options: alternate the whole holiday each year, or split Christmas Eve and Christmas Day and swap annually."),
              Q("When is Thanksgiving 2027?", "Thursday, November 25, 2027.")]),
    dict(g="hijos", lang="en", slug="how-to-split-child-expenses-after-divorce", calc="sp",
         title="How to Split Child Expenses After Divorce (Calculator + Checklist)",
         desc="How divorced or separated parents split child expenses: proportional-to-income method, what counts as an extra expense, how to track and reimburse. Free calculator.",
         h1="How to split child expenses after divorce",
         lead="Child support covers the basics, but braces, sports, school trips and daycare cause most money fights. The standard fix is to split extras in proportion to income — enter your numbers to see each parent's share.",
         pdf="dv-child-expenses-checklist.pdf", pdf_t="Checklist: child expenses to agree on",
         check=["Health insurance premiums for the kids", "Uninsured medical, dental, orthodontics, therapy", "Childcare / daycare / after-school", "School fees, supplies, field trips", "Extracurriculars and equipment", "Clothing (if not covered by support)", "Phone and devices", "Car, insurance and gas for teens", "Summer camp", "College savings", "Approval rule for big expenses", "Reimbursement deadline (e.g. 30 days)", "Shared tracking sheet or app"],
         cuerpo="""<h2>The proportional method</h2><p>Add both parents' net incomes and find each parent's percentage. Example: A earns $5,200 and B $3,400 a month → A pays 60% and B 40% of shared child expenses. Most US states calculate child support with an <b>income shares</b> model built on the same idea; a few use a percentage of the paying parent's income.</p>
<h2>Support vs. add-on expenses</h2><p>Child support usually covers food, housing and everyday costs. Many orders treat health insurance, uninsured medical costs and work-related childcare as <b>add-ons</b> split by percentage. Extracurriculars, camps and school trips are often left to agreement — so put them in writing.</p>
<h2>Rules that prevent fights</h2><ul><li>Big expenses (say, over $200) need written approval before they're incurred.</li><li>Receipts go into one shared sheet or app within 7 days.</li><li>Reimbursement is due within 30 days.</li><li>Review the split once a year or when either income changes significantly.</li></ul>
<p>The same math is behind <a href="/en/tools/split-expenses-couple-calculator/">splitting expenses as a couple</a>. Organize the rest with the <a href="/en/co-parenting-plan-template/">co-parenting plan template</a>, and rebuild your own budget with a <a href="/en/zero-based-budget-template/">zero-based budget</a>.</p>""",
         faq=[Q("How do divorced parents split child expenses?", "Usually in proportion to income: each parent pays the share their income represents of the combined total. Some orders split certain costs 50/50."),
              Q("Are extracurricular activities included in child support?", "It depends on the state and the order. Many treat them as extras split by agreement, so spell them out in your plan."),
              Q("What if the other parent won't pay their share?", "Keep receipts and written requests. If the expense is in a court order, you can ask the court to enforce it."),
              Q("Does the calculator store my data?", "No — everything runs in your browser.")]),
    # ------------------------------------------------------------------ DEUDAS (EN)
    dict(g="deudas", lang="en", slug="debt-settlement-letter-template",
         title="Debt Settlement Letter Template (Free, With Example Offer)",
         desc="Free debt settlement letter template to offer a lump-sum payoff for less than you owe: what to include, how much to offer, tax rules (1099-C) and mistakes to avoid.",
         h1="Debt settlement letter template",
         lead="A settlement letter offers a creditor or collector a lump sum to close a debt for less than the full balance. Here's a template, what to offer and how to protect yourself before you pay a cent.",
         pdf="dv-debt-settlement-checklist.pdf", pdf_t="Checklist: before you send a settlement offer",
         check=["Confirm who owns the debt now (original creditor or collector)", "Request debt validation if it's a collector", "Check the statute of limitations in your state", "Know your lump sum: money you actually have", "Start low (often 25–30%) and leave room", "Send by certified mail; keep copies", "Get the agreement IN WRITING before paying", "Agreement says 'settled in full' / 'paid as agreed'", "Pay by traceable method, never give bank access", "Keep the paid-in-full letter forever", "Expect a 1099-C if $600+ is forgiven", "Check your credit report 30–60 days later"],
         cuerpo="""<h2>Template</h2><blockquote><p>[Your name] · [Address] · [Date]<br>[Creditor/collector name and address]<br>Re: Account number ending in [XXXX]</p><p>I am writing about the above account, which has a balance of $[amount]. Due to [brief hardship: job loss, medical bills, reduced income], I am unable to pay the full balance. I am offering a lump-sum payment of $[offer] as settlement in full of this account.</p><p>If you accept, please send written confirmation that this payment will settle the account in full, that no further balance will be owed or sold, and how the account will be reported to the credit bureaus. Upon receipt of that written agreement I will pay within [10] days.</p><p>This letter is not an acknowledgment that I owe this debt or a promise to pay beyond the terms above.</p><p>Sincerely, [Name]</p></blockquote>
<h2>How much to offer</h2><p>There's no fixed rule. Collectors who bought old debt cheaply often accept far less than original creditors; original creditors are likelier to settle once an account is several months past due. Many people open around 25–30% and settle somewhere in the middle. Only offer money you can pay immediately.</p>
<h2>Watch out for</h2><ul><li><b>Taxes:</b> forgiven debt of $600 or more is usually reported on Form 1099-C and may be taxable income unless you qualify for an exclusion such as insolvency (IRS Form 982).</li><li><b>Old debts:</b> in some states, a payment or written acknowledgment can restart the statute of limitations.</li><li><b>Credit reporting:</b> a settled account typically shows as “settled for less than full balance”. Negative items can stay up to 7 years from the original delinquency.</li></ul>
<p>Still current on your cards? Try <a href="/en/how-to-negotiate-credit-card-debt/">negotiating a lower rate or hardship plan</a> first. Dealing with a collection on your report? See the <a href="/en/pay-for-delete-letter/">pay-for-delete letter</a>. Plan the rest with the <a href="/en/guides/debt-snowball-spreadsheet-free/">debt snowball spreadsheet</a>.</p>""",
         faq=[Q("What percentage will creditors accept in a debt settlement?", "It varies widely. Collectors that bought old debt may accept well under half; original creditors usually want more. Start low and negotiate."),
              Q("Is settled debt taxable?", "Often yes: forgiven amounts of $600 or more are usually reported on a 1099-C and may count as income unless an exclusion such as insolvency applies."),
              Q("Will settling a debt hurt my credit?", "A settled account is reported as settled for less than the full balance, which is better than unpaid but worse than paid in full."),
              Q("Should I pay before getting the agreement in writing?", "No. Get written confirmation of the amount and terms first, then pay by a traceable method.")]),
    dict(g="deudas", lang="en", slug="how-to-negotiate-credit-card-debt",
         title="How to Negotiate Credit Card Debt: Scripts for Lower APR & Hardship Plans",
         desc="Step-by-step guide to negotiating credit card debt: call scripts for a lower APR, hardship programs, payment plans and lump-sum settlements, plus what to ask for in writing.",
         h1="How to negotiate credit card debt",
         lead="Card issuers negotiate more than most people think — especially if you call before you fall far behind. Here's what to ask for, in what order, and the exact words to use.",
         pdf="dv-credit-card-negotiation-checklist.pdf", pdf_t="Checklist: credit card negotiation call",
         check=["List every card: balance, APR, minimum, status", "Know your real monthly budget for payments", "Call the number on the back; ask for hardship or retention", "Ask 1: lower APR", "Ask 2: hardship program (reduced APR/payment for a period)", "Ask 3: waive late fees", "Ask 4: lump-sum settlement (only if far behind)", "Write down name, date, ID of the rep", "Ask for the terms in writing", "Set up autopay for the new amount", "Consider a nonprofit credit counselor (DMP)"],
         cuerpo="""<h2>What you can ask for</h2><table><thead><tr><th>Option</th><th>Best when</th><th>Credit impact</th></tr></thead><tbody><tr><td>Lower APR</td><td>You're current and have a decent history</td><td>None</td></tr><tr><td>Hardship program</td><td>Temporary income drop (job loss, illness)</td><td>Card may be closed or frozen</td></tr><tr><td>Debt management plan (nonprofit)</td><td>Several cards, steady income</td><td>Cards closed; on-time payments help over time</td></tr><tr><td>Lump-sum settlement</td><td>Seriously behind and you have cash</td><td>Reported as settled; negative</td></tr></tbody></table>
<h2>Call script</h2><blockquote><p>“Hi, I've been a customer since [year]. I'm calling because my [income dropped / expenses went up] and I want to keep paying you, but I need help. What hardship programs or rate reductions can you offer on this account?”</p><p>If they offer nothing: “I'm comparing a balance transfer offer at a lower rate. Is there anything you can do on the APR to keep my business?”</p><p>Before hanging up: “Can you send me those terms in writing, and confirm how this will be reported to the credit bureaus?”</p></blockquote>
<h2>Tips</h2><ul><li>Call early — before 60 days late you have more options.</li><li>Be specific about what you can afford each month.</li><li>If the first rep says no, call back another day or ask for a supervisor.</li><li>Avoid for-profit “debt relief” companies that charge before settling anything.</li></ul>
<p>If you're already in collections, use the <a href="/en/debt-settlement-letter-template/">debt settlement letter template</a>; to clean up a paid collection, see <a href="/en/pay-for-delete-letter/">pay for delete</a>. Pick a payoff order with the <a href="/en/guides/debt-snowball-spreadsheet-free/">debt snowball</a> and keep bills on track with the <a href="/en/bill-tracker-printable/">bill tracker</a>.</p>""",
         faq=[Q("Can you negotiate credit card debt yourself?", "Yes. Call the issuer, explain your situation and ask for a lower APR, a hardship program or, if you're far behind, a settlement."),
              Q("Will asking for a lower interest rate hurt my credit?", "Asking doesn't. Hardship programs may close or freeze the card, and settlements are reported negatively."),
              Q("What is a credit card hardship program?", "A temporary arrangement — often lower APR, reduced payments or waived fees for several months — for customers with a documented hardship."),
              Q("Is a nonprofit debt management plan worth it?", "It can be if you have several cards and steady income: the agency negotiates lower rates and you make one monthly payment.")]),
    dict(g="deudas", lang="en", slug="pay-for-delete-letter",
         title="Pay for Delete Letter Template (Does It Still Work in 2027?)",
         desc="Free pay-for-delete letter template asking a collector to remove a collection account in exchange for payment, plus when it works, the risks and better alternatives.",
         h1="Pay for delete letter template",
         lead="A pay-for-delete letter offers to pay a collection account if the collector agrees to remove it from your credit reports. It's legal to ask, but collectors don't have to agree — here's how to try and what to do if they say no.",
         pdf="dv-pay-for-delete-checklist.pdf", pdf_t="Checklist: pay for delete step by step",
         check=["Pull your free reports at AnnualCreditReport.com", "Confirm the collector and the amount", "Validate the debt if you haven't", "Check if the debt is past your state's statute of limitations", "Send the letter by certified mail", "Get the deletion agreement in writing, signed", "Pay only after the written agreement", "Check all three bureaus 30–60 days later", "If not deleted: dispute with the agreement attached", "Alternative: goodwill letter to the original creditor"],
         cuerpo="""<h2>Template</h2><blockquote><p>[Your name] · [Address] · [Date]<br>[Collection agency] · [Address]<br>Re: Account [number], original creditor [name], balance $[amount]</p><p>I am writing about the account above. I am prepared to pay $[amount, full or reduced] in exchange for your agreement to request deletion of all references to this account from Equifax, Experian and TransUnion.</p><p>If you agree, please sign and return this letter or send a written agreement on your letterhead. Upon receipt I will pay within [10] days by [method].</p><p>This is not an acknowledgment of the debt. If you do not agree, this offer is withdrawn.</p><p>Sincerely, [Name]</p></blockquote>
<h2>Does pay for delete still work?</h2><p>Sometimes. Collectors' agreements with the credit bureaus generally require accurate reporting, so many refuse. Smaller collectors and debt buyers agree more often than original creditors. Two things make it matter less than it used to: newer scoring models (FICO 9 and 10, VantageScore 3.0 and 4.0) ignore paid collections, and collection accounts drop off reports 7 years after the original delinquency anyway.</p>
<h2>If they say no</h2><ul><li>Pay it anyway if it's within the statute of limitations and you can — “paid” looks better to lenders than “unpaid”.</li><li>Send a goodwill letter to the original creditor asking for removal of late payments after you've paid.</li><li>Dispute anything inaccurate with the bureaus.</li></ul>
<p>For a reduced payoff, start with the <a href="/en/debt-settlement-letter-template/">debt settlement letter</a>. If your cards are still current, <a href="/en/how-to-negotiate-credit-card-debt/">negotiate the APR</a> instead. Track every balance with the <a href="/en/guides/debt-snowball-spreadsheet-free/">debt snowball spreadsheet</a>.</p>""",
         faq=[Q("Is pay for delete legal?", "Yes, it's legal to ask. Collectors aren't required to agree, and many decline because of their reporting agreements with the bureaus."),
              Q("How long does a collection stay on my credit report?", "Up to 7 years from the date of the original delinquency, whether paid or not."),
              Q("Do paid collections still hurt my score?", "Under FICO 9/10 and VantageScore 3.0/4.0, paid collections are ignored. Older FICO versions still used by many mortgage lenders may count them."),
              Q("Should I pay before they agree in writing?", "No. Get a signed written agreement first; a phone promise is hard to enforce.")]),
    # ------------------------------------------------------------------ DEUDAS (ES)
    dict(g="deudas", lang="es", slug="carta-para-negociar-deuda-de-tarjeta",
         title="Carta para negociar deuda de tarjeta de crédito: modelo gratis 2027",
         desc="Modelo de carta para negociar una deuda de tarjeta de crédito con el banco: refinanciación, quita, plan de pagos. Qué pedir, cómo dejar constancia y a dónde reclamar.",
         h1="Carta para negociar una deuda de tarjeta de crédito",
         lead="Cuando el resumen ya no entra en el sueldo, pagar solo el mínimo hace crecer la deuda por los intereses. Negociar por escrito con el banco deja constancia y suele conseguir mejores condiciones que esperar a que la deuda pase a un estudio de cobranzas.",
         pdf="dv-checklist-negociar-tarjeta.pdf", pdf_t="Checklist: negociar la deuda de tarjeta",
         check=["Último resumen: saldo, tasa (TNA y CFT), pago mínimo", "Cuánto podés pagar por mes de verdad", "Pedir refinanciación en cuotas fijas", "Pedir quita de intereses punitorios", "Pedir congelar la tarjeta (no seguir usándola)", "Mandar la propuesta por escrito y guardar copia", "Pedir el acuerdo por escrito con monto total, cuotas y CFT", "Pedir libre deuda al terminar", "Revisar tu situación en la Central de Deudores del BCRA", "Si hay abusos: Defensa del Consumidor o Usuarios Financieros BCRA"],
         cuerpo="""<h2>Modelo de carta o mail</h2><blockquote><p>[Lugar y fecha]<br>Señores [Banco / emisora de la tarjeta]<br>Ref.: Tarjeta [marca] terminada en [XXXX] – titular [nombre], DNI [número]</p><p>Me dirijo a ustedes para informar que, por [pérdida de trabajo / reducción de ingresos / problema de salud], no puedo afrontar el pago del saldo actual de $[monto]. Mi intención es cancelar la deuda, por lo que solicito:</p><p>1) Refinanciar el saldo en [12] cuotas fijas de hasta $[monto] mensuales;<br>2) La condonación de intereses punitorios y cargos por mora;<br>3) Que se me informe por escrito el costo financiero total (CFT) de la propuesta.</p><p>Alternativamente, puedo ofrecer un pago único de $[monto] como cancelación total, con entrega de libre deuda.</p><p>Quedo a la espera de su respuesta por escrito. Saludos cordiales, [Nombre, teléfono, mail]</p></blockquote>
<h2>Cómo negociar mejor</h2><ul><li><b>Antes de entrar en mora</b> el banco ofrece refinanciaciones con menos costo; después aparece un estudio de cobranzas y es más difícil.</li><li><b>Mirá el CFT</b>, no solo la cuota: una refinanciación larga puede costar más que la deuda original.</li><li><b>No uses la tarjeta</b> mientras pagás el plan.</li><li><b>Todo por escrito</b>: un acuerdo telefónico sin constancia no te protege.</li></ul>
<h2>Si el banco no responde o cobra de más</h2><p>Podés hacer un reclamo en el propio banco (todos tienen un responsable de atención al usuario de servicios financieros) y, si no lo resuelven, en Usuarios Financieros del BCRA o en Defensa del Consumidor (Ley 24.240).</p>
<p>Ordená todas tus deudas con el <a href="/plan-de-pagos-de-deudas/">plan de pagos de deudas</a>, entendé <a href="/como-salir-del-veraz/">cómo salir del Veraz</a> y llevá el control con la <a href="/plantilla-control-de-deudas-excel-gratis/">plantilla de control de deudas</a>.</p>""",
         faq=[Q("¿Se puede negociar una deuda de tarjeta con el banco?", "Sí. Los bancos ofrecen refinanciaciones en cuotas y a veces quitas de intereses, sobre todo antes de que la deuda pase a cobranza."),
              Q("¿Conviene pagar el mínimo?", "Solo como último recurso: sobre el saldo restante se cobran intereses, y la deuda puede crecer aunque pagues todos los meses."),
              Q("¿Qué es el CFT?", "El costo financiero total: incluye tasa, impuestos y cargos. Es el número para comparar propuestas."),
              Q("¿Dónde reclamo si el banco no me responde?", "Primero en el banco; después en Usuarios Financieros del BCRA o en Defensa del Consumidor.")]),
    dict(g="deudas", lang="es", slug="como-salir-del-veraz",
         title="Cómo salir del Veraz en 2027: plazos reales y pasos (Argentina)",
         desc="Cómo salir del Veraz: consulta gratis tu informe, paga o negocia la deuda, pide libre deuda y conoce los plazos legales (2 años si cancelás, 5 años como máximo). Paso a paso.",
         h1="Cómo salir del Veraz: pasos y plazos",
         lead="El Veraz (Equifax) y la Central de Deudores del BCRA muestran tu historial de pagos. No hay que “pagar para salir”: hay que regularizar la deuda y esperar los plazos que fija la ley de datos personales. Estos son los pasos.",
         pdf="dv-checklist-salir-del-veraz.pdf", pdf_t="Checklist: salir del Veraz paso a paso",
         check=["Consultar gratis la Central de Deudores del BCRA con tu CUIT/CUIL", "Pedir tu informe gratuito de Veraz (cada 6 meses es gratis)", "Listar cada deuda: acreedor, monto, situación (1 a 6)", "Verificar que los datos sean correctos", "Negociar y pagar o refinanciar", "Pedir libre deuda o constancia de cancelación por escrito", "Pedir al acreedor que informe la cancelación", "Volver a consultar en 60 días", "Si hay un error: pedir rectificación (art. 16 Ley 25.326)", "Si no responden: denuncia ante la Agencia de Acceso a la Información Pública"],
         cuerpo="""<h2>Paso 1: mirá qué dicen de vos</h2><p>Consultá gratis la Central de Deudores en el sitio del BCRA con tu CUIT o CUIL: muestra la situación con cada banco (de 1 normal a 5 irrecuperable; 6 es irrecuperable por disposición técnica). Para el informe de Veraz, la Ley 25.326 da derecho a acceder gratis a tus datos cada seis meses (art. 14).</p>
<h2>Paso 2: regularizá</h2><p>Pagá, refinanciá o negociá una quita (te sirve la <a href="/carta-para-negociar-deuda-de-tarjeta/">carta para negociar la deuda de tarjeta</a>). Pedí siempre un libre deuda o constancia de cancelación por escrito.</p>
<h2>Paso 3: los plazos</h2><table><thead><tr><th>Situación</th><th>Cuánto tiempo puede figurar</th></tr></thead><tbody><tr><td>Deuda cancelada o extinguida</td><td>2 años desde la cancelación</td></tr><tr><td>Deuda impaga</td><td>5 años como máximo desde la última información significativa</td></tr></tbody></table><p>Así lo fija el art. 26 de la Ley 25.326. Si pagaste, en el informe pasa a figurar como cancelada y los bancos ven que la regularizaste, aunque el antecedente siga visible por un tiempo.</p>
<h2>Si el dato está mal</h2><p>Podés pedir la rectificación o supresión al banco que lo informó y al Veraz (art. 16). Si no responden en el plazo legal, podés reclamar ante la Agencia de Acceso a la Información Pública.</p>
<h2>Cuidado con quienes “te sacan del Veraz”</h2><p>Nadie puede borrar legalmente un dato verdadero antes de tiempo. Desconfiá de quienes cobran por eso.</p>
<p>Organizá el pago con el <a href="/plan-de-pagos-de-deudas/">plan de pagos de deudas</a> y la <a href="/herramientas/calculadora-salir-de-deudas/">calculadora para salir de deudas</a>.</p>""",
         faq=[Q("¿Cuánto tiempo tarda en salir una deuda del Veraz?", "Si la cancelaste, hasta 2 años desde el pago. Si no la pagaste, hasta 5 años desde la última información significativa (art. 26 Ley 25.326)."),
              Q("¿Cómo consulto si estoy en el Veraz gratis?", "Tenés derecho a pedir tu informe gratis cada seis meses. La Central de Deudores del BCRA se consulta gratis online con tu CUIT o CUIL."),
              Q("¿Si pago salgo inmediatamente?", "No inmediatamente: la deuda pasa a figurar como cancelada y el antecedente puede quedar hasta 2 años. Igual mejora tu perfil ante bancos."),
              Q("¿Qué hago si figura una deuda que no es mía?", "Pedí la rectificación o supresión al informante y al Veraz por escrito; si no responden, reclamá ante la Agencia de Acceso a la Información Pública.")]),
    dict(g="deudas", lang="es", slug="plan-de-pagos-de-deudas",
         title="Plan de pagos de deudas: cómo armarlo paso a paso (plantilla gratis)",
         desc="Cómo armar un plan de pagos de deudas: lista de deudas, presupuesto, método bola de nieve o avalancha, negociación con acreedores y seguimiento mensual. Checklist PDF gratis.",
         h1="Plan de pagos de deudas: cómo armarlo",
         lead="Un plan de pagos ordena todas las deudas en una sola lista, define cuánto podés pagar por mes y en qué orden. Es lo que convierte “debo un montón” en una fecha de salida.",
         pdf="dv-checklist-plan-de-pagos.pdf", pdf_t="Checklist: armá tu plan de pagos de deudas",
         check=["Lista completa: acreedor, saldo, tasa/CFT, cuota mínima, vencimiento", "Presupuesto: cuánto queda después de gastos esenciales", "Elegir método: bola de nieve o avalancha", "Pagar mínimos en todas y extra en la prioritaria", "Negociar las deudas en mora", "Frenar deuda nueva (tarjeta congelada)", "Fondo de emergencia chico para no volver a endeudarte", "Débito automático de las cuotas", "Revisión mensual del avance", "Celebrar cada deuda cancelada"],
         cuerpo="""<h2>1. La lista</h2><p>Anotá cada deuda con saldo, tasa o CFT, cuota mínima y día de vencimiento. Incluí todo: tarjetas, préstamos, cuotas, deudas con familiares, servicios atrasados.</p>
<h2>2. Cuánto podés pagar</h2><p>Ingresos menos gastos esenciales (vivienda, comida, servicios, transporte, salud). Lo que queda es tu monto mensual para deudas. Si no alcanza ni para los mínimos, el paso siguiente es negociar.</p>
<h2>3. El orden</h2><table><thead><tr><th>Método</th><th>Orden</th><th>Ventaja</th></tr></thead><tbody><tr><td>Bola de nieve</td><td>De menor a mayor saldo</td><td>Victorias rápidas, más motivación</td></tr><tr><td>Avalancha</td><td>De mayor a menor tasa</td><td>Pagás menos intereses en total</td></tr></tbody></table><p>En ambos se paga el mínimo en todas y todo el extra a la prioritaria; cuando se cancela, su cuota pasa a la siguiente. Más detalle en el <a href="/guias/metodo-bola-de-nieve-deudas-excel/">método bola de nieve</a>.</p>
<h2>4. Negociá lo que está en mora</h2><p>Con el plan escrito podés proponer cuotas realistas a cada acreedor: usá la <a href="/carta-para-negociar-deuda-de-tarjeta/">carta para negociar la deuda de tarjeta</a>. Al terminar, pedí libre deuda y seguí <a href="/como-salir-del-veraz/">los pasos para salir del Veraz</a>.</p>
<h2>5. Seguimiento</h2><p>Una vez por mes actualizá saldos. Para hacerlo en planilla: <a href="/plantilla-control-de-deudas-excel-gratis/">plantilla de control de deudas</a>, la <a href="/herramientas/calculadora-salir-de-deudas/">calculadora para salir de deudas</a> y el <a href="/plan-para-salir-de-deudas-2027/">plan para salir de deudas 2027</a>.</p>""",
         faq=[Q("¿Cómo armo un plan de pagos de deudas?", "Listá todas las deudas, calculá cuánto podés pagar por mes después de gastos esenciales, elegí un orden (bola de nieve o avalancha) y revisá el avance cada mes."),
              Q("¿Qué deuda pago primero?", "Con avalancha, la de mayor tasa; con bola de nieve, la de menor saldo. Siempre pagá al menos el mínimo de las demás."),
              Q("¿Qué hago si no me alcanza para los mínimos?", "Negociá con los acreedores una refinanciación o quita antes de dejar de pagar, y recortá gastos no esenciales mientras tanto."),
              Q("¿El checklist es gratis?", "Sí, PDF sin registro.")]),
]


def path(p):
    return ("/" if p["lang"] == "es" else "/en/") + p["slug"] + "/"


def _ck():
    try:
        return {d["slug"]: d for d in json.load(open(CK, encoding="utf-8"))}
    except Exception:
        return {}


def compra(g, lang, pagina):
    """Bloque de compra del producto del grupo. Oculto (atributo hidden) hasta que haya checkout_url en _checkouts.json."""
    slug = PROD.get((g, lang))
    d = _ck().get(slug, {})
    url = (d.get("checkout_url") or "").strip()
    nom = d.get("nombre") or slug
    pre = f' · USD {float(d["precio"]):g}' if d.get("precio") else ""
    t = ("Versión completa", "Ver el kit") if lang == "es" else ("Full version", "Get the kit")
    href = (url + ("&" if "?" in url else "?") + f"utm_source=sitio&utm_medium=organico&utm_campaign=dinero-vida&utm_content={pagina}") if url else "#"
    hid = "" if url else " hidden"
    return (f'<div class="t77-top dv-buy" data-dv-prod="{slug}"{hid} style="margin:14px 0 4px;padding:10px 12px;border:1px solid rgba(0,0,0,.12);border-radius:10px;'
            f'display:{"none" if hid else "flex"};flex-wrap:wrap;gap:6px 12px;align-items:center;font-size:.92rem;background:rgba(255,255,255,.6)"><span style="flex:1 1 220px"><b>{t[0]}:</b> {E(nom)}{pre}</span>'
            f'<a class="btn" style="padding:8px 14px;font-size:.9rem" href="{E(href)}" rel="nofollow noopener" data-buy="dv-{slug}">{t[1]} →</a></div>')


def aviso(p):
    k = p["g"] if p["g"] == "despido" else f'{p["g"]}_{p["lang"]}'
    return f'<p class="dv-aviso" style="font-size:.85rem;padding:10px 12px;border-left:4px solid #b45309;background:rgba(180,83,9,.07);margin:14px 0">{AVISO[k]}</p>'


def relacionados(p):
    mismos = [o for o in P if o["lang"] == p["lang"] and o["g"] == p["g"] and o is not p]
    otros = [o for o in P if o["lang"] == p["lang"] and o["g"] != p["g"]][:3]
    t = ("Más de esta sección", "También te puede servir") if p["lang"] == "es" else ("More in this section", "You may also need")
    li = lambda L: "".join(f'<li><a href="{path(o)}">{E(o["h1"])}</a></li>' for o in L)
    nom, url = HUB[p["lang"]]
    return f'<h2>{t[0]}</h2><ul>{li(mismos)}<li><a href="{url}">{nom}</a></li></ul><h2>{t[1]}</h2><ul>{li(otros)}</ul>'


def hub(B, lang):
    es = lang == "es"
    nom, pth = HUB[lang]
    title = "Dinero y vida: despido, separación con hijos y deudas (guías y calculadoras gratis)" if es else "Money & life: co-parenting and debt negotiation (free templates)"
    desc = ("Guías prácticas y gratis para momentos difíciles con la plata: calculadora de indemnización por despido 2027, plan de parentalidad, cuota alimentaria, negociar deudas y salir del Veraz."
            if es else "Free, practical guides for hard money moments: co-parenting plan and holiday schedule, splitting child expenses, debt settlement and pay-for-delete letters, negotiating credit card debt.")
    lead = ("Cuando la vida cambia de golpe —un despido, una separación, una deuda que no cierra— la plata se vuelve urgente. Acá hay calculadoras, modelos de cartas y checklists gratis, con las reglas explicadas en simple."
            if es else "When life changes fast — a separation, a debt you can't keep up with — money gets urgent. Free templates, letters and checklists with the rules explained in plain English.")
    sec = ""
    for g in ("despido", "hijos", "deudas"):
        L = [p for p in P if p["g"] == g and p["lang"] == lang]
        if not L:
            continue
        sec += f'<h2>{E(GRUPO[g][lang])}</h2><ul>' + "".join(f'<li><a href="{path(p)}"><b>{E(p["h1"])}</b></a> — {E(p["desc"])}</li>' for p in L) + "</ul>"
    otro = HUB["en" if es else "es"][1]
    sec += (f'<p>{"Also in English" if es else "También en español"}: <a href="{otro}" lang="{"en" if es else "es"}">{HUB["en" if es else "es"][0]}</a></p>')
    disc = ("<b>Aviso:</b> todo el contenido es información general, no asesoramiento legal ni financiero." if es
            else "<b>Disclaimer:</b> everything here is general information, not legal or financial advice.")
    alt = {"es": HUB["es"][1], "en": HUB["en"][1]}
    home = "/" if es else "/en/"
    sch = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": nom, "description": desc, "inLanguage": lang, "url": B.SITE + pth},
           B.crumbs_ld([(B.MARCA, home), (nom, pth)])]
    h = B.head(lang, title, desc, pth, "og-presupuesto.jpg", "t-fin", sch, alt, tools_css=True) + B.header(lang, alt)
    h += f"""<main><section class="hero"><span class="blob a"></span><span class="blob b"></span><div class="wrap" style="grid-template-columns:1fr"><div>
<div class="crumbs"><a href="{home}">{B.I.UI[lang]['home_name']}</a></div><h1>{E(nom)}</h1><p class="lead">{E(lead)}</p></div></div></section>
<section><div class="wrap"><article class="art">{sec}<p class="dv-aviso" style="font-size:.85rem">{disc}</p></article></div></section></main>"""
    h += B.footer(lang)
    B.URLS.append((pth, "0.8", alt))
    return B.write(pth, h)


def construir(B):
    hechos = [hub(B, "es"), hub(B, "en")]
    for p in P:
        lang, es, pth = p["lang"], p["lang"] == "es", path(p)
        home, U, hb = ("/" if es else "/en/"), B.I.UI[lang], HUB[lang]
        furl = "/descargas/" + p["pdf"]
        sch = [{"@context": "https://schema.org", "@type": "Article", "headline": p["h1"], "description": p["desc"], "inLanguage": lang,
                "image": [B.SITE + "/img/og-presupuesto.jpg"], "datePublished": FECHA, "dateModified": FECHA,
                "author": {"@type": "Organization", "name": B.MARCA}, "publisher": {"@type": "Organization", "name": B.MARCA, "logo": {"@type": "ImageObject", "url": B.SITE + "/favicon.svg"}},
                "mainEntityOfPage": B.SITE + pth}, B.faq_ld(p["faq"]), B.crumbs_ld([(B.MARCA, home), hb, (p["h1"], pth)]),
               {"@context": "https://schema.org", "@type": "DigitalDocument", "name": p["pdf_t"], "inLanguage": lang, "url": B.SITE + furl,
                "encodingFormat": "application/pdf", "isAccessibleForFree": True, "publisher": {"@type": "Organization", "name": B.MARCA, "url": B.SITE + "/"}}]
        dl = f'<a class="btn big" href="{furl}" download data-dl="dv-{p["slug"]}">{"Descargar checklist gratis (PDF)" if es else "Download free checklist (PDF)"} <span class="arr">↓</span></a>'
        nota = "Sin registro · PDF de 1 página para imprimir o completar" if es else "No sign-up · 1-page printable PDF"
        descarga = f'<section class="alt" id="descarga"><div class="wrap center"><h2>{E(p["pdf_t"])}</h2><p class="sub">{nota}</p><p>{dl}</p></div></section>'
        js, recurso, cta = "", "", dl
        if p.get("calc") == "dv":
            recurso, js = f'<section class="tool-sec" id="calc"><div class="wrap">{CALC}</div></section>', CALC_JS
            cta = '<a class="btn big" href="#calc-dv">Calcular mi indemnización <span class="arr">↓</span></a>'
        elif p.get("calc") == "sp":
            recurso, js = f'<section class="tool-sec" id="calc"><div class="wrap">{SPLIT[lang]}</div></section>', SPLIT_JS
        if p.get("calc"):
            sch.append({"@context": "https://schema.org", "@type": "WebApplication", "name": p["h1"], "applicationCategory": "FinanceApplication", "operatingSystem": "Any",
                        "url": B.SITE + pth, "inLanguage": lang, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}})
        alt = {lang: pth}
        h = B.head(lang, p["title"], p["desc"], pth, "og-presupuesto.jpg", "t-fin", sch, alt, og_type="article", tools_css=True) + B.header(lang, alt)
        upd = "Actualizado el 28 de diciembre de 2026" if es else "Updated December 28, 2026"
        cb = compra(p["g"], lang, p["slug"])
        h += f"""<main><section class="hero"><span class="blob a"></span><span class="blob b"></span><div class="wrap" style="grid-template-columns:1fr">
<div><div class="crumbs"><a href="{home}">{U['home_name']}</a> › <a href="{hb[1]}">{hb[0]}</a></div><h1>{E(p['h1'])}</h1><p class="lead">{E(p['lead'])}</p>{cb}
<div class="cta-row">{cta}</div><p style="margin-top:12px;font-size:.85rem;opacity:.8">{upd}</p></div></div></section>
{recurso}<section><div class="wrap"><article class="art">{aviso(p)}{p['cuerpo']}</article></div></section>{descarga}
<section class="alt"><div class="wrap"><article class="art"><h2>{U['k_faq']}</h2><div class="faq">{B.faq_html(p['faq'])}</div>{cb}{relacionados(p)}{aviso(p)}</article></div></section></main>"""
        h += B.footer(lang) + js
        B.URLS.append((pth, "0.8", alt))
        hechos.append(B.write(pth, h))
    # enlazado desde los hubs gratis
    for lang, hubf in (("es", "plantillas-2027-gratis"), ("en", "en/free-2027-printables")):
        f = os.path.join(B.RAIZ, hubf, "index.html")
        s = open(f, encoding="utf-8").read()
        if "data-dv" not in s:
            li = "".join(f'<li><a href="{path(p)}">{E(p["h1"])}</a></li>' for p in P if p["lang"] == lang)
            t = HUB[lang][0]
            s = s.replace("</main>", f'<section class="alt" data-dv><div class="wrap"><h2 class="center"><a href="{HUB[lang][1]}">{t}</a></h2><ul>{li}</ul></div></section></main>', 1)
            open(f, "w", encoding="utf-8").write(s)
    return hechos
