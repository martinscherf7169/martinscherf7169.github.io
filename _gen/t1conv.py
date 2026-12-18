"""T1 (conversión): línea de confianza junto a los CTA, FAQ de pago/entrega/formato y CTA fijo en móvil
para las landings de Finanzas en pareja y Planificador de comidas. Lo usan t62.py y t64.py.
(Capturas reales: T9 · eventos GoatCounter de clic al checkout: T67.)"""
import html

E = html.escape

TXT = {
    "es": dict(conf="Pago único en USD · tarjeta de débito o crédito · enlace de descarga por email al instante · "
                    '<a href="#reembolso">garantía de 7 días</a>'),
    "en": dict(conf="One-time payment in USD · debit or credit card · download link by email right away · "
                    '<a href="#reembolso">7-day money-back guarantee</a>'),
}


def confianza(lang):
    return f'<p class="note t1-conf" style="margin:12px 0 0;font-size:.92rem">✓ {TXT[lang]["conf"]}</p>'


def faq_compra(lang, precio, formato_es, formato_en):
    """Preguntas de pago, entrega y formato (las que frenan la compra). precio: 'USD 6'."""
    if lang == "es":
        return [("¿Cómo se paga?", f"Pago único de {precio} con tarjeta de débito o crédito en el checkout seguro de Impultienda. No es una suscripción."),
                ("¿Cómo recibo el archivo?", "Al confirmarse el pago te llega un email con el enlace de descarga (Google Drive). Si no lo ves, revisa la carpeta de spam o promociones."),
                ("¿En qué formato viene y dónde funciona?", formato_es),
                ("¿Y si no me sirve?", 'Tienes garantía de 7 días: responde el email de tu compra y te devolvemos el importe completo. <a href="#reembolso">Política de reembolso</a>.')]
    return [("How do I pay?", f"One-time payment of {precio} by debit or credit card in Impultienda's secure checkout. No subscription."),
            ("How do I get the file?", "Once your payment goes through, you get an email with the download link (Google Drive). If you don't see it, check your spam or promotions folder."),
            ("What format is it and where does it work?", formato_en),
            ("What if it doesn't work for me?", 'You have a 7-day money-back guarantee: reply to your purchase email and we refund the full amount. <a href="#reembolso">Refund policy</a>.')]


def sticky(lang, url_btn_html, texto):
    return f'<div class="sticky"><span>{E(texto)}</span>{url_btn_html}</div>'
