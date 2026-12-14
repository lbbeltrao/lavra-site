# Prévia: site real com o topo "Varredura" (previa-dark/1, escolhido pela Laura em 14/12).
# Mantém o menu do site (busca, Entrar). O resto da página recebe as mesmas cores escuras, provisório.
import re, sys, pathlib
sys.path.insert(0,'previa-dark')
src = pathlib.Path('previa-dark/gera.py').read_text(encoding='utf-8')
ns = {}; exec(src.split('# ---------- 2')[0].replace("open('1/index.html','w').write","_=(lambda *a:0)"), ns)
from _head import TXT
css1, mat1, js1 = ns['css1'], ns['mat1'], ns['js1']
base = pathlib.Path('previa-dark/base.css').read_text(encoding='utf-8')
# pega só as regras do topo do base.css, sem html/body/nav/tag
keep = [r for r in re.findall(r'[^{}]+\{[^{}]*\}', base.split('@media')[0]) if not r.strip().startswith(('*','html','.tag-previa','nav','.marca',':root'))]
vx = lambda c: re.sub(r'\.(rot|lead|preco|acoes|btn|lema|autora|mat|cab|atos|scan|rod|est|c|d|p|s|on|hero)\b', r'.vx-\1', c)
css_topo = ':root{--bg:#0A0B0E;--bg2:#14171E;--card:#1A1E27;--borda:#282E3D;--cta:#FF542E;--cob:#1B64FF;--cia:#4CE0E5;--txt:#F2F4F8;--mute:#9AA3B2}' + \
  vx(''.join('.vx '+r.strip() for r in keep)) + vx(css1.replace('.hero{','.vx-hero{')) + \
  '.vx h1{font:400 clamp(34px,4.4vw,62px)/1.06 Marcellus,serif;letter-spacing:-.01em;margin:22px 0 20px;color:var(--txt)}.vx h1 em{font-style:normal;color:var(--cia)}' + \
  '.vx{font:400 16px/1.6 Archivo,system-ui,sans-serif;color:var(--txt)}.vx .vx-lead{line-height:1.6!important;font-size:17px}.vx ul{padding:0!important;margin-left:0!important}.vx li{margin:0}.vx li::before{content:none}.vx .vx-est li{padding-left:18px!important}' + \
  '@media (max-width:760px){.vx .vx-preco b{font-size:34px}.vx .vx-btn{width:100%;justify-content:center}}'

# Limpeza (régua + anti-genérico, 14/12): mesmas margens do menu, um painel só, menos fios, primeira dobra cabe em 900 px
css_topo += ('.vx .vx-hero{padding:56px max(16px,calc((100% - 1240px)/2)) 64px!important;gap:64px!important}'
 '.vx .vx-painel{border:1px solid var(--borda);border-radius:6px;background:var(--card);overflow:hidden}'
 '.vx .vx-mat{border:0!important;border-radius:0!important;background:none!important}'
 '.vx .vx-est{border:0!important;border-top:1px solid var(--borda)!important;border-radius:0!important;margin-top:0!important;background:none!important}'
 '.vx h1{margin:18px 0 16px!important}'
 '.vx .vx-preco{margin:22px 0 0!important}.vx .vx-acoes{margin-top:18px!important}'
 '.vx .vx-lema{margin-top:20px!important}'
 '.vx .vx-autora{margin-top:10px!important;padding-top:0!important;border-top:0!important}'
 '@media (max-width:900px){.vx .vx-hero{padding:32px 16px 48px!important;gap:40px!important}}')
html = lambda h: re.sub(r'class="([^"]+)"', lambda m: 'class="'+' '.join('vx-'+c if c in {'rot','lead','preco','acoes','btn','lema','autora','mat','cab','atos','scan','rod','est','c','d','p','s'} else c for c in m.group(1).split())+'"', h)
txt = TXT.replace('href="#">Quero','href="#comprar">Quero').replace('href="#">Ver','href="#metodo">Ver')
topo_body = f'<div class="vx"><main class="vx-hero">{html("<div>"+txt+"</div>")}{html(mat1).replace("<div><div class=\"vx-mat\">","<div class=\"vx-painel\"><div class=\"vx-mat\">",1)}</main></div>'
js = js1.replace("'.atos li'","'.vx-atos li'").replace("'.est li'","'.vx-est li'").replace("'on'","'vx-on'")
s = pathlib.Path('index.html').read_text(encoding='utf-8')
i = s.find('<header class="hero"'); j = s.find('</header>', i)
h = s[i:j]; a = h.find('<nav'); b = h.find('</nav>')+6
nav = h[a:b]
novo = f'<header class="hero hx" id="topo"><div class="w">{nav}</div>{topo_body}'
s = s[:i] + novo + s[j:]
dark = '''
html,html[data-fundo=linho],html[data-tema=escuro]{--vegetal:#0A0B0E!important;--branco:#1A1E27!important;--grafite:#F2F4F8!important;--mute:#9AA3B2!important;--texto2:#C9CED8!important;--fio:#282E3D!important;--cobalto:#4CE0E5!important;--menta:#14171E!important;--menta2:#14171E!important;--ouro:#4CE0E5!important;--revisao:#9AA3B2!important;color-scheme:dark}
body{background:#0A0B0E!important;background-image:none!important}
.hx{background:radial-gradient(900px 500px at 85% 10%,rgba(27,100,255,.14),transparent 60%),#0A0B0E!important;min-height:0!important;padding-bottom:0!important}
.hx nav{border-bottom:1px solid #282E3D!important}
h1 em,h2 em{color:#4CE0E5!important}
main>section:nth-of-type(even){background:#14171E}
.btn.p{background:#FF542E!important;border-color:#FF542E!important;color:#0A0B0E!important}.btn.p *{color:#0A0B0E!important}
.comprar{background:#14171E!important}footer{background:#07080A!important;border-top:1px solid #282E3D!important}
.js-tema{display:none!important}
'''
s = s.replace('<html lang="pt-BR" data-fundo="linho">','<html lang="pt-BR" data-fundo="linho" data-tema="escuro">',1)
s = s.replace("setAttribute('data-tema',t)","setAttribute('data-tema','escuro')")
s = s.replace('family=Marcellus&','family=Marcellus&family=Archivo:wght@400;600;700&family=JetBrains+Mono:wght@400;600&',1)
s = s.replace('</head>', f'<style id="escuro">{dark}{css_topo}</style></head>',1)
s = s.replace('</body>', js+'</body>',1)
out = pathlib.Path('previa-topo-escuro/index.html'); out.parent.mkdir(exist_ok=True); out.write_text(s, encoding='utf-8'); print('ok', len(s))
