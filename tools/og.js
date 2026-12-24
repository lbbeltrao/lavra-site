// Gera og-lavra.png (1200x630), a imagem do cartão quando o link do site é compartilhado.
// Rodar: node tools/og.js  (precisa do Playwright). Usa só frases que já estão no site e o verde da marca.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const marca = fs.readFileSync(path.join(__dirname, 'verde.py'), 'utf8').match(/MARCA = '(.*)'\n/)[1];
const html = `<!doctype html><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500&family=Marcellus&display=block" rel="stylesheet">
<style>*{box-sizing:border-box;margin:0;font-synthesis:none}body{width:1200px;height:630px;background:#F8F9FA;color:#1E242B;padding:72px 80px;display:flex;flex-direction:column;justify-content:space-between;font:400 28px/1.4 Archivo}
.l{display:flex;align-items:center;gap:18px;color:#1A4331;font:400 40px Marcellus}.l svg{width:38px;height:42px}.l b{font-weight:400;letter-spacing:.12em}
h1{font:400 74px/1.12 Marcellus;letter-spacing:.01em}h1 span{color:#1A4331}.r{display:flex;justify-content:space-between;border-top:1px solid #C9D1D8;padding-top:26px;color:#4A5568}</style>
${marca}<div class="l"><svg><use href="#marca"/></svg><span>Sistema <b>LAVRA</b></span></div>
<h1>A pendência mora num ato da&nbsp;matrícula. <span>Aprenda a&nbsp;encontrá-la.</span></h1>
<div class="r"><span>LAVRA Essencial · Curso escrito em 8 módulos</span><span>sistemalavra.com.br</span></div>`;
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  await p.setContent(html, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const ok = await p.evaluate(() => [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family));
  if (!ok.some(f => /Marcellus/.test(f)) || !ok.some(f => /Archivo/.test(f))) throw new Error('Fontes da marca não carregaram: ' + ok);
  await p.screenshot({ path: path.join(__dirname, '..', 'og-lavra.png') });
  await b.close();
})();
