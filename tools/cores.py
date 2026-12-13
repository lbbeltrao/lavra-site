"""Gera as prévias de cor (A, B, C) a partir do index.html já montado.
Só troca o verde principal no modo claro. Rodar depois de tools/build.py."""
import os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OPCOES = {
    'a': ('Verde Folha', '#2E8A63', '#23704F'),
    'b': ('Verde Esmeralda', '#1F7A4D', '#17603C'),
    'c': ('Verde Bandeira', '#15803D', '#0F652F'),
}
base = open(os.path.join(HERE, 'index.html'), encoding='utf8').read()
for k, (nome, g, d) in OPCOES.items():
    s = base
    s = s.replace('--cobalto:#1A4331', f'--cobalto:{g}', 1)
    s = s.replace('.comprar{background:#1A4331', f'.comprar{{background:{g}', 1)
    s = s.replace('.btn.p:hover,.btn.p:focus-visible{background:#12301F;border-color:#12301F}',
                  f'.btn.p:hover,.btn.p:focus-visible{{background:{d};border-color:{d}}}', 1)
    s = s.replace('footer{background:#12301F', f'footer{{background:{d}', 1)
    s = s.replace('<body', f'<body data-opcao="{k.upper()} · {nome} {g}"', 1)
    s = s.replace('</style>', '.opcao-tag{position:fixed;top:8px;left:50%;transform:translateX(-50%);z-index:60;background:#B8226E;color:#fff;font:600 11px/1 monospace;padding:6px 10px;letter-spacing:.04em}\n</style>', 1)
    s = s.replace('</body>', f'<div class="opcao-tag">PRÉVIA DE COR {k.upper()} · {nome.upper()} {g}</div></body>', 1)
    out = os.path.join(HERE, 'previa-cores', k)
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf8').write(s)
    print(k, nome, g, s.count(g))
