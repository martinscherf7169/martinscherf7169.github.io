/* T65: nivel Pro de las calculadoras (deudas, pareja, comidas · ES/EN).
   La calculadora gratis sigue funcionando igual. Pro = comprar la planilla relacionada en el checkout de Impultienda
   (sin límite + exportar). Sin backend ni códigos: el muro explica qué incluye y lleva al checkout.
   GoatCounter: "pro-muro-<tool>-<lang>-<motivo>" al ver el muro y "pro-click-<tool>-<lang>-<motivo>" al ir a comprar.
   Precios: productos/_checkouts.json (revisar si cambian). */
(function (W) {
  "use strict";
  if (W.TukitPro) return;
  var SHOP = "https://planillas-agendas-ar.impultienda.ar/checkout/";
  var P = {
    deudas: { es: ["plan-para-salir-de-deudas-2027", "USD 7", "Plan para salir de deudas 2027"],
              en: ["debt-payoff-planner-2027", "USD 9", "Debt Payoff Planner 2027"] },
    pareja: { es: ["finanzas-en-pareja-2027", "USD 6", "Finanzas en pareja 2027"],
              en: ["finanzas-en-pareja-2027", "USD 6", "Couple finances 2027 (Spanish spreadsheet)"] },
    comidas: { es: ["planificador-de-comidas-2027", "USD 6", "Planificador de comidas 2027"],
               en: ["planificador-de-comidas-2027", "USD 6", "Meal planner 2027 (Spanish spreadsheet)"] }
  };
  var T = {
    es: { title: "Esto es parte de la versión Pro", close: "Seguir con la versión gratis",
      buy: function (p) { return "Obtener Pro · " + p; },
      inc: "Es la planilla Excel + Google Sheets: la descargas al instante, pago único, sin suscripción. La calculadora gratis sigue disponible.",
      why: { deudas: "La versión gratis compara hasta 3 deudas. La planilla Pro acepta todas las que tengas, con el calendario de pagos mes a mes.",
             export: "Exportar a Excel o PDF es parte de Pro: la planilla guarda tu plan completo, editable e imprimible.",
             guardar: "Guardar tus menús y exportarlos es parte de Pro: la planilla guarda las semanas que quieras y arma la lista sola." } },
    en: { title: "This is part of Pro", close: "Keep using the free version",
      buy: function (p) { return "Get Pro · " + p; },
      inc: "It's the Excel + Google Sheets spreadsheet: instant download, one-time payment, no subscription. The free calculator stays available.",
      why: { deudas: "The free version compares up to 3 debts. The Pro spreadsheet takes all of them, with a month-by-month payment schedule.",
             export: "Exporting to Excel or PDF is part of Pro: the spreadsheet keeps your full plan, editable and printable.",
             guardar: "Saving and exporting your menus is part of Pro: the spreadsheet keeps as many weeks as you want and builds the list for you." } }
  };
  var seen = {};
  function lang(el) { var x = el && el.closest && el.closest("[lang],[data-lang]"); var v = x ? (x.getAttribute("data-lang") || x.getAttribute("lang")) : document.documentElement.lang; return String(v || "es").slice(0, 2) === "en" ? "en" : "es"; }
  function count(path, title) {
    try { if (W.goatcounter && W.goatcounter.count) W.goatcounter.count({ path: path, title: title, event: true }); } catch (e) {}
  }
  function url(tool, lg, why) {
    return SHOP + P[tool][lg][0] + "?utm_source=calculadora&utm_medium=pro&utm_campaign=" + tool + "-" + lg + "&utm_content=" + why;
  }
  // Muestra el muro dentro de la herramienta. why: deudas | export | guardar
  function wall(box, tool, why) {
    var lg = lang(box), t = T[lg], p = P[tool][lg], id = tool + "-" + lg + "-" + why;
    var w = box.querySelector(".pro-wall");
    if (!w) { w = document.createElement("div"); w.className = "pro-wall"; w.setAttribute("role", "region"); box.appendChild(w); }
    w.innerHTML = '<p class="pro-tag">★ Pro</p><p class="pro-h">' + t.title + "</p><p>" + t.why[why] + "</p>" +
      '<p class="sub"><b>' + p[2] + ".</b> " + t.inc + "</p>" +
      '<p><a class="btn pro-buy" href="' + url(tool, lg, why) + '" target="_blank" rel="noopener">' + t.buy(p[1]) + "</a> " +
      '<button type="button" class="btn ghost pro-close">' + t.close + "</button></p>";
    w.hidden = false;
    w.querySelector(".pro-buy").addEventListener("click", function () { count("pro-click-" + id, "Pro: clic comprar " + id); });
    w.querySelector(".pro-close").addEventListener("click", function () { w.hidden = true; });
    if (!seen[id]) { seen[id] = 1; count("pro-muro-" + id, "Pro: muro " + id); }
    try { w.scrollIntoView({ block: "nearest", behavior: "smooth" }); } catch (e) {}
  }
  // Barra "Pro" con botones. items = [[etiqueta, motivo], ...]
  function bar(box, tool, items, where) {
    var d = document.createElement("div");
    d.className = "pro-bar";
    d.innerHTML = '<span class="pro-tag">★ Pro</span>';
    items.forEach(function (it) {
      var b = document.createElement("button"); b.type = "button"; b.className = "btn ghost"; b.textContent = it[0];
      b.addEventListener("click", function () { wall(box, tool, it[1]); });
      d.appendChild(b);
    });
    (where || box).appendChild(d);
    return d;
  }
  var css = document.createElement("style");
  css.textContent = ".pro-wall{border:2px solid #e8a33d;background:#fff8ec;border-radius:12px;padding:14px 16px;margin:14px 0}" +
    ".pro-wall p{margin:6px 0}.pro-h{font-weight:700;font-size:1.05em}.pro-tag{display:inline-block;font-weight:700;color:#a8650a;font-size:.85em;letter-spacing:.03em}" +
    ".pro-bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:12px 0;padding-top:10px;border-top:1px dashed #ddd}";
  document.head.appendChild(css);
  W.TukitPro = { wall: wall, bar: bar, url: url, lang: lang };
})(window);
