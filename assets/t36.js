/* Planisheets T36: calculadoras de las páginas por situación, meta y uso (sin librerías, sin red).
   [data-t36="reparto"] reparte un ingreso por categorías (mes y semana)
   [data-t36="meta"]    divide una meta en mes / semana / día
   [data-t36="bola"]    bola de nieve vs avalancha para 3 deudas
   [data-t36="dias"]    días hábiles (lunes a viernes) entre dos fechas */
(function () {
  "use strict";
  var es = (document.documentElement.lang || "es").slice(0, 2) === "es";
  var loc = es ? "es-ES" : "en-US";
  function n(v) { v = parseFloat(String(v || "").replace(",", ".")); return isFinite(v) && v > 0 ? v : 0; }
  function f(v, d) { return v.toLocaleString(loc, { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0, useGrouping: true }); }
  function put(box, k, t) { box.querySelectorAll('[data-o="' + k + '"]').forEach(function (e) { e.textContent = t; }); }
  var WEEKS = 52 / 12;

  function reparto(box) {
    var go = function () {
      var inc = n(box.querySelector('[name="income"]').value), tot = 0;
      box.querySelectorAll("tr[data-row]").forEach(function (tr) {
        var p = n(tr.querySelector("input").value); tot += p;
        tr.querySelector('[data-c="m"]').textContent = f(inc * p / 100);
        tr.querySelector('[data-c="s"]').textContent = f(inc * p / 100 / WEEKS);
      });
      put(box, "pct", f(tot, 1).replace(/[.,]0$/, "") + " %");
      put(box, "left", f(inc * (100 - tot) / 100));
      var w = box.querySelector("[data-warn]");
      if (w) w.hidden = Math.abs(tot - 100) < 0.01;
    };
    box.addEventListener("input", go); go();
  }

  function meta(box) {
    var go = function () {
      var g = n(box.querySelector('[name="goal"]').value), d = n(box.querySelector('[name="done"]').value),
          m = Math.round(n(box.querySelector('[name="months"]').value)), dec = +(box.dataset.dec || 0);
      var left = Math.max(0, g - d);
      put(box, "left", f(left, dec));
      put(box, "month", m ? f(left / m, dec) : "–");
      put(box, "week", m ? f(left / (m * WEEKS), dec ? dec : 0) : "–");
      put(box, "day", m ? f(left / (m * 365 / 12), 1) : "–");
    };
    box.addEventListener("input", go); go();
  }

  // Simula pagos mensuales. orden: "bola" (saldo menor primero) o "avalancha" (tasa mayor primero).
  function simular(deudas, extra, orden) {
    var ds = deudas.filter(function (x) { return x.b > 0; }).map(function (x) { return { b: x.b, r: x.r / 1200, m: x.m }; });
    if (!ds.length) return { meses: 0, interes: 0 };
    var meses = 0, interes = 0, presupuesto = ds.reduce(function (s, x) { return s + x.m; }, 0) + extra;
    while (ds.some(function (x) { return x.b > 0.005; }) && meses < 600) {
      meses++;
      ds.forEach(function (x) { if (x.b > 0) { var i = x.b * x.r; interes += i; x.b += i; } });
      var libre = presupuesto;
      ds.forEach(function (x) { if (x.b > 0) { var p = Math.min(x.m, x.b); x.b -= p; libre -= p; } });
      var vivas = ds.filter(function (x) { return x.b > 0.005; });
      vivas.sort(orden === "bola" ? function (a, c) { return a.b - c.b; } : function (a, c) { return c.r - a.r; });
      vivas.forEach(function (x) { var p = Math.min(libre, x.b); x.b -= p; libre -= p; });
    }
    return { meses: meses >= 600 ? null : meses, interes: interes };
  }
  window.T36simular = simular;

  function withPro(cb){if(window.TukitPro)return cb(window.TukitPro);var s=document.createElement("script");s.src="/assets/pro.js?v=1";s.onload=function(){cb(window.TukitPro)};document.head.appendChild(s)}
  function bola(box) {
    withPro(function (P) { P.bar(box, "deudas", [[es ? "+ Agregar otra deuda" : "+ Add another debt", "deudas"], [es ? "Exportar plan (Excel / PDF)" : "Export plan (Excel / PDF)", "export"]]); });
    var go = function () {
      var ds = [];
      box.querySelectorAll("tr[data-debt]").forEach(function (tr) {
        var i = tr.querySelectorAll("input");
        ds.push({ b: n(i[0].value), r: n(i[1].value), m: n(i[2].value) });
      });
      var extra = n(box.querySelector('[name="extra"]').value);
      ["bola", "avalancha"].forEach(function (o) {
        var r = simular(ds, extra, o);
        put(box, o + "-m", r.meses === null ? (es ? "más de 50 años" : "over 50 years") : f(r.meses) + (es ? " meses" : " months"));
        put(box, o + "-i", f(r.interes));
      });
    };
    box.addEventListener("input", go); go();
  }

  function dias(box) {
    var go = function () {
      var a = box.querySelector('[name="from"]').value, b = box.querySelector('[name="to"]').value;
      if (!a || !b) return;
      var d = new Date(a + "T12:00:00"), e = new Date(b + "T12:00:00"), hab = 0, fin = 0;
      if (e < d) { put(box, "hab", "–"); put(box, "fin", "–"); put(box, "sem", "–"); return; }
      while (d <= e) { var w = d.getDay(); if (w === 0 || w === 6) fin++; else hab++; d.setDate(d.getDate() + 1); }
      put(box, "hab", f(hab)); put(box, "fin", f(fin)); put(box, "sem", f((hab + fin) / 7, 1));
    };
    box.addEventListener("input", go); go();
  }

  var T = { reparto: reparto, meta: meta, bola: bola, dias: dias };
  document.querySelectorAll("[data-t36]").forEach(function (b) { if (T[b.dataset.t36]) T[b.dataset.t36](b); });
})();
