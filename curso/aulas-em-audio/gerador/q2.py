# -*- coding: utf-8 -*-
# Conteúdo visual dos quadros (v2, interativos). Um item por trecho falado, na mesma ordem.

def head(n, kick, h, sub=""):
    s = f'<p class="kick"><span class="tag">{n:02d}</span>{kick}</p><h2>{h}</h2>'
    if sub: s += f'<p class="sub2">{sub}</p>'
    return s

def flip(front_lbl, front, back_lbl, back, i):
    return (f'<button class="flip" type="button" aria-pressed="false" style="--d:{i}">'
            f'<span class="face f"><span class="lbl">{front_lbl}</span><span class="txt">{front}</span><span class="vire"><span aria-hidden="true">↻</span> Toque para virar</span></span>'
            f'<span class="face b"><span class="lbl">{back_lbl}</span><span class="txt">{back}</span><span class="volta-b"><span aria-hidden="true">↺</span> Voltar</span></span></button>')

def check(cid, itens):
    li = "".join(f'<li style="--d:{i}"><label><input type="checkbox" data-k="{cid}-{i}"><span class="box" aria-hidden="true"></span><span>{t}</span></label></li>' for i, t in enumerate(itens))
    return f'<div class="checklist" data-id="{cid}"><ul>{li}</ul><p class="cont-check"><span class="ok">0</span> de {len(itens)} marcados</p></div>'

LAVRA = [
 ("L","Levantamento","Registre o que chegou.","Abra o dossiê com objetivo, responsável e data. Dê um código a cada arquivo recebido e separe o que chegou, o que falta e o que está ilegível."),
 ("A","Análise","Localize a origem de cada achado.","Leia o documento inteiro. Para cada constatação, anote fonte, página e ato. O que a IA não leu fica como ilegível."),
 ("V","Viabilidade","Organize o próximo passo.","Separe o que foi conferido na fonte, o que depende de documento e o que pede avaliação de especialista. Prazo e custo desconhecidos ficam “a confirmar”."),
 ("R","Regularização","Acompanhe sem encerrar antes da hora.","Registre pedido, destinatário, data e responsável. Uma promessa de envio não substitui o documento conferido."),
 ("A","Aprovação","Conclua a conferência humana.","Use o checklist final e escreva o que foi examinado, o que segue desconhecido e qual providência vem a seguir. Não é a IA aprovando, nem garantia de cartório ou banco."),
]

def lavra_line():
    bt = "".join(f'<button type="button" class="lt" role="tab" aria-selected="false" data-i="{i}"><span class="ll">{a}</span><span class="lw">{b}</span></button>' for i,(a,b,_,_) in enumerate(LAVRA))
    pn = "".join(f'<div class="lp" data-i="{i}" hidden><p class="lp-k">{b} · na prática</p><h3>{c}</h3><p>{d}</p></div>' for i,(a,b,c,d) in enumerate(LAVRA))
    return f'<div class="lavra" data-auto="1"><p class="insp"><span aria-hidden="true">⌕</span> Clique para inspecionar cada letra</p><div class="trilho" role="tablist" aria-label="Etapas do método"><span class="fio-l" aria-hidden="true"><i></i></span>{bt}</div><div class="painel">{pn}</div></div>'

MODS = [("0","Comece aqui"),("1","IA na prática"),("2","Fundamentos"),("3","Os seis agentes"),("4","Da pendência à providência"),("5","Ferramentas de trabalho"),("6","Dossiê e comunicação"),("7","Caso integrado")]

def trilha():
    nm = dict(MODS)
    principal = ["1","2","3","7"]; consulta = ["4","5","6"]
    p = "".join(f'<button type="button" class="no" data-m="{m}" style="--d:{i}"><span class="nm">M{m}</span><span class="nt">{nm[m]}</span></button>' + ('<span class="ar" aria-hidden="true"></span>' if i < 3 else '') for i, m in enumerate(principal))
    c = "".join(f'<button type="button" class="no leve" data-m="{m}" style="--d:{i+4}"><span class="nm">M{m}</span><span class="nt">{nm[m]}</span></button>' for i, m in enumerate(consulta))
    return f'<div class="trilha2"><p class="rot">Trilha principal</p><div class="lin">{p}</div><p class="rot">De consulta, quando o caso pedir</p><div class="lin">{c}</div></div>'

def matricula():
    atos = [
      ("Abertura","Descrição do imóvel: lote, área e confrontações.","ok","Lido. Confira se a descrição bate com o imóvel que vai ser anunciado."),
      ("R-1","Compra e venda: o imóvel passa para João.","ok","Lido. Este ato diz quem passou a ser proprietário."),
      ("Av-2","Averbação do casamento de João.","al","Mudou o estado civil. Confira o regime de bens e leve a dúvida ao profissional responsável."),
      ("R-3","Hipoteca em favor de um banco.","al","Ônus. Procure, nos atos seguintes, se há averbação de cancelamento."),
      ("Av-4","Penhora em processo judicial.","al","Ônus. Em regra, só sai da matrícula por ordem do juiz do processo."),
    ]
    li = "".join(f'<li><button type="button" class="ato" data-t="{t}" aria-expanded="false" style="--d:{i}"><span class="cod">{c}</span><span class="dsc">{d}</span><span class="st" aria-hidden="true"></span></button><p class="alerta {t}" hidden>{"<b class=\"risco\">Risco</b> " if t=="al" else ""}{a}</p></li>' for i,(c,d,t,a) in enumerate(atos))
    return (f'<div class="mat"><div class="mat-top"><span class="selo-f">FICTÍCIO · USO EM TREINO</span><span class="mat-n">Matrícula nº 00.000</span></div><p class="insp"><span aria-hidden="true">⌕</span> Clique para inspecionar cada ato</p>'
            f'<ol class="atos">{li}</ol><p class="mat-placar">Atos lidos: <b class="lidos">0</b> de 5 · Alertas: <b class="alertas">0</b></p></div>')

def privacidade():
    dados = [("Nome","Maria A. Souza"),("CPF","123.456.789-00"),("Endereço","Rua das Flores, 10"),("Estado civil","casada")]
    li = "".join(f'<li><span class="pk">{k}</span><button type="button" class="tarja" aria-pressed="false" style="--d:{i}"><span class="tv">{v}</span><span class="tc">oculto</span></button></li>' for i,(k,v) in enumerate(dados))
    return (f'<div class="priv"><div class="doc-f"><span class="selo-f">FICTÍCIO · USO EM TREINO</span><ul>{li}</ul></div>'
            f'<p class="priv-dica">Toque nos dados que a IA não precisa ver para esta tarefa. <b class="nt2">0</b> de 4 ocultos.</p></div>')

CORTE = [("C","Contexto","Quem é você e qual é o caso. Ex.: corretora, venda de apartamento, caso fictício."),
         ("O","Objetivo","O que você quer receber. Ex.: a lista de documentos a pedir."),
         ("R","Recursos","O que você está enviando. Ex.: o relato transcrito da cliente."),
         ("T","Travas","O que a IA não pode fazer. Não inventar dados. Não dar prazo. Não dizer se a venda é segura."),
         ("E","Entrega","Como a resposta deve vir. Ex.: tabela com documento, motivo e de quem pedir.")]

def corte():
    bt = "".join(f'<button type="button" class="ct{" esc" if a=="T" else ""}" data-i="{i}" aria-pressed="false" style="--d:{i}"><span class="cl">{a}</span><span class="cw">{b}</span></button>' for i,(a,b,_) in enumerate(CORTE))
    pn = "".join(f'<p class="cp" data-i="{i}" hidden><b>{b}.</b> {c}</p>' for i,(a,b,c) in enumerate(CORTE))
    return f'<div class="corte2" data-auto="1"><p class="insp"><span aria-hidden="true">⌕</span> Clique para inspecionar cada letra</p><div class="cts">{bt}</div><div class="cps">{pn}</div></div>'

ERROS = [("Invenção","A IA preenche com um dado que não está no documento."),
         ("Relato que vira fato","O que o cliente disse aparece como se estivesse comprovado."),
         ("Omissão","Um ato ou uma página importante fica de fora da resposta."),
         ("Texto escondido","A IA obedece a uma instrução escrita dentro do documento."),
         ("Passar do limite","A IA conclui o que só o profissional pode concluir.")]

V0 = [
 f'''<div class="capa2"><p class="kick"><span class="tag">01</span>Módulo 0</p><h1 class="anim-t">Comece aqui</h1>
 <p class="sub">Como o curso funciona, para você não se perder.</p>
 <div class="chips2"><span class="chip2" style="--d:0">Curso escrito</span><span class="chip2" style="--d:1">8 áudios</span><span class="chip2" style="--d:2">Quadros interativos</span></div></div>''',
 head(2,"O nome","L·A·V·R·A","Toque em cada letra para ver a etapa na prática.") + lavra_line() + '<p class="nota">Documentação com alma.</p>',
 head(3,"Curso escrito e prático","O que você vai aprender") + '<ol class="cards3">' + "".join(f'<li class="card hov" style="--d:{i}"><span class="n-amb">{i+1:02d}</span><span>{t}</span></li>' for i,t in enumerate(["Organizar o que recebeu do cliente","Identificar o que falta","Preparar a próxima pergunta"])) + '</ol><p class="nota">Primeiro num caso fictício. Depois, no seu trabalho.</p>',
 head(4,"Onde o curso vive","Dois lugares") + '<div class="dois2">' +
   '<div class="card hov lugar" style="--d:0"><span class="ic" aria-hidden="true">▤</span><h3>Na Hotmart</h3><p>Lições, modelos, ferramentas, o caso fictício e os downloads.</p></div>' +
   '<div class="card hov lugar" style="--d:1"><span class="ic" aria-hidden="true">◆</span><h3>No seu Claude</h3><p>Os seis agentes do LAVRA, num Projeto que você monta no Módulo 3.</p></div></div>' +
   '<p class="aviso-amb"><span class="selo">Aviso</span>O curso não inclui conta nem assinatura do Claude ou de outra ferramenta de IA.</p>',
 head(5,"A ordem recomendada","Siga esta trilha","Toque em um módulo para ver o nome.") + trilha(),
 head(6,"O caso que te acompanha","Casa das Paineiras") + '<div class="caso2">' +
   '<div class="kpi" style="--d:0"><span class="kn" data-to="7">0</span><span class="kl">documentos</span></div>' +
   '<div class="kpi" style="--d:1"><span class="kn" data-to="4">0</span><span class="kl">módulos: 1, 2, 3 e 7</span></div>' +
   '<div class="pilha" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div></div>' +
   '<p class="nota">Caso fictício, com alguns problemas escondidos. Uso em treino.</p>',
 head(7,"As quatro regras","Guarde bem","Toque em cada cartão para ver como fica na prática.") + '<div class="flips">' +
   flip("Regra 1","Documento é fonte a conferir. Relato é informação a confirmar.","Na prática","O cliente disse? Anote como relato e peça o documento.",0) +
   flip("Regra 2","A IA organiza, você confere.","Na prática","Nada vai para o cliente sem a sua leitura.",1) +
   flip("Regra 3","Cada achado leva a uma providência.","Na prática","Ou ao profissional certo, quando passar do seu papel.",2) +
   flip("Regra 4","Dados do cliente são do cliente.","Na prática","Treine com material fictício. Nunca com documento real.",3) + '</div>',
 head(8,"Para ficar claro","Combinado antes de começar","Marque o que você já entendeu.") +
   check("m0", ["O curso não substitui advogado, engenheiro nem cartório.","Não garante aprovação, registro ou prazo.","Não habilita para a intermediação, que é só de quem tem inscrição no Conselho Regional de Corretores de Imóveis.","Dúvidas vão nos comentários da aula, na Hotmart."]) +
   '<a class="btn-p" href="#" data-acao="fim">Começar pelo Módulo 1 <span aria-hidden="true">→</span></a>',
]

V1 = [
 f'''<div class="capa2"><p class="kick"><span class="tag">01</span>Módulo 1</p><h1 class="anim-t">IA na prática</h1>
 <p class="sub">Com segurança e com conferência. Oito lições curtas e três conquistas.</p>
 <div class="chips2"><span class="chip2" style="--d:0">① Organizar o relato</span><span class="chip2" style="--d:1">② Encontrar um erro</span><span class="chip2" style="--d:2">③ Saber o próximo passo</span></div></div>''',
 head(2,"Lição 1","Do áudio à lista de documentos","O cliente fala. Você transforma em pedido. Toque para virar.") + '<div class="flips">' +
   flip("O que o corretor ouve","“O vendedor é solteiro.”","O que o documento precisa mostrar","O estado civil comprovado na certidão de nascimento ou de casamento.",0) +
   flip("O que o corretor ouve","“O imóvel está quitado.”","O que o documento precisa mostrar","A matrícula atualizada, sem hipoteca ou alienação fiduciária ainda ativa.",1) +
   flip("O que o corretor ouve","“Não tem nada pendente.”","O que o documento precisa mostrar","As certidões do vendedor e do imóvel, lidas e conferidas por você.",2) +
   '</div><p class="destaque2"><span class="selo">10 min</span>Primeira vitória do curso.</p>',
 head(3,"Lição 2","Prepare as ferramentas","Nome, CPF, endereço e estado civil são dados pessoais protegidos pela Lei Geral de Proteção de Dados.") + privacidade() + '<p class="destaque2"><span class="selo">Regra</span>Revise a privacidade. Mande só o necessário.</p>',
 head(4,"Lição 3","O método CORTE","Toque em cada letra. As Travas são o seu escudo.") + corte(),
 head(5,"Lição 4 · regra de ouro","Enviar não prova que a IA leu","Toque em cada ato. Verde: lido. Terracota: risco para conferir.") + matricula(),
 head(6,"Lições 5 e 6","As ferramentas") + '<div class="ferr2">' +
   '<div class="card hov" style="--d:0"><h3>ChatGPT e Claude</h3><p>Comparados lado a lado.</p></div>' +
   '<div class="card hov" style="--d:1"><h3>NotebookLM</h3><p>Para estudar com a fonte na mão.</p></div>' +
   '<div class="card hov" style="--d:2"><h3>Voz e Gemini</h3><p>Opcionais.</p></div>' +
   '<div class="card hov destaque-c" style="--d:3"><span class="selo">No LAVRA</span><h3>Projetos do Claude</h3><p>É onde você vai trabalhar com os seis agentes.</p></div></div>',
 head(7,"Lição 7 · a mais importante","Os cinco tipos de erro","A IA escreve com a mesma segurança quando acerta e quando erra.") + '<div class="flips f5">' +
   "".join(flip(f"Erro {i+1}", a, "Como aparece", b, i) for i,(a,b) in enumerate(ERROS)) + '</div>',
 head(8,"Lição 8","Por que um método","Antes de mandar um documento para a IA, confira:") +
   check("m1", ["Estou usando o caso Casa das Paineiras, não documento real de cliente.","Escrevi as Travas do pedido.","Perguntei e conferi página por página.","Pedi a fonte de cada achado."]) +
   '<p class="nota">O seu valor não está em usar IA. Está em saber conferir.</p><a class="btn-p" href="#" data-acao="fim">Seguir para o Módulo 2 <span aria-hidden="true">→</span></a>',
]
