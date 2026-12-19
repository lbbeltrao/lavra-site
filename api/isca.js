// Isca gratuita: grava o contato no Resend (com o aceite LGPD e a etiqueta da isca) e envia o e-mail com o material.
// Na Vercel só é obrigatória RESEND_API_KEY (segredo). ISCA_FROM, SITE_URL, RESEND_SEGMENT_ID e ISCA_SECRET têm padrão abaixo
// e podem ser trocados por variável. Sem ISCA_SECRET, o link de sair é assinado com um derivado da chave do Resend.
// A isca de cada dia vem de iscas.json (raiz do site).
const crypto = require('crypto');
const ISCAS = require('../iscas.json');

const esc = s => String(s).replace(/[&<>"]/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[ch]));
const token = (email, secret) => crypto.createHmac('sha256', secret).update(email.toLowerCase()).digest('base64url').slice(0, 32);

function emailHtml({ nome, link, sair, isca }) {
  // TEXTO DO E-MAIL: rascunho aguardando aprovação da Laura.
  return `<!doctype html><html lang="pt-BR"><body style="margin:0;background:#F8F9FA">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#F8F9FA"><tr><td align="center" style="padding:32px 16px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:560px;background:#FFFFFF;border:1px solid #E5E9EC">
<tr><td style="padding:28px 32px 0;font:400 20px Georgia,serif;color:#1A4331">Sistema L.A.V.R.A.<div style="font:600 11px Arial,sans-serif;letter-spacing:2px;text-transform:uppercase;color:#5F6B7A;margin-top:6px">@sistemalavra · Documentação com alma</div></td></tr>
<tr><td style="padding:24px 32px 0;font:400 16px/1.6 Arial,sans-serif;color:#1E242B">
<p style="margin:0 0 14px">Olá, ${esc(nome)}.</p>
<p style="margin:0 0 20px">${esc(isca.email_intro)}</p>
<p style="margin:0 0 24px"><a href="${esc(link)}" style="display:inline-block;background:#1A4331;color:#FFFFFF;text-decoration:none;font:600 15px Arial,sans-serif;padding:14px 22px">Baixar o material (PDF)</a></p>
<p style="margin:0 0 20px;padding:14px 16px;background:#E6F0EC;border-left:3px solid #1A4331;color:#1E242B">${esc(isca.email_dica)}</p>
<p style="margin:0 0 8px;color:#4A5568;font-size:14px">Material fictício, só para treino. Não é parecer jurídico.</p>
<p style="margin:0 0 24px;color:#4A5568;font-size:14px">Um abraço,<br>Laura Beltrão · Sistema L.A.V.R.A.</p></td></tr>
<tr><td style="padding:18px 32px 26px;border-top:1px solid #E5E9EC;font:400 12px/1.6 Arial,sans-serif;color:#5F6B7A">
Você recebeu este e-mail porque pediu o material grátis do Sistema L.A.V.R.A. e aceitou receber nossos e-mails.<br>
<a href="${esc(sair)}" style="color:#1A4331">Sair da lista</a> · Instagram @sistemalavra · contato@sistemalavra.com.br<br>
LUMEN DIGITAL LTDA · CNPJ 64.109.934/0001-49</td></tr>
</table></td></tr></table></body></html>`;
}

module.exports = async (req, res) => {
  if (req.method !== 'POST') return res.status(405).json({ ok: false });
  const { nome = '', email = '', aceite, empresa, isca: slug } = req.body || {};
  if (empresa) return res.status(200).json({ ok: true }); // robô (campo escondido preenchido)
  const e = String(email).trim().toLowerCase(), n = String(nome).trim().slice(0, 120);
  if (aceite !== true || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(e) || e.length > 320 || !n)
    return res.status(400).json({ ok: false, erro: 'dados' });
  const chave = ISCAS.iscas[slug] ? slug : ISCAS.atual, isca = ISCAS.iscas[chave];
  const env = process.env, key = env.RESEND_API_KEY;
  const from = env.ISCA_FROM || 'Sistema L.A.V.R.A. <isca@sistemalavra.com.br>';
  const site = env.SITE_URL || 'https://www.sistemalavra.com.br';
  const seg = env.RESEND_SEGMENT_ID || '71b958f1-aab5-4527-8c1d-5fae0f30f170'; // segmento "LAVRA · isca"
  const secret = env.ISCA_SECRET || (key && crypto.createHash('sha256').update('lavra-sair:' + key).digest('hex'));
  if (!key) return res.status(503).json({ ok: false, erro: 'configuracao' });
  const H = { Authorization: `Bearer ${key}`, 'Content-Type': 'application/json' };
  const hoje = new Date().toISOString();
  // Etiqueta: data e tema da isca que trouxe a pessoa (as propriedades precisam existir no Resend).
  const properties = { ultima_isca: chave, ultima_isca_tema: isca.tema, ultima_isca_data: hoje.slice(0, 10), aceite_lgpd: hoje };
  const contato = { email: e, first_name: n, unsubscribed: false, properties };
  if (seg) contato.segments = [{ id: seg }];
  let c = await fetch('https://api.resend.com/contacts', { method: 'POST', headers: H, body: JSON.stringify(contato) });
  if (!c.ok) { // já inscrito: atualiza a etiqueta e o novo aceite
    c = await fetch(`https://api.resend.com/contacts/${encodeURIComponent(e)}`, { method: 'PATCH', headers: H,
      body: JSON.stringify({ first_name: n, unsubscribed: false, properties }) });
    if (!c.ok) return res.status(502).json({ ok: false, erro: 'contato' });
  }
  const base = site.replace(/\/$/, '');
  const sair = `${base}/api/sair?e=${encodeURIComponent(e)}&t=${token(e, secret)}`;
  const m = await fetch('https://api.resend.com/emails', { method: 'POST', headers: H,
    body: JSON.stringify({ from, to: [e], subject: isca.assunto, html: emailHtml({ nome: n, link: base + isca.arquivo, sair, isca }),
      headers: { 'List-Unsubscribe': `<${sair}>`, 'List-Unsubscribe-Post': 'List-Unsubscribe=One-Click' },
      tags: [{ name: 'isca', value: chave.replace(/[^A-Za-z0-9_-]/g, '_') }] }) });
  if (!m.ok) return res.status(502).json({ ok: false, erro: 'email' });
  return res.status(200).json({ ok: true });
};
module.exports.emailHtml = emailHtml;
module.exports.token = token;
