"""T79: descargas GRATIS de la tanda SEO 4 (18/12/2026) en /descargas/. Uso: python3 _gen/t79_archivos.py
(no lo llama build.py; los archivos se versionan ya generados). Fórmulas en inglés: es el formato interno de .xlsx."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from t60_archivos import xlsx, pdf  # noqa: E402

MES_ES = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
MES_EN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
N = 300  # filas de registro


def resumen_cat(hoja, cats, colfecha, colcat, colmonto, meses, titulo, tot="Total"):
    """Resumen categoría × mes con SUMIFS sobre la hoja de registro (fechas 2027)."""
    f = [[("b", titulo)], [("h", "")] + [("h", m) for m in meses] + [("h", tot)]]
    for c in cats:
        r = len(f) + 1
        fila = [c]
        for i in range(12):
            ini, fin = f"DATE(2027,{i+1},1)", f"DATE(2027,{i+2},1)" if i < 11 else "DATE(2028,1,1)"
            fila.append(("m", f"=SUMIFS('{hoja}'!${colmonto}$3:${colmonto}${N+2},'{hoja}'!${colcat}$3:${colcat}${N+2},$A{r},"
                              f"'{hoja}'!${colfecha}$3:${colfecha}${N+2},\">=\"&{ini},'{hoja}'!${colfecha}$3:${colfecha}${N+2},\"<\"&{fin})"))
        fila.append(("mb", f"=SUM(B{r}:M{r})"))
        f.append(fila)
    a, b = 3, len(f)
    f.append([("b", tot)] + [("mb", f"=SUM({c}{a}:{c}{b})") for c in "BCDEFGHIJKLMN"])
    return f


def gastos_diarios():
    cats = ["Supermercado", "Transporte", "Comida fuera y delivery", "Servicios", "Salud", "Ocio", "Compras", "Educación", "Otros"]
    reg = [[("b", "Registro de gastos diarios 2027 · fecha como 15/01/2027 · categoría igual a la del Resumen")],
           [("h", "Fecha"), ("h", "Categoría"), ("h", "Detalle"), ("h", "Monto"), ("h", "Medio de pago")],
           ["2027-01-02", "Supermercado", "Compra semanal (ejemplo, bórrala)", ("m", 45000), "Débito"]]
    reg += [[("d", ""), "", "", ("m", "")] for _ in range(N - 1)]
    reg[2][0] = ("d", "=DATE(2027,1,2)")
    res = resumen_cat("Registro", cats, "A", "B", "D", MES_ES, "Resumen por categoría y mes (se completa solo)")
    res += [[], ["Lista de categorías: si cambias un nombre aquí, usa el mismo en el Registro."], [],
            ["Presupuesto anual completo con gráficos y control de deudas: tukit.com.ar/plantilla-presupuesto-personal/"]]
    return [("Registro", reg, [14, 24, 34, 14, 16]), ("Resumen", res, [26] + [11] * 12 + [14])]


def hormiga():
    ej = [("Café o desayuno fuera", 2500, 5, "semana"), ("Delivery de comida", 12000, 2, "semana"), ("Snacks y bebidas", 1800, 4, "semana"),
          ("Suscripciones que no uso", 6000, 1, "mes"), ("Taxi / app por apuro", 5000, 2, "semana"), ("Comisiones bancarias", 3000, 1, "mes"),
          ("Compras impulsivas online", 15000, 2, "mes"), ("Otro", 0, 0, "semana")]
    f = [[("b", "Calculadora de gastos hormiga · cambia precio, veces y período (semana o mes)")],
         [("h", "Gasto"), ("h", "Precio"), ("h", "Veces"), ("h", "Por (semana/mes)"), ("h", "Costo mensual"), ("h", "Costo anual"), ("h", "Si lo reduces a la mitad, ahorras al año")]]
    for n, p, v, per in ej:
        r = len(f) + 1
        f.append([n, ("m", p), v, per, ("m", f'=IF(D{r}="mes",B{r}*C{r},B{r}*C{r}*52/12)'), ("m", f"=E{r}*12"), ("m", f"=F{r}/2")])
    for _ in range(6):
        r = len(f) + 1
        f.append(["", ("m", ""), "", "semana", ("m", f'=IF(D{r}="mes",N(B{r})*N(C{r}),N(B{r})*N(C{r})*52/12)'), ("m", f"=E{r}*12"), ("m", f"=F{r}/2")])
    b = len(f)
    f.append([("b", "Total"), "", "", "", ("mb", f"=SUM(E3:E{b})"), ("mb", f"=SUM(F3:F{b})"), ("mb", f"=SUM(G3:G{b})")])
    f += [[], ["Tip: lo que ahorres, transfiérelo el mismo día a tu ahorro. Si queda en la cuenta, se gasta."], [],
          ["Presupuesto 2027 completo: tukit.com.ar/plantilla-presupuesto-personal/"]]
    return [("Gastos hormiga", f, [30, 12, 8, 16, 16, 16, 30])]


def ventas():
    prods = [[("b", "Productos · costo unitario (lo que te cuesta hacerlo o comprarlo)")], [("h", "Producto"), ("h", "Costo unitario"), ("h", "Precio de lista")],
             ["Producto A (ejemplo)", ("m", 8000), ("m", 20000)], ["Producto B (ejemplo)", ("m", 15000), ("m", 32000)]]
    prods += [["", ("m", ""), ("m", "")] for _ in range(48)]
    reg = [[("b", "Control de ventas 2027 · una fila por venta · el costo se trae de Productos")],
           [("h", c) for c in ["Fecha", "Producto", "Canal", "Cantidad", "Precio unitario", "Total venta", "Costo total", "Comisión", "Envío", "Ganancia", "Margen %"]]]
    for i in range(N):
        r = i + 3
        fila = [("d", "=DATE(2027,1,5)" if i == 0 else ""), "Producto A (ejemplo)" if i == 0 else "", "Mercado Libre" if i == 0 else "", 2 if i == 0 else "",
                ("m", 20000 if i == 0 else ""), ("m", f'=IF(D{r}="","",D{r}*E{r})'),
                ("m", f'=IF(D{r}="","",D{r}*IFERROR(VLOOKUP(B{r},Productos!$A$3:$B$52,2,FALSE),0))'),
                ("m", 5200 if i == 0 else ""), ("m", 0 if i == 0 else ""),
                ("m", f'=IF(D{r}="","",F{r}-G{r}-N(H{r})-N(I{r}))'), f'=IF(OR(D{r}="",F{r}=0),"",ROUND(J{r}/F{r}*100,1))']
        reg.append(fila)
    canales = ["Mercado Libre", "Instagram / WhatsApp", "Tienda web", "Local / feria", "Otro"]
    res = [[("b", "Resumen 2027 (se completa solo)")], [("h", "Mes"), ("h", "Ventas"), ("h", "Ganancia"), ("h", "Margen %")]]
    for i, m in enumerate(MES_ES):
        r = len(res) + 1
        ini, fin = f"DATE(2027,{i+1},1)", (f"DATE(2027,{i+2},1)" if i < 11 else "DATE(2028,1,1)")
        cond = f",Ventas!$A$3:$A${N+2},\">=\"&{ini},Ventas!$A$3:$A${N+2},\"<\"&{fin})"
        res.append([m + " 2027", ("m", f"=SUMIFS(Ventas!$F$3:$F${N+2}{cond}"), ("m", f"=SUMIFS(Ventas!$J$3:$J${N+2}{cond}"), f'=IF(B{r}=0,"",ROUND(C{r}/B{r}*100,1))'])
    res.append([("b", "Total"), ("mb", "=SUM(B3:B14)"), ("mb", "=SUM(C3:C14)"), '=IF(B15=0,"",ROUND(C15/B15*100,1))'])
    res += [[], [("h", "Canal"), ("h", "Ventas"), ("h", "Ganancia")]]
    for c in canales:
        r = len(res) + 1
        res.append([c, ("m", f"=SUMIFS(Ventas!$F$3:$F${N+2},Ventas!$C$3:$C${N+2},A{r})"), ("m", f"=SUMIFS(Ventas!$J$3:$J${N+2},Ventas!$C$3:$C${N+2},A{r})")])
    res += [[], [("h", "Producto"), ("h", "Unidades"), ("h", "Ganancia")]]
    for i in range(10):
        r = len(res) + 1
        res.append([f"=IF(Productos!A{i+3}=\"\",\"\",Productos!A{i+3})", f"=IF(A{r}=\"\",\"\",SUMIFS(Ventas!$D$3:$D${N+2},Ventas!$B$3:$B${N+2},A{r}))",
                    ("m", f"=IF(A{r}=\"\",\"\",SUMIFS(Ventas!$J$3:$J${N+2},Ventas!$B$3:$B${N+2},A{r}))")])
    res += [[], ["Si vendes en Mercado Libre: planilla de rentabilidad por publicación en tukit.com.ar/planilla-rentabilidad-mercado-libre/"]]
    return [("Ventas", reg, [13, 24, 18, 10, 14, 14, 14, 12, 12, 14, 10]), ("Productos", prods, [28, 16, 16]), ("Resumen", res, [26, 16, 16, 12])]


def biz_expenses():
    cats = ["Advertising", "Software & subscriptions", "Supplies & materials", "Shipping & postage", "Platform & payment fees", "Contract labor",
            "Travel", "Meals", "Home office", "Phone & internet", "Professional services", "Other"]
    reg = [[("b", "Small business expense tracker 2027 · enter dates as 1/15/2027 · category must match the Summary list")],
           [("h", c) for c in ["Date", "Vendor", "Category", "Description", "Amount", "Payment method", "Receipt # / link"]],
           [("d", "=DATE(2027,1,4)"), "Canva (example, delete)", "Software & subscriptions", "Pro plan", ("m", 15), "Business card", ""]]
    reg += [[("d", ""), "", "", "", ("m", "")] for _ in range(N - 1)]
    res = resumen_cat("Expenses", cats, "A", "C", "E", MES_EN, "Expenses by category and month (auto)")
    res += [[], ["Record-keeping template, not tax advice. Rename categories to match your accountant's list (and in the Expenses tab)."], [],
            ["Full small business bundle (CRM, profit, inventory): tukit.com.ar/en/small-business-spreadsheet-bundle/"]]
    return [("Expenses", reg, [12, 26, 26, 30, 12, 18, 22]), ("Summary", res, [26] + [10] * 12 + [13])]


def net_worth():
    act = ["Checking", "Savings", "Emergency fund", "Retirement (401k/IRA)", "Brokerage / investments", "Home (conservative value)", "Car (conservative value)", "Other asset"]
    pas = ["Credit card 1", "Credit card 2", "Car loan", "Student loans", "Mortgage", "Personal loan / BNPL", "Other debt"]
    f = [[("b", "Net worth tracker 2027 · update balances on the same day each month")], [("h", "Assets")] + [("h", m) for m in MES_EN]]
    a0 = len(f) + 1
    for n in act:
        f.append([n] + [("m", "")] * 12)
    a1 = len(f)
    f.append([("b", "Total assets")] + [("mb", f"=SUM({c}{a0}:{c}{a1})") for c in "BCDEFGHIJKLM"])
    ta = len(f)
    f += [[], [("h", "Liabilities")] + [("h", m) for m in MES_EN]]
    p0 = len(f) + 1
    for n in pas:
        f.append([n] + [("m", "")] * 12)
    p1 = len(f)
    f.append([("b", "Total liabilities")] + [("mb", f"=SUM({c}{p0}:{c}{p1})") for c in "BCDEFGHIJKLM"])
    tp = len(f)
    f += [[], [("b", "Net worth")] + [("mb", f"={c}{ta}-{c}{tp}") for c in "BCDEFGHIJKLM"]]
    nw = len(f)
    cols = "BCDEFGHIJKLM"
    f.append([("b", "Change vs last month"), ""] + [("m", f'=IF({cols[i]}{ta}=0,"",{cols[i]}{nw}-{cols[i-1]}{nw})') for i in range(1, 12)])
    f += [[], ["Pay debt faster with a plan: tukit.com.ar/en/money-reset-2027/"]]
    return [("Net worth 2027", f, [28] + [11] * 12)]


def side_hustle():
    inc = [[("b", "Side hustle income 2027 · one row per payment · dates as 1/15/2027")],
           [("h", c) for c in ["Date", "Source", "Description", "Gross", "Platform fees", "Net", "Hours"]]]
    for i in range(N):
        r = i + 3
        inc.append([("d", "=DATE(2027,1,8)" if i == 0 else ""), "Etsy" if i == 0 else "", "Example order (delete)" if i == 0 else "",
                    ("m", 60 if i == 0 else ""), ("m", 8.5 if i == 0 else ""), ("m", f'=IF(D{r}="","",D{r}-N(E{r}))'), 2 if i == 0 else ""])
    exp = [[("b", "Side hustle expenses 2027")], [("h", c) for c in ["Date", "Source", "Description", "Amount"]],
           [("d", "=DATE(2027,1,6)"), "Etsy", "Packaging (example, delete)", ("m", 12)]]
    exp += [[("d", ""), "", "", ("m", "")] for _ in range(199)]
    src = ["Etsy", "Freelance", "Rideshare / delivery", "Tutoring", "Reselling", "Other"]
    s = [[("b", "Summary 2027 (auto)")], ["Tax set-aside %", 25], [],
         [("h", c) for c in ["Month", "Gross", "Fees", "Expenses", "Profit", "Set aside for taxes", "Yours to keep"]]]
    for i, m in enumerate(MES_EN):
        r = len(s) + 1
        ini, fin = f"DATE(2027,{i+1},1)", (f"DATE(2027,{i+2},1)" if i < 11 else "DATE(2028,1,1)")
        ci = f",Income!$A$3:$A${N+2},\">=\"&{ini},Income!$A$3:$A${N+2},\"<\"&{fin})"
        ce = f",Expenses!$A$3:$A$202,\">=\"&{ini},Expenses!$A$3:$A$202,\"<\"&{fin})"
        s.append([m + " 2027", ("m", f"=SUMIFS(Income!$D$3:$D${N+2}{ci}"), ("m", f"=SUMIFS(Income!$E$3:$E${N+2}{ci}"), ("m", f"=SUMIFS(Expenses!$D$3:$D$202{ce}"),
                  ("m", f"=B{r}-C{r}-D{r}"), ("m", f"=MAX(E{r},0)*$B$2/100"), ("m", f"=E{r}-F{r}")])
    s.append([("b", "Total")] + [("mb", f"=SUM({c}5:{c}16)") for c in "BCDEFG"])
    s += [[], [("h", c) for c in ["Source", "Net income", "Expenses", "Profit", "Hours", "Profit per hour"]]]
    for n in src:
        r = len(s) + 1
        s.append([n, ("m", f"=SUMIFS(Income!$F$3:$F${N+2},Income!$B$3:$B${N+2},A{r})"), ("m", f"=SUMIFS(Expenses!$D$3:$D$202,Expenses!$B$3:$B$202,A{r})"),
                  ("m", f"=B{r}-C{r}"), f"=SUMIFS(Income!$G$3:$G${N+2},Income!$B$3:$B${N+2},A{r})", ("m", f'=IF(E{r}=0,"",D{r}/E{r})')])
    s += [[], ["Tax % is an estimate, not tax advice. Full small business bundle: tukit.com.ar/en/small-business-spreadsheet-bundle/"]]
    return [("Summary", s, [22, 14, 14, 14, 14, 18, 16]), ("Income", inc, [12, 20, 30, 12, 14, 12, 8]), ("Expenses", exp, [12, 20, 30, 12])]


def reto_pdf(lang):
    es = lang == "es"
    css = ("<style>.pg{page-break-after:always;padding:8mm;font-family:sans-serif}h1{font:800 26px sans-serif;margin:0 0 4px}p.s{font-size:13px;color:#555;margin:0 0 14px}"
           ".g{display:grid;grid-template-columns:repeat(7,1fr);gap:6px}.d{border:2px solid #18203a;border-radius:8px;height:19mm;padding:4px;font:700 14px sans-serif}"
           ".h{font:700 12px sans-serif;text-align:center;color:#18203a}.b{border-bottom:1px solid #999;height:9mm}ul{font-size:14px;line-height:1.7}</style>")
    dias = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"] if es else ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    # 1 de enero de 2027 es viernes -> 4 vacíos en semana lunes-domingo
    celdas = '<div></div>' * 4 + "".join(f'<div class="d">{d}</div>' for d in range(1, 32))
    t1 = "Reto de no gastar · Enero 2027" if es else "No Spend Challenge · January 2027"
    s1 = ("Tacha cada día en que solo pagaste lo esencial. Meta: ____ días sin gastos · Lo que no gasté: $________"
          if es else "Cross off every day you only paid for essentials. Goal: ____ no-spend days · Money not spent: $________")
    p1 = f'<div class="pg"><h1>{t1}</h1><p class="s">{s1}</p><div class="g">' + "".join(f'<div class="h">{d}</div>' for d in dias) + celdas + "</div></div>"
    if es:
        p2 = ('<div class="pg"><h1>Mis reglas</h1><p class="s">Escríbelas antes del 1 de enero.</p><h3>Sí se permite</h3><ul><li>Vivienda, servicios y cuotas</li><li>Supermercado con lista</li><li>Transporte para trabajar</li><li>Salud y medicamentos</li></ul>'
              '<h3>Mis 3 excepciones</h3><div class="b"></div><div class="b"></div><div class="b"></div><h3>Por qué hago este reto</h3><div class="b"></div><div class="b"></div>'
              '<h3>Si gasté, qué fue y por qué</h3>' + '<div class="b"></div>' * 6 + '<p class="s" style="margin-top:12px">tukit.com.ar/reto-no-gastar-enero-2027/</p></div>')
    else:
        p2 = ('<div class="pg"><h1>My rules</h1><p class="s">Write them before January 1.</p><h3>Allowed</h3><ul><li>Rent, utilities and bills</li><li>Groceries from a list</li><li>Commuting</li><li>Medicine</li></ul>'
              '<h3>My 3 exceptions</h3><div class="b"></div><div class="b"></div><div class="b"></div><h3>Why I\'m doing this</h3><div class="b"></div><div class="b"></div>'
              '<h3>Slip-ups: what and why</h3>' + '<div class="b"></div>' * 6 + '<p class="s" style="margin-top:12px">tukit.com.ar/en/no-spend-challenge-2027-printable/</p></div>')
    nombre = "reto-no-gastar-enero-2027.pdf" if es else "no-spend-challenge-2027.pdf"
    pdf(nombre, css + p1 + p2, "A4" if es else "letter", "245mm", t1)


if __name__ == "__main__":
    xlsx("registro-gastos-diarios-2027.xlsx", gastos_diarios())
    xlsx("gastos-hormiga-calculadora.xlsx", hormiga())
    xlsx("control-de-ventas-2027.xlsx", ventas())
    xlsx("small-business-expense-tracker-2027.xlsx", biz_expenses())
    xlsx("net-worth-tracker-2027.xlsx", net_worth())
    xlsx("side-hustle-income-tracker-2027.xlsx", side_hustle())
    reto_pdf("es")
    reto_pdf("en")
