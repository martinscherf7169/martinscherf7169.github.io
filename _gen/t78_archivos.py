"""T78: descargas GRATIS de la tanda SEO 3 (18/12/2026) en /descargas/. Uso: python3 _gen/t78_archivos.py
(no lo llama build.py; los archivos se versionan ya generados)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from t60_archivos import xlsx, pdf  # noqa: E402

MESES_ES = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
MESES_EN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def tabla_cat(titulo, cab, cats, nota):
    """Hoja genérica: categoría | presupuesto | real | diferencia, con totales."""
    filas = [[("b", titulo)], [("h", c) for c in cab]]
    ini = len(filas) + 1
    for n, v in cats:
        r = len(filas) + 1
        filas.append([n, ("m", v), ("m", ""), ("m", f'=IF(C{r}="","",B{r}-C{r})')])
    fin = len(filas)
    filas.append([("b", "Total"), ("mb", f"=SUM(B{ini}:B{fin})"), ("mb", f"=SUM(C{ini}:C{fin})"), ("mb", f"=B{fin+1}-C{fin+1}")])
    filas += [[], [nota]]
    return filas, fin + 1


def familiar():
    ing = [("Sueldo persona 1", 900000), ("Sueldo persona 2", 650000), ("Otros ingresos", 0)]
    gas = [("Vivienda (alquiler o hipoteca)", 450000), ("Servicios (luz, gas, agua)", 70000), ("Internet y celulares", 45000), ("Supermercado", 330000),
           ("Transporte y combustible", 90000), ("Colegio y útiles", 120000), ("Salud y farmacia", 50000), ("Ropa", 40000),
           ("Salidas y ocio", 60000), ("Deudas y tarjetas", 80000), ("Ahorro / fondo de emergencia", 150000), ("Imprevistos", 40000)]
    f = [[("b", "Presupuesto familiar mensual · cambia los montos de ejemplo (celdas sin fórmula)")], [("h", "Ingresos"), ("h", "Monto")]]
    i0 = len(f) + 1
    for n, v in ing:
        f.append([n, ("m", v)])
    i1 = len(f)
    f.append([("b", "Total ingresos"), ("mb", f"=SUM(B{i0}:B{i1})")])
    ti = len(f)
    f += [[], [("h", "Gasto"), ("h", "Presupuesto"), ("h", "Real"), ("h", "Diferencia"), ("h", "% del ingreso")]]
    g0 = len(f) + 1
    for n, v in gas:
        r = len(f) + 1
        f.append([n, ("m", v), ("m", ""), ("m", f'=IF(C{r}="","",B{r}-C{r})'), f"=ROUND(B{r}/$B${ti}*100,1)"])
    g1 = len(f)
    f.append([("b", "Total gastos"), ("mb", f"=SUM(B{g0}:B{g1})"), ("mb", f"=SUM(C{g0}:C{g1})"), ("mb", f"=B{g1+1}-C{g1+1}"), f"=ROUND(B{g1+1}/$B${ti}*100,1)"])
    f += [[("b", "Sobra (ingresos − gastos)"), ("mb", f"=B{ti}-B{g1+1}")], [],
          ["Versión completa con 12 meses, gráficos y control de deudas: tukit.com.ar/plantilla-presupuesto-personal/"]]
    return [("Presupuesto familiar", f, [36, 16, 16, 14, 14])]


def deudas(lang):
    es = lang == "es"
    h = lambda a, b: a if es else b
    ej = ([("Tarjeta Visa", 850000, 95, 60000), ("Préstamo personal", 1200000, 70, 85000), ("Tarjeta Mastercard", 300000, 110, 25000)] if es
          else [("Visa card", 4200, 24.9, 120), ("Car loan", 9800, 7.5, 310), ("Store card", 900, 29.9, 35)])
    f = [[("b", h("Control de deudas · una fila por deuda (celdas sin fórmula son editables)", "Debt tracker · one row per debt (cells without formulas are editable)"))],
         [("h", h("Deuda", "Debt")), ("h", h("Saldo", "Balance")), ("h", h("Tasa anual %", "APR %")), ("h", h("Pago mínimo", "Min payment")),
          ("h", h("Interés del mes", "Interest this month")), ("h", h("Meses para pagar (aprox.)", "Months to pay off (approx.)")), ("h", h("Orden bola de nieve", "Snowball order")), ("h", h("Orden avalancha", "Avalanche order"))]]
    a = len(f) + 1
    for i in range(10):
        r = len(f) + 1
        d = ej[i] if i < len(ej) else ("", "", "", "")
        f.append([d[0], ("m", d[1]), d[2], ("m", d[3]), ("m", f'=IF(B{r}="","",B{r}*C{r}/1200)'),
                  f'=IF(OR(B{r}="",D{r}<=E{r}),"",ROUND(-LN(1-B{r}*C{r}/1200/D{r})/LN(1+C{r}/1200),0))',
                  f'=IF(B{r}="","",RANK(B{r},$B${a}:$B${a+9},1))', f'=IF(C{r}="","",RANK(C{r},$C${a}:$C${a+9},0))'])
    z = len(f)
    f += [[("b", "Total"), ("mb", f"=SUM(B{a}:B{z})"), "", ("mb", f"=SUM(D{a}:D{z})"), ("mb", f"=SUM(E{a}:E{z})")], [],
          [h("Bola de nieve: paga primero la de menor saldo (orden 1). Avalancha: paga primero la de mayor tasa (orden 1). Si 'Meses' queda vacío, el pago mínimo no cubre el interés.",
             "Snowball: pay the smallest balance first (order 1). Avalanche: pay the highest APR first (order 1). If 'Months' is blank, the minimum payment doesn't cover the interest.")], [],
          [h("Registro de pagos", "Payment log")], [("h", h("Mes", "Month"))] + [("h", d[0] or h(f"Deuda {i+1}", f"Debt {i+1}")) for i, d in enumerate(ej)] + [("h", "Total")]]
    for m in (MESES_ES if es else MESES_EN):
        r = len(f) + 1
        f.append([m + " 2027", ("m", ""), ("m", ""), ("m", ""), ("mb", f"=SUM(B{r}:D{r})")])
    f += [[], [h("Plan completo mes a mes con fecha de libertad: tukit.com.ar/plan-para-salir-de-deudas-2027/", "Full month-by-month plan with your debt-free date: tukit.com.ar/en/debt-payoff-planner-2027/")]]
    return [(h("Deudas", "Debts"), f, [26, 14, 12, 14, 16, 18, 16, 16])]


def ahorro():
    f = [[("b", "Plantilla de ahorro mensual 2027 · escribe tu meta y lo que ahorras cada mes")],
         ["Meta de ahorro", ("m", 1200000)], ["Ahorro planeado por mes", ("mb", "=ROUND(B2/12,0)")], [],
         [("h", "Mes"), ("h", "Planeado"), ("h", "Ahorrado real"), ("h", "Acumulado"), ("h", "% de la meta")]]
    for i, m in enumerate(MESES_ES):
        r = len(f) + 1
        prev = f"D{r-1}+" if i else ""
        f.append([m + " 2027", ("m", "=$B$3"), ("m", ""), ("m", f"={prev}N(C{r})"), f"=ROUND(D{r}/$B$2*100,1)"])
    f += [[], ["Falta para la meta", ("mb", "=B2-D17")], [],
          [("h", "Sobre / objetivo"), ("h", "Meta"), ("h", "Ahorrado"), ("h", "Falta")]]
    for n, v in [("Fondo de emergencia", 600000), ("Vacaciones", 400000), ("Regalos de fin de año", 150000), ("Otro", 0)]:
        r = len(f) + 1
        f.append([n, ("m", v), ("m", ""), ("m", f"=B{r}-N(C{r})")])
    f += [[], ["Presupuesto completo con ingresos, gastos y ahorro en un solo lugar: tukit.com.ar/plantilla-presupuesto-personal/"]]
    return [("Ahorro mensual", f, [26, 16, 16, 16, 14])]


def sinking():
    funds = [("Car repairs & registration", 1200, 0), ("Christmas & gifts", 900, 0), ("Annual subscriptions", 300, 0), ("Vacation", 2400, 0),
             ("Medical & dental", 600, 0), ("Home maintenance", 1000, 0), ("Insurance premiums (yearly)", 840, 0), ("Back to school", 400, 0)]
    f = [[("b", "Sinking funds tracker 2027 · set a goal and due month for each fund")],
         [("h", "Fund"), ("h", "Goal"), ("h", "Months until due"), ("h", "Save per month"), ("h", "Saved so far"), ("h", "Still needed"), ("h", "% funded")]]
    a = len(f) + 1
    for n, g, s in funds:
        r = len(f) + 1
        f.append([n, ("m", g), 12, ("m", f"=IF(C{r}>0,ROUND(B{r}/C{r},2),B{r})"), ("m", s), ("m", f"=B{r}-E{r}"), f"=IF(B{r}=0,0,ROUND(E{r}/B{r}*100,0))"])
    for _ in range(4):
        r = len(f) + 1
        f.append(["", ("m", ""), "", ("m", f'=IF(B{r}="","",IF(C{r}>0,ROUND(B{r}/C{r},2),B{r}))'), ("m", ""), ("m", f'=IF(B{r}="","",B{r}-E{r})'), ""])
    z = len(f)
    f += [[("b", "Total"), ("mb", f"=SUM(B{a}:B{z})"), "", ("mb", f"=SUM(D{a}:D{z})"), ("mb", f"=SUM(E{a}:E{z})"), ("mb", f"=SUM(F{a}:F{z})")], [],
          ["Add the 'Save per month' total to your monthly budget as one line. Full 2027 money system: tukit.com.ar/en/money-reset-2027/"]]
    return [("Sinking funds", f, [32, 12, 16, 16, 14, 14, 10])]


def zero():
    inc = [("Paycheck 1", 2600), ("Paycheck 2", 2600), ("Side income", 0)]
    cats = [("Rent / mortgage", 1600), ("Utilities", 220), ("Phone & internet", 130), ("Groceries", 650), ("Gas & transit", 240), ("Insurance", 210),
            ("Debt payments", 450), ("Sinking funds", 300), ("Emergency fund", 400), ("Dining out", 180), ("Personal & fun", 200), ("Giving", 100), ("Retirement", 520)]
    f = [[("b", "Zero-based budget 2027 · give every dollar a job until 'Left to assign' = 0")], [("h", "Income"), ("h", "Amount")]]
    i0 = len(f) + 1
    for n, v in inc:
        f.append([n, ("m", v)])
    ti = len(f) + 1
    f.append([("b", "Total income"), ("mb", f"=SUM(B{i0}:B{ti-1})")])
    f += [[], [("h", "Category"), ("h", "Planned"), ("h", "Spent"), ("h", "Remaining")]]
    c0 = len(f) + 1
    for n, v in cats:
        r = len(f) + 1
        f.append([n, ("m", v), ("m", ""), ("m", f"=B{r}-N(C{r})")])
    c1 = len(f)
    f += [[("b", "Total assigned"), ("mb", f"=SUM(B{c0}:B{c1})"), ("mb", f"=SUM(C{c0}:C{c1})"), ("mb", f"=SUM(D{c0}:D{c1})")],
          [("b", "Left to assign (goal: 0)"), ("mb", f"=B{ti}-B{c1+1}")], [],
          ["Full 2027 budget with 12 months, debt plan and dashboard: tukit.com.ar/en/money-reset-2027/"]]
    return [("Zero-based budget", f, [30, 14, 14, 14])]


def paycheck():
    bills = [("Rent", 1600, 1), ("Car payment", 310, 1), ("Phone", 70, 1), ("Internet", 60, 2), ("Utilities", 160, 2), ("Car insurance", 140, 2),
             ("Credit card", 150, 2), ("Streaming", 25, 2)]
    f = [[("b", "Paycheck budget 2027 · type 1 or 2 in 'Paycheck' to assign each bill")],
         ["Paycheck 1 (1st–14th)", ("m", 2600)], ["Paycheck 2 (15th–31st)", ("m", 2600)], [],
         [("h", "Bill / expense"), ("h", "Amount"), ("h", "Paycheck (1 or 2)"), ("h", "From paycheck 1"), ("h", "From paycheck 2")]]
    a = len(f) + 1
    for n, v, p in bills + [("Groceries (half)", 325, 1), ("Groceries (half)", 325, 2), ("Gas (half)", 120, 1), ("Gas (half)", 120, 2),
                             ("Savings", 300, 1), ("Savings", 300, 2), ("", "", ""), ("", "", "")]:
        r = len(f) + 1
        f.append([n, ("m", v), p, ("m", f"=IF(C{r}=1,N(B{r}),0)"), ("m", f"=IF(C{r}=2,N(B{r}),0)")])
    z = len(f)
    f += [[("b", "Total"), ("mb", f"=SUM(B{a}:B{z})"), "", ("mb", f"=SUM(D{a}:D{z})"), ("mb", f"=SUM(E{a}:E{z})")],
          [("b", "Left over"), "", "", ("mb", f"=B2-D{z+1}"), ("mb", f"=B3-E{z+1}")], [],
          ["Paid weekly? Add rows and use 1–4 (or 1–5) instead. Full 2027 money system: tukit.com.ar/en/money-reset-2027/"]]
    return [("Paycheck budget", f, [26, 12, 18, 18, 18])]


def bill_tracker_pdf():
    css = ("<style>.pg{page-break-after:always;padding:6mm}h1{font:700 22px sans-serif;margin:0 0 4px}p.s{font:12px sans-serif;color:#555;margin:0 0 10px}"
           "table{border-collapse:collapse;width:100%;font:11px sans-serif}th,td{border:1px solid #bbb;padding:5px 4px;height:18px}th{background:#eef2ff}</style>")
    mon = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    pages = ""
    rows = "".join("<tr>" + "<td></td>" * 6 + "</tr>" for _ in range(20))
    for m in mon:
        pages += (f'<div class="pg"><h1>Bill tracker · {m} 2027</h1><p class="s">Paycheck: ________ · Total bills: ________ · Left over: ________</p>'
                  f'<table><tr><th style="width:30%">Bill</th><th>Due date</th><th>Amount</th><th>Autopay?</th><th>Paid on</th><th>✓</th></tr>{rows}</table></div>')
    grid = "".join(f"<tr><td></td>" + "<td></td>" * 12 + "</tr>" for _ in range(18))
    pages += ('<div class="pg"><h1>Yearly bill tracker 2027</h1><p class="s">Write each bill once, then tick the month when it is paid.</p>'
              f'<table><tr><th style="width:22%">Bill</th>' + "".join(f"<th>{m[:3]}</th>" for m in mon) + f"</tr>{grid}</table></div>")
    pdf("bill-tracker-2027-printable.pdf", css + pages, "letter landscape", "190mm", "Bill tracker 2027 printable")


if __name__ == "__main__":
    xlsx("presupuesto-familiar-mensual.xlsx", familiar())
    xlsx("control-de-deudas.xlsx", deudas("es"))
    xlsx("plantilla-ahorro-mensual-2027.xlsx", ahorro())
    xlsx("sinking-funds-tracker-2027.xlsx", sinking())
    xlsx("zero-based-budget-template-2027.xlsx", zero())
    xlsx("paycheck-budget-template-2027.xlsx", paycheck())
    bill_tracker_pdf()
