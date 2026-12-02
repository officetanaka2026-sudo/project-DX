// 問い合わせ送信（Vercel Functions + Resend）。環境変数: RESEND_API_KEY, CONTACT_TO, CONTACT_FROM
const esc = (s) => String(s || '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
module.exports = async (req, res) => {
  if (req.method !== 'POST') return res.status(405).json({ ok: false });
  const b = typeof req.body === 'string' ? JSON.parse(req.body || '{}') : (req.body || {});
  if (b.website) return res.status(200).json({ ok: true });
  const name = (b.name || '').trim(), email = (b.email || '').trim(), body = (b.body || '').trim(), area = (b.area || '').trim();
  if (!b.relation || !b.care || !b.now) return res.status(400).json({ ok: false, error: '入力内容をご確認ください。' });
  if (!name || !body || !area || !b.consent || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email) || body.length > 5000) {
    return res.status(400).json({ ok: false, error: '入力内容をご確認ください。' });
  }
  const { RESEND_API_KEY, CONTACT_TO, CONTACT_FROM } = process.env;
  if (!RESEND_API_KEY || !CONTACT_TO || !CONTACT_FROM) return res.status(500).json({ ok: false, error: '送信設定が未完了です。' });
  const rows = [['お名前', name], ['メール', email], ['ご関係', b.relation], ['年齢', b.age], ['要介護度', b.care], ['現在の場所', b.now], ['希望地域', area], ['予算(月)', b.budget], ['希望時期', b.when], ['気になること', b.needs]];
  const html = rows.map(([k, v]) => `<p><b>${k}:</b> ${esc(v)}</p>`).join('') + `<p><b>内容:</b><br>${esc(body).replace(/\n/g, '<br>')}</p><p>※プライバシーポリシー・要配慮個人情報の取扱いに同意済み。施設へ伝える前に本人の再同意を取ること</p>`;
  const r = await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: { Authorization: `Bearer ${RESEND_API_KEY}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ from: CONTACT_FROM, to: CONTACT_TO.split(','), reply_to: email, subject: `【老人ホーム入居相談室】新規入居相談：${name}様（${area}）`, html }),
  });
  if (!r.ok) return res.status(502).json({ ok: false, error: '送信に失敗しました。時間をおいて再度お試しください。' });
  return res.status(200).json({ ok: true });
};
