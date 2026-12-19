// Sair da lista: marca o contato como "unsubscribed" no Resend. Aceita o clique no link (GET)
// e o botão de cancelar do Gmail/Outlook (POST, List-Unsubscribe-Post).
const crypto = require('crypto');
const token = (email, secret) => crypto.createHmac('sha256', secret).update(email.toLowerCase()).digest('base64url').slice(0, 32);

module.exports = async (req, res) => {
  const e = String((req.query && req.query.e) || '').trim().toLowerCase(), t = String((req.query && req.query.t) || '');
  const key = process.env.RESEND_API_KEY;
  const secret = process.env.ISCA_SECRET || (key && crypto.createHash('sha256').update('lavra-sair:' + key).digest('hex'));
  if (!key) return res.status(503).send('Configuração pendente.');
  const ok = e && t.length === 32 && crypto.timingSafeEqual(Buffer.from(t), Buffer.from(token(e, secret)));
  if (!ok) return res.status(400).send('Link inválido. Escreva para contato@sistemalavra.com.br e tiramos você da lista.');
  const r = await fetch(`https://api.resend.com/contacts/${encodeURIComponent(e)}`, { method: 'PATCH',
    headers: { Authorization: `Bearer ${key}`, 'Content-Type': 'application/json' }, body: JSON.stringify({ unsubscribed: true }) });
  if (!r.ok) return res.status(502).send('Não conseguimos agora. Tente de novo ou escreva para contato@sistemalavra.com.br.');
  if (req.method === 'POST') return res.status(200).send('ok');
  res.statusCode = 302; res.setHeader('Location', '/sair/'); return res.end();
};
