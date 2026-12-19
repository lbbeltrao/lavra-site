// Isca gratuita: grava o contato no Resend (com o aceite LGPD) e envia o e-mail com o material.
// Variáveis na Vercel (nenhuma fica no código): RESEND_API_KEY, ISCA_FROM, ISCA_LINK e, opcional, RESEND_SEGMENT_ID.
module.exports = async (req, res) => {
  if (req.method !== 'POST') return res.status(405).json({ ok: false });
  const { nome = '', email = '', aceite } = req.body || {};
  const e = String(email).trim(), n = String(nome).trim().slice(0, 120);
  if (!aceite || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(e) || e.length > 320 || !n)
    return res.status(400).json({ ok: false, erro: 'dados' });
  const { RESEND_API_KEY: key, ISCA_FROM: from, ISCA_LINK: link, RESEND_SEGMENT_ID: seg } = process.env;
  if (!key || !from || !link) return res.status(503).json({ ok: false, erro: 'configuracao' });
  const H = { Authorization: `Bearer ${key}`, 'Content-Type': 'application/json' };
  const contato = { email: e, first_name: n, unsubscribed: false,
    properties: { origem: 'isca-matricula-18742', aceite_lgpd: new Date().toISOString() } };
  if (seg) contato.segments = [{ id: seg }];
  const c = await fetch('https://api.resend.com/contacts', { method: 'POST', headers: H, body: JSON.stringify(contato) });
  if (!c.ok && c.status !== 409) return res.status(502).json({ ok: false, erro: 'contato' });
  const esc = s => s.replace(/[&<>"]/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[ch]));
  // TEXTO DO E-MAIL: rascunho aguardando aprovação da Laura.
  const html = `<p>Olá, ${esc(n)}.</p>
<p>Aqui está o seu material de treino do Sistema L.A.V.R.A.: a Matrícula de treino 18.742 e o Checklist de certidões.</p>
<p><a href="${esc(link)}">Baixar o material</a></p>
<p>Abra a matrícula, leia ato por ato e marque tudo o que pede uma segunda olhada. É assim que o método começa.</p>
<p>Material fictício, só para treino. Não é parecer jurídico.</p>
<p>LUMEN DIGITAL LTDA · CNPJ 64.109.934/0001-49 · contato@sistemalavra.com.br</p>`;
  const m = await fetch('https://api.resend.com/emails', { method: 'POST', headers: H,
    body: JSON.stringify({ from, to: [e], subject: 'Sua Matrícula de treino 18.742 chegou', html }) });
  if (!m.ok) return res.status(502).json({ ok: false, erro: 'email' });
  return res.status(200).json({ ok: true });
};
