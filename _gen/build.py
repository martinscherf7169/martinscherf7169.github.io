#!/usr/bin/env python3
"""Genera el sitio estático bilingüe de Planisheets (español neutro en /, inglés en /en/).
Uso: python3 _gen/build.py   (desde sitio/planillas-agendas-ar/)
Lee productos/_checkouts.json (T15) para los botones de compra. Escribe los index.html, sitemap.xml (con hreflang),
robots.txt, 404.html y las redirecciones de las URLs viejas."""
import hashlib
import html
import json
import os
import re
import shutil
import sys
from datetime import date

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
from datos import CHECKOUTS_JSON, SITE, MARCA, UTM, cargar_checkouts  # noqa: E402
import intl as I  # noqa: E402
import guias as G  # noqa: E402  (T29)
import precios as PR  # noqa: E402  (T73)
import contenido as C  # noqa: E402  (guías extra de Argentina)
import t36 as T36  # noqa: E402  (páginas por tema)
import t50 as T50  # noqa: E402  (T50: 2027 planners en inglés)
import t60 as T60  # noqa: E402  (T60: descargas gratis 2027)
import t62 as T62  # noqa: E402  (T62: finanzas en pareja)
import t64 as T64  # noqa: E402  (T64: planificador de comidas)
import t78 as T78  # noqa: E402  (T78: tanda SEO 3, long tail)
import t79 as T79  # noqa: E402  (T79: tanda SEO 4, long tail)
import t80 as T80  # noqa: E402  (T80: tanda SEO 5, Año Nuevo / enero)
import t11 as T11  # noqa: E402  (T11: Etsy Seller Pro Kit, CTA + long tail EN)
import t12 as T12  # noqa: E402  (T12: Kit Pro Mercado Libre AR, CTA + long tail ES)
try:
    from herramientas import HERRAMIENTAS  # noqa: E402  (T20)
except ImportError:
    HERRAMIENTAS = []

HOY = date.today().isoformat()
E = html.escape
P = I.PRODUCTOS
TOOLS = {t["id"]: t for t in HERRAMIENTAS}
CHECKOUTS = cargar_checkouts(P)
for _k, (_u, _pr) in CHECKOUTS.items():
    if _pr:
        P[_k]["precio"] = _pr


def _ver(*files):
    h = hashlib.md5()
    for f in files:
        fp = os.path.join(RAIZ, f)
        if os.path.exists(fp):
            h.update(open(fp, "rb").read())
    return h.hexdigest()[:8]


VER = _ver("assets/estilo.css", "assets/app.js")
VER_T = _ver("assets/herramientas.css", "assets/herramientas.js")
HAY_TOOLS_ASSETS = os.path.exists(os.path.join(RAIZ, "assets/herramientas.js"))
URLS = []          # (path, prioridad, {lang: path} alternates)


def tool_path(tid, lang):
    t = TOOLS[tid]
    return f"/herramientas/{t['es']['slug']}/" if lang == "es" else f"/en/tools/{t['en']['slug']}/"


def ppath(k):
    return f"/{P[k]['slug']}/"


# ------------------------------------------------------------------ helpers
def buy_url(k, pagina):
    url = CHECKOUTS[k][0]
    if not url:
        return None
    return url + ("&" if "?" in url else "?") + UTM.format(lang=P[k]["lang"], pagina=pagina)


def btn(k, pagina, texto=None, cls="btn big"):
    lang = P[k]["lang"]
    U = I.UI[lang]
    url = buy_url(k, pagina)
    if not url:   # sin checkout todavía: no se inventa URL; se manda a la herramienta gratis
        demo = I.DEMO.get(k)
        dest = tool_path(demo, lang) if demo in TOOLS else U["tools_path"]
        return f'<a class="{cls} soon" href="{dest}" data-soon="{k}">{U["pronto"]}</a>'
    texto = texto or U["buy_price"].format(p=P[k]["precio"])
    return f'<a class="{cls}" href="{E(url)}" rel="nofollow noopener" data-buy="{k}">{texto} <span class="arr">→</span></a>'


GRATIS = {d["key"]: d for d in json.load(open(CHECKOUTS_JSON, encoding="utf-8")) if d.get("gratis")}   # T21: descarga a cambio del email
GT = {"es": dict(k="Versión gratis", h="Prueba gratis antes de comprar", b="Descargar gratis", n="Te pedimos tu email para la descarga y para enviarte novedades de Planisheets. Puedes darte de baja cuando quieras.",
                 hh="Plantillas gratis para descargar", hs="Versiones cortas de nuestras plantillas, para empezar hoy."),
      "en": dict(k="Free version", h="Try it free before you buy", b="Get the free file", n="We ask for your email for the download and to send you Planisheets news. Unsubscribe anytime.",
                 hh="Free templates to download", hs="Short versions of our templates, so you can start today.")}


def gratis_url(k, pagina):
    return E(GRATIS[k]["checkout_url"] + "?" + UTM.format(lang=GRATIS[k]["idioma"], pagina=pagina + "-gratis"))


def gratis_card(k, pagina, i=0):
    g, t = GRATIS[k], GT[GRATIS[k]["idioma"]]
    return f'''<a class="card prod {P[k]['tema']} rv d{i % 3}" href="{gratis_url(k, pagina)}" rel="nofollow noopener" data-gratis="{k}"><img src="/img/gratis-{k}.webp" alt="{E(g['nombre'])}" width="1280" height="720" loading="lazy">
<div class="in"><span class="tag">{t['k']}</span><h3>{E(g['nombre'])}</h3><p>{E(g['descripcion'])}</p><div class="foot"><span class="btn sm">{t['b']} <span class="arr">→</span></span></div></div></a>'''


def gratis_block(k, pagina):
    """Landing: oferta de la versión gratis del mismo producto (los packs muestran la de cada incluido)."""
    ks = [x for x in P[k].get("incluye", [k]) if x in GRATIS]
    if not ks:
        return ""
    t = GT[P[k]["lang"]]
    return f'''<section id="gratis"><div class="wrap"><div class="center"><h2 class="rv">{t['h']}</h2><p class="sub rv">{t['n']}</p></div><div class="grid two">{''.join(gratis_card(x, pagina, i) for i, x in enumerate(ks))}</div></div></section>'''


def gratis_lista(lang, pagina):
    t = GT[lang]
    return f'''<section id="gratis"><div class="wrap"><div class="center"><h2 class="rv">{t['hh']}</h2><p class="sub rv">{t['hs']} {t['n']}</p></div><div class="grid">{''.join(gratis_card(k, pagina, i) for i, k in enumerate(x for x in I.ORDEN[lang] if x in GRATIS))}</div></div></section>'''


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"


def strip(s):
    return re.sub(r"<[^>]+>", "", s)


def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faqs]}


def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}


def product_ld(k, desc):
    p = P[k]
    o = {"@type": "Offer", "price": p["precio"], "priceCurrency": "USD", "availability": "https://schema.org/InStock" if CHECKOUTS[k][0] else "https://schema.org/PreOrder",
         "url": SITE + ppath(k), "seller": {"@type": "Organization", "name": MARCA}, **(PR.offer_extra(ck(k)) if ck(k) else {})}
    return {"@context": "https://schema.org", "@type": "Product", "name": p["nombre"], "description": desc,
            "image": [f"{SITE}/img/{p['og']}"], "brand": {"@type": "Brand", "name": MARCA}, "sku": p["slug"].split("/")[-1],
            "inLanguage": p["lang"], "offers": o}


def head(lang, title, desc, path, og_img, tema="", schemas=(), alt=None, og_type="website", tools_css=False, robots="index,follow,max-image-preview:large"):
    U = I.UI[lang]
    canon = SITE + path
    alt = alt or {lang: path}
    hl = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{u}">\n' for l, u in sorted(alt.items()))
    if len(alt) > 1:
        hl += f'<link rel="alternate" hreflang="x-default" href="{SITE}{alt.get("es", path)}">\n'
    tcss = f'<link rel="stylesheet" href="/assets/herramientas.css?v={VER_T}">\n' if tools_css and HAY_TOOLS_ASSETS else ""
    s = "".join(ld(x) for x in schemas)
    return f"""<!doctype html>
<html lang="{U['html_lang']}" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{canon}">
{hl}<meta name="robots" content="{robots}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{MARCA}">
<meta property="og:locale" content="{U['og_locale']}">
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
{tcss}<script>document.documentElement.classList.remove("no-js")</script>
{s}
<script data-goatcounter="https://planisheets.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
<script>/* T67: evento GoatCounter al clic hacia Impultienda (checkout/quiz) */document.addEventListener("click",function(e){{var a=e.target.closest&&e.target.closest('a[href*="impultienda.ar/"]');if(!a||!window.goatcounter||!goatcounter.count)return;try{{var u=new URL(a.href),s=u.pathname.split("/").filter(Boolean).pop()||"",c=u.searchParams.get("utm_content")||"";goatcounter.count({{path:"click-checkout/"+s+"/"+c,title:location.pathname,event:true}})}}catch(x){{}}}},true)</script>
</head>
<body class="{tema}">
"""


def header(lang, alt=None, cta_k=None, pagina=""):
    U = I.UI[lang]
    otro = "en" if lang == "es" else "es"
    dest = (alt or {}).get(otro, "/en/" if otro == "en" else "/")
    nav = "".join(f'<a href="{u}">{E(t)}</a>' for t, u in U["nav"])
    cta = btn(cta_k, pagina + "-header", None, "btn") if cta_k else ""
    home = "/" if lang == "es" else "/en/"
    return f"""<header class="top"><div class="wrap">
<a class="logo" href="{home}"><i></i>{MARCA}</a>
<nav class="nav" aria-label="{'Principal' if lang == 'es' else 'Main'}">{nav}</nav>
<a class="lang" href="{dest}" hreflang="{otro}" lang="{otro}">{U['otro_idioma']}</a>{cta}
</div></header>
"""


ML_FORMS = {"es": "207041549238797817", "en": "207041637997610446"}


def lead_form(lang):
    """T35: captura de emails (MailerLite) a cambio de las descargas gratis."""
    es = lang == "es"
    h = "Descargas gratis + plantilla 2027 en tu correo" if es else "Free downloads + 2027 template in your inbox"
    p = "Deja tu correo y te enviamos el planner de enero 2027, la planilla de presupuesto y la calculadora de Mercado Libre." if es else "Enter your email and get the January 2027 habit tracker, the Etsy profit check and the client follow-up list."
    b, ok, er = ("Quiero las descargas", "¡Listo! Revisa tu correo (y la carpeta de spam).", "No se pudo enviar. Prueba de nuevo.") if es else ("Send me the files", "Done! Check your inbox (and spam folder).", "Could not send. Please try again.")
    rc = "Marca la casilla «No soy un robot» y vuelve a enviar." if es else "Tick the \u201cI\u2019m not a robot\u201d box and submit again."
    act = f"https://assets.mailerlite.com/jsonp/2873154/forms/{ML_FORMS[lang]}/subscribe"
    return f"""<section id="descargas-gratis" class="lead-form" style="padding:32px 0;background:#eef7f2"><div class="wrap center" style="max-width:640px">
<h2 style="margin:0 0 8px">{h}</h2><p style="margin:0 0 14px">{p}</p>
<form action="{act}" method="post" data-ok="{ok}" data-er="{er}" data-rc="{rc}" onsubmit="return mlSub(this)" style="display:flex;gap:8px;flex-wrap:wrap;justify-content:center">
<input type="email" name="fields[email]" required onfocus="mlRcLoad()" placeholder="{'tu@correo.com' if es else 'you@email.com'}" aria-label="Email" style="flex:1 1 240px;padding:12px;border:1px solid #bbb;border-radius:8px;font-size:16px">
<input type="hidden" name="ml-submit" value="1"><input type="hidden" name="anticsrf" value="true">
<div class="lf-rc" style="flex-basis:100%;display:flex;justify-content:center"></div><button class="btn" type="submit">{b}</button></form><p class="lf-msg" role="status" style="margin:10px 0 0;font-weight:600"></p></div></section>
<script>var ML_SK='6Lf1KHQUAAAAAFNKEX1hdSWCS3mRMv4FlFaNslaD';function mlRcLoad(){{if(window.__mlrc)return;window.__mlrc=1;var s=document.createElement('script');s.src='https://www.google.com/recaptcha/api.js?onload=mlRcOn&render=explicit';s.async=1;document.head.appendChild(s)}}function mlRcOn(){{document.querySelectorAll('.lf-rc').forEach(function(d){{d.dataset.w=grecaptcha.render(d,{{sitekey:ML_SK}})}})}}function mlSub(f){{var m=f.parentNode.querySelector('.lf-msg'),d=f.querySelector('.lf-rc');if(!window.grecaptcha||!grecaptcha.getResponse(+d.dataset.w)){{mlRcLoad();m.textContent=f.dataset.rc;return false}}fetch(f.action,{{method:'POST',body:new FormData(f)}}).then(function(r){{return r.json()}}).then(function(j){{if(j&&j.success){{m.textContent=f.dataset.ok;f.style.display='none';if(window.gtag)gtag('event','generate_lead')}}else{{m.textContent=f.dataset.er;grecaptcha.reset(+d.dataset.w)}}}}).catch(function(){{m.textContent=f.dataset.er}});return false}}</script>"""


def footer(lang, extra="", tools_js=False):
    U = I.UI[lang]
    prods = "".join(f'<a href="{ppath(k)}">{E(P[k]["corto"])}</a>' for k in I.ORDEN[lang])
    tools = "".join(f'<a href="{tool_path(t["id"], lang)}">{E(t[lang]["h1"])}</a>' for t in HERRAMIENTAS)
    gu = "".join(f'<a href="{gpath(g)}">{E(g["menu"])}</a>' for g in G.GUIAS if g["lang"] == lang)
    guias = f'<div><p class="fh">{U["foot_guias"]}</p><a href="/guias/">Todas las guías</a>{gu}' + "".join(f'<a href="/guias/{a["slug"]}/">{E(a["menu"])}</a>' for a in C.ARTICULOS) + "</div>" if lang == "es" else f'<div><p class="fh">{U["foot_guias"]}</p><a href="/en/guides/">All guides</a>{gu}</div>'
    tjs = f'<script src="/assets/herramientas.js?v={VER_T}" defer></script>' if tools_js and HAY_TOOLS_ASSETS else ""
    return f"""{extra}
{lead_form(lang)}
<footer><div class="wrap cols">
<div><p class="fh">{MARCA}</p><p>{U['foot_txt']}</p><p>{U['foot_legal']}</p><p><a href="{'/acerca/' if lang == 'es' else '/en/about/'}">{'Acerca de tukit' if lang == 'es' else 'About tukit'}</a></p><p id="reembolso"><b>{U['reemb_h']}.</b> {U['reemb_p']}</p></div>
<div><p class="fh">{U['foot_prod']}</p>{prods}</div>
<div><p class="fh">{U['foot_tools']}</p><a href="{U['tools_path']}">{U['tools_name']}</a>{tools}</div>
{guias}
{T36.footer_col(lang)}
</div><div class="wrap" style="text-align:center;padding:12px 0"><a href="https://startupbase.io/products/planisheets?utm_source=startupbase&utm_medium=badge&utm_campaign=launch-badge-light" target="_blank" rel="noopener noreferrer"><img src="https://statics.startupbase.io/site/badges/launched-on-sb.svg" alt="Launched on StartupBase" height="55" style="height:55px;width:auto;" loading="lazy" /></a> <a href="https://huzzler.so/products/CFfWZLT4iP/tukit-com-ar?utm_source=huzzler_product_website&utm_medium=badge&utm_campaign=free_listing" target="_blank" rel="noopener noreferrer"><img alt="Huzzler Embed Badge" src="https://huzzler.so/assets/images/embeddable-badges/featured.png" width="159" height="55" loading="lazy" /></a> <a href="https://fazier.com" target="_blank" rel="noopener"><img src="https://fazier.com/api/v1//public/badges/launch_badges.svg?badge_type=launched&theme=light" width="120" alt="Fazier badge" loading="lazy" /></a> <a href="https://www.indietools.app/products/planisheets" target="_blank" rel="noopener"><img src="https://www.indietools.app/badges/listed-on-indietools-light.png" alt="Listed on IndieTools" width="176" height="56" loading="lazy" /></a> <a href="https://shipybara.com/?ref=299e1df4-bc28-446c-8384-d411fd3faa2f" target="_blank" rel="noopener"><img src="https://shipybara.com/images/badges/shipybara-badge-light.svg" alt="Featured on Shipybara" width="150" height="54" loading="lazy" /></a> <a href="https://sumodir.com/item/planisheets-tukit" target="_blank" rel="dofollow"><img src="https://sumodir.com/badge.png" alt="Featured on SumoDir" width="200" height="54" loading="lazy" /></a> <a href="https://dofollow.tools/" target="_blank"><img src="https://dofollow.tools/badge/badge_light.svg" alt="Featured on Dofollow.Tools" width="200" height="54" loading="lazy" /></a><p style="font-size:12px;margin:6px 0 0;opacity:.75">Listado en: <a href="https://twelve.tools" target="_blank" rel="noopener">Twelve Tools</a> · <a href="https://launchtory.com/projects/tukit-com-ar" target="_blank" rel="noopener">Launchtory</a> · <a href="{'/encontranos/' if lang == 'es' else '/en/find-us/'}">{'Encontranos en la web' if lang == 'es' else 'Find us on the web'}</a></p></div></footer>
<script src="/assets/app.js?v={VER}" defer></script>
{tjs}
</body></html>
"""


def sticky(k, pagina, texto):
    url_btn = btn(k, pagina + "-sticky", f"USD {P[k]['precio']}", "btn")
    return f'<div class="sticky"><span>{E(texto)}</span>{url_btn}</div>'


def faq_html(faqs):
    return "".join(f'<details class="rv"><summary>{E(q)}</summary><p>{a}</p></details>' for q, a in faqs)


def stats_html(stats):
    return "".join(f'<div class="stat rv d{i % 4}"><b data-n="{n}" data-suf="{suf}">{n}{suf}</b><span>{E(t)}</span></div>' for i, (n, suf, t) in enumerate(stats))


def cards_html(items):
    return "".join(f'<div class="card rv d{i % 3}"><div class="ico">{ico}</div><h3>{E(t)}</h3><p>{d}</p></div>' for i, (ico, t, d) in enumerate(items))


def gal_html(imgs):
    return "".join(f'<figure class="rv d{i % 2}"><img src="/img/{f}.webp" alt="{E(a)}" width="960" height="540" loading="lazy" decoding="async"><figcaption>{E(a)}</figcaption></figure>' for i, (f, a) in enumerate(imgs))


def marquee(items):
    s = "".join(f"<span>{E(x)}</span>" for x in items)
    return f'<div class="marquee" aria-hidden="true"><div>{s}{s}</div></div>'


def prod_card(k, i):
    p = P[k]
    U = I.UI[p["lang"]]
    return f"""<a class="card prod {p['tema']} rv d{i % 3}" href="{ppath(k)}"><img src="/img/{p['img']}.webp" alt="{E(p['nombre'])}" width="960" height="540" loading="lazy">
<div class="in"><span class="tag">{E(p['tag'])}</span><h3>{E(p['nombre'])}</h3><p>{E(p['resumen'])}</p>
<div class="foot"><b>{precio_html(k)}</b><span class="btn sm">{U['ver_mas']} <span class="arr">→</span></span></div></div></a>"""


def tool_cards(lang, ids=None):
    out = ""
    for i, t in enumerate(HERRAMIENTAS):
        if ids and t["id"] not in ids:
            continue
        x = t[lang]
        out += f'<a class="card rv d{i % 3}" href="{tool_path(t["id"], lang)}" style="text-decoration:none;color:inherit"><div class="ico">{x.get("ico", t.get("ico", "🧮"))}</div><h3>{E(x["h1"])}</h3><p>{E(x["desc"])}</p></a>'
    return out + (T62.card(lang) + T64.card(lang) if not ids else "")  # T62: calculadora de gastos en pareja


def demo_html(k):
    """Demo interactiva de la landing: la herramienta gratis correspondiente (T20) o la demo del CRM."""
    lang = P[k]["lang"]
    tid = I.DEMO.get(k)
    if tid and tid in TOOLS:
        return TOOLS[tid][lang]["tool_html"], True
    if k == "crm":
        return CRM_DEMO, False
    return "", False


CRM_DEMO = """<div class="tool" id="crm-demo"><form onsubmit="return false">
<label>Deal 1 value (USD)<input type="number" inputmode="decimal" value="3000" min="0" data-v></label>
<label>Stage<select data-s><option value=".1">Lead (10%)</option><option value=".3">Proposal sent (30%)</option><option value=".6" selected>Negotiation (60%)</option><option value=".9">Verbal yes (90%)</option></select></label>
<label>Deal 2 value (USD)<input type="number" inputmode="decimal" value="1200" min="0" data-v></label>
<label>Stage<select data-s><option value=".1">Lead (10%)</option><option value=".3" selected>Proposal sent (30%)</option><option value=".6">Negotiation (60%)</option><option value=".9">Verbal yes (90%)</option></select></label>
<label>Deal 3 value (USD)<input type="number" inputmode="decimal" value="800" min="0" data-v></label>
<label>Stage<select data-s><option value=".1" selected>Lead (10%)</option><option value=".3">Proposal sent (30%)</option><option value=".6">Negotiation (60%)</option><option value=".9">Verbal yes (90%)</option></select></label>
</form><div class="out" aria-live="polite"><div class="row"><span>Open pipeline</span><b id="crm-open">$5,000</b></div>
<div>Expected revenue (weighted)</div><div class="res" id="crm-exp">$2,240</div>
<p class="note">Each deal counts its value × its chance to close. Example percentages; in the CRM you set your own stages.</p>{cta}</div></div>"""


# ------------------------------------------------------------------ escritura
def write(path, s):
    out = os.path.join(RAIZ, path.strip("/"), "index.html") if path.endswith("/") else os.path.join(RAIZ, path.lstrip("/"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(s)
    return out


def related_tools(k):
    lang = P[k]["lang"]
    ids = [t for t in I.LANDINGS[k].get("tools", []) if t in TOOLS]
    if not ids:
        return ""
    U = I.UI[lang]
    return f"""<section class="alt"><div class="wrap"><div class="center"><div class="kicker rv">{U['k_tools']}</div></div><div class="grid">{tool_cards(lang, ids)}</div></div></section>"""


def suma(k):
    """Precio por separado de lo que incluye un pack: es lo único que se muestra tachado (suma real)."""
    inc = P[k].get("incluye")
    return sum(float(P[x]["precio"]) for x in inc) if inc else None


def ck(k):
    u = CHECKOUTS.get(k, (None,))[0]
    return u.split("/checkout/")[1].split("?")[0] if u and "/checkout/" in u else None


def precio_html(k):
    if ck(k) and PR.regular(ck(k)):   # T73: precio regular tachado + precio de lanzamiento (fecha real)
        return PR.html(ck(k), P[k]["lang"])
    t = suma(k)
    return (f'<s class="was" style="opacity:.6;font-size:.65em;font-weight:500">USD {t:g}</s> ' if t and t > float(P[k]["precio"]) else "") + f"USD {P[k]['precio']}"


def kit_block(k, pagina):
    for n, btxt in (("kit", "Ver el kit"), ("bundle", "See the bundle")):
        if k in P[n]["incluye"] and CHECKOUTS[n][0]:
            kit = P[n]
            return f"""<section><div class="wrap"><div class="final rv"><div class="pill">{'Kit' if n == 'kit' else 'Bundle'}</div>
<h2>{E(kit['nombre'])}: {' + '.join(E(P[x]['corto']) for x in kit['incluye'])}</h2><p>{E(kit['resumen'])} {precio_html(n)}.</p>
<a class="btn big" href="{ppath(n)}">{btxt} <span class="arr">→</span></a></div></div></section>"""
    return ""


# ------------------------------------------------------------------ landing
def landing(k):
    p, L = P[k], I.LANDINGS[k]
    lang, U = p["lang"], I.UI[p["lang"]]
    path = ppath(k)
    pag = "lp-" + p["slug"].split("/")[-1]
    home = "/" if lang == "es" else "/en/"
    schemas = [product_ld(k, L["desc"]), faq_ld(L["faq"]), crumbs_ld([(MARCA, home), (p["corto"], path)])]
    demo, usa_tools = demo_html(k)
    demo = demo.replace("{cta}", f'<div class="cta-in"><p>{E(p["resumen"])}</p>{btn(k, pag + "-demo", None, "btn")}</div>')
    alt = {lang: path}
    if k in I.ALT:
        alt[I.ALT[k]["lang"]] = "/" + I.ALT[k]["slug"] + "/"
    h = head(lang, L["title"], L["desc"], path, p["og"], p["tema"], schemas, alt=alt, tools_css=usa_tools)
    h += header(lang, alt, k, pag)
    if "incluye" in p:
        inc = "".join(prod_card(x, i) for i, x in enumerate(p["incluye"]))
        kit_prods = f'<section class="alt"><div class="wrap"><div class="grid two">{inc}</div></div></section>'
    else:
        kit_prods = ""
    h += f"""<main>
<section class="hero"><span class="blob a"></span><span class="blob b"></span><div class="wrap">
<div><div class="pill">{L['pill']}</div><h1>{L['h1']}</h1><p class="lead">{L['lead']}</p>
<ul class="chips">{''.join(f'<li>{E(c)}</li>' for c in L['chips'])}</ul>
<div class="cta-row">{btn(k, pag + '-hero')}<div class="price">{precio_html(k)}<small>{U['pago']}</small><small class="garantia">✓ {U['garantia']}</small></div></div></div>
<div class="hero-shot"><img src="/img/{p['img']}.webp" alt="{E(L['hero_alt'])}" width="960" height="540" fetchpriority="high"></div>
</div></section>
{f'''<section class="alt tool-sec" id="demo"><div class="wrap"><div class="kicker rv">{U['k_demo']}</div><h2 class="rv">{L['demo_h']}</h2><p class="sub rv">{L['demo_sub']}</p>
<div class="rv">{demo}</div></div></section>''' if demo else ''}
{marquee(L['marquee'])}
<section><div class="wrap center"><h2 class="rv">{L['stats_h']}</h2><div class="stats">{stats_html(L['stats'])}</div></div></section>
{kit_prods}
<section><div class="wrap"><div class="kicker rv">{U['k_feat']}</div><h2 class="rv">{L['feat_h']}</h2>
<div class="grid">{cards_html(L['features'])}</div></div></section>
<section class="alt"><div class="wrap"><div class="kicker rv">{U['k_gal']}</div><h2 class="rv">{L['gal_h']}</h2>
<div class="gal">{gal_html(L['gal'])}</div></div></section>
<section><div class="wrap grid two" style="align-items:center">
<div class="rv"><div class="kicker">{U['k_inc']}</div><h2>{L['inc_h']}</h2><ul class="check">{''.join(f'<li>{x}</li>' for x in L['incluye'])}</ul></div>
<div class="card rv d1"><h3>{E(p['nombre'])}</h3><p style="margin-bottom:14px">{E(p['resumen'])}</p>
<p class="price" style="font-size:2rem;color:var(--fg)">{precio_html(k)}</p><p style="margin-bottom:8px">{U['pago_card']}</p><p style="margin-bottom:16px"><b>✓ {U['garantia']}</b>. <a href="#reembolso">{U['reemb_h']}</a></p>{btn(k, pag + '-incluye')}</div>
</div></section>
{gratis_block(k, pag)}
{kit_block(k, pag)}
<section class="alt"><div class="wrap"><div class="center"><div class="kicker rv">{U['k_faq']}</div><h2 class="rv">{U['faq_h']}</h2></div>
<div class="faq">{faq_html(L['faq'])}</div></div></section>
{related_tools(k)}
<section><div class="wrap"><div class="final rv"><span class="blob a"></span><h2>{L['final_h']}</h2><p>{L['final_p']}</p>{btn(k, pag + '-final')}</div></div></section>
</main>"""
    h += footer(lang, sticky(k, pag, L["sticky"]), tools_js=usa_tools)
    URLS.append((path, "0.9", alt))
    return write(path, h)


CRM_DEMO_ES = (CRM_DEMO.replace("Deal 1 value (USD)", "Propuesta 1, valor (USD)").replace("Deal 2 value (USD)", "Propuesta 2, valor (USD)")
               .replace("Deal 3 value (USD)", "Propuesta 3, valor (USD)").replace(">Stage<", ">Etapa<").replace("Lead (10%)", "Contacto (10%)")
               .replace("Proposal sent (30%)", "Propuesta enviada (30%)").replace("Negotiation (60%)", "Negociación (60%)").replace("Verbal yes (90%)", "Sí verbal (90%)")
               .replace("Open pipeline", "Propuestas abiertas").replace("Expected revenue (weighted)", "Ingreso esperado (ponderado)")
               .replace("Each deal counts its value × its chance to close. Example percentages; in the CRM you set your own stages.",
                        "Cada propuesta cuenta su valor × su probabilidad de cierre. Porcentajes de ejemplo; en el CRM defines tus etapas."))


def landing_alt(k):
    """T34: página 2027 del producto en el otro idioma: herramienta gratis arriba, botón al mismo checkout."""
    p, A = P[k], I.ALT[k]
    lang, U = A["lang"], I.UI[A["lang"]]
    path, main = "/" + A["slug"] + "/", ppath(k)
    alt = {p["lang"]: main, lang: path}
    pag = "lp-" + A["slug"].split("/")[-1]
    home = "/" if lang == "es" else "/en/"
    tid = A.get("demo")
    if tid and tid in TOOLS:
        demo, usa_tools = TOOLS[tid][lang]["tool_html"], True
    elif k == "crm":
        demo, usa_tools = (CRM_DEMO_ES if lang == "es" else CRM_DEMO), False
    else:
        demo, usa_tools = "", False
    comprar = U["buy_price"].format(p=p["precio"])
    demo = demo.replace("{cta}", f'<div class="cta-in"><p>{E(A["lead"])}</p>{btn(k, pag + "-demo", comprar, "btn")}</div>')
    ld_p = product_ld(k, A["desc"])
    ld_p["name"] = A["h1"]
    ld_p["offers"]["url"] = SITE + path
    schemas = [ld_p, faq_ld(A["faq"]), crumbs_ld([(MARCA, home), (A["h1"], path)])]
    demo_sec = ""
    if demo:
        demo_sec = (f'<section class="alt tool-sec" id="demo"><div class="wrap"><div class="kicker rv">{U["k_demo"]}</div><h2 class="rv">{E(A["demo_h"])}</h2>'
                    f'<p class="sub rv">{E(A["demo_sub"])}</p>\n<div class="rv">{demo}</div></div></section>')
    ver = "Ver la página completa del producto" if lang == "es" else "See the full product page"
    h = head(lang, A["title"], A["desc"], path, p["og"], p["tema"], schemas, alt=alt, tools_css=usa_tools)
    h += header(lang, alt, None, pag)
    h += f"""<main>
<section class="hero"><span class="blob a"></span><span class="blob b"></span><div class="wrap">
<div><div class="pill">{E(p['tag'])} · 2027</div><h1>{E(A['h1'])}</h1><p class="lead">{E(A['lead'])}</p>
<ul class="chips">{''.join(f'<li>{E(c)}</li>' for c in A['chips'])}</ul>
<div class="cta-row">{btn(k, pag + '-hero', comprar)}<div class="price">{precio_html(k)}<small>{U['pago']}</small><small class="garantia">✓ {U['garantia']}</small></div></div>
<p class="meta" style="margin-top:10px">{E(A['nota'])}</p></div>
<div class="hero-shot"><img src="/img/{p['img']}.webp" alt="{E(A['h1'])}" width="960" height="540" fetchpriority="high"></div>
</div></section>
{demo_sec}
<section><div class="wrap"><div class="kicker rv">{U['k_feat']}</div><div class="grid">{cards_html(A['features'])}</div></div></section>
<section class="alt"><div class="wrap"><div class="center"><div class="kicker rv">{U['k_faq']}</div><h2 class="rv">{U['faq_h']}</h2></div>
<div class="faq">{faq_html(A['faq'])}</div></div></section>
<section><div class="wrap"><div class="final rv"><span class="blob a"></span><h2>{E(A['final_h'])}</h2><p>{E(A['final_p'])}</p>{btn(k, pag + '-final', comprar)}<p style="margin-top:12px"><a href="{main}">{ver}</a></p></div></div></section>
</main>"""
    h += footer(lang, sticky(k, pag, A["h1"][:60]), tools_js=usa_tools)
    URLS.append((path, "0.8", alt))
    return write(path, h)




# ------------------------------------------------------------------ home
def alt2027_items(lang):
    return [(I.ALT[k]["h1"], "/" + I.ALT[k]["slug"] + "/") for k in I.ALT if I.ALT[k]["lang"] == lang]


def alt2027(lang):
    it = alt2027_items(lang)
    if not it:
        return ""
    h2, sub = ("Plantillas para 2027", "Cada plantilla con su herramienta gratis para probar antes de comprar.") if lang == "es" else ("Templates for 2027", "Each template with a free tool to try before you buy.")
    links = "".join(f'<a class="btn ghost" style="margin:6px;white-space:normal;max-width:100%" href="{u}">{E(t)}</a>' for t, u in it)
    return f'<section id="plantillas-2027"><div class="wrap center"><h2 class="rv">{h2}</h2><p class="sub rv">{sub}</p><p>{links}</p></div></section>'


def home(lang):
    H, U = I.HOME[lang], I.UI[lang]
    path = "/" if lang == "es" else "/en/"
    alt = {"es": "/", "en": "/en/"}
    schemas = [{"@context": "https://schema.org", "@type": "WebSite", "name": MARCA, "url": SITE + path, "inLanguage": lang},
               {"@context": "https://schema.org", "@type": "Organization", "name": MARCA, "url": SITE + "/", "logo": SITE + "/favicon.svg"},
               faq_ld(H["faq"])]
    og = P[I.ORDEN[lang][0]]["og"]
    h = head(lang, H["title"], H["desc"], path, og, "", schemas, alt)
    h += header(lang, alt)
    cards = "".join(prod_card(k, i) for i, k in enumerate(I.ORDEN[lang]))
    otro = "en" if lang == "es" else "es"
    otros = "".join(f'<a href="{ppath(k)}" lang="{otro}">{E(P[k]["nombre"])}</a> · ' for k in I.ORDEN[otro]).rstrip(" · ")
    hub, vt = ("/guias/", "Ver todas las guías") if lang == "es" else ("/en/guides/", "See all guides")
    guias = f"""<section><div class="wrap"><div class="center"><h2 class="rv">{H['guias_h']}</h2><p class="sub rv">{H['guias_p']}</p></div><div class="grid">{guia_cards(lang)}</div><p class="center" style="margin-top:24px"><a class="btn ghost" href="{hub}">{vt}</a></p></div></section>"""
    h += f"""<main>
<section class="hero"><span class="blob a"></span><span class="blob b"></span><div class="wrap">
<div><div class="pill">{H['pill']}</div><h1>{H['h1']}</h1><p class="lead">{H['lead']}</p>
<div class="cta-row"><a class="btn big inv" href="#productos">{'Ver las plantillas' if lang == 'es' else 'See the templates'} <span class="arr">→</span></a><a class="btn ghost" href="{U['tools_path']}">{U['tools_name']}</a></div></div>
<div class="hero-shot"><img src="/img/{H['hero_img'][0]}.webp" alt="{E(H['hero_img'][1])}" width="960" height="540" fetchpriority="high"></div>
</div></section>
{marquee(H['marquee'])}
<section id="productos"><div class="wrap"><div class="center"><h2 class="rv">{H['prod_h']}</h2><p class="sub rv">{H['prod_sub']}</p></div>
<div class="grid">{cards}</div></div></section>
{alt2027(lang)}
{T60.bloque_home(lang)}
{T36.hubs_html(lang)}
<section class="alt"><div class="wrap"><div class="center"><h2 class="rv">{H['tools_h']}</h2><p class="sub rv">{H['tools_sub']}</p></div>
<div class="grid">{tool_cards(lang)}</div></div></section>
{gratis_lista(lang, "home-" + lang)}
<section><div class="wrap center"><h2 class="rv">{H["en_h"]}</h2><p class="sub rv">{H['en_p']}</p><p>{otros}</p></div></section>
{guias}
<section class="alt"><div class="wrap"><div class="center"><h2 class="rv">{I.UI[lang]['faq_h']}</h2></div><div class="faq">{faq_html(H['faq'])}</div></div></section>
</main>"""
    h += footer(lang)
    URLS.append((path, "1.0", alt))
    return write(path, h)


# ------------------------------------------------------------------ herramientas (T20)
def tool_page(t, lang):
    x, U = t[lang], I.UI[lang]
    path = tool_path(t["id"], lang)
    alt = {"es": tool_path(t["id"], "es"), "en": tool_path(t["id"], "en")}
    home = "/" if lang == "es" else "/en/"
    k = t["producto"][lang]
    p = P[k]
    pag = "tool-" + t["id"]
    schemas = [{"@context": "https://schema.org", "@type": "WebApplication", "name": x["h1"], "description": x["desc"], "url": SITE + path,
                "applicationCategory": "BusinessApplication" if t["id"] in ("etsy", "ml", "amazon", "shopify") else "UtilitiesApplication",
                "operatingSystem": "Any", "inLanguage": lang, "isAccessibleForFree": True,
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "dateModified": x.get("revisado", HOY),
                "publisher": {"@type": "Organization", "name": MARCA}},
               crumbs_ld([(MARCA, home), (U["tools_name"], U["tools_path"]), (x["h1"], path)])]
    if x.get("faq"):
        schemas.append(faq_ld(x["faq"]))
    tema = {"etsy": "t-etsy", "ml": "t-ml", "presupuesto": "t-fin", "planner": "t-age", "goals": "t-goal", "crm": "t-crm"}.get(k, "")
    h = head(lang, x["title"], x["desc"], path, p["og"], tema, schemas, alt, tools_css=True)
    h += header(lang, alt)
    rev = x.get("revisado", HOY)
    rev_txt = U["revisado"].format(f=fecha_txt(rev, lang))
    fuentes = "".join(f'<li><a href="{E(u)}" rel="nofollow noopener" target="_blank">{E(n)}</a></li>' for n, u in x.get("fuentes", []))
    misma_lengua = p["lang"] == lang
    cta_p = U["cta_tool_p"].format(n=p["nombre"], r=p["resumen"])
    if not misma_lengua:
        cta_p += " (" + ("en español" if lang == "en" else "en inglés") + ")"
    gr = f'<p style="margin-top:16px"><a href="{gratis_url(k, pag + "-" + lang)}" rel="nofollow noopener" data-gratis="{k}" style="color:inherit;text-decoration:underline">{E(GRATIS[k]["nombre"])} →</a></p>' if misma_lengua and k in GRATIS else ""
    cta = f"""<section><div class="wrap"><div class="final rv {p['tema']}"><h2>{U['cta_tool_h']}</h2><p>{E(cta_p)}</p>
<div class="cta-row" style="justify-content:center">{btn(k, pag + '-' + lang)}<a class="btn ghost" href="{ppath(k)}">{U['cta_tool_btn'].format(n=E(p['corto']))}</a></div>{gr}</div></div></section>"""
    calc_cta = ""
    if t["id"] == "etsy" and lang == "en" and CHECKOUTS[k][0]:   # T68: botón directo al checkout (Show HN)
        u = CHECKOUTS[k][0] + "?utm_source=calculadora&utm_medium=tool&utm_campaign=etsy-fee-calculator&utm_content=tool-etsy-en"
        calc_cta = f'<section><div class="wrap" style="text-align:center"><a class="btn big" href="{E(u)}" rel="nofollow noopener" data-buy="calc-{k}">Get the full spreadsheet (USD {E(P[k]["precio"])}) <span class="arr">→</span></a><p class="meta" style="margin-top:8px">{E(p["resumen"])} 7-day money-back guarantee.</p></div></section>\n'
    otras = [o for o in HERRAMIENTAS if o["id"] != t["id"]][:3]
    h += f"""<main>
<section class="tool-hero"><div class="wrap"><div class="crumbs"><a href="{home}">{U['home_name']}</a> › <a href="{U['tools_path']}">{U['tools_name']}</a></div>
<h1>{x['h1']}</h1><p class="lead">{x['lead']}</p><p class="meta">{rev_txt}</p></div></section>
<section class="tool-sec"><div class="wrap">{x['tool_html']}</div></section>
{calc_cta}{T11.cta_tool() if t["id"] == "etsy" and lang == "en" else ""}{T12.cta_tool() if t["id"] == "ml" and lang == "es" else ""}{cta}
<section><div class="wrap"><article class="art" style="padding-top:0">{x['cuerpo_html']}
{f'<h2>{U["k_faq"]}</h2><div class="faq">{faq_html(x["faq"])}</div>' if x.get('faq') else ''}
{f'<h2>{U["fuentes"]}</h2><ul class="src">{fuentes}</ul><p class="meta">{rev_txt}</p>' if fuentes else ''}
</article></div></section>
<section class="alt"><div class="wrap"><div class="center"><div class="kicker">{U['k_tools']}</div></div><div class="grid">{tool_cards(lang, [o['id'] for o in otras])}</div></div></section>
</main>"""
    h += footer(lang, tools_js=True)
    URLS.append((path, "0.9", alt))
    return write(path, h)


MESES = {"es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
         "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]}


def fecha_txt(iso, lang):
    y, m, d = (int(v) for v in iso.split("-"))
    return f"{d} de {MESES['es'][m - 1]} de {y}" if lang == "es" else f"{MESES['en'][m - 1]} {d}, {y}"


def tools_hub(lang):
    U = I.UI[lang]
    path = U["tools_path"]
    alt = {"es": "/herramientas/", "en": "/en/tools/"}
    home = "/" if lang == "es" else "/en/"
    if lang == "es":
        t, d, h1, sub = ("Calculadoras gratis: comisiones, presupuesto y gastos 2027",
                         "Calculadoras gratis de comisiones de Etsy y Mercado Libre, presupuesto 50/30/20, ahorro, calendario 2027 con festivos y habit tracker para imprimir.",
                         "Herramientas gratis", "Calculadoras y plantillas para imprimir que funcionan en el navegador, sin registrarte. Con fuentes oficiales y fecha de revisión.")
    else:
        t, d, h1, sub = ("Free tools: fee calculators, budget, savings and 2027 printables",
                         "Free Etsy and Mercado Libre fee calculators, 50/30/20 budget, savings goal calculator, printable 2027 calendar with holidays and habit tracker.",
                         "Free tools", "Calculators and printables that run in your browser, no sign-up. Official sources and review date on every tool.")
    schemas = [crumbs_ld([(MARCA, home), (U["tools_name"], path)]),
               {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
                   {"@type": "ListItem", "position": i + 1, "url": SITE + tool_path(x["id"], lang), "name": x[lang]["h1"]} for i, x in enumerate(HERRAMIENTAS)]}]
    h = head(lang, t, d, path, P[I.ORDEN[lang][0]]["og"], "", schemas, alt)
    h += header(lang, alt)
    h += f"""<main><section><div class="wrap"><div class="crumbs"><a href="{home}">{U['home_name']}</a> › {U['tools_name']}</div><h1>{h1}</h1>
<p class="sub">{sub}</p><div class="grid" style="margin-top:30px">{tool_cards(lang)}</div></div></section>{gratis_lista(lang, "tools-" + lang)}</main>"""
    h += footer(lang)
    URLS.append((path, "0.8", alt))
    return write(path, h)


# ------------------------------------------------------------------ guías extra (es)
ML_TOOL_PATH = None


def articulo(a):
    k, p = a["prod"], P[a["prod"]]
    path, pag = f"/guias/{a['slug']}/", "guia-" + a["slug"][:40]
    schemas = [{"@context": "https://schema.org", "@type": "Article", "headline": a["h1"], "description": a["desc"],
                "image": [f"{SITE}/img/{p['og']}"], "datePublished": a["fecha"], "dateModified": a["fecha"], "inLanguage": "es",
                "author": {"@type": "Organization", "name": MARCA},
                "publisher": {"@type": "Organization", "name": MARCA, "logo": {"@type": "ImageObject", "url": SITE + "/favicon.svg"}},
                "mainEntityOfPage": SITE + path},
               crumbs_ld([(MARCA, "/"), ("Guías", "/guias/"), (a["h1"], path)])]
    if a.get("faq"):
        schemas.append(faq_ld(a["faq"]))
    promo = f"""<aside class="promo"><img src="/img/{p['img']}.webp" alt="{E(p['nombre'])}" width="960" height="540" loading="lazy">
<div><h3>{E(p['nombre'])}</h3><p>{E(p['resumen'])}</p>{btn(k, pag + '-{pos}', None, 'btn')} <a href="{ppath(k)}" style="margin-left:10px">Ver detalles</a></div></aside>"""
    cuerpo = a["cuerpo"](lambda pos: promo.replace("{pos}", pos), lambda txt, pos: btn(k, pag + "-" + pos, txt, "btn"))
    faq = f'<h2>Preguntas frecuentes</h2><div class="faq">{faq_html(a["faq"])}</div>' if a.get("faq") else ""
    fuentes = "".join(f'<li><a href="{E(u)}" rel="nofollow noopener" target="_blank">{E(t)}</a></li>' for t, u in a.get("fuentes", []))
    h = head("es", a["title"], a["desc"], path, p["og"], p["tema"], schemas, og_type="article")
    h += header("es")
    h += f"""<main><article class="art">
<div class="crumbs"><a href="/">Inicio</a> › <a href="/guias/">Guías</a></div>
<h1>{a['h1']}</h1><div class="meta">Actualizado el {a['fecha_txt']} · {a['min']} min de lectura</div>
{cuerpo}
{faq}
{'<h2>Fuentes</h2><ul class="src">' + fuentes + '</ul>' if fuentes else ''}
{promo.replace('{pos}', 'final')}
</article></main>"""
    h += footer("es", sticky(k, pag, p["corto"]))
    if ML_TOOL_PATH:
        h = h.replace('href="/calculadora-mercado-libre/"', f'href="{ML_TOOL_PATH}"')
    URLS.append((path, "0.6", {"es": path}))
    return write(path, h)


# ------------------------------------------------------------------ guías universales es/en (T29, textos en guias.py)
def gpath(g):
    return f"/guias/{g['slug']}/" if g["lang"] == "es" else f"/en/guides/{g['slug']}/"


def guia_cards(lang, excluir=None):
    gs = [g for g in G.GUIAS if g["lang"] == lang and g["slug"] != excluir]
    return "".join(f'<a class="card rv d{i % 3}" href="{gpath(g)}" style="text-decoration:none;color:inherit"><div class="ico">{g["ico"]}</div><h3>{E(g["h1"])}</h3><p>{E(g["desc"])}</p></a>' for i, g in enumerate(gs))


class Ayudas:
    """Lo que guias.py usa para armar cada cuerpo."""
    def __init__(self, k, pag):
        self.k, self.pag, self.lang, self.prod = k, pag, P[k]["lang"], ppath(k)
        self.demo = CRM_DEMO.replace("{cta}", "")

    def tool(self, tid):
        n = TOOLS[tid][self.lang]["h1"]
        return f'<a href="{tool_path(tid, self.lang)}">{E(n if tid == "etsy" else n.lower() if self.lang == "en" else n[0].lower() + n[1:])}</a>'

    def comprar(self, pos="medio"):
        return f'<p style="text-align:center">{btn(self.k, self.pag + "-" + pos, None, "btn")}</p>'

    def img(self, f, alt):
        return f'<p><img src="/img/{f}.webp" alt="{E(alt)}" width="960" height="540" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:16px"></p>'

    def gratis(self):
        if self.k not in GRATIS:
            return ""
        g, t = GRATIS[self.k], GT[self.lang]
        return f'''<aside class="promo"><img src="/img/gratis-{self.k}.webp" alt="{E(g['nombre'])}" width="1280" height="720" loading="lazy">
<div><h3>{E(g['nombre'])}</h3><p>{E(g['descripcion'])} {t['n']}</p><a class="btn" href="{gratis_url(self.k, self.pag)}" rel="nofollow noopener" data-gratis="{self.k}">{t['b']} <span class="arr">→</span></a></div></aside>'''


def guia(g):
    lang, k = g["lang"], g["prod"]
    p, U, path = P[k], I.UI[lang], gpath(g)
    home, hub = ("/", "/guias/") if lang == "es" else ("/en/", "/en/guides/")
    pag = ("guia-" if lang == "es" else "guide-") + g["slug"][:40]
    f = fecha_txt(G.FECHA, lang)
    schemas = [{"@context": "https://schema.org", "@type": "Article", "headline": g["h1"], "description": g["desc"],
                "image": [f"{SITE}/img/{p['og']}"], "datePublished": G.FECHA, "dateModified": G.FECHA, "inLanguage": lang,
                "author": {"@type": "Organization", "name": MARCA, "url": SITE + home},
                "publisher": {"@type": "Organization", "name": MARCA, "logo": {"@type": "ImageObject", "url": SITE + "/favicon.svg"}},
                "mainEntityOfPage": SITE + path},
               crumbs_ld([(MARCA, home), (U["foot_guias"], hub), (g["h1"], path)]), faq_ld(g["faq"])]
    fuentes = "".join(f'<li><a href="{E(u)}" rel="nofollow noopener" target="_blank">{E(t)}</a></li>' for t, u in g.get("fuentes", []))
    meta = f"Actualizado el {f} · {g['min']} min de lectura" if lang == "es" else f"Updated {f} · {g['min']} min read"
    h = head(lang, g["title"], g["desc"], path, p["og"], p["tema"], schemas, og_type="article", tools_css=True) + header(lang)
    h += f"""<main><article class="art">
<div class="crumbs"><a href="{home}">{U['home_name']}</a> › <a href="{hub}">{U['foot_guias']}</a></div>
<h1>{E(g['h1'])}</h1><div class="meta">{meta}</div>
{g['cuerpo'](Ayudas(k, pag))}
<h2>{U['k_faq']}</h2><div class="faq">{faq_html(g['faq'])}</div>
{f'<h2>{"Fuentes" if lang == "es" else "Sources"}</h2><ul class="src">{fuentes}</ul>' if fuentes else ''}
<aside class="promo"><img src="/img/{p['img']}.webp" alt="{E(p['nombre'])}" width="960" height="540" loading="lazy">
<div><h3>{E(p['nombre'])}</h3><p>{E(p['resumen'])}</p>{btn(k, pag + '-final', None, 'btn')} <a href="{ppath(k)}" style="margin-left:10px">{U['ver_detalles']}</a></div></aside>
</article>
<section class="alt"><div class="wrap"><div class="center"><div class="kicker">{U['k_tools']}</div></div><div class="grid two">{tool_cards(lang, g['tools'])}</div></div></section>
<section><div class="wrap"><div class="center"><div class="kicker">{U['foot_guias']}</div></div><div class="grid two">{guia_cards(lang, g['slug'])}</div></div></section></main>"""
    h += footer(lang, sticky(k, pag, p["corto"]))
    URLS.append((path, "0.8", {lang: path}))
    return write(path, h)


def guides_hub():
    path, U, H = "/en/guides/", I.UI["en"], I.HOME["en"]
    alt = {"es": "/guias/", "en": path}
    h = head("en", "Guides: Etsy Pricing, Client Tracking and Habits | " + MARCA, H["guias_p"], path, P["etsy"]["og"], "", [crumbs_ld([(MARCA, "/en/"), ("Guides", path)])], alt)
    h += header("en", alt) + f"""<main><section><div class="wrap"><div class="crumbs"><a href="/en/">Home</a> › Guides</div><h1>{H['guias_h']}</h1>
<p class="sub">{H['guias_p']}</p><div class="grid" style="margin-top:30px">{guia_cards('en')}</div></div></section></main>""" + footer("en")
    URLS.append((path, "0.6", alt))
    return write(path, h)


def guias_index():
    path = "/guias/"
    t = "Guías para organizar tus gastos, tu año y tus hábitos | " + MARCA
    d = "Guías paso a paso con ejemplos: organizar los gastos del mes, planificar el año 2027, hacer un habit tracker y armar una planilla en Excel."
    alt = {"es": path, "en": "/en/guides/"}
    h = head("es", t, d, path, P["presupuesto"]["og"], "", [crumbs_ld([(MARCA, "/"), ("Guías", path)])], alt)
    h += header("es", alt)
    cards = "".join(f'<a class="card rv d{i % 3}" href="/guias/{a["slug"]}/" style="text-decoration:none;color:inherit"><div class="ico">{a["ico"]}</div><h3>{E(a["h1"])}</h3><p>{E(a["desc"])}</p></a>'
                    for i, a in enumerate(C.ARTICULOS))
    h += f"""<main><section><div class="wrap"><div class="crumbs"><a href="/">Inicio</a> › Guías</div><h1>Guías paso a paso</h1>
<p class="sub">Con ejemplos resueltos y fórmulas para copiar. Sirven en cualquier país y moneda.</p>
<div class="grid" style="margin-top:30px">{guia_cards("es")}</div>
<h2 style="margin-top:50px">Guías extra</h2><p class="sub">Varias son sobre Argentina; para otros países usa las <a href="/herramientas/">herramientas gratis</a>, que traen selector de país.</p>
<div class="grid" style="margin-top:30px">{cards}</div></div></section></main>"""
    h += footer("es")
    URLS.append((path, "0.6", alt))
    return write(path, h)


# ------------------------------------------------------------------ redirecciones, sitemap, 404
def redirect(old, new):
    h = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{MARCA}</title>
<link rel="canonical" href="{SITE}{new}"><meta name="robots" content="noindex,follow"><meta http-equiv="refresh" content="0; url={new}">
<script>location.replace("{new}"+location.search+location.hash)</script></head>
<body><p><a href="{new}">{SITE}{new}</a></p></body></html>"""
    return write(old, h)


def sitemap():
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for u, pr, alt in URLS:
        links = ""
        if len(alt) > 1:
            links = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{v}"/>' for l, v in sorted(alt.items()))
            links += f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{alt["es"]}"/>'
        sm.append(f"  <url><loc>{SITE}{u}</loc><lastmod>{HOY}</lastmod><priority>{pr}</priority>{links}</url>")
    sm.append("</urlset>")
    open(os.path.join(RAIZ, "sitemap.xml"), "w").write("\n".join(sm) + "\n")
    open(os.path.join(RAIZ, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")


def notfound():
    U = I.UI["es"]
    h = head("es", "Página no encontrada | " + MARCA, "La página que buscas no existe.", "/404.html", P["presupuesto"]["og"], robots="noindex")
    h += header("es") + f"""<main><section><div class="wrap center"><h1>{U['no_encontrada']}</h1><p class="sub">{U['no_encontrada_p']}</p>
<a class="btn big" href="/">{U['ir_inicio']}</a> <a class="btn ghost" href="/en/">English</a></div></section></main>""" + footer("es")
    # T60: sin canonical (GoatCounter lo usaba y perdía la URL rota); registrar la ruta real
    # y redirigir solo si la URL normalizada coincide con una página; si no, sugerir parecidas.
    h = re.sub(r'<link rel="canonical"[^>]*>\n?', "", h)
    rutas = json.dumps(sorted({u for u, _, _ in URLS}))
    js = """<script>(function(){var R=%s,p=location.pathname,q=decodeURIComponent(p).toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g,"")
.replace(/index\\.html?$|\\.html?$/,"").replace(/[^a-z0-9\\/-]+/g,"-").replace(/\\/+/g,"/").replace(/[-.]+(\\/|$)/g,"$1");if(q.slice(-1)!="/")q+="/";
window.goatcounter={path:"404"+p+location.search,title:"404 "+document.referrer};
if(R.indexOf(q)>=0&&q!=p){location.replace(q+location.search+location.hash);return}
var t=q.split(/[\\/-]/).filter(Boolean);document.addEventListener("DOMContentLoaded",function(){var s=R.map(function(r){var n=0;t.forEach(function(w){if(w.length>1&&r.indexOf(w)>=0)n+=w.length});return[n,r]}).filter(function(x){return x[0]>3}).sort(function(a,b){return b[0]-a[0]}).slice(0,5);
if(!s.length)return;var u=document.createElement("ul");u.className="sub";s.forEach(function(x){var li=document.createElement("li"),a=document.createElement("a");a.href=x[1];a.textContent="tukit.com.ar"+x[1];li.appendChild(a);u.appendChild(li)});var w=document.querySelector("main .wrap");w&&w.appendChild(u)})})()</script>""" % rutas
    h = h.replace('<script data-goatcounter', js + '<script data-goatcounter', 1)
    open(os.path.join(RAIZ, "404.html"), "w").write(h)


def enlaces():
    """trafico/enlaces.md: qué URL poner en Pinterest, YouTube e Impultienda (con UTM por canal) — T26."""
    dest = os.path.normpath(os.path.join(RAIZ, "../../trafico/enlaces.md"))
    filas = []
    for k in I.ORDEN["es"] + I.ORDEN["en"]:
        filas.append((P[k]["nombre"], ppath(k), I.LANDINGS[k]["kw"], P[k]["lang"]))
        if k in I.ALT:
            A = I.ALT[k]
            filas.append((A["h1"], "/" + A["slug"] + "/", A["title"].split(":")[0].split(" (")[0].lower(), A["lang"]))
    for t in HERRAMIENTAS:
        for lang in ("es", "en"):
            filas.append((t[lang]["h1"], tool_path(t["id"], lang), t[lang].get("kw", ""), lang))
    filas += [(g["h1"], gpath(g), g["kw"], g["lang"]) for g in G.GUIAS]
    utm = lambda u, src, med: f"{SITE}{u}?utm_source={src}&utm_medium={med}&utm_campaign=planisheets"
    out = ["# Enlaces al sitio Planisheets (generado por sitio/planillas-agendas-ar/_gen/build.py)", "",
           f"Sitio: {SITE}/ (español neutro) y {SITE}/en/ (inglés). Actualizado: {HOY}.", "",
           "Regla: cada pin, video o página de Impultienda enlaza a la página del sitio del MISMO tema e idioma, con su UTM de canal.",
           "Los botones de compra del sitio ya llevan al checkout de Impultienda con utm_source=sitio.", ""]
    for canal, src, med in (("Pinterest (link de destino de cada pin)", "pinterest", "social"),
                            ("YouTube (descripción y comentario fijado)", "youtube", "video"),
                            ("Impultienda (tiendas/landings: footer o bloque 'Herramientas gratis')", "impultienda", "referral")):
        out += [f"## {canal}", "", "| Página | Idioma | Keyword | Enlace |", "|---|---|---|---|"]
        out += [f"| {n} | {l} | {kw} | {utm(u, src, med)} |" for n, u, kw, l in filas]
        out.append("")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "w", encoding="utf-8").write("\n".join(out) + "\n")
    return dest


def main():
    global ML_TOOL_PATH
    if "ml" in TOOLS:
        ML_TOOL_PATH = tool_path("ml", "es")
    if not CHECKOUTS["kit"][0]:   # sin checkout del kit internacional: no se publica su landing
        I.ORDEN["es"].remove("kit")
        shutil.rmtree(os.path.join(RAIZ, P["kit"]["slug"]), ignore_errors=True)
    hechos = [home("es"), home("en")]
    for lang in ("es", "en"):
        for k in I.ORDEN[lang]:
            hechos.append(landing(k))
    for k in I.ALT:
        if k != "kit" or "kit" in I.ORDEN["es"]:
            hechos.append(landing_alt(k))
    if HERRAMIENTAS:
        for lang in ("es", "en"):
            hechos.append(tools_hub(lang))
            for t in HERRAMIENTAS:
                hechos.append(tool_page(t, lang))
    hechos.append(guias_index())
    hechos.append(guides_hub())
    for g in G.GUIAS:
        hechos.append(guia(g))
    for a in C.ARTICULOS:
        hechos.append(articulo(a))
    hechos += T36.construir(sys.modules[__name__])
    hechos += T50.construir(sys.modules[__name__])
    hechos += T60.construir(sys.modules[__name__])
    hechos += T62.construir(sys.modules[__name__])
    hechos += T64.construir(sys.modules[__name__])
    hechos += T78.construir(sys.modules[__name__])
    hechos += T79.construir(sys.modules[__name__])
    hechos += T80.construir(sys.modules[__name__])
    hechos += T11.construir(sys.modules[__name__])
    hechos += __import__('dinero_vida').construir(sys.modules[__name__])  # Dinero y vida (despido, hijos, deudas)
    hechos += T12.construir(sys.modules[__name__])
    hechos += __import__('t90').construir(sys.modules[__name__])  # Acerca de / About
    hechos += __import__('t52').construir(sys.modules[__name__])  # Encontranos en la web / Find us
    hechos += __import__('t4_gsc1030').construir(sys.modules[__name__])  # T4: URL nueva del ciclo GSC 10-30 (trafico/gsc-10-30.csv)
    hechos += __import__('t98_landings').construir(sys.modules[__name__])  # T98: landings de kits + Semana Santa/puentes 2027 (páginas nuevas)
    hechos += __import__('t84_enlaces').construir(sys.modules[__name__])  # T84: calculadoras insertables + estudios citables (páginas nuevas)
    hechos += __import__('t9').aplicar(sys.modules[__name__])  # T9: previews reales, qué incluye, demo gratis
    # URLs viejas (sitio AR del 14/12/2026) -> universales
    viejas = {"/planilla-gastos-mensuales-excel/": ppath("presupuesto"), "/agenda-2027-imprimible-pdf/": ppath("planner"),
              "/calculadora-mercado-libre/": ML_TOOL_PATH or ppath("ml"),
              "/en/planner-2027-pdf/": "/en/2027-planners/printable-planner-2027/",
              "/finanzas-2027/": "/presupuesto-2027-excel/", "/agenda-2027/": "/agenda-2027-semanal-para-imprimir/",
              "/regalos/": "/kit-organiza-tu-2027/", "/about-us/": "/en/about/"}
    for o, n in viejas.items():
        redirect(o, n)
    sitemap()
    notfound()
    enlaces()
    __import__("t77").aplicar(RAIZ)  # T77: línea de compra temprana
    __import__("t90").aplicar(RAIZ)  # T90: conversión páginas top Google
    __import__("t95").aplicar(RAIZ)  # T95: bloque calendarios por país
    __import__("t91").aplicar(RAIZ)  # T91: títulos/meta para CTR (trafico/ctr-titulos.csv)
    __import__("t96").aplicar(RAIZ)  # T96: enlazado interno hacia páginas con impresiones (trafico/enlazado-interno.csv)
    __import__("t97").aplicar(RAIZ)  # T97: ampliar páginas en posición 5-20 de GSC (FAQ/tabla) + enlaces contextuales + Acerca (trafico/gsc-oportunidades.csv)
    __import__("t4_gsc1030").aplicar(RAIZ)  # T4: después de t96/t97, no pisa páginas en medición
    __import__("t98_landings").aplicar(RAIZ)  # T98: enlace en /guias/ a las páginas de feriados
    for h in hechos:
        print("ok", os.path.relpath(h, RAIZ))
    sin = [k for k, (u, _) in CHECKOUTS.items() if not u and k != "kit"]
    if not CHECKOUTS["kit"][0]:
        print("AVISO: kit sin checkout en _checkouts.json -> landing del kit no publicada")
    print("checkouts:", {k: (u or "—") for k, (u, _) in CHECKOUTS.items()})
    if sin:
        print("AVISO: sin checkout (botón 'Disponible muy pronto'):", ", ".join(sin))
    print(f"{len(URLS)} URLs en sitemap.xml; robots.txt, 404.html, {len(viejas)} redirecciones")


if __name__ == "__main__":
    main()
