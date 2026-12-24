# -*- coding: utf-8 -*-
from q2 import head, flip, lavra_line, MODS
FOTO = open("foto.b64").read().strip()
ST = '''<style>
.ap1{display:grid;grid-template-columns:auto 1fr;gap:clamp(20px,4vw,56px);align-items:center;padding:clamp(10px,4vw,40px) 0}
.ap1 .ft{width:clamp(150px,22vw,260px);aspect-ratio:1;border-radius:50%;overflow:hidden;border:6px solid var(--card);box-shadow:0 0 0 2px var(--menta),var(--sh2)}
.ap1 .ft img{width:100%;height:100%;object-fit:cover;display:block}
.ap1 h1{font-size:clamp(40px,6vw,80px)}
.cred{list-style:none;margin-top:18px;display:grid;gap:10px}
.cred li{background:var(--card);border:1px solid var(--borda);box-shadow:var(--sh);padding:12px 16px;display:flex;gap:12px;align-items:center}
.cred .n-amb{font-weight:700}
.pb3{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:20px;list-style:none}.pb3 li{display:flex;gap:12px;align-items:baseline}
.dois-ap{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:20px}
.mods8{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:18px 0 22px;list-style:none}
.mods8 li{background:var(--card);border:1px solid var(--borda);box-shadow:var(--sh);padding:12px;min-height:76px}
.mods8 .nm{display:block;font-weight:700;color:var(--verde);font-size:13px;letter-spacing:.08em}
.mods8 .nt{display:block;font-family:var(--serif);font-size:17px;line-height:1.2;color:var(--graf);margin-top:4px}
.fecho{text-align:center;padding:clamp(30px,8vw,90px) 0}
.fecho .ft2{width:96px;height:96px;border-radius:50%;overflow:hidden;margin:0 auto 22px;border:4px solid var(--card);box-shadow:0 0 0 2px var(--menta)}
.fecho .ft2 img{width:100%;height:100%;object-fit:cover}
.fecho h1{font-size:clamp(38px,6vw,76px)}
.btn-ir{display:inline-flex;align-items:center;gap:12px;margin-top:28px;background:var(--verde);color:var(--on);text-decoration:none;font-weight:600;padding:14px 20px;min-height:48px}
.btn-ir b{display:inline-block;transition:transform .3s var(--ease)}.btn-ir:hover b{transform:translateX(5px)}
@media(max-width:700px){.ap1{grid-template-columns:1fr;justify-items:start}.pb3{grid-template-columns:1fr}.dois-ap{grid-template-columns:1fr}.mods8{grid-template-columns:repeat(2,1fr)}}
</style>'''
IMG = f'<img alt="Laura Beltrão" src="data:image/jpeg;base64,{FOTO}">'
V = [
 ST + f'''<div class="ap1"><div class="ft">{IMG}</div><div><p class="kick"><span class="tag">01</span>Seja bem-vindo, seja bem-vinda</p><h1 class="anim-t">Laura Beltrão</h1>
 <ul class="cred"><li style="--d:0"><span class="n-amb">30+</span><span>Corretora de imóveis há mais de trinta anos · CRECI-MG nº 13359</span></li>
 <li style="--d:1"><span class="n-amb">OAB</span><span>Advogada especialista em Direito Imobiliário · OAB/MG</span></li></ul></div></div>''',
 head(2,"Por que o LAVRA existe","Senti essa necessidade de perto","Toque nos cartões para virar.") +
 '<div class="dois-ap">' +
 flip("Certidão","O problema pode aparecer primeiro numa certidão.","E na matrícula?","Às vezes ele ainda nem chegou à matrícula.",0) +
 flip("Matrícula","Ou já aparece num ato da matrícula.","Nos dois casos","O problema precisa ser regularizado.",1) +
 '</div><ol class="pb3">' + "".join(f'<li class="card hov" style="--d:{i}"><span class="n-amb">{i+1:02d}</span> {t}</li>' for i,t in enumerate(["O conhecimento sobre documentação ainda é raso.","Ninguém percebeu o problema a tempo.","Ou não se sabe o caminho para resolver."])) + '</ol>',
 head(3,"Como o curso funciona","Oito módulos escritos") +
 '<ul class="mods8">' + "".join(f'<li style="--d:{i}"><span class="nm">M{m}</span><span class="nt">{t}</span></li>' for i,(m,t) in enumerate(MODS)) + '</ul>' +
 lavra_line() + '<p class="nota">Cada módulo tem um áudio curto e quadros visuais. Tudo antes de qualquer promessa ao seu cliente.</p>',
 f'''<div class="fecho"><div class="ft2">{IMG}</div><p class="kick" style="justify-content:center"><span class="tag">04</span>Sistema L.A.V.R.A.</p><h1 class="anim-t">Documentação com alma.</h1>
 <a class="btn-ir" href="M0-Aula-Comece-aqui.html"><span>Vamos começar: Módulo 0</span><b aria-hidden="true">→</b></a></div>''',
]
TITS = ["Quem fala com você","Por que o LAVRA existe","Oito módulos escritos","Vamos começar"]
