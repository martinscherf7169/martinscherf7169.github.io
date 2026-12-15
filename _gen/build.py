#!/usr/bin/env python3
"""Genera el sitio estático de Planillas y Agendas AR.
Uso: python3 _gen/build.py   (desde sitio/planillas-agendas-ar/)
Escribe los .html en la raíz del sitio, más sitemap.xml y robots.txt."""
import html
import json
import os
import sys
from datetime import date

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
from datos import SITE, MARCA, UTM, PRODUCTOS, PACK  # noqa: E402
import contenido as C  # noqa: E402

HOY = date.today().isoformat()
import hashlib
VER = hashlib.md5(open(os.path.join(RAIZ, "assets/estilo.css"), "rb").read() + open(os.path.join(RAIZ, "assets/app.js"), "rb").read()).hexdigest()[:8]  # cache-busting
E = html.escape


def buy(k, pagina):
    """URL de checkout de Impultienda con UTM (probado: responde 200 con los parámetros)."""
    url = PRODUCTOS[k]["checkout"] if k != "pack" else PACK["checkout"]
    return url + "?" + UTM.format(pagina=pagina)


def btn(k, pagina, texto=None, cls="btn big"):
    p = PRODUCTOS[k] if k != "pack" else PACK
    texto = texto or f"Comprar · USD {p['precio']}"
    return f'<a class="{cls}" href="{E(buy(k, pagina))}" rel="nofollow noopener" data-buy="{k}">{texto} <span class="arr">→</span></a>'


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"


def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faqs]}


def strip(s):
    import re
    return re.sub(r"<[^>]+>", "", s)


def product_ld(k, path, desc):
    p = PRODUCTOS[k]
    return {"@context": "https://schema.org", "@type": "Product", "name": p["nombre"],
            "description": desc, "image": [f"{SITE}/img/{p['og']}"],
            "brand": {"@type": "Brand", "name": MARCA}, "sku": p["slug"],
            "offers": {"@type": "Offer", "price": p["precio"], "priceCurrency": "USD",
                       "availability": "https://schema.org/InStock", "url": f"{SITE}{path}",
                       "seller": {"@type": "Organization", "name": MARCA}}}


def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u}
                                for i, (n, u) in enumerate(items)]}


def head(title, desc, path, og_img, tema="", schemas=(), og_type="website", kw=None):
    canon = SITE + path
    s = "".join(ld(x) for x in schemas)
    return f"""<!doctype html>
<html lang="es-AR" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{MARCA}">
<meta property="og:locale" content="es_AR">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/img/{og_img}">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="720">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#18203a">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/poppins-bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/estilo.css?v={VER}">
<script>document.documentElement.classList.remove("no-js")</script>
{s}
</head>
<body class="{tema}">
"""


def header(cta_k=None, pagina=""):
    cta = btn(cta_k, pagina + "-header", f"Comprar · USD {PRODUCTOS[cta_k]['precio']}", "btn") if cta_k else ""
    return f"""<header class="top"><div class="wrap">
<a class="logo" href="/"><i></i>{MARCA}</a>
<nav class="nav" aria-label="Principal">
<a href="/{PRODUCTOS['fin']['slug']}/">Finanzas 2027</a>
<a href="/{PRODUCTOS['age']['slug']}/">Agenda 2027</a>
<a href="/{PRODUCTOS['ml']['slug']}/">Mercado Libre</a>
<a href="/guias/">Guías</a>
</nav>{cta}
</div></header>
"""


def footer(extra_sticky=""):
    g = "".join(f'<a href="/guias/{a["slug"]}/">{E(a["menu"])}</a>' for a in C.ARTICULOS)
    p = "".join(f'<a href="/{v["slug"]}/">{E(v["corto"])}</a>' for v in PRODUCTOS.values())
    return f"""{extra_sticky}
<footer><div class="wrap cols">
<div><h4>{MARCA}</h4><p>Planillas de Excel y agendas imprimibles pensadas para Argentina: con nuestras cuotas, nuestros feriados y nuestros impuestos.</p>
<p>Los pagos se hacen en el checkout seguro de Impultienda. Mercado Libre es una marca de sus respectivos titulares; este sitio no tiene relación con esa empresa.</p></div>
<div><h4>Productos</h4>{p}</div>
<div><h4>Guías</h4>{g}</div>
</div></footer>
<script src="/assets/app.js?v={VER}" defer></script>
</body></html>
"""


def sticky(k, pagina, texto):
    return f'<div class="sticky" aria-hidden="true"><span>{texto}</span>{btn(k, pagina + "-sticky", f"USD {PRODUCTOS[k]["precio"]} →", "btn")}</div>'


def faq_html(faqs):
    return "".join(f'<details class="rv"><summary>{E(q)}</summary><p>{a}</p></details>' for q, a in faqs)


def stats_html(stats):
    return "".join(f'<div class="stat rv d{i % 4}"><b data-n="{n}" data-suf="{suf}">{n}{suf}</b><span>{E(t)}</span></div>'
                   for i, (n, suf, t) in enumerate(stats))


def cards_html(items):
    return "".join(f'<div class="card rv d{i % 3}"><div class="ico">{ico}</div><h3>{E(t)}</h3><p>{d}</p></div>'
                   for i, (ico, t, d) in enumerate(items))


def gal_html(imgs):
    return "".join(f'<figure class="rv d{i % 2}"><img src="/img/{f}.webp" alt="{E(alt)}" width="960" height="540" loading="lazy" decoding="async"><figcaption>{E(alt)}</figcaption></figure>'
                   for i, (f, alt) in enumerate(imgs))


def marquee(items):
    s = "".join(f"<span>{E(x)}</span>" for x in items)
    return f'<div class="marquee" aria-hidden="true"><div>{s}{s}</div></div>'


def pack_block(pagina):
    if not PACK["checkout"]:
        return ""  # lugar reservado: se activa al cargar la URL real en datos.py
    nombres = " + ".join(PRODUCTOS[k]["corto"] for k in PACK["incluye"])
    return f"""<section><div class="wrap"><div class="final rv"><div class="pill">Pack</div>
<h2>{E(PACK['nombre'])}: {E(nombres)}</h2><p>{E(PACK['resumen'])}</p>{btn('pack', pagina + '-pack', f"Comprar el pack · USD {PACK['precio']}")}</div></div></section>"""


def write(path, s):
    out = os.path.join(RAIZ, path.strip("/"), "index.html") if path.endswith("/") else os.path.join(RAIZ, path.lstrip("/"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(s)
    return out


# ----------------------------------------------------------------- landing
def landing(k):
    p, L = PRODUCTOS[k], C.LANDINGS[k]
    path, pag = f"/{p['slug']}/", L["pagina"]
    schemas = [product_ld(k, path, L["desc"]), faq_ld(L["faq"]),
               crumbs_ld([(MARCA, "/"), (p["corto"], path)])]
    h = head(L["title"], L["desc"], path, p["og"], p["tema"], schemas)
    h += header(k, pag)
    h += f"""<main>
<section class="hero"><span class="blob a"></span><span class="blob b"></span><div class="wrap">
<div><div class="pill">{L['pill']}</div><h1>{L['h1']}</h1><p class="lead">{L['lead']}</p>
<ul class="chips">{''.join(f'<li>{E(c)}</li>' for c in L['chips'])}</ul>
<div class="cta-row">{btn(k, pag + '-hero')}<div class="price">USD {p['precio']}<small>Pago con tarjeta · lo recibís por email al instante</small></div></div></div>
<div class="hero-shot"><img src="/img/{p['img']}.webp" alt="{E(L['hero_alt'])}" width="960" height="540" fetchpriority="high"></div>
</div></section>
{marquee(L['marquee'])}
<section><div class="wrap center"><div class="kicker rv">En números</div><h2 class="rv">{L['stats_h']}</h2>
<div class="stats">{stats_html(L['stats'])}</div></div></section>
<section class="alt"><div class="wrap"><div class="kicker rv">Probalo ahora</div><h2 class="rv">{L['tool_h']}</h2><p class="sub rv">{L['tool_sub']}</p>
<div class="rv">{L['tool'](btn(k, pag + '-demo', L['tool_cta']))}</div></div></section>
<section><div class="wrap"><div class="kicker rv">Qué hace por vos</div><h2 class="rv">{L['feat_h']}</h2>
<div class="grid">{cards_html(L['features'])}</div></div></section>
<section class="alt"><div class="wrap"><div class="kicker rv">Capturas reales</div><h2 class="rv">{L['gal_h']}</h2>
<div class="gal">{gal_html(L['gal'])}</div></div></section>
<section><div class="wrap grid two" style="align-items:center">
<div class="rv"><div class="kicker">Qué recibís</div><h2>{L['inc_h']}</h2><ul class="check">{''.join(f'<li>{x}</li>' for x in L['incluye'])}</ul></div>
<div class="card rv d1"><h3>{E(p['nombre'])}</h3><p style="margin-bottom:14px">{E(p['resumen'])}</p>
<p class="price" style="font-size:2rem;color:var(--fg)">USD {p['precio']}</p><p style="margin-bottom:16px">Pago único con tarjeta de débito o crédito en el checkout seguro de Impultienda. Descarga inmediata.</p>{btn(k, pag + '-incluye')}</div>
</div></section>
{pack_block(pag) if k in PACK['incluye'] else ''}
<section class="alt"><div class="wrap"><div class="center"><div class="kicker rv">Preguntas frecuentes</div><h2 class="rv">Lo que suelen preguntar</h2></div>
<div class="faq">{faq_html(L['faq'])}</div></div></section>
<section><div class="wrap"><div class="final rv"><span class="blob a"></span><h2>{L['final_h']}</h2><p>{L['final_p']}</p>{btn(k, pag + '-final')}</div>
<p class="center" style="margin-top:28px">Guías relacionadas: {' · '.join(f'<a href="/guias/{a["slug"]}/">{E(a["menu"])}</a>' for a in C.ARTICULOS if a['prod'] == k)}</p></div></section>
</main>"""
    h += footer(sticky(k, pag, L["sticky"]))
    return write(path, h)


# ----------------------------------------------------------------- home
def home():
    H = C.HOME
    schemas = [{"@context": "https://schema.org", "@type": "WebSite", "name": MARCA, "url": SITE + "/", "inLanguage": "es-AR"},
               {"@context": "https://schema.org", "@type": "Organization", "name": MARCA, "url": SITE + "/",
                "logo": SITE + "/favicon.svg"},
               faq_ld(H["faq"])]
    h = head(H["title"], H["desc"], "/", "og-finanzas.jpg", "", schemas)
    h += header()
    cards = ""
    for i, (k, cls) in enumerate((("fin", "fin"), ("age", "age"), ("ml", "ml"))):
        p = PRODUCTOS[k]
        cards += f"""<a class="card prod {cls} rv d{i}" href="/{p['slug']}/"><img src="/img/{p['img']}.webp" alt="{E(p['nombre'])}" width="960" height="540" loading="lazy">
<div class="in"><span class="tag">{E(p['tag'])}</span><h3>{E(p['nombre'])}</h3><p>{E(p['resumen'])}</p>
<div class="foot"><b>USD {p['precio']}</b><span class="btn" style="padding:10px 18px;font-size:.9rem">Ver más <span class="arr">→</span></span></div></div></a>"""
    guias = "".join(f'<a class="card rv d{i % 3}" href="/guias/{a["slug"]}/" style="text-decoration:none;color:inherit"><div class="ico">{a["ico"]}</div><h3>{E(a["h1"])}</h3><p>{E(a["desc"])}</p></a>'
                    for i, a in enumerate(C.ARTICULOS))
    h += f"""<main>
<section class="hero"><span class="blob a"></span><span class="blob b"></span><div class="wrap">
<div><div class="pill">Hecho en Argentina · para 2027</div><h1>{H['h1']}</h1><p class="lead">{H['lead']}</p>
<div class="cta-row"><a class="btn big" href="#productos" style="background:#fff;color:#1c2350">Ver los productos <span class="arr">→</span></a><a class="btn ghost" href="/guias/">Guías gratis</a></div></div>
<div class="hero-shot"><img src="/img/rentabilidad-03-tablero.webp" alt="Tablero de la planilla de rentabilidad con gráficos de ganancia" width="960" height="540" fetchpriority="high"></div>
</div></section>
{marquee(H['marquee'])}
<section id="productos"><div class="wrap"><div class="center"><div class="kicker rv">Productos</div><h2 class="rv">Elegí por dónde empezar a ordenar tu 2027</h2>
<p class="sub rv">Archivos para descargar: los pagás una vez y son tuyos. Funcionan en Excel, Google Sheets (gratis) o se imprimen.</p></div>
<div class="grid">{cards}</div></div></section>
{pack_block('home')}
<section class="alt"><div class="wrap center"><div class="kicker rv">En números</div><h2 class="rv">Lo que trae cada archivo</h2>
<div class="stats">{stats_html(H['stats'])}</div></div></section>
<section><div class="wrap"><div class="center"><div class="kicker rv">Por qué estas</div><h2 class="rv">Pensadas para cómo se vive acá</h2></div>
<div class="grid">{cards_html(H['features'])}</div></div></section>
<section class="alt"><div class="wrap"><div class="center"><div class="kicker rv">Guías gratis</div><h2 class="rv">Aprendé a hacer las cuentas</h2></div>
<div class="grid">{guias}</div></div></section>
<section><div class="wrap"><div class="center"><div class="kicker rv">Preguntas frecuentes</div><h2 class="rv">Antes de comprar</h2></div>
<div class="faq">{faq_html(H['faq'])}</div></div></section>
</main>"""
    h += footer()
    return write("/", h)


# ----------------------------------------------------------------- artículos
def articulo(a):
    k, p = a["prod"], PRODUCTOS[a["prod"]]
    path, pag = f"/guias/{a['slug']}/", "guia-" + a["slug"][:40]
    schemas = [{"@context": "https://schema.org", "@type": "Article", "headline": a["h1"], "description": a["desc"],
                "image": [f"{SITE}/img/{p['og']}"], "datePublished": a["fecha"], "dateModified": a["fecha"],
                "inLanguage": "es-AR", "author": {"@type": "Organization", "name": MARCA},
                "publisher": {"@type": "Organization", "name": MARCA, "logo": {"@type": "ImageObject", "url": SITE + "/favicon.svg"}},
                "mainEntityOfPage": SITE + path},
               crumbs_ld([(MARCA, "/"), ("Guías", "/guias/"), (a["h1"], path)])]
    if a.get("faq"):
        schemas.append(faq_ld(a["faq"]))
    promo = f"""<aside class="promo"><img src="/img/{p['img']}.webp" alt="{E(p['nombre'])}" width="960" height="540" loading="lazy">
<div><h3>{E(p['nombre'])}</h3><p>{E(p['resumen'])}</p>{btn(k, pag + '-{pos}', f"Comprar · USD {p['precio']}", "btn")} <a href="/{p['slug']}/" style="margin-left:10px">Ver detalles</a></div></aside>"""
    cuerpo = a["cuerpo"](lambda pos: promo.replace("{pos}", pos), lambda txt, pos: btn(k, pag + "-" + pos, txt, "btn"))
    faq = f'<h2>Preguntas frecuentes</h2><div class="faq">{faq_html(a["faq"])}</div>' if a.get("faq") else ""
    fuentes = "".join(f'<li><a href="{E(u)}" rel="nofollow noopener" target="_blank">{E(t)}</a></li>' for t, u in a.get("fuentes", []))
    h = head(a["title"], a["desc"], path, p["og"], p["tema"], schemas, "article")
    h += header(k, pag)
    h += f"""<main><article class="art">
<div class="crumbs"><a href="/">Inicio</a> › <a href="/guias/">Guías</a></div>
<h1>{a['h1']}</h1><div class="meta">Actualizado el {a['fecha_txt']} · {a['min']} min de lectura</div>
{cuerpo}
{faq}
{'<h2>Fuentes</h2><ul class="src">' + fuentes + '</ul>' if fuentes else ''}
{promo.replace('{pos}', 'final')}
</article></main>"""
    h += footer(sticky(k, pag, p["corto"]))
    return write(path, h)


def guias_index():
    path = "/guias/"
    t = "Guías gratis: gastos, feriados 2027 y ventas en Mercado Libre | " + MARCA
    d = "Guías prácticas para Argentina: cómo armar tu planilla de gastos, calcular el aguinaldo, los feriados 2027 y cuánto cobra Mercado Libre por vender."
    h = head(t, d, path, "og-finanzas.jpg", "", [crumbs_ld([(MARCA, "/"), ("Guías", path)])])
    h += header()
    cards = "".join(f'<a class="card rv d{i % 3}" href="/guias/{a["slug"]}/" style="text-decoration:none;color:inherit"><div class="ico">{a["ico"]}</div><h3>{E(a["h1"])}</h3><p>{E(a["desc"])}</p></a>'
                    for i, a in enumerate(C.ARTICULOS))
    h += f"""<main><section><div class="wrap"><div class="crumbs"><a href="/">Inicio</a> › Guías</div><h1>Guías gratis</h1>
<p class="sub">Cuentas claras para Argentina, con datos verificados y la fecha en que los revisamos.</p><div class="grid" style="margin-top:30px">{cards}</div></div></section></main>"""
    h += footer()
    return write(path, h)


def extras(urls):
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u, pr in urls:
        sm += f"  <url><loc>{SITE}{u}</loc><lastmod>{HOY}</lastmod><priority>{pr}</priority></url>\n"
    sm += "</urlset>\n"
    open(os.path.join(RAIZ, "sitemap.xml"), "w").write(sm)
    open(os.path.join(RAIZ, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    open(os.path.join(RAIZ, "favicon.svg"), "w").write(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#12833f"/><stop offset=".5" stop-color="#ffd31a"/><stop offset="1" stop-color="#d4593f"/></linearGradient></defs>'
        '<rect width="64" height="64" rx="16" fill="url(#g)"/><rect x="14" y="16" width="36" height="32" rx="5" fill="#fff"/>'
        '<path d="M14 26h36M26 26v22M38 26v22" stroke="#18203a" stroke-width="3"/></svg>')
    h = head("Página no encontrada | " + MARCA, "La página que buscás no existe.", "/404.html", "og-finanzas.jpg")
    h = h.replace('<meta name="robots" content="index,follow,max-image-preview:large">', '<meta name="robots" content="noindex">')
    h += header() + '<main><section><div class="wrap center"><h1>No encontramos esa página</h1><p class="sub">Puede que se haya movido. Probá desde el inicio.</p><a class="btn big" href="/">Ir al inicio</a></div></section></main>' + footer()
    open(os.path.join(RAIZ, "404.html"), "w").write(h)


def main():
    hechos = [home()]
    urls = [("/", "1.0")]
    for k in ("fin", "age", "ml"):
        hechos.append(landing(k))
        urls.append((f"/{PRODUCTOS[k]['slug']}/", "0.9"))
    hechos.append(guias_index())
    urls.append(("/guias/", "0.6"))
    for a in C.ARTICULOS:
        hechos.append(articulo(a))
        urls.append((f"/guias/{a['slug']}/", "0.8"))
    extras(urls)
    for h in hechos:
        print("ok", os.path.relpath(h, RAIZ))
    print("sitemap.xml, robots.txt, 404.html, favicon.svg")


if __name__ == "__main__":
    main()
