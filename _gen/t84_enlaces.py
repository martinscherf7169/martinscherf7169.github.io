"""T84 (29/12/2026): activos enlazables para conseguir backlinks. Solo páginas NUEVAS (no toca páginas en medición hasta 11/01/2027).
1) Calculadoras insertables (iframe liviano, noindex) + páginas con el código: /insertar-calculadoras/ y /en/embed-calculators/.
   El código para copiar incluye, FUERA del iframe, un enlace visible 'Calculadora de Tukit' a la página de la herramienta.
2) Estudios citables: /estudio-costo-despido-argentina-2027/ (art. 245 LCT según Ley 27.802) y
   /estudio-comisiones-mercado-libre-2027/ + /en/mercado-libre-fees-by-country-2027/ (solo datos ya verificados en el sitio).
   Tablas descargables en /descargas/*.csv, gráficos SVG inline, metodología, fuentes y bloque 'Cómo citar este estudio'.
Se engancha en build.py con una línea; agrega las URLs al sitemap."""
import csv
import html
import io
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from dinero_vida import CALC as DV_CALC, CALC_JS as DV_JS  # noqa: E402  misma lógica que /calculadora-indemnizacion-despido-argentina-2027/

E = html.escape
FECHA = "2026-12-29"
SITE = "https://tukit.com.ar"
INFOLEG = "https://servicios.infoleg.gob.ar/infolegInternet/anexos/25000-29999/25552/texact.htm"
BORA = "https://www.boletinoficial.gob.ar/"
ML_AR = "https://www.mercadolibre.com.ar/ayuda/870"
ML_MX = "https://www.mercadolibre.com.mx/ayuda/870"

# ------------------------------------------------------------------ 1) widgets insertables
WCSS = """*{box-sizing:border-box}body{margin:0;font:15px/1.45 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:#18203a;background:#fff}
.w{padding:14px 16px}h1{font-size:17px;margin:0 0 10px}form{display:grid;gap:9px}label{display:grid;gap:3px;font-size:13px;font-weight:600}
input,select{font:inherit;padding:8px 10px;border:1px solid #c9cfdb;border-radius:8px;width:100%}.out{margin-top:12px;padding:12px;background:#f3f6fb;border-radius:10px}
.res{font-size:24px;font-weight:800;color:#0f766e}.row{display:flex;justify-content:space-between;gap:10px;font-size:13px;padding:3px 0;border-top:1px solid #e3e7ef}
.brand{margin-top:12px;font-size:12px;text-align:right}.brand a{color:#0f766e;font-weight:700;text-decoration:none}.tool{display:block}
.pj{display:grid;grid-template-columns:1fr 1fr;gap:9px}"""


def _w_ahorro(lang):
    es = lang == "es"
    L = lambda a, b: a if es else b
    return f"""<form oninput="c()"><label>{L('Meta de ahorro', 'Savings goal')}<input name="g" type="number" min="0" step="any" value="{L('1000000', '10000')}"></label>
<label>{L('Lo que ya tienes ahorrado', 'Already saved')}<input name="a" type="number" min="0" step="any" value="{L('100000', '1000')}"></label>
<label>{L('Plazo (meses)', 'Time frame (months)')}<input name="n" type="number" min="1" step="1" value="12"></label>
<label>{L('Interés anual (%) — opcional', 'Annual interest (%) — optional')}<input name="r" type="number" min="0" step="any" value="0"></label></form>
<div class="out" aria-live="polite"><div>{L('Necesitas ahorrar por mes', 'You need to save per month')}</div><div class="res" id="m"></div>
<div class="row"><span>{L('Total que aportas', 'Total you deposit')}</span><b id="t"></b></div><div class="row"><span>{L('Intereses ganados', 'Interest earned')}</span><b id="i"></b></div></div>
<script>var f=document.forms[0];function c(){{var g=+f.g.value||0,a=+f.a.value||0,n=Math.max(1,Math.round(+f.n.value||1)),i=(+f.r.value||0)/1200,m;
if(!i)m=Math.max(0,(g-a)/n);else{{var q=Math.pow(1+i,n);m=Math.max(0,(g-a*q)*i/(q-1))}}var F=function(v){{return '$'+Math.round(v).toLocaleString('{L('es-AR', 'en-US')}')}};
document.getElementById('m').textContent=F(m);document.getElementById('t').textContent=F(m*n);document.getElementById('i').textContent=F(Math.max(0,g-a-m*n))}}c()</script>"""


def _w_pareja(lang):
    es = lang == "es"
    L = lambda a, b: a if es else b
    return f"""<form oninput="c()"><div class="pj"><label>{L('Ingreso persona 1', 'Partner 1 income')}<input name="a" type="number" min="0" step="any" value="{L('1500000', '5000')}"></label>
<label>{L('Ingreso persona 2', 'Partner 2 income')}<input name="b" type="number" min="0" step="any" value="{L('900000', '3000')}"></label></div>
<label>{L('Gastos comunes del mes (alquiler, comida, servicios…)', 'Shared monthly expenses (rent, food, bills…)')}<input name="g" type="number" min="0" step="any" value="{L('1000000', '3200')}"></label>
<label>{L('Cómo dividir', 'How to split')}<select name="m"><option value="p">{L('Proporcional al ingreso', 'Proportional to income')}</option><option value="h">50/50</option></select></label></form>
<div class="out" aria-live="polite"><div>{L('Persona 1 / Persona 2 ponen', 'Partner 1 / Partner 2 pay')}</div><div class="res" id="r"></div>
<div class="row"><span>{L('% del ingreso de cada uno', '% of each income')}</span><b id="p"></b></div><div class="row"><span>{L('Les queda a cada uno', 'Left for each')}</span><b id="q"></b></div></div>
<script>var f=document.forms[0];function c(){{var a=+f.a.value||0,b=+f.b.value||0,g=+f.g.value||0,s=f.m.value=='h'||a+b==0?.5:a/(a+b),A=g*s,B=g-A,
F=function(v){{return '$'+Math.round(v).toLocaleString('{L('es-AR', 'en-US')}')}},P=function(x,y){{return y?Math.round(x/y*100)+'%':'—'}};
document.getElementById('r').textContent=F(A)+' / '+F(B);document.getElementById('p').textContent=P(A,a)+' / '+P(B,b);document.getElementById('q').textContent=F(a-A)+' / '+F(b-B)}}c()</script>"""


def _w_despido(lang):
    return DV_CALC + DV_JS.replace("document.addEventListener('DOMContentLoaded',function(){", "(function(){").replace("f._c=0}})</script>", "f._c=0}})()</script>")


WIDGETS = [
    dict(id="ahorro", lang="es", path="/embed/calculadora-ahorro/", h=520, tool="/herramientas/calculadora-de-ahorro/",
         t="Calculadora de ahorro", d="Cuánto ahorrar por mes para llegar a tu meta, con interés opcional.", f=_w_ahorro),
    dict(id="despido", lang="es", path="/embed/calculadora-indemnizacion-despido/", h=980, tool="/calculadora-indemnizacion-despido-argentina-2027/",
         t="Calculadora de indemnización por despido (Argentina 2027)", d="Art. 245 LCT con tope, preaviso, integración, SAC y vacaciones. Estimación bruta.", f=_w_despido),
    dict(id="pareja", lang="es", path="/embed/calculadora-gastos-pareja/", h=560, tool="/herramientas/calculadora-gastos-en-pareja/",
         t="Calculadora de gastos en pareja", d="Divide los gastos comunes en forma proporcional al ingreso o 50/50.", f=_w_pareja),
    dict(id="savings", lang="en", path="/en/embed/savings-calculator/", h=520, tool="/en/tools/savings-goal-calculator/",
         t="Savings goal calculator", d="How much to save each month to reach your goal, with optional interest.", f=_w_ahorro),
    dict(id="split", lang="en", path="/en/embed/split-expenses-calculator/", h=560, tool="/en/tools/split-expenses-couple-calculator/",
         t="Split expenses calculator for couples", d="Split shared bills proportionally to income or 50/50.", f=_w_pareja),
]


def widget_html(w):
    es = w["lang"] == "es"
    marca = "Calculadora de Tukit" if es else "Calculator by Tukit"
    return f"""<!doctype html><html lang="{w['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(w['t'])} | Tukit</title><meta name="robots" content="noindex,follow"><link rel="canonical" href="{SITE}{w['tool']}"><style>{WCSS}</style>
<script data-goatcounter="https://planisheets.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script></head>
<body><div class="w"><h1>{E(w['t'])}</h1>{w['f'](w['lang'])}
<p class="brand"><a href="{SITE}{w['tool']}?utm_source=embed&amp;utm_medium=iframe" target="_blank" rel="noopener">{marca}</a> · <a href="{SITE}/{'' if es else 'en/'}" target="_blank" rel="noopener">tukit.com.ar</a></p></div></body></html>
"""


def snippet(w):
    es = w["lang"] == "es"
    marca = "Calculadora de Tukit" if es else "Calculator by Tukit"
    pre = f"{w['t']}: " if es else f"{w['t']}: "
    return (f'<iframe src="{SITE}{w["path"]}" title="{E(w["t"])}" width="100%" height="{w["h"]}" loading="lazy" '
            f'style="border:1px solid #dde2ea;border-radius:12px;max-width:560px"></iframe>\n'
            f'<p style="font-size:13px;margin:4px 0 0">{E(pre)}<a href="{SITE}{w["tool"]}">{marca}</a></p>')


EMB = {"es": dict(path="/insertar-calculadoras/", title="Calculadoras gratis para insertar en tu web o blog | Tukit",
                  h1="Calculadoras gratis para insertar en tu web",
                  desc="Inserta gratis en tu sitio la calculadora de ahorro, la de indemnización por despido (Argentina) o la de gastos en pareja: copia el código, sin registro ni publicidad.",
                  lead="Si escribes sobre finanzas personales, trabajo o vida en pareja, puedes sumar una de nuestras calculadoras a tu artículo. Es gratis, no tiene publicidad, no usa cookies de seguimiento y se calcula en el navegador de tu lector.",
                  como="<h2>Cómo insertarla</h2><ol><li>Elige la calculadora y mira la vista previa.</li><li>Copia el código completo (incluye el enlace de crédito debajo del recuadro).</li><li>Pégalo en tu página en modo HTML (WordPress: bloque «HTML personalizado»; Blogger: vista HTML; Wix/Squarespace: bloque «Embed»).</li></ol>",
                  cond="<h2>Condiciones de uso</h2><p>Puedes usarlas gratis en cualquier sitio, también comercial. Solo te pedimos que mantengas el enlace de crédito «Calculadora de Tukit» visible debajo de la calculadora. Si necesitas otro tamaño, cambia el valor de <code>height</code>. Para dudas o una versión adaptada, escríbenos desde <a href=\"/acerca/\">Acerca de tukit</a>.</p>",
                  copiar="Copiar código", ok="¡Copiado!", prev="Vista previa", alt="/en/embed-calculators/"),
       "en": dict(path="/en/embed-calculators/", title="Free Calculators to Embed on Your Website or Blog | Tukit",
                  h1="Free calculators to embed on your site",
                  desc="Embed a free savings goal calculator or a split-expenses-for-couples calculator on your website: copy the code, no sign-up, no ads.",
                  lead="If you write about personal finance or money in relationships, you can add one of our calculators to your article. It's free, ad-free, uses no tracking cookies, and runs in your reader's browser.",
                  como="<h2>How to embed</h2><ol><li>Pick a calculator and check the preview.</li><li>Copy the whole code (it includes the credit link under the box).</li><li>Paste it into your page in HTML mode (WordPress: “Custom HTML” block; Wix/Squarespace: “Embed” block).</li></ol>",
                  cond="<h2>Terms of use</h2><p>Free to use on any site, including commercial ones. We only ask that you keep the “Calculator by Tukit” credit link visible under the calculator. Change <code>height</code> if you need a different size. Questions or a custom version: contact us via <a href=\"/en/about/\">About tukit</a>.</p>",
                  copiar="Copy code", ok="Copied!", prev="Preview", alt="/insertar-calculadoras/")}


def embed_page(B, lang):
    T = EMB[lang]
    alt = {"es": EMB["es"]["path"], "en": EMB["en"]["path"]}
    bloques = ""
    for w in WIDGETS:
        if w["lang"] != lang:
            continue
        bloques += f"""<h2>{E(w['t'])}</h2><p>{E(w['d'])} <a href="{w['tool']}">{'Ver la versión completa' if lang == 'es' else 'See the full version'}</a>.</p>
<p><b>{T['prev']}</b></p><iframe src="{w['path']}" title="{E(w['t'])}" width="100%" height="{w['h']}" loading="lazy" style="border:1px solid #dde2ea;border-radius:12px;max-width:560px"></iframe>
<textarea readonly rows="5" style="width:100%;font:12px/1.4 monospace;margin-top:8px" onclick="this.select()">{E(snippet(w))}</textarea>
<button class="btn" type="button" onclick="var t=this.previousElementSibling;t.select();navigator.clipboard&&navigator.clipboard.writeText(t.value);this.textContent='{T['ok']}'">{T['copiar']}</button>"""
    if lang == "en":
        bloques += '<p>Writing in Spanish? There is also an <a href="/insertar-calculadoras/">Argentina severance pay calculator</a> to embed.</p>'
    sch = [{"@context": "https://schema.org", "@type": "WebPage", "name": T["h1"], "description": T["desc"], "inLanguage": lang, "url": SITE + T["path"]},
           B.crumbs_ld([(B.MARCA, "/" if lang == "es" else "/en/"), (T["h1"], T["path"])])]
    h = B.head(lang, T["title"], T["desc"], T["path"], B.P["presupuesto"]["og"], "", sch, alt, tools_css=True) + B.header(lang, alt)
    h += f"""<main><section><div class="wrap" style="max-width:820px"><article class="art"><h1>{T['h1']}</h1><p class="lead">{T['lead']}</p>{T['como']}{bloques}{T['cond']}</article></div></section></main>"""
    h += B.footer(lang)
    B.URLS.append((T["path"], "0.6", alt))
    return B.write(T["path"], h)


# ------------------------------------------------------------------ 2) estudios
def svg_barras(filas, fmt, color="#0f766e", ancho=640, alto_barra=26, titulo=""):
    """filas = [(etiqueta, valor)] -> barras horizontales SVG accesibles."""
    mx = max(v for _, v in filas) or 1
    izq, h = 190, len(filas) * (alto_barra + 8) + 30
    s = [f'<svg viewBox="0 0 {ancho} {h}" role="img" aria-label="{E(titulo)}" style="width:100%;max-width:{ancho}px;height:auto;font:12px system-ui,sans-serif">']
    for i, (et, v) in enumerate(filas):
        y = 10 + i * (alto_barra + 8)
        w = (ancho - izq - 110) * v / mx
        s.append(f'<text x="{izq - 8}" y="{y + alto_barra * .68}" text-anchor="end" fill="#18203a">{E(et)}</text>'
                 f'<rect x="{izq}" y="{y}" width="{w:.1f}" height="{alto_barra}" rx="4" fill="{color}"/>'
                 f'<text x="{izq + w + 6:.1f}" y="{y + alto_barra * .68}" fill="#18203a" font-weight="700">{E(fmt(v))}</text>')
    s.append("</svg>")
    return "".join(s)


def svg_rangos(filas, ancho=640, titulo=""):
    """filas = [(etiqueta, min, max)] en %, eje 0-25 %."""
    izq, esc, h = 190, (ancho - 190 - 30) / 25, len(filas) * 40 + 40
    s = [f'<svg viewBox="0 0 {ancho} {h}" role="img" aria-label="{E(titulo)}" style="width:100%;max-width:{ancho}px;height:auto;font:12px system-ui,sans-serif">']
    for t in range(0, 26, 5):
        x = izq + t * esc
        s.append(f'<line x1="{x:.1f}" y1="5" x2="{x:.1f}" y2="{h - 25}" stroke="#e3e7ef"/><text x="{x:.1f}" y="{h - 8}" text-anchor="middle" fill="#5b6478">{t} %</text>')
    for i, (et, a, b) in enumerate(filas):
        y = 12 + i * 40
        s.append(f'<text x="{izq - 8}" y="{y + 15}" text-anchor="end" fill="#18203a">{E(et)}</text>'
                 f'<rect x="{izq + a * esc:.1f}" y="{y}" width="{(b - a) * esc:.1f}" height="22" rx="4" fill="#0f766e" opacity=".85"/>'
                 f'<text x="{izq + b * esc + 5:.1f}" y="{y + 15}" fill="#18203a" font-weight="700">{str(a).replace(".", ",")}–{str(b).replace(".", ",")} %</text>')
    s.append("</svg>")
    return "".join(s)


def money(v):
    return "$ " + f"{round(v):,}".replace(",", ".")


def tabla(cab, filas):
    return ('<div style="overflow-x:auto"><table><thead><tr>' + "".join(f"<th>{c}</th>" for c in cab) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in f) + "</tr>" for f in filas) + "</tbody></table></div>")


def escribir_csv(raiz, nombre, cab, filas):
    buf = io.StringIO()
    csv.writer(buf).writerows([cab] + filas)
    p = os.path.join(raiz, "descargas", nombre)
    open(p, "w", encoding="utf-8-sig", newline="").write(buf.getvalue())
    return f"/descargas/{nombre}"


def citar(lang, titulo, path):
    url = SITE + path
    if lang == "es":
        return f"""<h2>Cómo citar este estudio</h2><p>Puedes usar los datos, tablas y gráficos de este estudio citando la fuente con un enlace:</p>
<blockquote><p>Tukit (2026). <i>{E(titulo)}</i>. tukit.com.ar. Recuperado de <a href="{path}">{url}</a></p></blockquote>
<p>Código HTML para pegar:</p><textarea readonly rows="3" style="width:100%;font:12px/1.4 monospace" onclick="this.select()">Fuente: &lt;a href="{url}"&gt;{E(titulo)} (Tukit)&lt;/a&gt;</textarea>
<p style="font-size:.85rem">Para consultas de prensa o datos adicionales, escríbenos desde <a href="/acerca/">Acerca de tukit</a>.</p>"""
    return f"""<h2>How to cite this study</h2><p>You're welcome to use the data, tables and charts from this study as long as you credit the source with a link:</p>
<blockquote><p>Tukit (2026). <i>{E(titulo)}</i>. tukit.com.ar. Retrieved from <a href="{path}">{url}</a></p></blockquote>
<p>HTML to paste:</p><textarea readonly rows="3" style="width:100%;font:12px/1.4 monospace" onclick="this.select()">Source: &lt;a href="{url}"&gt;{E(titulo)} (Tukit)&lt;/a&gt;</textarea>
<p style="font-size:.85rem">Press enquiries or extra data: contact us via <a href="/en/about/">About tukit</a>.</p>"""


# --- estudio despido: cálculo con el art. 245 LCT vigente (Ley 27.802) y arts. 231/232 (preaviso)
SUELDOS = [800_000, 1_200_000, 2_000_000, 3_500_000]
ANTIG = [(1, 0), (2, 4), (5, 0), (6, 0), (10, 0), (20, 0)]  # (años, meses)


def anios_245(y, m):
    return max(1, y + (1 if m > 3 else 0))


def preaviso_meses(y, m):
    return 2 if (y > 5 or (y == 5 and m > 0)) else 1


def despido_datos():
    filas = []
    for s in SUELDOS:
        for y, m in ANTIG:
            a = anios_245(y, m)
            ind = a * s
            pm = preaviso_meses(y, m)
            pre = pm * s * 13 / 12
            filas.append((s, y, m, a, ind, pm, pre, ind + pre))
    return filas


def antig_txt(y, m):
    return f"{y} año{'s' if y != 1 else ''}" + (f" y {m} meses" if m else "")


def estudio_despido(B):
    path = "/estudio-costo-despido-argentina-2027/"
    titulo = "Cuánto cuesta un despido en Argentina en 2027: ejemplos por sueldo y antigüedad (art. 245 LCT)"
    desc = "Estudio con ejemplos de indemnización por despido sin causa en Argentina 2027 por sueldo y antigüedad, según el art. 245 LCT vigente (Ley 27.802): tabla descargable, gráficos y metodología."
    D = despido_datos()
    cab = ["Sueldo bruto mensual", "Antigüedad", "Sueldos art. 245", "Indemnización art. 245", "Preaviso + SAC", "Total art. 245 + preaviso"]
    filas = [(money(s), antig_txt(y, m), a, money(ind), f"{money(pre)} ({pm} {'meses' if pm > 1 else 'mes'})", f"<b>{money(t)}</b>") for s, y, m, a, ind, pm, pre, t in D]
    csvp = escribir_csv(B.RAIZ, "estudio-costo-despido-argentina-2027.csv",
                        ["sueldo_bruto_mensual_ars", "antiguedad_anios", "antiguedad_meses", "sueldos_art245", "indemnizacion_art245_ars", "meses_preaviso", "preaviso_con_sac_ars", "total_ars"],
                        [[s, y, m, a, round(ind), pm, round(pre), round(t)] for s, y, m, a, ind, pm, pre, t in D])
    s0 = 1_200_000
    Ds = [x for x in D if x[0] == s0]
    g1 = svg_barras([(antig_txt(y, m), t) for s, y, m, a, ind, pm, pre, t in D if s == s0], money,
                    titulo=f"Total art. 245 + preaviso con sueldo de {money(s0)} según antigüedad")
    g2 = svg_barras([(money(s), t) for s, y, m, a, ind, pm, pre, t in D if (y, m) == (10, 0)], money, color="#1d4ed8",
                    titulo="Total art. 245 + preaviso con 10 años de antigüedad según sueldo")
    # ejemplo de tope: CCT promedio $ 600.000 -> tope 3x = $ 1.800.000; piso 67 % de $ 3.500.000 = $ 2.345.000
    cct, s_t = 600_000, 3_500_000
    base_t = min(s_t, max(3 * cct, 0.67 * s_t))
    cuerpo = f"""<p><b>Resumen:</b> con el texto vigente del art. 245 de la Ley de Contrato de Trabajo, un despido sin causa cuesta como mínimo un sueldo por cada año de antigüedad (o fracción mayor de 3 meses), más uno o dos sueldos de preaviso si no se dio por escrito. Para un sueldo bruto de {money(s0)}, el total de esos dos rubros va de {money(Ds[0][7])} con 1 año de antigüedad a {money(Ds[-1][7])} con 20 años.</p>
<h2>Indemnización según antigüedad (sueldo de {money(s0)})</h2>{g1}
<h2>Indemnización con 10 años de antigüedad según sueldo</h2>{g2}
<h2>Tabla completa</h2><p>Montos brutos en pesos. <a href="{csvp}" download>Descargar la tabla en CSV</a> (abre en Excel y Google Sheets).</p>{tabla(cab, filas)}
<h2>Metodología</h2><ul>
<li><b>Indemnización por antigüedad (art. 245 LCT):</b> mejor remuneración mensual, normal y habitual del último año × años de servicio, contando como año toda fracción mayor de 3 meses. Mínimo: 1 sueldo. Por eso 2 años y 4 meses equivalen a 3 sueldos.</li>
<li><b>Preaviso omitido (arts. 231 y 232 LCT):</b> 1 mes con hasta 5 años de antigüedad y 2 meses con más de 5 años, con su SAC (× 13/12).</li>
<li><b>Supuestos:</b> despido sin causa y sin preaviso el último día del mes (por eso no hay integración del mes de despido), trabajador fuera del período de prueba y sin tope de convenio. Los sueldos son ejemplos ilustrativos, no salarios de una actividad en particular.</li>
<li><b>No incluye:</b> días trabajados del mes, SAC proporcional y vacaciones no gozadas (dependen de la fecha exacta), indemnizaciones agravadas (embarazo, matrimonio, representación gremial) ni fondos de cese pactados por convenio.</li></ul>
<h2>El tope del convenio y el piso del 67 %</h2><p>El art. 245 limita la base a 3 veces el promedio de remuneraciones del convenio colectivo, pero el texto vigente fija que esa base no puede ser menor al 67 % de la remuneración del trabajador. Ejemplo: con un promedio de convenio de {money(cct)} el tope sería {money(3 * cct)}; para un sueldo de {money(s_t)} el 67 % es {money(0.67 * s_t)}, así que la base que se aplica es <b>{money(base_t)}</b> por año (y no {money(3 * cct)}).</p>
<h2>Haz el cálculo con tus datos</h2><p>Para tu caso, con fechas exactas, SAC y vacaciones, usa la <a href="/calculadora-indemnizacion-despido-argentina-2027/">calculadora de indemnización por despido 2027</a>. También puedes <a href="/insertar-calculadoras/">insertarla gratis en tu web</a>.</p>
<h2>Fuentes</h2><ul><li>Ley de Contrato de Trabajo N.º 20.744, texto actualizado en <a href="{INFOLEG}" rel="noopener">Infoleg</a> (arts. 231, 232, 233 y 245).</li>
<li>Ley 27.802, publicada en el <a href="{BORA}" rel="noopener">Boletín Oficial</a> el 6/3/2026 (redacción vigente del art. 245).</li>
<li>Período de prueba de 6 meses: art. 92 bis LCT (Ley 27.742).</li></ul>
<p style="font-size:.85rem"><b>Aviso:</b> información general, no es asesoramiento legal. Convenios, adicionales y fallos judiciales pueden cambiar los montos. Revisado el 29/12/2026.</p>
{citar('es', titulo, path)}"""
    return _pagina_estudio(B, "es", path, titulo, desc, cuerpo, {"es": path}, csvp, "Indemnización por despido en Argentina 2027")


# --- estudio Mercado Libre: solo datos verificados en ayuda oficial y ya publicados en el sitio
ML_FILAS = [  # país, tipo, min, max, fuente, fecha
    ("Argentina", "Cargo por vender (según categoría y provincia)", 10.40, 17.75, ML_AR, "27/12/2026"),
    ("México", "Publicación Clásica", 3.0, 17.0, ML_MX, "16/12/2026"),
    ("México", "Publicación Premium", 7.5, 21.5, ML_MX, "16/12/2026"),
]
ML_SIN = ["Brasil", "Chile", "Colombia", "Perú", "Uruguay"]
AR_CUOTAS = [("3 cuotas", 8.5), ("6 cuotas", 12.9), ("9 cuotas", 17.3), ("12 cuotas", 20.8)]
AR_FIJO = [("Hasta $ 14.999", 1330), ("$ 15.000 a $ 23.999", 2740), ("$ 24.000 a $ 32.999", 3320)]

ML_TXT = {
    "es": dict(path="/estudio-comisiones-mercado-libre-2027/", titulo="Comisiones de Mercado Libre 2027 por país: estudio con datos oficiales",
               desc="Estudio de las comisiones de Mercado Libre 2027 por país con fuentes oficiales: Argentina y México verificados, rangos por tipo de publicación, cuotas y costos fijos. Tabla descargable.",
               pais="País", tipo="Tipo de cargo", rango="Comisión", fuente="Fuente", fecha="Revisado", nd="Sin dato verificado",
               ndp="No encontramos una fuente oficial pública con todas las tarifas o los datos eran contradictorios: no publicamos un número."),
    "en": dict(path="/en/mercado-libre-fees-by-country-2027/", titulo="Mercado Libre Fees by Country 2027: A Study Based on Official Data",
               desc="Mercado Libre seller fees by country for 2027 from official help pages: Argentina and Mexico verified, ranges by listing type, installment and fixed fees. Downloadable table.",
               pais="Country", tipo="Fee type", rango="Commission", fuente="Source", fecha="Checked", nd="No verified data",
               ndp="We couldn't find a public official source with every fee, or sources contradicted each other, so we don't publish a number."),
}
EN_TIPO = {"Cargo por vender (según categoría y provincia)": "Selling fee (by category and province)", "Publicación Clásica": "Clásica listing", "Publicación Premium": "Premium listing"}
EN_PAIS = {"Argentina": "Argentina", "México": "Mexico", "Brasil": "Brazil", "Chile": "Chile", "Colombia": "Colombia", "Perú": "Peru", "Uruguay": "Uruguay"}


def pct(v, lang):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return (s.replace(".", ",") if lang == "es" else s) + " %"


def estudio_ml(B, lang, csvp):
    T = ML_TXT[lang]
    es = lang == "es"
    alt = {"es": ML_TXT["es"]["path"], "en": ML_TXT["en"]["path"]}
    tp = (lambda x: x) if es else (lambda x: EN_TIPO[x])
    pp = (lambda x: x) if es else (lambda x: EN_PAIS[x])
    filas = [(pp(p), tp(t), f"{pct(a, lang)} – {pct(b, lang)}", f'<a href="{u}" rel="noopener">{u.split("//")[1]}</a>', f) for p, t, a, b, u, f in ML_FILAS]
    filas += [(pp(p), "—", T["nd"], "—", "—") for p in ML_SIN]
    graf = svg_rangos([(f"{pp(p)} · {tp(t).split(' (')[0]}", a, b) for p, t, a, b, *_ in ML_FILAS],
                      titulo="Rango de comisión de Mercado Libre por país y tipo de publicación" if es else "Mercado Libre commission range by country and listing type")
    gc = svg_barras([(n if es else n.replace("cuotas", "installments"), v) for n, v in AR_CUOTAS], lambda v: pct(v, lang), color="#1d4ed8",
                    titulo="Costo por ofrecer cuotas sin interés en Argentina" if es else "Cost of offering interest-free installments in Argentina")
    fijo = tabla(["Precio del producto" if es else "Item price (ARS)", "Costo fijo por unidad" if es else "Fixed fee per unit"],
                 [(r if es else r.replace("Hasta", "Up to").replace(" a ", " to "), money(v)) for r, v in AR_FIJO])
    if es:
        cuerpo = f"""<p><b>Resumen:</b> Mercado Libre no cobra una comisión única. En <b>Argentina</b> el cargo por vender va de 10,40 % a 17,75 % según categoría y provincia; en <b>México</b>, de 3 % a 17 % en publicaciones Clásicas y de 7,5 % a 21,5 % en Premium. Para Brasil, Chile, Colombia, Perú y Uruguay no publicamos cifras porque no pudimos verificarlas por completo en fuentes oficiales.</p>
<h2>Rango de comisión por país</h2>{graf}
<h2>Tabla por país</h2><p><a href="{csvp}" download>Descargar la tabla en CSV</a>.</p>{tabla([T['pais'], T['tipo'], T['rango'], T['fuente'], T['fecha']], filas)}
<p style="font-size:.85rem"><b>{T['nd']}:</b> {T['ndp']}</p>
<h2>Argentina: costo de las cuotas sin interés</h2>{gc}<p>Se suma al cargo por vender solo si ofreces cuotas sin interés.</p>
<h2>Argentina: costo fijo por unidad</h2>{fijo}<p>Solo para productos de menos de $ 33.000; desde ese precio no se paga, pero el envío gratis pasa a ser obligatorio.</p>
<h2>Metodología</h2><ul><li>Fuentes: únicamente las páginas públicas de ayuda de Mercado Libre de cada país (enlazadas en la tabla), revisadas en las fechas indicadas.</li>
<li>Publicamos rangos porque el porcentaje exacto depende de la categoría y solo se ve en el simulador de costos de cada cuenta de vendedor.</li>
<li>Un país se suma solo cuando podemos verificar sus tarifas en la ayuda oficial. No estimamos ni completamos datos faltantes.</li>
<li>No incluye envíos, impuestos ni retenciones (IVA, Ingresos Brutos, ISR), que dependen de cada vendedor.</li></ul>
<h2>Calcula tu caso</h2><p>Con la <a href="/herramientas/calculadora-costos-mercado-libre/">calculadora de costos de Mercado Libre</a> (Argentina y México) ves cuánto te queda por venta. Más detalle de Argentina en <a href="/cuanto-cobra-mercado-libre-por-vender-2027/">cuánto cobra Mercado Libre por vender en 2027</a>.</p>
<p style="font-size:.85rem">Mercado Libre es marca de su titular; este estudio no tiene relación con la empresa.</p>
{citar('es', T['titulo'], T['path'])}"""
    else:
        cuerpo = f"""<p><b>Summary:</b> Mercado Libre doesn't charge one flat commission. In <b>Argentina</b> the selling fee ranges from 10.4% to 17.75% depending on category and province; in <b>Mexico</b>, from 3% to 17% for Clásica listings and 7.5% to 21.5% for Premium. For Brazil, Chile, Colombia, Peru and Uruguay we don't publish figures because we couldn't fully verify them in official sources.</p>
<h2>Commission range by country</h2>{graf}
<h2>Table by country</h2><p><a href="{csvp}" download>Download the table as CSV</a>.</p>{tabla([T['pais'], T['tipo'], T['rango'], T['fuente'], T['fecha']], filas)}
<p style="font-size:.85rem"><b>{T['nd']}:</b> {T['ndp']}</p>
<h2>Argentina: installment fee</h2>{gc}<p>Added on top of the selling fee only if you offer interest-free installments.</p>
<h2>Argentina: fixed fee per unit</h2>{fijo}<p>Only for items under ARS 33,000; above that there's no fixed fee, but free shipping becomes mandatory.</p>
<h2>Methodology</h2><ul><li>Sources: only Mercado Libre's public help pages for each country (linked in the table), checked on the dates shown (dd/mm/yyyy).</li>
<li>We publish ranges because the exact rate depends on the category and is only shown in each seller account's cost simulator.</li>
<li>A country is added only when its fees can be verified on the official help pages. We don't estimate or fill gaps.</li>
<li>Shipping, taxes and withholdings (VAT, gross income tax, ISR) are excluded; they depend on each seller.</li></ul>
<h2>Run your own numbers</h2><p>The <a href="/en/tools/mercado-libre-fee-calculator/">Mercado Libre fee calculator</a> (Argentina and Mexico) shows what you keep per sale.</p>
<p style="font-size:.85rem">Mercado Libre is a trademark of its owner; this study is not affiliated with the company.</p>
{citar('en', T['titulo'], T['path'])}"""
    return _pagina_estudio(B, lang, T["path"], T["titulo"], T["desc"], cuerpo, alt, csvp, "Comisiones de Mercado Libre 2027" if es else "Mercado Libre fees 2027")


def _pagina_estudio(B, lang, path, titulo, desc, cuerpo, alt, csvp, ds_name):
    es = lang == "es"
    sch = [{"@context": "https://schema.org", "@type": "Article", "headline": titulo[:110], "description": desc, "inLanguage": lang, "image": [B.SITE + "/img/og-presupuesto.jpg"],
            "datePublished": FECHA, "dateModified": FECHA, "author": {"@type": "Organization", "name": B.MARCA, "url": B.SITE},
            "publisher": {"@type": "Organization", "name": B.MARCA, "logo": {"@type": "ImageObject", "url": B.SITE + "/favicon.svg"}}, "mainEntityOfPage": B.SITE + path},
           {"@context": "https://schema.org", "@type": "Dataset", "name": ds_name, "description": desc, "url": B.SITE + path, "inLanguage": lang,
            "license": "https://creativecommons.org/licenses/by/4.0/", "creator": {"@type": "Organization", "name": B.MARCA, "url": B.SITE},
            "dateModified": FECHA, "distribution": [{"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": B.SITE + csvp}]},
           B.crumbs_ld([(B.MARCA, "/" if es else "/en/"), (titulo, path)])]
    h = B.head(lang, titulo + " | Tukit", desc, path, "og-presupuesto.jpg", "", sch, alt, og_type="article", tools_css=True) + B.header(lang, alt)
    h += f"""<main><section><div class="wrap" style="max-width:860px"><article class="art"><h1>{E(titulo)}</h1>
<p style="font-size:.85rem;opacity:.8">{'Estudio de Tukit · Publicado el 29/12/2026 · Datos con licencia CC BY 4.0' if es else 'A Tukit study · Published Dec 29, 2026 · Data licensed CC BY 4.0'}</p>{cuerpo}</article></div></section></main>"""
    h += B.footer(lang)
    B.URLS.append((path, "0.7", alt))
    return B.write(path, h)


URLS_NUEVAS = [EMB["es"]["path"], EMB["en"]["path"], "/estudio-costo-despido-argentina-2027/", ML_TXT["es"]["path"], ML_TXT["en"]["path"]]


def construir(B):
    hechos = []
    for w in WIDGETS:
        hechos.append(B.write(w["path"], widget_html(w)))  # noindex: no van al sitemap
    hechos += [embed_page(B, "es"), embed_page(B, "en")]
    hechos.append(estudio_despido(B))
    cab = ["pais", "tipo_de_cargo", "comision_min_pct", "comision_max_pct", "fuente", "revisado"]
    rows = [[p, t, a, b, u, f] for p, t, a, b, u, f in ML_FILAS] + [[p, "sin dato verificado", "", "", "", ""] for p in ML_SIN]
    csvp = escribir_csv(B.RAIZ, "estudio-comisiones-mercado-libre-2027.csv", cab, rows)
    hechos += [estudio_ml(B, "es", csvp), estudio_ml(B, "en", csvp)]
    return hechos
