# Gera o site: /, /captura/, /obrigado/, /termos/, /privacidade/, 404.html e sitemap.xml.
# Arquitetura do Prazo Sentinela (blocos numerados 01/06, botão com seta que desliza,
# abas, sanfona, rodapé claro) na identidade do LAVRA. Texto: só o do FINAL-13-12 e do site atual.
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import html as H
FONTE = os.path.join(ROOT, 'tools', 'fonte')
FOTO = open(os.path.join(FONTE, 'foto.txt')).read().strip()
ICON = open(os.path.join(FONTE, 'icon.txt')).read().strip()
LEGAL = os.path.join(ROOT, 'tools', 'legal')

# Links da Hotmart. Vazio = o site continua como está (botão leva à oferta com o aviso
# "Pendente"; "Entrar" aponta para #entrar). Preenchido = troca em todas as páginas.
CHECKOUT = 'https://pay.hotmart.com/D107609129I?off=xjbkit9s'  # link oficial do checkout do LAVRA Essencial
ALUNO = 'https://hotmart.com/pt-br/club/laura-maria-batista-beltrao/products/8519497'     # link de entrada do aluno na área de membros
for _l in (CHECKOUT, ALUNO):
    assert not _l or _l.startswith('https://'), 'Link da Hotmart inválido: ' + _l
COMPRA = H.escape(CHECKOUT) or '#comprar'
PEND = '' if CHECKOUT else '<span class="pend">Pendente · link do checkout da Hotmart</span>'
ENTRAR = (f'<a class="ent" href="{H.escape(ALUNO)}" target="_blank" rel="noopener noreferrer" title="Área do aluno na Hotmart (abre em nova aba)">Entrar</a>' if ALUNO
          else '<a class="ent" href="#entrar" title="Área do aluno: o link entra quando o curso for publicado">Entrar</a>')
MARCA = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="marca" viewBox="0 0 128 138"><g fill="none" stroke="currentColor" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"><path d="M7 7 V119 Q7 131 19 131 H109 Q121 131 121 119 V56"/><path d="M121 9 H59 Q47 9 47 21 V93 H86"/></g></symbol></svg>'

CSS = r"""
:root{color-scheme:light;--bg:#F8F9FA;--pn:#FFFFFF;--ink:#1E242B;--tx:#4A5568;--mu:#5F6B7A;--ln:#E5E9EC;--ln2:#C9D1D8;
--ac:#1A4331;--ac2:#123326;--mn:#E6F0EC;--on:#FFFFFF;
--t1:clamp(38px,4.3vw,60px);--t2:clamp(32px,3.9vw,52px);--t3:clamp(26px,2.4vw,34px);--t4:clamp(22px,1.9vw,26px);--t5:clamp(18px,1.5vw,20px);--n1:clamp(40px,4vw,52px);--pad:clamp(24px,3vw,40px);
--tit:'Marcellus',Georgia,serif;--sans:'Archivo',system-ui,sans-serif;--ease:cubic-bezier(.2,.7,.2,1)}
:root[data-tema=noite]{color-scheme:dark;--bg:#13171A;--pn:#1C2226;--ink:#F1F5F9;--tx:#CBD5E1;--mu:#94A3B8;--ln:#2A3238;--ln2:#3D4850;
--ac:#8FD3B6;--ac2:#B3E3CD;--mn:#1E3A30;--on:#13171A;}
*{box-sizing:border-box;min-width:0}
html{scroll-behavior:smooth;scroll-padding-top:72px}
body{margin:0;background:var(--bg);color:var(--tx);font:17px/1.7 var(--sans);overflow-x:clip;-webkit-font-smoothing:antialiased}
:where(h1,h2,h3,p,ul,ol,dl,dd,figure){margin:0;padding:0}ul,ol{list-style:none}a{color:inherit}
.gut{padding-left:max(20px,env(safe-area-inset-left,0px));padding-right:max(20px,env(safe-area-inset-right,0px))}
.in{max-width:1240px;margin:0 auto;width:100%}
.rot{font:500 12px/1.4 var(--sans);letter-spacing:.24em;text-transform:uppercase;color:var(--mu)}
h1,h2,h3{font-family:var(--tit);font-weight:400;color:var(--ink);letter-spacing:.01em;text-wrap:balance}
h1{font-size:var(--t1);line-height:1.1}
h2{font-size:var(--t2);line-height:1.12}
h1 em,h2 em{font-style:normal;color:var(--ac)}
.num{font-variant-numeric:tabular-nums}
/* botão Sentinela: retângulo limpo, seta em caixa que desliza */
.bx{display:inline-flex;align-items:stretch;min-height:54px;border:1px solid var(--ln2);background:transparent;color:var(--ink);text-decoration:none;font:600 15px var(--sans);max-width:100%;cursor:pointer;transition:border-color .3s,background .3s}
.bx:hover{border-color:var(--ink)}.bx:focus-visible{outline:2px solid var(--ac);outline-offset:3px}
.bx span{display:flex;align-items:center;flex:1;padding:8px 26px 8px 20px}
.bx i{display:flex;align-items:center;justify-content:center;width:54px;border-left:1px solid var(--ln2);font-style:normal;overflow:hidden}
.bx i b{font-weight:400;text-shadow:-54px 0 0 currentColor;transition:transform .45s var(--ease)}
.bx:hover i b,.bx:focus-visible i b{transform:translateX(54px)}
.bx.ac{background:var(--ac);border-color:var(--ac);color:var(--on)}.bx.ac:hover{background:var(--ac2);border-color:var(--ac2)}
.bx.ac i{border-left-color:color-mix(in srgb,var(--on) 28%,transparent)}
.tema{display:inline-flex;align-items:center;justify-content:center;width:44px;height:44px;border:1px solid var(--ln);background:transparent;color:var(--ink);cursor:pointer;transition:border-color .3s,color .3s}.tema:hover{border-color:var(--ink)}.tema:focus-visible{outline:2px solid var(--ac);outline-offset:2px}.tema svg{width:18px;height:18px}.tema .sol{display:none}[data-tema=noite] .tema .lua{display:none}[data-tema=noite] .tema .sol{display:block}
body,.top,.blk,.mt,.lp,.of,.est li,.gar{transition:background-color .5s var(--ease),border-color .5s var(--ease),color .5s var(--ease)}
/* topo */
.top{position:fixed;top:0;left:0;right:0;z-index:30;background:color-mix(in srgb,var(--bg) 86%,transparent);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-bottom:1px solid var(--ln)}
.top .in{display:flex;align-items:center;justify-content:space-between;gap:16px;height:64px}
.logo{display:flex;align-items:center;gap:10px;min-height:44px;color:var(--ac);text-decoration:none;font:400 21px var(--tit);letter-spacing:.02em;white-space:nowrap}
.logo svg{width:20px;height:22px}.logo b{font-weight:400;letter-spacing:.12em}
.nav{display:none;gap:28px;font-size:15px}.nav a{text-decoration:none;color:var(--tx);min-height:44px;display:flex;align-items:center}.nav a:hover{color:var(--ac)}
.go{display:flex;align-items:center;gap:8px}
.ent{display:inline-flex;align-items:center;min-height:44px;padding:0 10px;font:500 15px var(--sans);color:var(--ink);text-decoration:underline;text-decoration-color:var(--ln2);text-underline-offset:5px}
.top .bx{min-height:44px}.top .bx span{padding-inline:16px}.top .bx i{width:44px}
@media(max-width:559px){.top .bx{display:none}}
/* blocos */
.blk{padding-block:clamp(88px,11vw,140px);border-top:1px solid var(--ln)}
.blk.hero{padding-top:calc(64px + clamp(40px,5vw,64px));padding-bottom:clamp(56px,6vw,80px);border-top:0}
.blk.alt{background:var(--pn)}
.kick{display:flex;justify-content:space-between;gap:12px;margin-bottom:clamp(28px,4vw,48px);padding-bottom:14px;border-bottom:1px solid var(--ln)}
.kick b{font-weight:600;color:var(--ac)}
.sub{margin-top:24px;max-width:36em;font-size:clamp(17px,1.3vw,19px);color:var(--tx);text-wrap:pretty}
/* revelação suave */
.rv{opacity:0;transform:translateY(18px);transition:opacity .9s var(--ease),transform .9s var(--ease)}
.rv.on{opacity:1;transform:none}
@media(prefers-reduced-motion:reduce){.rv{opacity:1;transform:none;transition:none}html{scroll-behavior:auto}}
/* 01 abertura */
.hero .g{display:grid;gap:48px}
.preco{display:flex;align-items:baseline;flex-wrap:wrap;gap:6px 14px;margin-top:28px}
.preco .v{font:400 var(--n1)/1 var(--sans);letter-spacing:-.02em;color:var(--ac)}
.preco .p{font-size:15px;color:var(--mu)}
.acts{display:flex;flex-wrap:wrap;gap:12px;margin-top:24px}
.lema{margin-top:22px;font-size:15px;color:var(--mu)}
.ass{display:flex;align-items:center;gap:14px;margin-top:24px;padding-top:18px;border-top:1px solid var(--ln);font-size:15px;color:var(--mu)}
.ass img{width:48px;height:48px;border-radius:50%;object-fit:cover}
.ass b{color:var(--ink);font-weight:600}
.cov{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));border-top:1px solid var(--ink);align-self:start}
.cov li{padding:18px 0;border-bottom:1px solid var(--ln)}
.cov li:nth-child(odd){padding-right:16px}
.cov b{display:block;font:400 var(--n1)/1 var(--sans);letter-spacing:-.03em;color:var(--ac)}
.cov span{display:block;margin-top:8px;font-size:15px;color:var(--tx)}
/* 02 matrícula */
.mt{display:grid;border:1px solid var(--ln);background:var(--pn)}
.cab{display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px 16px;padding:16px 20px;border-bottom:1px solid var(--ln);font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--mu)}
.cab .tag{color:var(--ac);background:var(--mn);padding:2px 10px}
.atos{display:grid}
.ato{display:grid;grid-template-columns:72px minmax(0,1fr);gap:16px;align-items:baseline;width:100%;min-height:56px;padding:14px 20px;border:0;border-bottom:1px solid var(--ln);background:none;text-align:left;font:15px/1.55 var(--sans);color:var(--tx);cursor:pointer;position:relative;transition:background .35s,color .35s}
.ato:last-child{border-bottom:0}
.ato b{font-weight:600;font-size:12px;letter-spacing:.12em;color:var(--ink)}
.ato::before{content:"";position:absolute;left:0;top:0;bottom:0;width:3px;background:var(--ac);transform:scaleY(0);transition:transform .45s var(--ease)}
.ato:hover{background:var(--bg)}
.ato[aria-selected=true]{background:var(--mn);color:var(--ink)}.ato[aria-selected=true]::before{transform:scaleY(1)}
.ato:focus-visible{outline:2px solid var(--ac);outline-offset:-2px}
.il{letter-spacing:.02em;color:var(--mu)}
.lei{display:flex;flex-direction:column;padding:var(--pad);background:var(--bg);border-top:1px solid var(--ln)}
.fade{transition:opacity .35s var(--ease),transform .35s var(--ease)}.fade.out{opacity:0;transform:translateY(6px)}
.lei .t{font:400 clamp(26px,2.4vw,34px)/1.15 var(--tit);color:var(--ink)}
.lei dl{display:grid;grid-template-columns:auto minmax(0,1fr);gap:8px 20px;margin-top:20px;font-size:15px}
.lei dt{color:var(--mu)}.lei dd{color:var(--ink)}
.lei .n{margin-top:20px;padding-top:18px;border-top:1px solid var(--ln);text-wrap:pretty}
.est{margin-top:auto;padding-top:26px}
.est .rot{display:block;margin-bottom:10px}
.est ul{display:grid;gap:6px}
.est li{display:flex;justify-content:space-between;gap:12px;align-items:center;padding:10px 14px;border:1px solid var(--ln);background:var(--pn);font-size:14px;color:var(--mu);transition:border-color .4s,background .4s,color .4s}
.est li small{font-size:12px;letter-spacing:.08em;text-transform:uppercase;text-align:right}
@media(max-width:559px){.est li{flex-direction:column;align-items:flex-start;gap:2px}.est li small{text-align:left;padding-left:20px}.of .pk{flex-wrap:wrap}}
.est li .s{display:inline-block;width:10px;text-align:center;margin-right:10px;color:var(--ac)}
.est li.on{border-color:var(--ac);background:var(--mn);color:var(--ink)}
.est li.on small{color:var(--ac);font-weight:600}
.nota{margin-top:16px;font-size:14px;color:var(--mu)}
/* 03 método em abas */
.lp{display:grid;border:1px solid var(--ln);background:var(--pn)}
.lpl{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;border-bottom:1px solid var(--ln)}
.lpl button{position:relative;display:flex;flex-direction:column;align-items:flex-start;justify-content:center;gap:4px;min-height:84px;padding:12px 14px;border:0;border-right:1px solid var(--ln);background:none;color:var(--mu);font:inherit;text-align:left;cursor:pointer;transition:background .35s,color .35s}
.lpl button:last-child{border-right:0}
.lpl button .l{font:400 clamp(30px,3vw,44px)/1 var(--tit);letter-spacing:.06em;color:inherit}
.lpl button .w{font-size:14px;display:none}
.lpl button[aria-selected=true]{color:var(--ac);background:var(--mn)}
.lpl button i{position:absolute;left:0;right:0;bottom:-1px;height:2px;background:var(--ac);transform:scaleX(0);transform-origin:left;transition:transform .5s var(--ease)}
.lpl button[aria-selected=true] i{transform:scaleX(1)}
.lpl button:focus-visible{outline:2px solid var(--ac);outline-offset:-2px}
.lpv{display:grid;align-content:end;min-height:300px;padding:var(--pad)}
.lpv .rot b{color:var(--ac);font-weight:600}
.lpv h3{margin-top:14px;font-size:var(--t3);line-height:1.15}
.lpv h3 small{display:block;margin-top:6px;font:400 15px var(--sans);letter-spacing:.04em;color:var(--mu)}
.lpv p{margin-top:16px;max-width:34em;text-wrap:pretty}
.lpv .tg{display:inline-block;margin-top:18px;padding:4px 12px;background:var(--mn);color:var(--ac);font-size:14px;justify-self:start}
/* plaquinha A · Pílula menta (amostra interativa: matrícula e método) */
:root{--pl-bg:var(--mn);--pl-bd:var(--ac);--pl-tx:var(--ac)}
:root[data-tema=noite]{--pl-bg:var(--mn);--pl-bd:var(--ac);--pl-tx:var(--ac)}
#leitura .cab .tag,#metodo .lpv .tg,#leitura .est li.on small{display:inline-flex;align-items:center;gap:6px;padding:4px 12px;border-radius:999px;border:1px solid var(--pl-bd);background:var(--pl-bg);color:var(--pl-tx);font:600 12px/1.3 var(--sans);letter-spacing:.02em;text-transform:none}
#leitura .est li small{font-size:12px;letter-spacing:.02em;text-transform:none}
#leitura .est li.on small{padding:3px 10px}
#metodo .lpv .tg{margin-top:20px}
#leitura .lei,#metodo .lpv{position:relative}
#leitura .lei::before,#metodo .lpv::before{content:"";position:absolute;left:var(--pad);top:-1px;width:28px;height:2px;background:var(--x-fl)}
#leitura .est li{border-radius:10px}
#leitura .est li.on{border-color:var(--pl-bd);background:var(--pl-bg)}
#leitura .insp{display:inline-flex;align-items:center;gap:6px;margin:0 20px 0;padding:4px 12px;border-radius:999px;border:1px solid var(--pl-bd);background:var(--pl-bg);color:var(--pl-tx);font:600 12px/1.3 var(--sans)}
#leitura .insp-l{padding:12px 0 12px;border-bottom:1px solid var(--ln)}
/* 04 módulos */
.mods{display:grid;border-top:1px solid var(--ink)}
.mods li{display:grid;grid-template-columns:84px minmax(0,1fr);gap:16px;padding:22px 0;border-bottom:1px solid var(--ln)}
.mods .m{font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--ac);font-weight:600;padding-top:6px}
.mods h3{font-size:var(--t4);line-height:1.2}
.mods p{margin-top:6px;font-size:15px;color:var(--tx);text-wrap:pretty}
.hon{margin-top:28px;padding:16px 20px;background:var(--mn);color:var(--ink);font-size:15px;max-width:52em}
/* 05 autora + oferta */
.duo{display:grid;gap:40px}
.bio{display:grid;gap:24px;align-content:start}
.bio img{width:168px;height:168px;border-radius:50%;object-fit:cover}
.bio h2{font-size:var(--t2)}
.bio p{text-wrap:pretty}
.bio .cr{font-size:15px;color:var(--mu);border-top:1px solid var(--ln);padding-top:18px}
.of{display:flex;flex-direction:column;gap:18px;padding:var(--pad);border:1px solid var(--ac);background:var(--pn)}
.of .pk{display:flex;justify-content:space-between;align-items:center;gap:12px}
.of .pk .tag{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--ac);background:var(--mn);padding:3px 10px}
.of h3{font-size:var(--t3);line-height:1.2}
.of .pr{font:400 clamp(40px,4.3vw,60px)/1 var(--sans);letter-spacing:-.03em;color:var(--ac)}
.of .pr small{display:block;margin-top:10px;font-size:15px;letter-spacing:0;color:var(--mu)}
.of ul{display:grid;border-top:1px solid var(--ln)}
.of li{padding:12px 0 12px 26px;border-bottom:1px solid var(--ln);font-size:15px;position:relative}
.of li::before{content:"";position:absolute;left:2px;top:21px;width:12px;height:1px;background:var(--ac)}
.of .bx{width:100%}
.pend{align-self:flex-start;font-size:12px;letter-spacing:.1em;text-transform:uppercase;padding:3px 10px;border:1px dashed var(--ln2);color:var(--mu)}
.fine{font-size:14px;color:var(--mu)}
/* 06 antes de comprar + dúvidas */
.dois{display:grid;gap:56px}
.regras{display:grid;border-top:1px solid var(--ink);counter-reset:r}
.regras li{display:grid;grid-template-columns:44px minmax(0,1fr);gap:12px;padding:18px 0;border-bottom:1px solid var(--ln);font-size:15px;text-wrap:pretty}
.regras li::before{counter-increment:r;content:counter(r,decimal-leading-zero);font-size:13px;font-weight:600;color:var(--ac);padding-top:2px}
.regras b{color:var(--ink)}
.gar{margin-top:20px;padding:16px 20px;border:1px solid var(--ln);background:var(--pn);font-size:15px}
.faq{border-top:1px solid var(--ink)}
details{border-bottom:1px solid var(--ln)}
summary{list-style:none;display:flex;justify-content:space-between;align-items:center;gap:16px;min-height:64px;cursor:pointer;font:400 var(--t5)/1.35 var(--tit);color:var(--ink)}
summary::-webkit-details-marker{display:none}
summary .x{font:300 22px var(--sans);color:var(--ac);transition:transform .35s var(--ease)}
details[open] summary .x{transform:rotate(45deg)}
.dz{display:grid;grid-template-rows:0fr;transition:grid-template-rows .45s var(--ease)}
details[open] .dz{grid-template-rows:1fr}
.dz>div{overflow:hidden}.dz p{padding:0 0 22px;max-width:40em;font-size:15px;text-wrap:pretty}
.fim{margin-top:clamp(64px,8vw,104px);padding-top:clamp(40px,5vw,64px);border-top:1px solid var(--ln);display:grid;gap:24px;justify-items:start}
.fim h2{max-width:20ch}
/* rodapé claro */
footer{padding-block:40px 120px;border-top:1px solid var(--ln);background:var(--bg);font-size:14px;color:var(--mu)}
footer .in{display:grid;gap:20px}
footer .lg{display:flex;align-items:center;gap:10px;color:var(--ac);font:400 21px var(--tit)}footer .lg svg{width:16px;height:18px}
footer p+p{margin-top:6px}
footer a{display:inline-flex;align-items:center;min-height:44px;color:var(--ink);text-underline-offset:4px;text-decoration-color:var(--ln2)}
/* barra do celular */
.bar{position:fixed;left:0;right:0;bottom:0;z-index:30;padding:10px max(16px,env(safe-area-inset-right,0px)) calc(10px + env(safe-area-inset-bottom,0px)) max(16px,env(safe-area-inset-left,0px));background:color-mix(in srgb,var(--bg) 90%,transparent);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-top:1px solid var(--ln);display:flex;align-items:center;gap:14px;transform:translateY(110%);transition:transform .5s var(--ease)}
.bar.on{transform:none}
.bar .v{font:400 20px var(--sans);color:var(--ac);white-space:nowrap}.bar .v small{display:block;font-size:12px;color:var(--mu);letter-spacing:.04em}
.bar .bx{flex:1}
/* captura */
.cap .g{display:grid;gap:48px}
.cap ul.rec{display:grid;border-top:1px solid var(--ink);margin-top:36px}
.cap ul.rec li{padding:18px 0;border-bottom:1px solid var(--ln);font-size:15px}.cap ul.rec b{display:block;font:400 20px var(--tit);color:var(--ink);margin-bottom:4px}
.frm{display:grid;gap:16px;padding:var(--pad);border:1px solid var(--ln);background:var(--pn);align-self:start}
.frm label{display:grid;gap:6px;font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--mu)}
.frm input[type=text],.frm input[type=email]{font:400 17px var(--sans);color:var(--ink);background:var(--bg);border:1px solid var(--ln2);min-height:52px;padding:0 14px;border-radius:0;width:100%}
.frm input:focus-visible{outline:2px solid var(--ac);outline-offset:2px}
.frm .ok{display:grid;grid-template-columns:22px minmax(0,1fr);gap:12px;font:400 14px/1.55 var(--sans);letter-spacing:0;text-transform:none;color:var(--tx)}
.frm .ok input{width:20px;height:20px;margin:2px 0 0;accent-color:var(--ac)}
.frm .bx{width:100%}
.frm .lgpd{font-size:13px;line-height:1.6;color:var(--mu)}
.frm .hp{position:absolute;left:-9999px}
@media(min-width:760px){.lpl button .w{display:block}.mods{grid-template-columns:1fr 1fr;column-gap:48px}.cov{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(min-width:1000px){.nav{display:flex}.bar{display:none}footer{padding-bottom:44px}footer .in{grid-template-columns:1.2fr 1fr;align-items:start}
.hero .g{grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:72px;align-items:end}.cov{grid-template-columns:repeat(2,minmax(0,1fr))}
.mt{grid-template-columns:minmax(0,1.15fr) minmax(0,1fr)}.lei{border-top:0;border-left:1px solid var(--ln)}
.lp{grid-template-columns:minmax(0,1fr)}.duo{grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:72px;align-items:start}
.dois{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:72px}.cap .g{grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:72px}}
.er{min-height:0;font-size:14px;color:#B42318}.er:empty{display:none}[data-tema=noite] .er{color:#FCA5A5}
.obr{max-width:44em}.obr .hon{margin-top:36px;display:grid;gap:18px;justify-items:start}
.leg{max-width:46em}.leg h1{font:400 var(--t2)/1.12 var(--tit);margin-bottom:28px}.leg h2{font:400 var(--t4)/1.25 var(--tit);margin:44px 0 14px;padding-top:24px;border-top:1px solid var(--ln)}.leg h3{font:600 17px/1.5 var(--sans);color:var(--ink);margin:26px 0 8px}.leg p,.leg li{font-size:17px;text-wrap:pretty}.leg p+p{margin-top:14px}.leg ul{display:grid;gap:8px;margin:14px 0}.leg li{padding-left:22px;position:relative}.leg li::before{content:"";position:absolute;left:2px;top:.85em;width:10px;height:1px;background:var(--ac)}.leg strong{color:var(--ink);font-weight:600}
.wa{position:fixed;right:max(16px,env(safe-area-inset-right,0px));bottom:calc(16px + env(safe-area-inset-bottom,0px));z-index:40;display:inline-flex;align-items:center;gap:10px;min-height:48px;padding:6px 16px 6px 6px;background:var(--pn);color:var(--ink);border:1px solid var(--ln2);text-decoration:none;font:14px/1.25 var(--sans);border-radius:999px;box-shadow:0 14px 30px -22px rgba(0,0,0,.45);transition:border-color .3s,bottom .35s var(--ease),transform .3s var(--ease),opacity .3s}
.wa:hover{border-color:var(--ac);transform:translateY(-2px)}.wa:focus-visible{outline:2px solid var(--ac);outline-offset:3px}
.wa .ic{flex:none;display:grid;place-items:center;width:36px;height:36px;border:1px solid var(--pl-bd,var(--ac));border-radius:50%;background:var(--pl-bg,transparent);color:var(--pl-tx,var(--ac))}.wa .ic svg{width:18px;height:18px}
.wa small{display:block;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--mu)}.wa b{font-weight:600}
body:has(.bar.on) .wa{bottom:calc(92px + env(safe-area-inset-bottom,0px))}
body:has(.ck:not([hidden])) .wa{bottom:calc(150px + env(safe-area-inset-bottom,0px))}
@media(max-width:600px){.wa{padding:6px}.wa .tx{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body.dig .wa{opacity:0;pointer-events:none}}
.ck{position:fixed;left:12px;right:12px;bottom:calc(12px + env(safe-area-inset-bottom,0px));z-index:50;margin:0 auto;max-width:760px;display:flex;flex-wrap:wrap;align-items:center;gap:8px 16px;padding:10px 12px 10px 18px;background:var(--pn);color:var(--tx);border:1px solid var(--ln2);box-shadow:0 18px 40px -24px rgba(0,0,0,.5);font:14px/1.5 var(--sans)}
.ck[hidden]{display:none}.ck .t{flex:1 1 240px;color:var(--ink);font-weight:600}.ck .m{flex:1 1 100%;order:3;font-size:14px;max-height:40vh;overflow:auto;padding-bottom:6px}
.ck .bs{display:flex;gap:8px;align-items:center}.ck button{font:600 14px var(--sans);min-height:44px;padding:0 18px;cursor:pointer;background:transparent;color:var(--ink);border:1px solid var(--ln2)}
.ck button.ok{background:var(--ac);border-color:var(--ac);color:var(--on)}.ck button.dt{border:0;padding:0 6px;font-weight:400;text-decoration:underline;text-underline-offset:4px;color:var(--mu)}
.ck button:focus-visible{outline:2px solid var(--ac);outline-offset:2px}
body:has(.ck:not([hidden])) .bar{transform:translateY(110%)}
footer button.lk{font:inherit;color:inherit;background:none;border:0;padding:0;text-decoration:underline;cursor:pointer}
@media print{.wa,.ck{display:none}}
/* ===== marca 23/12: zero itálico, Terracota (opção A) só em 3 pontos ===== */
em,i,cite,dfn,var,address{font-style:normal}
body,h1,h2,h3,.lpl button .l{font-synthesis:none}
:root{--x-tx:#A34A32;--x-fl:#A34A32}
:root[data-tema=noite]{--x-tx:#E08A6B;--x-fl:#E08A6B}
.kick .n0{color:var(--x-tx)}
.of{border-top:2px solid var(--x-fl)}
/* Bloco 01: "Aprenda a encontrá-la." letra por letra, uma vez ao abrir */
.sr{position:absolute;width:1px;height:1px;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}
h1 em .pw{display:inline-block;white-space:nowrap}
h1 em .lt{display:inline-block;white-space:pre}
h1.t1 em .lt{animation:lv-lt .55s var(--ease) both;animation-delay:calc(var(--k) * 40ms + 150ms)}
@keyframes lv-lt{from{opacity:0;transform:translateY(.32em)}to{opacity:1;transform:none}}
/* Bloco 03: Animação 2 "Documento sendo lavrado" */
.lpl button .l{display:inline-block;transform-origin:left bottom;transition:transform .5s var(--ease),text-shadow .5s var(--ease)}
.lpl button[aria-selected=true] .l{transform:scale(1.14);text-shadow:0 0 22px rgba(26,67,49,.28);animation:lv-letra .8s var(--ease)}
:root[data-tema=noite] .lpl button[aria-selected=true] .l{text-shadow:0 0 22px rgba(143,211,182,.45)}
.lpl button[aria-selected=true]{box-shadow:inset 0 2px 0 var(--ac)}
@keyframes lv-letra{from{letter-spacing:.3em;opacity:.35}to{letter-spacing:.06em;opacity:1}}
#lpv::after{content:"";position:absolute;left:0;right:0;top:-1px;height:1px;background:var(--x-fl);transform:scaleX(0);transform-origin:left;opacity:.55}
#lpv.ok::after{animation:lv-borda 1.1s var(--ease) both}
@keyframes lv-borda{from{transform:scaleX(0)}to{transform:scaleX(1)}}
#lpv.ok::before{animation:lv-fio .9s var(--ease) .1s both}
@keyframes lv-fio{from{width:0}to{width:28px}}
#lpv.ok>*{animation:lv-escreve 1s var(--ease) both}
#lpv.ok>*:nth-child(2){animation-delay:.18s}
#lpv.ok>*:nth-child(3){animation-delay:.36s}
#lpv.ok>*:nth-child(4){animation-delay:.54s}
@keyframes lv-escreve{from{clip-path:inset(0 100% 0 0);opacity:.2}to{clip-path:inset(0 0 0 0);opacity:1}}
/* Seção 06: subtítulos proporcionais e garantia ancorada sob as perguntas */
#duvidas .dois h2{font-size:var(--t3);line-height:1.15}
#duvidas .dois .regras,#duvidas .dois .faq{margin-top:24px}
#duvidas .gar{margin-top:24px;padding:20px 24px;border:1px solid var(--ln);border-top:2px solid var(--ac);background:var(--pn)}
#duvidas .gar b{display:block;margin-bottom:6px;font:400 var(--t5)/1.2 var(--tit);color:var(--ink)}
@media(min-width:1000px){#duvidas .dois{align-items:stretch}#duvidas .dois>div:last-child{display:flex;flex-direction:column}#duvidas .dois>div:last-child .gar{margin-top:auto}#duvidas .dois>div:last-child .faq{margin-bottom:32px}}
@media (prefers-reduced-motion:reduce){h1 em .lt,.lpl button .l,#lpv>*,#lpv::before,#lpv::after{animation:none!important;transition:none!important}#lpv::after{transform:none}}
"""

SITE = 'https://www.sistemalavra.com.br'
OG = SITE + '/og-lavra.png'  # 1200x630, gerada por tools/og.js

def social(title, desc, path, canonico):
    # canonical só nas páginas que o Google pode indexar; og: para o cartão do link no WhatsApp e redes
    c = f'<link rel="canonical" href="{SITE}{path}">' if canonico else ''
    return c + f'''<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR"><meta property="og:site_name" content="Sistema LAVRA">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{OG}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Sistema LAVRA · LAVRA Essencial, curso escrito de documentação imobiliária">
<meta name="twitter:card" content="summary_large_image">'''

def head(title, desc, path=None, canonico=False):
    return f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex,nofollow"><title>{title}</title><meta name="description" content="{desc}">{social(title, desc, path, canonico) if path else ""}
<meta name="theme-color" content="#F8F9FA"><script>try{{if(localStorage.getItem("lavra-tema")==="noite")document.documentElement.dataset.tema="noite"}}catch(e){{}}</script>{ICON}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@300;400;500;600&family=Marcellus&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{MARCA}'''

def bx(txt, href, ac=True, extra=''):
    return f'<a class="bx{" ac" if ac else ""}" href="{href}"{extra}><span>{txt}</span><i aria-hidden="true"><b>→</b></i></a>'

def topo(venda=True):
    nav = '<a href="#leitura">A leitura</a><a href="#metodo">O método</a><a href="#recebe">O que você recebe</a><a href="#duvidas">Dúvidas</a>' if venda else ''
    cta = bx('Quero o LAVRA', '#comprar') if venda else bx('Conhecer o curso', '../')
    return f'''<header class="top"><div class="in gut"><a class="logo" href="#topo" aria-label="Sistema LAVRA"><svg aria-hidden="true"><use href="#marca"/></svg><span>Sistema <b>LAVRA</b></span></a>
<nav class="nav" aria-label="Seções">{nav}</nav><div class="go"><button class="tema" type="button" aria-label="Modo noite" aria-pressed="false" onclick="var r=document.documentElement,n=r.dataset.tema!==\'noite\';if(n)r.dataset.tema=\'noite\';else delete r.dataset.tema;this.setAttribute(\'aria-pressed\',n);this.setAttribute(\'aria-label\',n?\'Modo dia\':\'Modo noite\');try{{localStorage.setItem(\'lavra-tema\',n?\'noite\':\'dia\')}}catch(e){{}}"><svg class="lua" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg><svg class="sol" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button>{ENTRAR}{cta}</div></div></header>'''

def kick(n, nome):
    return f'<div class="kick rot rv"><span><b class="n0">0{n}</b> · {nome}</span><span class="num">0{n} / 06</span></div>'

FOOT = '''<footer><div class="in gut"><div><div class="lg"><svg aria-hidden="true"><use href="#marca"/></svg>Sistema LAVRA</div>
<p style="margin-top:14px">Curso oferecido por LUMEN&nbsp;DIGITAL&nbsp;LTDA · CNPJ&nbsp;64.109.934/0001-49</p>
<p>Laura Beltrão · Advogada (OAB/MG&nbsp;84.620) e corretora de imóveis · CRECI-MG nº&nbsp;13359</p>
<p>Sistema L.A.V.R.A. · marca em processo de registro no INPI</p></div>
<div><p>Não é parecer jurídico. Resultados dependem do caso, do cartório e de quem aplica o método. Documentos exibidos são fictícios, para uso em treino.</p>
<p><a href="/termos/">Termos de Uso</a> · <a href="/privacidade/">Política de Privacidade</a> · <button type="button" class="lk" data-ck>Cookies</button> · Pagamento e entrega pela Hotmart</p></div></div></footer>'''

JS_BASE = r"""
(function(){var rm=matchMedia('(prefers-reduced-motion: reduce)').matches,$$=function(s){return [].slice.call(document.querySelectorAll(s))};
if('IntersectionObserver' in window&&!rm){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}})},{threshold:.12,rootMargin:'0px 0px -6% 0px'});$$('.rv').forEach(function(e){io.observe(e)})}else $$('.rv').forEach(function(e){e.classList.add('on')});
window.troca=function(el,fn){if(rm){fn();return}el.classList.add('out');setTimeout(function(){fn();el.classList.remove('out')},260)};
var bar=document.querySelector('.bar'),h=document.getElementById('topo'),c=document.getElementById('comprar');
if(bar){var vis=function(){var y=scrollY,hb=h.offsetTop+h.offsetHeight-80,cr=c.getBoundingClientRect();bar.classList.toggle('on',y>hb&&!(cr.top<innerHeight&&cr.bottom>0))};addEventListener('scroll',vis,{passive:true});vis()}
})();
"""

ATOS = [
 ('ABERT.','12/03/2009. Lote 07, quadra C, Jardim das Acácias, 360,00 m². Proprietária: Acácias Empreendimentos Imobiliários Ltda. Registro anterior: matrícula 9.310.'),
 ('R-1','14/05/2015. Compra e venda a João Carlos Souza, solteiro, motorista. Valor R$ 210.000,00.'),
 ('R-2','14/05/2015. Alienação fiduciária ao Banco Horizonte S.A., em garantia de R$ 168.000,00.'),
 ('AV-3','22/08/2017. Averbação de construção residencial com 72,50 m².'),
 ('AV-4','03/11/2021. Penhora em execução fiscal municipal, valor da causa R$ 6.412,30.'),
 ('AV-5','10/02/2022. O imóvel recebe o nº 77 da Rua das Paineiras.'),
 ('p. 3','<span class="il">████ ███████ ██ ████████ ██ ███ ████</span> (trecho ilegível na&nbsp;cópia)'),
]
JS_MAT = r"""
(function(){var L=[
{t:'Abertura',q:[['Data','12/03/2009'],['Imóvel','Lote 07, quadra C, 360,00 m²'],['Proprietária','Acácias Empreendimentos'],['Origem','Matrícula 9.310']],n:'É o ponto de partida, ainda não é a fotografia de hoje.',e:-1},
{t:'R-1 · compra e venda',q:[['Data','14/05/2015'],['Adquirente','João Carlos Souza'],['Estado civil','Solteiro, no registro'],['Valor','R$ 210.000,00']],n:'Transfere a propriedade. Confira se quem vende hoje é quem figura aqui e se o estado civil mudou depois.',e:-1},
{t:'R-2 · alienação fiduciária',q:[['Data','14/05/2015'],['Credor','Banco Horizonte S.A.'],['Garantia','R$ 168.000,00'],['Cancelamento','Não localizado']],n:'É ônus. Quitação contada pelo vendedor não é cancelamento lido na matrícula.',e:-1},
{t:'AV-3 · construção',q:[['Data','22/08/2017'],['Área','72,50 m² averbados']],n:'Se a casa hoje parece maior, a diferença não está no papel. É pendência a organizar.',e:1},
{t:'AV-4 · penhora',q:[['Data','03/11/2021'],['Origem','Execução fiscal municipal'],['Valor da causa','R$ 6.412,30'],['Cancelamento','Não localizado']],n:'Averbação também pode trazer ônus. Leia o que o ato fez, não só a letra. A pendência estava aqui, logo acima do último ato.',e:0},
{t:'AV-5 · numeração',q:[['Data','10/02/2022'],['Endereço','Rua das Paineiras, nº 77']],n:'Não é ônus. Só identifica o imóvel na rua. Quem lê só este ato não vê os dois ônus acima.',e:-1},
{t:'Página 3',q:[['Cópia','Trecho ilegível']],n:'O que não se lê não se presume. Peça uma cópia legível antes de seguir.',e:2}];
var bs=[].slice.call(document.querySelectorAll('.ato')),box=document.getElementById('leiC'),es=[].slice.call(document.querySelectorAll('.est li')),nt=document.getElementById('estN');
function show(i){bs.forEach(function(b,k){b.setAttribute('aria-selected',k===i?'true':'false');b.tabIndex=k===i?0:-1});var d=L[i];
troca(box,function(){box.innerHTML='<div class="t">'+d.t+'</div><dl>'+d.q.map(function(x){return '<dt>'+x[0]+'</dt><dd>'+x[1]+'</dd>'}).join('')+'</dl><p class="n">'+d.n+'</p>'});
es.forEach(function(li,k){li.classList.toggle('on',k===d.e)});nt.textContent=d.e<0?'Este ato não é uma das quatro pendências do exemplo.':'O estado acende na pendência ligada a este ato.'}
bs.forEach(function(b,i){b.addEventListener('click',function(){show(i)});b.addEventListener('keydown',function(ev){var k=ev.key==='ArrowDown'?1:ev.key==='ArrowUp'?-1:0;if(k){ev.preventDefault();var j=(i+k+bs.length)%bs.length;show(j);bs[j].focus()}})});
show(4)})();
"""
METODO = [
 ('L','Levantamento','antes de anunciar','Reunir o que importa logo na captação: os documentos e as certidões do imóvel e do vendedor.'),
 ('A','Análise','triagem · não é parecer','Ler a matrícula e as certidões numa triagem inicial. A IA ajuda a destrinchar, e você confere cada resposta.'),
 ('V','Viabilidade','a pendência, não o imóvel','Dar a cada pendência o seu estado: o que falta saber, o que falta confirmar, o que pede especialista e o que já está documentado.'),
 ('R','Regularização','se for preciso','As rotas de regularização e os modelos de pedido, com o caminho de cada pendência e o profissional ou órgão certo.'),
 ('A','Aprovação','e conferência final humana','Dossiê do imóvel, mensagem ao cliente e proposta do seu serviço. A validação final é sempre do profissional, antes de protocolar no cartório.'),
]
JS_MET = r"""
(function(){var D=%s,bs=[].slice.call(document.querySelectorAll('.lpl button')),v=document.getElementById('lpv');
function sel(i){bs.forEach(function(b,k){b.setAttribute('aria-selected',k===i?'true':'false');b.tabIndex=k===i?0:-1});var d=D[i];
troca(v,function(){v.innerHTML='<span class="rot"><b>'+d[0]+'</b> · etapa '+(i+1)+' de 5</span><h3>'+d[1]+'</h3><p>'+d[3]+'</p><span class="tg">'+d[2]+'</span>'})}
bs.forEach(function(b,i){b.addEventListener('click',function(){sel(i)});b.addEventListener('keydown',function(e){var k=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(k){e.preventDefault();var j=(i+k+5)%%5;sel(j);bs[j].focus()}})});sel(0)})();
""" % (str([list(m) for m in METODO]).replace("'", '"'))

MODS = [
 ('0','Comece aqui','Como o curso funciona, as regras e os limites do método.'),
 ('1','IA na prática','A IA no trabalho do corretor, cuidados com dados, a Biblioteca de Prompts e as fichas de cadastro.'),
 ('2','Fundamentos','Leitura da matrícula, estado civil e regimes de bens, e o Guia de Certidões.'),
 ('3','Os seis agentes','Monte seu Projeto LAVRA com os 6 agentes de leitura e faça o percurso completo num caso.'),
 ('4','Da pendência à providência','As 13 rotas de regularização, com modelos.'),
 ('5','Ferramentas de trabalho','Modelos de requerimento editáveis, diretório dos 27 estados, calculadora de custos e proposta de serviço.'),
 ('6','Dossiê e comunicação','O Dossiê do Imóvel editável e a conferência da entrega ao cliente.'),
 ('7','Caso integrado','A Casa das Paineiras, com 7 documentos, gabarito por agente e a oficina do fluxo completo.'),
]
REGRAS = [
 ('É um curso escrito.','Curso escrito com 8 áudios explicativos na voz da autora + quadros visuais interativos em todos os módulos (M0 a M7). Não há videoaulas gravadas nesta edição. Textos, PDFs, modelos editáveis e casos fictícios.'),
 ('Não é parecer jurídico.','O curso ensina a organizar e conferir. Ele não substitui advogado, engenheiro nem cartório, não dá fé pública a nenhum documento e não habilita para a intermediação imobiliária, que é só de quem tem CRECI.'),
 ('Não promete resultado.','Não garante aprovação, registro, prazo de cartório, venda nem renda.'),
 ('A IA é sua.','Os assistentes rodam na sua conta de ChatGPT. O curso não inclui conta nem assinatura de IA, e os recursos dependem do seu plano.'),
 ('As regras mudam por estado e por cartório.','O curso mostra onde conferir. A palavra final é sempre do cartório do imóvel.'),
 ('Casos fictícios.','Todos os documentos de treino são inventados. Nunca suba documento de cliente sem cuidado com os dados; o Módulo 1 ensina como.'),
 ('Suporte.','Dúvidas pelos comentários na área de membros da Hotmart, sem prazo garantido de resposta.'),
]
FAQ = [
 ('Preciso saber Direito para fazer o curso?','Não. O curso usa linguagem simples e explica os termos na primeira vez em que aparecem.'),
 ('Serve para advogado?','Sim, como roteiro de conferência. Os modelos marcados “uso por advogado” continuam sendo de assinatura do advogado.'),
 ('Serve para qualquer estado?','O método serve em qualquer estado. Normas e custos mudam; o Diretório dos 27 estados mostra onde procurar no seu.'),
 ('Preciso pagar alguma IA?','O curso não inclui assinatura de IA. Você monta os assistentes na conta que já usa; o que dá para fazer depende do seu plano.'),
 ('O LAVRA diz se o imóvel está aprovado?','Não. Cada pendência recebe um estado e um próximo passo. A decisão é humana.'),
 ('Por quanto tempo tenho acesso?','12 meses na área de membros da Hotmart.'),
 ('Tem vídeo?','Não há videoaulas gravadas nesta edição. É um curso escrito com 8 áudios explicativos na voz da autora + quadros visuais interativos em todos os módulos (M0 a M7).'),
 ('Como tiro dúvidas?','Pelos comentários na área de membros da Hotmart.'),
]
EST = [('◆','Penhora AV-4','avaliação especializada'),('◇','Três áreas diferentes','providência a confirmar'),('○','Página 3 ilegível','informação pendente'),('●','Protocolo no RI','providência documentada')]

def venda():
    h = head('Sistema LAVRA · LAVRA Essencial, curso escrito de documentação imobiliária','Curso escrito em 8 módulos para ler a matrícula e a documentação do imóvel com método.', '/', True)
    h += topo(True) + '<main>'
    # 01
    h += f'''<section class="blk hero" id="topo"><div class="in gut">{kick(1,'Abertura')}<div class="g"><div>
<h1 class="rv">A pendência mora num ato da&nbsp;matrícula. <em>Aprenda a&nbsp;encontrá-la.</em></h1>
<p class="sub rv">O LAVRA Essencial é um curso escrito, em 8&nbsp;módulos (0 a 7), que ensina corretores e advogados a levantar, analisar e organizar a documentação de um imóvel antes da venda. Com casos fictícios, modelos editáveis e instruções para montar seus assistentes de&nbsp;IA.</p>
<div class="preco rv"><span class="v num">R$ 297</span><span class="p">à vista (com opção de parcelamento no cartão pela Hotmart)</span></div>
<div class="acts rv">{bx('Quero o LAVRA Essencial',COMPRA)}{bx('Ver o método','#metodo',False)}</div>
<p class="lema rv">A IA prepara. Você confere. A decisão é&nbsp;humana.</p>
<div class="ass rv"><img src="{FOTO}" alt="Laura Beltrão" width="48" height="48"><span><b>Laura Beltrão</b> · Advogada (OAB/MG&nbsp;84.620) e corretora de imóveis · CRECI-MG nº&nbsp;13359</span></div></div>
<ul class="cov rv"><li><b class="num">8</b><span>módulos escritos, do 0 ao 7</span></li><li><b class="num">7</b><span>documentos do caso fictício</span></li><li><b class="num">6</b><span>agentes de leitura</span></li><li><b class="num">13</b><span>rotas de providência</span></li><li><b class="num">27</b><span>UFs no diretório</span></li><li><b class="num">4</b><span>estados da pendência</span></li></ul>
</div></div></section>'''
    # 02
    atos = ''.join(f'<button type="button" role="tab" class="ato" aria-selected="false" aria-controls="lei"><b>{a}</b><span>{t}</span></button>' for a,t in ATOS)
    est = ''.join(f'<li><span><span class="s" aria-hidden="true">{s}</span>{n}</span><small>{e}</small></li>' for s,n,e in EST)
    h += f'''<section class="blk alt" id="leitura"><div class="in gut">{kick(2,'A leitura na prática')}
<h2 class="rv">O negócio andando, o&nbsp;cliente animado e <em>um&nbsp;ato que ninguém leu.</em></h2>
<p class="sub rv">Quem olha só o último ato vê uma rua com número. A matrícula se lê inteira, de cima para baixo, na ordem em que cada ato foi lançado. Toque em cada ato e veja o que ele fez com o imóvel.</p>
<div class="mt rv" style="margin-top:44px"><div><div class="cab"><span>Matrícula 18.742 · Casa das Paineiras</span><span class="tag">Fictício · uso em treino</span></div>
<p class="insp-l"><span class="insp"><span aria-hidden="true">⌕</span> Clique para inspecionar</span></p><div class="atos" role="tablist" aria-label="Atos da matrícula 18.742" aria-orientation="vertical">{atos}</div></div>
<div class="lei" id="lei" role="tabpanel" aria-live="polite"><div class="fade" id="leiC"></div>
<div class="est"><span class="rot">4 pendências · 4 estados</span><ul>{est}</ul><p class="nota" id="estN"></p></div></div></div>
<p class="nota rv">Sem semáforo e sem veredito: o estado é da pendência, nunca do imóvel inteiro.</p>
</div></section>'''
    # 03
    tabs = ''.join(f'<button type="button" role="tab" aria-selected="false" aria-controls="lpv"><span class="l">{l}</span><span class="w">{n}</span><i aria-hidden="true"></i></button>' for l,n,_,_ in METODO)
    h += f'''<section class="blk" id="metodo"><div class="in gut">{kick(3,'O método L·A·V·R·A')}
<h2 class="rv">Cinco letras, do&nbsp;documento <em>à providência.</em></h2>
<div class="lp rv" style="margin-top:44px"><div class="lpl" role="tablist" aria-label="Etapas do método">{tabs}</div>
<div class="lpv fade" id="lpv" role="tabpanel" aria-live="polite"></div></div>
</div></section>'''
    # 04
    mods = ''.join(f'<li class="rv"><span class="m">Módulo {n}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for n,t,d in MODS)
    h += f'''<section class="blk alt" id="recebe"><div class="in gut">{kick(4,'O que você recebe')}
<h2 class="rv">Oito módulos escritos (Módulo 0 ao 7) e&nbsp;<em>um&nbsp;caso para treinar.</em></h2>
<p class="sub rv">Você lê e aplica os módulos escritos, pratica na Casa das Paineiras, um caso fictício, e sai com os modelos para usar no seu atendimento.</p>
<ul class="mods" style="margin-top:44px">{mods}</ul>
<p class="hon rv">Curso escrito com 8 áudios explicativos na voz da autora + quadros visuais interativos em todos os módulos (M0 a M7). Não há videoaulas gravadas nesta edição. Os assistentes rodam na sua própria conta de IA: o curso não inclui conta nem assinatura de IA.</p>
</div></section>'''
    # 05
    h += f'''<section class="blk" id="comprar"><div class="in gut">{kick(5,'Quem conduz e a oferta')}<div class="duo">
<div class="bio rv"><img src="{FOTO}" alt="Laura Beltrão" width="168" height="168">
<h2>A matrícula conta a história do&nbsp;imóvel. <em>Eu ensino você a&nbsp;ler.</em></h2>
<p>Eu sou a Laura Beltrão. Sou corretora de imóveis há mais de 30&nbsp;anos e advogada, especialista em Direito Imobiliário. O LAVRA une o olhar de quem vende ao olhar de quem conhece a lei, para você conduzir o negócio com mais cuidado e mais autoridade diante do cliente.</p>
<p class="cr">Advogada especialista em Direito Imobiliário (OAB/MG&nbsp;84.620) · Corretora de imóveis · CRECI-MG nº&nbsp;13359 · Autora do Sistema&nbsp;LAVRA</p></div>
<div class="of rv"><div class="pk"><span class="rot">LAVRA Essencial</span><span class="tag">Curso escrito</span></div>
<h3>Leia a matrícula inteira antes de o negócio andar.</h3>
<div class="pr num">R$ 297<small>à vista (com opção de parcelamento no cartão pela Hotmart)</small></div>
<ul><li>Oito módulos escritos (Módulo 0 ao 7), do primeiro ato ao Dossiê do Imóvel.</li><li>8 áudios explicativos na voz da autora + quadros visuais interativos em todos os módulos (M0 a M7).</li><li>Caso fictício Casa das Paineiras, com 7 documentos para treinar.</li><li>Instruções para montar os 6 agentes de leitura na sua conta de IA.</li><li>13 rotas de providência e diretório das 27 UFs.</li><li>Acesso por 12 meses na área de membros da Hotmart.</li><li>Garantia de 7 dias pela Hotmart.</li></ul>
{bx('Quero o LAVRA Essencial',COMPRA)}{PEND}
<p class="fine">Pagamento e entrega pela Hotmart. Curso escrito com áudios e quadros visuais, sem videoaulas gravadas.</p></div>
</div></div></section>'''
    # 06
    reg = ''.join(f'<li><span><b>{a}</b> {b}</span></li>' for a,b in REGRAS)
    faq = ''.join(f'<details><summary>{q}<span class="x" aria-hidden="true">+</span></summary><div class="dz"><div><p>{a}</p></div></div></details>' for q,a in FAQ)
    h += f'''<section class="blk alt" id="duvidas"><div class="in gut">{kick(6,'Antes de comprar e dúvidas')}<div class="dois">
<div><h2 class="rv">Antes de comprar, <em>leia&nbsp;isto.</em></h2><ol class="regras rv">{reg}</ol></div>
<div><h2 class="rv">Perguntas de quem <em>está chegando.</em></h2><div class="faq rv">{faq}</div>
<p class="gar rv"><b>Garantia de 7 dias.</b> Entre, leia, abra os modelos. Se não for para você, peça o reembolso em até 7 dias pela Hotmart, sem precisar explicar.</p></div></div>
<div class="fim rv"><h2>Documentação com alma é olhar cada papel <em>como se a casa fosse sua.</em></h2><p class="lema">A IA prepara. Você confere. A decisão é&nbsp;humana.</p>{bx('Quero o LAVRA Essencial · R$ 297 à vista',COMPRA)}</div>
</div></section></main>'''
    h += FOOT
    h += f'<div class="bar" aria-hidden="false"><span class="v num">R$ 297<small>à vista</small></span>{bx("Quero o LAVRA","#comprar")}</div>'
    h += f'<script>{JS_BASE}</script><script>{JS_MAT}</script><script>{JS_MET}</script>'
    h += r"""<script>(function(){var rm=matchMedia('(prefers-reduced-motion: reduce)').matches,h1=document.querySelector('h1'),em=h1&&h1.querySelector('em');
if(em){var txt=em.textContent;h1.setAttribute('aria-label',h1.textContent.replace(/\u00a0/g,' '));var k=0,o='<span class="sr">'+txt+'</span><span aria-hidden="true">';
txt.split(' ').forEach(function(w,wi){if(wi)o+=' ';o+='<span class="pw">';for(var c of w){o+='<span class="lt" style="--k:'+(k++)+'">'+c+'</span>'}o+='</span>'});
em.innerHTML=o+'</span>';if(!rm)h1.classList.add('t1')}
var v=document.getElementById('lpv');if(v&&!rm)new MutationObserver(function(){if(v.children.length){v.classList.remove('ok');void v.offsetWidth;v.classList.add('ok')}}).observe(v,{childList:true})})();</script>"""
    # sanfona suave: fechar com animação
    h += r'''<script>(function(){if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;[].forEach.call(document.querySelectorAll('details'),function(d){var s=d.querySelector('summary');s.addEventListener('click',function(e){if(d.open){e.preventDefault();d.querySelector('.dz').style.gridTemplateRows='0fr';d.classList.add('fx');setTimeout(function(){d.open=false;d.querySelector('.dz').style.gridTemplateRows=''},420)}else{d.open=true;e.preventDefault();var z=d.querySelector('.dz');z.style.gridTemplateRows='0fr';requestAnimationFrame(function(){requestAnimationFrame(function(){z.style.gridTemplateRows=''})})}})})})();</script>'''
    h += '</body></html>'
    return h

def captura():
    h = head('Sistema LAVRA · Matrícula de treino 18.742 grátis','Baixe grátis a Matrícula de treino 18.742 e o Checklist de certidões do Sistema L.A.V.R.A.', '/captura/')
    h += topo(False) + '<main>'
    h += f'''<section class="blk hero cap" id="topo"><div class="in gut"><div class="kick rot rv"><span><b>Grátis</b> · Material de treino</span><span>L·A·V·R·A · Documentação com alma</span></div><div class="g"><div>
<h1 class="rv">Leia uma matrícula de verdade, ato por ato, <em>antes do seu próximo cliente.</em></h1>
<p class="sub rv">Baixe grátis a Matrícula de treino 18.742 e o Checklist de certidões do Sistema L.A.V.R.A. Um caso fictício, montado para você treinar o olho sem arriscar nenhum negócio real.</p>
<ul class="rec rv"><li><b>Matrícula de treino 18.742</b>Uma matrícula fictícia, com registros (R) e averbações (Av), para você praticar a leitura do começo ao fim.</li><li><b>Checklist de certidões</b>O que pedir, de quem pedir e o que conferir em cada certidão antes de seguir com a venda.</li></ul>
<p class="sub rv"><b style="color:var(--ink)">Para quem é.</b> Para corretoras e corretores de imóveis, e para advogadas e advogados que começam a trabalhar com documentação imobiliária.</p>
<p class="sub rv">Pendência escondida na matrícula não aparece na visita. Aparece no cartório, quando o cliente já confiou em você.</p></div>
<form class="frm rv" id="frm" action="/api/isca" method="post" novalidate><span class="rot">Material de treino fictício · grátis</span>
<label>Nome<input type="text" name="nome" autocomplete="name" required></label>
<label>E-mail<input type="email" name="email" autocomplete="email" required></label>
<input class="hp" type="text" name="empresa" tabindex="-1" autocomplete="off" aria-hidden="true">
<label class="ok"><input type="checkbox" name="aceite" id="aceite"><span>Quero receber a Matrícula de treino 18.742, o Checklist de certidões e e-mails sobre o Sistema L.A.V.R.A. Li e concordo com a <a href="/privacidade/">Política de Privacidade</a>.</span></label>
<button class="bx ac" type="submit"><span>Quero meu material de treino</span><i aria-hidden="true"><b>→</b></i></button>
<p class="er" id="er" role="alert" aria-live="polite"></p><span class="pend">Pendente · envio do e-mail (Resend) ainda não ligado</span>
<p class="lgpd">Seus dados (nome e e-mail) são tratados por LUMEN DIGITAL LTDA, CNPJ 64.109.934/0001-49, só para enviar este material e conteúdos sobre o Sistema L.A.V.R.A. Não vendemos nem repassamos seus dados. Você pode sair da lista a qualquer momento pelo link no fim de cada e-mail, ou pedir acesso, correção ou exclusão dos seus dados em contato@sistemalavra.com.br. Detalhes na <a href="/privacidade/">Política de Privacidade</a>.</p></form>
</div></div></section></main>'''
    h += FOOT.replace('Curso oferecido','Conteúdo oferecido').replace('Não é parecer jurídico. Resultados','Material fictício, só para treino. O gabarito do caso faz parte do curso LAVRA Essencial. Não é parecer jurídico e não substitui a análise de advogado ou do cartório. Resultados')
    h += f'<script>{JS_BASE}</script>'
    h += r'''<script>(function(){var f=document.getElementById('frm'),c=document.getElementById('aceite'),b=f.querySelector('button');c.addEventListener('change',function(){if(c.checked)document.getElementById('er').textContent=''});f.addEventListener('submit',function(e){e.preventDefault();var er=document.getElementById('er'),n=f.nome,m=f.email;if(!n.value.trim()){er.textContent='Escreva seu nome.';n.focus();return}if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(m.value.trim())){er.textContent='Confira o e-mail: parece incompleto.';m.focus();return}if(!c.checked){er.textContent='Marque o aceite para receber o material.';c.focus();return}if(f.empresa.value){return}er.textContent='';b.disabled=true;fetch(f.action,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({nome:n.value.trim(),email:m.value.trim(),aceite:true})}).then(function(r){if(r.ok){location.href='/obrigado/'}else{throw 0}}).catch(function(){b.disabled=false;er.textContent='Não conseguimos enviar agora. Tente de novo em alguns minutos ou escreva para contato@sistemalavra.com.br.'})})})();</script>'''
    h += '</body></html>'
    return h

def obrigado():
    h = head('Pronto, seu material está a caminho · Sistema LAVRA','Seu material de treino do Sistema L.A.V.R.A. está a caminho do seu e-mail.')
    h += topo(False) + '<main>'
    h += f"""<section class="blk hero" id="topo"><div class="in gut"><div class="kick rot rv"><span><b>Pronto</b> · Isca gratuita</span><span>Matrícula 18.742</span></div><div class="obr">
<h1 class="rv">Pronto. Seu material está <em>a caminho do seu e-mail.</em></h1>
<p class="sub rv">Se não chegar em alguns minutos, olhe a caixa de promoções ou de spam.</p>
<p class="sub rv">Enquanto isso: abra a matrícula, leia ato por ato e marque tudo o que pede uma segunda olhada. É assim que o método começa.</p>
<div class="hon rv"><p><b>Quer ir além da matrícula de treino?</b> O LAVRA Essencial é o curso escrito completo, do Módulo 0 ao 7, com o método inteiro e os modelos editáveis. <b>R$ 297 à vista.</b></p>{bx('Conhecer o curso','/')}</div>
</div></div></section></main>"""
    h += FOOT + f'<script>{JS_BASE}</script></body></html>'
    return h

def md(path):
    out=[];inlist=False
    def inl(t):
        t=H.escape(t,quote=False)
        return re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t)
    for line in open(path,encoding='utf-8'):
        line=line.rstrip('\n')
        if line.startswith('- '):
            if not inlist: out.append('<ul>');inlist=True
            out.append('<li>'+inl(line[2:])+'</li>');continue
        if inlist: out.append('</ul>');inlist=False
        if not line.strip(): continue
        if line.startswith('# '): out.append('<h1>'+inl(line[2:])+'</h1>')
        elif line.startswith('## '): out.append('<h2>'+inl(line[3:])+'</h2>')
        elif line.startswith('### '): out.append('<h3>'+inl(line[4:])+'</h3>')
        else: out.append('<p>'+inl(line)+'</p>')
    if inlist: out.append('</ul>')
    return '\n'.join(out)

def legal(arq, titulo, path):
    h = head(titulo + ' · Sistema LAVRA', titulo + ' do curso LAVRA Essencial, oferecido por LUMEN DIGITAL LTDA.', path, True)
    h += topo(False) + f'<main><section class="blk hero" id="topo"><div class="in gut"><article class="leg">{md(os.path.join(LEGAL, arq))}</article></div></section></main>'
    h += FOOT + '</body></html>'
    return h

EXTRA = r"""<a class="wa" id="wa" href="https://wa.me/5531999616444?text=Ol%C3%A1!%20Tenho%20uma%20d%C3%BAvida%20sobre%20o%20LAVRA%20Essencial." target="_blank" rel="noopener" aria-label="Dúvidas antes de comprar? Fale no WhatsApp"><span class="ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 11.6a8.2 8.2 0 0 1-12.1 7.2L4 20l1.3-3.7A8.2 8.2 0 1 1 20 11.6Z"/><path d="M9 9.2c0 2.9 2.3 5.6 5.6 5.8l1-1.3-1.8-1-.8.8c-1-.4-1.9-1.3-2.3-2.3l.8-.8-1-1.8L9.2 9"/></svg></span><span class="tx"><small>WhatsApp</small><b>Dúvidas antes de comprar?</b></span></a>
<div class="ck" id="ck" role="dialog" aria-labelledby="ck-t" aria-describedby="ck-m" hidden><p class="t" id="ck-t">Cookies de anúncio só se você aceitar.</p>
<p class="m" id="ck-m" hidden>Podemos usar o pixel da Meta e a tag do Google Ads para medir o resultado dos nossos anúncios e mostrar o anúncio de novo a quem visitou o site. Se você aceitar, um identificador fica gravado no seu navegador, e o endereço IP, a página visitada, a ação feita na página e dados do navegador e do aparelho são enviados à Meta e ao Google, nos Estados Unidos. Se recusar, nada é carregado e o site funciona do mesmo jeito. Você pode mudar a escolha quando quiser no link “Cookies”, no fim da página. Detalhes na <a href="/privacidade/">Política de Privacidade</a>.</p>
<div class="bs"><button type="button" class="ok" id="ck-s">Aceitar</button><button type="button" id="ck-n">Recusar</button><button type="button" class="dt" id="ck-d" aria-expanded="false" aria-controls="ck-m">Detalhes</button></div></div>
<script>(function(){
/* IDs entram quando a Laura passar (pixel da Meta e tag do Google Ads do LAVRA). Vazios: nada é carregado. */
var META='',GADS='',K='lavra_cookies',on=false;
function le(){try{var v=JSON.parse(localStorage.getItem(K)||'null');return v&&v.escolha}catch(e){return null}}
function grava(e){try{localStorage.setItem(K,JSON.stringify({escolha:e,em:new Date().toISOString()}))}catch(x){}}
function sc(u){var s=document.createElement('script');s.async=true;s.src=u;document.head.appendChild(s)}
function liga(){if(on)return;on=true;
 if(META){var n=window.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};window._fbq=n;n.push=n;n.loaded=true;n.version='2.0';n.queue=[];fbq('set','autoConfig',false,META);fbq('init',META);fbq('track','PageView');sc('https://connect.facebook.net/en_US/fbevents.js')}
 if(GADS){window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};gtag('js',new Date());gtag('config',GADS);sc('https://www.googletagmanager.com/gtag/js?id='+GADS)}}
function desliga(){var d=location.hostname.replace(/^www\./,'');['_fbp','_fbc','_gcl_au','_gcl_aw'].forEach(function(c){['','; domain=.'+d].forEach(function(x){document.cookie=c+'=; Max-Age=0; path=/'+x})});if(window.fbq)fbq('consent','revoke');if(window.gtag)gtag('consent','update',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'})}
var a=document.getElementById('ck'),m=document.getElementById('ck-m'),d=document.getElementById('ck-d');
document.getElementById('ck-s').onclick=function(){grava('aceitou');a.hidden=true;liga()};
document.getElementById('ck-n').onclick=function(){grava('recusou');a.hidden=true;if(on)desliga()};
d.onclick=function(){var ab=m.hidden;m.hidden=!ab;d.setAttribute('aria-expanded',String(ab))};
[].forEach.call(document.querySelectorAll('[data-ck]'),function(b){b.onclick=function(){a.hidden=false;document.getElementById('ck-s').focus()}});
var e=le();if(e==='aceitou')liga();else if(!e)a.hidden=false;
document.addEventListener('focusin',function(v){if(v.target.matches('input,textarea'))document.body.classList.add('dig')});
document.addEventListener('focusout',function(){document.body.classList.remove('dig')});
})();</script>"""

PAGS = {'index.html': venda, 'captura/index.html': captura, 'obrigado/index.html': obrigado,
        'termos/index.html': lambda: legal('Termos-de-Uso-LAVRA.md','Termos de Uso','/termos/'),
        'privacidade/index.html': lambda: legal('Politica-de-Privacidade-LAVRA.md','Política de Privacidade','/privacidade/')}
for rel, fn in PAGS.items():
    dst = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(dst), exist_ok=True)
    open(dst, 'w').write(fn().replace('</body></html>', EXTRA + '</body></html>'))
print('ok')

# Google: só estas páginas podem ser indexadas. As outras seguem com noindex (aqui e no vercel.json).
NOINDEX = '<meta name="robots" content="noindex,nofollow">'
for rel in ('index.html', 'privacidade/index.html', 'termos/index.html'):
    dst = os.path.join(ROOT, rel); pag = open(dst).read()
    assert pag.count(NOINDEX) == 1, rel
    open(dst, 'w').write(pag.replace(NOINDEX, ''))

def nao_achei():
    h = head('Página não encontrada · Sistema LAVRA', 'Este endereço não existe no site do Sistema LAVRA.')
    # links a partir da raiz: a 404 aparece em qualquer endereço
    h += topo(False).replace('href="../"', 'href="/"').replace('href="#topo"', 'href="/"')
    h += f"""<main><section class="blk hero" id="topo"><div class="in gut"><div class="kick rot rv"><span><b>Erro 404</b> · Página não encontrada</span></div><div class="obr">
<h1 class="rv">Esta página <em>não foi localizada.</em></h1>
<p class="sub rv">O endereço pode ter mudado ou ter sido digitado com algum erro. Volte ao início para encontrar o que você procura.</p>
<div class="acts rv">{bx('Voltar ao início', '/')}{bx('Ver o método', '/#metodo', False)}</div>
</div></div></section></main>"""
    return h + FOOT + f'<script>{JS_BASE}</script>' + EXTRA + '</body></html>'

open(os.path.join(ROOT, '404.html'), 'w').write(nao_achei())

open(os.path.join(ROOT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'  <url><loc>{SITE}{p}</loc></url>\n' for p in ('/', '/termos/', '/privacidade/')) + '</urlset>\n')
