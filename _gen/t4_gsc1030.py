"""T4 (ciclo GSC 28d al 29/12/2026, posiciones 10-30; detalle en trafico/gsc-10-30.csv).
Las 260 URLs del sitemap están en medición hasta el 11/01/2027 (ctr-titulos / enlazado-interno / gsc-oportunidades),
así que este módulo NO modifica páginas existentes: sólo crea la URL nueva para el clúster
"calculadora de gastos / calcular gastos mensuales" (hoy rankea la calculadora de pareja, intención distinta).
construir(B): página nueva + sitemap (antes de sitemap()). aplicar(raiz): no-op a propósito (corre después de t96/t97)."""

PATH = "/herramientas/calculadora-de-gastos-mensuales/"
FECHA = "2026-12-29"

CATS = [("vivienda", "Vivienda (alquiler, hipoteca, expensas o cuota de comunidad)", "n"), ("servicios", "Servicios (luz, gas, agua, internet, teléfono)", "n"),
        ("super", "Supermercado y comida", "n"), ("transporte", "Transporte (combustible, transporte público)", "n"),
        ("salud", "Salud y seguros", "n"), ("educacion", "Educación y cuidado de hijos", "n"),
        ("deudas", "Deudas y tarjetas (pago mínimo o cuota)", "a"), ("suscripciones", "Suscripciones y apps", "d"),
        ("ocio", "Salidas, ocio y compras personales", "d"), ("otros", "Otros gastos", "d")]

FAQ = [("¿Cómo calculo mis gastos mensuales?", "Suma todo lo que pagas en un mes típico, agrupado por categoría: vivienda, servicios, comida, transporte, salud, deudas, suscripciones y ocio. Para los gastos anuales (seguros, matrículas, impuestos), divide el total por 12 y súmalo al mes. Luego compara el total con tu ingreso neto."),
       ("¿Qué porcentaje del sueldo debería gastar al mes?", "Una referencia común es la regla 50/30/20: hasta 50 % del ingreso neto en necesidades, 30 % en gustos y al menos 20 % para ahorro o deudas. Si tus gastos superan el 80 % del ingreso, te queda poco margen para imprevistos."),
       ("¿Qué gastos se olvidan al hacer la cuenta?", "Los anuales o irregulares (seguro del auto, regalos, vacaciones, mantenimiento), las suscripciones pequeñas y los gastos hormiga diarios como café, delivery o comisiones bancarias."),
       ("¿La calculadora guarda mis datos?", "No. El cálculo se hace en tu navegador y no se envía ni se guarda nada.")]


def tool_html():
    filas = "".join(f'<label>{n}<input name="{k}" data-g="{g}" type="number" inputmode="decimal" min="0" step="any" placeholder="0"></label>' for k, n, g in CATS)
    return f"""<div class="tool" id="t4gm" data-tool="t4gm"><form autocomplete="off">
<label>Ingreso mensual neto<input name="ingreso" type="number" inputmode="decimal" min="0" step="any" value="1000"><small>Lo que cobras en mano por mes, en tu moneda.</small></label>
<fieldset><legend>Gastos del mes</legend><div class="g2">{filas}</div></fieldset>
<label>Gastos anuales o irregulares (total del año)<input name="anuales" data-g="n" data-anual="1" type="number" inputmode="decimal" min="0" step="any" placeholder="0"><small>Seguros, matrículas, impuestos, regalos: se reparten en 12 meses.</small></label>
</form>
<div class="out" aria-live="polite"><table class="tbl"><tbody>
<tr><td>Total de gastos por mes</td><td class="n"><b data-o="total"></b></td></tr>
<tr><td>Porcentaje de tu ingreso</td><td class="n" data-o="pct"></td></tr>
<tr><td>Te queda por mes</td><td class="n" data-o="queda"></td></tr>
<tr><td>Gastos en un año</td><td class="n" data-o="anio"></td></tr>
<tr><td>Necesidades / gustos / deudas</td><td class="n" data-o="split"></td></tr>
</tbody></table><div class="sub" data-o="msg"></div><p class="note">Cálculo en tu navegador: no guardamos lo que escribes.</p></div></div>
<script>(function(){{var r=document.getElementById("t4gm"),f=r.querySelector("form"),o=function(k){{return r.querySelector('[data-o="'+k+'"]')}};
function m(x){{return Math.round(x).toLocaleString("es")}}
function calc(){{var ing=parseFloat(f.ingreso.value)||0,t=0,g={{n:0,d:0,a:0}};f.querySelectorAll("[data-g]").forEach(function(i){{var v=parseFloat(i.value)||0;if(i.dataset.anual)v=v/12;t+=v;g[i.dataset.g]+=v}});
var p=ing?t/ing*100:0;o("total").textContent=m(t);o("pct").textContent=ing?p.toFixed(1).replace(".",",")+" %":"—";o("queda").textContent=m(ing-t);o("anio").textContent=m(t*12);
o("split").textContent=ing?[g.n,g.d,g.a].map(function(x){{return Math.round(x/ing*100)+" %"}}).join(" / "):"—";
o("msg").textContent=!t?"Completa tus gastos para ver el resultado.":ing-t<0?"Gastas más de lo que ingresa: revisa primero las categorías más grandes.":p>80?"Te queda menos del 20 % para ahorro e imprevistos.":"Te queda "+m(ing-t)+" por mes: si lo apartas el día de cobro, son "+m((ing-t)*12)+" al año."}}
f.addEventListener("input",calc);calc()}})()</script>"""


CUERPO = """<h2>Cómo calcular tus gastos mensuales paso a paso</h2><ol>
<li><b>Junta los comprobantes de un mes típico:</b> resumen de la tarjeta, movimientos del banco y billetera virtual, y los pagos en efectivo que recuerdes.</li>
<li><b>Agrupa por categoría</b> con las mismas de la calculadora: vivienda, servicios, comida, transporte, salud, educación, deudas, suscripciones y ocio.</li>
<li><b>Suma los gastos anuales divididos por 12</b>: seguros, matrículas, impuestos o el mantenimiento del auto también son gastos del mes, aunque se paguen una vez.</li>
<li><b>Compara con tu ingreso neto</b>: la diferencia es lo que puedes ahorrar o destinar a deudas.</li></ol>
<h2>Ejemplo de cálculo de gastos mensuales</h2><p>Una persona con un ingreso neto de 1.000 (en cualquier moneda):</p>
<table><thead><tr><th>Categoría</th><th class=n>Por mes</th><th class=n>% del ingreso</th></tr></thead><tbody>
<tr><td>Vivienda</td><td class=n>300</td><td class=n>30 %</td></tr><tr><td>Servicios</td><td class=n>70</td><td class=n>7 %</td></tr>
<tr><td>Supermercado</td><td class=n>180</td><td class=n>18 %</td></tr><tr><td>Transporte</td><td class=n>60</td><td class=n>6 %</td></tr>
<tr><td>Suscripciones y ocio</td><td class=n>120</td><td class=n>12 %</td></tr><tr><td>Seguro anual de 240 ÷ 12</td><td class=n>20</td><td class=n>2 %</td></tr>
<tr><td><b>Total</b></td><td class=n><b>750</b></td><td class=n><b>75 %</b></td></tr></tbody></table>
<p>Le quedan 250 por mes (3.000 al año) para ahorro o deudas: un 25 %, por encima del 20 % que sugiere la regla 50/30/20.</p>
<h2>Calculadora de gastos vs. planilla de gastos</h2><p>La calculadora sirve para una foto rápida del mes. Para registrar gasto por gasto y ver la evolución de todo el año, usa una
<a href="/plantilla-gastos-mensuales-excel-gratis/">plantilla de gastos mensuales en Excel gratis</a> o el <a href="/plantilla-registro-gastos-diarios-excel/">registro de gastos diarios</a>.
Si quieres repartir tu ingreso por porcentajes, prueba la <a href="/herramientas/calculadora-regla-50-30-20/">calculadora de la regla 50/30/20</a>; para gastos compartidos en pareja, la <a href="/herramientas/calculadora-gastos-en-pareja/">calculadora de gastos en pareja</a>.</p>"""


def construir(B):
    U = B.I.UI["es"]
    h1 = "Calculadora de gastos mensuales"
    title = "Calculadora de gastos mensuales gratis: cuánto gastas al mes"
    desc = "Calculadora de gastos mensuales gratis: suma tus gastos por categoría, ve qué porcentaje de tu ingreso usan, cuánto te queda y cuánto gastas al año. Sin registro."
    sch = [{"@context": "https://schema.org", "@type": "WebApplication", "name": h1, "description": desc, "url": B.SITE + PATH,
            "applicationCategory": "FinanceApplication", "operatingSystem": "Any", "inLanguage": "es", "isAccessibleForFree": True,
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "dateModified": FECHA, "publisher": {"@type": "Organization", "name": B.MARCA}},
           B.crumbs_ld([(B.MARCA, "/"), (U["tools_name"], U["tools_path"]), (h1, PATH)]), B.faq_ld(FAQ)]
    h = B.head("es", title, desc, PATH, "og-presupuesto.jpg", "t-fin", sch, {"es": PATH}, tools_css=True)
    h += B.header("es", {"es": PATH})
    h += f"""<main>
<section class="tool-hero"><div class="wrap"><div class="crumbs"><a href="/">{U['home_name']}</a> › <a href="{U['tools_path']}">{U['tools_name']}</a></div>
<h1>{h1}</h1><p class="lead">Escribe tu ingreso y tus gastos del mes por categoría: ves al instante el total, qué porcentaje de tu sueldo se va en gastos, cuánto te queda y cuánto gastas en un año.</p>
<p class="meta">Revisado el 29 de diciembre de 2026</p></div></section>
<section class="tool-sec"><div class="wrap">{tool_html()}</div></section>
<section><div class="wrap"><article class="art" style="padding-top:0">{CUERPO}
<h2>{U['k_faq']}</h2><div class="faq">{B.faq_html(FAQ)}</div></article></div></section>
</main>"""
    h += B.footer("es", tools_js=True)
    B.URLS.append((PATH, "0.8", {"es": PATH}))
    return [B.write(PATH, h)]


def aplicar(raiz):
    """Corre después de t96/t97. No toca páginas existentes (todas en medición hasta el 11/01/2027)."""
    return None
