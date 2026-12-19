# Prévia: paleta "Interface do Chrome limpa" + verde-limão nos botões pequenos (pedido da Laura, 14/12).
# Base: previa-leve (tipografia leve). Texto sem mudança. Gera previa-chrome/index.html.
import re, pathlib
s = pathlib.Path('previa-leve/index.html').read_text(encoding='utf-8')
C = dict(f1='#F5F7FA', f2='#CCD3DD', f3='#9AA4B8', f4='#3C4250', f5='#10131A', lima='#C6F432', lima2='#B4E01E')
css = f'''
html,html[data-fundo=linho]{{--vegetal:{C['f1']}!important;--branco:#FFFFFF!important;--grafite:{C['f5']}!important;--mute:{C['f4']}!important;--texto2:{C['f4']}!important;--fio:{C['f2']}!important;--cobalto:{C['f5']}!important;--menta:#E9EDF2!important;--menta2:#E9EDF2!important;--ouro:{C['f3']}!important;--revisao:{C['f4']}!important}}
body{{background:{C['f1']}!important;background-image:none!important}}
h1 em,h2 em{{font-style:normal!important;color:{C['f5']}!important;background:linear-gradient(transparent 62%,{C['lima']} 62%,{C['lima']} 92%,transparent 92%);padding:0 .06em}}
main>section:nth-of-type(even){{background:#EDF0F4}}
.prancheta,.est,[class*=cart]{{background:#FFFFFF!important;border-color:{C['f2']}!important}}
.hero nav{{border-bottom-color:{C['f2']}!important}}
.hero .mat{{border-left-color:{C['f3']}!important}}
.btn.p{{background:{C['f5']}!important;border-color:{C['f5']}!important;color:#FFFFFF!important}}
.btn.p:hover,.btn.p:focus-visible{{background:{C['f4']}!important;border-color:{C['f4']}!important}}
/* verde-limão só nos botões pequenos */
.btn.s,.entrar,.mini,.ic.js-busca{{background:{C['lima']}!important;border-color:{C['lima']}!important;color:{C['f5']}!important}}
.btn.s *,.entrar *,.mini *{{color:{C['f5']}!important}}
.btn.s:hover,.entrar:hover,.mini:hover,.ic.js-busca:hover{{background:{C['lima2']}!important;border-color:{C['lima2']}!important}}
.comprar{{background:{C['f5']}!important;color:{C['f1']}!important}}
.comprar h2,.comprar h2 *{{color:{C['f1']}!important}}
.comprar h2 em{{color:{C['lima']}!important;background:none!important}}
.comprar .btn.p{{background:{C['lima']}!important;border-color:{C['lima']}!important;color:{C['f5']}!important}}
.comprar .btn.p *{{color:{C['f5']}!important}}
.comprar .btn.p:hover{{background:{C['lima2']}!important}}
.inclui li::before{{background:{C['lima']}!important}}
.caixa p.p b{{color:#FFFFFF!important}}
footer{{background:{C['f5']}!important;color:{C['f2']}!important;border-top-color:{C['f4']}!important}}
footer b{{color:#FFFFFF!important}}
.js-tema{{display:none!important}}
'''
VAR_B = f'''
h1 em,h2 em{{color:{C['f4']}!important;background:none!important;text-decoration:underline;text-decoration-color:{C['lima2']};text-decoration-thickness:4px;text-underline-offset:.14em}}
main>section:nth-of-type(even){{background:#E6EAF0}}
.prancheta,.est,[class*=cart]{{background:{C['f1']}!important}}
.comprar{{background:{C['f2']}!important;color:{C['f5']}!important}}
.comprar *{{color:{C['f5']}!important}}
.comprar h2,.comprar h2 *{{color:{C['f5']}!important}}
.comprar h2 em{{color:{C['f4']}!important}}
.comprar .pend{{background:#B8226E!important;color:#fff!important}}
.inclui li::before{{background:{C['f5']}!important}}
.comprar .btn.p{{background:{C['f5']}!important;border-color:{C['f5']}!important}}
.comprar .btn.p,.comprar .btn.p *{{color:#FFFFFF!important}}
.caixa p.p b{{color:{C['f5']}!important}}
footer{{background:{C['f4']}!important}}
'''
tag = '<div style="position:absolute;top:70px;right:10px;z-index:99;background:#B8226E;color:#fff;font:600 11px Archivo,sans-serif;letter-spacing:.08em;padding:5px 10px">PRÉVIA · INTERFACE CHROME + LIMÃO</div>'
base = s
for k,(nome,extra) in {'a':('MARCA-TEXTO LIMÃO, INSCRIÇÃO ESCURA',''),'b':('CINZAS EM CAMADAS, SUBLINHADO LIMÃO',VAR_B)}.items():
    t = tag.replace('INTERFACE CHROME + LIMÃO', 'CHROME '+k.upper()+' · '+nome)
    x = base.replace('</head>', f'<style id="chrome">{css}{extra}</style></head>', 1)
    x = re.sub(r'(<body[^>]*>)', lambda m: m.group(1)+t, x, count=1)
    out = pathlib.Path(f'previa-chrome/{k}/index.html'); out.parent.mkdir(parents=True, exist_ok=True); out.write_text(x, encoding='utf-8'); print(k,'ok')
