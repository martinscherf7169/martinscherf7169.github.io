"""T52: página 'Encontranos en la web' (/encontranos/) y 'Find us on the web' (/en/find-us/).
Lista, con enlaces simples (dofollow), las fichas/perfiles públicos y publicados donde aparece tukit/Planisheets.
Actualizar LISTA cuando se publique un listado nuevo (ver trafico/backlinks.csv). Verificado con curl el 28/12/2026."""
import html

E = html.escape
PATHS = {"es": "/encontranos/", "en": "/en/find-us/"}

# (grupo, nombre, url, desc ES, desc EN)
LISTA = [
 ("dir", "Product Hunt", "https://www.producthunt.com/products/planisheets-free-tools", "Lanzamiento de las herramientas gratis (19/12/2026).", "Launch page of our free tools (Dec 19, 2026)."),
 ("dir", "SaaSHub", "https://www.saashub.com/planisheets", "Ficha verificada de Planisheets con alternativas.", "Verified Planisheets profile with alternatives."),
 ("dir", "Twelve Tools", "https://twelve.tools/tukit-com-ar", "Ficha del sitio con todas las herramientas gratis.", "Site listing with all the free tools."),
 ("dir", "Twelve Tools: Debt Payoff Calculator", "https://twelve.tools/tukit-com-ar-en-tools-debt-payoff-calculator", "Calculadora para salir de deudas (bola de nieve vs avalancha).", "Debt payoff calculator (snowball vs avalanche)."),
 ("dir", "Twelve Tools: Split Expenses Calculator", "https://twelve.tools/tukit-com-ar-en-tools-split-expenses-couple-calculator", "Calculadora para dividir gastos en pareja.", "Split expenses calculator for couples."),
 ("dir", "Fazier", "https://fazier.com/launches/tukit", "Lanzamiento de tukit en la comunidad Fazier.", "tukit launch on the Fazier community."),
 ("dir", "Huzzler", "https://huzzler.so/products/CFfWZLT4iP/tukit-com-ar", "Ficha del producto en Huzzler.", "Product page on Huzzler."),
 ("dir", "PeerPush", "https://peerpush.com/p/planisheets", "Ficha de Planisheets en PeerPush.", "Planisheets profile on PeerPush."),
 ("dir", "IndieTools", "https://www.indietools.app/products/planisheets", "Directorio de herramientas de makers independientes.", "Directory of indie maker tools."),
 ("dir", "Dofollow.Tools", "https://dofollow.tools/product/planisheets-herramientas-gratis", "Ficha de las herramientas gratis en Dofollow.Tools.", "Free tools listing on Dofollow.Tools."),
 ("dir", "SumoDir", "https://sumodir.com/item/planisheets-tukit", "Ficha con descripción completa de las herramientas.", "Listing with a full description of the tools."),
 ("dir", "Awesome Indie", "https://awesomeindie.com/product/planisheets", "Página de producto de Planisheets.", "Planisheets product page."),
 ("dir", "Indie Hackers", "https://www.indiehackers.com/product/planisheets", "Página de producto en Indie Hackers.", "Product page on Indie Hackers."),
 ("dir", "F6S", "https://www.f6s.com/tukit-planillas", "Perfil de empresa de tukit.", "tukit company profile."),
 ("doc", "Internet Archive: Planner 2027 imprimible", "https://archive.org/details/tukit-planner-2027-imprimible", "Planner 2027 en PDF para imprimir, archivado.", "Printable 2027 planner PDF (Spanish), archived."),
 ("doc", "Internet Archive: 2027 Habit Tracker", "https://archive.org/details/tukit-habit-tracker-2027-printable", "Habit tracker 2027 para imprimir, archivado.", "Printable 2027 habit tracker, archived."),
 ("doc", "Issuu: 2027 calendar", "https://issuu.com/tukit/docs/2027_calendar_one_page_free_printable_pdf", "Calendario 2027 de una página (PDF gratis).", "One-page 2027 calendar (free PDF)."),
 ("doc", "Scribd: Calendario 2027 Argentina", "https://www.scribd.com/document/1108457816/Calendario-2027-Feriados-Argentina-PDF", "Calendario 2027 con feriados de Argentina.", "2027 calendar with Argentina's holidays."),
 ("doc", "Calaméo: Planner 2027", "https://www.calameo.com/books/0083643815ac542a13e54", "Planner 2027 gratis para hojear online.", "Free 2027 planner to browse online."),
 ("doc", "GitHub: tukit-plantillas-gratis", "https://github.com/martinscherf7169/tukit-plantillas-gratis", "Repositorio público con las plantillas gratis (PDF, XLSX, CSV) y los datos de nuestros estudios, licencia CC BY 4.0.", "Public repository with our free templates (PDF, XLSX, CSV) and study data, CC BY 4.0."),
 ("doc", "GitHub: tukit-tools", "https://github.com/martinscherf7169/tukit-tools", "Repositorio con la lista de calculadoras gratis.", "Repository listing the free calculators."),
 ("art", "DEV: Debt snowball vs avalanche", "https://dev.to/martin_scherf/debt-snowball-vs-avalanche-i-simulated-both-with-a-free-calculator-4km", "Artículo: comparamos bola de nieve y avalancha con la calculadora.", "Article: snowball vs avalanche simulated with our calculator."),
 ("art", "Medium: Debt snowball vs avalanche", "https://medium.com/@martinscherf84/debt-snowball-vs-avalanche-i-simulated-both-with-a-free-calculator-41d2afebf463", "El mismo artículo en Medium.", "The same article on Medium."),
 ("art", "Reddit r/SideProject", "https://www.reddit.com/r/SideProject/comments/1ynvt9b/tukit_free_calculators_for_etsyamazon_fees_debt/", "Presentación de las calculadoras gratis.", "Introducing the free calculators."),
 ("perfil", "YouTube", "https://www.youtube.com/@planisheets", "Canal con tutoriales de plantillas y planners.", "Channel with template and planner walkthroughs."),
 ("perfil", "Pinterest", "https://www.pinterest.com/planisheets/", "Tableros con plantillas, planners y calendarios.", "Boards with templates, planners and calendars."),
 ("perfil", "Quora", "https://es.quora.com/profile/Martin-1044", "Respuestas sobre presupuesto, ahorro y deudas.", "Answers about budgeting, saving and debt."),
 ("perfil", "DEV", "https://dev.to/martin_scherf", "Perfil de autor en DEV Community.", "Author profile on DEV Community."),
 ("perfil", "Gravatar", "https://gravatar.com/ambitiousd4ec8e310e", "Perfil público de tukit.", "tukit public profile."),
]

TXT = {
 "es": dict(h1="Encontranos en la web", desc="Dónde aparece tukit: directorios de herramientas, documentos, artículos y perfiles públicos donde están nuestras plantillas y calculadoras gratis.",
            intro="Estos son los sitios donde está publicado tukit (también como Planisheets): directorios, documentos, artículos y perfiles.",
            g={"dir": "Directorios y fichas", "doc": "Documentos y repositorios", "art": "Artículos y publicaciones", "perfil": "Perfiles"}),
 "en": dict(h1="Find us on the web", desc="Where tukit / Planisheets is listed: tool directories, documents, articles and public profiles featuring our free templates and calculators.",
            intro="These are the sites where tukit (also known as Planisheets) is published: directories, documents, articles and profiles.",
            g={"dir": "Directories and listings", "doc": "Documents and repositories", "art": "Articles and posts", "perfil": "Profiles"}),
}


def cuerpo(lang):
    T = TXT[lang]
    i = 3 if lang == "es" else 4
    h = f"<p>{T['intro']}</p>"
    for g, gn in T["g"].items():
        items = "".join(f'<li><a href="{E(x[2])}">{E(x[1])}</a> — {E(x[i])}</li>' for x in LISTA if x[0] == g)
        h += f"<h2>{gn}</h2><ul>{items}</ul>"
    return h


def construir(B):
    hechos = []
    for lang, path in PATHS.items():
        T = TXT[lang]
        h = B.head(lang, T["h1"] + " | " + B.MARCA, T["desc"], path, B.P["presupuesto"]["og"], alt=PATHS)
        h += B.header(lang, PATHS) + f'<main><section><div class="wrap" style="max-width:760px"><h1>{T["h1"]}</h1>{cuerpo(lang)}</div></section></main>' + B.footer(lang)
        B.URLS.append((path, "0.3", PATHS))
        hechos.append(B.write(path, h))
    return hechos
