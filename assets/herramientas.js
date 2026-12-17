/* Planisheets: free in-browser tools (vanilla JS, no libraries, no network calls).
   Every [data-tool] element is wired up here. Fee data lives in the HTML (data-* attributes
   written by _gen/herramientas.py); the math lives in the pure functions below, which
   scripts/test-herramientas.js tests with Node. */
(function (root) {
  "use strict";

  /* ================================================================ pure functions */
  var pos = function (n) { return isFinite(n) && n > 0 ? n : 0; };

  // ---- Etsy. Rates in %, money in the shop currency. o = {price, qty, disc, ship, gift, listing,
  // pct, flat, reg, offsite (bool), orate, cap, vat, tax, cost, label}
  function etsyFees(o) {
    var qty = Math.max(1, Math.round(o.qty || 1));
    var item = pos(o.price) * qty * (1 - pos(o.disc) / 100);
    var total = item + pos(o.ship) + pos(o.gift);
    var vat = pos(o.vat) / 100;
    var f = {
      listing: pos(o.listing) * qty,
      transaction: total * 0.065,
      processing: total > 0 ? total * (1 + pos(o.tax) / 100) * pos(o.pct) / 100 + pos(o.flat) : 0,
      regulatory: total * pos(o.reg) / 100,
      offsite: o.offsite ? Math.min(total * pos(o.orate) / 100, o.cap == null ? 100 : o.cap) : 0
    };
    f.vat = (f.listing + f.transaction + f.processing + f.regulatory + f.offsite) * vat;
    var fees = f.listing + f.transaction + f.processing + f.regulatory + f.offsite + f.vat;
    var costs = pos(o.cost) + pos(o.label);
    var net = total - fees - costs;
    return { item: item, total: total, fees: f, feeTotal: fees, costs: costs, net: net,
             feeShare: total ? fees / total : 0, margin: total ? net / total : 0 };
  }
  // Item price (per unit) that leaves `margin` % of the order total as profit. Ignores the Offsite Ads cap.
  function etsyPriceFor(o, margin) {
    var qty = Math.max(1, Math.round(o.qty || 1)), vat = 1 + pos(o.vat) / 100;
    var rate = (0.065 + pos(o.reg) / 100 + (o.offsite ? pos(o.orate) / 100 : 0)) * vat +
               pos(o.pct) / 100 * (1 + pos(o.tax) / 100) * vat;
    var fixed = (pos(o.listing) * qty + pos(o.flat)) * vat + pos(o.cost) + pos(o.label);
    var k = 1 - rate - (margin || 0) / 100;
    if (k <= 0) return null;
    var total = fixed / k;
    var p = (total - pos(o.ship) - pos(o.gift)) / (qty * (1 - pos(o.disc) / 100));
    return p > 0 ? p : 0;
  }

  // ---- Mercado Libre. o = {price, com, cuo, unit, ship, ret, other, ads, pack, cost}; % values in %.
  function mlFees(o) {
    var P = pos(o.price);
    var f = {
      commission: P * pos(o.com) / 100,
      installments: P * pos(o.cuo) / 100,
      unit: pos(o.unit),
      ship: pos(o.ship),
      ret: P * pos(o.ret) / 100,
      other: P * pos(o.other) / 100,
      ads: P * pos(o.ads) / 100
    };
    var ml = f.commission + f.installments + f.unit + f.ship;
    var net = P - ml - f.ret - f.other - f.ads - pos(o.pack) - pos(o.cost);
    return { fees: f, ml: ml, deposit: P - ml - f.ret, net: net, margin: P ? net / P : 0 };
  }
  // Argentina: "costo por unidad vendida" for Flex, acordar con el comprador and retiro (ayuda/870).
  var AR_UNIT = [[0, 1330], [15000, 2740], [24000, 3320], [33000, 0]];
  function arUnitFee(price) { var v = 0; AR_UNIT.forEach(function (t) { if (price >= t[0]) v = t[1]; }); return v; }
  // Mexico: ISR + IVA withheld from individuals (personas físicas), on the price without VAT (16 %).
  function mxRetention(mode) {
    if (mode === "rfc") return (2.5 + 8) / 1.16;
    if (mode === "norfc") return (20 + 16) / 1.16;
    return 0;
  }
  // Lowest price with profit >= 0. tiers: list of [from, unitFee] (AR Flex) or null (fixed unit fee).
  function mlBreakeven(o, tiers) {
    var r = (pos(o.com) + pos(o.cuo) + pos(o.ret) + pos(o.other) + pos(o.ads)) / 100;
    if (r >= 1) return null;
    var base = pos(o.ship) + pos(o.pack) + pos(o.cost);
    if (!tiers) return (base + pos(o.unit)) / (1 - r);
    var best = null;
    for (var i = 0; i < tiers.length; i++) {
      var lo = tiers[i][0], hi = i + 1 < tiers.length ? tiers[i + 1][0] : Infinity;
      var x = Math.max(lo, (base + tiers[i][1]) / (1 - r));
      if (x < hi && (best === null || x < best)) best = x;
    }
    return best;
  }

  // ---- Amazon referral fee. rule = {t:"flat", p} | {t:"marg", tiers:[[upTo|null, p], ...]} |
  // {t:"whole", tiers:[[upTo|null, p], ...]} ; plus min (minimum fee) and close (closing fee).
  function amazonReferral(total, rule) {
    total = pos(total);
    var fee = 0, i, prev = 0;
    if (rule.t === "flat") fee = total * rule.p / 100;
    else if (rule.t === "marg") {
      for (i = 0; i < rule.tiers.length; i++) {
        var cap = rule.tiers[i][0] == null ? Infinity : rule.tiers[i][0];
        if (total > prev) fee += (Math.min(total, cap) - prev) * rule.tiers[i][1] / 100;
        prev = cap;
      }
    } else if (rule.t === "whole") {
      for (i = 0; i < rule.tiers.length; i++) {
        if (rule.tiers[i][0] == null || total <= rule.tiers[i][0]) { fee = total * rule.tiers[i][1] / 100; break; }
      }
    }
    if (total > 0 && rule.min) fee = Math.max(fee, rule.min);
    return fee;
  }
  // o = {price, ship, gift, rule, plan ("ind"|"pro"), units, cost, shipcost}
  function amazonFees(o) {
    var total = pos(o.price) + pos(o.ship) + pos(o.gift);
    var referral = amazonReferral(total, o.rule);
    var closing = total > 0 ? pos(o.rule.close) : 0;
    var plan = total > 0 ? (o.plan === "pro" ? 39.99 / Math.max(1, pos(o.units) || 1) : 0.99) : 0;
    var fees = referral + closing + plan;
    var net = total - fees - pos(o.cost) - pos(o.shipcost);
    return { total: total, referral: referral, closing: closing, plan: plan, fees: fees, net: net,
             margin: total ? net / total : 0 };
  }

  // ---- 50/30/20 budget. actual = {needs, wants, savings} (optional)
  function budget503020(income, actual) {
    income = pos(income);
    var t = { needs: income * 0.5, wants: income * 0.3, savings: income * 0.2 };
    var out = { income: income, target: t, actual: null };
    if (actual) {
      var a = { needs: pos(actual.needs), wants: pos(actual.wants), savings: pos(actual.savings) };
      a.left = income - a.needs - a.wants - a.savings;
      a.pct = {};
      a.diff = {};
      ["needs", "wants", "savings"].forEach(function (k) {
        a.pct[k] = income ? a[k] / income : 0;
        a.diff[k] = a[k] - t[k];
      });
      out.actual = a;
    }
    return out;
  }

  // ---- savings goal. Annual rate in %, compounded monthly, deposits at the end of each month.
  function monthlyNeeded(goal, current, months, rate) {
    goal = pos(goal); current = pos(current); months = Math.round(pos(months));
    if (!months) return null;
    var i = pos(rate) / 1200;
    if (!i) return Math.max(0, (goal - current) / months);
    var g = Math.pow(1 + i, months);
    return Math.max(0, (goal - current * g) * i / (g - 1));
  }
  function monthsToGoal(goal, current, monthly, rate) {
    goal = pos(goal); current = pos(current); monthly = pos(monthly);
    if (current >= goal) return 0;
    var i = pos(rate) / 1200;
    if (!i) return monthly ? Math.ceil((goal - current) / monthly - 1e-9) : null;
    if (!monthly && !current) return null;
    var n = Math.log((goal * i + monthly) / (current * i + monthly)) / Math.log(1 + i);
    return Math.ceil(n - 1e-9);
  }
  function futureValue(current, monthly, months, rate) {
    var i = pos(rate) / 1200, n = Math.round(pos(months));
    if (!i) return pos(current) + pos(monthly) * n;
    var g = Math.pow(1 + i, n);
    return pos(current) * g + pos(monthly) * (g - 1) / i;
  }
  // Whole months from `from` to `to` (Date objects), counting a partial month as a full one.
  function monthsBetween(from, to) {
    var m = (to.getFullYear() - from.getFullYear()) * 12 + to.getMonth() - from.getMonth();
    if (to.getDate() > from.getDate()) m += 1;
    return Math.max(0, m);
  }

  // ---- calendars. month 0-11; weekStart 1 = Monday, 0 = Sunday.
  function daysInMonth(y, m) { return new Date(y, m + 1, 0).getDate(); }
  function monthOffset(y, m, weekStart) { return (new Date(y, m, 1).getDay() - weekStart + 7) % 7; }
  function monthMatrix(y, m, weekStart) {
    var cells = [], off = monthOffset(y, m, weekStart), n = daysInMonth(y, m), d;
    for (d = 0; d < off; d++) cells.push(null);
    for (d = 1; d <= n; d++) cells.push(d);
    while (cells.length % 7) cells.push(null);
    var weeks = [];
    for (d = 0; d < cells.length; d += 7) weeks.push(cells.slice(d, d + 7));
    return weeks;
  }
  function isoDate(y, m, d) { return y + "-" + (m < 9 ? "0" : "") + (m + 1) + "-" + (d < 10 ? "0" : "") + d; }

  // ---- debt payoff. debts = [{name, bal, apr (% a year), min}], budget = total paid per month toward all debts.
  // method "snowball" (smallest balance first), "avalanche" (highest rate first) or "min" (minimums only).
  // Each month: interest accrues (apr/12), minimums are paid, and everything left over (budget minus the
  // minimums still due, including those freed by paid-off debts) goes to the target debt. Max 600 months.
  function debtPlan(debts, budget, method) {
    var d = debts.filter(function (x) { return pos(x.bal) > 0; }).map(function (x, i) {
      return { i: i, name: x.name, bal: pos(x.bal), r: pos(x.apr) / 1200, min: pos(x.min), paid: 0, interest: 0, month: 0 };
    });
    var res = { months: 0, interest: 0, paid: 0, order: [], ok: true, short: false, minTotal: 0, series: [] };
    if (!d.length) return res;
    res.minTotal = d.reduce(function (a, x) { return a + x.min; }, 0);
    var pay = method === "min" ? res.minTotal : pos(budget);
    if (method !== "min" && pay < res.minTotal - 1e-9) { res.short = true; }
    var rank = d.slice().sort(method === "avalanche" ? function (a, b) { return b.r - a.r || a.bal - b.bal; }
                                                    : function (a, b) { return a.bal - b.bal || b.r - a.r; });
    for (var m = 1; m <= 600; m++) {
      var left = pay;
      d.forEach(function (x) { if (x.bal > 0) { var it = x.bal * x.r; x.bal += it; x.interest += it; res.interest += it; } });
      d.forEach(function (x) { if (x.bal > 0) { var p = Math.min(x.min, x.bal, Math.max(0, left)); x.bal -= p; x.paid += p; left -= p; } });
      if (method !== "min") rank.forEach(function (x) { if (x.bal > 0 && left > 0) { var p = Math.min(left, x.bal); x.bal -= p; x.paid += p; left -= p; } });
      var tot = 0;
      d.forEach(function (x) { if (x.bal < 0.005 && !x.month) { x.bal = 0; x.month = m; res.order.push(x); } tot += x.bal; });
      res.series.push(tot);
      if (tot < 0.005) { res.months = m; break; }
    }
    if (!res.months) { res.ok = false; res.months = null; }
    res.paid = d.reduce(function (a, x) { return a + x.paid; }, 0);
    return res;
  }

  var api = { etsyFees: etsyFees, etsyPriceFor: etsyPriceFor, mlFees: mlFees, arUnitFee: arUnitFee, AR_UNIT: AR_UNIT,
    mxRetention: mxRetention, mlBreakeven: mlBreakeven, amazonReferral: amazonReferral, amazonFees: amazonFees,
    budget503020: budget503020, monthlyNeeded: monthlyNeeded, monthsToGoal: monthsToGoal, futureValue: futureValue,
    monthsBetween: monthsBetween, daysInMonth: daysInMonth, monthOffset: monthOffset, monthMatrix: monthMatrix, isoDate: isoDate, debtPlan: debtPlan };
  if (typeof module !== "undefined" && module.exports) { module.exports = api; return; }
  if (typeof document === "undefined") return;

  /* ================================================================ DOM wiring */
  var LANG = (document.documentElement.lang || "es").slice(0, 2) === "en" ? "en" : "es";
  var LOC = LANG === "en" ? "en-US" : "es";
  var T = {
    es: { margin: "Margen sobre el total: ", marginP: "Margen sobre el precio: ", loss: "Con estos datos pierdes dinero en cada venta.", none: "–",
          months: function (n) { return n === 1 ? "1 mes" : n + " meses"; }, reach: "Llegas a tu meta en ",
          by: " (aprox. ", noReach: "Con ese monto no llegas a la meta. Sube el ahorro mensual.",
          perMonth: "por mes", over: "de más", under: "de menos", ok: "en el objetivo", left: "Te queda sin asignar: ",
          fill: "Escribe tu ingreso para ver el reparto.", tooMuch: "Gastas más de lo que ingresa.",
          noHol: "Sin días festivos en este mes.", habit: "Hábito", year: "Calendario 2027",
          tracker: "Habit tracker", done: "Ya alcanzaste tu meta." },
    en: { margin: "Margin on the order total: ", marginP: "Margin on the price: ", loss: "With these numbers you lose money on every sale.", none: "–",
          months: function (n) { return n === 1 ? "1 month" : n + " months"; }, reach: "You reach your goal in ",
          by: " (around ", noReach: "With that amount you never reach the goal. Save more per month.",
          perMonth: "per month", over: "over", under: "under", ok: "on target", left: "Left unassigned: ",
          fill: "Type your income to see the split.", tooMuch: "You spend more than you earn.",
          noHol: "No holidays this month.", habit: "Habit", year: "2027 Calendar",
          tracker: "Habit Tracker", done: "You already reached your goal." }
  }[LANG];

  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var num = function (form, name) {
    var el = form.elements[name];
    if (!el) return 0;
    var v = parseFloat(String(el.value).replace(",", "."));
    return isNaN(v) ? 0 : v;
  };
  var val = function (form, name) { var el = form.elements[name]; return el ? el.value : ""; };
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  // Spanish pages: show each currency the way its own country writes it (US$ 14.55, MX$ 499.00, AR$ 52.900,00)
  var CLOC = { USD: "es-US", MXN: "es-MX", ARS: "es-AR", EUR: "es-ES" };
  var money = function (cur) {
    var nf, loc = LANG === "es" && cur && CLOC[cur] ? CLOC[cur] : LOC;
    try { nf = new Intl.NumberFormat(loc, cur ? { style: "currency", currency: cur, currencyDisplay: "narrowSymbol" } :
                                              { minimumFractionDigits: 2, maximumFractionDigits: 2 }); }
    catch (e) { nf = new Intl.NumberFormat(LOC, { minimumFractionDigits: 2, maximumFractionDigits: 2 }); }
    return function (n) { return n == null || !isFinite(n) ? T.none : nf.format(Math.abs(n) < 0.005 ? 0 : n); };
  };
  var pctf = new Intl.NumberFormat(LOC, { style: "percent", maximumFractionDigits: 1 });
  var pct = function (n) { return isFinite(n) ? pctf.format(n) : T.none; };
  var put = function (box, key, text) { $$('[data-o="' + key + '"]', box).forEach(function (el) { el.textContent = text; }); };
  var bar = function (box, parts) {
    var el = $(".bar", box); if (!el) return;
    var sum = parts.reduce(function (a, p) { return a + Math.max(0, p[1]); }, 0) || 1;
    el.innerHTML = parts.map(function (p) { return '<i class="' + p[0] + '" style="width:' + (Math.max(0, p[1]) / sum * 100).toFixed(2) + '%"></i>'; }).join("");
  };
  var live = function (box, fn) {
    var form = $("form", box);
    form.addEventListener("submit", function (e) { e.preventDefault(); });
    form.addEventListener("input", fn); form.addEventListener("change", fn);
    fn();
  };
  var opt = function (sel) { return sel.options[sel.selectedIndex] || {}; };
  var data = function (el, k) { return el.getAttribute ? parseFloat(el.getAttribute("data-" + k)) || 0 : 0; };

  var TOOLS = {};

  TOOLS.etsy = function (box) {
    var form = $("form", box);
    live(box, function () {
      var c = opt(form.elements.country), cur = c.getAttribute("data-cur") || "USD", m = money(cur);
      $$("[data-cur]", box).forEach(function (el) { if (el.tagName !== "OPTION") el.textContent = cur; });
      var o = { price: num(form, "price"), qty: num(form, "qty"), disc: num(form, "disc"), ship: num(form, "ship"),
                gift: num(form, "gift"), listing: num(form, "listing"), pct: data(c, "pct"), flat: data(c, "flat"),
                reg: data(c, "reg"), offsite: form.elements.offsite.checked, orate: num(form, "orate"),
                vat: num(form, "vat"), tax: num(form, "tax"), cost: num(form, "cost"), label: num(form, "label") };
      var r = etsyFees(o);
      put(box, "total", m(r.total));
      ["listing", "transaction", "processing", "regulatory", "offsite", "vat"].forEach(function (k) { put(box, k, m(-r.fees[k])); });
      put(box, "fees", m(r.feeTotal)); put(box, "feeshare", pct(r.feeShare));
      put(box, "costs", m(-r.costs)); put(box, "net", m(r.net));
      put(box, "margin", r.total ? T.margin + pct(r.margin) : "");
      put(box, "breakeven", m(etsyPriceFor(o, 0)));
      put(box, "target", m(etsyPriceFor(o, num(form, "goal"))));
      $('[data-o="net"]', box).classList.toggle("neg", r.net < 0);
      bar(box, [["c1", r.feeTotal], ["c3", r.costs], ["c4", r.net]]);
      $$("[data-if-offsite]", box).forEach(function (el) { el.hidden = !o.offsite; });
    });
  };

  TOOLS.ml = function (box) {
    var form = $("form", box), comEdited = false;
    form.elements.com.addEventListener("input", function () { comEdited = true; });
    var sync = function () {
      var country = val(form, "country");
      $$("[data-only]", box).forEach(function (el) {
        var on = el.getAttribute("data-only") === country;
        el.hidden = !on;
        $$("input,select", el).forEach(function (i) { i.disabled = !on; });
      });
      var t = country === "MX" ? opt(form.elements.tipo) : opt(form.elements.country);
      var hint = $('[data-o="range"]', box);
      if (hint) hint.textContent = t.getAttribute("data-range") || "";
      if (!comEdited) form.elements.com.value = t.getAttribute("data-max") || "";
      var flex = country === "AR" && val(form, "log") === "flex";
      var unit = form.elements.unit;
      unit.readOnly = flex;
      if (flex) unit.value = arUnitFee(num(form, "price"));
    };
    form.elements.country.addEventListener("change", function () { comEdited = false; });
    form.elements.tipo.addEventListener("change", function () { comEdited = false; });
    live(box, function () {
      sync();
      var country = val(form, "country"), m = money(country === "AR" ? "ARS" : "MXN");
      var o = { price: num(form, "price"), com: num(form, "com"), cuo: country === "AR" ? num(form, "cuo") : 0,
                unit: country === "AR" ? num(form, "unit") : 0, ship: num(form, "ship"),
                ret: country === "MX" ? mxRetention(val(form, "ret")) : 0, other: num(form, "other"),
                ads: num(form, "ads"), pack: num(form, "pack"), cost: num(form, "cost") };
      var r = mlFees(o);
      put(box, "commission", m(-r.fees.commission)); put(box, "installments", m(-r.fees.installments));
      put(box, "unit", m(-r.fees.unit)); put(box, "ship", m(-r.fees.ship)); put(box, "ret", m(-r.fees.ret));
      put(box, "deposit", m(r.deposit)); put(box, "others", m(-(r.fees.other + r.fees.ads + o.pack)));
      put(box, "cost", m(-o.cost)); put(box, "net", m(r.net));
      put(box, "margin", o.price ? T.marginP + pct(r.margin) : "");
      var flex = country === "AR" && val(form, "log") === "flex";
      put(box, "breakeven", m(mlBreakeven(o, flex ? AR_UNIT : null)));
      $('[data-o="net"]', box).classList.toggle("neg", r.net < 0);
      // MX: shipping is charged on every Mercado Envíos sale; AR: free shipping is mandatory from $33.000
      var need = o.price > 0 && !o.ship && (country === "MX" || o.price >= 33000);
      $$("[data-warn]", box).forEach(function (w) { w.hidden = !(need && w.getAttribute("data-warn") === country); });
      bar(box, [["c1", r.ml], ["c2", r.fees.ret + r.fees.other + r.fees.ads + o.pack], ["c3", o.cost], ["c4", r.net]]);
    });
  };

  TOOLS.amazon = function (box) {
    var form = $("form", box), m = money("USD");
    live(box, function () {
      var rule = JSON.parse(opt(form.elements.cat).getAttribute("data-rule") || '{"t":"flat","p":15,"min":0.3}');
      var plan = val(form, "plan");
      var u = $("[data-if-pro]", box); if (u) u.hidden = plan !== "pro";
      var r = amazonFees({ price: num(form, "price"), ship: num(form, "ship"), gift: num(form, "gift"), rule: rule,
                           plan: plan, units: num(form, "units"), cost: num(form, "cost"), shipcost: num(form, "shipcost") });
      put(box, "total", m(r.total)); put(box, "referral", m(-r.referral)); put(box, "closing", m(-r.closing));
      put(box, "plan", m(-r.plan)); put(box, "fees", m(r.fees)); put(box, "net", m(r.net));
      put(box, "costs", m(-(num(form, "cost") + num(form, "shipcost"))));
      put(box, "refpct", r.total ? pct(r.referral / r.total) : T.none);
      put(box, "margin", r.total ? T.margin + pct(r.margin) : "");
      $('[data-o="net"]', box).classList.toggle("neg", r.net < 0);
      bar(box, [["c1", r.fees], ["c3", num(form, "cost") + num(form, "shipcost")], ["c4", r.net]]);
    });
  };

  TOOLS.b503020 = function (box) {
    var form = $("form", box), m = money(null);
    live(box, function () {
      var inc = num(form, "income");
      var hasActual = ["needs", "wants", "savings"].some(function (k) { return form.elements[k].value !== ""; });
      var r = budget503020(inc, hasActual ? { needs: num(form, "needs"), wants: num(form, "wants"), savings: num(form, "savings") } : null);
      ["needs", "wants", "savings"].forEach(function (k) {
        put(box, "t-" + k, m(r.target[k]));
        if (r.actual) {
          var d = r.actual.diff[k], word = Math.abs(d) < 0.005 ? T.ok : (d > 0 ? T.over : T.under);
          put(box, "a-" + k, pct(r.actual.pct[k]) + " · " + (Math.abs(d) < 0.005 ? word : m(Math.abs(d)) + " " + word));
        } else put(box, "a-" + k, T.none);
      });
      var msg = !inc ? T.fill : (r.actual && r.actual.left < 0 ? T.tooMuch : (r.actual ? T.left + m(r.actual.left) : ""));
      put(box, "msg", msg);
      var cmp = $("[data-if-actual]", box); if (cmp) cmp.hidden = !r.actual;
      bar(box, r.actual ? [["c1", r.actual.needs], ["c2", r.actual.wants], ["c4", r.actual.savings], ["c5", Math.max(0, r.actual.left)]]
                        : [["c1", r.target.needs], ["c2", r.target.wants], ["c4", r.target.savings]]);
    });
  };

  TOOLS.savings = function (box) {
    var form = $("form", box), m = money(null);
    var dateEl = form.elements.date;
    if (dateEl && !dateEl.value) { var d0 = new Date(); d0.setMonth(d0.getMonth() + 12); dateEl.value = d0.toISOString().slice(0, 10); }
    var dfmt = new Intl.DateTimeFormat(LOC, { month: "long", year: "numeric" });
    live(box, function () {
      var mode = val(form, "mode");
      $$("[data-mode]", box).forEach(function (el) { el.hidden = el.getAttribute("data-mode").split(" ").indexOf(mode) < 0; });
      var goal = num(form, "goal"), cur = num(form, "current"), rate = num(form, "rate"), today = new Date();
      var big = $('[data-o="big"]', box), months, monthly;
      if (mode === "amount") {
        monthly = num(form, "monthly");
        months = monthsToGoal(goal, cur, monthly, rate);
        if (months === 0) { put(box, "big", T.done); put(box, "detail", ""); }
        else if (months == null || !isFinite(months)) { put(box, "big", T.none); put(box, "detail", T.noReach); }
        else {
          var end = new Date(today.getFullYear(), today.getMonth() + months, 1);
          put(box, "big", T.months(months)); put(box, "detail", T.reach + T.months(months) + T.by + dfmt.format(end) + ").");
        }
      } else {
        months = mode === "date" && dateEl.value ? monthsBetween(today, new Date(dateEl.value + "T00:00:00")) : Math.round(num(form, "months"));
        monthly = monthlyNeeded(goal, cur, months, rate);
        put(box, "big", monthly == null ? T.none : (cur >= goal && goal ? T.done : m(monthly)));
        put(box, "detail", monthly == null ? "" : T.months(months) + " · " + m(monthly) + " " + T.perMonth);
      }
      var n = months || 0, dep = (monthly || 0) * n, fv = futureValue(cur, monthly || 0, n, rate);
      put(box, "deposits", m(dep)); put(box, "interest", m(Math.max(0, fv - cur - dep))); put(box, "final", m(fv));
      if (big) big.classList.toggle("neg", false);
      bar(box, [["c3", cur], ["c1", dep], ["c4", Math.max(0, fv - cur - dep)]]);
    });
  };

  // shared by calendar and habit tracker: paper size for @page
  var pageStyle = function (paper) {
    var st = document.getElementById("tool-page-size");
    if (!st) { st = document.createElement("style"); st.id = "tool-page-size"; document.head.appendChild(st); }
    st.textContent = "@page{size:" + (paper === "letter" ? "letter" : "A4") + " landscape;margin:9mm}";
  };
  var monthName = function (m, style) { return new Intl.DateTimeFormat(LOC, { month: style || "long" }).format(new Date(2027, m, 1)); };
  var dayNames = function (weekStart, style) {
    var f = new Intl.DateTimeFormat(LOC, { weekday: style || "short" }), out = [];
    for (var i = 0; i < 7; i++) out.push(f.format(new Date(2027, 1, ((weekStart + i) % 7) || 7))); // Feb 2027 starts on Monday
    return out;
  };
  var cap = function (s) { return s.charAt(0).toUpperCase() + s.slice(1); };

  TOOLS.cal = function (box) {
    var form = $("form", box), area = $(".print-area", box);
    var DATA = JSON.parse(($("script.tool-data", box) || {}).textContent || "{}");
    var draw = function () {
      var ws = val(form, "week") === "sun" ? 0 : 1, code = val(form, "country"), H = (DATA[code] || {}).h || {};
      var withMonths = form.elements.months.checked, heads = dayNames(ws, "narrow");
      pageStyle(val(form, "paper"));
      var grid = function (m, big) {
        var h = '<table class="mgrid' + (big ? " big" : "") + '"><thead><tr>' + (big ? dayNames(ws, "long") : heads).map(function (d) { return "<th>" + esc(cap(d)) + "</th>"; }).join("") + "</tr></thead><tbody>";
        monthMatrix(2027, m, ws).forEach(function (w) {
          h += "<tr>" + w.map(function (d) {
            if (!d) return "<td></td>";
            var k = isoDate(2027, m, d), dow = new Date(2027, m, d).getDay(), cls = [];
            if (dow === 0 || dow === 6) cls.push("we");
            if (H[k]) cls.push("hol");
            return '<td class="' + cls.join(" ") + '"' + (H[k] ? ' title="' + esc(H[k]) + '"' : "") + "><span>" + d + "</span>" + (big && H[k] ? "<small>" + esc(H[k]) + "</small>" : "") + "</td>";
          }).join("") + "</tr>";
        });
        return h + "</tbody></table>";
      };
      var title = DATA[code] && DATA[code].name ? " · " + DATA[code].name : "";
      var html = '<div class="sheet year"><h2 class="sheet-t">' + esc(T.year + title) + '</h2><div class="ygrid">';
      for (var m = 0; m < 12; m++) html += '<div class="ym"><h3>' + esc(cap(monthName(m))) + "</h3>" + grid(m, false) + "</div>";
      html += "</div>";
      var keys = Object.keys(H).sort();
      if (keys.length) {
        var df = new Intl.DateTimeFormat(LOC, { day: "numeric", month: "short" });
        html += '<ol class="hol-list">' + keys.map(function (k) {
          var p = k.split("-");
          return "<li><b>" + esc(df.format(new Date(2027, +p[1] - 1, +p[2]))) + "</b> " + esc(H[k]) + "</li>";
        }).join("") + "</ol>";
      }
      html += "</div>";
      if (withMonths) for (m = 0; m < 12; m++) {
        var mk = keys.filter(function (k) { return +k.split("-")[1] === m + 1; });
        html += '<div class="sheet month"><h2 class="sheet-t">' + esc(cap(monthName(m)) + " 2027" + title) + "</h2>" + grid(m, true) +
          '<p class="hol-foot">' + (mk.length ? "" : esc(T.noHol)) + "</p></div>";
      }
      area.innerHTML = html;
      var src = $('[data-o="src"]', box);
      if (src) src.innerHTML = DATA[code] && DATA[code].note ? DATA[code].note : "";
    };
    form.addEventListener("submit", function (e) { e.preventDefault(); window.print(); });
    form.addEventListener("input", draw); form.addEventListener("change", draw);
    draw();
  };

  TOOLS.habits = function (box) {
    var form = $("form", box), area = $(".print-area", box);
    var draw = function () {
      var m = parseInt(val(form, "month"), 10) || 0, n = daysInMonth(2027, m);
      pageStyle(val(form, "paper"));
      var names = $$('input[name="habit"]', form).map(function (i) { return i.value.trim(); });
      while (names.length && !names[names.length - 1]) names.pop();
      if (names.length < 10) for (var e = names.length; e < 10; e++) names.push("");
      var letter = new Intl.DateTimeFormat(LOC, { weekday: "narrow" });
      var who = val(form, "title").trim();
      var h = '<div class="sheet habits"><h2 class="sheet-t">' + esc((who ? who + " · " : T.tracker + " · ") + cap(monthName(m)) + " 2027") +
        '</h2><table class="hgrid"><thead><tr><th class="hn">' + esc(T.habit) + "</th>";
      for (var d = 1; d <= n; d++) {
        var dow = new Date(2027, m, d).getDay();
        h += '<th class="' + (dow === 0 || dow === 6 ? "we" : "") + '"><small>' + esc(letter.format(new Date(2027, m, d))) + "</small>" + d + "</th>";
      }
      h += "</tr></thead><tbody>";
      names.forEach(function (nm) {
        h += '<tr><th class="hn">' + esc(nm) + "</th>";
        for (var d2 = 1; d2 <= n; d2++) { var w = new Date(2027, m, d2).getDay(); h += '<td class="' + (w === 0 || w === 6 ? "we" : "") + '"></td>'; }
        h += "</tr>";
      });
      area.innerHTML = h + "</tbody></table></div>";
    };
    form.addEventListener("submit", function (e) { e.preventDefault(); window.print(); });
    form.addEventListener("input", draw); form.addEventListener("change", draw);
    draw();
  };

  TOOLS.debt = function (box) {
    var form = $("form", box), list = $(".debts", box), tpl = $("template", box), m = money(null);
    var dfmt = new Intl.DateTimeFormat(LOC, { month: "long", year: "numeric" });
    var D = LANG === "en" ? { snow: "Snowball", ava: "Avalanche", min: "Minimums only", never: "Never (payments don't cover interest)",
        short: "Your monthly amount is lower than the sum of the minimums (", fill: "Add at least one debt with a balance.",
        best: function (a, n) { return a + " saves you " + n + " in interest"; }, same: "Both methods cost the same here.",
        vsMin: function (n, mo) { return "vs. paying only minimums you save " + n + " and " + mo + "."; }, mo: function (n) { return n === 1 ? "1 month" : n + " months"; },
        debt: "Debt" }
      : { snow: "Bola de nieve", ava: "Avalancha", min: "Solo mínimos", never: "Nunca (los pagos no cubren el interés)",
        short: "Tu pago mensual es menor que la suma de los mínimos (", fill: "Carga al menos una deuda con saldo.",
        best: function (a, n) { return a + " te ahorra " + n + " de intereses"; }, same: "Los dos métodos cuestan lo mismo en este caso.",
        vsMin: function (n, mo) { return "Frente a pagar solo mínimos ahorras " + n + " y " + mo + "."; }, mo: function (n) { return n === 1 ? "1 mes" : n + " meses"; },
        debt: "Deuda" };
    var addRow = function () {
      if ($$(".debt-row", list).length >= 10) return;
      list.appendChild(tpl.content.cloneNode(true)); run();
    };
    $("[data-add]", box).addEventListener("click", addRow);
    list.addEventListener("click", function (e) {
      var b = e.target.closest ? e.target.closest("[data-del]") : null;
      if (b) { b.closest(".debt-row").remove(); run(); }
    });
    var when = function (n) { var t = new Date(); return dfmt.format(new Date(t.getFullYear(), t.getMonth() + n, 1)); };
    var chart = function (series) {
      var el = $(".dchart", box); if (!el) return;
      var w = 600, h = 160, max = 0, len = 0;
      series.forEach(function (s) { len = Math.max(len, s[1].length); s[1].forEach(function (v) { max = Math.max(max, v); }); });
      if (!max || !len) { el.innerHTML = ""; return; }
      el.innerHTML = '<svg viewBox="0 0 ' + w + " " + h + '" preserveAspectRatio="none" role="img">' + series.map(function (s) {
        var pts = [[0, h]].concat(s[1].map(function (v, i) { return [(i + 1) / len * w, h - v / max * (h - 6)]; }));
        return '<polyline fill="none" stroke-width="3" vector-effect="non-scaling-stroke" class="' + s[0] + '" points="' + pts.map(function (p) { return p[0].toFixed(1) + "," + p[1].toFixed(1); }).join(" ") + '"/>';
      }).join("") + "</svg>";
    };
    var run = function () {
      var debts = $$(".debt-row", list).map(function (r, i) {
        var g = function (k) { var v = parseFloat(String($('[name="' + k + '"]', r).value).replace(",", ".")); return isNaN(v) ? 0 : v; };
        return { name: $('[name="dname"]', r).value.trim() || D.debt + " " + (i + 1), bal: g("dbal"), apr: g("dapr"), min: g("dmin") };
      });
      $("[data-add]", box).disabled = debts.length >= 10;
      var budget = num(form, "budget"), msg = $(".dmsg", box);
      var s = debtPlan(debts, budget, "snowball"), a = debtPlan(debts, budget, "avalanche"), mi = debtPlan(debts, budget, "min");
      var res = $(".dres", box);
      if (!s.minTotal && !debts.some(function (x) { return x.bal > 0; })) { msg.textContent = D.fill; res.hidden = true; return; }
      if (s.short) { msg.textContent = D.short + m(s.minTotal) + ")."; res.hidden = true; return; }
      msg.textContent = ""; res.hidden = false;
      var best = a.ok && s.ok && a.interest < s.interest - 0.5 ? a : s, bestN = best === a ? D.ava : D.snow;
      put(box, "big", best.ok ? when(best.months) : D.never);
      put(box, "detail", best.ok ? bestN + " · " + D.mo(best.months) : "");
      [["s", s], ["a", a], ["m", mi]].forEach(function (p) {
        put(box, p[0] + "-date", p[1].ok ? when(p[1].months) : D.never);
        put(box, p[0] + "-int", p[1].ok ? m(p[1].interest) : "–");
      });
      var diff = s.interest - a.interest;
      put(box, "save", s.ok && a.ok ? (Math.abs(diff) < 0.5 ? D.same : D.best(diff > 0 ? D.ava : D.snow, m(Math.abs(diff)))) : "");
      put(box, "vsmin", best.ok ? (mi.ok ? D.vsMin(m(mi.interest - best.interest), D.mo(mi.months - best.months)) : "") : "");
      var ol = $(".dorder", box);
      ol.innerHTML = best.order.map(function (x) { return "<li><b>" + esc(x.name) + "</b> · " + when(x.month) + "</li>"; }).join("");
      chart([["ln-m", mi.ok ? mi.series : mi.series.slice(0, 600)], ["ln-s", s.series], ["ln-a", a.series]]);
    };
    form.addEventListener("submit", function (e) { e.preventDefault(); });
    form.addEventListener("input", run); form.addEventListener("change", run);
    run();
  };

  $$("[data-tool]").forEach(function (box) {
    var fn = TOOLS[box.getAttribute("data-tool")];
    if (fn) { try { fn(box); } catch (e) { if (root.console) console.error(e); } }
  });
})(this);
