"""T60: genera las descargas GRATIS (PDF con Chrome headless, XLSX con zipfile) en /descargas/.
Uso: python3 _gen/t60_archivos.py   (no lo llama build.py: los archivos se versionan ya generados)."""
import calendar
import datetime as dt
import html
import os
import subprocess
import tempfile
import zipfile

RAIZ = os.path.normpath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(RAIZ, "descargas")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
Y = 2027
E = html.escape

MES = {"es": ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"],
       "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]}
DIAS = {"es": ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"], "en": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]}
DIAS_US = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
AR = {"2027-01-01": "Año Nuevo", "2027-02-08": "Carnaval", "2027-02-09": "Carnaval",
      "2027-03-24": "Día de la Memoria por la Verdad y la Justicia", "2027-03-25": "Jueves Santo (no laborable)",
      "2027-03-26": "Viernes Santo", "2027-04-02": "Día del Veterano y de los Caídos en Malvinas",
      "2027-05-01": "Día del Trabajador", "2027-05-25": "Revolución de Mayo",
      "2027-06-20": "Paso a la Inmortalidad de Belgrano", "2027-06-21": "Paso a la Inmortalidad de Güemes (trasladado)",
      "2027-07-09": "Día de la Independencia", "2027-08-16": "Paso a la Inmortalidad de San Martín (trasladado)",
      "2027-10-11": "Día del Respeto a la Diversidad Cultural (trasladado)", "2027-11-20": "Día de la Soberanía Nacional (traslado a confirmar)",
      "2027-12-08": "Inmaculada Concepción de María", "2027-12-25": "Navidad"}
US = {"2027-01-01": "New Year's Day", "2027-01-18": "Martin Luther King Jr. Day", "2027-02-15": "Presidents' Day",
      "2027-05-31": "Memorial Day", "2027-06-18": "Juneteenth (observed)", "2027-07-05": "Independence Day (observed)",
      "2027-09-06": "Labor Day", "2027-10-11": "Columbus Day", "2027-11-11": "Veterans Day", "2027-11-25": "Thanksgiving Day",
      "2027-12-24": "Christmas Day (observed)", "2027-12-31": "New Year's Day 2028 (observed)"}

CSS = """@page{size:%s;margin:10mm}*{box-sizing:border-box}body{font-family:-apple-system,Helvetica,Arial,sans-serif;color:#18203a;margin:0}
.pg{page-break-after:always;height:%s;display:flex;flex-direction:column}.pg:last-child{page-break-after:auto}
h1{font-size:26pt;margin:0 0 4mm}h2{font-size:20pt;margin:0 0 3mm;color:#18203a}.k{color:#0f8a7a}
table.m{width:100%%;border-collapse:collapse;table-layout:fixed;flex:1}table.m th{font-size:10pt;padding:2mm;background:#18203a;color:#fff}
table.m td{border:0.3mm solid #b9c2d0;vertical-align:top;padding:1.5mm;font-size:11pt}td.o{color:#c0c6d0}td.h{background:#e6f5f2}td.we{background:#f6f7f9}
td small{display:block;font-size:7pt;color:#0f8a7a;line-height:1.15}
.yr{display:grid;grid-template-columns:repeat(4,1fr);gap:4mm;flex:1}.mini h3{font-size:10pt;margin:0 0 1mm;color:#0f8a7a}
.mini table{width:100%%;border-collapse:collapse;font-size:7.5pt;text-align:center}.mini th{color:#667}.mini td{padding:.6mm}.mini td.h{background:#bfe8e0;font-weight:700}
.foot{font-size:7.5pt;color:#889;margin-top:2mm;display:flex;justify-content:space-between}
.lines div{border-bottom:0.3mm solid #c9d0db;height:8mm}.box{border:0.3mm solid #b9c2d0;border-radius:2mm;padding:3mm;margin-bottom:3mm}
.wk{display:grid;grid-template-columns:1fr 1fr;gap:3mm;flex:1}.wk .box{display:flex;flex-direction:column;margin:0}.wk .box b{font-size:10pt}
.wk .box .lines{flex:1}.list{font-size:9pt;columns:2;margin:2mm 0 0;padding-left:5mm}
td.wn{color:#0f8a7a;font-size:8pt;font-weight:700;text-align:center;background:#f2f9f8}
.svg{display:grid;grid-template-columns:repeat(13,1fr);gap:1.5mm;flex:1}.sv{border:0.3mm solid #b9c2d0;border-radius:1.5mm;padding:1mm;text-align:center;display:flex;flex-direction:column;justify-content:center}
.sv small{font-size:6.5pt;color:#667}.sv b{font-size:11pt}.hm th{font-size:6.5pt;line-height:1.1}.hm th.we,.hm td.we{background:#f2f4f7}table.hab.px td{height:4.5mm}table.hab.px td:first-child{width:8mm;text-align:center}table.hab.hm td:first-child{width:40mm}
.hab{width:100%%;border-collapse:collapse;font-size:7pt}.hab td,.hab th{border:0.3mm solid #c9d0db;height:7mm;text-align:center}.hab td:first-child{width:45mm;text-align:left}
"""


def iso(d):
    return d.isoformat()


def mes_tabla(m, lang, fer, domingo=False, wk=False):
    cal = calendar.Calendar(6 if domingo else 0)
    cab = ("<th style=\"width:9mm\">" + ("Sem" if lang == "es" else "Wk") + "</th>" if wk else "") + "".join(f"<th>{d}</th>" for d in (DIAS_US if domingo else DIAS[lang]))
    filas = ""
    for sem in cal.monthdatescalendar(Y, m):
        filas += "<tr>" + (f'<td class="wn">{sem[0].isocalendar()[1]}</td>' if wk else "")
        for d in sem:
            cls, nota = [], ""
            if d.month != m:
                cls.append("o")
            elif iso(d) in fer:
                cls.append("h")
                nota = f"<small>{E(fer[iso(d)])}</small>"
            elif d.weekday() >= 5:
                cls.append("we")
            filas += f'<td class="{" ".join(cls)}">{d.day}{nota}</td>'
        filas += "</tr>"
    return f'<table class="m"><thead><tr>{cab}</tr></thead><tbody>{filas}</tbody></table>'


def mini(m, lang, fer, domingo=False, wk=False):
    cal = calendar.Calendar(6 if domingo else 0)
    cab = ("<th>#</th>" if wk else "") + "".join(f"<th>{d[0]}</th>" for d in (DIAS_US if domingo else DIAS[lang]))
    b = ""
    for sem in cal.monthdatescalendar(Y, m):
        b += "<tr>" + (f'<td class="wn">{sem[0].isocalendar()[1]}</td>' if wk else "") + "".join(f'<td class="{"h" if iso(d) in fer and d.month == m else ""}">{d.day if d.month == m else ""}</td>' for d in sem) + "</tr>"
    return f'<div class="mini"><h3>{MES[lang][m-1]}</h3><table><tr>{cab}</tr>{b}</table></div>'


def pie(lang):
    return f'<div class="foot"><span>{"Gratis para uso personal" if lang == "es" else "Free for personal use"}</span><span>tukit.com.ar</span></div>'


def anual(lang, fer, titulo, domingo=False, wk=False):
    lista = "".join(f"<li>{dt.date.fromisoformat(k).day} {MES[lang][int(k[5:7])-1][:3]}: {E(v)}</li>" for k, v in sorted(fer.items()))
    extra = f'<ul class="list">{lista}</ul>' if fer else ""
    return f'<div class="pg"><h1>{titulo}</h1><div class="yr">{"".join(mini(m, lang, fer, domingo, wk) for m in range(1, 13))}</div>{extra}{pie(lang)}</div>'


def mensuales(lang, fer, domingo=False, notas=True, wk=False):
    out = ""
    for m in range(1, 13):
        n = ""
        if notas:
            n = f'<div class="box" style="margin-top:3mm"><b>{"Notas y objetivos del mes" if lang == "es" else "Notes & goals"}</b><div class="lines"><div></div><div></div></div></div>'
        out += f'<div class="pg"><h2>{MES[lang][m-1]} <span class="k">{Y}</span></h2>{mes_tabla(m, lang, fer, domingo, wk)}{n}{pie(lang)}</div>'
    return out


def lineas(n):
    return '<div class="lines">' + "<div></div>" * n + "</div>"


def semanas(lang, fer):
    out, lunes = "", dt.date(2026, 12, 28)
    for i in range(53):
        d0 = lunes + dt.timedelta(weeks=i)
        cajas = ""
        for j in range(7):
            d = d0 + dt.timedelta(days=j)
            f = f' · <span class="k">{E(fer[iso(d)])}</span>' if iso(d) in fer else ""
            cajas += f'<div class="box"><b>{DIAS[lang][j]} {d.day} {MES[lang][d.month-1][:3]}{f}</b>{lineas(3)}</div>'
        cajas += f'<div class="box"><b>{"Prioridades de la semana" if lang == "es" else "Top priorities"}</b>{lineas(3)}</div>'
        d6 = d0 + dt.timedelta(days=6)
        rango = f"{d0.day} {MES[lang][d0.month-1][:3]} – {d6.day} {MES[lang][d6.month-1][:3]} {d6.year}"
        out += f'<div class="pg"><h2>{"Semana" if lang == "es" else "Week"} {i+1} <span class="k" style="font-size:12pt">{rango}</span></h2><div class="wk">{cajas}</div>{pie(lang)}</div>'
    return out


def semana_generica(lang):
    cajas = "".join(f'<div class="box"><b>{d} ____</b>{lineas(3)}</div>' for d in DIAS[lang])
    cajas += f'<div class="box"><b>{"Prioridades de la semana" if lang == "es" else "Top priorities"}</b>{lineas(3)}</div>'
    t = "Semana del ___ al ___" if lang == "es" else "Week of ________"
    return f'<div class="pg"><h2>{t}</h2><div class="wk">{cajas}</div>{pie(lang)}</div>'


def metas(lang):
    es = lang == "es"
    secs = (["Mi palabra del año", "3 metas grandes para 2027", "Por qué me importan", "Primer paso de cada meta (esta semana)", "Qué voy a dejar de hacer"] if es
            else ["My word for the year", "3 big goals for 2027", "Why they matter", "First step for each goal (this week)", "What I'll stop doing"])
    cuerpo = "".join(f'<div class="box"><b>{s}</b>{lineas(2 if i in (0, 4) else 3)}</div>' for i, s in enumerate(secs))
    return f'<div class="pg"><h2>{"Metas" if es else "Goals"} <span class="k">{Y}</span></h2>{cuerpo}{pie(lang)}</div>'


def habitos(lang):
    es = lang == "es"
    cab = "<th></th>" + "".join(f"<th>{i}</th>" for i in range(1, 32))
    filas = "".join("<tr><td></td>" + "<td></td>" * 31 + "</tr>" for _ in range(12))
    t = "Registro de hábitos · Mes: ________" if es else "Habit tracker · Month: ________"
    return f'<div class="pg"><h2>{t}</h2><table class="hab"><tr>{cab}</tr>{filas}</table><p style="font-size:9pt">{"Escribe un hábito por fila y marca cada día que lo cumplas. Imprime una hoja por mes." if es else "One habit per row; tick each day you do it. Print one sheet per month."}</p>{pie(lang)}</div>'


def portada(lang, titulo, sub):
    return f'<div class="pg" style="justify-content:center;text-align:center"><h1 style="font-size:54pt">{titulo}</h1><p style="font-size:14pt;color:#556">{sub}</p><p style="margin-top:20mm;font-size:11pt">tukit.com.ar</p></div>'


def pdf(nombre, cuerpo, tam="A4 landscape", alto="190mm", titulo=""):
    hdoc = f'<!doctype html><html><head><meta charset="utf-8"><title>{E(titulo or nombre)}</title><style>{CSS % (tam, alto)}</style></head><body>{cuerpo}</body></html>'
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(hdoc)
    dest = os.path.join(OUT, nombre)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={dest}", "file://" + f.name],
                   check=True, capture_output=True, timeout=180)
    os.unlink(f.name)
    print("pdf", nombre, os.path.getsize(dest) // 1024, "KB")


# ------------------------------------------------------------------ XLSX mínimo (sin dependencias)
def col(n):
    s = ""
    n += 1
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def xlsx(nombre, hojas):
    """hojas: [(titulo, filas, anchos)]; celda: str | número | '=fórmula' | ('b', valor) negrita | ('m', valor) moneda | ('mb', v)."""
    def celda(ref, v):
        st = 0
        if isinstance(v, tuple):
            st = {"b": 1, "m": 2, "mb": 3, "h": 4, "d": 5}[v[0]]
            v = v[1]
        if v is None or v == "":
            return f'<c r="{ref}" s="{st}"/>' if st else ""
        if isinstance(v, (int, float)):
            return f'<c r="{ref}" s="{st}"><v>{v}</v></c>'
        if v.startswith("="):
            return f'<c r="{ref}" s="{st}"><f>{E(v[1:])}</f></c>'
        return f'<c r="{ref}" s="{st}" t="inlineStr"><is><t xml:space="preserve">{E(v)}</t></is></c>'
    dest = os.path.join(OUT, nombre)
    z = zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED)
    z.writestr("[Content_Types].xml", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'
               + "".join(f'<Override PartName="/xl/worksheets/sheet{i+1}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>' for i in range(len(hojas))) + "</Types>")
    z.writestr("_rels/.rels", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>')
    z.writestr("xl/workbook.xml", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets>'
               + "".join(f'<sheet name="{E(t)}" sheetId="{i+1}" r:id="rId{i+1}"/>' for i, (t, _, _) in enumerate(hojas)) + '</sheets><calcPr fullCalcOnLoad="1"/></workbook>')
    z.writestr("xl/_rels/workbook.xml.rels", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
               + "".join(f'<Relationship Id="rId{i+1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet{i+1}.xml"/>' for i in range(len(hojas)))
               + f'<Relationship Id="rId{len(hojas)+1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>')
    z.writestr("xl/styles.xml", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><numFmts count="1"><numFmt numFmtId="164" formatCode="#,##0.00"/></numFmts>'
               '<fonts count="3"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font></fonts>'
               '<fills count="3"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill><fill><patternFill patternType="solid"><fgColor rgb="FF18203A"/></patternFill></fill></fills>'
               '<borders count="1"><border/></borders><cellStyleXfs count="1"><xf/></cellStyleXfs><cellXfs count="6"><xf/><xf fontId="1" applyFont="1"/><xf numFmtId="164" applyNumberFormat="1"/><xf numFmtId="164" fontId="1" applyNumberFormat="1" applyFont="1"/><xf fontId="2" fillId="2" applyFont="1" applyFill="1"/><xf numFmtId="14" applyNumberFormat="1"/></cellXfs></styleSheet>')
    for i, (_, filas, anchos) in enumerate(hojas):
        cols = "<cols>" + "".join(f'<col min="{j+1}" max="{j+1}" width="{w}" customWidth="1"/>' for j, w in enumerate(anchos)) + "</cols>"
        rows = "".join(f'<row r="{r+1}">' + "".join(celda(f"{col(c)}{r+1}", v) for c, v in enumerate(f)) + "</row>" for r, f in enumerate(filas))
        z.writestr(f"xl/worksheets/sheet{i+1}.xml", f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetViews><sheetView workbookViewId="0"><pane ySplit="2" topLeftCell="A3" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews>{cols}<sheetData>{rows}</sheetData></worksheet>')
    z.close()
    print("xlsx", nombre, os.path.getsize(dest) // 1024, "KB")


def presupuesto_anual(lang):
    es = lang == "es"
    meses = [m[:3] for m in MES[lang]]
    ing = ["Sueldo / ingreso principal", "Ingresos extra", "Aguinaldo / bonos"] if es else ["Salary / main income", "Side income", "Bonus / tax refund"]
    fij = (["Alquiler / hipoteca", "Expensas", "Luz, gas y agua", "Internet y celular", "Supermercado", "Transporte", "Salud / prepaga", "Educación", "Seguros", "Cuotas y deudas"] if es
           else ["Rent / mortgage", "Utilities", "Internet & phone", "Groceries", "Transportation", "Health insurance", "Childcare / school", "Insurance", "Debt payments", "Subscriptions"])
    var = (["Salidas y delivery", "Ropa", "Regalos", "Mascotas", "Imprevistos"] if es else ["Dining out", "Clothing", "Gifts", "Pets", "Unexpected"])
    aho = ["Fondo de emergencia", "Ahorro para metas"] if es else ["Emergency fund", "Savings goals"]
    T = "Presupuesto anual 2027" if es else "2027 Annual Budget"
    filas = [[("b", T + (" · completa las celdas vacías con tus montos (planeados)" if es else " · fill the empty cells with your planned amounts"))],
             [("h", "Concepto" if es else "Category")] + [("h", m) for m in meses] + [("h", "Total"), ("h", "Promedio" if es else "Monthly avg")]]

    def bloque(titulo, items):
        filas.append([("b", titulo)])
        ini = len(filas) + 1
        for it in items:
            r = len(filas) + 1
            filas.append([it] + [("m", "")] * 12 + [("m", f"=SUM(B{r}:M{r})"), ("m", f"=N{r}/12")])
        fin = len(filas)
        r = len(filas) + 1
        filas.append([("b", "Total " + titulo.lower())] + [("mb", f"=SUM({col(c)}{ini}:{col(c)}{fin})") for c in range(1, 15)])
        return r
    ri = bloque("Ingresos" if es else "Income", ing)
    rf = bloque("Gastos fijos" if es else "Fixed expenses", fij)
    rv = bloque("Gastos variables" if es else "Variable expenses", var)
    ra = bloque("Ahorro" if es else "Savings", aho)
    filas.append([])
    filas.append([("b", "Saldo del mes (ingresos − gastos − ahorro)" if es else "Left over (income − expenses − savings)")] + [("mb", f"={col(c)}{ri}-{col(c)}{rf}-{col(c)}{rv}-{col(c)}{ra}") for c in range(1, 15)])
    filas.append([("b", "% de ahorro" if es else "Savings rate")] + [f"=IF({col(c)}{ri}=0,\"\",ROUND({col(c)}{ra}/{col(c)}{ri}*100,1))" for c in range(1, 15)])
    guia = ([[("b", "Cómo usar esta planilla")], ["1. Escribe tus ingresos y gastos PLANEADOS de cada mes en la hoja 'Presupuesto 2027'."],
             ["2. Los totales, el saldo y el % de ahorro se calculan solos. Si el saldo da negativo, recorta gastos variables primero."],
             ["3. Para anotar lo que gastas día a día usa la planilla de gastos mensuales gratis: tukit.com.ar/plantilla-gastos-mensuales-excel-gratis/"],
             ["4. Funciona en Excel, Google Sheets (Archivo > Importar) y LibreOffice. Cambia los nombres de las categorías si quieres."],
             ["Versión completa con registro diario, metas de ahorro y gráficos: tukit.com.ar/plantilla-presupuesto-personal/"]] if es else
            [[("b", "How to use this template")], ["1. Type your PLANNED income and expenses for each month on the '2027 Budget' sheet."],
             ["2. Totals, left-over and savings rate calculate automatically. If left-over is negative, cut variable expenses first."],
             ["3. Works in Excel, Google Sheets (File > Import) and LibreOffice. Rename categories as you like."],
             ["Full version with daily tracking, savings goals and charts: tukit.com.ar/en/money-reset-2027/"]])
    return [("Presupuesto 2027" if es else "2027 Budget", filas, [36] + [11] * 12 + [13, 13]), ("Cómo usar" if es else "How to use", guia, [110])]


def gastos_mensuales():
    cats = ["Vivienda", "Servicios", "Supermercado", "Transporte", "Salud", "Educación", "Salidas", "Ropa", "Deudas", "Otros"]
    mov = [[("b", "Movimientos del mes · anota cada gasto (fecha, detalle, categoría de la lista, monto)")],
           [("h", "Fecha"), ("h", "Detalle"), ("h", "Categoría"), ("h", "Monto"), ("h", "Medio de pago")]]
    ej = [("01/01/2027", "Alquiler enero", "Vivienda", 350000, "Transferencia"), ("03/01/2027", "Compra semanal", "Supermercado", 62000, "Débito"),
          ("05/01/2027", "Luz", "Servicios", 28000, "Débito automático")]
    mov += [list(e[:3]) + [("m", e[3]), e[4]] for e in ej]
    mov += [["", "", "", ("m", ""), ""] for _ in range(197)]
    res = [[("b", "Resumen del mes · escribe tu ingreso y lo que planeas gastar por categoría")],
           [("h", "Categoría"), ("h", "Planeado"), ("h", "Gastado"), ("h", "Diferencia"), ("h", "% del total")]]
    for i, c in enumerate(cats):
        r = i + 3
        res.append([c, ("m", ""), ("m", f"=SUMIF(Movimientos!C:C,A{r},Movimientos!D:D)"), ("m", f"=B{r}-C{r}"), f"=IF($C$13=0,\"\",ROUND(C{r}/$C$13*100,1))"])
    res.append([("b", "Total"), ("mb", "=SUM(B3:B12)"), ("mb", "=SUM(C3:C12)"), ("mb", "=B13-C13"), ""])
    res.append([])
    res.append([("b", "Ingreso del mes"), ("m", "")])
    res.append([("b", "Te queda (ingreso − gastado)"), ("mb", "=B15-C13")])
    res.append([])
    res.append(["Tip: si 'Diferencia' da negativo en una categoría, ahí te pasaste. Copia este archivo una vez por mes (Enero, Febrero...)."])
    res.append(["Versión completa con 12 meses, gráficos y metas de ahorro: tukit.com.ar/plantilla-presupuesto-personal/"])
    return [("Movimientos", mov, [13, 34, 16, 14, 20]), ("Resumen", res, [30, 14, 14, 14, 12])]


def fer_iso(d):
    return {k.isoformat(): v for k, v in d.items()}


INI = {"es": "LMXJVSD", "en": "MTWTFSS"}


def habit_pixels(lang):
    es = lang == "es"
    cab = "<th></th>" + "".join(f"<th>{MES[lang][m][:3]}</th>" for m in range(12))
    filas = ""
    for d in range(1, 32):
        filas += f"<tr><td>{d}</td>" + "".join("<td></td>" if d <= calendar.monthrange(Y, m + 1)[1] else '<td style="background:#eef0f3"></td>' for m in range(12)) + "</tr>"
    t = ("Año en píxeles <span class='k'>2027</span>" if es else "<span class='k'>2027</span> year in pixels")
    ley = "Leyenda: ______ genial · ______ bien · ______ normal · ______ difícil" if es else "Key: ______ great · ______ good · ______ okay · ______ hard"
    return f'<div class="pg"><h2>{t}</h2><table class="hab px"><tr>{cab}</tr>{filas}</table><p style="font-size:9pt;margin:2mm 0 0">{ley}</p>{pie(lang)}</div>'


def habit_mes(lang, m):
    es = lang == "es"
    n = calendar.monthrange(Y, m)[1]
    ds = [dt.date(Y, m, d) for d in range(1, n + 1)]
    cab = f"<th>{'Hábito' if es else 'Habit'}</th>" + "".join(f'<th class="{"we" if d.weekday() >= 5 else ""}">{INI[lang][d.weekday()]}<br>{d.day}</th>' for d in ds) + "<th>Tot</th>"
    filas = "".join("<tr><td></td>" + "".join(f'<td class="{"we" if d.weekday() >= 5 else ""}"></td>' for d in ds) + "<td></td></tr>" for _ in range(10))
    rev = (f'<div class="wk" style="grid-template-columns:1fr 1fr;flex:0 0 32mm;margin-top:3mm"><div class="box"><b>{"Qué funcionó" if es else "What worked"}</b>{lineas(2)}</div>'
           f'<div class="box"><b>{"Qué cambio el mes que viene" if es else "What to change next month"}</b>{lineas(2)}</div></div>')
    return f'<div class="pg"><h2>{MES[lang][m-1]} <span class="k">{Y}</span></h2><table class="hab hm"><tr>{cab}</tr>{filas}</table>{rev}{pie(lang)}</div>'


def ahorro_pagina(base, inverso=False):
    vie = [dt.date(Y, 1, 1) + dt.timedelta(weeks=i) for i in range(52)]
    celdas = ""
    for i, d in enumerate(vie):
        n = 52 - i if inverso else i + 1
        celdas += f'<div class="sv"><small>Wk {i+1} · {MES["en"][d.month-1][:3]} {d.day}</small><b>${n*base:,}</b></div>'
    tot = 1378 * base
    t = f"<span class='k'>2027</span> savings challenge · ${base} {'reverse' if inverso else 'base'}"
    return f'<div class="pg"><h2>{t} <span style="font-size:12pt;color:#556">Goal: ${tot:,}</span></h2><div class="svg">{celdas}</div><p style="font-size:9pt;margin:2mm 0 0">Color in each box when you make that Friday\'s deposit. Saved so far: $__________</p>{pie("en")}</div>'


def reto_xlsx():
    filas = [[("b", "Monto base (cámbialo):"), ("m", 1000), "", ("b", "Reto de ahorro de 52 semanas 2027 · deposita cada viernes y marca una x en Hecho")],
             [("h", "Semana"), ("h", "Fecha (viernes)"), ("h", "Aporte"), ("h", "Acumulado"), ("h", "Hecho (x)"), ("h", "Aporte inverso"), ("h", "Acumulado inverso")]]
    for i in range(52):
        r = i + 3
        fecha = "=DATE(2027,1,1)" if i == 0 else f"=B{r-1}+7"
        filas.append([i + 1, fecha, ("m", f"=A{r}*$B$1"), ("m", f"=SUM($C$3:C{r})"), "", ("m", f"=(53-A{r})*$B$1"), ("m", f"=SUM($F$3:F{r})")])
    filas.append([("b", "Total"), "", ("mb", "=SUM(C3:C54)"), "", f'=COUNTIF(E3:E54,"x")&" de 52"', ("mb", "=SUM(F3:F54)"), ""])
    filas.append([("b", "Ya ahorrado (semanas con x)"), "", ("mb", '=SUMIF(E3:E54,"x",C3:C54)')])
    guia = [[("b", "Cómo usar")], ["1. Escribe tu monto base en la celda B1 de la hoja 'Reto 52 semanas'. Todo se recalcula."],
            ["2. Cada viernes deposita el 'Aporte' de esa semana (o el 'Aporte inverso' si haces el reto al revés) y escribe una x en 'Hecho'."],
            ["3. Total del año = 1.378 veces la base. Con 1.000 son 1.378.000."], ["4. La columna Fecha es formato fecha: si ves números, aplica formato de fecha a la columna B."],
            ["Más plantillas gratis: tukit.com.ar/plantillas-2027-gratis/ · Presupuesto completo: tukit.com.ar/plantilla-presupuesto-personal/"]]
    return [("Reto 52 semanas", filas, [10, 16, 14, 16, 12, 16, 18]), ("Cómo usar", guia, [110])]


def main():
    os.makedirs(OUT, exist_ok=True)
    A4L, A4H = "A4 landscape", "190mm"
    pdf("calendario-2027-para-imprimir.pdf", anual("es", {}, "Calendario <span class='k'>2027</span>") + mensuales("es", {}), A4L, A4H, "Calendario 2027 para imprimir")
    pdf("calendario-2027-feriados-argentina.pdf", anual("es", AR, "Calendario <span class='k'>2027</span> · feriados Argentina") + mensuales("es", AR), A4L, A4H, "Calendario 2027 con feriados de Argentina")
    pdf("printable-2027-calendar.pdf", anual("en", US, "<span class='k'>2027</span> Calendar · US holidays", True) + mensuales("en", US, True), "letter landscape", "190mm", "Printable 2027 calendar")
    pdf("2027-calendar-one-page.pdf", anual("en", {}, "<span class='k'>2027</span> Calendar", True), "letter landscape", "190mm", "2027 calendar one page")
    pdf("agenda-2027-semanal.pdf", portada("es", "Agenda <span class='k'>2027</span>", "Semanal · 53 semanas · lunes a domingo · feriados de Argentina") + semanas("es", AR), "A4", "275mm", "Agenda 2027 semanal")
    pdf("planner-2027-gratis.pdf", portada("es", "Planner <span class='k'>2027</span>", "Anual · metas · 12 meses · semanal · hábitos") + anual("es", {}, "Año <span class='k'>2027</span>")
        + metas("es") + mensuales("es", {}) + semana_generica("es") + habitos("es"), A4L, A4H, "Planner 2027 gratis")
    pdf("2027-planner-free.pdf", portada("en", "<span class='k'>2027</span> Planner", "Yearly · goals · 12 months · weekly · habits") + anual("en", US, "<span class='k'>2027</span> at a glance", True)
        + metas("en") + mensuales("en", US, True) + semana_generica("en") + habitos("en"), "letter landscape", "190mm", "2027 planner free")
    xlsx("presupuesto-2027.xlsx", presupuesto_anual("es"))
    xlsx("2027-budget-template.xlsx", presupuesto_anual("en"))
    xlsx("plantilla-gastos-mensuales.xlsx", gastos_mensuales())
    tanda2()


def tanda2():
    import sys
    sys.path.insert(0, os.path.dirname(__file__))
    import t60b as B2
    F = {k: fer_iso(v) for k, v in B2.FERIADOS.items()}
    LL, A4L, H = "letter landscape", "A4 landscape", "190mm"
    for nom, key, tam, titulo in [("calendario-2027-mexico-festivos.pdf", "mx", LL, "México"), ("calendario-2027-espana-festivos.pdf", "es", A4L, "España"),
                                  ("calendario-2027-colombia-festivos.pdf", "co", LL, "Colombia"), ("calendario-2027-chile-feriados.pdf", "cl", LL, "Chile"), ("calendario-2027-peru-feriados.pdf", "pe", A4L, "Perú")]:
        pdf(nom, anual("es", F[key], f"Calendario <span class='k'>2027</span> · {titulo}") + mensuales("es", F[key]), tam, H, f"Calendario 2027 {titulo}")
    pdf("calendario-2027-semanas-numeradas.pdf", anual("es", {}, "Calendario <span class='k'>2027</span> · semanas numeradas", wk=True) + mensuales("es", {}, wk=True), A4L, H, "Calendario 2027 con semanas numeradas")
    pdf("2027-calendar-week-numbers.pdf", anual("en", {}, "<span class='k'>2027</span> Calendar · ISO week numbers", wk=True) + mensuales("en", {}, wk=True), LL, H, "2027 calendar with week numbers")
    pdf("uk-2027-calendar-bank-holidays.pdf", anual("en", F["uk"], "UK <span class='k'>2027</span> Calendar · bank holidays", wk=True) + mensuales("en", F["uk"], wk=True), A4L, H, "UK 2027 calendar with bank holidays")
    pdf("canada-2027-calendar-holidays.pdf", anual("en", F["ca"], "Canada <span class='k'>2027</span> Calendar · holidays", True) + mensuales("en", F["ca"], True), LL, H, "Canada 2027 calendar with holidays")
    pdf("habit-tracker-2027.pdf", habit_pixels("es") + "".join(habit_mes("es", m) for m in range(1, 13)), A4L, H, "Habit tracker 2027")
    pdf("2027-habit-tracker.pdf", habit_pixels("en") + "".join(habit_mes("en", m) for m in range(1, 13)), LL, H, "2027 habit tracker")
    pdf("2027-savings-challenge.pdf", ahorro_pagina(1) + ahorro_pagina(5) + ahorro_pagina(10) + ahorro_pagina(1, True), LL, H, "2027 savings challenge")
    xlsx("reto-ahorro-52-semanas-2027.xlsx", reto_xlsx())


if __name__ == "__main__":
    import sys
    tanda2() if "--tanda2" in sys.argv else main()
