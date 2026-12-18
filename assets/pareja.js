/* T62: calculadora de gastos en pareja (ES/EN). Todo en el navegador. */
(function(){
function withPro(cb){if(window.TukitPro)return cb(window.TukitPro);var s=document.createElement("script");s.src="/assets/pro.js?v=1";s.onload=function(){cb(window.TukitPro)};document.head.appendChild(s)}
document.querySelectorAll("[data-pareja]").forEach(function(root){
  var es=root.dataset.lang==="es", f=root.querySelector("form"), box=root.querySelector("[data-gastos]");
  var nf=new Intl.NumberFormat(es?"es-AR":"en-US",{maximumFractionDigits:0});
  var m=function(v){return "$"+nf.format(Math.round(v))}, pc=function(v){return Math.round(v*100)+"%"};
  var o=function(k){return root.querySelector('[data-o="'+k+'"]')}, num=function(n){var v=parseFloat(String(n).replace(",","."));return isFinite(v)&&v>0?v:0};
  var KEY="pj-"+root.dataset.lang;
  function fila(n,v){var d=document.createElement("div");d.className="pj-g";
    d.innerHTML='<input name="gn"><input name="gv" type="number" inputmode="decimal" min="0" step="any"><button type="button" class="pj-x" aria-label="x">×</button>';
    d.children[0].value=n||"";d.children[1].value=v||"";box.appendChild(d);return d}
  try{var s=JSON.parse(localStorage.getItem(KEY)||"null");if(s){["na","nb","ia","ib","pp"].forEach(function(k){if(s[k]!=null)f.elements[k].value=s[k]});
    f.querySelectorAll('[name=modo]').forEach(function(r){r.checked=r.value===s.modo});box.innerHTML="";s.g.forEach(function(g){fila(g[0],g[1])})}}catch(e){}
  function calc(){
    var na=f.elements.na.value.trim()||(es?"Persona 1":"Partner 1"), nb=f.elements.nb.value.trim()||(es?"Persona 2":"Partner 2");
    var ia=num(f.elements.ia.value), ib=num(f.elements.ib.value), modo=(f.querySelector("[name=modo]:checked")||{}).value||"prop";
    var pp=+f.elements.pp.value/100, g=[], tot=0;
    box.querySelectorAll(".pj-g").forEach(function(d){var v=num(d.children[1].value);g.push([d.children[0].value,d.children[1].value]);tot+=v});
    var pa=modo==="mitad"?.5:modo==="pers"?pp:(ia+ib>0?ia/(ia+ib):.5), A=tot*pa, B=tot-A;
    root.querySelector("[data-pers]").hidden=modo!=="pers"; o("na1").textContent=na; o("pv").textContent=Math.round(pp*100)+"% / "+Math.round((1-pp)*100)+"%";
    o("tot").textContent=m(tot); o("ba").style.width=pc(pa); o("bb").style.width=pc(1-pa);
    o("la").textContent=na+(es?" pone":" pays")+" ("+pc(pa)+")"; o("pa").textContent=m(A);
    o("lb").textContent=nb+(es?" pone":" pays")+" ("+pc(1-pa)+")"; o("pb").textContent=m(B);
    o("ea").textContent=(es?"% del ingreso de ":"% of income, ")+na; o("xa").textContent=ia?pc(A/ia):"—";
    o("eb").textContent=(es?"% del ingreso de ":"% of income, ")+nb; o("xb").textContent=ib?pc(B/ib):"—";
    o("ra").textContent=(es?"Le queda a ":"Left for ")+na; o("ya").textContent=m(ia-A);
    o("rb").textContent=(es?"Le queda a ":"Left for ")+nb; o("yb").textContent=m(ib-B);
    var gap=ia&&ib?Math.abs(A/ia-B/ib):0, nota="";
    if(ia+ib>0&&tot>ia+ib)nota=es?"⚠ Los gastos comunes superan el ingreso conjunto.":"⚠ Shared expenses are higher than your combined income.";
    else if(modo!=="prop"&&gap>.1)nota=es?"Con este modo uno usa una parte bastante mayor de su sueldo. Prueba \"proporcional al ingreso\".":"With this split one partner uses a much bigger share of their pay. Try \"proportional to income\".";
    o("nota").textContent=nota;
    var ml={prop:es?"proporcional al ingreso":"proportional to income",mitad:"50/50",pers:es?"personalizado":"custom"}[modo];
    var lines=g.filter(function(x){return num(x[1])}).map(function(x){return "• "+(x[0]||"—")+": "+m(num(x[1]))});
    var t=(es?"Nuestros gastos comunes (":"Our shared expenses (")+ml+")\n"+lines.join("\n")+"\n"+(es?"Total: ":"Total: ")+m(tot)+"\n"+
      na+": "+m(A)+" ("+pc(pa)+")\n"+nb+": "+m(B)+" ("+pc(1-pa)+")\n"+(es?"Calculado en tukit.com.ar":"Calculated at tukit.com.ar")+location.pathname;
    o("txt").value=t; root.querySelector("[data-wa]").href="https://wa.me/?text="+encodeURIComponent(t);
    try{localStorage.setItem(KEY,JSON.stringify({na:f.elements.na.value,nb:f.elements.nb.value,ia:f.elements.ia.value,ib:f.elements.ib.value,pp:f.elements.pp.value,modo:modo,g:g}))}catch(e){}
  }
  f.addEventListener("input",calc); f.addEventListener("change",calc);
  box.addEventListener("click",function(e){if(e.target.classList.contains("pj-x")){e.target.parentNode.remove();calc()}});
  root.querySelector("[data-add]").addEventListener("click",function(){fila("","").children[0].focus();calc()});
  root.querySelector("[data-copy]").addEventListener("click",function(e){var b=e.target,ta=o("txt");
    (navigator.clipboard?navigator.clipboard.writeText(ta.value):Promise.reject()).catch(function(){ta.select();document.execCommand("copy")}).then(function(){b.textContent=es?"¡Copiado!":"Copied!"})});
  withPro(function(P){P.bar(root,"pareja",[[es?"Exportar acuerdo (PDF / Excel)":"Export agreement (PDF / Excel)","export"]])});
  calc();
});
})();
