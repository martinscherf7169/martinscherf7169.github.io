"""Textos del sitio. Datos verificados: ver comentarios y la sección Fuentes de cada guía."""
import precios as PR  # noqa: E402  (T73)

# ====================================================================== herramientas interactivas

def tool_ml(cta):
    cats = [("Accesorios para vehículos", 14.5), ("Alimentos y bebidas", 14), ("Bebés", 14), ("Belleza y cuidado personal", 15),
            ("Celulares y teléfonos", 16), ("Computación", 15.5), ("Deportes y fitness", 16), ("Electrónica, audio y video", 16),
            ("Herramientas", 14.5), ("Hogar, muebles y jardín", 14), ("Juegos y juguetes", 13.5), ("Libros, revistas y comics", 14),
            ("Mascotas", 16.5), ("Ropa y accesorios", 15.5), ("Salud y equipamiento médico", 15)]
    opts = "".join(f'<option value="{v}"{" selected" if n.startswith("Electrónica") else ""}>{n} · {str(v).replace(".", ",")} %</option>' for n, v in cats)
    cuo = [("Sin cuotas", 0), ("Cuotas con interés bajo", 5), ("3 cuotas sin interés", 8.5), ("6 cuotas sin interés", 12.9),
           ("9 cuotas sin interés", 17.3), ("12 cuotas sin interés", 20.8)]
    copts = "".join(f'<option value="{v}"{" selected" if v == 12.9 else ""}>{n} (+{str(v).replace(".", ",")} %)</option>' for n, v in cuo)
    return f"""<div class="tool">
<form id="calc-ml" autocomplete="off">
<label>Precio de venta ($)<input id="p" inputmode="decimal" value="52.900"></label>
<label>Costo del producto ($)<input id="c" inputmode="decimal" value="24.000"></label>
<label>Categoría (cargo por vender)<select id="cat">{opts}</select></label>
<label>Cuotas<select id="cuo">{copts}</select></label>
<label>Envío a tu cargo ($) <small style="font-weight:400">— se completa solo (0,3 kg, reputación verde); puedes cambiarlo</small><input id="env" inputmode="decimal" value=""></label>
<div class="grid" style="grid-template-columns:repeat(3,1fr);gap:10px">
<label>Public. %<input id="pub" inputmode="decimal" value="5"></label>
<label>IIBB %<input id="iibb" inputmode="decimal" value="1,5"></label>
<label>Empaque $<input id="emp" inputmode="decimal" value="300"></label></div>
</form>
<div class="out" aria-live="polite">
<div>Tu ganancia neta por venta</div><div class="res" id="o-gan">$ 0</div><div id="o-margen" style="color:var(--muted)"></div>
<div class="bar" id="o-bar" style="margin:10px 0 4px"></div>
<div class="legend"><span><b style="background:#1d4ed8"></b>Cargos ML</span><span><b style="background:#93a4d8"></b>Envío</span><span><b style="background:#f59e0b"></b>Publicidad, impuestos, empaque</span><span><b style="background:#9ca3af"></b>Costo</span><span><b style="background:#16a34a"></b>Ganancia</span></div>
<div class="row"><span>− Cargo por vender</span><span id="o-cargo"></span></div>
<div class="row"><span>− Costo por ofrecer cuotas</span><span id="o-cuo"></span></div>
<div class="row"><span>− Costo fijo por unidad</span><span id="o-cf"></span></div>
<div class="row"><span>− Envío a tu cargo</span><span id="o-env"></span></div>
<div class="row tot"><span>Te deposita ML (aprox.)</span><span id="o-dep"></span></div>
<div class="row"><span>− Publicidad, IIBB y empaque</span><span id="o-otros"></span></div>
<div class="row"><span>− Costo del producto</span><span id="o-costo"></span></div>
<div id="o-min" style="font-weight:600;margin-top:6px"></div>
<div class="cta-in"><p><b>¿Vendes muchos productos?</b> La Planilla de Rentabilidad para Mercado Libre aplica este tipo de cálculo a todo tu catálogo (edición con tarifas de México). Para Argentina, usa la <a href="/calculadora-mercado-libre/">calculadora gratis</a> con las tarifas de tu cuenta.</p>{cta}</div>
<p class="note">Tarifas de la ayuda oficial de Mercado Libre Argentina relevadas el 14/12/2026. El cargo por categoría es orientativo: confírmalo en tu cuenta.</p>
</div></div>"""


def tool_pres(cta):
    return f"""<div class="tool">
<form id="calc-pres" autocomplete="off">
<label>Ingreso neto del mes ($)<input id="ing" inputmode="decimal" value="1.200.000"></label>
<label>Gastos fijos: alquiler, expensas, servicios, prepaga ($)<input id="fij" inputmode="decimal" value="480.000"></label>
<label>Cuotas de tarjeta que vencen este mes ($)<input id="cuot" inputmode="decimal" value="150.000"></label>
<label>Gastos variables: súper, salidas, transporte ($)<input id="var" inputmode="decimal" value="330.000"></label>
<p class="note" style="margin:0">Los valores de ejemplo son inventados: pon los tuyos. No se guarda ni se envía nada.</p>
</form>
<div class="out" aria-live="polite">
<div>Te queda para ahorrar</div><div class="res" id="o-libre">$ 0</div>
<div class="bar" id="o-bar2" style="margin:10px 0 4px"></div>
<div class="legend"><span><b style="background:#12833f"></b>Necesidades (fijos + cuotas)</span><span><b style="background:#f5b400"></b>Variables</span><span><b style="background:#22c55e"></b>Ahorro</span></div>
<div class="row"><span>Necesidades</span><span id="o-nec"></span></div>
<div class="row"><span>Gastos variables</span><span id="o-des"></span></div>
<div class="row"><span>Ahorro</span><span id="o-aho"></span></div>
<p id="o-msg" style="margin-top:10px;font-weight:600"></p>
<div class="cta-in"><p>La plantilla Presupuesto Personal 2027 hace esto <b>todos los meses</b>, en cualquier moneda: reparte cada compra en cuotas (pagos a plazos) en los meses que vienen y sigue tus metas de ahorro.</p>{cta}</div>
</div></div>"""


def tool_cal(cta):
    return f"""<div class="cal-wrap">
<div class="cal" id="cal"><div class="cal-head"><button type="button" id="cal-prev" aria-label="Mes anterior">‹</button><h3 id="cal-mes">Enero 2027</h3><button type="button" id="cal-next" aria-label="Mes siguiente">›</button></div>
<div class="cal-grid"></div><ul class="cal-list"></ul>
<p class="note" style="font-size:.8rem;color:var(--muted);margin:8px 0 0"><span style="display:inline-block;width:12px;height:12px;border-radius:3px;background:var(--p);vertical-align:middle"></span> Feriado nacional &nbsp; <span style="display:inline-block;width:12px;height:12px;border-radius:3px;background:var(--soft);vertical-align:middle"></span> Día no laborable</p></div>
<div><h3><span id="findes-n">8</span> fines de semana largos en 2027</h3><p style="color:var(--muted);font-size:.92rem">Calculados con los feriados de la Ley 27.399. Faltan los días no laborables con fines turísticos, que el Gobierno todavía no publicó.</p>
<div class="finde" id="findes"></div>
<div class="cal" style="margin-top:16px;padding:18px"><p style="margin:0 0 10px">Anota estos feriados en la edición neutral del Planner 2027 (PDF para imprimir o digital) y planifica tu año.</p>{cta}</div></div>
</div>"""


def tool_sac(cta):
    return f"""<div class="tool" style="margin:24px 0">
<form id="calc-sac" autocomplete="off">
<label>Mejor sueldo bruto mensual del semestre ($)<input id="sueldo" inputmode="decimal" value="1.000.000"></label>
<label>Semestre<select id="sem"><option value="1">1.º semestre 2027 (enero a junio · 181 días)</option><option value="2">2.º semestre 2027 (julio a diciembre · 184 días)</option></select></label>
<label>Días trabajados en el semestre (vacío = completo)<input id="dias" inputmode="numeric" value=""></label>
</form>
<div class="out" aria-live="polite"><div>Aguinaldo bruto</div><div class="res" id="o-sac">$ 0</div>
<div class="row"><span>Neto aproximado (−17 % de aportes)</span><span id="o-sacn"></span></div>
<div class="row"><span id="o-sacd"></span><span></span></div>
<p class="note">No incluye la retención de Impuesto a las Ganancias, que solo aplica a algunos sueldos.</p>
<div class="cta-in"><p>En la plantilla Presupuesto Personal 2027 puedes registrar el aguinaldo como un ingreso extra en el mes en que lo cobras, para que entre en tu presupuesto.</p>{cta}</div></div></div>"""


# ====================================================================== HOME
HOME = dict(
    title="Planillas Excel y Agenda 2027 para Argentina | Planillas y Agendas AR",
    desc="Planilla de gastos 2027, agenda 2027 para imprimir con feriados de Argentina y calculadora de ganancia para Mercado Libre. Excel, Google Sheets y PDF.",
    h1="Planillas y agendas 2027 pensadas para Argentina",
    lead="Cuotas de la tarjeta, aguinaldo, dólares, feriados con traslados y comisiones de Mercado Libre: archivos listos para usar, que hacen las cuentas por ti.",
    marquee=["Cuotas de tarjeta mes a mes", "Feriados 2027 de Argentina", "Ahorro en dólares", "Comisiones de Mercado Libre",
             "Excel y Google Sheets", "PDF A4, A5 y tablet", "Descarga inmediata", "Aguinaldo automático"],
    stats=[(10, "", "hojas conectadas en la planilla de finanzas"), (102, "", "páginas por formato de la agenda"),
           (200, "", "publicaciones de ML en una planilla"), (3, "", "formatos de agenda: A4, A5 y tablet")],
    features=[("🇦🇷", "Hechas para Argentina", "Nada de plantillas de España o México: cuotas sin interés, aguinaldo, dólar, IIBB y feriados con la ley argentina."),
              ("⚡", "Sin saber Excel", "Cargas en las celdas amarillas y todo lo demás se calcula solo. Cada archivo trae un ejemplo completo y una guía."),
              ("📱", "Excel, Sheets o papel", "Las planillas funcionan en Excel, Google Sheets (gratis, también en el celular) y LibreOffice. La agenda, impresa o en la tablet.")],
    faq=[("¿Cómo los recibo?", "Pagas en el checkout seguro de Impultienda y te llega el producto por email inmediatamente después de la compra."),
         ("¿Cómo se paga?", "Con tarjeta de débito o crédito, en un pago único. Los precios están en dólares (USD)."),
         ("¿Necesito Excel?", "No. Las planillas también funcionan en Google Sheets, que es gratis, y en LibreOffice."),
         ("¿Son suscripciones?", "No. Pagas una vez y el archivo es tuyo.")],
)

# ====================================================================== LANDINGS
LANDINGS = {
    "fin": dict(
        pagina="landing-finanzas",
        title="Planilla de Gastos Mensuales Excel 2027 (Argentina) | Cuotas, Aguinaldo y Dólares",
        desc="Planilla de gastos mensuales en Excel y Google Sheets para Argentina: cuotas de tarjeta, aguinaldo, ahorro en dólares, presupuesto 50/30/20 y resumen anual 2027.",
        pill="Excel + Google Sheets · 2027",
        h1="Planilla de gastos mensuales en Excel, hecha para Argentina",
        lead="Las cuotas de la tarjeta caen solas en su mes, el aguinaldo se calcula solo y ves cuántos dólares ahorraste. Cargas en las celdas amarillas; el resto es automático.",
        chips=["Cuotas de tarjeta", "Aguinaldo", "Ahorro en USD", "Regla 50/30/20", "Resumen anual"],
        hero_alt="Planilla de finanzas personales 2027 para Argentina en Excel",
        marquee=["Ingresos y egresos", "Cuotas que se arrastran mes a mes", "Presupuesto vs. real", "Ajuste por inflación opcional",
                 "Ahorro en dólares", "Calculadora de aguinaldo", "Regla 50/30/20", "Gráficos anuales"],
        stats_h="Todo tu año en una sola planilla",
        stats=[(10, "", "hojas conectadas"), (12, "", "meses + resumen anual"), (2, "", "aguinaldos calculados solos"), (3, "", "archivos: vacía, ejemplo y guía")],
        tool_h="Mini presupuesto: ¿cuánto te queda este mes?",
        tool_sub="Pon tus números y mira cómo te va con la regla 50/30/20. Es una muestra de lo que hace la planilla.",
        tool=tool_pres, tool_cta="Quiero la planilla completa",
        feat_h="Pensada para cómo manejamos el dinero en Argentina",
        features=[("💳", "Cuotas que se arrastran", "Cargas el total y la cantidad de cuotas, y cada cuota cae sola en su mes. Incluye las compras de 2026 que siguen en 2027."),
                  ("📊", "Presupuesto vs. real", "Por categoría, con alertas cuando te pasas. Si quieres, el presupuesto se ajusta por inflación."),
                  ("💵", "Ahorro en dólares", "Con el tipo de cambio que cargues: saldo, precio promedio de compra y cuánto valen hoy en pesos."),
                  ("🎁", "Aguinaldo", "Calculadora de aguinaldo de junio y diciembre."),
                  ("⚖️", "Regla 50/30/20", "Para saber si tus gastos están equilibrados entre necesidades, gustos y ahorro."),
                  ("📈", "Resumen anual con gráficos", "Ingresos vs. gastos, en qué se va el dinero y dólares acumulados.")],
        gal_h="Así se ve por dentro",
        gal=[("finanzas-02-resumen-anual", "Resumen anual con gráficos de ingresos y gastos"), ("finanzas-03-cuotas", "Cuotas de tarjeta repartidas mes a mes"),
             ("finanzas-04-dolares", "Ahorro en dólares con precio promedio y valor en pesos"), ("finanzas-01-portada", "Planilla de finanzas personales 2027")],
        inc_h="Una descarga, tres archivos",
        incluye=["La planilla <b>vacía</b>, lista para usar (.xlsx).", "La misma planilla con <b>un año de ejemplo</b> cargado, para ver cómo queda.",
                 "<b>Guía de uso en PDF</b>, con el paso a paso para usarla en Google Sheets y en el celular.",
                 "Funciona en Excel (Windows y Mac), Google Sheets y LibreOffice."],
        faq=[("¿Funciona en Google Sheets y en el celular?", "Sí. La guía explica en 3 pasos cómo subirla a Google Sheets, que es gratis y se usa desde el celular."),
             ("¿Tengo que saber Excel?", "No. Cargas los datos en las celdas amarillas y todo lo demás se calcula solo. Además trae una versión de ejemplo completa."),
             ("¿Sirve para cuotas que empecé a pagar en 2026?", "Sí. Puedes cargar las compras de 2026 que siguen teniendo cuotas en 2027 y caen en el mes que corresponde."),
             ("¿Cómo la recibo?", "Después de pagar en el checkout de Impultienda te llega por email inmediatamente."),
             ("¿Cómo pago?", "Con tarjeta de débito o crédito, en un único pago de " + PR.usd("finanzas-personales-2027") + ". No es una suscripción."),
             ("¿Es asesoramiento financiero?", "No. Es una herramienta de organización personal.")],
        final_h="Empieza el 2027 sabiendo a dónde va tu dinero",
        final_p="Planilla de gastos mensuales para Argentina, con cuotas, aguinaldo y dólares. Excel y Google Sheets.",
        sticky="Planilla de gastos 2027",
    ),
    "age": dict(
        pagina="landing-agenda",
        title="Agenda 2027 Imprimible PDF con Feriados de Argentina (A4, A5 y Tablet)",
        desc="Agenda 2027 imprimible en PDF A4 y A5, y versión digital para tablet, con los feriados de Argentina ya marcados. Mensual, semanal, metas y finanzas. Incluye agenda docente.",
        pill="PDF para imprimir · A4 · A5 · tablet",
        h1="Agenda 2027 imprimible en PDF, con los feriados de Argentina",
        lead="Vista anual, mensual y semanal, metas, hábitos y finanzas, con los feriados nacionales 2027 ya marcados. La imprimes en A4 o A5, o la usas en la tablet. Trae de regalo la agenda docente.",
        chips=["Feriados 2027", "53 semanas", "Metas y hábitos", "Finanzas del mes", "Agenda docente de regalo"],
        hero_alt="Agenda 2027 Argentina para imprimir en PDF",
        marquee=["Calendario anual 2027", "Feriados con traslados según la ley", "Vista mensual", "53 semanas de lunes a domingo",
                 "Metas y hábitos", "Finanzas de cada mes", "Notas lisas y punteadas", "Versión tablet con hipervínculos"],
        stats_h="Un año entero, página por página",
        stats=[(102, "", "páginas por formato"), (53, "", "semanas de lunes a domingo"), (3, "", "formatos: A4, A5 y tablet"), (104, "", "páginas de agenda docente")],
        tool_h="Mira los feriados de 2027 mes por mes",
        tool_sub="Navega el calendario y planifica tus fines de semana largos. Son los mismos feriados que trae la agenda impresa.",
        tool=tool_cal, tool_cta="Quiero la agenda 2027",
        feat_h="Todo lo que necesitas para planificar el año",
        features=[("📅", "Feriados ya marcados", "Los feriados nacionales 2027 con sus traslados según la Ley 27.399, en el calendario anual, en cada mes y en cada semana."),
                  ("🗓️", "Mensual y semanal", "Cada mes con su vista mensual y 53 semanas de lunes a domingo, con prioridades de la semana."),
                  ("🎯", "Metas y hábitos", "Metas del año y, cada mes, una página de metas con seguimiento de hábitos."),
                  ("💰", "Finanzas del mes", "Vencimientos, cuotas de la tarjeta y ahorro en pesos y en dólares."),
                  ("📲", "Versión tablet", "PDF con hipervínculos: pestañas de meses, índice y links de cada mes a sus semanas."),
                  ("🍎", "Agenda docente de regalo", "Ciclo lectivo orientativo por provincia, efemérides, planificación, asistencia y calificaciones.")],
        gal_h="Páginas reales de la agenda",
        gal=[("agenda-02-vistas", "Calendario 2027 y página de feriados nacionales"), ("agenda-03-finanzas", "Página de finanzas del mes"),
             ("agenda-04-docente", "Agenda docente 2027 incluida"), ("agenda-05-tablet", "Versión digital para tablet con hipervínculos")],
        inc_h="Cuatro PDF y una guía",
        incluye=["Agenda 2027 en <b>PDF A4</b> para imprimir (102 páginas).", "Agenda 2027 en <b>PDF A5</b> para imprimir o encuadernar.",
                 "Versión <b>digital para tablet</b> con hipervínculos.", "<b>Agenda Docente 2027</b> en A4 (104 páginas), de regalo.",
                 "Guía con consejos de impresión."],
        faq=[("¿Los feriados están actualizados?", "Están calculados según la Ley 27.399, con los traslados que marca la ley. Al 14/12/2026 el Gobierno no había publicado los días no laborables con fines turísticos (puentes) de 2027: cuando salgan, vas a poder descargar la versión actualizada sin costo."),
             ("¿En qué tamaños se puede imprimir?", "Trae un PDF en A4 y otro en A5. Imprime solo las páginas que necesites, cuando las necesites."),
             ("¿Sirve para la tablet?", "Sí. La versión digital tiene pestañas de meses, índice y links de cada mes a sus semanas, para usar en apps que abren PDF."),
             ("¿Qué trae la agenda docente?", "Ciclo lectivo orientativo por provincia, efemérides escolares, horario semanal, mis cursos, planificación anual, mensual y de clase, registro de asistencia (marzo a diciembre) y de calificaciones."),
             ("¿Cómo la recibo?", "Después de pagar en el checkout de Impultienda te llega por email inmediatamente."),
             ("¿Cómo pago?", "Con tarjeta de débito o crédito, en un único pago de " + PR.usd("agenda-2027-argentina") + ".")],
        final_h="Tu 2027 organizado desde el 1 de enero",
        final_p="Agenda imprimible con los feriados de Argentina, en A4, A5 y tablet. Con la agenda docente de regalo.",
        sticky="Agenda 2027 PDF",
    ),
    "ml": dict(
        pagina="landing-ml",
        title="Calculadora Mercado Libre Argentina: Ganancia Real por Venta (Planilla Excel 2027)",
        desc="Calculadora de costos de Mercado Libre Argentina en Excel: cargo por vender, cuotas, costo fijo, envío, IIBB e IVA. Ganancia neta y precio mínimo de todo tu catálogo.",
        pill="Para vendedores · Excel + Google Sheets",
        h1="Calculadora de Mercado Libre: ¿cuánto ganas de verdad en cada venta?",
        lead="Cargas precio y costo, y la planilla descuenta el cargo por vender, las cuotas, el costo fijo, el envío y los impuestos. Te muestra tu ganancia real y el precio mínimo para no perder.",
        chips=["Tarifas dic. 2026", "Cuotas sin interés", "Envío gratis", "IIBB e IVA", "200 publicaciones"],
        hero_alt="Planilla de rentabilidad para vendedores de Mercado Libre con desglose de una venta",
        marquee=["Cargo por vender por categoría", "Costo por ofrecer cuotas", "Costo fijo por unidad", "Envío gratis desde $33.000",
                 "Retención de IIBB", "IVA neto si eres RI", "Precio mínimo para no perder", "Tablero mensual"],
        stats_h="Hecha para vender con números claros",
        stats=[(200, "", "publicaciones en una planilla"), (15, "", "categorías precargadas"), (6, "", "opciones de cuotas"), (6, "", "hojas: calculadora, catálogo, tablero…")],
        tool_h="Calcula tu ganancia neta en 10 segundos",
        tool_sub="Prueba con un producto tuyo. Usa las mismas tarifas que la planilla (relevadas el 14/12/2026).",
        tool=tool_ml, tool_cta="Quiero la planilla completa",
        feat_h="Lo que la calculadora online no te dice",
        features=[("🧾", "Todos los cargos", "Cargo por vender por categoría (editable para tu provincia), costo por ofrecer cuotas, costo fijo por tramo de precio y envío a tu cargo."),
                  ("🏛️", "Impuestos", "Retención de IIBB y percepciones. Si eres responsable inscripto, calcula el IVA neto (débito − crédito)."),
                  ("🎯", "Precio mínimo y precio objetivo", "El precio para no perder y el precio para ganar el margen que elijas, con los saltos de costo fijo y de envío gratis."),
                  ("📦", "Todo tu catálogo", "Hasta 200 publicaciones con alertas de PÉRDIDA y de margen bajo."),
                  ("📊", "Tablero", "Ganancia mensual estimada, los productos que más ganan, los menos rentables y a dónde va tu facturación."),
                  ("✏️", "Tarifas editables", "Cuando cambian las tarifas, actualizas una celda y se recalcula todo.")],
        gal_h="Capturas de la planilla",
        gal=[("rentabilidad-02-mis-productos", "Hoja Mis productos con alertas de pérdida"), ("rentabilidad-03-tablero", "Tablero de ganancia mensual"),
             ("rentabilidad-04-tarifas", "Tarifas de Mercado Libre editables"), ("rentabilidad-01-portada", "Calculadora con el desglose de una venta")],
        inc_h="Lista para usar hoy",
        incluye=["La planilla <b>vacía</b> (Excel y Google Sheets).", "La misma con un <b>catálogo de ejemplo</b> cargado.",
                 "<b>Guía de uso en PDF</b>: cómo ajustar la comisión, el costo fijo y el envío a tu cuenta.",
                 "Tarifas relevadas el <b>14/12/2026</b> de la ayuda oficial de Mercado Libre Argentina."],
        faq=[("¿Es una herramienta oficial de Mercado Libre?", "No. Es una planilla independiente, sin relación con Mercado Libre. Verifica siempre las tarifas de tu cuenta."),
             ("¿Las tarifas están actualizadas?", "Se relevaron el 14/12/2026 de la ayuda oficial de Mercado Libre Argentina. El cargo por categoría varía según la categoría y la provincia, por eso es editable: confírmalo en el simulador de costos de tu cuenta."),
             ("¿Sirve si soy monotributista o responsable inscripto?", "Sí, para las dos. Si eres responsable inscripto calcula el IVA neto (débito − crédito) y te muestra la ganancia sin IVA. No incluye Impuesto a las Ganancias."),
             ("¿Sirve para Flex o para acordar el envío?", "Sí. Eliges la logística de cada publicación y la planilla aplica el envío y el costo fijo que correspondan."),
             ("¿Cómo la recibo?", "Después de pagar en el checkout de Impultienda te llega por email inmediatamente."),
             ("¿Es asesoramiento contable?", "No. Es una herramienta de cálculo; consulta a tu contador para tu caso.")],
        final_h="Deja de vender a pérdida sin darte cuenta",
        final_p="Ganancia real, precio mínimo y tablero de todo tu catálogo de Mercado Libre. Excel y Google Sheets.",
        sticky="Planilla Mercado Libre",
    ),
}

# ====================================================================== GUÍAS
FUENTES_ML = [
    ("Mercado Libre: Costos de vender un producto (ayuda/870)", "https://www.mercadolibre.com.ar/ayuda/870"),
    ("Mercado Libre: Costo fijo según el peso (ayuda/49926)", "https://www.mercadolibre.com.ar/ayuda/49926"),
    ("Mercado Libre: Envíos gratis obligatorios (ayuda/16467)", "https://www.mercadolibre.com.ar/ayuda/16467"),
    ("Mercado Libre: Costos de envío con reputación verde (ayuda/40538)", "https://www.mercadolibre.com.ar/ayuda/40538"),
    ("Mercado Libre: Percepciones e impuestos (ayuda/44007)", "https://www.mercadolibre.com.ar/ayuda/44007"),
]


def art_feriados(promo, cta):
    filas = [("Viernes 1/1", "Año Nuevo", "Inamovible"), ("Lunes 8/2 y martes 9/2", "Carnaval", "Inamovible"),
             ("Miércoles 24/3", "Día Nacional de la Memoria por la Verdad y la Justicia", "Inamovible"),
             ("Jueves 25/3", "Jueves Santo", "Día no laborable"), ("Viernes 26/3", "Viernes Santo", "Inamovible"),
             ("Viernes 2/4", "Día del Veterano y de los Caídos en la Guerra de Malvinas", "Inamovible"),
             ("Sábado 1/5", "Día del Trabajador", "Inamovible"), ("Martes 25/5", "Día de la Revolución de Mayo", "Inamovible"),
             ("Domingo 20/6", "Paso a la Inmortalidad del Gral. Manuel Belgrano", "Inamovible"),
             ("Lunes 21/6", "Paso a la Inmortalidad del Gral. Martín Miguel de Güemes", "Trasladable: cae jueves 17/6 y pasa al lunes siguiente"),
             ("Viernes 9/7", "Día de la Independencia", "Inamovible"),
             ("Lunes 16/8", "Paso a la Inmortalidad del Gral. José de San Martín", "Trasladable: cae martes 17/8 y pasa al lunes anterior"),
             ("Lunes 11/10", "Día del Respeto a la Diversidad Cultural", "Trasladable: cae martes 12/10 y pasa al lunes anterior"),
             ("Sábado 20/11", "Día de la Soberanía Nacional", "Trasladable: cae sábado; la ley no prevé traslado, a confirmar"),
             ("Miércoles 8/12", "Inmaculada Concepción de María", "Inamovible"), ("Sábado 25/12", "Navidad", "Inamovible")]
    t = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in filas)
    findes = [("Viernes 1/1 al domingo 3/1", "Año Nuevo", 3), ("Sábado 6/2 al martes 9/2", "Carnaval", 4),
              ("Viernes 26/3 al domingo 28/3", "Viernes Santo (con el jueves 25/3 no laborable, pueden ser 4)", 3),
              ("Viernes 2/4 al domingo 4/4", "Malvinas", 3), ("Sábado 19/6 al lunes 21/6", "Belgrano y Güemes", 3),
              ("Viernes 9/7 al domingo 11/7", "Independencia", 3), ("Sábado 14/8 al lunes 16/8", "San Martín", 3),
              ("Sábado 9/10 al lunes 11/10", "Diversidad Cultural", 3)]
    f = "".join(f"<tr><td>{a}</td><td>{b}</td><td class='n'>{n} días</td></tr>" for a, b, n in findes)
    return f"""<p>Estos son los <b>feriados nacionales 2027 de Argentina</b>, con el día de la semana en que cae cada uno y los traslados que fija la <b>Ley 27.399</b>. En total son 16 feriados (contando los dos días de Carnaval) y un día no laborable, el Jueves Santo.</p>
<div class="box"><p><b>Importante:</b> al 14 de diciembre de 2026 el Gobierno todavía no había publicado el decreto con los <b>días no laborables con fines turísticos</b> (los "puentes") de 2027. La ley permite fijar hasta tres por año, siempre en lunes o viernes. Cuando salgan, actualizamos esta página.</p></div>
<h2>Calendario de feriados 2027</h2>
<div class="tblw"><table><thead><tr><th>Fecha</th><th>Feriado</th><th>Tipo</th></tr></thead><tbody>{t}</tbody></table></div>
<h2>Cómo funcionan los traslados</h2>
<p>La Ley 27.399 divide los feriados en <b>inamovibles</b> (se respetan el día que caen) y <b>trasladables</b>. Los trasladables que caen martes o miércoles pasan al lunes anterior; los que caen jueves o viernes, al lunes siguiente. Por eso en 2027 Güemes (jueves 17/6) se mueve al <b>lunes 21/6</b>, San Martín (martes 17/8) al <b>lunes 16/8</b> y el Día de la Diversidad Cultural (martes 12/10) al <b>lunes 11/10</b>.</p>
<p>El Día de la Soberanía Nacional cae <b>sábado 20 de noviembre</b>. La regla de traslados no contempla los fines de semana, así que, salvo que un decreto disponga otra cosa, ese feriado no genera fin de semana largo.</p>
<h2>Fines de semana largos 2027</h2>
<p>Con los feriados de la ley (sin contar los puentes que falten), 2027 tiene <b>8 fines de semana largos</b>:</p>
<div class="tblw"><table><thead><tr><th>Fechas</th><th>Motivo</th><th>Duración</th></tr></thead><tbody>{f}</tbody></table></div>
<p>Navega el calendario mes por mes:</p>
{tool_cal(cta("Quiero el Planner 2027", "calendario"))}
{promo("medio")}
<h2>Feriados que caen en fin de semana</h2>
<p>En 2027 hay cuatro feriados que caen sábado o domingo y no suman días libres: el Día del Trabajador (sábado 1/5), el Día de la Bandera (domingo 20/6), la Soberanía Nacional (sábado 20/11, a confirmar) y Navidad (sábado 25/12). Además, el 24 de marzo cae miércoles y el 25 de mayo martes, así que no forman fines de semana largos.</p>
<h2>Feriados provinciales y locales</h2>
<p>Esta lista es de los feriados nacionales. Cada provincia y municipio puede tener feriados propios (por ejemplo, el día del santo patrono de la ciudad). Anota también los de tu ciudad en tu agenda o en el Planner 2027.</p>"""


def art_cuanto_cobra(promo, cta):
    return f"""<p>Vender en Mercado Libre Argentina tiene <b>cinco costos posibles</b> por cada venta: el cargo por vender, el costo por ofrecer cuotas, el costo fijo por unidad (solo en productos baratos), el envío y los impuestos. Aquí tienes los valores vigentes, relevados el <b>14 de diciembre de 2026</b> en la ayuda oficial de Mercado Libre.</p>
<div class="box"><p><b>Resumen rápido:</b> el cargo por vender va de <b>11,62 % a 17,75 %</b> según la categoría y la provincia; ofrecer cuotas sin interés suma entre <b>8,5 % y 20,8 %</b>; los productos de menos de <b>$33.000</b> pagan un costo fijo de $1.330 a $3.320; desde $33.000 el envío gratis es obligatorio y lo pagas tú.</p></div>
<h2>1. Cargo por vender</h2>
<p>Es un porcentaje sobre el precio. Según la ayuda oficial, va de <b>11,62 % a 17,75 %</b> y depende de la categoría y de la provincia. La ayuda ya no habla de publicaciones "Clásica" y "Premium": ahora hay un cargo por vender y, aparte, un costo opcional por ofrecer cuotas.</p>
<p>El porcentaje exacto de cada categoría se ve dentro de tu cuenta (en el simulador de costos). Como referencia, estos son valores publicados por terceros en noviembre de 2026; confírmalos siempre en tu cuenta:</p>
<div class="tblw"><table><thead><tr><th>Categoría</th><th>Cargo por vender (referencia)</th></tr></thead><tbody>
<tr><td>Mascotas</td><td class="n">16,5 %</td></tr><tr><td>Electrónica, audio y video</td><td class="n">16 %</td></tr><tr><td>Celulares y teléfonos</td><td class="n">16 % (hay fuentes con 12,5 %)</td></tr>
<tr><td>Deportes y fitness</td><td class="n">16 %</td></tr><tr><td>Ropa y accesorios</td><td class="n">15,5 %</td></tr><tr><td>Computación</td><td class="n">15,5 %</td></tr>
<tr><td>Belleza y cuidado personal</td><td class="n">15 %</td></tr><tr><td>Salud y equipamiento médico</td><td class="n">15 %</td></tr><tr><td>Herramientas</td><td class="n">14,5 %</td></tr>
<tr><td>Accesorios para vehículos</td><td class="n">14,5 %</td></tr><tr><td>Hogar, muebles y jardín</td><td class="n">14 %</td></tr><tr><td>Bebés</td><td class="n">14 %</td></tr><tr><td>Juegos y juguetes</td><td class="n">13,5 %</td></tr>
</tbody></table></div>
<h2>2. Costo por ofrecer cuotas</h2>
<p>Si ofreces cuotas, se suma un porcentaje al cargo por vender:</p>
<div class="tblw"><table><thead><tr><th>Opción</th><th>Costo adicional</th></tr></thead><tbody>
<tr><td>Sin cuotas</td><td class="n">0 %</td></tr><tr><td>Cuotas con interés bajo (3 a 12)</td><td class="n">5 %</td></tr><tr><td>3 cuotas sin interés</td><td class="n">8,5 %</td></tr>
<tr><td>6 cuotas sin interés</td><td class="n">12,9 %</td></tr><tr><td>9 cuotas sin interés</td><td class="n">17,3 %</td></tr><tr><td>12 cuotas sin interés</td><td class="n">20,8 %</td></tr>
</tbody></table></div>
<p>Ojo: un producto de electrónica en 12 cuotas sin interés paga 16 % + 20,8 % = <b>36,8 % del precio</b> solo en cargos, antes del envío.</p>
<h2>3. Costo fijo por unidad</h2>
<p>Solo lo pagan los productos de <b>menos de $33.000</b>. Con Flex, acordar con el comprador, retiro, y Mercado Envíos hasta 0,3 kg:</p>
<div class="tblw"><table><thead><tr><th>Precio del producto</th><th>Costo fijo por unidad</th></tr></thead><tbody>
<tr><td>Hasta $14.999</td><td class="n">$1.330</td></tr><tr><td>$15.000 a $23.999</td><td class="n">$2.740</td></tr><tr><td>$24.000 a $32.999</td><td class="n">$3.320</td></tr><tr><td>Desde $33.000</td><td class="n">No paga</td></tr>
</tbody></table></div>
<p>Con Mercado Envíos y productos de más peso, el costo fijo depende del peso facturable: míralo en tu cuenta.</p>
<h2>4. Envío</h2>
<p>Desde <b>$33.000</b> el envío gratis es obligatorio para productos nuevos y el costo lo pagas tú. Con reputación verde o MercadoLíder y un paquete de 0,3 kg, el costo era de <b>$6.190</b> (productos de $33.000 a $49.999) y <b>$6.790</b> (desde $50.000). Si ofreces envío gratis en productos de menos de $33.000, el costo es de $8.666. Con reputación amarilla hay descuentos menores y con naranja o roja no hay descuento.</p>
<h2>5. Impuestos</h2>
<p>Además, sobre tus ventas pueden aplicarse retenciones de Ingresos Brutos (SIRCREB/SIRTAC, según el padrón de tu CUIT) y percepciones de IVA si eres responsable inscripto. Las percepciones de cierre mensual no están descontadas del "monto a recibir" que muestra Mercado Libre.</p>
{promo("medio")}
<h2>Ejemplo: cuánto te cobra Mercado Libre en una venta de $52.900</h2>
<p>Auriculares de $52.900, categoría electrónica (16 %), en 6 cuotas sin interés (12,9 %), con envío gratis de $6.790:</p>
<div class="tblw"><table><tbody>
<tr><td>Cargo por vender (16 %)</td><td class="n">$8.464</td></tr><tr><td>Costo por cuotas (12,9 %)</td><td class="n">$6.824</td></tr>
<tr><td>Costo fijo</td><td class="n">$0 (más de $33.000)</td></tr><tr><td>Envío a tu cargo</td><td class="n">$6.790</td></tr>
<tr><th>Te deposita Mercado Libre</th><th class="n">$30.822 (58,3 %)</th></tr></tbody></table></div>
<p>De cada $100 que paga el comprador, te quedan unos $58 antes del costo del producto, la publicidad y los impuestos. Para ver tu ganancia real, sigue con <a href="/guias/como-calcular-ganancia-mercado-libre/">cómo calcular la ganancia en Mercado Libre</a> o prueba la <a href="/calculadora-mercado-libre/">calculadora gratis</a>.</p>"""


def art_ganancia(promo, cta):
    return f"""<p>Para saber cuánto ganas en una venta de Mercado Libre hay que restarle al precio <b>todo</b> lo que se va en el camino: los cargos de Mercado Libre, el envío, la publicidad, los impuestos, el empaque y el costo del producto. Aquí tienes la fórmula, dos ejemplos resueltos y una calculadora para probar con tus números.</p>
<h2>La fórmula de la ganancia neta</h2>
<div class="box"><p><b>Ganancia = Precio − cargo por vender − costo por cuotas − costo fijo − envío − publicidad − impuestos − costo del producto − empaque</b></p></div>
<ul>
<li><b>Cargo por vender:</b> precio × % de tu categoría (entre 11,62 % y 17,75 %).</li>
<li><b>Costo por cuotas:</b> precio × % de la opción de cuotas (0 % sin cuotas; 8,5 % a 20,8 % sin interés).</li>
<li><b>Costo fijo:</b> solo si el producto cuesta menos de $33.000 ($1.330, $2.740 o $3.320 según el tramo).</li>
<li><b>Envío:</b> lo pagas tú desde $33.000 (envío gratis obligatorio).</li>
<li><b>Impuestos:</b> retención de IIBB (por ejemplo 1,5 %) y, si eres responsable inscripto, el IVA neto.</li>
</ul>
<p>Los valores son de la ayuda oficial de Mercado Libre Argentina, relevados el 14/12/2026. Están explicados uno por uno en <a href="/guias/cuanto-cobra-mercado-libre-por-vender/">cuánto cobra Mercado Libre por vender</a>.</p>
<h2>Ejemplo 1: producto de $52.900 en 6 cuotas</h2>
<p>Auriculares (electrónica, 16 %), 6 cuotas sin interés (12,9 %), envío $6.790, publicidad 5 %, IIBB 1,5 %, costo $24.000 y empaque $300:</p>
<div class="tblw"><table><tbody>
<tr><td>Precio de venta</td><td class="n">$52.900</td></tr><tr><td>− Cargo por vender (16 %)</td><td class="n">$8.464</td></tr>
<tr><td>− Costo por cuotas (12,9 %)</td><td class="n">$6.824</td></tr><tr><td>− Envío</td><td class="n">$6.790</td></tr>
<tr><th>= Te deposita Mercado Libre</th><th class="n">$30.822</th></tr>
<tr><td>− Publicidad (5 %)</td><td class="n">$2.645</td></tr><tr><td>− IIBB (1,5 %)</td><td class="n">$794</td></tr>
<tr><td>− Costo del producto</td><td class="n">$24.000</td></tr><tr><td>− Empaque</td><td class="n">$300</td></tr>
<tr><th>= Ganancia neta</th><th class="n">$3.083 (5,8 %)</th></tr></tbody></table></div>
<p>Un producto que "se vende a más del doble de lo que cuesta" deja menos del 6 % de ganancia. Las cuotas sin interés y el envío se llevan casi un cuarto del precio.</p>
<h2>Ejemplo 2: producto de $28.900 sin cuotas</h2>
<p>Botella térmica (hogar, 14 %), sin cuotas, el comprador paga el envío, IIBB 1,5 %, costo $11.500, sin publicidad:</p>
<div class="tblw"><table><tbody>
<tr><td>Precio de venta</td><td class="n">$28.900</td></tr><tr><td>− Cargo por vender (14 %)</td><td class="n">$4.046</td></tr>
<tr><td>− Costo fijo (tramo $24.000 a $32.999)</td><td class="n">$3.320</td></tr>
<tr><th>= Te deposita Mercado Libre</th><th class="n">$21.534</th></tr>
<tr><td>− IIBB (1,5 %)</td><td class="n">$434</td></tr><tr><td>− Costo del producto</td><td class="n">$11.500</td></tr>
<tr><th>= Ganancia neta</th><th class="n">$9.601 (33,2 %)</th></tr></tbody></table></div>
<h2>Calculadora: prueba con tus números</h2>
{tool_ml(cta("Ver la Planilla de Rentabilidad", "calculadora"))}
<h2>El precio mínimo para no perder</h2>
<p>El precio mínimo es el que deja la ganancia en cero: <b>(costo + empaque + costo fijo + envío) ÷ (1 − suma de porcentajes)</b>. El detalle es que el costo fijo y el envío cambian según el precio: al cruzar los $33.000 dejas de pagar costo fijo pero empiezas a pagar el envío. Por eso hay que probar cada tramo; la calculadora de arriba lo hace sola.</p>
{promo("medio")}
<h2>Errores comunes al calcular la ganancia</h2>
<ul>
<li><b>Mirar solo el "monto a recibir":</b> no incluye las percepciones de cierre mensual ni tu costo, publicidad o empaque.</li>
<li><b>Ofrecer cuotas sin interés sin subir el precio:</b> 12 cuotas sin interés cuestan 20,8 % del precio.</li>
<li><b>Olvidar el salto de $33.000:</b> un producto de $32.900 y uno de $33.100 tienen costos muy distintos.</li>
<li><b>Calcular de a un producto:</b> la rentabilidad real se ve en el catálogo completo y en el mes.</li>
</ul>"""


def art_planilla(promo, cta):
    return f"""<p>Una <b>planilla de gastos mensuales en Excel</b> se arma en cinco pasos: registrar cada movimiento, categorizarlo, sumar por categoría, comparar con un presupuesto y repartir las cuotas en los meses en que se pagan. Aquí tienes el paso a paso con las fórmulas para 2027, con un extra para Argentina.</p>
<h2>Paso 1: una fila por movimiento</h2>
<p>Crea una hoja "Gastos" con estas columnas: <b>Fecha, Categoría, Descripción, Medio de pago y Monto</b>. Una fila por gasto. Haz lo mismo con una hoja "Ingresos" (sueldo, aguinaldo, trabajos extra).</p>
<p>Consejo: convierte el rango en tabla (Insertar → Tabla) para que las fórmulas se extiendan solas cuando agregas filas.</p>
<h2>Paso 2: categorías con lista desplegable</h2>
<p>Arma una lista de categorías (alquiler, expensas, servicios, súper, transporte, salud, educación, salidas, suscripciones, tarjeta, ahorro) y úsala en la columna Categoría con <b>Datos → Validación de datos → Lista</b>. Así evitas escribir "Super", "súper" y "supermercado" y que te sumen separado.</p>
<h2>Paso 3: sumar por categoría y por mes</h2>
<p>En una hoja "Resumen", con las categorías en la columna A y los meses en la fila 1, usa <b>SUMAR.SI.CONJUNTO</b>:</p>
<div class="box"><p><code>=SUMAR.SI.CONJUNTO(Gastos!E:E; Gastos!B:B; $A2; Gastos!A:A; "&gt;="&amp;B$1; Gastos!A:A; "&lt;"&amp;FECHA.MES(B$1;1))</code></p></div>
<p>Donde B1 tiene la fecha del primer día del mes (01/01/2027). En Excel y Google Sheets en español con configuración regional de Argentina, España y otros países que usan la coma decimal se usa <b>punto y coma</b> para separar los argumentos.</p>
<h2>Paso 4: presupuesto vs. real</h2>
<p>Al lado de cada categoría pon cuánto piensas gastar y calcula la diferencia. Con <b>Formato condicional</b> pinta de rojo cuando el real supera al presupuesto. Si los precios suben todos los meses, puedes ajustar el presupuesto por la inflación que estimes.</p>
<h2>Paso 5: las cuotas de la tarjeta</h2>
<p>Este es el paso que casi ninguna plantilla resuelve. Para cada compra en cuotas registra el total, la cantidad de cuotas y el mes de la primera. La cuota de un mes es:</p>
<div class="box"><p><code>=SI(Y(mes&gt;=primer_mes; mes&lt;FECHA.MES(primer_mes; cuotas)); total/cuotas; 0)</code></p></div>
<p>Sumando esa fórmula por mes sabes cuánto de tu sueldo ya está comprometido antes de cobrarlo, y cuándo se libera. No te olvides de las compras de 2026 que siguen pagándose en 2027.</p>
<h2>Prueba tu presupuesto con la regla 50/30/20</h2>
<p>La regla 50/30/20 propone destinar hasta el 50 % a necesidades, hasta el 30 % a gustos y al menos el 20 % a ahorro. Pruébala con tus números:</p>
{tool_pres(cta("Quiero la planilla ya armada", "presupuesto"))}
{promo("medio")}
<h2>Extra para Argentina: aguinaldo y dólares</h2>
<p>Suma una hoja para el aguinaldo (lo cobras en junio y diciembre; mira <a href="/guias/como-calcular-aguinaldo-2027/">cómo calcularlo</a>) y otra para el ahorro en dólares: fecha, dólares comprados y tipo de cambio pagado. Con eso sacas el precio promedio de compra y, con la cotización del día, cuánto valen hoy en pesos.</p>
<h2>¿La armo o la compro hecha?</h2>
<p>Armarla te lleva unas horas y te sirve para entender cada fórmula. Si prefieres empezar ya, la plantilla <a href="/plantilla-presupuesto-personal/">Presupuesto Personal 2027</a> trae lo esencial armado en Excel y Google Sheets: presupuesto mensual en cualquier moneda, compras en cuotas (pagos a plazos) repartidas en sus meses y metas de ahorro.</p>"""


def art_aguinaldo(promo, cta):
    return f"""<p>El <b>aguinaldo</b> (sueldo anual complementario, SAC) es el <b>50 % de la mayor remuneración mensual</b> que cobraste en cada semestre en Argentina. Se paga en dos cuotas: la primera con fecha límite el <b>30 de junio</b> y la segunda el <b>18 de diciembre</b>. Aquí tienes cómo calcularlo en 2027, también si trabajaste solo una parte del semestre.</p>
<h2>Cómo se calcula el aguinaldo</h2>
<div class="box"><p><b>Aguinaldo = mejor sueldo bruto del semestre ÷ 2</b></p></div>
<p>El "mejor sueldo" es la mayor remuneración mensual devengada entre enero y junio (primera cuota) o entre julio y diciembre (segunda), incluyendo los conceptos remunerativos como horas extra o comisiones.</p>
<p><b>Ejemplo:</b> si entre enero y junio de 2027 tu mejor sueldo bruto fue de $1.000.000, la primera cuota del aguinaldo es de <b>$500.000 brutos</b>.</p>
<h2>Aguinaldo proporcional</h2>
<p>Si no trabajaste el semestre completo (empezaste o terminaste en el medio), se cobra en proporción a los días trabajados:</p>
<div class="box"><p><b>Aguinaldo proporcional = (mejor sueldo ÷ 2) × días trabajados ÷ días del semestre</b></p></div>
<p>En 2027 el primer semestre tiene <b>181 días</b> (enero a junio) y el segundo <b>184</b> (julio a diciembre). Por ejemplo, con un mejor sueldo de $1.000.000 y 90 días trabajados en el primer semestre: 500.000 × 90 ÷ 181 = <b>$248.619 brutos</b>.</p>
<h2>Calculadora de aguinaldo 2027</h2>
{tool_sac(cta("Quiero el Presupuesto Personal 2027", "aguinaldo"))}
<h2>Aguinaldo bruto y neto</h2>
<p>Al aguinaldo bruto se le descuentan los mismos aportes que al sueldo: 11 % de jubilación, 3 % de PAMI (Ley 19.032) y 3 % de obra social, en total <b>17 %</b>. Con $500.000 brutos te quedan unos <b>$415.000 netos</b>. Si tu sueldo está alcanzado por el Impuesto a las Ganancias, puede haber una retención adicional.</p>
<h2>Cuándo se cobra en 2027</h2>
<ul><li><b>Primera cuota:</b> hasta el 30 de junio de 2027 (cae miércoles).</li><li><b>Segunda cuota:</b> hasta el 18 de diciembre de 2027 (cae sábado).</li></ul>
<p>En la práctica, el empleador tiene un plazo de hasta cuatro días hábiles después de esas fechas para pagarlo, igual que con el sueldo.</p>
{promo("medio")}
<h2>Planifica el aguinaldo antes de cobrarlo</h2>
<p>Como sabes de antemano cuánto vas a cobrar y cuándo, puedes decidir desde enero para qué lo vas a usar: cancelar cuotas, ahorrar en dólares o cubrir gastos de fin de año. En la plantilla <a href="/plantilla-presupuesto-personal/">Presupuesto Personal 2027</a> puedes registrarlo como un ingreso extra en el mes en que lo cobras, para que entre en tu presupuesto.</p>"""


ARTICULOS = [
    dict(slug="feriados-2027-argentina", prod="planner", ico="📅", menu="Feriados 2027 Argentina", fecha="2026-12-14", fecha_txt="14 de diciembre de 2026", min=5,
         kw="feriados 2027 argentina / calendario 2027 con feriados argentina",
         title="Feriados 2027 en Argentina: calendario completo y fines de semana largos",
         h1="Feriados 2027 en Argentina: calendario completo y fines de semana largos",
         desc="Todos los feriados nacionales 2027 de Argentina con el día de la semana, los traslados de la Ley 27.399 y los 8 fines de semana largos del año.",
         cuerpo=art_feriados,
         faq=[("¿Cuántos feriados hay en 2027 en Argentina?", "16 feriados nacionales (contando los dos días de Carnaval) y un día no laborable, el Jueves Santo 25 de marzo, según la Ley 27.399. A eso se pueden sumar hasta tres días no laborables con fines turísticos, que al 14/12/2026 no estaban publicados."),
              ("¿Cuándo es Carnaval 2027?", "El lunes 8 y el martes 9 de febrero de 2027."),
              ("¿Cuántos fines de semana largos tiene 2027?", "Con los feriados de la ley, 8 fines de semana largos de 3 días o más. El de Carnaval es de 4 días."),
              ("¿Ya están los puentes turísticos 2027?", "Al 14 de diciembre de 2026 el Gobierno no había publicado el decreto de días no laborables con fines turísticos para 2027.")],
         fuentes=[("Ley 27.399 de feriados nacionales (InfoLEG)", "https://servicios.infoleg.gob.ar/infolegInternet/anexos/280000-284999/281835/norma.htm"),
                  ("La Nación: calendario de feriados 2027, días definidos y a confirmar", "https://www.lanacion.com.ar/feriados/calendario-de-feriados-2027-en-argentina-uno-por-uno-los-dias-definidos-y-los-que-esperan-nid24112026/")]),
    dict(slug="cuanto-cobra-mercado-libre-por-vender", prod="ml", ico="🧾", menu="Cuánto cobra Mercado Libre", fecha="2026-12-14", fecha_txt="14 de diciembre de 2026", min=6,
         kw="cuánto cobra mercado libre por vender 2026/2027",
         title="¿Cuánto cobra Mercado Libre por vender? Comisiones 2026-2027 en Argentina",
         h1="¿Cuánto cobra Mercado Libre por vender en Argentina? (diciembre 2026)",
         desc="Comisiones de Mercado Libre Argentina: cargo por vender (11,62 % a 17,75 %), cuotas, costo fijo, envío gratis desde $33.000 e impuestos. Con ejemplo.",
         cuerpo=art_cuanto_cobra,
         faq=[("¿Qué porcentaje cobra Mercado Libre por vender?", "Entre 11,62 % y 17,75 % del precio según la categoría y la provincia, más un costo adicional si ofreces cuotas (5 % a 20,8 %). Valores de la ayuda oficial al 14/12/2026."),
              ("¿Desde qué monto el envío es gratis obligatorio?", "Desde $33.000 para productos nuevos. El costo lo paga el vendedor."),
              ("¿Qué es el costo fijo de Mercado Libre?", "Un monto por unidad que pagan los productos de menos de $33.000: $1.330 hasta $14.999, $2.740 de $15.000 a $23.999 y $3.320 de $24.000 a $32.999.")],
         fuentes=FUENTES_ML),
    dict(slug="como-calcular-ganancia-mercado-libre", prod="ml", ico="🧮", menu="Calcular ganancia en ML", fecha="2026-12-14", fecha_txt="14 de diciembre de 2026", min=6,
         kw="cómo calcular ganancia en mercado libre / calculadora precio venta mercado libre",
         title="Cómo calcular la ganancia en Mercado Libre Argentina (fórmula, ejemplos y calculadora)",
         h1="Cómo calcular la ganancia en Mercado Libre Argentina: fórmula, ejemplos y calculadora",
         desc="Fórmula para calcular tu ganancia neta en Mercado Libre Argentina, con dos ejemplos resueltos, el precio mínimo para no perder y una calculadora gratis.",
         cuerpo=art_ganancia,
         faq=[("¿Cómo calculo el precio de venta en Mercado Libre?", "Suma costo, empaque, costo fijo y envío, y divídelo por (1 − la suma de los porcentajes: cargo por vender, cuotas, publicidad e impuestos). Eso da el precio mínimo; para ganar un margen, resta también ese margen del denominador."),
              ("¿El monto a recibir es mi ganancia?", "No. Es lo que te deposita Mercado Libre: todavía hay que restar el costo del producto, la publicidad, el empaque y los impuestos.")],
         fuentes=FUENTES_ML),
    dict(slug="como-hacer-planilla-de-gastos-mensuales-excel", prod="presupuesto", ico="📊", menu="Planilla de gastos en Excel", fecha="2026-12-14", fecha_txt="14 de diciembre de 2026", min=7,
         kw="cómo hacer una planilla de gastos mensuales en excel / planilla de gastos 2027 excel",
         title="Cómo hacer una planilla de gastos mensuales en Excel (2027, paso a paso)",
         h1="Cómo hacer una planilla de gastos mensuales en Excel (paso a paso, 2027)",
         desc="Arma tu planilla de gastos mensuales en Excel o Google Sheets: categorías, SUMAR.SI.CONJUNTO, presupuesto vs. real, cuotas de tarjeta y regla 50/30/20.",
         cuerpo=art_planilla,
         faq=[("¿Qué fórmula uso para sumar gastos por categoría?", "SUMAR.SI o SUMAR.SI.CONJUNTO si además quieres filtrar por mes. En configuración de Argentina los argumentos se separan con punto y coma."),
              ("¿Sirve en Google Sheets?", "Sí: las mismas fórmulas funcionan en Google Sheets en español.")]),
    dict(slug="como-calcular-aguinaldo-2027", prod="presupuesto", ico="🎁", menu="Calcular el aguinaldo 2027", fecha="2026-12-14", fecha_txt="14 de diciembre de 2026", min=4,
         kw="cómo calcular el aguinaldo 2027",
         title="Cómo calcular el aguinaldo 2027 en Argentina: fórmula, proporcional y calculadora",
         h1="Cómo calcular el aguinaldo 2027 en Argentina (con calculadora)",
         desc="El aguinaldo es el 50 % del mejor sueldo del semestre. Fórmula, aguinaldo proporcional con los días de 2027, bruto y neto, fechas de pago y calculadora.",
         cuerpo=art_aguinaldo,
         faq=[("¿Cuándo se paga el aguinaldo en 2027?", "La primera cuota hasta el 30 de junio de 2027 y la segunda hasta el 18 de diciembre de 2027."),
              ("¿Cuánto es el aguinaldo?", "El 50 % de la mayor remuneración mensual del semestre. Si trabajaste menos tiempo, se cobra en proporción a los días trabajados.")],
         fuentes=[("Ley 23.041 de sueldo anual complementario (Argentina.gob.ar)", "https://www.argentina.gob.ar/normativa/nacional/ley-23041-28165/texto"),
                  ("Ley de Contrato de Trabajo 20.744, art. 121 a 123 (texto actualizado)", "https://www.argentina.gob.ar/normativa/nacional/ley-20744-25552/actualizacion")]),
]
