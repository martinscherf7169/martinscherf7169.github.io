"""T73: precios de lanzamiento. Fuente única: productos/_checkouts.json ("precio" = lo que cobra el checkout,
"precio_regular" = precio regular que se muestra tachado, "lanzamiento_hasta" = fecha real en que se sube al regular).
Tabla y comparables de mercado: operacion/precios.md."""
import json
import os
from datetime import date

_F = os.path.normpath(os.path.join(os.path.dirname(__file__), "../../../productos/_checkouts.json"))
_D = {d["slug"]: d for d in json.load(open(_F, encoding="utf-8")) if not d.get("gratis")}


def _n(x):
    return f"{float(x):g}"


def precio(slug):
    return _n(_D[slug]["precio"])


def regular(slug):
    """Precio regular (str) solo si la promo de lanzamiento sigue vigente; si no, None."""
    d = _D.get(slug, {})
    r, h = d.get("precio_regular"), d.get("lanzamiento_hasta")
    if not r or not h or date.today() > date.fromisoformat(h) or float(r) <= float(d["precio"]):
        return None
    return _n(r)


def hasta(slug):
    return _D[slug]["lanzamiento_hasta"]


def usd(slug):
    return f"USD {precio(slug)}"


def nota(slug, lang):
    if not regular(slug):
        return ""
    y, m, d = hasta(slug).split("-")
    return f"Precio de lanzamiento hasta el {d}/{m}/{y}" if lang == "es" else f"Launch price until {date(int(y), int(m), int(d)):%b} {int(d)}, {y}"


def html(slug, lang, nota_tag="small"):
    """'<s>USD 8</s> USD 4' + nota de lanzamiento (en <small> por defecto; nota_tag=None la omite)."""
    r = regular(slug)
    s = (f'<s class="was" style="opacity:.6;font-size:.65em;font-weight:500" aria-label="{"Precio regular" if lang == "es" else "Regular price"}">USD {r}</s> ' if r else "") + usd(slug)
    if r and nota_tag:
        s += f'<{nota_tag} class="lanz" style="display:block;font-size:.8rem;font-weight:600;color:#b45309;margin-top:2px">{nota(slug, lang)}</{nota_tag}>'
    return s


def offer_extra(slug):
    """Campos extra del schema Offer: el precio cobrado vale hasta el fin del lanzamiento."""
    return {"priceValidUntil": hasta(slug)} if regular(slug) else {}
