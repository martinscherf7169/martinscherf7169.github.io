"""Checklists PDF gratis de la sección Dinero y vida (28/12/2026). Uso: python3 _gen/dinero_vida_archivos.py (no lo llama build.py)."""
import html
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from t60_archivos import pdf  # noqa: E402
import dinero_vida as DV  # noqa: E402

CSS = ("<style>.pg{padding:10mm 12mm;font-family:sans-serif;color:#18203a}h1{font:800 22px sans-serif;margin:0 0 6px}p.s{font-size:12px;color:#555;margin:0 0 12px}"
       "ul{list-style:none;padding:0;margin:0}li{display:flex;gap:10px;align-items:flex-start;font-size:13.5px;padding:7px 0;border-bottom:1px solid #ddd}"
       "li:before{content:'';flex:0 0 14px;height:14px;border:1.8px solid #18203a;border-radius:3px;margin-top:1px}"
       ".n{margin-top:14px;font-size:10.5px;color:#666;border-top:2px solid #b45309;padding-top:8px}.u{font-size:11px;color:#18203a;margin-top:6px;font-weight:700}</style>")
for p in DV.P:
    es = p["lang"] == "es"
    av = DV.AVISO[p["g"] if p["g"] == "despido" else f'{p["g"]}_{p["lang"]}'].replace("<b>", "").replace("</b>", "")
    li = "".join(f"<li>{html.escape(x)}</li>" for x in p["check"])
    sub = "Marcá cada punto. Notas al dorso." if es else "Tick each item. Notes on the back."
    url = "tukit.com.ar" + DV.path(p)
    pdf(p["pdf"], CSS + f'<div class="pg"><h1>{html.escape(p["pdf_t"])}</h1><p class="s">{sub}</p><ul>{li}</ul><p class="n">{html.escape(av)}</p><p class="u">{url}</p></div>',
        "A4" if es else "letter", "270mm", p["pdf_t"])
