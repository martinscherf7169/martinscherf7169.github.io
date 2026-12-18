"""T77: línea de compra temprana (debajo del H1/lead) en el destino de /finanzas-2027/ (ES/EN) y 4 calculadoras gratis ES/EN.
Post-proceso sobre el HTML ya escrito: el producto es el del checkout que la página ya promociona (primer enlace
impultienda.ar/checkout/<slug>), y nombre/precios/fecha salen de productos/_checkouts.json vía precios.py (nada hardcodeado).
utm_content=top -> el listener T67 cuenta el evento GoatCounter click-checkout/<slug>/top."""
import html
import json
import os
import re

import precios as PR
from datos import CHECKOUTS_JSON, UTM

PAGINAS = ["presupuesto-2027-excel", "en/2027-budget-template",
           "herramientas/calculadora-regla-50-30-20", "herramientas/calculadora-de-ahorro",
           "herramientas/calculadora-salir-de-deudas", "herramientas/calculadora-gastos-en-pareja",
           "en/tools/50-30-20-budget-calculator", "en/tools/savings-goal-calculator",
           "en/tools/debt-payoff-calculator", "en/tools/split-expenses-couple-calculator"]
_D = {d["slug"]: d for d in json.load(open(CHECKOUTS_JSON, encoding="utf-8")) if not d.get("gratis")}
# Sin producto de pareja en inglés: la calculadora EN ofrece el producto EN más afín (no el ES que enlaza la página).
FORZAR = {"en/tools/split-expenses-couple-calculator": "debt-payoff-planner-2027"}
TX = {"es": ("Versión completa", "Ver la planilla"), "en": ("Full version", "Get the spreadsheet")}


def linea(slug, lang):
    d = _D[slug]
    url = d["checkout_url"] + "?" + UTM.format(lang=lang, pagina="top")
    pre, cta = TX[lang]
    nota = PR.nota(slug, lang)
    return (f'<div class="t77-top" data-t77="{slug}" style="margin:14px 0 4px;padding:10px 12px;border:1px solid rgba(0,0,0,.12);border-radius:10px;'
            f'display:flex;flex-wrap:wrap;gap:6px 12px;align-items:center;font-size:.92rem;background:rgba(255,255,255,.6)">'
            f'<span style="flex:1 1 220px"><b>{pre}:</b> {html.escape(d["nombre"])} · {PR.html(slug, lang, nota_tag=None)}'
            + (f'<span style="display:block;font-size:.8rem;color:#b45309;font-weight:600">{nota}</span>' if nota else "")
            + f'</span><a class="btn" style="padding:8px 14px;font-size:.9rem" href="{html.escape(url)}" rel="nofollow noopener" data-buy="top-{slug}">{cta} →</a></div>')


def aplicar(root):
    hechos = []
    for p in PAGINAS:
        f = os.path.join(root, p, "index.html")
        s = open(f, encoding="utf-8").read()
        if "t77-top" in s:
            continue
        m = re.search(r'impultienda\.ar/checkout/([a-z0-9-]+)', s)
        lang = "en" if p.startswith("en/") else "es"
        slug = FORZAR.get(p) or (m.group(1) if m else None)
        if slug not in _D:
            print("T77 AVISO sin checkout:", p); continue
        h1 = s.index("</h1>")
        lead = re.compile(r'<p class="lead">.*?</p>', re.S).search(s, h1)
        pos = lead.end() if lead and lead.start() - h1 < 400 else h1 + 5
        s = s[:pos] + linea(slug, lang) + s[pos:]
        open(f, "w", encoding="utf-8").write(s)
        hechos.append(p)
    print("T77 línea top en", len(hechos), "páginas")
    return hechos
