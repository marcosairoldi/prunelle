(() => {
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const R=document.body.dataset.raiz, L=window.LOJA, root=document.documentElement;
const calmo=matchMedia("(prefers-reduced-motion: reduce)");
const brl=v=>v.toLocaleString("pt-BR",{style:"currency",currency:"BRL"});
const zap=t=>open(`https://wa.me/${L.whats}?text=${encodeURIComponent(t)}`,"_blank","noopener");

/* tema */
const dark=matchMedia("(prefers-color-scheme: dark)");
function sync(){const c=root.dataset.theme||"system",d=c==="dark"||(c==="system"&&dark.matches);
  $('meta[name="theme-color"]').content=d?"#151310":"#f4f1ed";
  $$("[data-set-theme]").forEach(b=>b.setAttribute("aria-pressed",b.dataset.setTheme===c))}
function pinta(c){if(c==="light"||c==="dark")root.dataset.theme=c;else delete root.dataset.theme;sync()}
$$("[data-set-theme]").forEach(b=>b.onclick=e=>{const c=b.dataset.setTheme;
  try{c==="system"?localStorage.removeItem("theme"):localStorage.setItem("theme",c)}catch{}
  e.detail>0&&!calmo.matches&&document.startViewTransition?document.startViewTransition(()=>pinta(c)):pinta(c)});
dark.addEventListener("change",sync);sync();

/* gavetas: <dialog> ja prende o foco, fecha com Esc e devolve o foco */
$$("[data-abre]").forEach(b=>b.onclick=()=>$("#"+b.dataset.abre).showModal());
$$("dialog").forEach(d=>d.addEventListener("click",e=>{if(e.target===d||e.target.closest("[data-fecha]"))d.close()}));

/* sacola */
let S=[];
function ler(){try{const v=JSON.parse(localStorage.getItem("sacola")||"[]");S=Array.isArray(v)?v.filter(i=>i&&Object.hasOwn(L.p,i.s)&&i.q>0).map(i=>({s:i.s,q:Math.min(99,Math.floor(i.q)),a:String(i.a||"").replace(/\D/g,"").slice(0,3)})):[]}catch{S=[]}}
function salvar(){try{localStorage.setItem("sacola",JSON.stringify(S))}catch{}desenha()}
const nomeItem=i=>L.p[i.s].n+(i.a?`, aro ${i.a}`:"");
const linha=i=>`${i.q}x ${nomeItem(i)}: ${L.p[i.s].p?brl(L.p[i.s].p*i.q):"valor a confirmar"}`;
function desenha(){
  const n=S.reduce((t,i)=>t+i.q,0), c=$(".conta"); c.hidden=!n; c.textContent=n;
  $('[data-abre="sacola"]').setAttribute("aria-label",n?`Abrir sacola, ${n} ${n===1?"item":"itens"}`:"Abrir sacola");
  const C=$("#sac-corpo");
  if(!n){C.innerHTML=`<div class="sac-vazia"><p>Sua sacola está vazia.</p><a class="btn" href="${R}colecao.html">Ver a coleção</a></div>`;return}
  const tot=S.reduce((t,i)=>t+(L.p[i.s].p||0)*i.q,0), sem=S.some(i=>!L.p[i.s].p), falta=L.frete-tot;
  C.innerHTML=`<ul class="itens">${S.map((i,k)=>`<li><a href="${R}produto/${i.s}.html" tabindex="-1" aria-hidden="true"><img src="${R}img/${i.s}-1.webp" alt="" width="84" height="105"></a><div><h3><a href="${R}produto/${i.s}.html">${nomeItem(i)}</a></h3><p class="preco${L.p[i.s].p?"":" semp"}">${L.p[i.s].p?brl(L.p[i.s].p*i.q):"Valor a confirmar"}</p><div class="lin"><div class="qtd"><button type="button" data-k="${k}" data-d="-1" aria-label="Diminuir ${nomeItem(i)}">−</button><span>${i.q}</span><button type="button" data-k="${k}" data-d="1" aria-label="Aumentar ${nomeItem(i)}">+</button></div><button type="button" class="tira" data-k="${k}" data-d="x">Remover</button></div></div></li>`).join("")}</ul>
  <div class="total"><p class="fr">${falta<0?"Seu pedido tem frete grátis.":falta===0?"Falta pouco: o frete é grátis acima de "+brl(L.frete)+".":`Faltam ${brl(falta)} para passar do valor de frete grátis.`}</p><i><b style="transform:scaleX(${Math.min(1,tot/L.frete)})"></b></i>
  <div style="margin-top:14px"><span>Subtotal${sem?" das peças com preço":""}</span><span class="preco">${brl(tot)}</span></div>${tot?`<div class="parc"><span>No Pix, com 5% de desconto</span><span>${brl(tot*.95)}</span></div>`:""}
  <button class="btn" type="button" data-fim>Finalizar pelo WhatsApp</button><p class="nota">Primeira compra? Os 10% entram direto no pedido. Valor, frete e disponibilidade são confirmados na conversa.</p></div>`}
$("#sac-corpo").addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;
  if("fim" in b.dataset){const tot=S.reduce((t,i)=>t+(L.p[i.s].p||0)*i.q,0);
    return zap(`Oi, Bianca! Montei esta sacola no site:\n\n${S.map(linha).join("\n")}\n\nSubtotal: ${brl(tot)}${S.some(i=>!L.p[i.s].p)?" + peças a confirmar":""}\n\nPode confirmar disponibilidade e frete?`)}
  const k=+b.dataset.k,d=b.dataset.d; if(d==="x")S.splice(k,1);else{S[k].q=Math.min(99,S[k].q+ +d);if(S[k].q<1)S.splice(k,1)}
  salvar();($(`#sac-corpo [data-k="${k}"][data-d="${d}"]`)||$("#sacola [data-fecha]")).focus()});
addEventListener("storage",e=>{if(e.key==="theme")pinta(e.newValue);if(e.key==="sacola"){ler();desenha()}});
addEventListener("pageshow",e=>{if(e.persisted){ler();desenha()}});
ler();desenha();

/* compra */
const F=$(".compra");
if(F){const q=F.elements.q,lim=()=>q.value=Math.max(1,Math.min(99,parseInt(q.value)||1));q.onchange=lim;
  const item=()=>({s:F.dataset.slug,q:+lim(),a:(F.elements.aro?.value||"").replace(/\D/g,"").slice(0,3)});
  $$("[data-q]",F).forEach(b=>b.onclick=()=>{q.value=+lim()+ +b.dataset.q;lim()});
  F.onsubmit=e=>{e.preventDefault();const i=item(),j=S.find(x=>x.s===i.s&&x.a===i.a);j?j.q=Math.min(99,j.q+i.q):S.push(i);salvar();$("#sacola").showModal()};
  $("[data-agora]",F).onclick=()=>zap(`Oi, Bianca! Quero comprar:\n\n${linha(item())}\n\nPode confirmar disponibilidade e frete?`)}

/* formularios que abrem o WhatsApp */
$$("form[data-zap]").forEach(f=>f.onsubmit=e=>{e.preventDefault();const d=new FormData(f);zap(f.dataset.zap.replace(/\{(\w+)\}/g,(_,k)=>String(d.get(k)||"").trim()))});

/* filtros */
const G=$("#lista");
if(G){const f=$(".filtros"),cs=$$(".card",G),o=$("#ordem"),dt=$("details",f);
  if(innerWidth<=1000)dt.open=false;
  const ap=()=>{const m={};new FormData(f).forEach((v,k)=>(m[k]??=[]).push(v));let n=0;
    cs.forEach(c=>{const ok=Object.entries(m).every(([k,v])=>v.includes(c.dataset[k]));c.hidden=!ok;n+=ok});
    $("#qtd").textContent=n===1?"1 peça":`${n} peças`;$(".vazio").hidden=n>0;$(".limpa").hidden=!Object.keys(m).length};
  o.onchange=()=>{const v=o.value,p=c=>+c.dataset.preco;
    G.append(...(v?[...cs].sort((a,b)=>v==="c"?p(a)-p(b):(p(b)===99999?-1:p(b))-(p(a)===99999?-1:p(a))):cs))};
  f.onchange=ap;f.onsubmit=e=>e.preventDefault();
  $$(".limpa,.limpa2").forEach(b=>b.onclick=()=>{$$("input",f).forEach(i=>i.checked=false);ap();o.focus()});ap();o.onchange()}

/* rolagem */
const topo=$(".topo.sobre-foto"),T=$(".trilho"),rv=$(".revela");let pal=[],dist=0;
if(rv&&!calmo.matches){const t=rv.textContent;rv.innerHTML=`<span aria-hidden="true">${t.split(" ").map(w=>`<span>${w}</span>`).join(" ")}</span>`;
  const s=document.createElement("span");s.textContent=t;s.style.cssText="position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)";rv.append(s);pal=$$("[aria-hidden] span",rv)}
function mede(){if(!T)return;const p=$(".pista",T);T.classList.remove("preso");T.style.height="";p.style.transform="";dist=0;
  if(innerWidth>=1000&&innerHeight>=600&&!calmo.matches){T.classList.add("preso");dist=Math.max(0,p.scrollWidth-innerWidth);if(dist)T.style.height=`calc(100vh + ${dist}px + ${getComputedStyle(T).paddingTop})`;else T.classList.remove("preso")}rola()}
function barra(x){$(".barra i",T).style.transform=`scaleX(${1/3+x*2/3})`}
function rola(){topo?.classList.toggle("cheio",scrollY>innerHeight*.75);
  if(T&&dist){const y=-T.getBoundingClientRect().top-parseFloat(getComputedStyle(T).paddingTop),x=Math.max(0,Math.min(1,y/dist));$(".pista",T).style.transform=`translate3d(${-x*dist}px,0,0)`;barra(x)}
  if(pal.length){const r=rv.getBoundingClientRect(),x=(innerHeight*.88-r.top)/(innerHeight*.45+r.height*.5);pal.forEach((w,i)=>w.style.opacity=Math.max(.2,Math.min(1,(x*(pal.length+5)-i)/5)))}}
if(T){const p=$(".pista",T);p.addEventListener("scroll",()=>{if(!dist)barra(p.scrollLeft/Math.max(1,p.scrollWidth-p.clientWidth))},{passive:true});
  /* teclado: traz a peca focada para a tela quando o trilho esta preso */
  p.addEventListener("focusin",e=>{const li=e.target.closest(".peca");if(!dist||!li||!e.target.matches(":focus-visible"))return;$(".trilho-fixo",T).scrollLeft=0;
    scrollTo(0,T.getBoundingClientRect().top+scrollY+parseFloat(getComputedStyle(T).paddingTop)+Math.min(dist,li.offsetLeft-parseFloat(getComputedStyle(p).paddingLeft)))})}
let fila;const ag=()=>{fila??=requestAnimationFrame(()=>{fila=null;rola()})};
addEventListener("scroll",ag,{passive:true});addEventListener("resize",mede);addEventListener("load",mede);document.fonts?.ready.then(mede);mede();
})();
