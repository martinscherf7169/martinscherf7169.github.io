"""T95: PDFs gratis de los calendarios 2027 por país (anual + 12 meses). Uso: python3 _gen/t95_archivos.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import t60_archivos as A  # noqa: E402
from t95_datos import PAISES  # noqa: E402

for c in PAISES:
    F = A.fer_iso(c["fer"])
    tam = "A4 landscape" if c["tam_txt"] == "A4" else "letter landscape"
    t = (f"Calendario <span class='k'>2027</span> · {c['nombre']}" if c["lang"] == "es" else f"{c['nombre']} <span class='k'>2027</span> Calendar · public holidays")
    A.pdf(c["archivo"], A.anual(c["lang"], F, t) + A.mensuales(c["lang"], F), tam, "190mm",
          (f"Calendario 2027 {c['nombre']}" if c["lang"] == "es" else f"{c['nombre']} 2027 calendar"))
