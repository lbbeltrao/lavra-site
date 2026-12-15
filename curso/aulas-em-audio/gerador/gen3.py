# -*- coding: utf-8 -*-
import json, html, segs, q2, qap
TPL = open("tpl2.html", encoding="utf-8").read(); E = html.escape
INI = json.load(open("ini.json"))
def build(mod, tit, S, V, audio, out, ini):
    assert len(S)==len(V)
    qs = "".join(f'<section class="q" data-i="{i}" aria-label="Quadro {i+1} de {len(S)}: {E(t)}">{v}</section>' for i, ((t, _), v) in enumerate(zip(S, V)))
    steps = "".join(f'<button class="pt" type="button"><span class="pn">{i+1:02d}</span><span class="ptt">{E(t)}</span></button>' for i, (t, _) in enumerate(S))
    caps = "".join(f'<li><button type="button"><span class="cn">{i+1:02d}</span><span>{E(t)}</span><span class="cd"></span></button></li>' for i, (t, _) in enumerate(S))
    r = (TPL.replace("%%QS%%", qs).replace("%%STEPS%%", steps).replace("%%CAPS%%", caps)
         .replace("%%PESOS%%", json.dumps([len(x) for _, x in S])).replace("%%INI%%", json.dumps(ini))
         .replace("%%LEG%%", json.dumps([x for _, x in S], ensure_ascii=False))
         .replace("%%TITS%%", json.dumps([t for t, _ in S], ensure_ascii=False))
         .replace("%%AUDIO%%", audio).replace("%%MOD%%", mod).replace("%%TIT%%", tit))
    open(out, "w", encoding="utf-8").write(r)
AP = list(zip(qap.TITS,[p.strip() for p in open("apres.txt",encoding="utf-8").read().split("\n\n") if p.strip()]))
build("Apresentação","Conheça o LAVRA",AP,qap.V,"Audio-Apresentacao.mp3","Apresentacao-Conheca-o-LAVRA.html",INI["AP"])
build("Módulo 0","Comece aqui",segs.M0,q2.V0,"Audio-M0.mp3","M0-Aula-Comece-aqui.html",INI["M0"])
build("Módulo 1","IA na prática",segs.M1,q2.V1,"Audio-M1.mp3","M1-Aula-IA-na-Pratica.html",INI["M1"])
print("ok")
import segs2, q3
NOMES={"M2":("Módulo 2","Fundamentos","M2-Aula-Fundamentos.html"),"M3":("Módulo 3","Os seis agentes","M3-Aula-Os-seis-agentes.html"),
"M4":("Módulo 4","Da pendência à providência","M4-Aula-Da-pendencia-a-providencia.html"),"M5":("Módulo 5","Ferramentas de trabalho","M5-Aula-Ferramentas-de-trabalho.html"),
"M6":("Módulo 6","Dossiê e comunicação","M6-Aula-Dossie-e-comunicacao.html"),"M7":("Módulo 7","Caso integrado","M7-Aula-Caso-integrado.html")}
for k,(m,t,o) in NOMES.items():
    build(m,t,segs2.ALL[k],q3.ALL[k],f"Audio-{k}.mp3",o,INI[k])
print("ok2")
