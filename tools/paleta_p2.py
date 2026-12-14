# Gera 3 prévias da paleta P2 ("Encontre na Bíblia", aprovada em 06/12) a partir da prévia leve.
import re, pathlib
base = pathlib.Path('previa-leve/index.html').read_text(encoding='utf-8')
P = dict(vclaro='#CFE8D5', folha='#3A6B4C', cprata='#CDD2D8', pclara='#DCDFE3', nevoa='#F4F5F6', grafite='#26292D')
comum = f'''
html,html[data-fundo=linho]{{--grafite:{P['grafite']}!important;--mute:#565B62!important;--texto2:#3B3F45!important;--cobalto:{P['grafite']}!important;--fio:{P['cprata']}!important;--menta:{P['vclaro']}!important;--menta2:{P['vclaro']}!important}}
h1 em,h2 em,.hero h1 em{{color:{P['folha']}!important}}
.marca-m{{color:{P['folha']}}}
.foto{{background:{P['vclaro']}}}
.btn.p:hover,.btn.p:focus-visible{{background:{P['folha']}!important;border-color:{P['folha']}!important}}
.caixa{{border-top-color:{P['folha']}!important}}
.inclui li::before{{background:{P['folha']}!important}}
footer{{background:{P['grafite']}!important;color:{P['cprata']}!important;border-top-color:#3B3F45!important}}
footer b{{color:{P['nevoa']}!important}}
.hero nav{{border-bottom-color:{P['folha']}!important}}
.hero .mat{{border-left-color:{P['folha']}!important}}
.js-tema{{display:none!important}}
'''
var = {
 'a': ('Névoa', f'''
html,html[data-fundo=linho]{{--vegetal:{P['nevoa']}!important;--branco:#FFFFFF!important}}
.prancheta,.est,[class*=cart]{{background:{P['vclaro']}!important}}
.comprar{{background:{P['grafite']}!important;color:{P['nevoa']}!important}}
.comprar .folha b,.comprar h2 em{{color:{P['vclaro']}!important}}
.caixa p.p b{{color:{P['nevoa']}!important}}
.comprar .btn.p{{background:{P['vclaro']}!important;border-color:{P['vclaro']}!important;color:{P['grafite']}!important}}
.comprar .btn.p>i{{border-left-color:rgba(38,41,45,.25)!important}}
.comprar .btn.p:hover{{background:{P['nevoa']}!important;border-color:{P['nevoa']}!important}}
.inclui li::before{{background:{P['vclaro']}!important}}
'''),
 'b': ('Verde claro', f'''
html,html[data-fundo=linho]{{--vegetal:{P['nevoa']}!important;--branco:#FFFFFF!important}}
main>section:nth-of-type(even),body>section:nth-of-type(even){{background:{P['vclaro']}!important}}
.comprar{{background:{P['vclaro']}!important;color:{P['grafite']}!important}}
.comprar .folha b{{color:{P['folha']}!important}}
.caixa p.p b{{color:{P['grafite']}!important}}
.comprar .btn.p{{background:{P['grafite']}!important;border-color:{P['grafite']}!important;color:{P['nevoa']}!important}}
.comprar .btn.p>i{{border-left-color:rgba(244,245,246,.3)!important}}
.comprar *{{color:{P['grafite']}!important}}
.comprar .btn.p,.comprar .btn.p *{{color:{P['nevoa']}!important}}
.comprar h2 em{{color:{P['folha']}!important}}
'''),
 'c': ('Prata', f'''
html,html[data-fundo=linho]{{--vegetal:{P['pclara']}!important;--branco:{P['nevoa']}!important}}
.hero{{background:{P['nevoa']}}}
.prancheta{{background:#FFFFFF!important}}
.comprar{{background:{P['grafite']}!important;color:{P['nevoa']}!important}}
.comprar .folha b,.comprar h2 em{{color:{P['vclaro']}!important}}
.caixa p.p b{{color:{P['nevoa']}!important}}
.comprar .btn.p{{background:{P['vclaro']}!important;border-color:{P['vclaro']}!important;color:{P['grafite']}!important}}
.comprar .btn.p>i{{border-left-color:rgba(38,41,45,.25)!important}}
.inclui li::before{{background:{P['vclaro']}!important}}
'''),
}
for k,(nome,css) in var.items():
    tag = f'<div style="position:fixed;top:8px;left:50%;transform:translateX(-50%);z-index:99;background:#B8226E;color:#fff;font:600 11px Archivo,sans-serif;letter-spacing:.08em;padding:4px 10px">PRÉVIA P2 · {k.upper()} · {nome.upper()}</div>'
    s = base.replace('</head>', f'<style id="p2">{comum}{css}</style></head>', 1).replace('<body', '<body', 1)
    s = re.sub(r'(<body[^>]*>)', r'\1'+tag, s, count=1)
    out = pathlib.Path(f'previa-p2/{k}/index.html'); out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(s, encoding='utf-8')
    print(k, nome, 'ok')
