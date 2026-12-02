# 家の工事相談所 静的サイト生成。使い方: python3 build.py <出力先> <ドメイン 例 https://example.com>
import sys, os, shutil, json
OUT = sys.argv[1]; DOM = sys.argv[2].rstrip('/')
NAME = '家の工事相談所'
TODAY = '2026-12-02'
os.makedirs(OUT, exist_ok=True)

CSS = """:root{--ink:#2a2622;--sub:#6a625a;--main:#8a4b2a;--acc:#e8b04a;--bg:#faf6f0;--card:#fff;--line:#e9e1d6}
*{box-sizing:border-box}body{margin:0;font-family:"Hiragino Sans","Noto Sans JP","Yu Gothic",sans-serif;color:var(--ink);line-height:1.85;background:var(--bg)}
a{color:var(--main)}img{max-width:100%}.wrap{max-width:1040px;margin:auto;padding:0 20px}
header{background:#fff;border-bottom:1px solid var(--line);position:sticky;top:0;z-index:10}
header .wrap{display:flex;justify-content:space-between;align-items:center;min-height:62px;gap:12px;flex-wrap:wrap}
.logo{font-weight:800;font-size:18px;text-decoration:none;color:var(--ink);display:flex;align-items:center;gap:10px}
.logo i{display:inline-block;width:34px;height:34px;border-radius:8px;background:var(--main);color:#fff;font-style:normal;font-size:18px;text-align:center;line-height:34px}
nav a{margin-left:16px;text-decoration:none;color:var(--ink);font-size:14px}nav a.cta{background:var(--main);color:#fff;padding:8px 16px;border-radius:999px}
.hero{background:linear-gradient(135deg,#7a3f22,#a8643c);color:#fff;padding:76px 0 68px}
.hero .badge{display:inline-block;background:var(--acc);color:#2a2622;font-weight:800;padding:4px 14px;border-radius:999px;font-size:14px;margin-bottom:16px}
.hero h1{font-size:clamp(27px,5vw,42px);line-height:1.4;margin:0 0 16px}.hero p{font-size:17px;opacity:.96;margin:0 0 26px}
.btn{display:inline-block;background:var(--acc);color:#2a2622;padding:14px 30px;border-radius:999px;font-weight:800;text-decoration:none;border:0;font-size:16px;cursor:pointer}
.btn.ghost{background:transparent;color:#fff;border:2px solid #fff;margin-left:8px}
section{padding:60px 0}section.white{background:#fff}h2{font-size:clamp(22px,3.5vw,28px);margin:0 0 8px}.lead{color:var(--sub);margin:0 0 26px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:20px;text-decoration:none;color:var(--ink);display:block}
.card h3{margin:0 0 6px;font-size:18px;color:var(--main)}.card p{margin:0;font-size:14.5px;color:var(--sub)}
a.card:hover{border-color:var(--main)}
.steps{counter-reset:s;list-style:none;padding:0;margin:0;display:grid;gap:12px}
.steps li{counter-increment:s;background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 18px 14px 58px;position:relative}
.steps li:before{content:counter(s);position:absolute;left:16px;top:12px;width:28px;height:28px;border-radius:50%;background:var(--main);color:#fff;text-align:center;line-height:28px;font-weight:800}
.page-head{background:#fff;border-bottom:1px solid var(--line);padding:28px 0}.page-head h1{margin:0;font-size:clamp(22px,4vw,30px);line-height:1.5}
.article{max-width:760px}.article h2{margin-top:2em}.article h3{margin-top:1.5em}
.article table{width:100%;border-collapse:collapse;margin:1em 0}.article th,.article td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top;font-size:15px}.article th{background:#f4ede3}
.summary{background:#fff3df;border-left:4px solid var(--acc);padding:12px 16px;border-radius:6px}
.meta{color:var(--sub);font-size:14px}.note{color:var(--sub);font-size:13.5px}
.cta-box{background:#fff;border:2px solid var(--main);border-radius:12px;padding:20px;margin:2em 0;text-align:center}
form label{display:block;font-weight:700;margin:18px 0 6px}form input,form select,form textarea{width:100%;padding:10px;border:1px solid #cfc6b8;border-radius:8px;font-size:16px;font-family:inherit}
form .chk label{display:inline-block;font-weight:400;margin:4px 14px 4px 0}form .chk input{width:auto;margin-right:4px}
footer{background:#2a2622;color:#d9d2c7;padding:36px 0;font-size:14px}footer a{color:#d9d2c7;margin-right:16px}
.disclose{background:#fff;border:1px solid var(--line);border-radius:8px;padding:10px 14px;font-size:13.5px;color:var(--sub);margin:18px 0}
@media(max-width:640px){nav a:not(.cta){display:none}.btn.ghost{margin:10px 0 0}}
"""

def head(title, desc, path, extra='', og='website'):
    url = DOM + path
    return f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{og}"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta name="twitter:card" content="summary">
{extra}<link rel="stylesheet" href="/assets/style.css">
</head><body>
<header><div class="wrap"><a class="logo" href="/"><i>家</i>{NAME}</a>
<nav><a href="/#kinds">工事の種類</a><a href="/guide/">工事ガイド</a><a href="/#flow">相談の流れ</a><a href="/about.html">運営者</a><a class="cta" href="/contact.html">無料で相談</a></nav></div></header>
'''
FOOT = f'''<footer><div class="wrap">
<p><a href="/">トップ</a><a href="/guide/">工事ガイド</a><a href="/about.html">運営者情報</a><a href="/privacy.html">プライバシーポリシー</a><a href="/contact.html">お問い合わせ</a></p>
<p>当サイトは工事会社から紹介料を受け取る場合があります。工事の契約は、依頼者と工事会社の間で直接結ばれます。</p>
<p>© {NAME}</p></div></footer>
</body></html>
'''
DISCLOSE = '<div class="disclose">【広告・紹介料の表示】当サイトは、ご相談内容に合う工事会社をご紹介し、成約時に工事会社から紹介料を受け取る場合があります。ご相談は無料で、紹介料が依頼者の負担になることはありません。</div>'

KINDS = [
 ('roof','屋根の工事','雨漏り・瓦のずれ・葺き替え・板金・塗装・カバー工法の相談。'),
 ('gaiheki','外壁の工事','外壁塗装・ひび割れ・サイディング張り替え・防水の相談。'),
 ('mizu','水回りの工事','キッチン・お風呂・トイレ・洗面の交換、配管の相談。'),
 ('naiso','内装の工事','床・壁・天井・間取り変更・和室の洋室化などの相談。'),
 ('bassai','伐採・外構','庭木の伐採・草刈り・ブロック塀・駐車場・外構の相談。'),
 ('concrete','コンクリート・基礎','土間・基礎のひび・擁壁・駐車場のコンクリート工事の相談。'),
 ('akiya','空き家・古家の再生','住めるか不安な家の状態確認から、直す範囲の整理まで。'),
 ('minpaku','空き家を宿にする','民泊・簡易宿所にするための工事・消防設備の相談。'),
]

def sd_org():
    return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"Organization","name":NAME,"url":DOM+"/","founder":{"@type":"Person","name":"田中 賢斗"},"address":{"@type":"PostalAddress","addressRegion":"東京都","addressLocality":"目黒区","addressCountry":"JP"}},ensure_ascii=False)+'</script>\n'

FAQ = [
 ('相談は本当に無料ですか？','はい。ご相談・工事会社のご紹介まで無料です。工事会社から紹介料を受け取る場合がありますが、依頼者の費用に上乗せされることはありません。'),
 ('工事は誰が行いますか？','当サイトは工事を行いません。ご相談内容に合う工事会社をご紹介し、工事の契約・お支払いは依頼者と工事会社の間で直接行っていただきます。'),
 ('見積もりだけでも大丈夫ですか？','大丈夫です。まだ工事をするか決めていない段階の相談も歓迎です。'),
 ('どこの地域でも対応できますか？','対応できる地域は、ご紹介できる工事会社の状況により異なります。まずは物件の所在地をお知らせください。対応できない場合はその旨をご連絡します。'),
 ('電話での相談はできますか？','現在はフォームとメールのみの受付です。内容を確認し、2営業日以内にご返信します。'),
]
def sd_faq():
    return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},ensure_ascii=False)+'</script>\n'

def w(path, html):
    p = os.path.join(OUT, path.lstrip('/'))
    os.makedirs(os.path.dirname(p) or OUT, exist_ok=True)
    open(p,'w',encoding='utf-8').write(html)

# ---------- 記事 ----------
ARTICLES = []  # (slug,title,desc,html_body)
def art(slug,title,desc,body,kind):
    ARTICLES.append((slug,title,desc,body,kind))

CTA = '<div class="cta-box"><b>工事の相談先に迷ったら</b><p>物件の場所と困りごとを書くだけで大丈夫です。内容を確認し、2営業日以内にご返信します。</p><a class="btn" href="/contact.html">無料で相談する</a></div>'

art('roof-reform-first-steps','屋根の工事、何から始める？雨漏り・古い屋根の工事の種類と進め方',
 '屋根の工事は塗装・カバー工法・葺き替えなど種類が多く、状態で選ぶ工事が変わります。工事の種類の違い、見積もり前に確認すること、業者選びの注意点を分かりやすく整理しました。',
 '''<div class="summary"><b>結論：</b>屋根の工事は「今の屋根の状態」で選ぶ工事が決まります。いきなり金額で比べず、まず状態を見てもらい、工事の種類ごとの見積もりを2〜3社で比べると失敗しにくくなります。</div>
<h2>屋根の工事は主に3種類</h2>
<table><tr><th>工事</th><th>内容</th><th>向いている状態</th></tr>
<tr><th>塗装</th><td>屋根の表面を塗り直して防水性を保つ</td><td>傷みが軽く、雨漏りがない</td></tr>
<tr><th>カバー工法</th><td>今の屋根の上に新しい屋根材を重ねる</td><td>傷みはあるが、下地はまだ使える</td></tr>
<tr><th>葺き替え</th><td>古い屋根材を撤去して新しく葺く</td><td>雨漏りがある、下地が傷んでいる</td></tr></table>
<p class="note">費用は屋根の広さ・形・屋根材・足場の有無で大きく変わります。目安の金額だけで判断せず、現地を見た見積もりで確認してください。</p>
<h2>見積もりの前に確認したいこと</h2>
<ol><li><b>雨漏りしているか。</b>天井のシミ、壁紙の浮きがあれば、塗装では直らないことがあります。</li>
<li><b>屋根の築年数と、前回いつ工事したか。</b>分からなければ「分からない」で構いません。</li>
<li><b>足場が必要か。</b>足場代は工事費の大きな部分になります。外壁工事と同時にすると足場を一度で済ませられる場合があります。</li>
<li><b>見積書に工事内容が書かれているか。</b>「一式」だけの見積もりは、何が含まれるか確認が必要です。</li></ol>
<h2>業者を選ぶときの注意</h2>
<ul><li>突然の訪問で「今すぐ直さないと危ない」と言われても、その場で契約しない</li>
<li>見積書・工事内容・保証の範囲を書面でもらう</li>
<li>2〜3社で比べる（同じ条件で見積もりを依頼する）</li>
<li>追加費用が出る条件を、契約前に聞いておく</li></ul>
<h2>古い家・空き家の屋根は、先に状態の確認を</h2>
<p>購入前の古い家や空き家は、屋根の傷みが大きいことがあります。工事の範囲によって総額が大きく変わるため、先に状態を確認してから、直す範囲と予算を決めるのが安全です。</p>
'''+CTA,'roof')

art('gaiheki-painting-checklist','外壁塗装の前に確認したい7つのこと｜見積もりで見るポイント',
 '外壁塗装で失敗しないために、塗り替え時期の目安、見積書の見方、塗料と保証、足場・屋根との同時工事のポイントを整理しました。',
 '''<div class="summary"><b>結論：</b>外壁塗装は、金額の安さより「どこまでの作業が見積もりに入っているか」で比べるのが大切です。次の7点を、契約前に確認してください。</div>
<h2>契約前に確認する7つのこと</h2>
<ol><li><b>塗り替えが必要な状態か。</b>色あせ、チョーキング（触ると白い粉がつく）、ひび割れ、コーキングの割れが目安です。</li>
<li><b>下地の補修が見積もりに入っているか。</b>ひび割れやコーキングの打ち替えが含まれているかを確認します。</li>
<li><b>塗装の回数。</b>一般に下塗り・中塗り・上塗りの3回塗りが基本です。回数が書かれているか確認します。</li>
<li><b>塗料の種類とメーカー名。</b>「シリコン」などの名前だけでなく、製品名まで書かれているかを見ます。</li>
<li><b>足場代・養生・洗浄が含まれているか。</b>別料金になっていないか確認します。</li>
<li><b>保証の内容と期間。</b>何が対象で、何年か、書面で確認します。</li>
<li><b>屋根も同時に見てもらうか。</b>足場を一度で済ませられる場合があり、屋根の状態も同時に分かります。</li></ol>
<h2>見積書でよくあるつまずき</h2>
<ul><li>「外壁塗装一式」だけで内訳がない</li><li>面積（㎡）の根拠が書かれていない</li><li>契約を急がされる、「今日だけ割引」と言われる</li></ul>
<p>同じ条件で2〜3社に見積もりを頼むと、内容の違いが分かります。当相談所では、ご相談内容に合う工事会社をご紹介します（紹介料の表示は下記のとおりです）。</p>
'''+CTA,'gaiheki')

art('akiya-minpaku-construction-flow','空き家を民泊にする工事の流れ｜購入前に確認したいこと',
 '空き家・古家を民泊にしたい人向けに、購入前の確認、工事の種類、消防設備や許認可、見積もりの取り方の流れを整理しました。',
 '''<div class="summary"><b>結論：</b>空き家を民泊にするときは、「買う前」に、建物の状態・民泊ができる場所か・消防設備が必要か・工事の総額を確認しておくと、買ってから困りにくくなります。</div>
<h2>全体の流れ</h2>
<ol class="steps"><li>物件を探す・候補を絞る</li><li>購入前に建物の状態を確認する（屋根・外壁・水回り・基礎など）</li><li>民泊ができる場所か、別荘地や管理組合のルールを確認する</li><li>必要な工事と、消防設備・許認可の手続きを洗い出す</li><li>工事会社から見積もりを取り、総額を見立てる</li><li>購入の判断をする</li><li>購入・工事・届出・開業</li></ol>
<h2>先に確認すること</h2>
<ul><li><b>建物の状態：</b>屋根の雨漏り、外壁、シロアリ、水回りの傷み。直す範囲で総額が大きく変わります。</li>
<li><b>民泊ができるか：</b>用途地域、自治体の条例、別荘地・管理組合の規約を確認します。住宅宿泊事業（民泊新法）の届出か、旅館業の許可かで、必要な条件が変わります。</li>
<li><b>消防設備：</b>宿にする場合、火災報知設備・誘導灯・消火器などが必要になることがあります。必要な設備は物件ごとに消防署への確認が必要です。</li>
<li><b>水・ガス・電気・浄化槽：</b>別荘地の私営水道や、プロパンガスなど、物件ごとの条件を確認します。</li></ul>
<h2>工事は「まとめて見る」と総額が見えやすい</h2>
<p>屋根・外壁・水回り・内装・伐採は、別々の会社に頼むと窓口が増え、総額も分かりにくくなります。最初に全体を整理し、必要な工事ごとに見積もりを取ると、購入の判断がしやすくなります。</p>
<p class="note">当サイトの運営者は、東伊豆で空き家を民泊にする準備を進めた経験があります。内容は一般的な流れの整理であり、個別の物件については専門家・自治体・消防署への確認をおすすめします。</p>
'''+CTA,'minpaku')

art('tree-cutting-yard-first-steps','庭木の伐採・草刈りを頼む前に｜費用が変わるポイントと業者の選び方',
 '庭木の伐採や草刈りを業者に頼む前に、費用が変わる条件、見積もりで確認すること、空き家・別荘の管理で注意することをまとめました。',
 '''<div class="summary"><b>結論：</b>伐採は木の高さ・太さ・場所（重機や車が入れるか）・処分の有無で費用が大きく変わります。写真を撮って、条件をそろえて2〜3社に見積もりを頼むのが基本です。</div>
<h2>費用が変わる主な条件</h2>
<ul><li>木の高さと幹の太さ</li><li>電線や建物が近いか、足場が悪いか</li><li>切った木や草を処分するか（処分費・運搬費）</li><li>抜根（根を抜く）まで行うか</li><li>重機・車が入れる道か</li></ul>
<h2>見積もりを頼むときのコツ</h2>
<ol><li>全体と、切りたい木が分かる写真を撮る</li><li>「切るだけ」か「処分まで」か、伝える</li><li>見積書に、処分費・出張費が含まれるか確認する</li><li>可能なら、剪定・草刈りも同時に見てもらう</li></ol>
<h2>空き家・別荘は、放置する前に</h2>
<p>空き家の庭は、数年で木や草が建物に迫り、屋根や外壁を傷めたり、近隣とのトラブルになったりすることがあります。屋根・外壁の状態と合わせて、まとめて相談すると効率的です。</p>
'''+CTA,'bassai')

# ---------- ページ ----------
kinds_cards = ''.join(f'<a class="card" href="/guide/#{k}"><h3>{t}</h3><p>{d}</p></a>' for k,t,d in KINDS)
index = head(f'{NAME}｜屋根・外壁・水回り・空き家の工事を、まとめて相談', '屋根・外壁・水回り・内装・伐採・コンクリート・空き家や民泊化の工事を、まとめて無料相談。内容に合う工事会社をご紹介します。電話不要、フォームだけで相談できます。', '/', sd_org()+sd_faq())
index += f'''<div class="hero"><div class="wrap">
<span class="badge">相談無料・電話不要</span>
<h1>家の工事、どこに頼めばいいか<br>分からないときの相談所。</h1>
<p>屋根・外壁・水回り・内装・伐採・空き家や民泊化まで。<br>お困りごとを聞き、内容に合う工事会社をご紹介します。</p>
<a class="btn" href="/contact.html">無料で相談する</a><a class="btn ghost" href="#kinds">工事の種類を見る</a>
</div></div>
<section id="kinds"><div class="wrap"><h2>相談できる工事</h2><p class="lead">「何の工事か分からない」「複数の工事をまとめて見たい」というご相談も歓迎です。</p><div class="grid">{kinds_cards}</div></div></section>
<section class="white" id="flow"><div class="wrap"><h2>相談から工事までの流れ</h2><p class="lead">ご相談・ご紹介までは無料です。</p>
<ol class="steps"><li><b>フォームで相談</b>：物件の場所と、困っていることを書いてください（写真は任意）。</li><li><b>内容を確認してご返信</b>：2営業日以内にメールします。足りない情報があればお聞きします。</li><li><b>工事会社をご紹介</b>：内容と地域に合う会社を、1〜2社ご紹介します。</li><li><b>見積もり・契約はご自身で</b>：現地確認・見積もり・契約は、依頼者と工事会社の間で直接行います。</li></ol>
{DISCLOSE}</div></section>
<section id="guide"><div class="wrap"><h2>工事ガイド</h2><p class="lead">工事の種類や、見積もりで確認することを解説しています。</p><div class="grid">{''.join(f'<a class="card" href="/guide/{s}/"><h3>{t}</h3><p>{d[:60]}…</p></a>' for s,t,d,_,_ in ARTICLES)}</div></div></section>
<section class="white"><div class="wrap"><h2>運営者について</h2><p>システムエンジニアとして働きながら、東伊豆の空き家を民泊にする準備を進める中で、屋根・外壁・水回り・内装・伐採などの工事を一つずつ調べ、複数の会社に見積もりを取りました。そのとき「最初に誰に相談すればよいか分からない」と感じたことが、この相談所のきっかけです。</p><p><a href="/about.html">運営者情報を見る →</a></p></div></section>
<section><div class="wrap"><h2>よくある質問</h2>{''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)}<p style="margin-top:30px"><a class="btn" href="/contact.html">無料で相談する</a></p></div></section>
'''+FOOT
w('index.html', index)

# guide hub
hub = head(f'工事ガイド｜{NAME}', '屋根・外壁・水回り・内装・伐採・コンクリート・空き家や民泊化の工事について、種類・見積もりの見方・業者選びのポイントを解説します。', '/guide/')
hub += '<div class="page-head"><div class="wrap"><h1>工事ガイド</h1></div></div><section><div class="wrap"><div class="article">'
hub += '<h2>記事一覧</h2><ul>'+''.join(f'<li><a href="/guide/{s}/">{t}</a></li>' for s,t,_,_,_ in ARTICLES)+'</ul>'
hub += '<h2>工事の種類から探す</h2>'+''.join(f'<h3 id="{k}">{t}</h3><p>{d}</p>'+''.join(f'<p>→ <a href="/guide/{s}/">{tt}</a></p>' for s,tt,_,_,kk in ARTICLES if kk==k)+('' if any(kk==k for *_,kk in ARTICLES) else '<p class="note">記事は順次追加します。</p>') for k,t,d in KINDS)
hub += '</div></div></section>'+FOOT
w('guide/index.html', hub)

for slug,title,desc,body,kind in ARTICLES:
    ld = '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"Article","headline":title,"datePublished":TODAY,"dateModified":TODAY,"author":{"@type":"Person","name":"田中 賢斗"},"publisher":{"@type":"Organization","name":NAME}},ensure_ascii=False)+'</script>\n'
    h = head(f'{title}｜{NAME}', desc, f'/guide/{slug}/', ld, 'article')
    h += f'<div class="page-head"><div class="wrap"><h1>{title}</h1></div></div><section><div class="wrap"><div class="article"><p class="meta">公開日：2026年12月2日 ／ 書いた人：田中 賢斗（{NAME}）</p>{DISCLOSE}{body}</div></div></section>'+FOOT
    w(f'guide/{slug}/index.html', h)

# contact
chk = ''.join(f'<label><input type="checkbox" name="kinds" value="{t}">{t}</label>' for _,t,_ in KINDS)
contact = head(f'無料で相談する｜{NAME}', '家の工事のご相談フォーム。屋根・外壁・水回り・伐採・空き家や民泊化など。内容を確認し、2営業日以内にご返信します。', '/contact.html')
contact += f'''<div class="page-head"><div class="wrap"><h1>無料で相談する</h1></div></div><section><div class="wrap"><div class="article">
<p>内容を確認し、2営業日以内にメールでご返信します。ご相談・ご紹介までは無料です。電話でのご連絡はしていません。</p>{DISCLOSE}
<form id="f">
<input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
<label>お名前（必須）</label><input name="name" required>
<label>メールアドレス（必須）</label><input name="email" type="email" required>
<label>物件の所在地（都道府県・市区町村）（必須）</label><input name="area" required placeholder="例）静岡県賀茂郡東伊豆町">
<label>相談したい工事（複数選べます）</label><div class="chk">{chk}<label><input type="checkbox" name="kinds" value="まだ分からない">まだ分からない</label></div>
<label>物件の状態</label><select name="stage"><option>すでに持っている・住んでいる</option><option>購入を検討している</option><option>購入済みで、これから使う</option><option>その他</option></select>
<label>民泊・宿にする予定</label><select name="minpaku"><option>なし</option><option>検討している</option><option>予定している</option></select>
<label>築年数（分かれば）</label><input name="age" placeholder="例）築40年">
<label>希望時期（任意）</label><input name="when" placeholder="例）3か月以内／未定">
<label>ご相談内容（必須）</label><textarea name="body" rows="7" required placeholder="例）屋根から雨漏りがしています。直す方法と、おおまかな費用を知りたいです。"></textarea>
<p class="note">写真がある場合は、ご返信後にメールでお送りいただけます。</p>
<label style="font-weight:400"><input type="checkbox" name="consent" required style="width:auto"> ご相談内容を、ご紹介する工事会社に提供することに同意します（必須）。<a href="/privacy.html">プライバシーポリシー</a></label>
<p><button class="btn" type="submit" id="sb">送信する</button></p><p id="msg" role="status"></p>
</form>
<script>
document.getElementById('f').addEventListener('submit',async e=>{{e.preventDefault();const f=e.target,m=document.getElementById('msg'),b=document.getElementById('sb');b.disabled=true;m.textContent='送信中です…';
const fd=new FormData(f);const o=Object.fromEntries(fd);o.kinds=fd.getAll('kinds').join('、');
try{{const r=await fetch('/api/contact',{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify(o)}});const j=await r.json();
if(j.ok){{f.reset();m.textContent='送信しました。2営業日以内にメールでご返信します。';}}else{{m.textContent=j.error||'送信に失敗しました。';b.disabled=false;}}}}catch(_){{m.textContent='送信に失敗しました。時間をおいて再度お試しください。';b.disabled=false;}}}});
</script></div></div></section>'''+FOOT
w('contact.html', contact)

about = head(f'運営者情報｜{NAME}', f'{NAME}の運営者情報。サービスの内容、紹介料について、個人情報の扱い。', '/about.html')
about += f'''<div class="page-head"><div class="wrap"><h1>運営者情報</h1></div></div><section><div class="wrap"><div class="article">
<table><tr><th>サービス名</th><td>{NAME}</td></tr><tr><th>運営者</th><td>田中 賢斗（個人事業）</td></tr><tr><th>所在地</th><td>東京都目黒区</td></tr><tr><th>連絡方法</th><td>お問い合わせフォーム（電話での受付はしていません）</td></tr>
<tr><th>サービス内容</th><td>家の工事に関するご相談を受け、内容に合う工事会社をご紹介します。</td></tr>
<tr><th>当サイトが行わないこと</th><td>工事の請負・施工、建物の診断・設計、不動産の売買や仲介は行いません。工事の契約は、依頼者と工事会社の間で直接結ばれます。</td></tr>
<tr><th>費用</th><td>ご相談・ご紹介は無料です。成約時に工事会社から紹介料を受け取る場合があります。</td></tr></table>
<h2>運営者について</h2><p>システムエンジニアとして働きながら、東伊豆の空き家を民泊にする準備を進めています。その中で、屋根・外壁・水回り・内装・伐採などの工事を一つずつ調べ、複数の会社に見積もりを取りました。「最初に誰に相談すればよいか分からない」という自分の経験から、この相談所を始めました。</p>
<p class="note">民泊の準備は、Instagram「ぼくらの宿づくり」でも発信しています。</p></div></div></section>'''+FOOT
w('about.html', about)

priv = head(f'プライバシーポリシー｜{NAME}', f'{NAME}の個人情報の取り扱いについて。', '/privacy.html')
priv += f'''<div class="page-head"><div class="wrap"><h1>プライバシーポリシー</h1></div></div><section><div class="wrap"><div class="article">
<h2>取得する情報</h2><p>お問い合わせフォームに入力いただいた、お名前・メールアドレス・物件の所在地・ご相談内容など。</p>
<h2>利用目的</h2><p>ご相談への返信、および、ご相談内容に合う工事会社のご紹介のために利用します。</p>
<h2>第三者への提供</h2><p>ご紹介する工事会社に、ご相談内容（お名前・連絡先・物件の所在地・工事内容など）を提供します。フォーム送信時の同意をいただいた場合に限ります。法令に基づく場合を除き、それ以外の第三者には提供しません。</p>
<h2>保管と削除</h2><p>ご相談の対応に必要な期間保管し、ご希望があれば削除します。フォームからご連絡ください。</p>
<h2>アクセス解析</h2><p>サイトの改善のため、アクセス状況を把握するツール（Google Search Console 等）を使うことがあります。個人を特定する情報は取得しません。</p>
<h2>お問い合わせ</h2><p><a href="/contact.html">お問い合わせフォーム</a>からご連絡ください。</p>
<p class="meta">制定日：2026年12月2日　運営者：田中 賢斗</p></div></div></section>'''+FOOT
w('privacy.html', priv)

# static
os.makedirs(os.path.join(OUT,'assets'),exist_ok=True)
open(os.path.join(OUT,'assets/style.css'),'w').write(CSS)
open(os.path.join(OUT,'robots.txt'),'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {DOM}/sitemap.xml\n')
urls = ['/','/guide/','/contact.html','/about.html','/privacy.html']+[f'/guide/{s}/' for s,*_ in ARTICLES]
open(os.path.join(OUT,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{DOM}{u}</loc><lastmod>{TODAY}</lastmod></url>\n' for u in urls)+'</urlset>\n')
os.makedirs(os.path.join(OUT,'api'),exist_ok=True)
open(os.path.join(OUT,'api/contact.js'),'w',encoding='utf-8').write('''// 問い合わせ送信（Vercel Functions + Resend）。環境変数: RESEND_API_KEY, CONTACT_TO, CONTACT_FROM
const esc = (s) => String(s || '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
module.exports = async (req, res) => {
  if (req.method !== 'POST') return res.status(405).json({ ok: false });
  const b = typeof req.body === 'string' ? JSON.parse(req.body || '{}') : (req.body || {});
  if (b.website) return res.status(200).json({ ok: true });
  const name = (b.name || '').trim(), email = (b.email || '').trim(), body = (b.body || '').trim(), area = (b.area || '').trim();
  if (!name || !body || !area || !b.consent || !/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(email) || body.length > 5000) {
    return res.status(400).json({ ok: false, error: '入力内容をご確認ください。' });
  }
  const { RESEND_API_KEY, CONTACT_TO, CONTACT_FROM } = process.env;
  if (!RESEND_API_KEY || !CONTACT_TO || !CONTACT_FROM) return res.status(500).json({ ok: false, error: '送信設定が未完了です。' });
  const rows = [['お名前', name], ['メール', email], ['所在地', area], ['工事', b.kinds], ['物件の状態', b.stage], ['民泊', b.minpaku], ['築年数', b.age], ['希望時期', b.when]];
  const html = rows.map(([k, v]) => `<p><b>${k}:</b> ${esc(v)}</p>`).join('') + `<p><b>内容:</b><br>${esc(body).replace(/\\n/g, '<br>')}</p><p>※紹介先への提供に同意済み</p>`;
  const r = await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: { Authorization: `Bearer ${RESEND_API_KEY}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ from: CONTACT_FROM, to: CONTACT_TO.split(','), reply_to: email, subject: `【家の工事相談所】新規相談：${name}様（${area}）`, html }),
  });
  if (!r.ok) return res.status(502).json({ ok: false, error: '送信に失敗しました。時間をおいて再度お試しください。' });
  return res.status(200).json({ ok: true });
};
''')
print('built', len(urls), 'urls')
