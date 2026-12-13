# Gera o site real do LAVRA a partir da prévia Folhas aprovada.
# Pontos pendentes ficam em CONFIG: preencha e rode de novo.
import re, html, os, json, shutil
CONFIG = {
  "checkout": "",        # link do checkout da Hotmart (pendente)
  "form_action": "/api/isca",  # função do site que grava no Resend (precisa das chaves na Vercel)
  "dominio": "",         # metodolavra.com.br ou sistemalavra.com.br (pendente)
  "indexar": False,      # só vira True no lançamento, com SIM da Laura
}
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "fonte", "page.html")
OUT = os.path.dirname(HERE)
LEGAL = os.path.join(HERE, "legal")

def md(path):
    out=[];inlist=False
    def inl(s):
        s=html.escape(s,quote=False)
        return re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s)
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

s = open(SRC, encoding='utf-8').read()
# 1. Só o fundo escolhido (Claro 3): tira as outras opções e a textura pesada
s = re.sub(r'html\[data-fundo=(papel|folha|claro1|claro2)\][^\n]*\n', '', s)
# Fundo linho #F7F5EF (pedido da Laura em 13/12 07:16, substitui o Claro 3)
s = s.replace('html[data-fundo=claro3]{', 'html[data-fundo=linho]{--vegetal:#F7F5EF;--branco:#FFFDF8;--fio:#DCD6C6;--menta2:#EFF7F2}\nhtml[data-fundo=claro3]{', 1)
s = s.replace('data-fundo="claro3"', 'data-fundo="linho"')
# 2. Cabeçalho: descrição, robots, ícone
fav = ('data:image/svg+xml,' + "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='-12 -12 152 162'%3E%3Crect x='-12' y='-12' width='152' height='162' rx='20' fill='%231A4331'/%3E%3Cg fill='none' stroke='%23F6F6F7' stroke-width='14' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M7 7 V119 Q7 131 19 131 H109 Q121 131 121 119 V56'/%3E%3C/g%3E%3C/svg%3E")
robots = '' if CONFIG["indexar"] else '<meta name="robots" content="noindex,nofollow">'
def head(title, desc):
    return (f'<title>{title}</title>\n<meta name="description" content="{desc}">{robots}'
            f'<link rel="icon" href="{fav}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta name="theme-color" content="#1A4331">')
DESC_V = "Curso escrito em 8 módulos (0 a 7) para corretores e advogados levantarem, analisarem e organizarem a documentação de um imóvel antes da venda. R$ 297 à vista."
DESC_C = "Baixe grátis a Matrícula de treino 18.742 e o Checklist de certidões do Sistema L.A.V.R.A."
# 3. Links da Política e dos Termos apontam para as páginas do próprio site
s = re.sub(r'https://claude\.ai/artifact/My4TEZVVV5ZQuCn9QbXRqa#privacidade', '/privacidade/', s)
s = re.sub(r'https://claude\.ai/artifact/My4TEZVVV5ZQuCn9QbXRqa#termos', '/termos/', s)
# 4. Nas vistas de captura e obrigado, a marca e o "Conhecer o curso" levam à página de venda
def fix_vistas(t):
    def f(m): return m.group(0).replace('href="#topo"', 'href="/"')
    return re.sub(r'<section class="vista".*?</section>', f, t, flags=re.S)
s = fix_vistas(s)
# 5. Botão de compra (Folha 11): checkout
pend = lambda txt: f'<span class="pend">PENDENTE · {txt}</span>'
caixa_old = '<a class="btn p" href="#comprar"><span>Quero o LAVRA Essencial</span><i aria-hidden="true"><b>→</b></i></a>\n<small>'
assert caixa_old in s
if CONFIG["checkout"]:
    s = s.replace(caixa_old, f'<a class="btn p" href="{CONFIG["checkout"]}" rel="noopener"><span>Quero o LAVRA Essencial</span><i aria-hidden="true"><b>→</b></i></a>\n<small>')
else:
    s = s.replace(caixa_old, caixa_old.replace('<small>', pend('link do checkout da Hotmart') + '\n<small>'))
# 6. Formulário: envio e ida para /obrigado/
s = s.replace("location.hash='obrigado'", "location.href='/obrigado/'")
prev = '<p class="previa">Prévia: este formulário ainda não envia nada.</p>'
assert prev in s
if CONFIG["form_action"]:
    s = s.replace('<form class="form" id="fcap" novalidate>', f'<form class="form" id="fcap" novalidate action="{CONFIG["form_action"]}" method="post">').replace(prev, '')
    ok_old = "er.textContent='';location.href='/obrigado/'"
    assert ok_old in s
    s = s.replace(ok_old, "er.textContent='';bt.disabled=true;fetch(f.action,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({nome:n.value.trim(),email:m.value.trim(),aceite:a.checked})}).then(function(r){if(r.ok){location.href='/obrigado/'}else{throw 0}}).catch(function(){bt.disabled=false;er.textContent='Não conseguimos enviar agora. Tente de novo em alguns minutos ou escreva para contato@sistemalavra.com.br.'})")
else:
    s = s.replace(prev, pend('ferramenta de e-mail da isca: o formulário ainda não envia'))
s = s.replace('</style>', '.pend{display:inline-block;margin:10px 0 0;padding:4px 8px;font:600 11px/1.3 var(--mono,monospace);letter-spacing:.04em;color:#fff;background:var(--revisao)}\n</style>', 1)
# 7. Rota: cada página abre na sua vista
def rota(t, vista, title, desc):
    t = re.sub(r'<title>.*?</title>', head(title, desc), t, count=1)
    if vista:
        t = t.replace("function ver(){var h=location.hash.slice(1)", f"function ver(){{var h=location.hash.slice(1)||'{vista}'")
        t = t.replace('<body>', f'<body class="vc vc-{vista}">', 1)
    return t
os.makedirs(OUT, exist_ok=True)
pages = {
  "index.html": rota(s, '', "Sistema LAVRA · LAVRA Essencial, curso escrito de documentação imobiliária", DESC_V),
  "captura/index.html": rota(s, 'captura', "Matrícula de treino 18.742 grátis · Sistema LAVRA", DESC_C),
  "obrigado/index.html": rota(s, 'obrigado', "Pronto, seu material está a caminho · Sistema LAVRA", DESC_C),
}
# 8. Termos e Política: páginas leves com o mesmo visual
style = re.search(r'<style>.*?</style>', s, re.S).group(0)
symbol = re.search(r'<svg width="0" height="0".*?</svg>', s, re.S).group(0)
footer = re.search(r'<footer>.*?</footer>', s, re.S).group(0)
leg_css = '<style>.leg{max-width:760px;margin:0 auto;padding:32px 24px 80px}.leg h1{font-size:clamp(28px,4vw,40px);margin:24px 0 8px}.leg h2{font-size:20px;margin:32px 0 8px}.leg h3{font-size:17px;margin:24px 0 6px}.leg p,.leg li{font-size:16px;line-height:1.65;color:var(--grafite)}.leg ul{padding-left:20px}.leg-top{max-width:760px;margin:0 auto;padding:24px 24px 0}</style>'
def legal(mdfile, title):
    body = md(os.path.join(LEGAL, mdfile))
    return (f'<!doctype html><html lang="pt-BR" data-fundo="linho"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'{head(title + " · Sistema LAVRA", title + " do curso LAVRA Essencial, oferecido por LUMEN DIGITAL LTDA.")}{style}{leg_css}</head><body>{symbol}'
            f'<div class="leg-top"><a class="marca" href="/" aria-label="Sistema LAVRA"><svg class="marca-m" aria-hidden="true"><use href="#marca"/></svg><span>Sistema <b>LAVRA</b></span></a></div>'
            f'<main class="leg">{body}</main>{footer}</body></html>')
pages["termos/index.html"] = legal("Termos-de-Uso-LAVRA.md", "Termos de Uso")
pages["privacidade/index.html"] = legal("Politica-de-Privacidade-LAVRA.md", "Política de Privacidade")
for p, t in pages.items():
    fp = os.path.join(OUT, p); os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, 'w', encoding='utf-8').write(t)
    print(p, len(t))
hdrs = [] if CONFIG["indexar"] else [{"source": "/(.*)", "headers": [{"key": "X-Robots-Tag", "value": "noindex, nofollow"}]}]
json.dump({"cleanUrls": True, "trailingSlash": True, "headers": hdrs}, open(os.path.join(OUT, "vercel.json"), 'w'), indent=2)
open(os.path.join(OUT, "robots.txt"), 'w').write("User-agent: *\nDisallow: /\n" if not CONFIG["indexar"] else "User-agent: *\nAllow: /\n")
