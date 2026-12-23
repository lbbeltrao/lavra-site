"""Gera amostra-lavra/index.html a partir da home oficial (index.html).

Só a amostra muda: títulos seguem a Marcellus oficial, e a página ganha
 - cores A e C (dia e noite), sem ouro (--ouro removido);
 - guia de destaque (cor só, ou itálico real pontual);
 - 3 animações do Bloco 03 (método L·A·V·R·A).
Rodar depois de `python3 tools/verde.py`:  python3 tools/amostra.py
"""
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent

CSS = r"""
/* cores A / B / C · dia */
:root[data-cor=a]{--x-tx:#A34A32;--x-fl:#B85D43;--x-da:#B85D43}
:root[data-cor=c]{--x-tx:#1A4331;--x-fl:#1E242B;--x-da:#1A4331}
/* cores A / B / C · noite (tons claros, contraste >= 4,5 em #13171A e #1C2226) */
:root[data-cor=a][data-tema=noite]{--x-tx:#E08A6B;--x-fl:#C9714F;--x-da:#C9714F}
:root[data-cor=c][data-tema=noite]{--x-tx:#8FD3B6;--x-fl:#C9D1D8;--x-da:#8FD3B6}
.kick{position:relative}
:root[data-cor] .kick b{color:var(--x-tx)}
:root[data-cor] .kick::after{content:"";position:absolute;left:0;bottom:-1px;width:28px;height:2px;background:var(--x-fl)}
:root[data-cor] #leitura .lei::before,:root[data-cor] #metodo .lpv::before{background:var(--x-fl)}
:root[data-cor] .of{border-top:2px solid var(--x-fl)}
:root[data-cor] .of li::before{background:var(--x-da);height:2px}

/* guia de destaque: B = itálico real só na palavra pontual do topo (h1) */
:root[data-dest=italico] h1 em{font-family:'Cormorant Garamond',Georgia,serif;font-style:italic;font-weight:500;font-size:1.08em;letter-spacing:0}

/* ---- Bloco 03 · animações (ritmo e curva do site: var(--ease)) ---- */
.lpl{position:relative}
/* 1 · Percurso: as letras entram em sequência e um fio único avança até a etapa escolhida */
:root[data-anim="1"] .lp .lpl button{opacity:0;transform:translateY(14px);transition:opacity .7s var(--ease),transform .7s var(--ease),color .5s var(--ease),background-color .5s var(--ease)}
:root[data-anim="1"] .lp.on .lpl button{opacity:1;transform:none}
:root[data-anim="1"] .lp.on .lpl button:nth-child(2){transition-delay:.12s}
:root[data-anim="1"] .lp.on .lpl button:nth-child(3){transition-delay:.24s}
:root[data-anim="1"] .lp.on .lpl button:nth-child(4){transition-delay:.36s}
:root[data-anim="1"] .lp.on .lpl button:nth-child(5){transition-delay:.48s}
:root[data-anim="1"] .lpl button i{display:none}
:root[data-anim="1"] .lpl::after{content:"";position:absolute;left:0;bottom:-1px;height:2px;width:calc(var(--p,1) * 20%);background:var(--x-fl,var(--ac));transition:width .9s var(--ease)}
:root[data-anim="1"] .lpl button.feito{color:var(--ac)}
:root[data-anim="1"] #lpv.ok>*{animation:amx-sobe .7s var(--ease) both}
:root[data-anim="1"] #lpv.ok>*:nth-child(2){animation-delay:.06s}
:root[data-anim="1"] #lpv.ok>*:nth-child(3){animation-delay:.12s}
:root[data-anim="1"] #lpv.ok>*:nth-child(4){animation-delay:.18s}
@keyframes amx-sobe{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
/* 2 · Escrita: o texto da etapa se escreve da esquerda para a direita, linha a linha, como um documento sendo redigido */
:root[data-anim="2"] .lpl button[aria-selected=true] .l{animation:amx-letra .8s var(--ease)}
@keyframes amx-letra{from{letter-spacing:.3em;opacity:.4}to{letter-spacing:.06em;opacity:1}}
:root[data-anim="2"] #lpv.ok>*{animation:amx-escreve .9s var(--ease) both}
:root[data-anim="2"] #lpv.ok>*:nth-child(2){animation-delay:.15s}
:root[data-anim="2"] #lpv.ok>*:nth-child(3){animation-delay:.3s}
:root[data-anim="2"] #lpv.ok>*:nth-child(4){animation-delay:.45s}
@keyframes amx-escreve{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}
:root[data-anim="2"] #lpv.ok::before{animation:amx-fio .9s var(--ease) both}
@keyframes amx-fio{from{width:0}to{width:28px}}
/* 3 · Linha do tempo: ao chegar no bloco, as etapas avançam sozinhas uma vez, de L até Aprovação; o fio de cada letra marca o tempo */
:root[data-anim="3"] .lp.auto .lpl button[aria-selected=true] i{transition:transform 3.2s linear}
:root[data-anim="3"] .lpl button.feito{color:var(--ac)}
:root[data-anim="3"] .lpl button.feito i{transform:scaleX(1);opacity:.35}
:root[data-anim="3"] #lpv.ok>*{animation:amx-lado .8s var(--ease) both}
:root[data-anim="3"] #lpv.ok>*:nth-child(2){animation-delay:.08s}
:root[data-anim="3"] #lpv.ok>*:nth-child(3){animation-delay:.16s}
:root[data-anim="3"] #lpv.ok>*:nth-child(4){animation-delay:.24s}
@keyframes amx-lado{from{opacity:0;transform:translateX(18px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){
:root[data-anim] .lp .lpl button{opacity:1!important;transform:none!important;transition:none!important}
:root[data-anim] #lpv>*,:root[data-anim] #lpv::before,:root[data-anim] .lpl .l{animation:none!important}
:root[data-anim] .lpl::after,:root[data-anim] .lpl button i{transition:none!important}}

/* Marcellus sem itálico ou negrito inventado pelo navegador */
h1,h2,h3,.lpl button .l{font-synthesis:none}

/* barra da amostra */
#amx{position:fixed;left:16px;top:84px;z-index:9999;display:flex;flex-wrap:wrap;align-items:center;gap:4px 10px;max-width:calc(100vw - 32px);padding:6px 8px;background:#FFFFFF;border:1px solid #C9D1D8;box-shadow:0 6px 24px rgba(30,36,43,.14);font:500 13px/1.2 Archivo,system-ui,sans-serif;color:#1E242B}
#amx .g{display:flex;flex-wrap:wrap;align-items:center;gap:4px}
#amx b{font-weight:600;letter-spacing:.14em;text-transform:uppercase;font-size:10px;margin:0 2px;color:#5F6B7A}
#amx button{min-height:44px;min-width:44px;padding:0 9px;border:1px solid #C9D1D8;background:#FFFFFF;color:#1E242B;font:600 12px Archivo,system-ui,sans-serif;cursor:pointer}
#amx button[aria-pressed=true]{background:#1A4331;border-color:#1A4331;color:#FFFFFF}
#amx button:focus-visible{outline:2px solid #1A4331;outline-offset:2px}
#amx i{display:inline-block;width:10px;height:10px;margin-right:6px;vertical-align:-1px}
#amx .x{margin-left:0}
#amx.min .g{display:none}
"""

BARRA = """<div id="amx" role="group" aria-label="Controles da amostra">
<div class="g"><b>Cor</b><button data-c="a"><i style="background:#A34A32"></i>A Terracota Queimada</button><button data-c="c"><i style="background:#1E242B"></i>C Minimalista Puro</button></div>
<div class="g"><b>Modo</b><button data-t="dia">Dia</button><button data-t="noite">Noite</button></div>
<div class="g"><b>Destaque</b><button data-d="cor">Só cor</button><button data-d="italico">Itálico pontual</button></div>
<div class="g"><b>Bloco 03</b><button data-a="1">Animação 1</button><button data-a="2">Animação 2</button><button data-a="3">Animação 3</button></div>
<button class="x" data-x aria-expanded="true">Ocultar</button></div>
<script>(function(){
var r=document.documentElement,bx=document.getElementById('amx'),bt=[].slice.call(bx.querySelectorAll('button')),
rm=window.matchMedia('(prefers-reduced-motion: reduce)').matches,lp=document.querySelector('#metodo .lp'),
lpl=document.querySelector('#metodo .lpl'),bs=[].slice.call(lpl.querySelectorAll('button')),v=document.getElementById('lpv'),tm=null;
r.setAttribute('data-cor','a');r.setAttribute('data-dest','cor');r.setAttribute('data-anim','1');
function idx(){for(var k=0;k<bs.length;k++)if(bs[k].getAttribute('aria-selected')==='true')return k;return 0}
function marca(){var i=idx();lpl.style.setProperty('--p',i+1);bs.forEach(function(b,k){b.classList.toggle('feito',k<i)})}
function anima(){v.classList.remove('ok');void v.offsetWidth;v.classList.add('ok')}
new MutationObserver(marca).observe(lpl,{attributes:true,subtree:true,attributeFilter:['aria-selected']});
new MutationObserver(function(){if(v.children.length)anima()}).observe(v,{childList:true});
function para(){clearTimeout(tm);tm=null;lp.classList.remove('auto')}
function roda(){para();if(rm||r.getAttribute('data-anim')!=='3')return;lp.classList.add('auto');bs[0].click();
 (function passo(){tm=setTimeout(function(){var i=idx();if(i<bs.length-1){bs[i+1].click();passo()}else para()},3200)})()}
lp.addEventListener('pointerdown',function(e){if(e.isTrusted)para()});lp.addEventListener('keydown',para);
var visto=false;if('IntersectionObserver' in window){new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting&&!visto){visto=true;if(r.getAttribute('data-anim')==='3')roda()}})},{threshold:.4}).observe(lp)}
function repete(){var a=r.getAttribute('data-anim');para();
 document.getElementById('metodo').scrollIntoView({behavior:rm?'auto':'smooth',block:'start'});
 if(a==='1'){lp.classList.remove('on');void lp.offsetWidth;setTimeout(function(){lp.classList.add('on');bs[0].click()},rm?0:450)}
 else if(a==='3'){setTimeout(roda,rm?0:600)}else{bs[0].click()}}
function sync(){bt.forEach(function(b){var d=b.dataset,on=null;
 if(d.c)on=r.getAttribute('data-cor')===d.c;else if(d.t)on=(r.getAttribute('data-tema')==='noite')===(d.t==='noite');
 else if(d.d)on=r.getAttribute('data-dest')===d.d;else if(d.a)on=r.getAttribute('data-anim')===d.a;
 if(on!==null)b.setAttribute('aria-pressed',on)})}
bt.forEach(function(b){b.addEventListener('click',function(){var d=b.dataset;
 if(d.c)r.setAttribute('data-cor',d.c);
 else if(d.t){var noite=r.getAttribute('data-tema')==='noite',t=document.querySelector('.tema');if((d.t==='noite')!==noite){if(t)t.click();else if(noite)r.removeAttribute('data-tema');else r.setAttribute('data-tema','noite')}}
 else if(d.d)r.setAttribute('data-dest',d.d);
 else if(d.a){r.setAttribute('data-anim',d.a);repete()}
 else if('x' in d){var m=bx.classList.toggle('min');b.textContent=m?'Mostrar amostra':'Ocultar';b.setAttribute('aria-expanded',!m)}
 sync()})});
if(window.innerWidth<700){var xb=bx.querySelector('[data-x]');bx.classList.add('min');xb.textContent='Mostrar amostra';xb.setAttribute('aria-expanded',false)}
new MutationObserver(sync).observe(r,{attributes:true});marca();sync()})();</script>"""

FONTE_ITALICO = '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@1,500&display=swap" rel="stylesheet">'


def main():
    s = (RAIZ / "index.html").read_text(encoding="utf-8")
    # zero ouro: a variável sai e o filete dos painéis usa a cor da opção
    s = s.replace("--ouro:#C2A14D;", "").replace("--ouro:#C2A14D", "")
    s = s.replace("var(--ouro)", "var(--x-fl,var(--ac))")
    s = s.replace("<title>", "<title>Amostra · ", 1)
    s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex,nofollow">', 1)
    s = s.replace("</head>", FONTE_ITALICO + '\n<style id="amostra">' + CSS + "</style>\n</head>", 1)
    s = s.replace("</body>", BARRA + "</body>", 1)
    saida = RAIZ / "amostra-lavra" / "index.html"
    saida.parent.mkdir(exist_ok=True)
    saida.write_text(s, encoding="utf-8")
    print("ok", saida)


if __name__ == "__main__":
    main()
