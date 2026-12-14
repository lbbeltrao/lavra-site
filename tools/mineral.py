# Prévia: site inteiro do LAVRA (texto atual, sem mudança) no visual da página-teste
# prazosentinela.com.br/lavra/ ("Dark Editorial Mineral"). Gera previa-mineral/index.html.
import re, pathlib
s = pathlib.Path('index.html').read_text(encoding='utf-8')
css = '''
@font-face{font-family:"Bricolage Grotesque";src:url(fonts/bricolage-grotesque-latin-opsz-normal.woff2) format("woff2");font-weight:200 800;font-display:swap}
@font-face{font-family:"JetBrains Mono";src:url(fonts/jetbrains-mono-latin-400-normal.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"JetBrains Mono";src:url(fonts/jetbrains-mono-latin-500-normal.woff2) format("woff2");font-weight:500;font-display:swap}
html,html[data-fundo=linho],html[data-tema=escuro]{--vegetal:#0A0B0E!important;--branco:#1A1E27!important;--grafite:#F2F4F8!important;--mute:#9AA3B2!important;--texto2:#C9CED8!important;--fio:#282E3D!important;--cobalto:#4CE0E5!important;--menta:#14171E!important;--menta2:#14171E!important;--ouro:#4CE0E5!important;--disp:"Bricolage Grotesque",system-ui,sans-serif!important;--mono:"JetBrains Mono",ui-monospace,monospace!important;color-scheme:dark}
body{background:#0A0B0E!important;background-image:none!important;font-family:"Bricolage Grotesque",system-ui,sans-serif!important}
h1,h2,h3,.letra,[style*=Marcellus]{font-family:"Bricolage Grotesque",system-ui,sans-serif!important;letter-spacing:-.02em}
h1 em,h2 em{font-style:normal!important;color:#4CE0E5!important}
main>section:nth-of-type(even){background:#14171E}
.btn.p{background:#FF542E!important;border-color:#FF542E!important;color:#0A0B0E!important}
.btn.p *{color:#0A0B0E!important}
.btn.p:hover,.btn.p:focus-visible{background:#E9441F!important;border-color:#E9441F!important}
.comprar{background:#14171E!important;border-top:1px solid #282E3D}
footer{background:#07080A!important;border-top:1px solid #282E3D!important}
.js-tema{display:none!important}
'''
tag = '<div style="position:absolute;top:70px;right:10px;z-index:99;background:#B8226E;color:#fff;font:600 11px sans-serif;letter-spacing:.08em;padding:5px 10px">PRÉVIA · VISUAL DA PÁGINA-TESTE (MINERAL)</div>'
s = s.replace('<html lang="pt-BR" data-fundo="linho">','<html lang="pt-BR" data-fundo="linho" data-tema="escuro">',1)
s = s.replace('</head>', f'<style id="mineral">{css}</style></head>',1)
s = re.sub(r'(<body[^>]*>)', r'\1'+tag, s, count=1)
s = s.replace("setAttribute('data-tema',t)","setAttribute('data-tema','escuro')")
pathlib.Path('previa-mineral/index.html').write_text(s, encoding='utf-8'); print('ok')
