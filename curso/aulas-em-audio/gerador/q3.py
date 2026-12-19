# -*- coding: utf-8 -*-
# Quadros M2 a M7 (padrão v4 · Pílula menta). Um quadro por trecho falado.
from q2 import head, flip, check, privacidade
from segs2 import M2 as S2

def tabs(itens, insp="Clique para inspecionar cada etapa", sm=False, rotulo="na prática"):
    n=len(itens); c=' sm' if sm else ''
    bt="".join(f'<button type="button" class="lt" role="tab" aria-selected="false" data-i="{i}"><span class="ll{c}">{a}</span><span class="lw">{b}</span></button>' for i,(a,b,_,_) in enumerate(itens))
    pn="".join(f'<div class="lp" data-i="{i}" hidden><p class="lp-k">{b} · {rotulo}</p><h3>{h}</h3><p>{d}</p></div>' for i,(a,b,h,d) in enumerate(itens))
    return f'<div class="lavra" data-auto="1"><p class="insp"><span aria-hidden="true">⌕</span> {insp}</p><div class="trilho" role="tablist" style="--n:{n}"><span class="fio-l" aria-hidden="true"><i></i></span>{bt}</div><div class="painel">{pn}</div></div>'

def capa(mod, tit, sub, chips):
    ch="".join(f'<span class="chip2" style="--d:{i}">{c}</span>' for i,c in enumerate(chips))
    return f'<div class="capa2"><p class="kick"><span class="tag">01</span>{mod}</p><h1 class="anim-t">{tit}</h1><p class="sub">{sub}</p><div class="chips2">{ch}</div></div>'

def cards(itens):
    return '<ol class="cards3">'+"".join(f'<li class="card hov" style="--d:{i}"><span class="n-amb">{i+1:02d}</span><span>{t}</span></li>' for i,t in enumerate(itens))+'</ol>'

def dois(a,b):
    return '<div class="dois2">'+"".join(f'<div class="card hov lugar" style="--d:{i}"><span class="ic" aria-hidden="true">{ic}</span><h3>{h}</h3><p>{p}</p></div>' for i,(ic,h,p) in enumerate([a,b]))+'</div>'

def flips(lst):
    return '<div class="flips">'+"".join(flip(a,b,c,d,i) for i,(a,b,c,d) in enumerate(lst))+'</div>'

def btn(t): return f'<a class="btn-p" href="#" data-acao="fim">{t} <span aria-hidden="true">→</span></a>'
def aviso(selo,t): return f'<p class="aviso-amb"><span class="selo">{selo}</span>{t}</p>'
def nota(t): return f'<p class="nota">{t}</p>'
def kpi(n,l,i=0): return f'<div class="kpi" style="--d:{i}"><span class="kn" data-to="{n}">0</span><span class="kl">{l}</span></div>'

# Matrícula sincronizada com a voz (fictícia). Frações dentro do trecho 3 do M2,
# calculadas pela posição das palavras no texto falado.
def _fr(txt, trecho):
    return round(txt.index(trecho)/len(txt), 3)

def matricula_sync():
    t=S2[2][1]
    f_cab=_fr(t,"primeiro o cabeçalho"); f_atos=_fr(t,"Depois cada ato"); f_onus=_fr(t,"um ônus registrado"); f_canc=_fr(t,"averbação posterior")
    passo=(f_onus-f_atos)/3
    atos=[
      # (cod, desc, tipo, alerta, at, extra-attrs)
      ("Cabeçalho","Imóvel: lote 12, quadra 4, com área e confrontações. Proprietário: Ana.","ok","Lido. Confira se a descrição bate com o imóvel que vai ser anunciado.",f_cab,""),
      ("R-1","Compra e venda: o imóvel passa de Ana para João, solteiro.","al","<b class=\"risco\">Estado civil</b> “Solteiro” é o que constava na data do ato. Confira se continua igual hoje.",f_atos,' data-c="R1"'),
      ("R-2","Hipoteca em favor de um banco.","al","<b class=\"risco\">Ônus ativo</b> Até aqui, nenhum ato cancela esta hipoteca.",f_atos+passo,' data-c="R2" data-antes="&lt;b class=&quot;risco&quot;&gt;Ônus ativo&lt;/b&gt; Até aqui, nenhum ato cancela esta hipoteca." data-depois="Lido. Cancelada pela averbação Av-4."'),
      ("Av-3","Averbação do casamento de João.","al","<b class=\"risco\">Estado civil</b> Mudou depois do R-1. Confira o regime de bens e leve a dúvida ao profissional.",f_atos+2*passo,""),
      ("Av-4","Cancelamento da hipoteca do R-2.","ok","Lido. <b>Cancelamento por averbação posterior</b>: o ônus do R-2 deixa de valer.",f_canc,' data-cancela="R2"'),
    ]
    li="".join(f'<li><button type="button" class="ato" data-t="{tp}" data-at="{at:.3f}"{ex} aria-expanded="false" style="--d:{i}"><span class="cod">{c}</span><span class="dsc">{d}</span><span class="st" aria-hidden="true"></span></button><p class="alerta {tp}" hidden>{a}</p></li>' for i,(c,d,tp,a,at,ex) in enumerate(atos))
    return (f'<div class="mat sync"><div class="mat-top"><span class="selo-f">FICTÍCIO · USO EM TREINO</span><span class="mat-n">Matrícula nº 00.000</span></div><p class="insp"><span aria-hidden="true">⌕</span> Ouça: os atos acendem na ordem da voz. Ou clique para inspecionar cada ato</p>'
            f'<ol class="atos">{li}</ol><p class="mat-placar">Atos lidos: <b class="lidos">0</b> de 5 · Alertas: <b class="alertas">0</b></p></div>')

def comparativo():
    m=["O imóvel: descrição, área e confrontações","Quem é o proprietário","Registros (R) e averbações (Av), na ordem","Ônus e os cancelamentos averbados"]
    c=["Ações judiciais contra as pessoas","Dívidas e protestos","A situação atual das pessoas, como o estado civil de hoje"]
    return ('<div class="comp">'
      f'<div class="card hov" style="--d:0"><h3><span class="ic" aria-hidden="true">▤</span>O que aparece na matrícula</h3><ul>'+"".join(f'<li>{x}</li>' for x in m)+'</ul></div>'
      f'<div class="card hov" style="--d:1"><h3><span class="ic" aria-hidden="true">◇</span>O que só aparece nas certidões</h3><ul>'+"".join(f'<li>{x}</li>' for x in c)+'</ul></div></div>')

V2=[
 capa("Módulo 2","Fundamentos","A base do método. Sem ela, você não sabe se a IA acertou.",["11 aulas","Comece sem IA","Leitura de matrícula"]),
 head(2,"Aulas 1 a 5","O vocabulário do dia a dia","Toque em cada cartão para ver o significado.")+flips([
   ("Termo","Matrícula","O que é","A ficha do imóvel no Registro de Imóveis, onde cada ato é lançado com letra e número."),
   ("Termo","Transcrição","O que é","O registro do sistema antigo, de antes da matrícula. Ainda aparece em imóveis com histórico longo."),
   ("Termo","Contrato × registro","A diferença","O contrato é o combinado entre as partes. O registro é o ato lançado na matrícula.")]),
 head(3,"Lendo a matrícula","Registro ou averbação?","Cabeçalho primeiro. Depois cada ato, na ordem.")+'<div class="pil-ra"><span><b>R</b> Registro: muda o dono ou cria um ônus</span><span><b>Av</b> Averbação: atualiza, altera ou encerra</span></div>'+matricula_sync(),
 head(4,"Matrícula e certidões","O que a matrícula não mostra","Uma completa a outra. Por isso andam juntas.")+comparativo(),
 head(5,"Aulas 6 a 8","Estado civil e união estável","Anote em três campos separados.")+cards(["Estado civil","Situação familiar","Regime de bens"])+flips([
   ("Na captação você ouve","“A casa está no nome dele, mas a gente mora junto há anos.”","O que fazer","Pergunte sobre união estável, mesmo quando a matrícula diz solteiro.")]),
 head(6,"Aula 9","Quem participa do ato","Uma tabela de papéis. Exemplo fictício.")+'<span class="selo-f">FICTÍCIO · USO EM TREINO</span><table class="tab-p"><thead><tr><th>Pessoa</th><th>Papel</th><th>Fonte</th><th>O que falta</th></tr></thead><tbody><tr><td>Marta</td><td>Oferece o imóvel</td><td>Relato</td><td>Saber se é titular</td></tr><tr><td>João</td><td>Titular</td><td>Matrícula</td><td>Certidão de estado civil atualizada</td></tr></tbody></table>'+nota("Quem oferece o imóvel nem sempre é quem é titular."),
 head(7,"Aulas 10 e 11","Contrato, título e registro","Toque em cada etapa.")+tabs([
   ("1","Contrato","É o combinado.","Identifique se ele transfere, promete ou só permite usar. Compare as partes com a matrícula."),
   ("2","Título","É a forma.","É o documento que pode ser levado ao Registro de Imóveis."),
   ("3","Registro","É o ato na matrícula.","A providência só termina com a certidão atualizada em mãos.")],insp="Clique para inspecionar cada etapa",rotulo="o que é"),
 head(8,"Em cada aula","Dois quadros para usar","Marque quando tiver lido os dois.")+check("m2",["Li o quadro “O que levar para a prática”.","Li o quadro “Quando chamar um profissional”.","Entendi: eu monto o levantamento, quem decide é o profissional."])+btn("Seguir para o Módulo 3"),
]

AG=[("L1","Levantamento","Separa relato de documento.","Lista o que o cliente contou, o que chegou e o que ainda falta."),
    ("A1","Matrícula","Lê ato por ato.","Cada ato com o seu número, e o que ele mostra."),
    ("A2","Certidões","Organiza por pessoa e por órgão.","Mostra o que foi recebido e o que segue em aberto."),
    ("A3","Contrato","Compara com os outros documentos.","Partes, imóvel e valores conferidos com a matrícula."),
    ("V1","Pendências","Monta o mapa de pendências.","Cada pendência com estado e próxima ação."),
    ("C1","Comunicação","Fala com o cliente.","Só com fatos conferidos.")]

V3=[
 capa("Módulo 3","Os seis agentes","O método ganha forma no seu Claude.",["Projeto no Claude","6 agentes","Teste de 1 minuto"]),
 head(2,"Primeira aula","Monte o seu Projeto LAVRA","O passo a passo está escrito na aula, tela por tela.")+'<ol class="cards3" style="grid-template-columns:repeat(auto-fit,minmax(180px,1fr))">'+"".join(f'<li class="card hov" style="--d:{i}"><span class="n-amb">{i+1:02d}</span><span>{t}</span></li>' for i,t in enumerate(["Baixe o kit","Crie o projeto LAVRA","Cole as instruções e envie os 2 arquivos","Deixe a memória do projeto separada da conta"]))+'</ol>',
 head(3,"O teste de um minuto","Funcionou?","Toque para ver o que fazer em cada caso.")+flips([
   ("Se deu certo","O agente responde com os marcadores do LAVRA.","Exemplos","Não recebido · Ilegível · Divergente"),
   ("Se não deu certo","Nada de marcadores na resposta.","Plano B","Cole a instrução do agente numa conversa nova.")]),
 head(4,"Um cuidado importante","Um projeto por caso")+dois(("◆","Projeto LAVRA","Só para treino, com o caso fictício."),("▤","Cada caso real","Um projeto separado, com o mesmo kit."))+aviso("Atenção","O projeto não separa um cliente do outro."),
 head(5,"Na ordem","Os seis agentes","Acendem na ordem da voz. Ou toque em cada um.")+tabs(AG,insp="Clique para inspecionar cada agente",sm=True,rotulo="o que faz"),
 head(6,"O segredo do método","Só passa o que foi conferido","Toque em cada cartão.")+flips([
   ("Entrega","Cada agente entrega ao seguinte…","…só o que foi conferido.","Nada de suposição passando adiante."),
   ("Travas","As Travas já vêm escritas.","Dentro de cada agente.","O que a IA não pode fazer está no próprio texto do agente."),
   ("Limite","Nenhum agente decide direito.","A sua conferência continua necessária.","Nem declara que o negócio está aprovado.")]),
 head(7,"No fim do módulo","O percurso na Casa das Paineiras")+'<div class="caso2">'+kpi(6,"agentes, em sequência",0)+kpi(7,"documentos do caso",1)+'</div>'+nota("Faça com calma, antes de abrir o gabarito do Módulo 7."),
 head(8,"Um lembrete honesto","Antes de começar","Marque o que você já sabe.")+check("m3",["O curso não inclui conta nem assinatura do Claude.","A conta gratuita tem limites de uso.","Se bater no limite, uso o texto para colar e retomo depois."])+btn("Seguir para o Módulo 4"),
]

V4=[
 capa("Módulo 4","Da pendência à providência","Um módulo de consulta. Volte sempre que um caso pedir.",["De consulta","13 rotas","Modelos editáveis"]),
 head(2,"A ideia central","Toda pendência chega a três coisas","Acendem na ordem da voz. Ou toque em cada uma.")+tabs([
   ("1","Documento","Um documento.","O que prova ou resolve a pendência."),
   ("2","Responsável","Uma pessoa responsável.","Quem resolve, de fato."),
   ("3","Providência","Uma providência que caiba.","A que serve àquela situação, e não a outra.")],rotulo="na prática"),
 head(3,"As rotas","Numeradas com a letra T")+'<div class="caso2">'+kpi(13,"rotas",0)+'</div><div class="chipsg">'+"".join(f'<span>{x}</span>' for x in ["Leitura técnica","Decisões","Documentos","Responsáveis","Modelo limpo","Exemplo preenchido"])+'</div>',
 head(4,"O que as rotas cobrem","Situações do dia a dia")+'<div class="chipsg">'+"".join(f'<span>{x}</span>' for x in ["Estado civil e qualificação","Documentos divergentes","Erro no assento civil","Divórcio com partilha","Posse sem registro","Contrato quitado sem escritura","Reurb","Construção, ampliação e demolição","Área divergente","Pacto antenupcial","União estável"])+'</div>',
 head(5,"Para cada achado","O que registrar","Marque conforme preencher.")+check("m4",["Documento, página e trecho.","O conflito ou a falta, e por que importa.","A providência, quem resolve e qual documento obter.","Como vou verificar que terminou."]),
 head(6,"Os modelos","Duas versões")+dois(("✎","Editável","Use no seu caso."),("▤","Só para leitura","Para consultar o modelo original.")),
 head(7,"Três cuidados","Antes de usar uma rota","Toque em cada cartão.")+flips([
   ("Cuidado 1","Requerimento não substitui…","…contrato, escritura, sentença, partilha ou ato público.","O modelo ajuda a pedir. Não cria o direito."),
   ("Cuidado 2","Os exemplos são fictícios.","Confira a norma do seu estado.","Cada estado tem a sua regra."),
   ("Cuidado 3","Exame jurídico ou técnico?","Leve ao profissional competente.","Quando a rota pede, não pule essa etapa.")]),
 head(8,"Conversa com os agentes","O V1 e as rotas")+dois(("◆","V1","Transforma achados em providências."),("▤","Módulo 4","Mostra o caminho de cada providência."))+nota("Guarde este módulo nos favoritos.")+btn("Seguir para o Módulo 5"),
]

V5=[
 capa("Módulo 5","Ferramentas de trabalho","A sua caixa de ferramentas, para usar quando precisar.",["De consulta","Checklists","Modelos"]),
 head(2,"Os checklists","Marque só o que conferiu na fonte","Toque em cada letra.")+tabs([
   ("C","Conferido","Item olhado na fonte.","Conferido não quer dizer que o imóvel está regular."),
   ("P","Pendente","Falta ver ou falta chegar.","Fica na lista até ser resolvido."),
   ("I","Ilegível","Chegou, mas não dá para ler.","Peça outra cópia."),
   ("N","Não se aplica","Não vale para este caso.","Sempre com justificativa.")],insp="Clique para inspecionar cada letra",rotulo="o que quer dizer"),
 head(3,"Ferramentas e links","Antes de consultar","Marque cada passo.")+check("m5a",["Defini qual documento preciso, de quem e em qual órgão.","Conferi se o site é oficial.","Não paguei intermediário só porque apareceu primeiro na busca."]),
 head(4,"Depois de obter","Quatro passos","Acendem na ordem da voz.")+tabs([
   ("1","Baixe","Guarde o arquivo.","Sem renomear por cima do original."),
   ("2","Confira","Leia o documento.","Nome, número e data."),
   ("3","Valide","Autenticidade.","Quando o órgão oferecer a validação."),
   ("4","Salve","No dossiê.","Com a data em que foi obtido.")]),
 head(5,"Modelos de solicitação","Para pedir documentos e informações")+cards(["Preencha","Confira o destinatário","Revise antes de enviar"])+aviso("Atenção","Não prometa prazo nem serviço que não foi combinado."),
 head(6,"As regras de cada lugar","O diretório")+'<div class="caso2">'+kpi(27,"unidades da federação",0)+'</div>'+nota("Normas, serviços e emolumentos, a partir do site do tribunal. A regra do seu caso é a do seu estado."),
 head(7,"Fecham o módulo","Certidões e proposta")+'<div class="ferr2">'+"".join(f'<div class="card hov" style="--d:{i}"><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate([("Guia de certidões","Com a calculadora."),("Requerimentos","Modelos para adaptar."),("Proposta do serviço","Combine com o cliente antes de começar.")]))+'</div>',
 head(8,"Na prática","Deixe à mão","No celular e no computador.")+check("m5b",["Confiro sempre a fonte oficial.","Confiro a data, porque links e regras mudam."])+btn("Seguir para o Módulo 6"),
]

V6=[
 capa("Módulo 6","Dossiê e comunicação","O trabalho ganha corpo e ganha voz.",["Dossiê do Imóvel","Relatório ao cliente","Cuidado com dados"]),
 head(2,"O Dossiê do Imóvel","Quatro passos","Acendem na ordem da voz. Ou toque em cada um.")+tabs([
   ("1","Identifique","O trabalho e os documentos.","Liste tudo o que foi recebido."),
   ("2","Registre","Cada constatação.","Com a fonte e a página."),
   ("3","Transforme","Cada dúvida em pendência.","Com responsável e próxima ação."),
   ("4","Revise","O relatório.","Antes de compartilhar.")]),
 head(3,"Logo no começo","Escreva o escopo")+dois(("✎","Escopo combinado","O que você vai examinar."),("◇","O que não foi examinado","Escrito também. Protege você e informa o cliente.")),
 head(4,"Parecem iguais, mas não são","Três situações","Toque em cada cartão.")+flips([
   ("Situação 1","Não recebido","Quer dizer","O arquivo não chegou até você."),
   ("Situação 2","Ilegível","Quer dizer","Chegou, mas não dá para ler."),
   ("Situação 3","Não localizado no material recebido","Quer dizer","Você leu, e a informação não estava lá.")]),
 head(5,"Na ficha de cada achado","Fato primeiro","Nunca misture hipótese com fato.")+cards(["O que o documento mostra","Depois: a dúvida ou o encaminhamento"]),
 head(6,"No fim do dossiê","O relatório ao cliente")+dois(("✓","O que ele é","Organiza o que foi visto, só com as informações necessárias."),("✕","O que ele não é","Parecer jurídico. Se o caso pedir, chame o profissional.")),
 head(7,"Cuidado com os dados","Antes de mandar para a IA","Toque nos dados que precisam ser cobertos.")+privacidade()+nota("Guarde os originais em local restrito. Confira de novo antes de enviar."),
 head(8,"O que o dossiê faz","Do palpite à lista","Toque para virar.")+flips([("Antes","“Acho que tem um problema.”","Com o dossiê","“Estes são os pontos a resolver.”")])+nota("Ele não substitui títulos, certidões nem decisões. Guarda as provas e o percurso.")+btn("Seguir para o Módulo 7"),
]

V7=[
 capa("Módulo 7","Caso integrado","A Casa das Paineiras, de ponta a ponta.",["Do primeiro áudio","Seis agentes","Até a mensagem final"]),
 head(2,"A regra deste módulo","Primeiro o percurso, depois o gabarito")+cards(["Percurso final do Módulo 3","Só depois: o gabarito"])+aviso("Atenção","Abrir antes tira o melhor do treino: descobrir sozinho."),
 head(3,"Passo a passo","Os agentes em sequência","Acendem na ordem da voz.")+tabs(AG,insp="Clique para inspecionar cada agente",sm=True,rotulo="o que faz")+nota("Em cada etapa, confira antes de seguir."),
 head(4,"Compare com o gabarito","Redações diferentes valem","Desde que preservem três coisas.")+tabs([
   ("1","Fonte","De onde veio.","Documento e página."),
   ("2","Achado","O que foi encontrado.","Dito sem exagero."),
   ("3","Limite","Até onde vai.","O que não foi examinado ou depende de profissional.")],rotulo="o que é"),
 head(5,"Quando a resposta reprova","Confira se nada foi inventado","Use também com os seus agentes.")+check("m7",["Nenhum dado inventado.","Nenhum prazo inventado.","Nenhum número inventado.","Nenhuma aprovação ou resolução inventada."]),
 head(6,"Para treinar mais","No material do módulo")+dois(("▤","Casos complementares","Outros cenários para praticar."),("◆","Oficina de fluxo completo","O caminho inteiro, de novo.")),
 head(7,"O seu dia a dia","O que você praticou","Acendem na ordem da voz.")+tabs([
   ("1","Separar","Relato de documento.","O que foi dito não é o que foi provado."),
   ("2","Conferir","Antes de confiar.","Página por página."),
   ("3","Transformar","Achado em providência.","Com responsável e próximo passo."),
   ("4","Falar","Com o cliente.","Só com fatos conferidos.")]),
 head(8,"Recado final","Documentação com alma")+'<p class="citacao">A IA prepara. Você confere. A decisão é humana.</p>'+nota("Agora é levar o LAVRA para o seu próximo caso.")+btn("Concluir o curso"),
]
ALL={"M2":V2,"M3":V3,"M4":V4,"M5":V5,"M6":V6,"M7":V7}
