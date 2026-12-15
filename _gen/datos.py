"""Datos del sitio Planisheets: URLs, UTM y checkouts.
Los checkouts se leen de productos/_checkouts.json (lo escribe el hilo T15). Regenerar: python3 _gen/build.py"""
import json
import os

SITE = "https://martinscherf7169.github.io"   # raíz (repo martinscherf7169.github.io)
MARCA = "Planisheets"
UTM = "utm_source=sitio&utm_medium=organico&utm_campaign=planisheets-{lang}&utm_content={pagina}"
CHECKOUTS_JSON = os.path.normpath(os.path.join(os.path.dirname(__file__), "../../../productos/_checkouts.json"))

# Checkouts ya conocidos y probados (T10/T11). Solo se usan si _checkouts.json no trae el producto.
CONOCIDOS = {}


def _url_de(v):
    if isinstance(v, str):
        return v, None
    if isinstance(v, dict):
        u = v.get("checkout") or v.get("checkout_url") or v.get("url")
        pr = v.get("precio") or v.get("price") or v.get("precio_usd") or v.get("price_usd")
        return u, (str(pr).replace(".0", "") if pr not in (None, "") else None)
    return None, None


def cargar_checkouts(productos):
    """Devuelve {key: (url|None, precio|None)} buscando cada producto por sus 'ids' en _checkouts.json.
    Acepta {id: url}, {id: {checkout|url, precio|price}}, {"productos": {...}} o una lista de dicts con 'id'/'producto'/'slug'."""
    crudo = {}
    if os.path.exists(CHECKOUTS_JSON):
        data = json.load(open(CHECKOUTS_JSON, encoding="utf-8"))
        if isinstance(data, dict) and isinstance(data.get("productos"), (dict, list)):
            data = data["productos"]
        if isinstance(data, list):
            for d in data:
                for c in ("id", "producto", "carpeta", "slug", "key"):
                    if d.get(c):
                        crudo[str(d[c])] = d
        elif isinstance(data, dict):
            crudo = data
    out = {}
    for k, p in productos.items():
        url = precio = None
        for i in p["ids"]:
            if i in crudo:
                url, precio = _url_de(crudo[i])
                if url:
                    break
        if not url and k in CONOCIDOS:
            url = CONOCIDOS[k]
        if url and not url.startswith("https://"):
            url = None
        out[k] = (url, precio)
    return out
