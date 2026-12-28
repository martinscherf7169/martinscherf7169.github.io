"""T95: feriados 2027 por país (fuente única para página y PDF). Verificados el 27/12/2026 contra la fuente de cada país."""
import datetime as dt

D = dt.date

GT = {D(2027, 1, 1): "Año Nuevo", D(2027, 3, 25): "Jueves Santo", D(2027, 3, 26): "Viernes Santo", D(2027, 3, 27): "Sábado Santo",
      D(2027, 5, 1): "Día del Trabajo", D(2027, 6, 28): "Día del Ejército (trasladado al lunes)", D(2027, 9, 15): "Día de la Independencia",
      D(2027, 10, 20): "Día de la Revolución", D(2027, 11, 1): "Día de Todos los Santos", D(2027, 12, 24): "Nochebuena (medio día)",
      D(2027, 12, 25): "Navidad", D(2027, 12, 31): "Fin de Año (medio día)"}
CR = {D(2027, 1, 1): "Año Nuevo", D(2027, 3, 25): "Jueves Santo", D(2027, 3, 26): "Viernes Santo", D(2027, 4, 11): "Día de Juan Santamaría",
      D(2027, 5, 1): "Día del Trabajo", D(2027, 7, 25): "Anexión del Partido de Nicoya", D(2027, 8, 2): "Virgen de los Ángeles (no obligatorio)",
      D(2027, 8, 15): "Día de la Madre", D(2027, 8, 31): "Día de la Persona Negra (no obligatorio)", D(2027, 9, 15): "Día de la Independencia",
      D(2027, 12, 1): "Abolición del Ejército (no obligatorio)", D(2027, 12, 25): "Navidad"}
DO = {D(2027, 1, 1): "Año Nuevo", D(2027, 1, 4): "Día de los Santos Reyes (trasladado)", D(2027, 1, 21): "Nuestra Señora de la Altagracia",
      D(2027, 1, 25): "Día de Duarte (trasladado)", D(2027, 2, 27): "Día de la Independencia", D(2027, 3, 26): "Viernes Santo",
      D(2027, 5, 1): "Día del Trabajo", D(2027, 5, 27): "Corpus Christi", D(2027, 8, 16): "Día de la Restauración",
      D(2027, 9, 24): "Nuestra Señora de las Mercedes", D(2027, 11, 6): "Día de la Constitución", D(2027, 12, 25): "Navidad"}
PA = {D(2027, 1, 1): "Año Nuevo", D(2027, 1, 9): "Día de los Mártires", D(2027, 2, 9): "Martes de Carnaval", D(2027, 3, 26): "Viernes Santo",
      D(2027, 5, 1): "Día del Trabajador", D(2027, 11, 3): "Separación de Panamá de Colombia", D(2027, 11, 5): "Consolidación de la Separación (solo Colón)",
      D(2027, 11, 10): "Primer Grito de Independencia (La Villa de Los Santos)", D(2027, 11, 28): "Independencia de España (domingo)",
      D(2027, 11, 29): "Independencia de España (trasladado al lunes)", D(2027, 12, 8): "Día de las Madres", D(2027, 12, 20): "Día de Duelo Nacional",
      D(2027, 12, 25): "Navidad"}

BO = {D(2027, 1, 1): "Año Nuevo", D(2027, 1, 22): "Día del Estado Plurinacional", D(2027, 2, 8): "Carnaval", D(2027, 2, 9): "Carnaval",
      D(2027, 3, 26): "Viernes Santo", D(2027, 5, 1): "Día del Trabajo", D(2027, 5, 27): "Corpus Christi", D(2027, 6, 21): "Año Nuevo Andino Amazónico",
      D(2027, 8, 6): "Día de la Independencia", D(2027, 11, 2): "Día de Todos los Difuntos", D(2027, 12, 25): "Navidad"}
SV = {D(2027, 1, 1): "Año Nuevo", D(2027, 3, 25): "Jueves Santo", D(2027, 3, 26): "Viernes Santo", D(2027, 3, 27): "Sábado Santo",
      D(2027, 5, 1): "Día del Trabajo", D(2027, 5, 10): "Día de la Madre", D(2027, 6, 17): "Día del Padre",
      D(2027, 8, 6): "Fiestas del Divino Salvador del Mundo", D(2027, 9, 15): "Día de la Independencia", D(2027, 11, 2): "Día de los Difuntos",
      D(2027, 12, 25): "Navidad"}
EC = {D(2027, 1, 1): "Año Nuevo", D(2027, 2, 8): "Carnaval", D(2027, 2, 9): "Carnaval", D(2027, 3, 26): "Viernes Santo",
      D(2027, 4, 30): "Día del Trabajo (trasladado)", D(2027, 5, 24): "Batalla de Pichincha", D(2027, 8, 9): "Primer Grito de Independencia (trasladado)",
      D(2027, 10, 8): "Independencia de Guayaquil (trasladado)", D(2027, 11, 1): "Difuntos e Independencia de Cuenca (descanso)",
      D(2027, 11, 2): "Difuntos e Independencia de Cuenca (descanso)", D(2027, 12, 25): "Navidad"}

AU = {D(2027, 1, 1): "New Year's Day", D(2027, 1, 26): "Australia Day", D(2027, 3, 26): "Good Friday", D(2027, 3, 29): "Easter Monday",
      D(2027, 4, 25): "Anzac Day (Sunday)", D(2027, 4, 26): "Anzac Day additional day (NSW and some states)",
      D(2027, 6, 14): "King's Birthday (most states; not WA or QLD)", D(2027, 10, 4): "Labour Day (NSW, ACT, SA)",
      D(2027, 12, 25): "Christmas Day", D(2027, 12, 26): "Boxing Day", D(2027, 12, 27): "Christmas Day additional day",
      D(2027, 12, 28): "Boxing Day additional day"}
IE = {D(2027, 1, 1): "New Year's Day", D(2027, 2, 1): "St Brigid's Day", D(2027, 3, 17): "St Patrick's Day", D(2027, 3, 29): "Easter Monday",
      D(2027, 5, 3): "May Bank Holiday", D(2027, 6, 7): "June Bank Holiday", D(2027, 8, 2): "August Bank Holiday",
      D(2027, 10, 25): "October Bank Holiday", D(2027, 12, 25): "Christmas Day", D(2027, 12, 26): "St Stephen's Day"}
NZ = {D(2027, 1, 1): "New Year's Day", D(2027, 1, 4): "Day after New Year's Day (observed)", D(2027, 2, 8): "Waitangi Day (observed)",
      D(2027, 3, 26): "Good Friday", D(2027, 3, 29): "Easter Monday", D(2027, 4, 26): "ANZAC Day (observed)", D(2027, 6, 7): "King's Birthday",
      D(2027, 6, 25): "Matariki", D(2027, 10, 25): "Labour Day", D(2027, 12, 27): "Christmas Day (observed)", D(2027, 12, 28): "Boxing Day (observed)"}
ZA = {D(2027, 1, 1): "New Year's Day", D(2027, 3, 21): "Human Rights Day (Sunday)", D(2027, 3, 22): "Human Rights Day (observed)",
      D(2027, 3, 26): "Good Friday", D(2027, 3, 29): "Family Day", D(2027, 4, 27): "Freedom Day", D(2027, 5, 1): "Workers' Day",
      D(2027, 6, 16): "Youth Day", D(2027, 8, 9): "National Women's Day", D(2027, 9, 24): "Heritage Day", D(2027, 12, 16): "Day of Reconciliation",
      D(2027, 12, 25): "Christmas Day", D(2027, 12, 26): "Day of Goodwill (Sunday)", D(2027, 12, 27): "Day of Goodwill (observed)"}
IN = {D(2027, 1, 26): "Republic Day", D(2027, 3, 10): "Id-ul-Fitr", D(2027, 3, 26): "Good Friday", D(2027, 4, 19): "Mahavir Jayanti",
      D(2027, 5, 17): "Id-ul-Zuha (Bakrid)", D(2027, 5, 20): "Buddha Purnima", D(2027, 6, 16): "Muharram",
      D(2027, 8, 15): "Independence Day + Milad-un-Nabi", D(2027, 10, 2): "Mahatma Gandhi's Birthday", D(2027, 10, 9): "Dussehra",
      D(2027, 10, 29): "Diwali (Deepavali)", D(2027, 11, 14): "Guru Nanak's Birthday", D(2027, 12, 25): "Christmas Day"}


def es(slug, key, kw, nombre, fer, archivo, tam, fuente, intro, faq):
    return dict(lang="es", slug=slug, key=key, kw=kw, nombre=nombre, fer=fer, archivo=archivo, tam_txt=tam, fuente=fuente, intro=intro, faq=faq)


def en(slug, key, kw, nombre, fer, archivo, tam, fuente, intro, faq):
    return dict(lang="en", slug=slug, key=key, kw=kw, nombre=nombre, fer=fer, archivo=archivo, tam_txt=tam, fuente=fuente, intro=intro, faq=faq)


PAISES = [
    # __LATAM1__
    es("calendario-2027-bolivia-feriados", "cal_bo", "calendario 2027 bolivia con feriados", "Bolivia", BO,
       "calendario-2027-bolivia-feriados.pdf", "Carta", ("Decreto Supremo 5483 (modifica el art. 3 del DS 2750), Lexivox", "https://www.lexivox.org/norms/BO-DS-N5483.html"),
       "Feriados nacionales del Decreto Supremo 2750. Por el DS 5483, un feriado que cae domingo pasa al lunes siguiente; en 2027 ninguno cae domingo, así que no hay traslados. Cada departamento suma su feriado (por ejemplo, La Paz el 16 de julio y Santa Cruz el 24 de septiembre). Si el Gobierno decreta un traslado o un feriado extra, actualizamos el PDF.",
       [("¿Cuáles son los fines de semana largos de 2027 en Bolivia?", "Carnaval (6 al 9 de febrero), Semana Santa (26 al 28 de marzo), Año Nuevo Andino (19 al 21 de junio) e Independencia (6 al 8 de agosto)."),
        ("¿Se paga doble si trabajo un feriado?", "Sí: el trabajo en feriado se paga con recargo del 100 % o se compensa con descanso.")]),
    es("calendario-2027-guatemala-feriados", "cal_gt", "calendario 2027 guatemala con feriados", "Guatemala", GT,
       "calendario-2027-guatemala-feriados.pdf", "Carta", ("Código de Trabajo de Guatemala, art. 127 (Congreso de la República)", "https://www.congreso.gob.gt/"),
       "Asuetos con goce de salario del artículo 127 del Código de Trabajo. Desde el Decreto 19-2018, el Día del Ejército (30 de junio) se traslada al lunes de esa semana; el 1 de mayo y el 20 de octubre nunca se trasladan. El 24 y el 31 de diciembre son medio día de asueto. Además, cada municipio tiene un día de feria patronal que no figura aquí.",
       [("¿El 1 de mayo 2027 se pasa al lunes?", "No. Cae sábado y, por fallo de la Corte de Constitucionalidad, el Día del Trabajo no se traslada."),
        ("¿Cuándo es el fin de semana largo de Semana Santa 2027?", "Del jueves 25 al domingo 28 de marzo: jueves, viernes y sábado santo son asueto.")]),
    es("calendario-2027-costa-rica-feriados", "cal_cr", "calendario 2027 costa rica con feriados", "Costa Rica", CR,
       "calendario-2027-costa-rica-feriados.pdf", "Carta", ("MTSS: Aplicación de feriados del año 2027", "https://www.mtss.go.cr/temas-laborales/feriados/feriados_calendario_2027.pdf"),
       "Los 12 feriados del artículo 148 del Código de Trabajo según el criterio oficial del Ministerio de Trabajo para 2027: 9 son de pago obligatorio y 3 no (2 de agosto, 31 de agosto y 1 de diciembre). En 2027 ningún feriado se traslada al lunes: el traslado de la Ley 9875 rigió solo de 2020 a 2024, así que el 11 de abril, el 25 de julio y el 15 de agosto se celebran en domingo.",
       [("¿Qué feriados se trasladan en Costa Rica en 2027?", "Ninguno. Según el MTSS, en 2027 todos se disfrutan en su fecha, aunque caigan en fin de semana."),
        ("¿Me pueden obligar a trabajar un feriado?", "No. Puedes acordarlo con tu empleador, y si trabajas un feriado de pago obligatorio se paga doble.")]),
    es("calendario-2027-republica-dominicana-feriados", "cal_do", "calendario 2027 república dominicana con días feriados", "República Dominicana", DO,
       "calendario-2027-republica-dominicana-feriados.pdf", "Carta", ("Ministerio de Trabajo: calendario de días feriados 2027 (Ley 139-97)", "https://mt.gob.do/"),
       "Días feriados según el calendario oficial del Ministerio de Trabajo para 2027. Por la Ley 139-97, algunos feriados que caen entre martes y viernes se mueven al lunes: en 2027 se trasladan Santos Reyes (al lunes 4 de enero) y Duarte (al lunes 25 de enero). Los que caen en sábado (27 de febrero, 1 de mayo, 6 de noviembre y 25 de diciembre) no se mueven.",
       [("¿Qué feriados se mueven en 2027?", "Santos Reyes pasa del miércoles 6 al lunes 4 de enero y el Día de Duarte del martes 26 al lunes 25 de enero."),
        ("¿Corpus Christi es feriado en 2027?", "Sí: el jueves 27 de mayo de 2027. Viernes Santo es el 26 de marzo.")]),
    es("calendario-2027-panama-feriados", "cal_pa", "calendario 2027 panamá con días feriados", "Panamá", PA,
       "calendario-2027-panama-feriados.pdf", "Carta", ("Código de Trabajo de Panamá, arts. 46 y 47 (MITRADEL)", "https://www.mitradel.gob.pa/"),
       "Días de descanso obligatorio del artículo 46 del Código de Trabajo, más el 20 de diciembre (Día de Duelo Nacional, Ley 291 de 2022). Si un feriado cae domingo, se descansa el lunes (art. 47): en 2027 el 28 de noviembre pasa al lunes 29. Los que caen sábado (9 de enero, 1 de mayo y 25 de diciembre) no se mueven. El 5 de noviembre es feriado solo en la provincia de Colón.",
       [("¿El lunes de Carnaval 2027 es feriado?", "No por ley: solo el martes 9 de febrero es de descanso obligatorio. El lunes 8 depende de que el Gobierno lo decrete."),
        ("¿Cuándo son las fiestas patrias de noviembre 2027?", "3, 5 (Colón), 10 y 28 de noviembre; como el 28 cae domingo, se descansa el lunes 29.")]),
    es("calendario-2027-el-salvador-asuetos", "cal_sv", "calendario 2027 el salvador con asuetos", "El Salvador", SV,
       "calendario-2027-el-salvador-asuetos.pdf", "Carta", ("Código de Trabajo de El Salvador, art. 190 (Asamblea Legislativa)", "https://www.asamblea.gob.sv/"),
       "Asuetos remunerados del artículo 190 del Código de Trabajo: incluye Jueves, Viernes y Sábado Santo, el Día de la Madre (10 de mayo) y el Día del Padre (17 de junio). El 6 de agosto es asueto nacional; el 3 y el 5 de agosto lo son solo en San Salvador. Los asuetos que caen en fin de semana no se trasladan.",
       [("¿Cuántos días de Semana Santa son asueto en 2027?", "Tres: jueves 25, viernes 26 y sábado 27 de marzo, que con el domingo forman un fin de semana de 4 días."),
        ("¿Las fiestas agostinas son asueto en todo el país?", "Solo el 6 de agosto (viernes en 2027). El 3 y el 5 de agosto son asueto únicamente en el municipio de San Salvador.")]),
    es("calendario-2027-ecuador-feriados", "cal_ec", "calendario 2027 ecuador con feriados", "Ecuador", EC,
       "calendario-2027-ecuador-feriados.pdf", "Carta", ("Primicias: feriados de Ecuador 2027 según el calendario oficial 2026-2030 del Viceministerio de Turismo", "https://www.primicias.ec/sociedad/feriados-ecuador2027-calendario-turismo-carnaval-semana-santa-136547/"),
       "Días de descanso obligatorio según el calendario de feriados 2026-2030 publicado por el Gobierno en septiembre de 2025, que aplica las reglas de traslado de la LOSEP y el Código del Trabajo (martes al lunes anterior, sábado al viernes anterior, domingo al lunes siguiente; el 1 de enero, el 25 de diciembre y el martes de Carnaval no se mueven). Difuntos e Independencia de Cuenca se descansan juntos el lunes 1 y el martes 2 de noviembre.",
       [("¿Cuántos feriados largos hay en Ecuador en 2027?", "Seis: Carnaval (6 al 9 de febrero), Semana Santa (26 al 28 de marzo), 30 de abril al 2 de mayo, 7 al 9 de agosto, 8 al 10 de octubre y 30 de octubre al 2 de noviembre."),
        ("¿Navidad 2027 se traslada?", "No. El 25 de diciembre cae sábado y, por ley, no se mueve.")]),
    # __EN__
    en("australia-2027-calendar-public-holidays", "cal_au", "australia 2027 calendar with public holidays printable", "Australia", AU,
       "australia-2027-calendar-public-holidays.pdf", "A4", ("NSW Government: public holidays", "https://www.nsw.gov.au/about-nsw/public-holidays"),
       "National public holidays plus the NSW dates (the state's official list), with notes where other states differ. Each state and territory sets its own Labour Day, King's Birthday and show days: Victoria, Western Australia and Queensland have different dates, so check your state's official page and mark them by hand.",
       [("Is there a long weekend for Anzac Day 2027?", "Anzac Day falls on Sunday, April 25, 2027. NSW and some other states add Monday, April 26 as a public holiday."),
        ("What happens with Christmas 2027?", "Christmas Day falls on Saturday and Boxing Day on Sunday, so Monday 27 and Tuesday 28 December are additional public holidays.")]),
    en("ireland-2027-calendar-bank-holidays", "cal_ie", "ireland 2027 calendar with bank holidays printable", "Ireland", IE,
       "ireland-2027-calendar-bank-holidays.pdf", "A4", ("Workplace Relations Commission: public holidays", "https://www.workplacerelations.ie/en/what_you_should_know/public-holidays/"),
       "Ireland's 10 public holidays for 2027, including St Brigid's Day (the first Monday in February, or February 1 when that day is a Friday; in 2027 it is Monday, February 1). Good Friday is not a public holiday, although many businesses close.",
       [("Is Good Friday a bank holiday in Ireland?", "No. Good Friday (March 26, 2027) is not a public holiday, though some employers give the day off."),
        ("Christmas 2027 falls on a weekend. Do I get extra days?", "There is no automatic next-weekday holiday. Your employer gives a paid day off within a month, an extra day of annual leave or an extra day's pay.")]),
    en("new-zealand-2027-calendar-public-holidays", "cal_nz", "nz 2027 calendar with public holidays printable", "New Zealand", NZ,
       "new-zealand-2027-calendar-public-holidays.pdf", "A4", ("Employment New Zealand: public holidays and anniversary dates", "https://www.employment.govt.nz/leave-and-holidays/public-holidays/public-holidays-and-anniversary-dates"),
       "New Zealand's national public holidays for 2027, with the Mondayised dates for the five holidays that fall on a weekend. Regional anniversary days are extra (for example Wellington on Monday, January 25 and Auckland on Monday, February 1) and are not marked.",
       [("When is Matariki 2027?", "Friday, June 25, 2027, a long weekend."),
        ("Which holidays are Mondayised in 2027?", "2 January (to Mon 4 Jan), Waitangi Day (to Mon 8 Feb), ANZAC Day (to Mon 26 Apr), Christmas (to Mon 27 Dec) and Boxing Day (to Tue 28 Dec).")]),
    en("south-africa-2027-calendar-public-holidays", "cal_za", "south africa 2027 calendar with public holidays printable", "South Africa", ZA,
       "south-africa-2027-calendar-public-holidays.pdf", "A4", ("South African Government: public holidays", "https://www.gov.za/about-sa/public-holidays"),
       "South Africa's 12 public holidays under the Public Holidays Act, plus the observed Mondays: when a holiday falls on a Sunday, the next Monday is a public holiday. In 2027 that happens twice (Human Rights Day and the Day of Goodwill). Holidays on a Saturday (Workers' Day and Christmas) are not moved.",
       [("Is Monday, March 22, 2027 a public holiday?", "Yes. Human Rights Day falls on Sunday, March 21, so Monday, March 22 is the public holiday."),
        ("When is the Easter long weekend 2027?", "Friday, March 26 (Good Friday) to Monday, March 29 (Family Day): four days.")]),
    en("india-2027-calendar-holidays", "cal_in", "india 2027 calendar with holidays printable", "India", IN,
       "india-2027-calendar-holidays.pdf", "A4", ("DoPT: list of holidays for 2027, O.M. F.No. 12/2/2023-JCA (16 July 2026)", "https://dopt.gov.in/"),
       "The 14 compulsory holidays for central government offices in 2027, from the DoPT office memorandum (Independence Day and Milad-un-Nabi fall on the same day, August 15). Offices in Delhi/New Delhi also close on Holi (March 23), Ram Navami (April 15) and Janmashtami (August 25), and states add their own holidays. Islamic festival dates may move a day with the moon sighting.",
       [("How many gazetted holidays are there in 2027?", "14 compulsory holidays for central government offices across India; 17 in Delhi/New Delhi. Employees can also pick 2 restricted holidays."),
        ("When is Diwali 2027?", "Friday, October 29, 2027 on the central government list.")]),
]
