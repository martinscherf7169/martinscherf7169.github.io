"""T64: genera los PDF gratis de cena de Navidad/Año Nuevo (ES/EN) en /descargas y _gen/t64_datos.json (banco de comidas,
ingredientes y cantidades de la cena) a partir de productos/_build/comidas*.py. Correr con productos/.venv-build/bin/python."""
import os, sys, json
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, os.path.join(RAIZ, "..", "..", "productos", "_build"))
import comidas as CM, comidas_pdf as CP
PDF = {"es": "planificador-cena-navidad-ano-nuevo.pdf", "en": "christmas-dinner-planner-printable.pdf"}
URL = {"es": "tukit.com.ar/planificador-de-comidas-2027/", "en": "tukit.com.ar/en/meal-planner-2027/"}
if __name__ == "__main__":
    for l in ("es", "en"):
        CP.render(*CP.html_navidad(l, URL[l]), os.path.join(RAIZ, "descargas", PDF[l]))
    d = {"ing": CM.ING, "cats": CM.CATS, "comidas": CM.COMIDAS, "inv": CP.INVITADOS,
         "cena": {l: [[n, xs, cat] for n, xs, cat in CP.cantidades(l)] for l in ("es", "en")},
         "crono": {l: CP.TXN[l]["crono_items"] for l in ("es", "en")}}
    json.dump(d, open(os.path.join(AQUI, "t64_datos.json"), "w"), ensure_ascii=False)
    print("ok t64_datos.json")
