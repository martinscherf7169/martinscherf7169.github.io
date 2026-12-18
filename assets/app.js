/* Planisheets — interacciones (vanilla, sin dependencias) */
(function () {
  "use strict";
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var fmt = new Intl.NumberFormat("es-AR", { maximumFractionDigits: 0 });
  var money = function (n) { return (n < 0 ? "−$ " : "$ ") + fmt.format(Math.abs(Math.round(n))); };
  var pct = function (n) { return (n * 100).toLocaleString("es-AR", { maximumFractionDigits: 1 }) + " %"; };
  // acepta "52.900", "52900", "1,5", "12.9" (valores de los select) y "1.200.000,50"
  var num = function (el) {
    if (!el) return 0;
    var v = String(el.value).trim().replace(/[$\s]/g, "");
    if (/^-?\d{1,3}(\.\d{3})+(,\d+)?$/.test(v)) v = v.replace(/\./g, "").replace(",", ".");
    else v = v.replace(",", ".");
    var n = parseFloat(v); return isNaN(n) ? 0 : n;
  };

  /* ---------- aparición al hacer scroll + contadores ---------- */
  function contar(el) {
    var fin = parseFloat(el.getAttribute("data-n")), t0 = null, dur = 1400;
    function paso(t) {
      if (!t0) t0 = t;
      var k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3);
      el.textContent = fmt.format(Math.round(fin * e)) + (el.getAttribute("data-suf") || "");
      if (k < 1) requestAnimationFrame(paso);
    }
    requestAnimationFrame(paso);
  }
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        e.target.classList.add("in");
        if (e.target.hasAttribute("data-n")) contar(e.target);
        io.unobserve(e.target);
      });
    }, { threshold: 0.15 });
    $$(".rv,[data-n]").forEach(function (el) { io.observe(el); });
  } else {
    $$(".rv").forEach(function (el) { el.classList.add("in"); });
  }

  /* ---------- barra de compra fija en el celular ---------- */
  var sticky = $(".sticky"), hero = $(".hero");
  if (sticky && hero) {
    var onScroll = function () { sticky.classList.toggle("on", window.scrollY > hero.offsetHeight * 0.8); };
    window.addEventListener("scroll", onScroll, { passive: true }); onScroll();
  }

  /* ---------- calculadora de ganancia neta en Mercado Libre ---------- */
  // Tarifas de la ayuda oficial de Mercado Libre Argentina relevadas el 14/12/2026 (ver la guía del sitio).
  var CF = [[0, 1330], [15000, 2740], [24000, 3320], [33000, 0]];
  function costoFijo(p) { var v = 0; CF.forEach(function (t) { if (p >= t[0]) v = t[1]; }); return v; }
  function envioAuto(p) { return p >= 50000 ? 6790 : p >= 33000 ? 6190 : 0; }
  var ml = $("#calc-ml");
  if (ml) {
    var envEditado = false;
    var calcML = function () {
      var P = num($("#p", ml)), C = num($("#c", ml)), cat = num($("#cat", ml)) / 100, cuo = num($("#cuo", ml)) / 100,
          pub = num($("#pub", ml)) / 100, iibb = num($("#iibb", ml)) / 100, emp = num($("#emp", ml));
      var envEl = $("#env", ml), env = envEditado ? num(envEl) : envioAuto(P);
      if (!envEditado) envEl.value = env ? fmt.format(env) : "0";
      var cargo = P * cat, ccuo = P * cuo, cf = costoFijo(P), cpub = P * pub, imp = P * iibb;
      var deposita = P - cargo - ccuo - cf - env;
      var gan = deposita - cpub - imp - C - emp;
      var set = function (id, v) { var el = $("#" + id); if (el) el.textContent = v; };
      set("o-cargo", money(-cargo)); set("o-cuo", money(-ccuo)); set("o-cf", money(-cf)); set("o-env", money(-env));
      set("o-dep", money(deposita)); set("o-otros", money(-(cpub + imp + emp))); set("o-costo", money(-C));
      var big = $("#o-gan"); big.textContent = money(gan); big.classList.toggle("neg", gan < 0);
      set("o-margen", P ? "Margen sobre el precio: " + pct(gan / P) : "");
      // precio mínimo para no perder, considerando los saltos de costo fijo y envío gratis
      var r = cat + cuo + pub + iibb, tramos = [[0, 15000], [15000, 24000], [24000, 33000], [33000, 50000], [50000, 1e12]], min = null;
      if (r < 1) tramos.forEach(function (t) {
        var e = envEditado ? env : envioAuto(t[0]), x = (C + emp + costoFijo(t[0]) + e) / (1 - r);
        x = Math.max(x, t[0]);
        if (x < t[1] && (min === null || x < min)) min = x;
      });
      set("o-min", min ? "Precio mínimo para no perder: " + money(Math.ceil(min / 10) * 10) : "");
      var tot = Math.max(P, 1), seg = [["#1d4ed8", cargo + ccuo + cf], ["#93a4d8", env], ["#f59e0b", cpub + imp + emp], ["#9ca3af", C], [gan >= 0 ? "#16a34a" : "#d12b2b", Math.abs(gan)]];
      var bar = $("#o-bar");
      if (bar) bar.innerHTML = seg.map(function (s) { return '<i style="background:' + s[0] + ";width:" + Math.max(0, s[1] / (tot + (gan < 0 ? -gan : 0)) * 100) + '%"></i>'; }).join("");
    };
    $("#env", ml).addEventListener("input", function () { envEditado = this.value.trim() !== ""; });
    ml.addEventListener("input", calcML); ml.addEventListener("change", calcML);
    ml.addEventListener("submit", function (e) { e.preventDefault(); });
    calcML();
  }

  /* ---------- mini presupuesto mensual 50/30/20 ---------- */
  var pr = $("#calc-pres");
  if (pr) {
    var calcPres = function () {
      var ing = num($("#ing", pr)), fij = num($("#fij", pr)), cuo = num($("#cuot", pr)), varb = num($("#var", pr));
      var nec = fij + cuo, libre = ing - nec - varb;
      var set = function (id, v) { var el = $("#" + id); if (el) el.textContent = v; };
      var big = $("#o-libre"); big.textContent = money(libre); big.classList.toggle("neg", libre < 0);
      set("o-nec", ing ? pct(nec / ing) + " (ideal ≤ 50 %)" : "–");
      set("o-des", ing ? pct(varb / ing) + " (ideal ≤ 30 %)" : "–");
      set("o-aho", ing ? pct(Math.max(libre, 0) / ing) + " (ideal ≥ 20 %)" : "–");
      var msg = "";
      if (!ing) msg = "Carga tu ingreso para ver el resultado.";
      else if (libre < 0) msg = "Este mes gastas más de lo que entra. La planilla te muestra en qué categoría se va y qué cuotas siguen los meses que vienen.";
      else if (nec / ing > 0.5) msg = "Tus gastos fijos y cuotas pasan el 50 %. Con la planilla ves mes a mes cuándo terminan las cuotas y cuánto se libera.";
      else if (libre / ing < 0.2) msg = "Te queda menos del 20 % para ahorrar. Con el presupuesto por categoría ves dónde recortar.";
      else msg = "¡Bien! Estás dentro de la regla 50/30/20. Registra tu ahorro en dólares para seguir cuánto vale hoy en pesos.";
      set("o-msg", msg);
      var bar = $("#o-bar2"), t = Math.max(ing, nec + varb, 1);
      if (bar) bar.innerHTML = '<i style="background:#12833f;width:' + nec / t * 100 + '%"></i><i style="background:#f5b400;width:' + varb / t * 100 + '%"></i><i style="background:#22c55e;width:' + Math.max(libre, 0) / t * 100 + '%"></i>';
    };
    pr.addEventListener("input", calcPres); pr.addEventListener("submit", function (e) { e.preventDefault(); });
    calcPres();
  }

  /* ---------- aguinaldo (SAC) ---------- */
  var ag = $("#calc-sac");
  if (ag) {
    var calcSac = function () {
      var s = num($("#sueldo", ag)), sem = $("#sem", ag).value, dias = num($("#dias", ag)), tot = sem === "1" ? 181 : 184;
      if (!dias || dias > tot) dias = tot;
      var bruto = s / 2 * dias / tot, neto = bruto * 0.83;
      $("#o-sac").textContent = money(bruto);
      $("#o-sacn").textContent = money(neto);
      $("#o-sacd").textContent = "Días computados: " + dias + " de " + tot;
    };
    ag.addEventListener("input", calcSac); ag.addEventListener("change", calcSac); ag.addEventListener("submit", function (e) { e.preventDefault(); });
    calcSac();
  }

  /* ---------- calendario 2027 con feriados ---------- */
  // Ley 27.399. Al 14/12/2026 el decreto de días no laborables con fines turísticos de 2027 no estaba publicado.
  var FER = {
    "2027-01-01": ["Año Nuevo", "f"], "2027-02-08": ["Carnaval", "f"], "2027-02-09": ["Carnaval", "f"],
    "2027-03-24": ["Día Nacional de la Memoria por la Verdad y la Justicia", "f"], "2027-03-25": ["Jueves Santo (día no laborable)", "nl"],
    "2027-03-26": ["Viernes Santo", "f"], "2027-04-02": ["Día del Veterano y de los Caídos en la Guerra de Malvinas", "f"],
    "2027-05-01": ["Día del Trabajador", "f"], "2027-05-25": ["Día de la Revolución de Mayo", "f"],
    "2027-06-20": ["Paso a la Inmortalidad del Gral. Manuel Belgrano", "f"], "2027-06-21": ["Paso a la Inmortalidad del Gral. Güemes (trasladado del jueves 17/6)", "f"],
    "2027-07-09": ["Día de la Independencia", "f"], "2027-08-16": ["Paso a la Inmortalidad del Gral. San Martín (trasladado del martes 17/8)", "f"],
    "2027-10-11": ["Día del Respeto a la Diversidad Cultural (trasladado del martes 12/10)", "f"],
    "2027-11-20": ["Día de la Soberanía Nacional (cae sábado; traslado a confirmar)", "f"],
    "2027-12-08": ["Inmaculada Concepción de María", "f"], "2027-12-25": ["Navidad", "f"]
  };
  var MES = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"];
  var DIA = ["domingo", "lunes", "martes", "miércoles", "jueves", "viernes", "sábado"];
  var iso = function (d) { return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); };
  var cal = $("#cal");
  if (cal) {
    var hoy = new Date(), m = hoy.getFullYear() === 2027 ? hoy.getMonth() : 0;
    var pinta = function () {
      $("#cal-mes").textContent = MES[m] + " 2027";
      var g = ["L", "M", "M", "J", "V", "S", "D"].map(function (x) { return '<div class="dn">' + x + "</div>"; }).join("");
      var d1 = new Date(2027, m, 1), off = (d1.getDay() + 6) % 7, n = new Date(2027, m + 1, 0).getDate(), lista = [];
      for (var i = 0; i < off; i++) g += "<div></div>";
      for (var d = 1; d <= n; d++) {
        var dt = new Date(2027, m, d), k = iso(dt), f = FER[k], c = "d";
        if (dt.getDay() === 0 || dt.getDay() === 6) c += " we";
        if (f) { c += f[1] === "nl" ? " nl" : " fer"; lista.push("<li><b>" + DIA[dt.getDay()] + " " + d + ":</b> " + f[0] + "</li>"); }
        if (k === iso(hoy)) c += " hoy";
        g += '<div class="' + c + '"' + (f ? ' title="' + f[0] + '"' : "") + ">" + d + "</div>";
      }
      $(".cal-grid", cal).innerHTML = g;
      $(".cal-list", cal).innerHTML = lista.length ? lista.join("") : "<li>Este mes no tiene feriados nacionales.</li>";
    };
    $("#cal-prev").addEventListener("click", function () { m = (m + 11) % 12; pinta(); });
    $("#cal-next").addEventListener("click", function () { m = (m + 1) % 12; pinta(); });
    pinta();
    // fines de semana largos: tramos de 3 o más días seguidos sin trabajar (sábado, domingo o feriado)
    var fl = $("#findes");
    if (fl) {
      var libre = function (d) { var f = FER[iso(d)]; return d.getDay() === 0 || d.getDay() === 6 || (f && f[1] === "f"); };
      var out = [], d = new Date(2027, 0, 1), fin = new Date(2027, 11, 31);
      while (d <= fin) {
        if (libre(d)) {
          var ini = new Date(d), nd = 0, nom = [];
          while (d <= fin && libre(d)) { if (FER[iso(d)]) nom.push(FER[iso(d)][0].split(" (")[0]); nd++; d.setDate(d.getDate() + 1); }
          var ult = new Date(d); ult.setDate(ult.getDate() - 1);
          if (nd >= 3) out.push({ ini: ini, fin: ult, n: nd, nom: nom });
        } else d.setDate(d.getDate() + 1);
      }
      var prox = out.filter(function (x) { return x.fin >= hoy; })[0];
      fl.innerHTML = out.map(function (x) {
        var t = DIA[x.ini.getDay()] + " " + x.ini.getDate() + "/" + (x.ini.getMonth() + 1) + " al " + DIA[x.fin.getDay()] + " " + x.fin.getDate() + "/" + (x.fin.getMonth() + 1);
        return '<div class="fl"><b>' + x.n + " días · " + t + (x === prox ? " · el próximo" : "") + "</b>" + x.nom.join(" + ") + "</div>";
      }).join("");
      var cnt = $("#findes-n"); if (cnt) cnt.textContent = out.length;
    }
  }
})();
/* Demo del CRM (landing en inglés): ingreso esperado ponderado por etapa */
(function () {
  var box = document.getElementById("crm-demo");
  if (!box) return;
  var f = new Intl.NumberFormat("en-US", { style: "currency", currency: "USD", maximumFractionDigits: 0 });
  function calc() {
    var v = box.querySelectorAll("[data-v]"), s = box.querySelectorAll("[data-s]"), open = 0, exp = 0;
    for (var i = 0; i < v.length; i++) { var x = parseFloat(v[i].value) || 0; open += x; exp += x * parseFloat(s[i].value); }
    document.getElementById("crm-open").textContent = f.format(open);
    document.getElementById("crm-exp").textContent = f.format(exp);
  }
  box.addEventListener("input", calc); box.addEventListener("change", calc); calc();
})();
