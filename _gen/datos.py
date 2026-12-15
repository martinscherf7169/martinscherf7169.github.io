"""Datos del sitio: URLs, checkouts, productos. Editá acá y corré: python3 _gen/build.py"""

SITE = "https://martinscherf7169.github.io"   # raíz (repo martinscherf7169.github.io)
MARCA = "Planillas y Agendas AR"
UTM = "utm_source=sitio&utm_medium=organico&utm_campaign=sitio-pyaar&utm_content={pagina}"
CHECKOUT_BASE = "https://planillas-agendas-ar.impultienda.ar/checkout/"

PRODUCTOS = {
    "fin": dict(
        slug="planilla-gastos-mensuales-excel",
        checkout=CHECKOUT_BASE + "finanzas-personales-2027",
        nombre="Finanzas Personales 2027 Argentina",
        corto="Planilla de gastos 2027",
        precio="6",
        img="finanzas-01-portada", og="og-finanzas.jpg", tema="t-fin", tag="Excel + Google Sheets",
        resumen="La planilla de gastos mensuales pensada para Argentina: cuotas de tarjeta, aguinaldo y ahorro en dólares, con resumen anual automático.",
    ),
    "age": dict(
        slug="agenda-2027-imprimible-pdf",
        checkout=CHECKOUT_BASE + "agenda-2027-argentina",
        nombre="Agenda 2027 Argentina",
        corto="Agenda 2027 para imprimir",
        precio="5",
        img="agenda-01-portada", og="og-agenda.jpg", tema="t-age", tag="PDF A4, A5 y tablet",
        resumen="Agenda y planner 2027 en PDF con los feriados nacionales de Argentina ya marcados. Incluye de regalo la Agenda Docente 2027.",
    ),
    "ml": dict(
        slug="calculadora-mercado-libre",
        checkout=CHECKOUT_BASE + "rentabilidad-mercado-libre",
        nombre="Planilla de Rentabilidad para Mercado Libre",
        corto="Rentabilidad Mercado Libre",
        precio="12",
        img="rentabilidad-01-portada", og="og-rentabilidad.jpg", tema="t-ml", tag="Excel + Google Sheets",
        resumen="Cargás precio y costo, y te dice cuánto ganás de verdad en cada venta de Mercado Libre y cuál es tu precio mínimo.",
    ),
}

# Pack "Kit Organización 2027" (lo arma el hilo T11 dentro de Impultienda).
# Cuando exista, poné acá la URL REAL del checkout y corré el build: aparece en la home y en las landings de Finanzas y Agenda.
PACK = dict(
    checkout=None,   # ej.: CHECKOUT_BASE + "<slug-real-del-pack>"  — NO inventar
    nombre="Kit Organización 2027",
    precio="9",
    incluye=["fin", "age"],
    resumen="Finanzas Personales 2027 + Agenda 2027 Argentina juntas.",
)
