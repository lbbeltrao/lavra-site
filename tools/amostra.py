"""Gera amostra-lavra/index.html a partir da home oficial (index.html).

Só a amostra muda (páginas oficiais intocadas):
 - zero itálico; títulos Marcellus reta, corpo Archivo reta;
 - cores A (Terracota só em 3 pontos) e C (verde único), dia e noite, sem ouro;
 - 2 animações do título "Aprenda a encontrá-la." (letra por letra / sublinhado);
 - Bloco 03 com a Animação 2 "Documento sendo lavrado";
 - Seção 06 com subtítulos proporcionais e garantia ancorada.
Rodar depois de `python3 tools/verde.py`:  python3 tools/amostra.py
"""
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent

CSS = r"""
/* ===== zero itálico: Marcellus reta nos títulos, Archivo reta no corpo ===== */
em,i,cite,dfn,var,address{font-style:normal}
body,h1,h2,h3,.lpl button .l{font-synthesis:none}
h1 em,h2 em{font-style:normal;color:var(--ac)}

/* ===== cores · A Terracota (só 3 pontos) e C Minimalista (verde único) ===== */
:root[data-cor=a]{--x-tx:#A34A32;--x-fl:#A34A32}
:root[data-cor=a][data-tema=noite]{--x-tx:#E08A6B;--x-fl:#E08A6B}
:root[data-cor=c]{--x-tx:var(--ac);--x-fl:var(--ac)}
/* (a) números 01 a 06, sem filete embaixo */
.kick b{color:var(--x-tx,var(--ac))}
/* (b) filetes 28×2 de #leitura e #metodo */
#leitura .lei::before,#metodo .lpv::before{background:var(--x-fl,var(--ac))}
/* (c) só a borda de cima do cartão R$ 297; tracinhos da lista seguem verdes */
:root[data-cor=a] .of{border-top:2px solid var(--x-fl)}

/* ===== Bloco 01 · título "Aprenda a encontrá-la." ===== */
.sr{position:absolute;width:1px;height:1px;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}
h1 em .pw{display:inline-block;white-space:nowrap}
h1 em .lt{display:inline-block;white-space:pre}
/* Opção 1 · letra por letra (40 ms por letra, sobe e aparece) */
h1.t1 em .lt{animation:amx-lt .55s var(--ease) both;animation-delay:calc(var(--k) * 40ms + 150ms)}
@keyframes amx-lt{from{opacity:0;transform:translateY(.32em)}to{opacity:1;transform:none}}
/* Opção 2 · sublinhado fino de 1,5 px desenhado da esquerda para a direita em 700 ms */
h1 em{background-image:linear-gradient(var(--x-tx,var(--ac)),var(--x-tx,var(--ac)));background-repeat:no-repeat;background-position:0 100%;background-size:0 1.5px;padding-bottom:.06em;-webkit-box-decoration-break:slice;box-decoration-break:slice}
:root[data-tit="2"] h1 em{background-size:100% 1.5px}
h1.t2 em{animation:amx-sub .7s var(--ease) .35s both}
@keyframes amx-sub{from{background-size:0 1.5px}to{background-size:100% 1.5px}}

/* ===== Bloco 03 · Animação 2 "Documento sendo lavrado" ===== */
.lpl button .l{display:inline-block;transform-origin:left bottom;transition:transform .5s var(--ease),text-shadow .5s var(--ease)}
.lpl button[aria-selected=true] .l{transform:scale(1.14);text-shadow:0 0 22px rgba(26,67,49,.28)}
:root[data-tema=noite] .lpl button[aria-selected=true] .l{text-shadow:0 0 22px rgba(143,211,182,.45)}
.lpl button[aria-selected=true]{box-shadow:inset 0 2px 0 var(--ac)}
.lpl button[aria-selected=true] .l{animation:amx-letra .8s var(--ease)}
@keyframes amx-letra{from{letter-spacing:.3em;opacity:.35}to{letter-spacing:.06em;opacity:1}}
#lpv::after{content:"";position:absolute;left:0;right:0;top:-1px;height:1px;background:var(--x-fl,var(--ac));transform:scaleX(0);transform-origin:left;opacity:.55}
#lpv.ok::after{animation:amx-borda 1.1s var(--ease) both}
@keyframes amx-borda{from{transform:scaleX(0)}to{transform:scaleX(1)}}
#lpv.ok::before{animation:amx-fio .9s var(--ease) .1s both}
@keyframes amx-fio{from{width:0}to{width:28px}}
#lpv.ok>*{animation:amx-escreve 1s var(--ease) both}
#lpv.ok>*:nth-child(2){animation-delay:.18s}
#lpv.ok>*:nth-child(3){animation-delay:.36s}
#lpv.ok>*:nth-child(4){animation-delay:.54s}
@keyframes amx-escreve{from{clip-path:inset(0 100% 0 0);opacity:.2}to{clip-path:inset(0 0 0 0);opacity:1}}

/* ===== Seção 06 · subtítulos proporcionais e garantia ancorada ===== */
#duvidas .dois h2{font-size:var(--t3);line-height:1.15}
#duvidas .dois .regras,#duvidas .dois .faq{margin-top:24px!important}
#duvidas .gar{margin-top:24px;padding:20px 24px;border:1px solid var(--ln);border-top:2px solid var(--ac);background:var(--pn)}
#duvidas .gar b{display:block;margin-bottom:6px;font:400 var(--t5)/1.2 var(--tit);color:var(--ink)}
@media(min-width:1000px){#duvidas .dois{align-items:stretch}#duvidas .dois>div:last-child{display:flex;flex-direction:column}#duvidas .dois>div:last-child .gar{margin-top:auto}#duvidas .dois>div:last-child .faq{margin-bottom:32px}}

/* movimento reduzido: tudo parado e inteiro */
@media (prefers-reduced-motion:reduce){
h1 em .lt,h1 em,.lpl button .l,#lpv>*,#lpv::before,#lpv::after{animation:none!important;transition:none!important}
#lpv::after{transform:none}}

/* barra da amostra */
#amx{position:fixed;left:16px;top:84px;z-index:9999;display:flex;flex-wrap:wrap;align-items:center;gap:4px 10px;max-width:calc(100vw - 32px);padding:6px 8px;background:#FFFFFF;border:1px solid #C9D1D8;box-shadow:0 6px 24px rgba(30,36,43,.14);font:500 13px/1.2 Archivo,system-ui,sans-serif;color:#1E242B}
#amx .g{display:flex;flex-wrap:wrap;align-items:center;gap:4px}
#amx b{font-weight:600;letter-spacing:.14em;text-transform:uppercase;font-size:10px;margin:0 2px;color:#5F6B7A}
#amx button{min-height:44px;min-width:44px;padding:0 9px;border:1px solid #C9D1D8;background:#FFFFFF;color:#1E242B;font:600 12px Archivo,system-ui,sans-serif;cursor:pointer}
#amx button[aria-pressed=true]{background:#1A4331;border-color:#1A4331;color:#FFFFFF}
#amx button:focus-visible{outline:2px solid #1A4331;outline-offset:2px}
#amx i{display:inline-block;width:10px;height:10px;margin-right:6px;vertical-align:-1px}
#amx.min .g{display:none}
"""

BARRA = """<div id="amx" role="group" aria-label="Controles da amostra">
<div class="g"><b>Cor</b><button data-c="a"><i style="background:#A34A32"></i>A Terracota Queimada</button><button data-c="c"><i style="background:#1A4331"></i>C Minimalista Puro</button></div>
<div class="g"><b>Modo</b><button data-t="dia">Dia</button><button data-t="noite">Noite</button></div>
<div class="g"><b>Título (Bloco 01)</b><button data-h="1">Opção 1 · Letra por letra</button><button data-h="2">Opção 2 · Sublinhado</button></div>
<div class="g"><b>Bloco 03</b><button data-m>Ver Animação 2</button></div>
<button data-x aria-expanded="true">Ocultar</button></div>
<script>(function(){
var r=document.documentElement,bx=document.getElementById('amx'),bt=[].slice.call(bx.querySelectorAll('button')),
rm=window.matchMedia('(prefers-reduced-motion: reduce)').matches,h1=document.querySelector('h1'),em=h1.querySelector('em'),
lpl=document.querySelector('#metodo .lpl'),bs=[].slice.call(lpl.querySelectorAll('button')),v=document.getElementById('lpv');
r.setAttribute('data-cor','a');r.setAttribute('data-tit','1');
/* letras: texto real fica para leitores de tela e buscadores; as letras animadas ficam escondidas deles */
var txt=em.textContent;h1.setAttribute('aria-label',h1.textContent.replace(/\\u00a0/g,' '));
var k=0,html='<span class="sr">'+txt+'</span><span aria-hidden="true">';
txt.split(' ').forEach(function(w,wi){if(wi)html+=' ';html+='<span class="pw">';
 for(var c of w){html+='<span class="lt" style="--k:'+(k++)+'">'+c+'</span>'}html+='</span>'});
em.innerHTML=html+'</span>';
function titulo(){var o=r.getAttribute('data-tit');h1.classList.remove('t1','t2');if(rm)return;void h1.offsetWidth;h1.classList.add('t'+o)}
function anima(){v.classList.remove('ok');void v.offsetWidth;v.classList.add('ok')}
new MutationObserver(function(){if(v.children.length)anima()}).observe(v,{childList:true});
function topo(){window.scrollTo({top:0,behavior:rm?'auto':'smooth'});setTimeout(titulo,rm?0:Math.min(900,window.scrollY))}
function sync(){bt.forEach(function(b){var d=b.dataset,on=null;
 if(d.c)on=r.getAttribute('data-cor')===d.c;else if(d.t)on=(r.getAttribute('data-tema')==='noite')===(d.t==='noite');
 else if(d.h)on=r.getAttribute('data-tit')===d.h;
 if(on!==null)b.setAttribute('aria-pressed',on)})}
bt.forEach(function(b){b.addEventListener('click',function(){var d=b.dataset;
 if(d.c)r.setAttribute('data-cor',d.c);
 else if(d.t){var noite=r.getAttribute('data-tema')==='noite',t=document.querySelector('.tema');if((d.t==='noite')!==noite){if(t)t.click();else if(noite)r.removeAttribute('data-tema');else r.setAttribute('data-tema','noite')}}
 else if(d.h){r.setAttribute('data-tit',d.h);topo()}
 else if('m' in d){document.getElementById('metodo').scrollIntoView({behavior:rm?'auto':'smooth',block:'start'});setTimeout(function(){var i=0;for(var q=0;q<bs.length;q++)if(bs[q].getAttribute('aria-selected')==='true')i=q;bs[(i+1)%bs.length].click()},rm?0:600)}
 else if('x' in d){var m=bx.classList.toggle('min');b.textContent=m?'Mostrar amostra':'Ocultar';b.setAttribute('aria-expanded',!m)}
 sync()})});
if(window.innerWidth<700){var xb=bx.querySelector('[data-x]');bx.classList.add('min');xb.textContent='Mostrar amostra';xb.setAttribute('aria-expanded',false)}
new MutationObserver(sync).observe(r,{attributes:true});sync();setTimeout(titulo,250)})();</script>"""


def main():
    s = (RAIZ / "index.html").read_text(encoding="utf-8")
    # zero ouro: a variável sai e o filete dos painéis usa a cor da opção
    s = s.replace("--ouro:#C2A14D;", "").replace("--ouro:#C2A14D", "")
    s = s.replace("var(--ouro)", "var(--x-fl,var(--ac))")
    s = s.replace("<title>", "<title>Amostra · ", 1)
    s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex,nofollow">', 1)
    s = s.replace("</head>", '<style id="amostra">' + CSS + "</style>\n</head>", 1)
    # Seção 06: a garantia sai da coluna da esquerda e ancora embaixo das perguntas
    i = s.index('<p class="gar rv">'); j = s.index("</p>", i) + 4
    gar = s[i:j]; s = s[:i] + s[j:]
    fim = "</details></div></div></div>\n<div class=\"fim"
    assert fim in s
    s = s.replace(fim, "</details></div>" + gar + "</div></div>\n<div class=\"fim", 1)
    s = s.replace("</body>", BARRA + "</body>", 1)
    saida = RAIZ / "amostra-lavra" / "index.html"
    saida.parent.mkdir(exist_ok=True)
    saida.write_text(s, encoding="utf-8")
    print("ok", saida)


if __name__ == "__main__":
    main()
