# Sitio Planillas y Agendas AR

Publicado en GitHub Pages: https://martinscherf7169.github.io/ (repo `martinscherf7169/martinscherf7169.github.io`, rama `main`, raíz).

- Textos y datos: `_gen/contenido.py` (páginas y guías) y `_gen/datos.py` (checkouts, precios, pack).
- Regenerar: `python3 _gen/build.py` (desde esta carpeta). Escribe los `index.html`, `sitemap.xml`, `robots.txt`, `404.html`.
- Estilos/JS: `assets/estilo.css`, `assets/app.js` (calculadora ML, presupuesto, aguinaldo, calendario de feriados).
- Pack "Kit Organización 2027": cuando exista su checkout real, cargá la URL en `PACK["checkout"]` de `_gen/datos.py` y regenerá.
- Todo botón de compra va al checkout de Impultienda con `?utm_source=sitio&utm_medium=organico&utm_campaign=sitio-pyaar&utm_content=<pagina>-<posicion>`.
- Mantenimiento: tarifas de ML (relevadas 14/12/2026) en `_gen/contenido.py` y `assets/app.js`; feriados 2027 en ambos (revisar cuando salga el decreto de puentes 2027).
- Las carpetas que empiezan con `_` no se publican (Jekyll las ignora).
- NUNCA subir acá los ZIP ni los archivos de producto.
