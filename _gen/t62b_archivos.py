"""T62b: descargas GRATIS de Finanzas en pareja (versión lite del producto pago) en /descargas/.
Uso: python3 _gen/t62b_archivos.py   (no lo llama build.py; los .xlsx se versionan ya generados)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from t60_archivos import xlsx  # noqa: E402

CAT = {"es": [("Alquiler / hipoteca", 650000), ("Expensas y servicios", 90000), ("Internet y celulares", 60000), ("Supermercado", 380000),
              ("Transporte", 80000), ("Salidas y delivery", 120000), ("Mascotas", 30000), ("Ahorro común (vacaciones, emergencia)", 150000), ("Otros", 0), ("Otros", 0)],
       "en": [("Rent / mortgage", 1900), ("Utilities", 230), ("Internet & phones", 150), ("Groceries", 650), ("Transportation", 220),
              ("Dining out", 250), ("Pets", 80), ("Joint savings (trips, emergency)", 400), ("Other", 0), ("Other", 0)]}


def presupuesto(lang):
    es = lang == "es"
    A, Bn = ("Sofi", "Martín") if es else ("Emma", "Jake")
    ia, ib = (1400000, 900000) if es else (5200, 3400)
    h = (lambda a, b: a if es else b)
    filas = [[("b", h("Presupuesto de pareja 2027 · cambia nombres, ingresos y montos (celdas sin fórmula)", "Couples budget 2027 · edit names, income and amounts (cells without formulas)"))],
             [("h", h("Dato", "Item")), ("h", h("Persona 1", "Partner 1")), ("h", h("Persona 2", "Partner 2")), ("h", "Total")],
             [h("Nombre", "Name"), A, Bn, ""],
             [h("Ingreso mensual neto", "Monthly take-home pay"), ("m", ia), ("m", ib), ("mb", "=B4+C4")],
             [h("% que pone cada uno (proporcional)", "Share each pays (proportional)"), "=ROUND(B4/D4*100,1)", "=ROUND(C4/D4*100,1)", 100],
             [h("Modo: escribe P (proporcional) o M (mitad y mitad)", "Mode: type P (proportional) or H (half and half)"), "P", "", ""],
             [],
             [("h", h("Gasto común", "Shared expense")), ("h", h("Presupuesto", "Budget")), ("h", h("Pone persona 1", "Partner 1 pays")), ("h", h("Pone persona 2", "Partner 2 pays")), ("h", h("Gastado real", "Actual spent")), ("h", h("Diferencia", "Difference"))]]
    ini = len(filas) + 1
    for n, v in CAT[lang]:
        r = len(filas) + 1
        filas.append([n, ("m", v), ("m", f'=IF($B$6="P",B{r}*$B$4/$D$4,B{r}/2)'), ("m", f"=B{r}-C{r}"), ("m", ""), ("m", f'=IF(E{r}="","",B{r}-E{r})')])
    fin = len(filas)
    filas.append([("b", "Total"), ("mb", f"=SUM(B{ini}:B{fin})"), ("mb", f"=SUM(C{ini}:C{fin})"), ("mb", f"=SUM(D{ini}:D{fin})"), ("mb", f"=SUM(E{ini}:E{fin})"), ("mb", f'=IF(E{fin+1}=0,"",B{fin+1}-E{fin+1})')])
    t = fin + 1
    filas += [[], [("b", h("Le queda a cada uno para gastos personales", "Left for each partner's personal spending")), ("mb", f"=B4-C{t}"), ("mb", f"=C4-D{t}")],
              [h("% de su ingreso que le queda", "% of their income left"), f"=ROUND((B4-C{t})/B4*100,1)", f"=ROUND((C4-D{t})/C4*100,1)"],
              [], [h("Versión completa con registro de quién pagó, quién le debe a quién, metas y tablero: tukit.com.ar/como-dividir-gastos-en-pareja/",
                     "Full version with who-paid log, who owes whom, goals and dashboard: tukit.com.ar/en/how-to-split-finances-as-a-couple/")]]
    return [(h("Presupuesto de pareja", "Couples budget"), filas, [44, 16, 18, 18, 16, 14])]


def registro(lang):
    es = lang == "es"
    h = (lambda a, b: a if es else b)
    A, Bn = ("Sofi", "Martín") if es else ("Emma", "Jake")
    ej = ([("02/01", "Supermercado", 85000, A, 60), ("03/01", "Alquiler", 650000, Bn, 60), ("05/01", "Luz", 32000, A, 60), ("08/01", "Cena", 46000, Bn, 50)] if es
          else [("01/02", "Groceries", 142, A, 60), ("01/03", "Rent", 1900, Bn, 60), ("01/05", "Power bill", 96, A, 60), ("01/08", "Dinner out", 84, Bn, 50)])
    filas = [[("b", h("Gastos en pareja: quién pagó y quién le debe a quién · carga una fila por gasto", "Shared expenses: who paid and who owes whom · one row per expense"))],
             [("h", h("Fecha", "Date")), ("h", h("Gasto", "Expense")), ("h", h("Monto", "Amount")), ("h", h("Pagó (nombre exacto)", "Paid by (exact name)")),
              ("h", h("% que le toca a persona 1", "% owed by partner 1")), ("h", h("Le toca a persona 1", "Partner 1 share")), ("h", h("Le toca a persona 2", "Partner 2 share"))]]
    ini = len(filas) + 1
    for i in range(60):
        r = len(filas) + 1
        d = ej[i] if i < len(ej) else ("", "", "", "", "")
        filas.append([d[0], d[1], ("m", d[2]), d[3], d[4], ("m", f'=IF(C{r}="","",C{r}*E{r}/100)'), ("m", f'=IF(C{r}="","",C{r}-F{r})')])
    fin = len(filas)
    rng = lambda c: f"{c}{ini}:{c}{fin}"
    filas += [[], [("h", h("Resumen", "Summary")), ("h", h("Persona 1", "Partner 1")), ("h", h("Persona 2", "Partner 2"))]]
    s = len(filas) + 1
    filas += [[h("Nombre (igual que en la columna Pagó)", "Name (same as in Paid by)"), A, Bn],
              [h("Pagó en total", "Paid in total"), ("m", f'=SUMIF({rng("D")},B{s},{rng("C")})'), ("m", f'=SUMIF({rng("D")},C{s},{rng("C")})')],
              [h("Le tocaba pagar", "Fair share"), ("m", f"=SUM({rng('F')})"), ("m", f"=SUM({rng('G')})")],
              [h("Saldo (+ le deben / − debe)", "Balance (+ is owed / − owes)"), ("mb", f"=B{s+1}-B{s+2}"), ("mb", f"=C{s+1}-C{s+2}")],
              [("b", h("Para quedar a mano", "To settle up")), ("b", f'=IF(B{s+3}<0,B{s}&" le transfiere a "&C{s}&" "&TEXT(-B{s+3},"#,##0"),IF(C{s+3}<0,C{s}&" le transfiere a "&B{s}&" "&TEXT(-C{s+3},"#,##0"),"Están a mano"))'
                                                             if es else f'=IF(B{s+3}<0,B{s}&" pays "&C{s}&" "&TEXT(-B{s+3},"#,##0.00"),IF(C{s+3}<0,C{s}&" pays "&B{s}&" "&TEXT(-C{s+3},"#,##0.00"),"All square"))')],
              [], [h("Tip: % que le toca a persona 1 = 60 si dividen proporcional (calculalo gratis en tukit.com.ar/herramientas/calculadora-gastos-en-pareja/), 50 si es mitad y mitad, 100 si el gasto es sólo de esa persona.",
                     "Tip: % owed by partner 1 = 60 for a 60/40 income split (free calculator: tukit.com.ar/en/tools/split-expenses-couple-calculator/), 50 for half and half, 100 if the expense is only theirs.")]]
    return [(h("Quién pagó", "Who paid"), filas, [10, 30, 14, 22, 22, 18, 18])]


ARCH = {"pres-es": ("presupuesto-de-pareja-2027.xlsx", presupuesto, "es"), "pres-en": ("couples-budget-template-2027.xlsx", presupuesto, "en"),
        "reg-es": ("gastos-en-pareja-quien-pago.xlsx", registro, "es"), "reg-en": ("split-expenses-with-partner.xlsx", registro, "en")}

if __name__ == "__main__":
    for fn, f, lang in ARCH.values():
        xlsx(fn, f(lang))
