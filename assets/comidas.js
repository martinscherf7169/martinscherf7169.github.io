/* T64: lista de compras desde el menú (ES/EN). Datos en <script type=application/json id=cm-data>. */
(function () {
  function withPro(cb){if(window.TukitPro)return cb(window.TukitPro);var s=document.createElement("script");s.src="/assets/pro.js?v=1";s.onload=function(){cb(window.TukitPro)};document.head.appendChild(s)}
  var box = document.querySelector('[data-comidas]'); if (!box) return;
  var D = JSON.parse(document.getElementById('cm-data').textContent), es = box.dataset.lang === 'es', li = es ? 0 : 1;
  var f = box.querySelector('form'), out = box.querySelector('[data-o=lista]'), tot = box.querySelector('[data-o=tot]'), txt = box.querySelector('[data-o=txt]');
  var nf = new Intl.NumberFormat(es ? 'es-AR' : 'en-US', { maximumFractionDigits: 1 });
  var mon = new Intl.NumberFormat(es ? 'es-AR' : 'en-US', { style: 'currency', currency: es ? 'ARS' : 'USD', maximumFractionDigits: es ? 0 : 2 });
  function cant(v, u) {
    if ((u === 'g' || u === 'ml') && v >= 1000) return nf.format(v / 1000) + (u === 'g' ? ' kg' : ' L');
    if (u === 'g' || u === 'ml') return Math.round(v) + ' ' + u;
    return Math.ceil(v - 1e-9) + ' ' + u;
  }
  function calc() {
    var p = Math.max(1, +f.personas.value || 1), need = {}, costo = 0, n = 0;
    f.querySelectorAll('[data-i]').forEach(function (el) {
      var veces = Math.max(0, +el.value || 0); if (!veces) return; n += veces;
      D.comidas[+el.dataset.i][3].forEach(function (x) { need[x[0]] = (need[x[0]] || 0) + x[1] * veces * p; });
    });
    var porCat = D.cats[es ? 'es' : 'en'].map(function () { return []; });
    Object.keys(need).forEach(function (k) {
      var g = D.ing[k], u = g[3 + li], pr = g[5 + li];
      costo += need[k] * pr / ((g[3] === 'g' || g[3] === 'ml') ? 1000 : 1);
      porCat[g[2]].push([g[li], cant(need[k], u)]);
    });
    var h = '', t = (es ? 'Lista de compras (' : 'Grocery list (') + p + (es ? ' personas)' : ' people)') + '\n';
    porCat.forEach(function (items, c) {
      if (!items.length) return; items.sort(function (a, b) { return a[0].localeCompare(b[0]); });
      var cat = D.cats[es ? 'es' : 'en'][c];
      h += '<h3 class="cm-cat">' + cat + '</h3><ul class="cm-ul">' + items.map(function (x) { return '<li><label><input type="checkbox"> <span>' + x[0] + '</span> <b>' + x[1] + '</b></label></li>'; }).join('') + '</ul>';
      t += '\n' + cat.toUpperCase() + '\n' + items.map(function (x) { return '☐ ' + x[0] + ' — ' + x[1]; }).join('\n') + '\n';
    });
    out.innerHTML = h || '<p class="sub">' + (es ? 'Elige al menos una comida.' : 'Pick at least one meal.') + '</p>';
    tot.textContent = n ? mon.format(costo) : '—';
    txt.value = t; box.querySelector('[data-wa]').href = 'https://wa.me/?text=' + encodeURIComponent(t);
  }
  f.addEventListener('input', calc);
  box.querySelector('[data-copy]').addEventListener('click', function (e) { txt.select(); (navigator.clipboard ? navigator.clipboard.writeText(txt.value) : Promise.resolve(document.execCommand('copy'))); e.target.textContent = es ? '¡Copiada!' : 'Copied!'; });
  box.querySelector('[data-clear]').addEventListener('click', function () { f.querySelectorAll('[data-i]').forEach(function (el) { el.value = 0; }); calc(); });
  withPro(function (P) { P.bar(box, 'comidas', [[es ? 'Guardar este menú' : 'Save this menu', 'guardar'], [es ? 'Exportar (Excel / PDF)' : 'Export (Excel / PDF)', 'export']]); });
  calc();
})();
