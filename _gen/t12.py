"""T12: Kit Pro Mercado Libre Argentina 2027 (USD 9, lanzamiento). Línea de compra bajo la calculadora gratis de ML
(/herramientas/calculadora-costos-mercado-libre/, build.tool_page llama cta_tool) + 2 long tail ES con Article + FAQ + breadcrumb.
Llamado desde build.py: T12.construir(build). Números de los ejemplos: productos/_build/ml_pro.py (hoja EJEMPLO)."""
import html
import json
import os

import precios as PR
import t1conv as T1

E = html.escape
SLUG = "kit-pro-mercado-libre"
CK = os.path.normpath(os.path.join(os.path.dirname(__file__), "../../../productos/_checkouts.json"))
try:
    CHECKOUT = (next((x for x in json.load(open(CK, encoding="utf-8")) if x.get("slug") == SLUG), {}).get("checkout_url") or "").strip()
except Exception:
    CHECKOUT = ""
PLANILLA = "/planilla-rentabilidad-mercado-libre/"
NOMBRE = "Kit Pro Mercado Libre Argentina 2027"
CAT = (f"Para todo tu catálogo, el {NOMBRE} calcula precio mínimo y precio para tu margen en cada fila." if CHECKOUT else f'Para llevar todas tus ventas, mira la <a href="{PLANILLA}">planilla de rentabilidad de Mercado Libre</a>.')
IMG = "kit-pro-ml"
FECHA = "2026-12-27"
TOOL = "/herramientas/calculadora-costos-mercado-libre/"
ITEMS = ["<b>Precio de venta</b> con el cargo por vender de tu categoría (Clásica o Premium con 3, 6, 9 o 12 cuotas sin interés), costo fijo por bajo monto y envío.",
         "<b>Retenciones editables:</b> IIBB, IVA y Ganancias, más IVA a pagar si eres responsable inscripto.",
         "<b>Precio mínimo</b> para no perder y <b>precio para tu margen objetivo</b>, teniendo en cuenta los saltos del umbral de $ 33.000.",
         "<b>Simulador de margen:</b> ganancia del producto si subes o bajas el precio entre −30 % y +30 %.",
         "<b>Hoja de stock:</b> stock actual, días de cobertura, alerta de reposición y valor del inventario.",
         "Tabla de tarifas de Mercado Libre Argentina editable y con fecha de actualización. Excel y Google Sheets, vacía + ejemplo, guía PDF."]


def buy(pag, texto=None, cls="btn big"):
    if not CHECKOUT:  # sin embudo: CTA a la calculadora gratis
        return f'<a class="{cls}" href="{TOOL}">Usar la calculadora gratis <span class="arr">→</span></a>'
    u = f"{CHECKOUT}?utm_source=sitio&utm_medium=organico&utm_campaign=kit-pro-ml&utm_content={pag}"
    t = texto or f"Quiero el Kit Pro · {PR.usd(SLUG)}"
    return f'<a class="{cls}" href="{E(u)}" rel="nofollow noopener" data-buy="{SLUG}">{t} <span class="arr">→</span></a>'


def cta_tool():
    if not CHECKOUT:
        return ""
    return (f'<section><div class="wrap" style="text-align:center"><p style="font-size:1.05rem;margin:0 0 10px"><b>¿Vendes muchos productos?</b> '
            f'El {NOMBRE} hace esta cuenta para todo tu catálogo: precio mínimo, precio para tu margen, cuotas, retenciones y stock.</p>'
            f'{buy("tool-ml-ar", "Quiero el Kit Pro Mercado Libre", "btn big")}<p class="meta" style="margin-top:8px">{PR.html(SLUG, "es")}</p></div></section>\n')


def box(pag):
    if not CHECKOUT:
        return f"""<div class="final rv t-ml"><h2 style="margin-top:0">Haz la cuenta con tus números</h2><p>Prueba cada producto con la calculadora gratis de costos de Mercado Libre. Si quieres llevar todas tus ventas en una planilla, mira Rentabilidad Mercado Libre.</p>
<div class="cta-row" style="justify-content:center"><a class="btn big" href="{TOOL}">Calculadora gratis de Mercado Libre <span class="arr">→</span></a><a class="btn ghost" href="{PLANILLA}">Ver planilla de rentabilidad</a></div></div>"""
    li = "".join(f"<li>{i}</li>" for i in ITEMS)
    return f"""<div class="final rv t-ml" style="text-align:left;display:grid;grid-template-columns:minmax(0,260px) 1fr;gap:26px;align-items:center">
<img src="/img/{IMG}.jpg" alt="{NOMBRE}: planilla de precio de venta, comisiones, cuotas, retenciones y margen" width="1200" height="1200" loading="lazy" style="width:100%;height:auto;border-radius:14px">
<div><h2 style="margin-top:0">{NOMBRE}</h2><p>Una planilla para saber a qué precio vender cada producto en Mercado Libre sin perder margen.</p><ul>{li}</ul>
<div class="cta-row">{buy(pag)}<div class="price"><b>{PR.html(SLUG, "es")}</b></div></div>{T1.confianza("es")}</div></div>"""


TABLA = """<table><thead><tr><th>Costo</th><th>Cuánto es</th><th>Cuándo aplica</th></tr></thead><tbody>
<tr><td>Cargo por vender</td><td>Entre 10,40 % y 17,75 % del precio</td><td>Siempre. Depende de la categoría y la provincia</td></tr>
<tr><td>Costo por ofrecer cuotas sin interés (Premium)</td><td>3 cuotas 8,50 % · 6 cuotas 12,90 % · 9 cuotas 17,30 % · 12 cuotas 20,80 %</td><td>Solo si ofreces cuotas sin interés</td></tr>
<tr><td>Costo fijo por unidad</td><td>$ 1.330 hasta $ 14.999 · $ 2.740 de $ 15.000 a $ 23.999 · $ 3.320 de $ 24.000 a $ 32.999</td><td>Solo productos de menos de $ 33.000 (Flex, acordar, retiro y Mercado Envíos hasta 0,3 kg)</td></tr>
<tr><td>Envío</td><td>Desde $ 6.190 (0,3 kg, reputación verde, producto desde $ 33.000)</td><td>Obligatorio a tu cargo desde $ 33.000; opcional debajo</td></tr></tbody></table>
<p class="meta">Valores de las páginas de ayuda públicas de Mercado Libre Argentina, revisados el 27/12/2026. El % exacto de tu categoría está en el simulador de costos de tu cuenta.</p>"""

P = [
    dict(slug="calculadora-precio-mercado-libre-con-cuotas", kw="calculadora de precio mercado libre con cuotas",
         title="Calculadora de precio Mercado Libre con cuotas sin interés (2027)",
         desc="Cómo calcular el precio de venta en Mercado Libre Argentina si ofreces 3, 6, 9 o 12 cuotas sin interés: costo de cada opción, fórmula del precio mínimo y ejemplo real.",
         h1="Calculadora de precio en Mercado Libre con cuotas sin interés",
         lead="Ofrecer cuotas sin interés vende más, pero el costo sale de tu margen: 12 cuotas cuestan 20,80 % del precio, encima del cargo por vender. Así se calcula el precio para que las cuotas no te dejen sin ganancia.",
         cuerpo=f"""<h2>Cuánto cuesta cada opción de cuotas</h2>
<p>En Mercado Libre Argentina, la publicación sin cuotas (Clásica) paga solo el cargo por vender de su categoría. Si ofreces cuotas sin interés (Premium), se suma el costo de la opción que elijas:</p>
<ul><li><b>3 cuotas sin interés:</b> 8,50 % del precio.</li><li><b>6 cuotas:</b> 12,90 %.</li><li><b>9 cuotas:</b> 17,30 %.</li><li><b>12 cuotas:</b> 20,80 %.</li></ul>
<p>Con una categoría de 16 % y 6 cuotas, Mercado Libre se queda con el <b>28,9 % del precio</b> antes del envío.</p>
<h2>La fórmula del precio con cuotas</h2>
<p><b>Precio = (costo + empaque + costo fijo + envío) ÷ (1 − % categoría − % cuotas − % retenciones − % publicidad − margen que quieres)</b></p>
<p>Con margen 0 obtienes el <b>precio mínimo</b>: debajo de ese precio pierdes plata en cada venta. Ojo con el umbral de $ 33.000: debajo pagas costo fijo por unidad; desde ahí no pagas costo fijo, pero el envío gratis es obligatorio y lo pagas tú.</p>
<h2>Ejemplo: auriculares a $ 52.900 con 6 cuotas</h2>
<p>Costo $ 24.000, categoría 16 %, 6 cuotas (12,90 %), envío $ 6.790, retención de IIBB 1,5 %, publicidad 5 % y $ 300 de empaque:</p>
<ul><li>Cargo por vender con cuotas: <b>$ 15.288</b>.</li><li>Ganancia: <b>$ 3.083 por venta (5,8 %)</b>.</li>
<li>El mismo producto sin cuotas deja <b>$ 9.907 (18,7 %)</b>.</li><li>Para ganar 20 % ofreciendo 6 cuotas, el precio tendría que ser <b>$ 69.709</b>.</li></ul>
<p>Prueba tu producto con la <a href="{TOOL}">calculadora gratis de costos de Mercado Libre</a>. {CAT}</p>
<h2>¿Conviene ofrecer cuotas?</h2>
<ol><li><b>Sí, en productos caros</b> donde el comprador compara cuotas y el margen aguanta el costo.</li>
<li><b>Con cuidado, en productos de margen bajo:</b> 12 cuotas pueden llevarse toda tu ganancia.</li>
<li><b>Sube el precio si ofreces cuotas</b> y compara en el simulador cuánto ganas con y sin cuotas antes de decidir.</li></ol>""",
         faq=[("¿Cuánto cobra Mercado Libre por ofrecer cuotas sin interés?", "Además del cargo por vender: 8,50 % por 3 cuotas, 12,90 % por 6, 17,30 % por 9 y 20,80 % por 12 cuotas, según la página de costos de Mercado Libre Argentina (revisada el 27/12/2026)."),
              ("¿Qué diferencia hay entre Clásica y Premium?", "La Clásica no ofrece cuotas sin interés y paga solo el cargo por vender de la categoría. La Premium ofrece cuotas sin interés y suma el costo de esas cuotas."),
              ("¿Cómo calculo el precio mínimo con cuotas?", "Suma costo, empaque, costo fijo y envío, y divídelo por (1 − % categoría − % cuotas − % retenciones − % publicidad). Ese es el precio con el que no ganas ni pierdes."),
              ("¿Las cuotas cambian el costo fijo?", "No. El costo fijo depende del precio (solo debajo de $ 33.000) y de la logística; las cuotas se cobran como porcentaje.")]),
    dict(slug="cuanto-cobra-mercado-libre-por-vender-2027", kw="cuánto cobra mercado libre por vender 2027",
         title="Cuánto cobra Mercado Libre por vender en 2027 (Argentina)",
         desc="Cuánto cobra Mercado Libre Argentina por vender en 2027: cargo por vender 10,40 % a 17,75 %, cuotas, costo fijo por unidad, envío y retenciones, con un ejemplo de cuánto te queda.",
         h1="Cuánto cobra Mercado Libre por vender en 2027",
         lead="Mercado Libre no cobra un solo porcentaje: suma el cargo por vender de la categoría, las cuotas si las ofreces, un costo fijo en productos baratos y el envío. Aquí tienes cada costo y cuánto te queda en una venta real.",
         cuerpo=f"""<h2>Los costos de vender en Mercado Libre Argentina</h2>
{TABLA}
<h2>Ejemplo: una botella térmica a $ 28.900</h2>
<p>Categoría Hogar (14 % estimado), sin cuotas, envío por Flex a cargo del comprador:</p>
<ul><li>Cargo por vender: <b>$ 4.046</b>.</li><li>Costo fijo (tramo de $ 24.000 a $ 32.999): <b>$ 3.320</b>.</li>
<li>Total para Mercado Libre: <b>$ 7.366, el 25,5 % del precio</b>.</li><li>Con una retención de IIBB de 1,5 % ($ 434), $ 300 de empaque y un costo de $ 11.500, te quedan <b>$ 9.301 de ganancia (32,2 %)</b>.</li></ul>
<p>Si el mismo producto se vende a $ 33.000, deja de pagar costo fijo pero pasa a pagar el envío gratis: por eso conviene mirar el precio cerca del umbral con cuidado.</p>
<h2>Además de Mercado Libre: retenciones</h2>
<ul><li><b>Ingresos Brutos:</b> retención según tu padrón (SIRCREB/SIRTAC), en general entre 0 % y 5 %.</li>
<li><b>IVA:</b> responsables inscriptos suelen tener percepción o retención; además pagan el IVA débito menos el crédito.</li>
<li><b>Ganancias:</b> solo en algunos casos (por ejemplo, si no estás inscripto).</li></ul>
<p>Revisa tus movimientos de cobro para ver tus % reales.</p>
<h2>Cómo saber cuánto te queda</h2>
<p>Para un producto, usa la <a href="{TOOL}">calculadora gratis de costos de Mercado Libre</a>. {CAT}</p>""",
         faq=[("¿Cuánto cobra Mercado Libre por venta en 2027?", "Entre 10,40 % y 17,75 % del precio como cargo por vender, según categoría y provincia, más el costo de las cuotas sin interés si las ofreces, un costo fijo por unidad en productos de menos de $ 33.000 y el envío cuando está a tu cargo."),
              ("¿Cuál es el costo fijo de Mercado Libre?", "$ 1.330 por unidad hasta $ 14.999, $ 2.740 de $ 15.000 a $ 23.999 y $ 3.320 de $ 24.000 a $ 32.999. Desde $ 33.000 no se paga (valores para Flex, acordar, retiro y Mercado Envíos hasta 0,3 kg)."),
              ("¿Dónde veo el porcentaje exacto de mi categoría?", "En el simulador de costos de tu cuenta de Mercado Libre, o al publicar el producto. Mercado Libre publica solo el rango general."),
              ("¿Desde qué precio el envío gratis es obligatorio?", "Desde $ 33.000 para productos nuevos. Debajo de ese precio ofrecer envío gratis es opcional.")]),
]


def path(p):
    return f"/{p['slug']}/"


def construir(B):
    hechos = []
    for p in P:
        pth, home, U = path(p), "/", B.I.UI["es"]
        pag = "t12-" + p["slug"][:30]
        alt = {"es": pth}
        sch = [{"@context": "https://schema.org", "@type": "Article", "headline": p["h1"], "description": p["desc"], "inLanguage": "es",
                "image": [B.SITE + f"/img/{IMG}.jpg"], "datePublished": FECHA, "dateModified": FECHA,
                "author": {"@type": "Organization", "name": B.MARCA}, "publisher": {"@type": "Organization", "name": B.MARCA, "logo": {"@type": "ImageObject", "url": B.SITE + "/favicon.svg"}},
                "mainEntityOfPage": B.SITE + pth},
               B.faq_ld(p["faq"]), B.crumbs_ld([(B.MARCA, home), (U["tools_name"], U["tools_path"]), (p["h1"], pth)])]
        h = B.head("es", p["title"], p["desc"], pth, f"{IMG}.jpg", "t-ml", sch, alt, og_type="article")
        h += B.header("es", alt)
        otros = "".join(f'<li><a href="{path(o)}">{E(o["h1"])}</a></li>' for o in P if o is not p)
        nota = PR.nota(SLUG, 'es') + ': ' + PR.usd(SLUG) + ' (regular USD ' + PR.regular(SLUG) + ') · ' if PR.regular(SLUG) and CHECKOUT else ''
        h += f"""<main><section class="hero"><span class="blob a"></span><span class="blob b"></span><div class="wrap" style="grid-template-columns:1fr">
<div><div class="crumbs"><a href="{home}">{U['home_name']}</a> › <a href="{U['tools_path']}">{U['tools_name']}</a></div><h1>{p['h1']}</h1><p class="lead">{p['lead']}</p>
<div class="cta-row">{buy(pag + '-hero')}<a class="btn ghost" href="{PLANILLA if not CHECKOUT else TOOL}">{"Ver planilla de rentabilidad" if not CHECKOUT else "Calculadora gratis de Mercado Libre"}</a></div>
<p style="margin-top:12px;font-size:.85rem;opacity:.8">{nota}Actualizado el 27 de diciembre de 2026</p></div></div></section>
<section><div class="wrap"><article class="art">{p['cuerpo']}</article></div></section>
<section><div class="wrap">{box(pag + '-box')}</div></section>
<section class="alt"><div class="wrap"><article class="art"><h2>{U['k_faq']}</h2><div class="faq">{B.faq_html(p['faq'])}</div>
<h2>Relacionado</h2><ul>{otros}<li><a href="{TOOL}">Calculadora de costos de Mercado Libre (gratis)</a></li><li><a href="/guias/como-calcular-ganancia-mercado-libre/">Cómo calcular la ganancia en Mercado Libre</a></li></ul></article></div></section></main>"""
        h += B.footer("es")
        B.URLS.append((pth, "0.8", alt))
        hechos.append(B.write(pth, h))
    return hechos
