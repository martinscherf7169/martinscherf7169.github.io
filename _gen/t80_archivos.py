"""T80: descargas GRATIS de la tanda SEO 5 (20/12/2026) en /descargas/. Uso: python3 _gen/t80_archivos.py (no lo llama build.py)."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from t60_archivos import pdf  # noqa: E402

CSS = ("<style>.pg{page-break-after:always;padding:8mm;font-family:sans-serif;color:#18203a}h1{font:800 26px sans-serif;margin:0 0 4px}h3{margin:14px 0 4px}"
       "p.s{font-size:13px;color:#555;margin:0 0 12px}.b{border-bottom:1px solid #999;height:8.5mm}.g{display:grid;gap:5px}"
       ".d{border:1.5px solid #18203a;border-radius:6px;padding:3px;font:700 12px sans-serif}.h{font:700 11px sans-serif;text-align:center}"
       "table{border-collapse:collapse;width:100%;font-size:11px}td,th{border:1px solid #999;padding:3px;height:6.5mm}th{background:#eef}"
       ".hol{color:#c2410c;font-size:9px;font-weight:600;display:block}.f{font-size:11px;color:#777;margin-top:10px}</style>")


def lineas(n):
    return '<div class="b"></div>' * n


def mes(es, pie):
    """Enero 2027: 1 = viernes. ES lunes-domingo (4 vacíos), EN domingo-sábado (5 vacíos)."""
    dias = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"] if es else ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
    hol = {1: "Año Nuevo", 6: "Reyes (varios países)"} if es else {1: "New Year's Day", 18: "MLK Day"}
    c = "".join(f'<div class="h">{d}</div>' for d in dias) + "<div></div>" * (4 if es else 5)
    c += "".join(f'<div class="d" style="height:24mm">{d}<span class="hol">{hol.get(d, "")}</span></div>' for d in range(1, 32))
    t = "Enero 2027" if es else "January 2027"
    return f'<div class="pg"><h1>{t}</h1><p class="s">{pie}</p><div class="g" style="grid-template-columns:repeat(7,1fr)">{c}</div></div>'


def planner(es):
    T = (lambda a, b: a if es else b)
    p = mes(es, T("Viernes 1: Año Nuevo · marca vencimientos, cumpleaños y vacaciones", "Fri 1: New Year's Day · Mon 18: Martin Luther King Jr. Day"))
    p += (f'<div class="pg"><h1>{T("Metas de enero", "January goals")}</h1><h3>{T("3 prioridades del mes", "Top 3 priorities")}</h3>{lineas(3)}'
          f'<h3>{T("Quiero empezar", "Start")}</h3>{lineas(3)}<h3>{T("Quiero dejar", "Stop")}</h3>{lineas(3)}'
          f'<h3>{T("Meta de dinero del mes", "Money goal")}</h3>{lineas(2)}<h3>{T("Fechas importantes", "Important dates")}</h3>{lineas(5)}</div>')
    sem = [("28/12", "3/1"), ("4/1", "10/1"), ("11/1", "17/1"), ("18/1", "24/1"), ("25/1", "31/1")] if es else \
          [("Dec 28", "Jan 3"), ("Jan 4", "Jan 10"), ("Jan 11", "Jan 17"), ("Jan 18", "Jan 24"), ("Jan 25", "Jan 31")]
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"] if es else ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    for a, b in sem:
        filas = "".join(f'<tr><td style="width:18%"><b>{d}</b></td><td></td><td style="width:22%"></td><td style="width:14%"></td></tr>' for d in dias)
        p += (f'<div class="pg"><h1>{T("Semana", "Week")} {a} – {b}</h1><table><tr><th></th><th>{T("Tareas (máx. 3 importantes)", "To-do (max 3 important)")}</th>'
              f'<th>{T("Comidas", "Meals")}</th><th>{T("Gastos", "Spending")}</th></tr>{filas.replace("<td></td>", "<td style=height:21mm></td>")}</table></div>')
    h = "".join(f'<th style="width:2.6%">{d}</th>' for d in range(1, 32))
    fil = "".join('<tr><td style="width:16%"></td>' + "<td></td>" * 31 + "</tr>" for _ in range(8))
    p += f'<div class="pg"><h1>{T("Hábitos de enero", "January habit tracker")}</h1><table style="font-size:8px"><tr><th>{T("Hábito", "Habit")}</th>{h}</tr>{fil}</table>'
    p += f'<p class="f">tukit.com.ar{T("/planner-enero-2027-para-imprimir/", "/en/january-2027-calendar-printable/")}</p></div>'
    pdf(T("planner-enero-2027.pdf", "january-2027-calendar.pdf"), CSS + p, T("A4", "letter"), "250mm", T("Planner enero 2027", "January 2027 calendar"))


def propositos(es):
    T = (lambda a, b: a if es else b)
    p = (f'<div class="pg"><h1>{T("Propósitos 2027", "New Year’s resolutions 2027")}</h1><p class="s">{T("Escribe todo lo que se te ocurra y rodea solo 3.", "Brain dump everything, then circle just 3.")}</p>'
         + "".join(f'<div class="b" style="height:12mm">{i}.</div>' for i in range(1, 11)) + "</div>")
    blk = "".join(f'<h3>{n}. {T("Meta (con número y fecha)", "Goal (number + deadline)")}</h3>{lineas(1)}<p class="s" style="margin:4px 0">'
                  f'{T("Por qué me importa · Primer paso esta semana · Obstáculo probable → plan B", "Why it matters · First step this week · Likely obstacle → plan B")}</p>{lineas(3)}' for n in (1, 2, 3))
    p += f'<div class="pg"><h1>{T("De propósito a plan", "From resolution to plan")}</h1>{blk}</div>'
    m = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"] if es else ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    tb = f'<table><tr><th style="width:28%">{T("Propósito", "Resolution")}</th>' + "".join(f"<th>{x}</th>" for x in m) + "</tr>" + \
         "".join('<tr><td style="height:16mm"></td>' + "<td></td>" * 12 + "</tr>" for _ in range(3)) + "</table>"
    p += (f'<div class="pg"><h1>{T("Control mensual", "Monthly check-in")}</h1><p class="s">{T("✓ cumplido · ½ a medias · ✗ nada. Revisa el último día de cada mes.", "✓ done · ½ partly · ✗ not yet. Review on the last day of each month.")}</p>{tb}'
          f'<h3>{T("Qué ajusto", "What I’ll adjust")}</h3>{lineas(6)}<p class="f">tukit.com.ar{T("/propositos-ano-nuevo-2027-plantilla/", "/en/new-years-resolutions-2027-template/")}</p></div>')
    pdf(T("propositos-2027.pdf", "new-years-resolutions-2027.pdf"), CSS + p, T("A4", "letter"), "250mm", T("Propósitos 2027", "New Year's resolutions 2027"))


def sobres(es):
    T = (lambda a, b: a if es else b)

    def tablero(mult, tit, sub):
        c = "".join(f'<div class="d" style="height:15mm;text-align:center;font-size:13px">{T("", "$")}{(n * mult):g}</div>' for n in range(1, 101))
        return f'<div class="pg"><h1>{tit}</h1><p class="s">{sub}</p><div class="g" style="grid-template-columns:repeat(10,1fr)">{c}</div><p class="f">tukit.com.ar{T("/reto-100-sobres-ahorro/", "/en/100-envelope-challenge-printable/")}</p></div>'
    if es:
        p = tablero(1, "Reto de los 100 sobres", "Cada sobre vale su número × multiplicador: ______ · Total al terminar: 5.050 × multiplicador = ________ · Meta: ______________")
        p += tablero(0.5, "Reto de los 100 sobres · versión liviana", "Mitad de cada número · total 2.525 × multiplicador")
    else:
        p = tablero(1, "100 Envelope Challenge", "Cross off each envelope as you save it · Total: $5,050 · My goal: ______________")
        p += tablero(0.5, "100 Envelope Challenge · half version", "Half of each number · Total: $2,525")
    pdf(T("reto-100-sobres.pdf", "100-envelope-challenge.pdf"), CSS + p, T("A4", "letter"), "250mm", T("Reto de los 100 sobres", "100 envelope challenge"))


def rueda():
    areas = ["Salud", "Dinero", "Trabajo", "Pareja", "Familia y amigos", "Crecimiento", "Ocio", "Entorno"]
    cx = cy = 190
    s = [f'<svg width="380" height="380" viewBox="0 0 380 380" style="display:block;margin:10px auto">']
    for r in range(1, 11):
        s.append(f'<circle cx="{cx}" cy="{cy}" r="{r*15}" fill="none" stroke="{"#18203a" if r == 10 else "#bbb"}" stroke-width="{2 if r == 10 else 1}"/>')
    for i, a in enumerate(areas):
        ang = -math.pi / 2 + i * math.pi / 4
        x, y = cx + 150 * math.cos(ang), cy + 150 * math.sin(ang)
        s.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="#18203a"/>')
        tx, ty = cx + 172 * math.cos(ang), cy + 172 * math.sin(ang)
        s.append(f'<text x="{tx:.1f}" y="{ty:.1f}" font-size="12" font-weight="700" text-anchor="middle" dominant-baseline="middle">{a}</text>')
    s.append("</svg>")
    p = ('<div class="pg"><h1>Rueda de la vida 2027</h1><p class="s">Puntúa cada área del 1 (centro) al 10 (borde) y une los puntos. Repite en abril, julio y octubre con otro color.</p>'
         + "".join(s) + '<table><tr><th>Área</th><th>Ene</th><th>Abr</th><th>Jul</th><th>Oct</th></tr>' + "".join(f"<tr><td>{a}</td><td></td><td></td><td></td><td></td></tr>" for a in areas) + "</table></div>")
    blk = "".join(f'<h3>Área {n}: ____________ · hoy ___ → en diciembre ___</h3><p class="s" style="margin:2px 0">Qué tendría que pasar para subir 2 puntos · primer paso en enero</p>{lineas(3)}' for n in (1, 2, 3))
    p += f'<div class="pg"><h1>De la rueda a mis metas</h1>{blk}<h3>Lo que ya funciona y quiero cuidar</h3>{lineas(3)}<p class="f">tukit.com.ar/rueda-de-la-vida-plantilla-2027/</p></div>'
    pdf("rueda-de-la-vida-2027.pdf", CSS + p, "A4", "250mm", "Rueda de la vida 2027")


def smart():
    letras = [("S — Specific", "What exactly will I do?"), ("M — Measurable", "What number tells me I'm done?"), ("A — Achievable", "What time and money will it take? Is that realistic?"),
              ("R — Relevant", "Why does this matter to me in 2027?"), ("T — Time-bound", "Deadline:")]
    p = '<div class="pg"><h1>SMART goal worksheet 2027</h1><h3>My goal (first draft)</h3>' + lineas(2) + "".join(f"<h3>{a}</h3><p class=s style='margin:0'>{b}</p>{lineas(2)}" for a, b in letras)
    p += "<h3>Final SMART goal</h3>" + lineas(2) + "</div>"
    q = "".join(f'<h3>Q{i} milestone · by {d}</h3>{lineas(2)}' for i, d in enumerate(["March 31", "June 30", "September 30", "December 31"], 1))
    p += f'<div class="pg"><h1>Quarterly milestones</h1>{q}<h3>Support / resources I need</h3>{lineas(3)}</div>'
    box = "".join(f'<div class="d" style="height:11mm;font-size:10px">W{n}</div>' for n in range(1, 53))
    p += (f'<div class="pg"><h1>Weekly actions &amp; progress</h1><h3>Actions I repeat every week</h3>{lineas(4)}<h3>52-week tracker</h3>'
          f'<div class="g" style="grid-template-columns:repeat(13,1fr)">{box}</div><h3>Notes</h3>{lineas(4)}<p class="f">tukit.com.ar/en/smart-goals-template-2027/</p></div>')
    pdf("smart-goals-2027.pdf", CSS + p, "letter", "250mm", "SMART goals worksheet 2027")


def review():
    m = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    tb = "<table><tr><th style='width:16%'>Month</th><th>Highlight</th><th>Low point</th></tr>" + "".join(f"<tr><td>{x}</td><td style='height:14mm'></td><td></td></tr>" for x in m) + "</table>"
    p = f'<div class="pg"><h1>2026 year in review</h1><p class="s">Go through your calendar and photos month by month.</p>{tb}</div>'
    grupos = {"Wins": ["What am I most proud of in 2026?", "What went better than expected?", "What did I finish?", "What new thing did I try?", "What compliment stuck with me?", "What small win mattered most?"],
              "Lessons": ["What did I learn the hard way?", "What took more time than it deserved?", "What would I redo differently?", "What did I say yes to that I should have declined?", "What advice would I give my January self?", "What surprised me?"],
              "People": ["Who did I enjoy spending time with most?", "Who helped me this year?", "Who do I want to see more in 2027?", "Which relationship needs attention?", "Who did I help?", "Who do I want to thank?"],
              "Health & habits": ["Which habit made the biggest difference?", "What made me feel healthiest?", "What drained my energy?", "How did I sleep?", "What habit do I want to drop?", "What habit do I want to build?"],
              "Work & money": ["What money was well spent?", "What money wasn't worth it?", "What did I save or pay off?", "What did I learn at work?", "What do I want to earn or save in 2027?", "What one word do I want for 2027?"]}
    n, pages, cur = 1, [], ""
    for i, (g, qs) in enumerate(grupos.items()):
        cur += f"<h3>{g}</h3>" + "".join(f'<p class="s" style="margin:6px 0 0">{n + j}. {q}</p><div class="b" style="height:6.5mm"></div>' for j, q in enumerate(qs))
        n += len(qs)
        if i in (1, 4):
            pages.append(cur)
            cur = ""
    p += "".join(f'<div class="pg"><h1>30 reflection questions</h1>{x}</div>' for x in pages)
    snap = "".join(f"<tr><td>{a}</td><td style='height:10mm'></td></tr>" for a in ["Total earned", "Total saved", "Debt paid off", "Net worth in January 2026", "Net worth now", "Biggest expense", "Best purchase"])
    p += (f'<div class="pg"><h1>Money snapshot &amp; carry forward</h1><table><tr><th>2026</th><th>Amount</th></tr>{snap}</table>'
          f'<h3>3 things I’m carrying into 2027</h3>{lineas(3)}<h3>3 things I’m leaving in 2026</h3>{lineas(3)}<h3>My word for 2027</h3>{lineas(1)}<p class="f">tukit.com.ar/en/2026-year-in-review-template/</p></div>')
    pdf("2026-year-in-review.pdf", CSS + p, "letter", "250mm", "2026 year in review")


if __name__ == "__main__":
    for es in (True, False):
        planner(es)
        propositos(es)
        sobres(es)
    rueda()
    smart()
    review()
