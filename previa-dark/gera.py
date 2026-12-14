import sys;sys.path.insert(0,'.')
from _head import HEAD,TXT
# ---------- 1 VARREDURA
css1='''.hero{display:grid;grid-template-columns:1.05fr .95fr;gap:5vw;padding:64px 6vw 80px;align-items:start;background:radial-gradient(900px 500px at 85% 10%,rgba(27,100,255,.14),transparent 60%)}
.mat{position:relative;background:var(--card);border:1px solid var(--borda);border-radius:6px;overflow:hidden}
.mat .cab{display:flex;justify-content:space-between;gap:10px;padding:14px 18px;border-bottom:1px solid var(--borda);font:600 11px Archivo;letter-spacing:.16em;color:var(--mute)}
.mat .cab b{color:var(--txt);font-weight:600}
.atos{list-style:none;padding:8px 0}
.atos li{display:grid;grid-template-columns:64px 1fr;gap:12px;align-items:center;padding:13px 18px;border-bottom:1px dashed var(--borda);transition:background .5s}
.atos li .c{font:600 12px "JetBrains Mono";color:var(--cia)}
.atos li .d{font-size:14px}
.atos li .e{font:600 10px Archivo;letter-spacing:.14em;text-transform:uppercase;color:var(--mute);opacity:0;transform:translateX(8px);transition:.5s;text-align:right}
.atos li.on{background:rgba(76,224,229,.06)}.atos li.on .e{opacity:1;transform:none;color:var(--txt)}
.e:before{margin-right:6px;color:var(--cia)}
.e.s1:before{content:"○"}.e.s2:before{content:"●"}.e.s3:before{content:"◇"}.e.s4:before{content:"◆"}
.scan{position:absolute;left:0;right:0;height:70px;top:46px;pointer-events:none;background:linear-gradient(180deg,transparent,rgba(27,100,255,.18) 60%,rgba(76,224,229,.55) 98%,transparent);border-bottom:2px solid var(--cia);box-shadow:0 8px 24px rgba(76,224,229,.35);animation:var 6.4s cubic-bezier(.45,0,.2,1) infinite}
@keyframes var{0%{transform:translateY(-70px);opacity:0}8%{opacity:1}85%{opacity:1}100%{transform:translateY(270px);opacity:0}}
.rod{display:flex;justify-content:space-between;padding:14px 18px;font:600 11px Archivo;letter-spacing:.14em;text-transform:uppercase;color:var(--mute)}
.rod b{color:var(--cia);font-weight:600}
.est{list-style:none;margin-top:14px;border:1px solid var(--borda);border-radius:6px;background:var(--bg2)}.est li{display:flex;gap:12px;align-items:baseline;padding:11px 18px;border-bottom:1px solid var(--borda);font-size:14px;opacity:.35;transition:opacity .6s}.est li:last-child{border:0}.est li.on{opacity:1}.est i{font-style:normal;color:var(--cia);width:14px}.est span{margin-left:auto;font:600 10px Archivo;letter-spacing:.14em;text-transform:uppercase;color:var(--mute);text-align:right}.est li.on span{color:var(--txt)}
@media (max-width:900px){.hero{grid-template-columns:1fr;padding:40px 18px 56px}.atos li{grid-template-columns:52px 1fr}}'''
mat1='''<div><div class="mat"><div class="cab"><b>MATRÍCULA 18.742 · CASA DAS PAINEIRAS</b><span>FICTÍCIO · USO EM TREINO</span></div>
<div class="scan" aria-hidden="true"></div>
<ul class="atos">
<li><span class="c">AV-3</span><span class="d">Construção averbada: 72,50 m²</span></li>
<li><span class="c">AV-4</span><span class="d">Penhora em execução, sem baixa</span></li>
<li><span class="c">p. 3</span><span class="d">Trecho ilegível na cópia</span></li>
<li><span class="c">DOC-06</span><span class="d">Termo de quitação juntado</span></li>
</ul><div class="rod"><span>lendo ato por ato</span><b>4 pendências · 4 estados</b></div></div>
<ul class="est"><li><i>○</i>Penhora AV-4<span>avaliação especializada</span></li><li><i>●</i>Três áreas diferentes<span>providência a confirmar</span></li><li><i>◇</i>Página 3 ilegível<span>informação pendente</span></li><li><i>◆</i>Protocolo no RI<span>providência documentada</span></li></ul></div>'''
js1='''<script>(()=>{const li=[...document.querySelectorAll('.atos li')],es=[...document.querySelectorAll('.est li')];if(matchMedia('(prefers-reduced-motion:reduce)').matches){li.concat(es).forEach(l=>l.classList.add('on'));return}
const run=()=>{li.concat(es).forEach(l=>l.classList.remove('on'));li.forEach((l,i)=>setTimeout(()=>{l.classList.add('on');es[i].classList.add('on')},900+i*1150))};run();setInterval(run,6400)})()</script>'''
open('1/index.html','w').write(HEAD.format(n=1,nome='VARREDURA',css=css1)+f'<main class="hero"><div>{TXT}</div>{mat1}</main>{js1}</body></html>')

# ---------- 2 FICHA QUE VIRA
css2='''.hero{padding:72px 6vw 88px;display:grid;grid-template-columns:1.1fr .9fr;gap:5vw;align-items:center;background:linear-gradient(180deg,var(--bg),var(--bg2))}
.palco{perspective:1400px}
.ficha{position:relative;width:100%;max-width:440px;aspect-ratio:4/5;margin-left:auto;transform-style:preserve-3d;transition:transform 1.1s cubic-bezier(.2,.7,.2,1);cursor:pointer}
.ficha.v{transform:rotateY(180deg)}
.face{position:absolute;inset:0;backface-visibility:hidden;border-radius:8px;padding:30px;display:flex;flex-direction:column}
.frente{background:var(--card);border:1px solid var(--borda);box-shadow:0 30px 80px -30px rgba(27,100,255,.35)}
.verso{background:var(--papel);color:var(--tinta);transform:rotateY(180deg);border:1px solid #DDD6C6}
.k{font:600 11px Archivo;letter-spacing:.2em;text-transform:uppercase;color:var(--mute)}.verso .k{color:#6A6558}
.ato{font:400 34px/1.15 Marcellus,serif;margin:auto 0 12px}
.ato small{display:block;font:600 13px "JetBrains Mono";color:var(--cia);margin-bottom:10px}.verso .ato small{color:#B4502E}
.campo{border-top:1px solid var(--borda);padding:12px 0;font-size:15px}.verso .campo{border-color:#DDD6C6}
.campo span{display:block;font:600 10px Archivo;letter-spacing:.18em;text-transform:uppercase;color:var(--mute);margin-bottom:3px}.verso .campo span{color:#6A6558}
.toque{margin-top:16px;display:flex;align-items:center;gap:10px;font:600 11px Archivo;letter-spacing:.2em;text-transform:uppercase;color:var(--cia)}
.verso .toque{color:#B4502E}
.toque:before{content:"";width:22px;height:22px;border:1px solid currentColor;border-radius:50%;animation:pulso 2s infinite}
@keyframes pulso{50%{transform:scale(1.25);opacity:.4}}
.regra{margin:18px 0 0 auto;max-width:440px;font-size:13px;color:var(--mute)}
@media (max-width:900px){.hero{grid-template-columns:1fr;padding:40px 18px 56px}.ficha{margin:0 auto;aspect-ratio:auto;min-height:460px}.regra{margin:16px auto 0}}'''
f2='''<div class="palco"><div class="ficha" id="f" role="button" tabindex="0" aria-label="Toque para virar a ficha">
<div class="face frente"><div class="k">ANATOMIA DE UM ATO · EXEMPLO ILUSTRATIVO · FICTÍCIO</div>
<div class="ato"><small>ATO</small>R-5 · alienação fiduciária</div>
<div class="campo"><span>Lido sozinho</span>Parece um ônus em aberto</div>
<div class="campo"><span>Ligado a</span>Av-6 · cancelamento da alienação</div>
<div class="toque">Toque para virar</div></div>
<div class="face verso"><div class="k">ANATOMIA DE UM ATO · EXEMPLO ILUSTRATIVO · FICTÍCIO</div>
<div class="ato"><small>LIDO COM A AV-6</small>Ônus cancelado · providência documentada</div>
<div class="campo"><span>A regra</span>Um ato posterior pode mudar o sentido de um anterior.</div>
<div class="toque">Toque para voltar</div></div></div>
<p class="regra">Este exemplo não é da matrícula 18.742. Ele só mostra a regra: nenhum ato se lê sozinho.</p></div>'''
js2='''<script>const f=document.getElementById('f');const t=()=>f.classList.toggle('v');f.onclick=t;f.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();t()}};</script>'''
open('2/index.html','w').write(HEAD.format(n=2,nome='FICHA QUE VIRA',css=css2)+f'<main class="hero"><div>{TXT}</div>{f2}</main>{js2}</body></html>')

# ---------- 3 LUPA
css3=""".hero{position:relative;padding:64px 6vw 80px;display:grid;grid-template-columns:1fr 1fr;gap:4vw;align-items:start}
.mesa{position:relative;cursor:none;border:1px solid var(--borda);border-radius:6px;background:var(--bg2);overflow:hidden}
.mesa .cab{display:flex;justify-content:space-between;padding:14px 20px;border-bottom:1px solid var(--borda);font:600 11px Archivo;letter-spacing:.16em;color:var(--mute)}
.doc{padding:22px 24px;font:400 14px/2 "JetBrains Mono";color:#3A4256;user-select:none}
.doc p{margin-bottom:10px}.doc b{color:#55607A;font-weight:600}.doc mark{background:none;color:inherit}
.lente{position:absolute;inset:0;pointer-events:none;clip-path:circle(110px at var(--x,50%) var(--y,62%));background:#0E1118}
.lente .doc{color:var(--txt)}.lente .doc b{color:var(--cia)}.lente .doc mark{color:var(--cta);font-weight:600}
.aro{position:absolute;width:224px;height:224px;margin:-112px 0 0 -112px;left:var(--x,50%);top:var(--y,62%);border:2px solid var(--cia);border-radius:50%;box-shadow:0 0 50px rgba(76,224,229,.25);pointer-events:none}
.aro:after{content:"";position:absolute;right:-40px;bottom:-40px;width:58px;height:9px;background:var(--cia);transform:rotate(45deg);border-radius:4px}
.dica{margin-top:14px;font:600 11px Archivo;letter-spacing:.2em;text-transform:uppercase;color:var(--cia)}
@media (max-width:900px){.hero{grid-template-columns:1fr;padding:40px 18px 56px}.doc{font-size:12px;padding:16px}.aro{width:160px;height:160px;margin:-80px 0 0 -80px}.lente{clip-path:circle(78px at var(--x,50%) var(--y,62%))}}"""
docs="""<p><b>ABERT.</b> 12/03/2009. Lote 07, quadra C, Jardim das Acácias, 360,00 m². Proprietária: Acácias Empreendimentos Imobiliários Ltda. Registro anterior: matrícula 9.310.</p>
<p><b>R-1</b> 14/05/2015. Compra e venda a João Carlos Souza, solteiro, motorista. Valor R$ 210.000,00.</p>
<p><b>R-2</b> 14/05/2015. <mark>Alienação fiduciária</mark> ao Banco Horizonte S.A., em garantia de R$ 168.000,00.</p>
<p><b>AV-3</b> 22/08/2017. Averbação de construção residencial com 72,50 m².</p>
<p><b>AV-4</b> 03/11/2021. <mark>Penhora</mark> em execução fiscal municipal, valor da causa R$ 6.412,30.</p>
<p><b>AV-5</b> 10/02/2022. O imóvel recebe o nº 77 da Rua das Paineiras.</p>"""
mesa=f"""<div><div class="mesa"><div class="cab"><span>REGISTRO DE IMÓVEIS DE SERRA CLARA · CERTIDÃO DE INTEIRO TEOR · EMITIDA EM 20/08/2026</span><span>FICTÍCIO · USO EM TREINO</span></div><div style="position:relative"><div class="doc">{docs}</div><div class="lente" aria-hidden="true"><div class="doc">{docs}</div></div><div class="aro" aria-hidden="true"></div></div></div><p class="dica">Passe o mouse ou o dedo sobre a matrícula 18.742</p></div>"""
js3="""<script>(()=>{const m=document.querySelector('.mesa > div:last-child');const set=(x,y)=>{m.style.setProperty('--x',x+'px');m.style.setProperty('--y',y+'px')};
const mv=e=>{const r=m.getBoundingClientRect(),p=e.touches?e.touches[0]:e;set(p.clientX-r.left,p.clientY-r.top)};m.addEventListener('pointermove',mv);m.addEventListener('touchmove',mv,{passive:true});
if(!matchMedia('(prefers-reduced-motion:reduce)').matches){let t=0,mexeu=false;m.addEventListener('pointerenter',()=>mexeu=true);setInterval(()=>{if(mexeu)return;t+=.015;const r=m.getBoundingClientRect();set(r.width*(.5+.32*Math.sin(t)),r.height*(.55+.3*Math.sin(t*.7)))},40)}})()</script>"""
open('3/index.html','w').write(HEAD.format(n=3,nome='LUPA',css=css3)+f'<main class="hero"><div>{TXT}</div>{mesa}</main>{js3}</body></html>')
print('ok')
