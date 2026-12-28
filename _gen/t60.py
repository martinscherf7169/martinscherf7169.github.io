"""T60 (sprint SEO dic-2026): páginas de descarga GRATIS 2027 por intención de búsqueda (ES + EN) y dos hubs.
Cada página: archivo real en /descargas/ (lo genera _gen/t60_archivos.py), contenido propio calculado para 2027,
HowTo + FAQPage + BreadcrumbList, hreflang con su par en el otro idioma y CTA suave al producto pago.
Llamado desde build.py: T60.construir(build)."""
import datetime as dt
import html
import os

E = html.escape
Y = 2027
HUB = {"es": "/plantillas-2027-gratis/", "en": "/en/free-2027-printables/"}
MES = {"es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
       "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]}
DIA = {"es": ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"],
       "en": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]}
AR = {dt.date(2027, 1, 1): "Año Nuevo", dt.date(2027, 2, 8): "Carnaval", dt.date(2027, 2, 9): "Carnaval",
      dt.date(2027, 3, 24): "Día de la Memoria", dt.date(2027, 3, 25): "Jueves Santo (no laborable)", dt.date(2027, 3, 26): "Viernes Santo",
      dt.date(2027, 4, 2): "Malvinas", dt.date(2027, 5, 1): "Día del Trabajador", dt.date(2027, 5, 25): "Revolución de Mayo",
      dt.date(2027, 6, 20): "Belgrano", dt.date(2027, 6, 21): "Güemes (trasladado)", dt.date(2027, 7, 9): "Independencia",
      dt.date(2027, 8, 16): "San Martín (trasladado)", dt.date(2027, 10, 11): "Diversidad Cultural (trasladado)",
      dt.date(2027, 11, 20): "Soberanía Nacional (traslado a confirmar)", dt.date(2027, 12, 8): "Inmaculada Concepción", dt.date(2027, 12, 25): "Navidad"}
US = {dt.date(2027, 1, 1): "New Year's Day", dt.date(2027, 1, 18): "MLK Jr. Day", dt.date(2027, 2, 15): "Presidents' Day",
      dt.date(2027, 5, 31): "Memorial Day", dt.date(2027, 6, 18): "Juneteenth (observed)", dt.date(2027, 7, 5): "Independence Day (observed)",
      dt.date(2027, 9, 6): "Labor Day", dt.date(2027, 10, 11): "Columbus Day", dt.date(2027, 11, 11): "Veterans Day",
      dt.date(2027, 11, 25): "Thanksgiving", dt.date(2027, 12, 24): "Christmas Day (observed)", dt.date(2027, 12, 31): "New Year's Day 2028 (observed)"}


def tabla(cab, filas, num=()):
    th = "".join(f'<th{" class=n" if i in num else ""}>{c}</th>' for i, c in enumerate(cab))
    tb = "".join("<tr>" + "".join(f'<td{" class=n" if i in num else ""}>{c}</td>' for i, c in enumerate(f)) + "</tr>" for f in filas)
    return f'<div class="tblw"><table><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>'


def dias(a, b):
    d = a
    while d <= b:
        yield d
        d += dt.timedelta(days=1)


def habiles(m, fer):
    a = dt.date(Y, m, 1)
    b = (dt.date(Y, m + 1, 1) if m < 12 else dt.date(Y + 1, 1, 1)) - dt.timedelta(days=1)
    return sum(1 for d in dias(a, b) if d.weekday() < 5 and d not in fer), sum(1 for d in dias(a, b) if d.weekday() < 5)


def finde_largos(fer):
    """Bloques de 3+ días seguidos sin trabajo (sábado, domingo o feriado) que incluyen un feriado."""
    libre = lambda d: d.weekday() >= 5 or d in fer
    out, d = [], dt.date(Y, 1, 1)
    while d.year == Y:
        if libre(d):
            ini = d
            while libre(d + dt.timedelta(days=1)):
                d += dt.timedelta(days=1)
            n = (d - ini).days + 1
            if n >= 3 and any(x in fer for x in dias(ini, d)):
                out.append((ini, d, n))
        d += dt.timedelta(days=1)
    return out


def f_es(d):
    return f"{DIA['es'][d.weekday()]} {d.day} de {MES['es'][d.month-1]}"


def f_en(d):
    return f"{DIA['en'][d.weekday()]}, {MES['en'][d.month-1][:3]} {d.day}"


def tabla_meses(lang, fer):
    filas = []
    for m in range(1, 13):
        h, wd = habiles(m, fer)
        d1 = dt.date(Y, m, 1)
        filas.append((MES[lang][m - 1].capitalize(), DIA[lang][d1.weekday()], str(wd), str(h)))
    cab = ["Mes", "Empieza", "Días de semana", "Hábiles (sin feriados)"] if lang == "es" else ["Month", "Starts on", "Weekdays", "Workdays (minus holidays)"]
    return tabla(cab, filas, (2, 3))


def paginas(B):
    tot_wd = sum(1 for d in dias(dt.date(Y, 1, 1), dt.date(Y, 12, 31)) if d.weekday() < 5)
    hab_ar = tot_wd - sum(1 for d in AR if d.weekday() < 5)
    hab_us = tot_wd - sum(1 for d in US if d.weekday() < 5)
    largos = finde_largos(AR)
    t_largos = tabla(["Desde", "Hasta", "Días", "Motivo"],
                     [(f_es(a), f_es(b), str(n), E(" + ".join(AR[x] for x in dias(a, b) if x in AR))) for a, b, n in largos], (2,))
    t_fer_ar = tabla(["Fecha", "Feriado"], [(f_es(d), E(n)) for d, n in sorted(AR.items())])
    t_fer_us = tabla(["Date", "Holiday"], [(f_en(d), E(n)) for d, n in sorted(US.items())])
    Q = lambda q, a: (q, f"<p>{a}</p>")
    imprimir_es = ["Descarga el PDF (no pide registro).", "Ábrelo con el lector de PDF o el navegador y elige Imprimir.",
                   "Elige tamaño A4 (o Carta) y escala 100 % / Tamaño real.", "Imprime todo o solo las páginas que necesites (por ejemplo, 2-13 para los meses)."]
    imprimir_en = ["Download the PDF (no sign-up).", "Open it in your PDF reader or browser and choose Print.",
                   "Pick US Letter (or A4) and 100% / Actual size.", "Print everything or only the pages you need (e.g. 2-13 for the months)."]
    excel_es = ["Descarga el archivo .xlsx (no pide registro).", "Ábrelo en Excel, o en Google Sheets con Archivo › Importar, o en LibreOffice.",
                "Completa solo las celdas vacías: los totales tienen fórmulas.", "Guarda una copia por año o por mes."]
    excel_en = ["Download the .xlsx file (no sign-up).", "Open it in Excel, or in Google Sheets via File › Import, or in LibreOffice.",
                "Fill in only the empty cells: totals already have formulas.", "Save a copy for each year or month."]
    return [
        dict(slug="calendario-2027-para-imprimir-pdf", lang="es", par="cal_en", key="cal_es", kw="calendario 2027 para imprimir pdf gratis",
             title="Calendario 2027 para imprimir PDF gratis (anual + mes a mes, A4)",
             desc="Descarga gratis el calendario 2027 en PDF: una hoja anual y 12 hojas mes a mes con espacio para notas. A4 horizontal, semana de lunes a domingo, listo para imprimir.",
             h1="Calendario 2027 para imprimir (PDF gratis)", lead="13 páginas en A4 horizontal: el año completo en una hoja y un mes por hoja con casillas grandes para anotar. Sin registro, sin marcas de agua.",
             archivo=("calendario-2027-para-imprimir.pdf", "PDF · 13 páginas · A4"), img="t60-calendario-2027-para-imprimir.jpg", pasos=imprimir_es, prod="planner",
             chips=["Anual + 12 meses", "A4 horizontal", "Lunes a domingo", "Gratis"],
             cuerpo=f"""<h2>Qué trae el PDF</h2><ul><li><b>Página 1:</b> los 12 meses de 2027 en una sola hoja, ideal para la heladera o el escritorio.</li>
<li><b>Páginas 2 a 13:</b> un mes por hoja, con casillas de unos 3,5 cm para anotar turnos, vencimientos y cumpleaños, y un recuadro de notas y objetivos del mes.</li>
<li>Fines de semana sombreados en gris claro para ver rápido los días hábiles. Líneas finas: gasta poca tinta y sale bien en blanco y negro.</li></ul>
<h2>2027 en números</h2><p>2027 <b>no es bisiesto</b>: tiene 365 días y {tot_wd} días de lunes a viernes. Empieza un <b>viernes</b> y termina un <b>viernes</b>. Así arranca cada mes:</p>
{tabla_meses("es", {})}
<p>¿Necesitas los feriados marcados? Hay una versión con los <a href="/calendario-2027-feriados-argentina-pdf/">feriados de Argentina 2027</a>, y para planificar semana a semana está la <a href="/agenda-2027-semanal-para-imprimir/">agenda 2027 semanal</a>.</p>
<h2>Ideas para usarlo</h2><ul><li><b>Familia:</b> una hoja mensual en la heladera con un color por persona.</li><li><b>Trabajo:</b> la hoja anual para marcar entregas y vacaciones del equipo.</li><li><b>Estudio:</b> marca parciales y finales en la anual y repásalos cada mes.</li></ul>""",
             faq=[Q("¿Es gratis de verdad?", "Sí. Es un PDF que descargas directo, sin email ni registro. Puedes imprimirlo las veces que quieras para uso personal."),
                  Q("¿En qué tamaño de hoja se imprime?", "Está hecho en A4 horizontal. En hoja Carta también sale bien: elige «Ajustar a la página» al imprimir."),
                  Q("¿La semana empieza el lunes?", "Sí, de lunes a domingo, como se usa en Argentina, España y casi toda Latinoamérica."),
                  Q("¿Trae los feriados?", "Esta versión no, para que sirva en cualquier país. La versión de Argentina los trae marcados: <a href=\"/calendario-2027-feriados-argentina-pdf/\">calendario 2027 con feriados de Argentina</a>.")]),
        dict(slug="calendario-2027-feriados-argentina-pdf", lang="es", par=None, key="cal_ar", kw="calendario 2027 con feriados argentina pdf",
             title="Calendario 2027 con feriados de Argentina para imprimir (PDF gratis)",
             desc=f"Calendario 2027 de Argentina con los {len(AR)} feriados y días no laborables marcados, fines de semana largos y días hábiles por mes. PDF gratis para imprimir.",
             h1="Calendario 2027 con feriados de Argentina (PDF)", lead="Los feriados nacionales de 2027 ya marcados en el calendario anual y en cada mes, con la lista completa al pie. Descarga directa y gratis.",
             archivo=("calendario-2027-feriados-argentina.pdf", "PDF · 13 páginas · A4"), img="t60-calendario-2027-feriados-argentina.jpg", pasos=imprimir_es, prod="planner",
             chips=[f"{len(AR)} feriados marcados", f"{len(largos)} fines de semana largos", "A4 horizontal", "Gratis"],
             cuerpo=f"""<h2>Feriados de Argentina 2027</h2><p>Según la Ley 27.399 (feriados inamovibles y trasladables). El decreto de días no laborables con fines turísticos (los «puentes») de 2027 todavía no se publicó: cuando salga actualizamos el PDF.</p>{t_fer_ar}
<h2>Fines de semana largos de 2027</h2><p>Bloques de 3 días o más sin trabajo para la mayoría (contando sábados y domingos):</p>{t_largos}
<p>El más largo es <b>Semana Santa</b>: del miércoles 24 al domingo 28 de marzo, porque el Día de la Memoria cae miércoles y le siguen el Jueves Santo (no laborable) y el Viernes Santo.</p>
<h2>Días hábiles por mes</h2><p>En 2027 hay <b>{hab_ar} días hábiles</b> en Argentina (lunes a viernes menos feriados nacionales; el Jueves Santo se cuenta como no laborable). Sirve para calcular plazos, sueldos por día y objetivos de ventas:</p>
{tabla_meses("es", AR)}
<p>Más detalle de cada fecha en la guía <a href="/guias/feriados-2027-argentina/">feriados 2027 en Argentina</a>. Si no necesitas feriados, usa el <a href="/calendario-2027-para-imprimir-pdf/">calendario 2027 sin feriados</a>.</p>""",
             faq=[Q("¿Cuántos feriados tiene Argentina en 2027?", f"{len(AR)} fechas entre feriados nacionales y días no laborables (Jueves Santo). Falta conocer los días puente, que define un decreto anual."),
                  Q("¿Cuál es el primer fin de semana largo de 2027?", "El de Año Nuevo: el viernes 1 de enero cae en viernes, así que hay 3 días (1 al 3 de enero). Después viene Carnaval: sábado 6 a martes 9 de febrero."),
                  Q("¿El 20 de noviembre de 2027 se traslada?", "Cae sábado. El Día de la Soberanía es trasladable, pero el traslado lo confirma el Gobierno; en el PDF figura como «a confirmar»."),
                  Q("¿Se actualiza si cambian los feriados?", "Sí. Cuando se publique el decreto de días puente 2027 actualizamos el PDF en esta misma dirección.")],
             fuentes=[("Argentina.gob.ar: Feriados nacionales", "https://www.argentina.gob.ar/interior/feriados-nacionales")]),
        dict(slug="planner-2027-para-imprimir-gratis", lang="es", par="planner_en", key="planner_es", kw="planner 2027 pdf gratis para imprimir",
             title="Planner 2027 para imprimir gratis (PDF de 17 páginas)",
             desc="Planner 2027 gratis en PDF: vista anual, hoja de metas, 12 calendarios mensuales, plantilla semanal y registro de hábitos. Para imprimir en A4, sin registro.",
             h1="Planner 2027 para imprimir gratis", lead="Un planner corto y útil para arrancar el año: metas, meses, una semana tipo y un registro de hábitos. 17 páginas en PDF, descarga directa.",
             archivo=("planner-2027-gratis.pdf", "PDF · 17 páginas · A4"), img="t60-calendario-2027-para-imprimir.jpg", pasos=imprimir_es, prod="planner",
             chips=["Metas 2027", "12 meses", "Semana tipo", "Hábitos"],
             cuerpo="""<h2>Qué páginas trae</h2><ol><li>Portada</li><li>2027 de un vistazo (los 12 meses)</li><li><b>Metas 2027:</b> palabra del año, 3 metas grandes, por qué te importan, primer paso y qué vas a dejar de hacer</li>
<li>12 calendarios mensuales con recuadro de notas</li><li><b>Semana tipo</b> (sin fechas): imprímela las veces que quieras</li><li><b>Registro de hábitos</b> de 31 días para 12 hábitos</li></ol>
<h2>Cómo planificar 2027 en una tarde</h2><ol><li><b>30 minutos:</b> completa la hoja de metas. Tres metas, no diez.</li><li><b>20 minutos:</b> marca en la vista anual cumpleaños, vacaciones, vencimientos y fechas fijas.</li>
<li><b>15 minutos:</b> pasa a enero lo de la primera semana y define un primer paso para cada meta.</li><li><b>Cada domingo:</b> imprime una semana tipo y elige 3 prioridades.</li></ol>
<p>Lo explicamos paso a paso en la guía <a href="/guias/como-planificar-el-ano-2027/">cómo planificar el año 2027</a>.</p>
<h2>Gratis o completo: la diferencia</h2><p>Este planner gratis trae una semana tipo que vuelves a imprimir. El <a href="/planner-2027/">Planner 2027 completo</a> trae las 53 semanas con fecha, versión digital con pestañas para tablet (GoodNotes, Notability) y páginas de finanzas. Si el gratis te sirve, quédate con el gratis.</p>""",
             faq=[Q("¿Necesito dejar mi email?", "No. El PDF se descarga directo desde el botón."),
                  Q("¿Sirve para tablet?", "Puedes abrirlo en GoodNotes o Notability y escribir encima, pero no tiene pestañas con enlaces. La versión con pestañas es la del Planner 2027 completo."),
                  Q("¿La semana tiene fechas?", "No: la semana tipo lleva espacio para escribir la fecha, así una sola página sirve todo el año. Si quieres las 53 semanas con fecha, usa la <a href=\"/agenda-2027-semanal-para-imprimir/\">agenda 2027 semanal gratis</a>.")]),
        dict(slug="agenda-2027-semanal-para-imprimir", lang="es", par=None, key="agenda_es", kw="agenda 2027 semanal para imprimir pdf gratis",
             title="Agenda 2027 semanal para imprimir gratis (PDF, 53 semanas)",
             desc="Agenda 2027 semanal en PDF gratis: 53 semanas con fecha, de lunes a domingo, con prioridades de la semana y feriados de Argentina marcados. A4 vertical.",
             h1="Agenda 2027 semanal para imprimir (PDF gratis)", lead="Una página por semana, las 53 con fecha (del 28/12/2026 al 2/1/2028), un recuadro por día y uno para tus prioridades. Feriados de Argentina marcados en el día.",
             archivo=("agenda-2027-semanal.pdf", "PDF · 54 páginas · A4 vertical"), img="t60-calendario-2027-feriados-argentina.jpg", pasos=imprimir_es, prod="planner",
             chips=["53 semanas con fecha", "Lunes a domingo", "Prioridades", "Feriados AR"],
             cuerpo=f"""<h2>Cómo es cada página</h2><ul><li>Número de semana y rango de fechas (por ejemplo «Semana 13 · 22 mar – 28 mar 2027»).</li><li>Siete recuadros con renglones, uno por día, y el feriado escrito al lado del día cuando corresponde.</li>
<li>Un recuadro de <b>prioridades de la semana</b>: tres cosas que, si las haces, la semana valió la pena.</li></ul>
<h2>Por qué 53 semanas</h2><p>2027 empieza un viernes. Para que la primera página tenga la semana completa, la semana 1 va del lunes 28 de diciembre de 2026 al domingo 3 de enero de 2027, y la última termina el domingo 2 de enero de 2028. Así no te falta ningún día.</p>
<h2>Semanas cortas por feriado</h2><p>Estas semanas tienen 4 días hábiles o menos en Argentina; conviene planificar menos tareas:</p>
{tabla(["Semana", "Feriados entre semana"], [(f"del {f_es(a)}", E(", ".join(AR[x] for x in dias(a, a + dt.timedelta(days=4)) if x in AR))) for a in sorted({d - dt.timedelta(days=d.weekday()) for d in AR if d.weekday() < 5})])}
<p>Tip: imprime de a un mes (4 o 5 hojas) y abróchalas. Para la vista mes a mes usa el <a href="/calendario-2027-feriados-argentina-pdf/">calendario 2027 con feriados</a>.</p>""",
             faq=[Q("¿Puedo imprimir solo algunas semanas?", "Sí: la página 2 es la semana 1 y cada página siguiente es la semana siguiente. Para imprimir la semana 10, imprime la página 11."),
                  Q("¿Hay versión sin feriados?", "Esta agenda marca los feriados de Argentina. Si vives en otro país, simplemente ignóralos; el resto de la página sirve igual."),
                  Q("¿Hay agenda diaria?", "No por ahora. Cada día tiene su recuadro con tres renglones, que para la mayoría reemplaza a una página diaria.")]),
        dict(slug="presupuesto-2027-excel", lang="es", par="budget_en", key="budget_es", kw="presupuesto personal 2027 excel gratis",
             title="Presupuesto personal 2027 en Excel gratis (con fórmulas)",
             desc="Planilla de presupuesto personal y familiar 2027 en Excel gratis: 12 meses, ingresos, gastos fijos y variables, ahorro, saldo y % de ahorro con fórmulas. También en Google Sheets.",
             h1="Presupuesto personal 2027 en Excel (gratis)", lead="Una planilla anual para planificar tu plata mes a mes: escribes lo que entra y lo que sale, y los totales, el saldo y tu porcentaje de ahorro se calculan solos.",
             archivo=("presupuesto-2027.xlsx", "Excel .xlsx · también Google Sheets"), img=None, pasos=excel_es, prod="presupuesto",
             chips=["12 meses", "Fórmulas listas", "% de ahorro", "Excel y Sheets"],
             cuerpo="""<h2>Qué tiene la planilla</h2><ul><li><b>Ingresos:</b> sueldo, extras y aguinaldo o bonos (junio y diciembre).</li><li><b>Gastos fijos:</b> 10 categorías (alquiler, expensas, servicios, súper, transporte, salud, educación, seguros, cuotas).</li>
<li><b>Gastos variables:</b> salidas, ropa, regalos, mascotas, imprevistos.</li><li><b>Ahorro:</b> fondo de emergencia y metas, tratado como un gasto que se paga primero.</li>
<li><b>Fórmulas:</b> total por bloque, total anual, promedio mensual, saldo del mes y % de ahorro.</li><li>Una hoja «Cómo usar» con las instrucciones.</li></ul>
<h2>Cómo armar tu presupuesto 2027 en 4 pasos</h2><ol><li><b>Ingresos realistas:</b> pon el sueldo neto (lo que cobras), no el bruto. Los extras solo si son seguros.</li>
<li><b>Fijos primero:</b> copia de tus resúmenes y facturas lo que pagaste en los últimos 3 meses y promedia.</li>
<li><b>Ahorro como gasto:</b> decide un monto fijo (aunque sea 5 %) y ponlo en la fila de ahorro de cada mes.</li>
<li><b>Variables con lo que queda:</b> reparte el saldo. Si da negativo, recorta acá primero.</li></ol>
<h2>Un ejemplo con la regla 50/30/20</h2><p>Con un ingreso neto de 1.000.000 por mes, la regla sugiere 500.000 para necesidades (fijos), 300.000 para gustos (variables) y 200.000 para ahorro o deudas. Prueba tus números en la <a href="/herramientas/calculadora-regla-50-30-20/">calculadora 50/30/20</a>.</p>
<p>Para anotar lo que gastas cada día usa la <a href="/plantilla-gastos-mensuales-excel-gratis/">plantilla de gastos mensuales gratis</a>; este presupuesto es el plan, aquella es el registro.</p>""",
             faq=[Q("¿Funciona en Google Sheets?", "Sí. En Google Drive: Nuevo › Subir archivo, y luego Abrir con Google Sheets. Las fórmulas funcionan igual."),
                  Q("¿Sirve en pesos, dólares u otra moneda?", "Sí: los montos no tienen símbolo de moneda. Usa la de tu país."),
                  Q("¿Tiene en cuenta la inflación?", "No ajusta sola. Si tus precios suben, actualiza cada mes la fila de ese mes. La planilla completa (Presupuesto Personal 2027) trae ajuste por inflación opcional."),
                  Q("¿Qué diferencia hay con la versión paga?", "La gratis es el plan anual. La <a href=\"/plantilla-presupuesto-personal/\">Presupuesto Personal 2027</a> suma registro diario, metas de ahorro, gráficos y ajuste por inflación.")]),
        dict(slug="plantilla-gastos-mensuales-excel-gratis", lang="es", par=None, key="gastos_es", kw="plantilla gastos mensuales hogar excel gratis",
             title="Plantilla de gastos mensuales del hogar en Excel gratis (2027)",
             desc="Plantilla de gastos mensuales en Excel gratis: anotas cada gasto con su categoría y el resumen calcula cuánto gastaste, cuánto planeabas y cuánto te queda. Excel y Google Sheets.",
             h1="Plantilla de gastos mensuales en Excel (gratis)", lead="Anotas cada gasto en una lista y la hoja Resumen te dice, por categoría, cuánto gastaste contra lo que planeabas. Con 200 filas, ejemplos y fórmulas.",
             archivo=("plantilla-gastos-mensuales.xlsx", "Excel .xlsx · también Google Sheets"), img=None, pasos=excel_es, prod="presupuesto",
             chips=["200 movimientos", "10 categorías", "Planeado vs gastado", "Excel y Sheets"],
             cuerpo="""<h2>Cómo funciona</h2><ol><li>En la hoja <b>Movimientos</b> anotas fecha, detalle, categoría, monto y medio de pago. Trae 3 filas de ejemplo que puedes borrar.</li>
<li>En la hoja <b>Resumen</b> escribes cuánto planeas gastar por categoría y tu ingreso del mes.</li>
<li>La columna <b>Gastado</b> suma sola (SUMAR.SI) los movimientos de cada categoría, y <b>Diferencia</b> te muestra en qué te pasaste.</li>
<li>Al final ves <b>cuánto te queda</b> del ingreso del mes.</li></ol>
<h2>Las 10 categorías</h2><p>Vivienda, Servicios, Supermercado, Transporte, Salud, Educación, Salidas, Ropa, Deudas y Otros. Si cambias el nombre de una categoría en el Resumen, escríbela igual en los movimientos.</p>
<h2>3 hábitos para que funcione</h2><ul><li><b>Anota el mismo día:</b> dos minutos a la noche con los tickets o la app del banco.</li><li><b>Revisa cada domingo</b> la columna Diferencia y ajusta la semana que viene.</li>
<li><b>Un archivo por mes:</b> duplica el archivo y nómbralo «Gastos 2027-01», «Gastos 2027-02»…</li></ul>
<p>Paso a paso con capturas: <a href="/guias/como-hacer-planilla-de-gastos-mensuales-excel/">cómo hacer una planilla de gastos mensuales en Excel</a>. Para el plan de todo el año: <a href="/presupuesto-2027-excel/">presupuesto personal 2027 en Excel</a>.</p>""",
             faq=[Q("¿Necesito saber Excel?", "No. Solo escribes en las celdas vacías; las fórmulas ya están."),
                  Q("¿Puedo usarla desde el celular?", "Sí, con la app gratis de Google Sheets o Excel. Para cargar muchos gastos es más cómodo en la computadora."),
                  Q("¿Por qué la categoría tiene que estar escrita igual?", "El Resumen suma por nombre de categoría. «Super» y «Supermercado» cuentan como categorías distintas.")]),
        # ---------------------------------------------------------------- EN
        dict(slug="printable-2027-calendar", lang="en", par="cal_es", key="cal_en", kw="printable 2027 calendar with holidays pdf",
             title="Printable 2027 Calendar with US Holidays (Free PDF, by Month)",
             desc="Free printable 2027 calendar PDF: a one-page yearly view plus 12 monthly pages with US federal holidays marked. US Letter landscape, Sunday start, no sign-up.",
             h1="Printable 2027 calendar with holidays (free PDF)", lead="13 pages in US Letter landscape: the whole year on one page and one month per page, with all 11 US federal holidays (plus the 2028 New Year observance) marked. Instant download.",
             archivo=("printable-2027-calendar.pdf", "PDF · 13 pages · US Letter"), img="t60-printable-2027-calendar.jpg", pasos=imprimir_en, prod="planner_en",
             chips=["Yearly + 12 months", "US holidays", "Sunday start", "Free"],
             cuerpo=f"""<h2>What's in the PDF</h2><ul><li><b>Page 1:</b> all 12 months of 2027 on a single page, with holidays highlighted and listed.</li><li><b>Pages 2–13:</b> one month per page with large boxes and a notes &amp; goals area.</li><li>Weekends lightly shaded; ink-friendly lines.</li></ul>
<h2>2027 US federal holidays</h2>{t_fer_us}<p>Note: July 4, 2027 falls on a Sunday (observed Monday, July 5) and Christmas falls on a Saturday (observed Friday, Dec 24). New Year's Day 2028 is a Saturday, so it's observed on Friday, Dec 31, 2027.</p>
<h2>2027 at a glance</h2><p>2027 is <b>not a leap year</b>: 365 days, starting and ending on a <b>Friday</b>. It has {tot_wd} weekdays and {hab_us} workdays after federal holidays:</p>{tabla_meses("en", US)}
<p>Only need one sheet? Get the <a href="/en/2027-calendar-one-page/">2027 calendar on one page</a>. Planning week by week? Try the <a href="/en/2027-planner-pdf-free/">free 2027 planner PDF</a>.</p>""",
             faq=[Q("Is it really free?", "Yes. It's a direct PDF download, no email required. Print it as often as you like for personal use."),
                  Q("Does the week start on Sunday?", "Yes, Sunday to Saturday, the usual US layout."),
                  Q("Can I print it on A4?", "Yes. Choose “Fit to page” in the print dialog; margins are generous enough for both sizes.")],
             fuentes=[("OPM: Federal holidays", "https://www.opm.gov/policy-data-oversight/pay-leave/federal-holidays/")]),
        dict(slug="2027-calendar-one-page", lang="en", par=None, key="onepage_en", kw="printable 2027 calendar one page",
             title="2027 Calendar on One Page (Free Printable PDF)",
             desc="The whole 2027 calendar on a single printable page: 12 months, Sunday start, US Letter landscape. Free PDF, plus key 2027 dates and week numbers.",
             h1="2027 calendar on one page (printable)", lead="All 12 months of 2027 on one clean sheet. Pin it on the fridge, a wall or your desk. Free PDF, no sign-up.",
             archivo=("2027-calendar-one-page.pdf", "PDF · 1 page · US Letter"), img="t60-2027-calendar-one-page.jpg", pasos=imprimir_en, prod="planner_en",
             chips=["1 page", "12 months", "Sunday start", "Free"],
             cuerpo=f"""<h2>Key 2027 dates to mark</h2>{tabla(["Date", "What"], [(f_en(dt.date(2027, 2, 14)), "Valentine's Day"), (f_en(dt.date(2027, 3, 14)), "Daylight saving time starts (US)"), (f_en(dt.date(2027, 3, 28)), "Easter Sunday"), (f_en(dt.date(2027, 4, 15)), "Tax Day (US)"), (f_en(dt.date(2027, 5, 9)), "Mother's Day (US)"), (f_en(dt.date(2027, 6, 20)), "Father's Day (US)"), (f_en(dt.date(2027, 10, 31)), "Halloween"), (f_en(dt.date(2027, 11, 7)), "Daylight saving time ends (US)"), (f_en(dt.date(2027, 11, 25)), "Thanksgiving")])}
<h2>Quarters in 2027</h2>{tabla(["Quarter", "Dates", "Weekdays"], [(f"Q{q+1}", f"{MES['en'][3*q][:3]} 1 – {MES['en'][3*q+2][:3]} {(dt.date(Y, 3*q+4, 1) - dt.timedelta(days=1)).day if q < 3 else 31}", str(sum(1 for d in dias(dt.date(Y, 3*q+1, 1), (dt.date(Y, 3*q+4, 1) if q < 3 else dt.date(Y+1, 1, 1)) - dt.timedelta(days=1)) if d.weekday() < 5))) for q in range(4)], (2,))}
<h2>Tips for a one-page calendar</h2><ul><li>Use one highlighter color per person or project.</li><li>Mark school breaks, trips and paydays first; they shape the rest.</li><li>Need room to write? The <a href="/en/printable-2027-calendar/">monthly 2027 calendar</a> has a full page per month.</li></ul>""",
             faq=[Q("What day does 2027 start on?", "Friday, January 1, 2027. It also ends on a Friday, December 31."),
                  Q("Is 2027 a leap year?", "No. The next leap year is 2028 (February 29, 2028)."),
                  Q("Does it include holidays?", "This one-page version is clean on purpose. The <a href=\"/en/printable-2027-calendar/\">monthly calendar</a> has US federal holidays marked.")]),
        dict(slug="2027-planner-pdf-free", lang="en", par="planner_es", key="planner_en", kw="2027 planner pdf free",
             title="Free 2027 Planner PDF: Goals, Monthly, Weekly & Habit Pages",
             desc="Free 2027 planner PDF to print: year at a glance, goal-setting page, 12 monthly calendars with US holidays, an undated weekly page and a habit tracker. US Letter, no sign-up.",
             h1="Free 2027 planner PDF", lead="A short, useful planner to start the year: goals, months, a reusable weekly page and a habit tracker. 17 pages, US Letter, instant download.",
             archivo=("2027-planner-free.pdf", "PDF · 17 pages · US Letter"), img="t60-printable-2027-calendar.jpg", pasos=imprimir_en, prod="planner_en",
             chips=["Goals page", "12 months", "Weekly page", "Habit tracker"],
             cuerpo="""<h2>Pages included</h2><ol><li>Cover</li><li>2027 at a glance with US holidays</li><li><b>Goals:</b> word of the year, 3 big goals, why they matter, first steps, what you'll stop doing</li><li>12 monthly calendars (Sunday start) with notes</li><li>Undated <b>weekly page</b> – print it every week</li><li>31-day <b>habit tracker</b> for 12 habits</li></ol>
<h2>Plan 2027 in one afternoon</h2><ol><li><b>30 min:</b> fill in the goals page. Three goals, not ten.</li><li><b>20 min:</b> mark birthdays, trips, bills and fixed dates on the yearly page.</li><li><b>15 min:</b> move this week's items to January and give each goal a first step.</li><li><b>Every Sunday:</b> print a weekly page and pick 3 priorities.</li></ol>
<h2>Free vs. full planner</h2><p>The free planner has one reusable weekly page. The <a href="/en/2027-planners/">full 2027 Planner</a> adds all 53 dated weeks, a hyperlinked tablet version for GoodNotes and budget pages. If the free one is enough, keep using it.</p>""",
             faq=[Q("Do I need to sign up?", "No. The button downloads the PDF directly."),
                  Q("Can I use it in GoodNotes?", "Yes, you can import it and write on it, but it has no clickable tabs. The tabbed digital version is part of the <a href=\"/en/2027-planners/digital-planner-2027-goodnotes/\">full digital planner</a>."),
                  Q("Is there an A4 version?", "This free file is US Letter; it prints fine on A4 with “Fit to page”. The full planner includes a true A4 edition.")]),
        dict(slug="2027-budget-template", lang="en", par="budget_es", key="budget_en", kw="2027 budget template",
             title="2027 Budget Template (Free Excel & Google Sheets Spreadsheet)",
             desc="Free 2027 budget template for Excel and Google Sheets: 12 months of income, fixed and variable expenses, savings, left-over and savings rate with ready formulas.",
             h1="2027 budget template (free spreadsheet)", lead="Plan your money for every month of 2027: type what comes in and what goes out, and totals, left-over and your savings rate calculate automatically.",
             archivo=("2027-budget-template.xlsx", "Excel .xlsx · Google Sheets"), img=None, pasos=excel_en, prod="moneyreset",
             chips=["12 months", "Ready formulas", "Savings rate", "Excel & Sheets"],
             cuerpo="""<h2>What's inside</h2><ul><li><b>Income:</b> salary, side income, bonus or tax refund.</li><li><b>Fixed expenses:</b> 10 categories (rent, utilities, phone, groceries, transportation, health insurance, childcare, insurance, debt, subscriptions).</li>
<li><b>Variable expenses:</b> dining out, clothing, gifts, pets, unexpected.</li><li><b>Savings:</b> emergency fund and goals, paid first.</li><li><b>Formulas:</b> block totals, yearly total, monthly average, left-over and savings rate.</li></ul>
<h2>Build your 2027 budget in 4 steps</h2><ol><li><b>Use take-home pay</b>, not gross salary.</li><li><b>Fixed costs first:</b> average your last 3 months of bills and statements.</li><li><b>Pay yourself first:</b> put a fixed savings amount in every month, even 5%.</li><li><b>Spread what's left</b> across variable categories. If left-over is negative, cut there first.</li></ol>
<h2>Example: the 50/30/20 rule</h2><p>On a $4,000 monthly take-home pay, 50/30/20 means $2,000 for needs, $1,200 for wants and $800 for savings or extra debt payments. Try your own numbers with the <a href="/en/tools/50-30-20-budget-calculator/">50/30/20 calculator</a>, and if you're paying off cards, see the <a href="/en/debt-payoff-planner-2027/">debt payoff planner</a>.</p>""",
             faq=[Q("Does it work in Google Sheets?", "Yes. In Google Drive choose New › File upload, then open it with Google Sheets. All formulas work."),
                  Q("Which currency does it use?", "None is fixed: amounts are plain numbers, so it works in any currency."),
                  Q("What does the paid version add?", "<a href=\"/en/money-reset-2027/\">Money Reset 2027</a> adds daily expense tracking, savings goals, a debt plan and charts.")]),
    ] + __import__("t60b").paginas() + __import__("t95").paginas()  # tanda 2 + T95


def construir(B):
    pags = paginas(B)
    por_key = {p["key"]: p for p in pags}
    for p in pags:
        p["_path"] = ("/" if p["lang"] == "es" else "/en/") + p["slug"] + "/"
    hechos = []
    for p in pags:
        lang, path, es = p["lang"], p["_path"], p["lang"] == "es"
        alt = {lang: path}
        if p["par"]:
            alt["en" if es else "es"] = por_key[p["par"]]["_path"]
        U = B.I.UI[lang]
        k = p["prod"]
        Pk = B.P[k]
        pag = "t60-" + p["slug"][:30]
        fn, fdesc = p["archivo"]
        furl = f"/descargas/{fn}"
        img = f"/img/{p['img']}" if p["img"] else f"/img/{Pk['img']}.webp"
        hub_name = "Plantillas 2027 gratis" if es else "Free 2027 printables"
        home = "/" if es else "/en/"
        howto = {"@context": "https://schema.org", "@type": "HowTo", "name": ("Cómo descargar y usar: " if es else "How to download and use: ") + p["h1"],
                 "inLanguage": lang, "totalTime": "PT5M", "image": B.SITE + img,
                 "step": [{"@type": "HowToStep", "position": i + 1, "text": t} for i, t in enumerate(p["pasos"])]}
        doc = {"@context": "https://schema.org", "@type": "DigitalDocument", "name": p["h1"], "description": p["desc"], "inLanguage": lang,
               "url": B.SITE + furl, "encodingFormat": "application/pdf" if fn.endswith(".pdf") else "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
               "isAccessibleForFree": True, "publisher": {"@type": "Organization", "name": B.MARCA, "url": B.SITE + "/"}}
        schemas = [howto, doc, B.faq_ld(p["faq"]), B.crumbs_ld([(B.MARCA, home), (hub_name, HUB[lang]), (p["h1"], path)])]
        h = B.head(lang, p["title"], p["desc"], path, Pk["og"], Pk["tema"], schemas, alt)
        h += B.header(lang, alt, None, pag)
        dl = "Descargar gratis" if es else "Download free"
        boton = f'<a class="btn big" href="{furl}" download data-dl="{p["key"]}">{dl} <span class="arr">↓</span></a>'
        mismos = [x for x in pags if x["lang"] == lang]
        i0 = mismos.index(p)
        rel = [mismos[(i0 + k) % len(mismos)] for k in range(1, len(mismos))]
        relc = "".join(f'<a class="card rv d{i % 3}" href="{x["_path"]}" style="text-decoration:none;color:inherit"><h3>{E(x["h1"])}</h3><p>{E(x["desc"][:140])}…</p></a>' for i, x in enumerate(rel[:3]))
        fu = "".join(f'<li><a href="{E(u)}" rel="nofollow noopener" target="_blank">{E(t)}</a></li>' for t, u in p.get("fuentes", []))
        pasos = "".join(f"<li>{E(t)}</li>" for t in p["pasos"])
        cta_h = "¿Quieres la versión completa?" if es else "Want the full version?"
        cta_p = ("Si la versión gratis te queda corta, " if es else "If the free version falls short, ") + E(Pk["nombre"]) + (" trae todo lo de arriba y más. Pago único, descarga inmediata." if es else " has all of the above and more. One payment, instant download.")
        h += f"""<main>
<section class="hero"><span class="blob a"></span><span class="blob b"></span><div class="wrap">
<div><div class="crumbs"><a href="{home}">{U['home_name']}</a> › <a href="{HUB[lang]}">{hub_name}</a></div><div class="pill">{'Gratis · sin registro' if es else 'Free · no sign-up'}</div><h1>{E(p['h1'])}</h1><p class="lead">{E(p['lead'])}</p>
<ul class="chips">{''.join(f'<li>{E(c)}</li>' for c in p['chips'])}</ul>
<div class="cta-row">{boton}<div class="price"><small>{E(fdesc)}</small></div></div></div>
<div class="hero-shot"><img src="{img}" alt="{E(p['h1'])}" width="960" height="{(742 if ('printable' in p['img'] or 'one-page' in p['img']) else 679) if p['img'] else 540}" fetchpriority="high"></div>
</div></section>
<section><div class="wrap"><article class="art">{p['cuerpo']}
<h2>{'Cómo descargarlo e imprimirlo' if es and fn.endswith('.pdf') else 'Cómo descargarla y usarla' if es else 'How to download and use it'}</h2><ol>{pasos}</ol>
<p class="center">{boton}</p>
<aside class="promo"><img src="/img/{Pk['img']}.webp" alt="{E(Pk['nombre'])}" width="960" height="540" loading="lazy">
<div><h3>{cta_h}</h3><p>{cta_p}</p>{B.btn(k, pag + '-medio', None, 'btn')}</div></aside>
<h2>{U['k_faq']}</h2><div class="faq">{B.faq_html(p['faq'])}</div>
{f'<h2>{"Fuentes" if es else "Sources"}</h2><ul class="src">{fu}</ul>' if fu else ''}
</article></div></section>
<section class="alt"><div class="wrap"><div class="center"><div class="kicker">{'Más descargas gratis 2027' if es else 'More free 2027 downloads'}</div></div><div class="grid">{relc}</div>
<p class="center" style="margin-top:20px"><a class="btn ghost" href="{HUB[lang]}">{'Ver todas las plantillas 2027 gratis' if es else 'See all free 2027 printables'} →</a></p></div></section>
</main>"""
        h += B.footer(lang)
        B.URLS.append((path, "0.8", alt))
        hechos.append(B.write(path, h))
    # hubs
    for lang in ("es", "en"):
        es = lang == "es"
        path = HUB[lang]
        alt = dict(HUB)
        U = B.I.UI[lang]
        mis = [p for p in pags if p["lang"] == lang]
        title = "Plantillas 2027 gratis: calendario, planner y presupuesto" if es else "Free 2027 Printables: Calendar, Planner & Budget Template"
        desc = ("Descargas gratis para 2027: calendario para imprimir, calendario con feriados de Argentina, planner, agenda semanal, calendarios con feriados de México, España, Colombia y Chile, semanas numeradas, reto de ahorro 52 semanas, habit tracker, presupuesto anual y planilla de gastos en Excel. Sin registro." if es
                else "Free 2027 downloads: printable calendar with US holidays, one-page calendar, UK and Canada 2027 calendars, week numbers, a 2027 planner PDF, habit tracker, 52-week savings challenge and a 2027 budget template. No sign-up.")
        faq = ([("¿Son gratis de verdad?", "<p>Sí. Todos los archivos de esta página se descargan directo, sin email ni registro.</p>"),
                ("¿Puedo compartirlos?", "<p>Comparte el enlace a esta página. Los archivos son para uso personal; no los revendas.</p>")] if es else
               [("Are these really free?", "<p>Yes. Every file on this page downloads directly, no email or sign-up.</p>"),
                ("Can I share them?", "<p>Share the link to this page. Files are for personal use; please don't resell them.</p>")])
        schemas = [B.faq_ld(faq), B.crumbs_ld([(B.MARCA, "/" if es else "/en/"), ("Plantillas 2027 gratis" if es else "Free 2027 printables", path)]),
                   {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": B.SITE + p["_path"], "name": p["h1"]} for i, p in enumerate(mis)]}]
        h = B.head(lang, title, desc, path, B.P["planner" if es else "planner_en"]["og"], "", schemas, alt)
        h += B.header(lang, alt, None, "t60-hub")
        cards = "".join(f'<a class="card rv d{i % 3}" href="{p["_path"]}" style="text-decoration:none;color:inherit"><div class="ico">{"📊" if p["archivo"][0].endswith(".xlsx") else "🗓️"}</div><h3>{E(p["h1"])}</h3><p>{E(p["archivo"][1])}. {E(p["desc"][:120])}…</p></a>' for i, p in enumerate(mis))
        extra = ('<p class="center" style="margin-top:24px">También gratis: <a href="/herramientas/calendario-2027-para-imprimir/">calendario 2027 interactivo</a> · <a href="/herramientas/habit-tracker-para-imprimir/">habit tracker</a> · <a href="/guias/feriados-2027-argentina/">feriados 2027</a> · <a href="/herramientas/">todas las herramientas</a></p>' if es else
                 '<p class="center" style="margin-top:24px">Also free: <a href="/en/tools/printable-calendar-2027/">interactive 2027 calendar</a> · <a href="/en/tools/printable-habit-tracker/">habit tracker</a> · <a href="/en/tools/">all tools</a></p>')
        h += f"""<main><section><div class="wrap"><div class="crumbs"><a href="{'/' if es else '/en/'}">{U['home_name']}</a> › {'Plantillas 2027 gratis' if es else 'Free 2027 printables'}</div>
<h1>{'Plantillas 2027 gratis para descargar' if es else 'Free 2027 printables and templates'}</h1><p class="sub">{E(desc)}</p>
<div class="grid" style="margin-top:30px">{cards}</div>{extra}</div></section>
<section class="alt"><div class="wrap"><div class="faq">{B.faq_html(faq)}</div></div></section></main>"""
        h += B.footer(lang)
        B.URLS.append((path, "0.9", alt))
        hechos.append(B.write(path, h))
    return hechos


def bloque_home(lang):
    es = lang == "es"
    links = ([("Calendario 2027 PDF", "/calendario-2027-para-imprimir-pdf/"), ("Calendario 2027 con feriados", "/calendario-2027-feriados-argentina-pdf/"),
              ("Planner 2027 gratis", "/planner-2027-para-imprimir-gratis/"), ("Agenda 2027 semanal", "/agenda-2027-semanal-para-imprimir/"),
              ("Presupuesto 2027 Excel", "/presupuesto-2027-excel/"), ("Gastos mensuales Excel", "/plantilla-gastos-mensuales-excel-gratis/"), ("Calendario 2027 México", "/calendario-2027-mexico-dias-festivos/"), ("Calendario 2027 España", "/calendario-2027-espana-festivos/"), ("Calendario 2027 Colombia", "/calendario-2027-colombia-festivos/"), ("Reto 52 semanas 2027", "/reto-ahorro-52-semanas-2027/"), ("Habit tracker 2027", "/habit-tracker-2027-para-imprimir/")] if es else
             [("Printable 2027 calendar", "/en/printable-2027-calendar/"), ("2027 calendar one page", "/en/2027-calendar-one-page/"),
              ("Free 2027 planner PDF", "/en/2027-planner-pdf-free/"), ("2027 budget template", "/en/2027-budget-template/"), ("UK 2027 calendar", "/en/uk-2027-calendar-bank-holidays/"), ("Canada 2027 calendar", "/en/canada-2027-calendar-holidays/"), ("2027 savings challenge", "/en/2027-savings-challenge-printable/"), ("2027 habit tracker", "/en/2027-habit-tracker/")])
    li = " · ".join(f'<a href="{u}">{E(t)}</a>' for t, u in links)
    h = "Descargas 2027 gratis (sin registro)" if es else "Free 2027 downloads (no sign-up)"
    return f'<section class="alt"><div class="wrap center"><h2 class="rv">{h}</h2><p>{li}</p><p><a class="btn" href="{HUB[lang]}">{"Ver todas" if es else "See all"} →</a></p></div></section>'
