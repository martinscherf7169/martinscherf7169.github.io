"""T60 tanda 2 (17/12/2026): 12 páginas más de descargas gratis 2027 (calendarios por país, semanas numeradas,
reto de ahorro de 52 semanas y habit tracker), ES + EN. Las agrega t60.paginas(); los archivos los genera t60_archivos.py.
Los feriados de cada país viven acá (fuente única para la página y el PDF)."""
import datetime as dt
import html

E = html.escape
D = dt.date
Y = 2027
PASCUA = D(2027, 3, 28)


def lunes_sig(d):
    """Ley Emiliani (Colombia): si no cae lunes, pasa al lunes siguiente."""
    return d + dt.timedelta(days=(7 - d.weekday()) % 7)


MX = {D(2027, 1, 1): "Año Nuevo", D(2027, 2, 1): "Día de la Constitución (5 de febrero)", D(2027, 3, 15): "Natalicio de Benito Juárez (21 de marzo)",
      D(2027, 5, 1): "Día del Trabajo", D(2027, 9, 16): "Día de la Independencia", D(2027, 11, 15): "Revolución Mexicana (20 de noviembre)",
      D(2027, 12, 25): "Navidad"}
ESP = {D(2027, 1, 1): "Año Nuevo", D(2027, 1, 6): "Epifanía del Señor (Reyes)", D(2027, 3, 25): "Jueves Santo (casi todas las CC. AA.)",
       D(2027, 3, 26): "Viernes Santo", D(2027, 5, 1): "Fiesta del Trabajo", D(2027, 8, 15): "Asunción de la Virgen (domingo)",
       D(2027, 10, 12): "Fiesta Nacional de España", D(2027, 11, 1): "Todos los Santos", D(2027, 12, 6): "Día de la Constitución",
       D(2027, 12, 8): "Inmaculada Concepción", D(2027, 12, 25): "Navidad"}
CO = {D(2027, 1, 1): "Año Nuevo", lunes_sig(D(2027, 1, 6)): "Reyes Magos (trasladado)", lunes_sig(D(2027, 3, 19)): "San José (trasladado)",
      D(2027, 3, 25): "Jueves Santo", D(2027, 3, 26): "Viernes Santo", D(2027, 5, 1): "Día del Trabajo",
      lunes_sig(PASCUA + dt.timedelta(days=39)): "Ascensión del Señor (trasladado)", lunes_sig(PASCUA + dt.timedelta(days=60)): "Corpus Christi (trasladado)",
      lunes_sig(PASCUA + dt.timedelta(days=68)): "Sagrado Corazón (trasladado)", lunes_sig(D(2027, 6, 29)): "San Pedro y San Pablo (trasladado)",
      D(2027, 7, 20): "Día de la Independencia", D(2027, 8, 7): "Batalla de Boyacá", lunes_sig(D(2027, 8, 15)): "Asunción de la Virgen (trasladado)",
      lunes_sig(D(2027, 10, 12)): "Día de la Raza (trasladado)", D(2027, 11, 1): "Todos los Santos",
      lunes_sig(D(2027, 11, 11)): "Independencia de Cartagena (trasladado)", D(2027, 12, 8): "Inmaculada Concepción", D(2027, 12, 25): "Navidad"}
CL = {D(2027, 1, 1): "Año Nuevo", D(2027, 3, 26): "Viernes Santo", D(2027, 3, 27): "Sábado Santo", D(2027, 5, 1): "Día del Trabajo",
      D(2027, 5, 21): "Día de las Glorias Navales", D(2027, 6, 21): "Día de los Pueblos Indígenas (solsticio)", D(2027, 6, 28): "San Pedro y San Pablo (trasladado)",
      D(2027, 7, 16): "Virgen del Carmen", D(2027, 8, 15): "Asunción de la Virgen (domingo)", D(2027, 9, 18): "Independencia Nacional",
      D(2027, 9, 19): "Glorias del Ejército", D(2027, 10, 11): "Encuentro de Dos Mundos (trasladado)", D(2027, 10, 31): "Iglesias Evangélicas (domingo)",
      D(2027, 11, 1): "Todos los Santos", D(2027, 12, 8): "Inmaculada Concepción", D(2027, 12, 25): "Navidad"}
UK = {D(2027, 1, 1): "New Year's Day", D(2027, 3, 26): "Good Friday", D(2027, 3, 29): "Easter Monday (not Scotland)", D(2027, 5, 3): "Early May bank holiday",
      D(2027, 5, 31): "Spring bank holiday", D(2027, 8, 30): "Summer bank holiday (not Scotland)", D(2027, 12, 27): "Christmas Day (substitute)",
      D(2027, 12, 28): "Boxing Day (substitute)"}
UK_EXTRA = [("Scotland", "Mon, Jan 4 (2 January, substitute) · Mon, Aug 2 (Summer bank holiday) · Tue, Nov 30 (St Andrew's Day). No Easter Monday or late-August holiday."),
            ("Northern Ireland", "Wed, Mar 17 (St Patrick's Day) · Mon, Jul 12 (Battle of the Boyne), plus the England & Wales dates.")]
CA = {D(2027, 1, 1): "New Year's Day", D(2027, 2, 15): "Family Day (AB, BC, NB, ON, SK; MB/PE/NS other names)", D(2027, 3, 26): "Good Friday",
      D(2027, 5, 24): "Victoria Day (not NS, PE, NL, QC: Patriots' Day)", D(2027, 7, 1): "Canada Day", D(2027, 8, 2): "Civic Holiday (most provinces, not statutory everywhere)",
      D(2027, 9, 6): "Labour Day", D(2027, 9, 30): "Truth and Reconciliation Day (federal + some provinces)", D(2027, 10, 11): "Thanksgiving (not NS, NB, PE, NL)",
      D(2027, 11, 11): "Remembrance Day (not ON, QC, MB, NS)", D(2027, 12, 27): "Christmas Day (observed)", D(2027, 12, 28): "Boxing Day (observed; ON + federal)"}

PE = {D(2027, 1, 1): "Año Nuevo", D(2027, 3, 25): "Jueves Santo", D(2027, 3, 26): "Viernes Santo", D(2027, 5, 1): "Día del Trabajo",
      D(2027, 6, 7): "Batalla de Arica y Día de la Bandera", D(2027, 6, 29): "San Pedro y San Pablo", D(2027, 7, 23): "Día de la Fuerza Aérea del Perú",
      D(2027, 7, 28): "Fiestas Patrias", D(2027, 7, 29): "Fiestas Patrias", D(2027, 8, 6): "Batalla de Junín", D(2027, 8, 30): "Santa Rosa de Lima",
      D(2027, 10, 8): "Combate de Angamos", D(2027, 11, 1): "Todos los Santos", D(2027, 12, 8): "Inmaculada Concepción",
      D(2027, 12, 9): "Batalla de Ayacucho", D(2027, 12, 25): "Navidad"}
FERIADOS = {"pe": PE, "mx": MX, "es": ESP, "co": CO, "cl": CL, "uk": UK, "ca": CA}


def paginas():
    import t60 as T
    tabla, f_es, f_en, tabla_meses, finde_largos, dias = T.tabla, T.f_es, T.f_en, T.tabla_meses, T.finde_largos, T.dias
    Q = lambda q, a: (q, f"<p>{a}</p>")
    tot_wd = sum(1 for d in dias(D(Y, 1, 1), D(Y, 12, 31)) if d.weekday() < 5)
    imp_es = ["Descarga el PDF (no pide registro).", "Ábrelo con el lector de PDF o el navegador y elige Imprimir.",
              "Elige tamaño Carta o A4 y «Ajustar a la página».", "Imprime todo o solo los meses que necesites (páginas 2 a 13)."]
    imp_en = ["Download the PDF (no sign-up).", "Open it in your PDF reader or browser and choose Print.",
              "Pick A4 or US Letter and “Fit to page”.", "Print everything or only the pages you need (2–13 are the months)."]

    def fer_tabla(fer, es=True):
        return tabla(["Fecha", "Festivo"] if es else ["Date", "Holiday"], [((f_es if es else f_en)(d), E(n)) for d, n in sorted(fer.items())])

    def largos(fer, es=True):
        f = f_es if es else f_en
        filas = [(f(a), f(b), str(n), E(" + ".join(fer[x] for x in dias(a, b) if x in fer))) for a, b, n in finde_largos(fer)]
        return tabla(["Desde", "Hasta", "Días", "Motivo"] if es else ["From", "To", "Days", "Why"], filas, (2,)), len(filas)

    def hab(fer):
        return tot_wd - sum(1 for d in fer if d.weekday() < 5)

    def pais(slug, key, kw, nombre, fer, archivo, tam, termino, fuente, intro, extra_faq, extra_html=""):
        sing = termino
        termino_pl = "días festivos" if termino == "día festivo" else termino + "s"
        t_l, n_l = largos(fer)
        lab = sum(1 for d in fer if d.weekday() < 5)
        return dict(slug=slug, lang="es", par=None, key=key, kw=kw,
                    title=f"Calendario 2027 {nombre} con {termino_pl} para imprimir (PDF gratis)",
                    desc=f"Calendario 2027 de {nombre} con los {len(fer)} {termino_pl} marcados, puentes y días hábiles por mes. PDF gratis para imprimir: anual + 12 meses, sin registro.",
                    h1=f"Calendario 2027 {nombre} con {termino_pl} (PDF)", lead=f"Los {termino_pl} de {nombre} 2027 marcados en la hoja anual y en cada mes, con la lista completa al pie. {tam}, semana de lunes a domingo. Descarga directa y gratis.",
                    archivo=(archivo, f"PDF · 13 páginas · {tam}"), img=None, pasos=imp_es, prod="planner",
                    chips=[f"{len(fer)} {termino_pl}", f"{n_l} puentes", "Lunes a domingo", "Gratis"],
                    cuerpo=f"""<h2>{termino_pl[0].upper() + termino_pl[1:]} de {nombre} 2027</h2><p>{intro}</p>{fer_tabla(fer)}
<p>De esos {len(fer)}, <b>{lab} caen entre lunes y viernes</b>; el resto cae en fin de semana.</p>
<h2>Puentes y fines de semana largos 2027</h2><p>Bloques de 3 días o más sin trabajo para la mayoría (sábados y domingos incluidos):</p>{t_l}
<h2>Días hábiles por mes en {nombre}</h2><p>En 2027 hay <b>{hab(fer)} días hábiles</b> (lunes a viernes menos {termino_pl} nacionales). Sirve para plazos, nómina y metas de ventas:</p>
{tabla_meses("es", fer)}{extra_html}
<p>¿Sin {termino_pl}? Usa el <a href="/calendario-2027-para-imprimir-pdf/">calendario 2027 para imprimir</a>. ¿Quieres ver las semanas? Está el <a href="/calendario-2027-con-semanas-numeradas/">calendario 2027 con semanas numeradas</a>.</p>""",
                    faq=[Q("¿Es gratis?", "Sí. Es un PDF de descarga directa, sin email ni registro, para uso personal."),
                         Q(f"¿Cuántos {termino_pl} tiene {nombre} en 2027?", f"{len(fer)} {termino_pl} nacionales; {lab} caen en día de semana.")] + extra_faq +
                        [Q("¿Qué pasa si cambia algún festivo?", "Si el gobierno publica un cambio, actualizamos el PDF en esta misma dirección.")],
                    fuentes=[fuente])

    t_semanas_es = tabla(["Semana", "Lunes", "Domingo"], [(str(w), f_es(D.fromisocalendar(Y, w, 1)), f_es(D.fromisocalendar(Y, w, 7))) for w in range(1, 53)], (0,))
    t_semanas_en = tabla(["Week", "Monday", "Sunday"], [(str(w), f_en(D.fromisocalendar(Y, w, 1)), f_en(D.fromisocalendar(Y, w, 7))) for w in range(1, 53)], (0,))
    t_reto = tabla(["Mes", "Semanas", "Aporte del mes (base 1.000)", "Acumulado"],
                   [(T.MES["es"][m].capitalize(), f"{a}–{b}", f"{sum(range(a, b + 1)) * 1000:,}".replace(",", "."), f"{sum(range(1, b + 1)) * 1000:,}".replace(",", "."))
                    for m, (a, b) in enumerate(_semanas_por_mes())], (2, 3))
    t_save = tabla(["Month", "Weeks", "Deposits", "Running total"],
                   [(T.MES["en"][m], f"{a}–{b}", f"${sum(range(a, b + 1)):,}", f"${sum(range(1, b + 1)):,}") for m, (a, b) in enumerate(_semanas_por_mes())], (2, 3))

    return [
        pais("calendario-2027-mexico-dias-festivos", "cal_mx", "calendario 2027 méxico con festivos para imprimir pdf", "México", MX,
             "calendario-2027-mexico-festivos.pdf", "Carta horizontal", "día festivo",
             ("Ley Federal del Trabajo, art. 74", "https://www.diputados.gob.mx/LeyesBiblio/pdf/LFT.pdf"),
             "Son los 7 días de descanso obligatorio del artículo 74 de la Ley Federal del Trabajo. Tres se recorren al lunes (Constitución, Benito Juárez y Revolución), así que generan puentes. El 1 de octubre solo es festivo cada seis años (el próximo es 2030), por eso no figura.",
             [Q("¿Jueves y Viernes Santo son festivos en México?", "No son de descanso obligatorio por ley, aunque muchas empresas y escuelas los dan. En 2027 caen el 25 y 26 de marzo."),
              Q("¿El 12 de diciembre es día festivo?", "No es descanso obligatorio por ley; se marca como fecha religiosa. Depende de tu empleador.")]),
        pais("calendario-2027-espana-festivos", "cal_esp", "calendario 2027 españa con festivos para imprimir", "España", ESP,
             "calendario-2027-espana-festivos.pdf", "A4 horizontal", "festivo",
             ("BOE: fiestas laborales 2027", "https://www.boe.es/"),
             "Festivos nacionales y comunes a casi todo el país. Cada comunidad autónoma sustituye o añade algunos (por ejemplo, el Jueves Santo no es festivo en Cataluña ni en la Comunitat Valenciana, que tienen Lunes de Pascua) y cada municipio fija dos fiestas locales. Como el 15 de agosto cae en domingo, varias comunidades lo trasladan al lunes 16.",
             [Q("¿Cuál es el puente más largo de 2027 en España?", "Semana Santa: del jueves 25 al domingo 28 de marzo (4 días) en casi todas las comunidades. En diciembre, el lunes 6 (Constitución) y el miércoles 8 (Inmaculada) permiten un acueducto pidiendo el martes 7."),
              Q("¿Trae los festivos de mi comunidad?", "Trae los nacionales. Marca a mano los de tu comunidad y los dos locales: el PDF deja espacio en cada día.")]),
        pais("calendario-2027-colombia-festivos", "cal_co", "calendario 2027 colombia con festivos pdf", "Colombia", CO,
             "calendario-2027-colombia-festivos.pdf", "Carta horizontal", "festivo",
             ("Ley 51 de 1983 (Ley Emiliani)", "https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=4954"),
             "Colombia tiene 18 festivos. Por la Ley Emiliani, muchos se trasladan al lunes siguiente, por eso 2027 tiene tantos puentes. Los que no se mueven son Año Nuevo, Jueves y Viernes Santo, 1 de mayo, 20 de julio, 7 de agosto, 8 y 25 de diciembre.",
             [Q("¿Cuántos puentes festivos hay en Colombia en 2027?", f"{len(finde_largos(CO))} fines de semana largos, casi todos de lunes festivo. La tabla de arriba los lista uno por uno."),
              Q("¿Por qué el Día de la Raza es el 18 de octubre?", "El 12 de octubre de 2027 cae martes y la Ley Emiliani lo traslada al lunes siguiente, el 18.")]),
        pais("calendario-2027-peru-feriados", "cal_pe", "calendario 2027 con feriados perú para imprimir", "Perú", PE,
             "calendario-2027-peru-feriados.pdf", "A4 horizontal", "feriado",
             ("Feriados nacionales (gob.pe)", "https://www.gob.pe/feriados"),
             "Feriados nacionales del Decreto Legislativo 713 y sus modificatorias (las leyes de 2022 y 2023 sumaron el 7 de junio, el 23 de julio, el 6 de agosto y el 9 de diciembre). En Perú los feriados no se trasladan: si caen en fin de semana, se pierden. Los «días no laborables» que el Ejecutivo decreta durante el año para el sector público no se incluyen porque se anuncian sobre la marcha.",
             [Q("¿Fiestas Patrias 2027 dan fin de semana largo?", "Sí: el 28 y 29 de julio caen miércoles y jueves. Si el Gobierno declara no laborable el viernes 30, como hizo otros años, el feriado se estira hasta el domingo 1 de agosto."),
              Q("¿Los días no laborables son obligatorios para privados?", "No. En el sector privado se aplican solo si el empleador lo acuerda, y las horas se suelen compensar.")]),
        pais("calendario-2027-chile-feriados", "cal_cl", "calendario 2027 chile con feriados para imprimir", "Chile", CL,
             "calendario-2027-chile-feriados.pdf", "Carta horizontal", "feriado",
             ("Feriados legales en Chile (gob.cl)", "https://www.feriados.cl/"),
             "Feriados legales nacionales. San Pedro y San Pablo y el Encuentro de Dos Mundos se trasladan al lunes más cercano (Ley 19.668). El Día de los Pueblos Indígenas cae en el solsticio de invierno, el lunes 21 de junio en 2027. Hay además feriados regionales (Arica, Chillán) que no se incluyen.",
             [Q("¿Fiestas Patrias 2027 caen en fin de semana?", "Sí: el 18 es sábado y el 19 domingo, así que no hay fin de semana largo extra en septiembre salvo que se decrete un feriado adicional."),
              Q("¿Hay feriados irrenunciables?", "Sí: 1 de enero, 1 de mayo, 18 y 19 de septiembre y 25 de diciembre son irrenunciables para el comercio.")]),
        dict(slug="calendario-2027-con-semanas-numeradas", lang="es", par="weeks_en", key="weeks_es", kw="calendario 2027 con semanas numeradas para imprimir",
             title="Calendario 2027 con semanas numeradas para imprimir (PDF gratis)",
             desc="Calendario 2027 con número de semana ISO en cada fila: hoja anual + 12 meses, de lunes a domingo, y tabla de las 52 semanas con sus fechas. PDF gratis para imprimir.",
             h1="Calendario 2027 con semanas numeradas (PDF)", lead="Cada fila lleva su número de semana (norma ISO 8601, la que usan Excel, Outlook y la mayoría de las empresas). Hoja anual + 12 meses en A4 horizontal, gratis y sin registro.",
             archivo=("calendario-2027-semanas-numeradas.pdf", "PDF · 13 páginas · A4"), img=None, pasos=imp_es, prod="planner",
             chips=["52 semanas ISO", "Lunes a domingo", "Anual + 12 meses", "Gratis"],
             cuerpo=f"""<h2>Cómo se numeran las semanas en 2027</h2><p>Por la norma ISO 8601 la semana 1 es la que contiene el primer jueves del año. Como el 1 de enero de 2027 es viernes, <b>la semana 1 empieza el lunes 4 de enero</b>; el 1, 2 y 3 de enero todavía pertenecen a la semana 53 de 2026. 2027 tiene <b>52 semanas</b>: la última va del 27 de diciembre al 2 de enero de 2028.</p>
<h2>Las 52 semanas de 2027</h2>{t_semanas_es}
<h2>Para qué sirve</h2><ul><li><b>Trabajo:</b> sprints, entregas y reportes semanales («entregamos en la semana 14»).</li><li><b>Logística y producción:</b> muchos proveedores confirman fechas por semana.</li><li><b>Embarazo, entrenamiento o estudio:</b> seguir un plan de N semanas.</li></ul>
<p>En Excel o Google Sheets el número de semana sale con <code>=ISO.NUM.DE.SEMANA(A1)</code> (en inglés <code>=ISOWEEKNUM(A1)</code>). Si usas la semana empezando en domingo (Estados Unidos), los números cambian: este calendario sigue ISO.</p>
<p>¿Necesitas los festivos? Mira los calendarios de <a href="/calendario-2027-feriados-argentina-pdf/">Argentina</a>, <a href="/calendario-2027-mexico-dias-festivos/">México</a>, <a href="/calendario-2027-espana-festivos/">España</a>, <a href="/calendario-2027-colombia-festivos/">Colombia</a> y <a href="/calendario-2027-chile-feriados/">Chile</a>.</p>""",
             faq=[Q("¿Cuántas semanas tiene 2027?", "52 semanas ISO. La semana 1 empieza el lunes 4 de enero de 2027 y la 52 termina el domingo 2 de enero de 2028."),
                  Q("¿En qué semana estamos?", "Busca la fecha en la tabla de arriba, o en Excel usa =ISO.NUM.DE.SEMANA(HOY())."),
                  Q("¿El 1 de enero de 2027 es semana 1?", "No. Cae en la semana 53 de 2026, porque la semana 1 tiene que contener el primer jueves del año (7 de enero).")]),
        dict(slug="reto-ahorro-52-semanas-2027", lang="es", par="save_en", key="save_es", kw="reto de ahorro 52 semanas 2027 excel",
             title="Reto de ahorro de 52 semanas 2027: plantilla Excel gratis",
             desc="Reto de las 52 semanas 2027 en Excel gratis: eliges el monto base y la planilla calcula el aporte de cada semana, el acumulado y el total del año. Con fechas, modo inverso y casilla de hecho.",
             h1="Reto de ahorro de 52 semanas 2027 (Excel gratis)", lead="Ahorras un poco más cada semana: la semana 1 pones 1 vez el monto base, la semana 2 dos veces… y al final del año juntas 1.378 veces la base. La planilla lo calcula sola con las fechas de 2027.",
             archivo=("reto-ahorro-52-semanas-2027.xlsx", "Excel .xlsx · también Google Sheets"), img=None, pasos=["Descarga el archivo .xlsx (no pide registro).", "Ábrelo en Excel, Google Sheets (Archivo › Importar) o LibreOffice.",
              "Escribe tu monto base en la celda B1: todo se recalcula.", "Cada viernes deposita el monto de la semana y marca una «x» en Hecho."],
             prod="presupuesto", chips=["52 semanas con fecha", "Monto base editable", "Modo inverso", "Excel y Sheets"],
             cuerpo=f"""<h2>Cómo funciona el reto</h2><p>Semana 1: depositas 1 × base. Semana 2: 2 × base. Semana 52: 52 × base. En total ahorras 1 + 2 + … + 52 = <b>1.378 veces la base</b>. Con base 1.000 juntas 1.378.000; con base 5.000, 6.890.000.</p>
<p>Las fechas son los <b>viernes</b> de 2027: el primero es el 1 de enero y el último el 24 de diciembre, justo para las fiestas.</p>
<h2>Cuánto llevas cada mes (base 1.000)</h2>{t_reto}
<h2>Modo inverso: el truco para no abandonar</h2><p>El reto clásico es fácil en enero y pesado en diciembre, cuando hay aguinaldo pero también regalos. La planilla trae una columna <b>inversa</b> (52 × base la primera semana y 1 × base la última): mismo total, pero el esfuerzo grande queda al principio, cuando la motivación está alta.</p>
<h2>Consejos</h2><ul><li>Elige una base que puedas sostener: la semana 52 vas a poner 52 veces esa base.</li><li>Abre una cuenta o un fondo aparte solo para el reto, así no lo gastas.</li><li>Si te atrasas, no abandones: marca las semanas que pudiste y sigue.</li></ul>
<p>Para el plan completo del año usa el <a href="/presupuesto-2027-excel/">presupuesto personal 2027 en Excel</a>, y para calcular plazos la <a href="/herramientas/calculadora-de-ahorro/">calculadora de ahorro</a>.</p>""",
             faq=[Q("¿Cuánto se ahorra con el reto de 52 semanas?", "1.378 veces el monto base. Con base 1.000 son 1.378.000 en el año."),
                  Q("¿Puedo empezar en otra fecha?", "Sí. Cambia la primera fecha en la columna B y las demás se recalculan sumando 7 días."),
                  Q("¿Funciona en el celular?", "Sí, con Google Sheets o Excel en el celular. Marcar la «x» cada semana lleva un segundo.")]),
        dict(slug="habit-tracker-2027-para-imprimir", lang="es", par="habit_en", key="habit_es", kw="habit tracker 2027 para imprimir pdf",
             title="Habit tracker 2027 para imprimir gratis (PDF, 12 meses con fechas)",
             desc="Habit tracker 2027 gratis en PDF: una hoja por mes con los días y fechas reales de 2027, 10 hábitos por mes, año en píxeles y revisión mensual. A4 horizontal, sin registro.",
             h1="Habit tracker 2027 para imprimir (PDF gratis)", lead="Un registro de hábitos con las fechas reales de 2027: una hoja por mes con el día de la semana en cada columna, 10 hábitos y un espacio para revisar cómo te fue. Más una hoja «año en píxeles».",
             archivo=("habit-tracker-2027.pdf", "PDF · 13 páginas · A4"), img=None, pasos=imp_es, prod="planner",
             chips=["12 meses con fechas", "10 hábitos por mes", "Año en píxeles", "Gratis"],
             cuerpo="""<h2>Qué trae el PDF</h2><ul><li><b>Página 1 · Año en píxeles:</b> 12 columnas × 31 días para pintar con un color cómo fue cada día (ánimo, energía o un hábito clave).</li>
<li><b>Páginas 2 a 13:</b> un mes por hoja con los días 1 a 28/30/31 y la inicial del día (L, M, X…), así ves de un vistazo los fines de semana. 10 filas de hábitos, columna de total y un recuadro «qué funcionó / qué cambio».</li></ul>
<h2>Cómo elegir hábitos que duren</h2><ol><li><b>Pocos y chicos:</b> empieza con 3 a 5. «Caminar 10 minutos» le gana a «ir al gimnasio 2 horas».</li><li><b>Atados a algo que ya haces:</b> «después del café, leo 5 páginas».</li><li><b>Nunca dos días seguidos sin marcar:</b> fallar uno es normal, dos es empezar a dejarlo.</li><li><b>Revisa a fin de mes:</b> los que marcaste menos del 50 % se achican o se cambian.</li></ol>
<h2>10 ideas de hábitos para 2027</h2><p>Tomar 2 litros de agua · caminar 8.000 pasos · leer 10 páginas · dormir antes de las 23 · anotar gastos · 10 minutos de orden · sin celular la primera hora · estirar 5 minutos · cocinar en casa · escribir 3 cosas buenas del día.</p>
<p>Si prefieres completarlo en pantalla, usa el <a href="/herramientas/habit-tracker-para-imprimir/">habit tracker interactivo</a>. Para fijar las metas que le dan sentido a los hábitos: <a href="/plantilla-metas-2027/">plantilla de metas 2027</a> y el <a href="/planner-2027-para-imprimir-gratis/">planner 2027 gratis</a>.</p>""",
             faq=[Q("¿Las hojas tienen fechas?", "Sí: cada mes trae sus días reales de 2027 con la inicial del día de la semana."),
                  Q("¿Cuántos hábitos entran?", "10 por mes. Si quieres seguir más, imprime dos veces la hoja del mes."),
                  Q("¿Qué es el año en píxeles?", "Una cuadrícula de 365 casillas: pintas cada día con un color según cómo fue (por ejemplo, de verde a rojo según tu ánimo). A fin de año ves el patrón completo.")]),
        # ------------------------------------------------------------- EN
        dict(slug="uk-2027-calendar-bank-holidays", lang="en", par=None, key="cal_uk", kw="uk 2027 calendar with bank holidays printable",
             title="UK 2027 Calendar with Bank Holidays (Free Printable PDF, A4)",
             desc="Free printable UK 2027 calendar with all bank holidays for England & Wales marked, plus Scotland and Northern Ireland dates and week numbers. A4 landscape, Monday start.",
             h1="UK 2027 calendar with bank holidays (printable PDF)", lead="A4 landscape, Monday start, with the 8 England & Wales bank holidays marked on a yearly page and 12 monthly pages, and ISO week numbers on every row. Free, no sign-up.",
             archivo=("uk-2027-calendar-bank-holidays.pdf", "PDF · 13 pages · A4"), img=None, pasos=imp_en, prod="planner_en",
             chips=["8 bank holidays", "Week numbers", "Monday start", "Free"],
             cuerpo=f"""<h2>UK bank holidays 2027 (England &amp; Wales)</h2>{fer_tabla(UK, False)}
<p>Christmas Day falls on a Saturday and Boxing Day on a Sunday in 2027, so the substitute days are <b>Monday 27 and Tuesday 28 December</b>.</p>
<h2>Scotland and Northern Ireland</h2>{tabla(["Nation", "Differences in 2027"], UK_EXTRA)}
<h2>Long weekends in 2027</h2>{largos(UK, False)[0]}
<h2>Working days</h2><p>England &amp; Wales have <b>{hab(UK)} working days</b> in 2027 (weekdays minus bank holidays):</p>{tabla_meses("en", UK)}
<p>Week numbers follow ISO 8601: week 1 starts Monday 4 January 2027. See the full list on the <a href="/en/2027-calendar-with-week-numbers/">2027 calendar with week numbers</a>.</p>""",
             faq=[Q("How many bank holidays are there in 2027 in the UK?", "8 in England and Wales, 9 in Scotland and 10 in Northern Ireland."),
                  Q("When is the Easter bank holiday weekend 2027?", "Good Friday 26 March to Easter Monday 29 March 2027 (Easter Monday is not a bank holiday in Scotland)."),
                  Q("Is it A4?", "Yes, A4 landscape, Monday to Sunday, the usual UK layout.")],
             fuentes=[("GOV.UK: UK bank holidays", "https://www.gov.uk/bank-holidays")]),
        dict(slug="canada-2027-calendar-holidays", lang="en", par=None, key="cal_ca", kw="2027 canadian calendar with holidays printable free",
             title="2027 Canada Calendar with Statutory Holidays (Free Printable PDF)",
             desc="Free printable 2027 Canadian calendar with national and most provincial statutory holidays marked, long weekends and working days. US Letter landscape, Sunday start.",
             h1="2027 Canada calendar with holidays (printable PDF)", lead="US Letter landscape, Sunday start, with Canada's national holidays and the main provincial ones marked on a yearly page and 12 monthly pages. Free, no sign-up.",
             archivo=("canada-2027-calendar-holidays.pdf", "PDF · 13 pages · Letter"), img=None, pasos=imp_en, prod="planner_en",
             chips=[f"{len(CA)} holidays", "Provinces noted", "Sunday start", "Free"],
             cuerpo=f"""<h2>Canadian holidays 2027</h2><p>Statutory holidays vary by province. The list below shows the national ones and the most common provincial ones, with notes on where they don't apply.</p>{fer_tabla(CA, False)}
<p>Christmas Day (Saturday) and Boxing Day (Sunday) are observed on <b>Monday 27 and Tuesday 28 December</b> for most employers. Quebec also has Saint-Jean-Baptiste (Thursday, June 24); Newfoundland and Labrador and the territories have their own days too.</p>
<h2>Long weekends in 2027</h2>{largos(CA, False)[0]}
<h2>Working days</h2><p>Counting the holidays above, 2027 has about <b>{hab(CA)} working days</b> (check your province):</p>{tabla_meses("en", CA)}
<p>Planning in the US instead? Use the <a href="/en/printable-2027-calendar/">2027 calendar with US holidays</a>. In the UK: <a href="/en/uk-2027-calendar-bank-holidays/">UK 2027 calendar</a>.</p>""",
             faq=[Q("When is Family Day 2027?", "Monday, February 15, 2027 in Alberta, BC, New Brunswick, Ontario and Saskatchewan (Louis Riel Day in Manitoba, Islander Day in PEI, Heritage Day in Nova Scotia)."),
                  Q("When is Canadian Thanksgiving 2027?", "Monday, October 11, 2027."),
                  Q("Is Truth and Reconciliation Day a stat holiday?", "It's a federal holiday (Thursday, September 30, 2027) and statutory in some provinces and territories; check yours.")],
             fuentes=[("Government of Canada: public holidays", "https://www.canada.ca/en/revenue-agency/services/tax/public-holidays.html")]),
        dict(slug="2027-calendar-with-week-numbers", lang="en", par="weeks_es", key="weeks_en", kw="2027 calendar with week numbers printable",
             title="2027 Calendar with Week Numbers (Free Printable PDF, ISO Weeks)",
             desc="Free printable 2027 calendar with ISO week numbers on every row: yearly page + 12 months, Monday start, and a table of all 52 weeks with their dates.",
             h1="2027 calendar with week numbers (printable)", lead="Every row shows its ISO 8601 week number, the standard used by Excel, Outlook and most businesses. Yearly page + 12 months, US Letter landscape, Monday start. Free PDF.",
             archivo=("2027-calendar-week-numbers.pdf", "PDF · 13 pages · Letter"), img=None, pasos=imp_en, prod="planner_en",
             chips=["52 ISO weeks", "Monday start", "Yearly + 12 months", "Free"],
             cuerpo=f"""<h2>How weeks are numbered in 2027</h2><p>Under ISO 8601, week 1 is the week with the year's first Thursday. January 1, 2027 is a Friday, so <b>week 1 starts Monday, January 4</b>; Jan 1–3 still belong to week 53 of 2026. 2027 has <b>52 weeks</b>; week 52 runs Dec 27, 2027 to Jan 2, 2028.</p>
<h2>All 52 weeks of 2027</h2>{t_semanas_en}
<h2>Week numbers in Excel and Google Sheets</h2><p>Use <code>=ISOWEEKNUM(A1)</code>. The older <code>=WEEKNUM(A1)</code> starts weeks on Sunday and counts Jan 1 as week 1, so it gives different numbers (US style). This calendar follows ISO.</p>
<p>Need holidays too? See the <a href="/en/printable-2027-calendar/">2027 calendar with US holidays</a>, the <a href="/en/uk-2027-calendar-bank-holidays/">UK version</a> or the <a href="/en/canada-2027-calendar-holidays/">Canada version</a>.</p>""",
             faq=[Q("How many weeks are in 2027?", "52 ISO weeks. Week 1 starts Monday, January 4, 2027 and week 52 ends Sunday, January 2, 2028."),
                  Q("What week number is it?", "Find the date in the table above, or use =ISOWEEKNUM(TODAY()) in a spreadsheet."),
                  Q("Why does my US calendar show different week numbers?", "US calendars often count from Sunday with Jan 1 always in week 1. ISO weeks start Monday and week 1 must contain the first Thursday.")]),
        dict(slug="2027-savings-challenge-printable", lang="en", par="save_es", key="save_en", kw="2027 savings challenge printable",
             title="2027 Savings Challenge Printable (Free 52-Week PDF with Dates)",
             desc="Free printable 2027 savings challenge: the 52-week money challenge with every Friday of 2027 dated, in $1, $5 and $10 versions, plus a reverse version. PDF, no sign-up.",
             h1="2027 savings challenge printable (52 weeks)", lead="Save a little more each week: $1 in week 1, $2 in week 2… $52 in week 52 for $1,378 by Christmas Eve. Every box has its 2027 Friday date; color it in when you deposit.",
             archivo=("2027-savings-challenge.pdf", "PDF · 4 pages · Letter"), img=None, pasos=["Download the PDF (no sign-up).", "Print the version you want: $1, $5, $10 or reverse.",
                                                                                            "Each Friday, move that week's amount to a separate savings account.", "Color in the box and watch the total grow."],
             prod="moneyreset", chips=["Dated Fridays", "$1 · $5 · $10", "Reverse version", "Free"],
             cuerpo=f"""<h2>How the 52-week challenge works</h2><p>Week <i>n</i> you save <i>n</i> times your base amount. With $1 you save $1 + $2 + … + $52 = <b>$1,378</b>. The PDF has three pages for different goals: <b>$1 base ($1,378)</b>, <b>$5 base ($6,890)</b> and <b>$10 base ($13,780)</b>, plus a reverse page.</p>
<p>All dates are 2027 <b>Fridays</b> (payday for many): from January 1 to December 24.</p>
<h2>Your running total by month ($1 base)</h2>{t_save}
<h2>Try the reverse challenge</h2><p>The classic version is easy in January and tough in December, right when holiday spending hits. The reverse page starts at $52 and ends at $1: same total, but the hard part comes when motivation is high.</p>
<h2>Tips to finish it</h2><ul><li>Open a separate high-yield savings account just for the challenge.</li><li>Automate a weekly transfer on Fridays.</li><li>Missed a week? Double up next week or skip it; don't quit.</li></ul>
<p>Pair it with the <a href="/en/2027-budget-template/">free 2027 budget template</a> and the <a href="/en/tools/savings-goal-calculator/">savings goal calculator</a>.</p>""",
             faq=[Q("How much do you save with the 52-week challenge?", "$1,378 with a $1 base, $6,890 with $5 and $13,780 with $10."),
                  Q("When does the 2027 challenge end?", "On Friday, December 24, 2027 (week 52), just in time for Christmas."),
                  Q("Can I start late?", "Yes. Start on any week and either catch up gradually or just save from that week on.")]),
        dict(slug="2027-habit-tracker", lang="en", par="habit_es", key="habit_en", kw="2027 habit tracker printable",
             title="2027 Habit Tracker Printable (Free PDF with Dated Months)",
             desc="Free printable 2027 habit tracker: one page per month with real 2027 dates and weekdays, 10 habits per month, a year-in-pixels page and a monthly review. US Letter, no sign-up.",
             h1="2027 habit tracker (free printable PDF)", lead="A habit tracker with the real 2027 dates: one page per month with weekday letters above each day, room for 10 habits and a quick monthly review, plus a year-in-pixels page.",
             archivo=("2027-habit-tracker.pdf", "PDF · 13 pages · Letter"), img=None, pasos=imp_en, prod="goals",
             chips=["12 dated months", "10 habits / month", "Year in pixels", "Free"],
             cuerpo="""<h2>What's in the PDF</h2><ul><li><b>Page 1 · Year in pixels:</b> 12 columns × 31 days. Color each day by mood, energy or one key habit.</li>
<li><b>Pages 2–13:</b> one month per page with days 1–28/30/31 and their weekday letter, 10 habit rows, a total column and a “what worked / what to change” box.</li></ul>
<h2>How to pick habits that stick</h2><ol><li><b>Few and small:</b> start with 3–5. “Walk 10 minutes” beats “gym for 2 hours”.</li><li><b>Stack them:</b> “after my coffee, I read 5 pages”.</li><li><b>Never miss twice:</b> one miss is normal; two is the start of quitting.</li><li><b>Review monthly:</b> anything under 50% gets smaller or replaced.</li></ol>
<h2>10 habit ideas for 2027</h2><p>Drink 8 glasses of water · 8,000 steps · read 10 pages · lights out by 11 pm · log spending · 10-minute tidy · no phone first hour · stretch 5 minutes · cook at home · write 3 good things.</p>
<p>Prefer filling it on screen? Use the <a href="/en/tools/printable-habit-tracker/">interactive habit tracker</a>. For the goals behind your habits, get the <a href="/en/2027-planner-pdf-free/">free 2027 planner</a>.</p>""",
             faq=[Q("Are the months dated?", "Yes, every month uses the real 2027 days with their weekday letter."),
                  Q("How many habits can I track?", "10 per month. Print a month twice if you need more."),
                  Q("Is there a spreadsheet version?", "The paid <a href=\"/en/goal-tracker-2027/\">2027 Goal &amp; Habit Tracker</a> is a spreadsheet with streaks, charts and goal progress.")]),
    ]


def _semanas_por_mes():
    """Rango de semanas del reto (viernes de 2027) que cae en cada mes."""
    vie = [D(2027, 1, 1) + dt.timedelta(weeks=i) for i in range(52)]
    out = []
    for m in range(1, 13):
        ws = [i + 1 for i, d in enumerate(vie) if d.month == m]
        out.append((ws[0], ws[-1]))
    return out
