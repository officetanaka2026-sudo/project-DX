// 依頼・シッター登録の送信（Vercel Functions + Resend）。環境変数: RESEND_API_KEY, CONTACT_TO, CONTACT_FROM
const esc = (s) => String(s || '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const t = (v, n = 300) => String(v || '').trim().slice(0, n);
module.exports = async (req, res) => {
  if (req.method !== 'POST') return res.status(405).json({ ok: false });
  let b;
  try { b = typeof req.body === 'string' ? JSON.parse(req.body || '{}') : (req.body || {}); } catch (_) { return res.status(400).json({ ok: false }); }
  if (b.website) return res.status(200).json({ ok: true });
  const kind = b.kind === 'sitter' ? 'sitter' : 'owner';
  const name = t(b.name, 80), email = t(b.email, 120), body = t(b.body, 3000);
  const bad = () => res.status(400).json({ ok: false, error: '入力内容をご確認ください。' });
  if (!name || !b.consent || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return bad();
  if (!t(b.pets) || !t(b.menus)) return res.status(400).json({ ok: false, error: 'ペットの種類と内容を1つ以上選んでください。' });
  let rows, subject;
  if (kind === 'owner') {
    if (!t(b.area) || !t(b.when)) return bad();
    rows = [['お名前', name], ['メール', email], ['地域', b.area], ['町名・駅', b.town], ['ペット', b.pets], ['ペット詳細', b.petinfo], ['内容', b.menus], ['日程・頻度', b.when], ['予算', b.budget]];
    subject = `【ペットシッターさがし】新規依頼：${name}様（${t(b.area, 40)}）`;
  } else {
    if (!t(b.regno) || !t(b.regpref) || !b.hokan || !t(b.regexp) || !t(b.manager) || !t(b.insurance) || !t(b.area) || !t(b.price)) return bad();
    rows = [['お名前', name], ['メール', email], ['登録番号', b.regno], ['自治体', b.regpref], ['保管を含む', b.hokan ? 'はい' : ''], ['有効期限', b.regexp], ['動物取扱責任者', b.manager], ['保険', b.insurance], ['活動エリア', b.area], ['対応動物', b.pets], ['対応内容', b.menus], ['料金', b.price], ['URL', b.url]];
    subject = `【ペットシッターさがし】シッター登録申込：${name}様`;
  }
  const { RESEND_API_KEY, CONTACT_TO, CONTACT_FROM } = process.env;
  if (!RESEND_API_KEY || !CONTACT_TO || !CONTACT_FROM) return res.status(500).json({ ok: false, error: '送信設定が未完了です。' });
  const html = rows.map(([k, v]) => `<p><b>${k}:</b> ${esc(t(v))}</p>`).join('') + `<p><b>${kind === 'owner' ? '要望' : '自己紹介'}:</b><br>${esc(body).replace(/\n/g, '<br>')}</p>` +
    (kind === 'sitter' ? '<p>※登録証・保険証券の写しを受け取り、登録番号と有効期限を確認してから登録完了にすること</p>' : '<p>※規約・プライバシーに同意済み。シッターへ伝える前に紹介候補を本人へ提示すること</p>');
  const r = await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: { Authorization: `Bearer ${RESEND_API_KEY}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ from: CONTACT_FROM, to: CONTACT_TO.split(','), reply_to: email, subject, html }),
  });
  if (!r.ok) return res.status(502).json({ ok: false, error: '送信に失敗しました。時間をおいて再度お試しください。' });
  return res.status(200).json({ ok: true });
};
