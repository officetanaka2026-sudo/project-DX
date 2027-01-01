# 老人ホーム入居相談室 静的サイト生成。使い方: python3 build.py <出力先> <ドメイン 例 https://rojinhome-soudan.com>
# 区ページは AREAS、記事は art() を足して再生成すれば、sitemap・一覧・内部リンクまで自動で更新される。
import sys, os, json, shutil
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from richkit import *
OUT = sys.argv[1]; DOM = sys.argv[2].rstrip('/')
NAME = '老人ホーム入居相談室'
TODAY = '2027-01-02'
REPLY = '1営業日以内'
os.makedirs(OUT, exist_ok=True)

CSS = """:root{--ink:#24323a;--sub:#5e6b72;--main:#2f6f62;--main2:#3f8a7a;--acc:#f2b84b;--bg:#f6f8f6;--card:#fff;--line:#dfe6e2;--soft:#e9f3ef}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}body{margin:0;font-family:"Hiragino Sans","Noto Sans JP","Yu Gothic",sans-serif;color:var(--ink);line-height:1.9;background:var(--bg);font-size:17px}
a{color:var(--main)}img{max-width:100%}.wrap{max-width:1040px;margin:auto;padding:0 20px}
header{background:#fff;border-bottom:1px solid var(--line);position:sticky;top:0;z-index:10}
header .wrap{display:flex;justify-content:space-between;align-items:center;min-height:64px;gap:12px}
.logo{font-weight:800;font-size:18px;text-decoration:none;color:var(--ink);display:flex;align-items:center;gap:10px;line-height:1.3}
.logo i{display:inline-block;width:36px;height:36px;border-radius:50%;background:var(--main);color:#fff;font-style:normal;font-size:17px;text-align:center;line-height:36px;flex:none}
.logo small{display:block;font-size:11.5px;font-weight:400;color:var(--sub)}
nav a{margin-left:16px;text-decoration:none;color:var(--ink);font-size:15px}nav a.cta{background:var(--acc);color:#24323a;padding:9px 18px;border-radius:999px;font-weight:800}
.hero{background:linear-gradient(135deg,#2f6f62,#4b9583);color:#fff;padding:72px 0 64px}
.hero .badge{display:inline-block;background:#fff;color:var(--main);font-weight:800;padding:4px 14px;border-radius:999px;font-size:14px;margin-bottom:16px}
.hero h1{font-size:clamp(27px,5vw,42px);line-height:1.45;margin:0 0 16px}.hero p{font-size:18px;opacity:.97;margin:0 0 26px;max-width:720px}
.hero ul{list-style:none;padding:0;margin:0 0 28px;display:flex;flex-wrap:wrap;gap:8px 18px;font-weight:700}.hero ul li:before{content:"✓ ";color:var(--acc)}
.btn{display:inline-block;background:var(--acc);color:#24323a;padding:15px 34px;border-radius:999px;font-weight:800;text-decoration:none;border:0;font-size:17px;cursor:pointer}
.btn.ghost{background:transparent;color:#fff;border:2px solid #fff;margin-left:8px}
section{padding:60px 0}section.white{background:#fff}h2{font-size:clamp(23px,3.5vw,29px);margin:0 0 8px;line-height:1.5}.lead{color:var(--sub);margin:0 0 26px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.grid.areas{grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:10px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px;text-decoration:none;color:var(--ink);display:block}
.card h3{margin:0 0 6px;font-size:19px;color:var(--main)}.card p{margin:0;font-size:15px;color:var(--sub)}
a.card:hover{border-color:var(--main);box-shadow:0 2px 10px rgba(47,111,98,.12)}
.area{background:#fff;border:1px solid var(--line);border-radius:10px;padding:10px;text-align:center;text-decoration:none;color:var(--ink);font-weight:700}
a.area{border-color:var(--main);color:var(--main)}a.area:hover{background:var(--soft)}.area small{display:block;font-weight:400;font-size:12px;color:var(--sub)}
.steps{counter-reset:s;list-style:none;padding:0;margin:0;display:grid;gap:12px}
.steps li{counter-increment:s;background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 18px 14px 60px;position:relative}
.steps li:before{content:counter(s);position:absolute;left:16px;top:13px;width:30px;height:30px;border-radius:50%;background:var(--main);color:#fff;text-align:center;line-height:30px;font-weight:800}
.page-head{background:#fff;border-bottom:1px solid var(--line);padding:28px 0}.page-head h1{margin:0;font-size:clamp(23px,4vw,31px);line-height:1.5}
.crumb{font-size:13px;color:var(--sub);margin-bottom:6px}.crumb a{color:var(--sub)}
.article{max-width:780px}.article h2{margin-top:2em;padding-left:12px;border-left:5px solid var(--main)}.article h3{margin-top:1.5em}
table{width:100%;border-collapse:collapse;margin:1em 0;background:#fff}th,td{border:1px solid var(--line);padding:9px 11px;text-align:left;vertical-align:top;font-size:15.5px}th{background:var(--soft)}
.tbl{overflow-x:auto}
.summary{background:#fff8e6;border-left:5px solid var(--acc);padding:14px 18px;border-radius:8px}
.meta{color:var(--sub);font-size:14px}.note{color:var(--sub);font-size:14px}
.cta-box{background:#fff;border:2px solid var(--main);border-radius:14px;padding:22px;margin:2em 0;text-align:center}.cta-box p{margin:.4em 0 1em}
details{background:#fff;border:1px solid var(--line);border-radius:10px;padding:12px 16px;margin:10px 0}summary{font-weight:700;cursor:pointer}
form label{display:block;font-weight:700;margin:20px 0 6px}form .req{background:#c8553d;color:#fff;font-size:12px;padding:1px 7px;border-radius:4px;margin-left:6px;vertical-align:2px}
form .opt{background:#9aa5ab;color:#fff;font-size:12px;padding:1px 7px;border-radius:4px;margin-left:6px;vertical-align:2px}
form input,form select,form textarea{width:100%;padding:12px;border:1px solid #c5cfca;border-radius:8px;font-size:17px;font-family:inherit;background:#fff}
form .chk label{display:inline-block;font-weight:400;margin:4px 16px 4px 0}form .chk input{width:auto;margin-right:6px;transform:scale(1.2)}
footer{background:#24323a;color:#d5dde0;padding:36px 0 90px;font-size:14px}footer a{color:#d5dde0;margin-right:16px}
.disclose{background:#fff;border:1px solid var(--line);border-radius:8px;padding:10px 14px;font-size:14px;color:var(--sub);margin:18px 0}
.fixed-cta{display:none}
.logo img{height:46px;width:auto;display:block}
.hero2{background:#fff;overflow:hidden}.hero2 .in{display:grid;grid-template-columns:1.05fr 1fr;min-height:520px}
.hero2 .txt{padding:64px 40px 56px max(20px,calc((100vw - 1040px)/2 + 20px));background:linear-gradient(160deg,#f2f8f5,#fff)}
.hero2 .badge{display:inline-block;background:var(--soft);color:var(--main);font-weight:800;padding:5px 14px;border-radius:999px;font-size:14px;margin-bottom:18px}
.hero2 h1{font-size:clamp(27px,3vw,38px);line-height:1.45;margin:0 0 18px;color:#1f3d36}.hero2 h1 em{font-style:normal;color:var(--main);background:linear-gradient(transparent 62%,#ffe3a3 62%)}
.hero2 p{font-size:17.5px;color:var(--sub);margin:0 0 22px}
.hero2 ul{list-style:none;padding:0;margin:0 0 28px;display:flex;flex-wrap:wrap;gap:10px}.hero2 ul li{background:#fff;border:1px solid var(--line);border-radius:999px;padding:6px 14px;font-weight:700;font-size:15px}.hero2 ul li:before{content:"✓ ";color:var(--main)}
.hero2 .ph{background:url(/assets/img/hero.webp) center/cover no-repeat;position:relative}
.hero2 .ph:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#f6fbf8 0,rgba(255,255,255,0) 18%)}
.btn.line{background:#fff;color:var(--main);border:2px solid var(--main);margin-left:8px}
.trust{background:var(--main);color:#fff}.trust .wrap{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;padding:18px 20px;text-align:center;font-weight:700;font-size:15px}.trust b{display:block;font-size:24px;color:var(--acc)}
.split{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center}.split img{width:100%;border-radius:18px;box-shadow:0 10px 30px rgba(36,50,58,.12);aspect-ratio:4/3;object-fit:cover}
.card.ph{padding:0;overflow:hidden}.card.ph img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}.card.ph div{padding:16px 18px}
.icon{width:46px;height:46px;border-radius:12px;background:var(--soft);display:flex;align-items:center;justify-content:center;font-size:24px;margin-bottom:10px}
.page-hero{height:220px;background-size:cover;background-position:center;position:relative}.page-hero:after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(31,61,54,.55),rgba(31,61,54,.05))}
.article img.eye{width:100%;border-radius:14px;aspect-ratio:16/7;object-fit:cover;margin:0 0 20px}
.credit{font-size:12px;color:#9aa5ab}
@media(max-width:900px){.hero2 .in{grid-template-columns:1fr}.hero2 .ph{height:260px;order:-1}.hero2 .ph:after{background:linear-gradient(0deg,#f2f8f5 0,rgba(255,255,255,0) 30%)}.hero2 .txt{padding:28px 20px 36px}.split{grid-template-columns:1fr}.trust .wrap{grid-template-columns:repeat(2,1fr)}.btn.line{margin:10px 0 0}}
@media(max-width:700px){nav{display:none}.logo{font-size:17px}.btn.ghost{margin:10px 0 0}.logo small{display:none}
.fixed-cta{display:block;position:fixed;left:0;right:0;bottom:0;background:rgba(255,255,255,.97);border-top:1px solid var(--line);padding:10px 16px;z-index:20;text-align:center}.fixed-cta .btn{display:block;padding:13px}}
"""

CSS += RICH_CSS

def head(title, desc, path, extra='', og='website'):
    url = DOM + path
    return f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{og}"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:image" content="{DOM}/assets/img/og.jpg"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/favicon.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="theme-color" content="#2f6f62">
{extra}<link rel="stylesheet" href="/assets/style.css">{js_flag()}<script src="/assets/rich.js" defer></script>
</head><body>
<header><div class="wrap"><a class="logo" href="/" aria-label="{NAME} トップ"><img src="/assets/img/logo-t.webp" alt="{NAME}" width="140" height="51"></a>
<nav><a href="/#areas">区から探す</a><a href="/guide/">施設選びガイド</a><a href="/#flow">相談の流れ</a><a href="/about.html">運営者</a><a class="cta" href="/contact.html">無料で相談</a></nav></div></header>
'''
FOOT = f'''<footer><div class="wrap">
<p><a href="/">トップ</a><a href="/#areas">区から探す</a><a href="/guide/">施設選びガイド</a><a href="/about.html">運営者情報</a><a href="/privacy.html">プライバシーポリシー</a><a href="/contact.html">ご相談フォーム</a></p>
<p>当相談室は、おつなぎした施設へのご入居が決まった場合に、施設の運営事業者から紹介料を受け取ることがあります。ご相談者さまのご負担はありません。入居の契約は、ご本人・ご家族と施設の間で直接結ばれます。</p>
<p class="credit">写真：Pexels（商用利用可のフリー素材）</p><p>© {NAME}</p></div></footer>
<div class="fixed-cta"><a class="btn" href="/contact.html">無料で入居相談する（24時間受付）</a></div>
</body></html>
'''
DISCLOSE = '<div class="disclose">【紹介料の表示】当相談室は、ご相談内容に合う老人ホーム・介護施設を探しておつなぎし、ご入居が決まった場合に施設の運営事業者から紹介料を受け取ることがあります。ご相談・施設探し・見学の日程調整は無料で、紹介料がご相談者さまの負担になることはありません。紹介料の有無や金額によって、おすすめする施設を変えることはありません。</div>'

def crumb(items):
    lis = ' › '.join(f'<a href="{u}">{t}</a>' if u else t for t,u in items)
    ld = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":t,"item":DOM+(u or '')} for i,(t,u) in enumerate(items) if u is not None or i==len(items)-1]}
    return f'<div class="crumb">{lis}</div>', '<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>\n'

def w(path, html):
    p = os.path.join(OUT, path.lstrip('/'))
    if p.endswith('/'): p += 'index.html'
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p,'w',encoding='utf-8').write(html)

CTA = f'<div class="cta-box"><b>施設探しに迷ったら、まずはご相談ください</b><p>ご本人の状態・ご予算・希望の地域を書くだけで大丈夫です。{REPLY}にメールでご返信します。</p><a class="btn" href="/contact.html">無料で入居相談する</a></div>'

# ---------- 施設の種類 ----------
TYPES = [
 ('特別養護老人ホーム（特養）','公的な介護施設。原則として要介護3以上。費用は比較的安いが、地域によっては入居まで待つことがある。'),
 ('介護付き有料老人ホーム','施設の職員が介護サービスを行う民間の施設。要介護度が上がっても住み続けやすい。'),
 ('住宅型有料老人ホーム','食事などの生活支援がある民間の施設。介護は外部の訪問介護などを利用する。'),
 ('サービス付き高齢者向け住宅（サ高住）','安否確認と生活相談が付いた賃貸住宅。自立〜軽度の方向けが多いが、介護体制は住宅ごとに違う。'),
 ('グループホーム','認知症の診断がある方が少人数で共同生活する施設。原則として施設のある区市町村に住民票がある方が対象。'),
 ('介護老人保健施設（老健）','病院を退院した後などに、在宅復帰を目指してリハビリを行う施設。長く住み続ける場所ではない。'),
]

# ---------- 区 ----------
# slug, 区名, 読み, 公開済みか, 本文（公開済みのみ）
WARDS = [('chiyoda','千代田区'),('chuo','中央区'),('minato','港区'),('shinjuku','新宿区'),('bunkyo','文京区'),('taito','台東区'),('sumida','墨田区'),('koto','江東区'),('shinagawa','品川区'),('meguro','目黒区'),('ota','大田区'),('setagaya','世田谷区'),('shibuya','渋谷区'),('nakano','中野区'),('suginami','杉並区'),('toshima','豊島区'),('kita','北区'),('arakawa','荒川区'),('itabashi','板橋区'),('nerima','練馬区'),('adachi','足立区'),('katsushika','葛飾区'),('edogawa','江戸川区')]

AREAS = {}
AREAS['edogawa'] = dict(img='care',
 title='江戸川区の老人ホーム・介護施設探し｜費用の目安・特養の申込み・相談先',
 desc='江戸川区で老人ホーム・介護施設を探す方へ。施設の種類と費用の目安、特養の申込みの流れ、区の補助制度や相談窓口、エリアごとの探し方を整理しました。無料の入居相談も受け付けています。',
 h1='江戸川区で老人ホーム・介護施設を探す方へ',
 body='''<div class="summary"><b>この記事の要点：</b>江戸川区は65歳以上の方が約14.7万人と、23区の中でも高齢者の多い区です。特養は施設ごとに申込む方式で、原則として要介護3以上が対象です。すぐに入れる施設を探す場合や、ご予算に合う民間の施設を比べたい場合は、条件を整理してから見学先を絞るのが近道です。</div>
<h2>江戸川区の高齢者の状況</h2>
<p>江戸川区の人口は約69.7万人で、そのうち65歳以上の方は約14.7万人（高齢化率 約21%）です（2025年10月 住民基本台帳）。区の計画では、高齢化率は2040年に約27.5%まで上がる見込みです。</p>
<p>施設の数も多い一方で、駅や地域によって施設の種類・費用の幅が大きく違います。「どの施設が良いか」の前に、「ご本人の状態」「ご予算」「通いやすい場所」の3つを決めると、候補を絞りやすくなります。</p>
<h2>エリアごとの探し方</h2>
<div class="tbl"><table><tr><th>エリア</th><th>主な駅</th><th>探すときのポイント</th></tr>
<tr><td>葛西・西葛西・南葛西</td><td>東西線 葛西・西葛西</td><td>都心への通勤路線沿い。ご家族が仕事帰りに面会しやすい場所を選びやすい。</td></tr>
<tr><td>小岩・北小岩・南小岩</td><td>JR総武線 小岩</td><td>駅周辺は住宅が密集。千葉県（市川市）側と合わせて探すと候補が増える。</td></tr>
<tr><td>平井・小松川</td><td>JR総武線 平井</td><td>墨田区・江東区に近い。区境をまたいだ候補も検討できる。</td></tr>
<tr><td>一之江・瑞江・船堀</td><td>都営新宿線</td><td>新宿線一本で都心に出られる。比較的落ち着いた住宅地。</td></tr>
<tr><td>篠崎・鹿骨・北葛西</td><td>都営新宿線 篠崎 ほか</td><td>駅から距離のある施設も多い。送迎や面会の交通手段も確認する。</td></tr></table></div>
<h2>施設の種類と、江戸川区での費用の目安</h2>
<p>費用は施設ごとに大きく違います。下の表はおおよその目安で、実際の金額は施設の重要事項説明書で確認してください。</p>
<div class="tbl"><table><tr><th>種類</th><th>入居時の費用</th><th>月額の目安</th><th>向いている方</th></tr>
<tr><td>特別養護老人ホーム</td><td>なし</td><td>約8〜15万円（所得・部屋のタイプで変わる）</td><td>要介護3以上で、費用を抑えたい方</td></tr>
<tr><td>介護付き有料老人ホーム</td><td>0円〜数百万円</td><td>約20〜35万円</td><td>介護が必要で、早めに入居したい方</td></tr>
<tr><td>住宅型有料老人ホーム</td><td>0円〜数十万円</td><td>約15〜25万円＋介護サービス費</td><td>介護は必要に応じて使いたい方</td></tr>
<tr><td>サ高住</td><td>敷金程度</td><td>約13〜25万円＋介護サービス費</td><td>自立〜軽度で、自由に暮らしたい方</td></tr>
<tr><td>グループホーム</td><td>0円〜数十万円</td><td>約15〜20万円</td><td>認知症の診断があり、区内に住民票がある方</td></tr></table></div>
<p class="note">※金額は東京23区東部の一般的な目安です。食費・日用品・医療費・おむつ代などは別にかかることがあります。</p>
<h2>江戸川区の特養（特別養護老人ホーム）の申込み</h2>
<ul><li>新しく入所できるのは、原則として<b>要介護3以上</b>の方です。</li>
<li>申込みは<b>施設ごと</b>に行います。複数の施設に申し込むことができます。</li>
<li>入所の順番は申込み順ではなく、介護の必要性やご家族の状況などで決まります。</li></ul>
<p>特養の空きを待つ間、民間の施設に入居して待つ方法もあります。江戸川区には、特養に入れない方が介護付有料老人ホームに入居した場合の居住費の補助制度（江戸川区特別養護老人ホーム待機者解消対策事業）があります。対象や金額は区の福祉推進課で確認してください。</p>
<h2>江戸川区の公的な相談先</h2>
<p>江戸川区では、地域包括支援センターにあたる窓口を<b>「熟年相談室」</b>と呼んでいます。介護保険の申請や、在宅介護のサービスの相談は熟年相談室やケアマネジャーに相談できます。</p>
<p>当相談室は、民間の老人ホーム・介護施設の<b>費用の比較・空き状況の確認・見学の日程調整</b>をお手伝いします。公的な窓口と合わせてご利用ください。</p>
<h2>よくあるご相談</h2>
<details><summary>病院から退院を急かされています。すぐ入れる施設はありますか？</summary><p>介護付き有料老人ホームや住宅型有料老人ホームは、空きがあれば1〜2週間程度で入居できることがあります。医療的なケア（たん吸引、胃ろう、インスリンなど）が必要な場合は、受け入れできる施設が限られるため、ご相談時にお知らせください。</p></details>
<details><summary>月15万円以内で探せますか？</summary><p>江戸川区内でも、住宅型有料老人ホームやサ高住、特養であれば候補があることがあります。介護サービス費や医療費が別にかかるため、合計の金額で比べることが大切です。</p></details>
<details><summary>江戸川区の外の施設も探してもらえますか？</summary><p>はい。葛飾区・江東区・墨田区や、千葉県の市川市・浦安市など、ご家族が通いやすい範囲でご相談に応じます。</p></details>
''')

AREAS['meguro'] = dict(img='home',
 title='目黒区の老人ホーム・介護施設探し｜費用の目安・特養の申込み・相談先',
 desc='目黒区で老人ホーム・介護施設を探す方へ。施設の種類と費用の目安、特養の申込みの条件、近くの区もあわせた探し方を整理しました。無料の入居相談も受け付けています。',
 h1='目黒区で老人ホーム・介護施設を探す方へ',
 body='''<div class="summary"><b>この記事の要点：</b>目黒区は65歳以上の方が約5.6万人（高齢化率 約19.7%）です。住宅地の地価が高いこともあり、区内の民間の施設は費用が高めになりやすい地域です。ご予算によっては、世田谷区・品川区・大田区など近くの区も合わせて探すと、候補が広がります。</div>
<h2>目黒区の高齢者の状況</h2>
<p>目黒区の人口は約28.6万人、65歳以上の方は約5.6万人です（2025年国勢調査）。区の推計では、高齢者人口は今後も増える見込みです。</p>
<h2>エリアごとの探し方</h2>
<div class="tbl"><table><tr><th>エリア</th><th>主な駅</th><th>探すときのポイント</th></tr>
<tr><td>中目黒・祐天寺・学芸大学</td><td>東急東横線</td><td>人気の住宅地で、施設の費用は高めの傾向。駅近の施設は面会しやすい。</td></tr>
<tr><td>都立大学・自由が丘・八雲</td><td>東急東横線・大井町線</td><td>落ち着いた住宅地。世田谷区側と合わせて探すと候補が増える。</td></tr>
<tr><td>目黒・不動前・洗足</td><td>JR山手線・東急目黒線</td><td>品川区側の施設も候補にしやすい。</td></tr>
<tr><td>駒場・大橋・東山</td><td>京王井の頭線・田園都市線</td><td>渋谷区・世田谷区に近い。</td></tr></table></div>
<h2>施設の種類と費用の目安</h2>
<div class="tbl"><table><tr><th>種類</th><th>入居時の費用</th><th>月額の目安</th></tr>
<tr><td>特別養護老人ホーム</td><td>なし</td><td>約8〜15万円（所得・部屋のタイプで変わる）</td></tr>
<tr><td>介護付き有料老人ホーム</td><td>0円〜数千万円</td><td>約25〜45万円</td></tr>
<tr><td>住宅型有料老人ホーム</td><td>0円〜数百万円</td><td>約20〜35万円＋介護サービス費</td></tr>
<tr><td>サ高住</td><td>敷金程度</td><td>約18〜30万円＋介護サービス費</td></tr>
<tr><td>グループホーム</td><td>0円〜数十万円</td><td>約17〜25万円</td></tr></table></div>
<p class="note">※金額は一般的な目安です。実際の金額は施設の重要事項説明書で確認してください。</p>
<h2>目黒区の特養の申込み</h2>
<p>目黒区の特養は、原則として目黒区に住民票があり、介護保険の<b>要介護3以上</b>の認定を受けた方が対象です。申込みの方法は目黒区の窓口で確認してください。</p>
<h2>近くの区も合わせて探すと</h2>
<p>目黒区内だけで探すと、費用が合わなかったり空きがなかったりすることがあります。ご家族が通える範囲であれば、世田谷区・品川区・大田区なども合わせてご相談ください。</p>
''')

# ---------- 記事 ----------
ARTICLES = []
def art(slug,title,desc,body):
    ARTICLES.append((slug,title,desc,body))

art('types','老人ホームの種類と違い｜特養・有料老人ホーム・サ高住・グループホームをやさしく比較',
 '老人ホーム・介護施設の種類ごとの違いを、入居の条件・費用・介護の体制・向いている方で比べました。初めて施設を探すご家族向けに、選び方の順番も紹介します。',
 '<div class="summary"><b>結論：</b>施設の種類は「ご本人の要介護度」「認知症の有無」「ご予算」の3つでほぼ絞れます。まずこの3つを確認してから、施設の種類を選びましょう。</div>'
 '<h2>主な施設の種類</h2><div class="tbl"><table><tr><th>種類</th><th>特徴</th></tr>'+''.join(f'<tr><th>{a}</th><td>{b}</td></tr>' for a,b in TYPES)+'</table></div>'
 '''<h2>選ぶ順番</h2><ol class="steps"><li>要介護認定を確認する（まだなら区の窓口で申請）</li><li>認知症の診断や、医療的なケア（たん吸引・胃ろう・インスリンなど）の有無を整理する</li><li>月々払える金額と、入居時に払える金額を決める</li><li>ご家族が通える範囲の地域を決める</li><li>条件に合う施設を3〜5か所に絞って見学する</li></ol>
<h2>迷いやすいポイント</h2>
<ul><li><b>介護付きと住宅型の違い：</b>介護付きは施設の職員が介護をします。住宅型は外部の介護サービスを使うため、介護が多く必要になると月額が上がりやすくなります。</li>
<li><b>サ高住は「住宅」：</b>介護の体制は住宅ごとに大きく違います。夜間の職員体制を確認しましょう。</li>
<li><b>特養は待つことがある：</b>費用は抑えられますが、すぐに入れないことがあります。待つ間に民間の施設を使う方法もあります。</li></ul>
''')

art('cost','老人ホームの費用はいくら？東京23区の月額と入居金の目安、費用を抑える方法',
 '東京23区の老人ホームの費用の目安を、施設の種類ごとに整理しました。月額に含まれるもの・含まれないもの、入居金（前払金）の考え方、費用を抑えるための制度も紹介します。',
 '''<div class="summary"><b>結論：</b>東京23区の老人ホームは、民間の施設で月額およそ15〜40万円が目安です。比べるときは「月額の表示」ではなく、介護サービス費・医療費・日用品まで含めた<b>実際に毎月出ていく金額</b>で比べましょう。</div>
<h2>施設の種類ごとの目安（東京23区）</h2>
<div class="tbl"><table><tr><th>種類</th><th>入居時の費用</th><th>月額の目安</th></tr>
<tr><td>特別養護老人ホーム</td><td>なし</td><td>約8〜15万円</td></tr>
<tr><td>介護付き有料老人ホーム</td><td>0円〜数千万円</td><td>約20〜45万円</td></tr>
<tr><td>住宅型有料老人ホーム</td><td>0円〜数百万円</td><td>約15〜35万円＋介護サービス費</td></tr>
<tr><td>サ高住</td><td>敷金程度</td><td>約13〜30万円＋介護サービス費</td></tr>
<tr><td>グループホーム</td><td>0円〜数十万円</td><td>約15〜25万円</td></tr></table></div>
<p class="note">※区や駅、部屋の広さで大きく変わります。都心・城南エリアは高め、城東・城北エリアは比較的抑えめの傾向があります。</p>
<h2>月額に含まれないことが多いもの</h2>
<ul><li>介護保険の自己負担分（住宅型・サ高住では別にかかる）</li><li>医療費・薬代、訪問診療の費用</li><li>おむつ代・日用品・理美容代</li><li>電話代・嗜好品など</li></ul>
<h2>入居金（前払金）の考え方</h2>
<p>入居金は、家賃の一部をまとめて先に払うしくみです。入居金が高いプランは月額が安く、入居金0円のプランは月額が高くなるのが一般的です。入居後すぐに退去した場合の返金のルール（いわゆる90日ルールなど）も契約前に確認しましょう。</p>
<h2>費用を抑えるための制度</h2>
<ul><li><b>高額介護サービス費：</b>介護保険の自己負担が月の上限を超えた分が戻ります。</li>
<li><b>負担限度額認定：</b>特養などで、所得に応じて居住費・食費が軽くなります。</li>
<li><b>区独自の補助：</b>区によっては、特養の待機中に有料老人ホームへ入る場合の補助などがあります。</li>
<li><b>医療費控除：</b>施設の種類によっては、介護費用の一部が医療費控除の対象になります。</li></ul>
''')

art('tokuyo-flow','特養（特別養護老人ホーム）に入るまでの流れ｜申込み方法と待っている間の選択肢',
 '特別養護老人ホームに入るための条件、申込みから入所までの流れ、待機期間の過ごし方を整理しました。東京23区で特養を探しているご家族向けです。',
 '''<div class="summary"><b>結論：</b>特養は原則として要介護3以上の方が対象で、申込み順ではなく必要性の高い方から入所が決まります。複数の施設に申し込み、待っている間の住まいも並行して考えるのが現実的です。</div>
<h2>入所の条件</h2><ul><li>原則として<b>要介護3以上</b>（要介護1・2でも、やむを得ない事情があれば特例で入所できることがあります）</li><li>65歳以上（特定の病気があれば40〜64歳でも対象）</li></ul>
<h2>申込みから入所までの流れ</h2><ol class="steps"><li>要介護認定を受ける</li><li>区の案内や施設一覧を見て、申し込む施設を選ぶ</li><li>施設（または区）に申込書を出す</li><li>施設が入所の優先度を判定する</li><li>順番が来たら面談・契約・入所</li></ol>
<h2>待っている間の選択肢</h2><ul><li>在宅介護を続け、ショートステイを利用する</li><li>老健（介護老人保健施設）でリハビリをしながら待つ</li><li>介護付き有料老人ホームや住宅型有料老人ホームに入居して待つ</li></ul>
<p>区によっては、特養を待っている方が民間の施設に入る場合の補助があります。お住まいの区の窓口で確認してください。</p>
''')

art('discharge','退院後すぐ入れる老人ホームの探し方｜病院から退院を急かされたときの進め方',
 '病院から退院を求められ、自宅で介護できないときに、すぐ入れる施設を探す手順をまとめました。医療的なケアが必要な場合の注意点や、病院の相談員との連携のしかたも紹介します。',
 '''<div class="summary"><b>結論：</b>退院まで時間がないときは、まず病院の医療ソーシャルワーカー（相談員）に相談し、必要な医療的ケアを確認します。そのうえで、空きのある介護付き・住宅型有料老人ホームを中心に、同時に複数の施設へ問い合わせるのが近道です。</div>
<h2>最初の3日でやること</h2><ol class="steps"><li>病院の相談員に、退院の予定日と、必要な医療的ケアを確認する</li><li>要介護認定がまだなら、すぐ申請する（入院中でも申請できます）</li><li>月々払える金額と、通える地域を家族で決める</li><li>条件を整理して、複数の施設に空きを問い合わせる</li></ol>
<h2>医療的なケアがある場合</h2><p>たん吸引、胃ろう、インスリン注射、在宅酸素、人工透析などが必要な場合は、受け入れできる施設が限られます。看護師の配置時間や、協力医療機関を確認しましょう。</p>
<h2>急いでいても確認したいこと</h2><ul><li>月額に含まれない費用（介護サービス費・医療費・おむつ代など）</li><li>夜間の職員体制</li><li>入居後に状態が変わったときに住み続けられるか</li><li>短期間で退去したときの返金のルール</li></ul>
''')

art('visit-checklist','老人ホーム見学のチェックリスト｜見学で確認したい15のポイント',
 '老人ホーム・介護施設を見学するときに確認したいポイントを、費用・介護体制・医療・生活・契約の5つに分けてまとめました。印刷して見学に持っていけるチェックリストです。',
 '''<div class="summary"><b>結論：</b>見学では「パンフレットに書いていないこと」を確認するのが大切です。特に、夜間の職員体制、追加でかかる費用、状態が変わったときに住み続けられるかは聞きましょう。</div>
<h2>費用</h2><ul><li>月額に含まれるもの・含まれないもの</li><li>介護サービス費・医療費・おむつ代のおおよその合計</li><li>入居金の返金のルール</li></ul>
<h2>介護の体制</h2><ul><li>夜間の職員の人数</li><li>介護が重くなったときに住み続けられるか</li><li>認知症の方への対応</li></ul>
<h2>医療</h2><ul><li>看護師がいる時間帯</li><li>協力医療機関と訪問診療の頻度</li><li>入院したときの部屋の扱い・費用</li></ul>
<h2>生活</h2><ul><li>食事（試食できるか、きざみ食などへの対応）</li><li>入浴の回数</li><li>面会・外出のルール</li><li>入居者さんの表情や、職員の声かけの様子</li></ul>
<h2>契約</h2><ul><li>重要事項説明書をもらえるか</li><li>退去を求められる条件</li><li>体験入居ができるか</li></ul>
''')

art('ninchisho-group-home','認知症の方の施設の選び方｜グループホームと他の施設の違い',
 '認知症の方が入れる施設を、グループホーム・介護付き有料老人ホーム・特養などで比べました。グループホームの入居条件、見学で確認したいこと、住み替えのタイミングの考え方も整理します。',
 '''<div class="summary"><b>結論：</b>認知症の方の施設は、「少人数で落ち着いて暮らせるか」と「状態が変わっても住み続けられるか」で選ぶと失敗しにくくなります。グループホームは認知症の方向けの少人数の住まいで、入居には条件があります。</div>
<h2>認知症の方が入りやすい施設</h2><div class="tbl"><table><tr><th>施設</th><th>特徴</th></tr>
<tr><th>グループホーム</th><td>認知症の方が、少人数（1ユニット5〜9人）で、職員と一緒に家庭的に暮らす。要支援2以上で、認知症の診断があり、施設のある市区町村に住民票があることが条件</td></tr>
<tr><th>介護付き有料老人ホーム</th><td>認知症の方に対応する施設もあるが、受け入れの程度は施設で違う</td></tr>
<tr><th>特別養護老人ホーム</th><td>原則要介護3以上。認知症の方も多く暮らす</td></tr>
<tr><th>住宅型・サ高住</th><td>介護は外部サービスを使う。認知症が進んだときの対応を事前に確認</td></tr></table></div>
<h2>グループホームを選ぶときの確認点</h2>
<ul><li>入居の条件（診断書、住民票、要支援・要介護の区分）</li><li>夜間の職員の人数と、見守りの方法</li><li>医療的なケアが必要になったときの対応（看護師の有無、協力医療機関）</li><li>看取りまで対応するか、退去になる条件は何か</li><li>日中の過ごし方（役割のある暮らし、散歩、家事の参加など）</li></ul>
<h2>在宅から施設へ移るタイミングの考え方</h2>
<p>「徘徊や夜間の見守りで、家族の睡眠が取れない」「本人も家族も疲れが限界に近い」「けがや事故のリスクが増えた」といった状況は、施設を考える材料になります。まだ決められなくても、情報を集めておくと、必要になったときに慌てずに済みます。</p>
<p class="note">認知症の診断や、入居の可否は、主治医や担当のケアマネジャー、施設の判断によります。当相談室は医療や介護の判断はしません。</p>
<p>施設の種類全体は<a href="/guide/types/">老人ホームの種類と違い</a>、見学のポイントは<a href="/guide/visit-checklist/">見学のチェックリスト</a>もご覧ください。</p>
''')

art('roken-vs-tokuyo','老健（介護老人保健施設）と特養の違い｜どちらを選ぶ？',
 '老健と特養の違いを、目的・入居できる期間・対象・費用の面から比べました。退院後の次の住まいとして、どちらを選ぶかの考え方も整理します。',
 '''<div class="summary"><b>結論：</b>老健は「在宅に戻るためのリハビリ施設」、特養は「長く暮らす生活の場」です。今の状態で目指すのが在宅復帰なら老健、長期的な生活の場を探すなら特養が基本です。</div>
<h2>2つの施設の違い</h2><div class="tbl"><table><tr><th></th><th>老健（介護老人保健施設）</th><th>特養（特別養護老人ホーム）</th></tr>
<tr><th>目的</th><td>リハビリをして、在宅復帰を目指す</td><td>常に介護が必要な方の、生活の場</td></tr>
<tr><th>期間</th><td>数か月程度が一つの目安。定期的に在宅復帰の可能性を見直す</td><td>長く暮らせる（終身の利用も想定）</td></tr>
<tr><th>対象</th><td>要介護1以上</td><td>原則、要介護3以上</td></tr>
<tr><th>医療・リハビリ</th><td>医師・看護師・リハビリ職が配置され、リハビリに力を入れる</td><td>日常の介護が中心。医療体制は老健より限られる</td></tr>
<tr><th>費用</th><td>特養と同じく、所得に応じた軽減制度がある</td><td>所得に応じた軽減制度がある</td></tr></table></div>
<p class="note">基準や運用は変わることがあります。入所の条件や費用は、施設や市区町村の窓口で確認してください。</p>
<h2>選び方の目安</h2>
<ul><li>入院後で、リハビリをして自宅に戻りたい → <b>老健</b></li><li>在宅での生活が難しく、長く暮らせる場所が必要 → <b>特養</b>（待機があるため早めの申込みを）</li><li>特養を待っている間の一時的な住まい → 老健や、民間の施設を使う方法もある</li></ul>
<h2>老健から次の施設へ</h2>
<p>老健に入った後も、在宅に戻るのが難しければ、特養や有料老人ホーム、サ高住などを検討します。早めにケアマネジャーや施設の相談員に、次の選択肢を相談しておくと安心です。</p>
<p>特養の申込みの流れは<a href="/guide/tokuyo-flow/">特養に入るまでの流れ</a>、退院を急かされている場合は<a href="/guide/discharge/">退院後すぐ入れる老人ホームの探し方</a>をご覧ください。</p>
''')

art('youkaigo-nintei-flow','要介護認定の申請から結果まで｜流れと、結果が出るまでの過ごし方',
 '要介護認定を受けるための申請の方法、訪問調査・主治医意見書・審査判定の流れ、結果が出るまでの期間、結果に納得できないときの対応を整理しました。',
 '''<div class="summary"><b>結論：</b>要介護認定は、お住まいの市区町村の窓口に申請します。結果が出るまでには、原則として申請から30日程度かかります。施設探しを急ぐ場合は、先に申請だけ済ませておくのが大切です。</div>
<h2>申請から結果までの流れ</h2><ol class="steps"><li><b>申請：</b>市区町村の介護保険の窓口（または地域包括支援センター）に、申請書と介護保険証を出す。</li><li><b>訪問調査：</b>市区町村の調査員が、ご本人の心身の状態を聞き取る。</li><li><b>主治医意見書：</b>市区町村が主治医に依頼する。かかりつけ医がいない場合は相談する。</li><li><b>審査判定：</b>調査結果と意見書をもとに、審査会で判定する。</li><li><b>結果の通知：</b>要支援1・2、要介護1〜5、または非該当のいずれかが通知される。</li></ol>
<p>申請から結果までは、法律上は原則30日以内とされています。実際の期間は市区町村や時期で変わります。</p>
<h2>結果が出るまでの間に</h2>
<ul><li>申請日にさかのぼって、介護サービスを使える場合がある（暫定のケアプラン）。窓口やケアマネジャーに確認する</li><li>入院中でも申請できる。病院の相談員に相談する</li><li>施設の見学や情報収集は、結果を待たずに始められる</li></ul>
<h2>結果に納得できないとき</h2>
<p>結果に不服がある場合は、通知を受け取った日の翌日から3か月以内に、都道府県の介護保険審査会に審査請求ができます。また、状態が変わったときは、区分変更の申請もできます。詳しい手続きは市区町村の窓口でご確認ください。</p>
<p>認定の結果が出たら、<a href="/guide/types/">老人ホームの種類と違い</a>で、結果に合う施設を確認できます。</p>
''')

art('yuryo-contract-check','有料老人ホームの契約前に確認したいこと｜重要事項説明書と前払金',
 '有料老人ホームの入居契約の前に、重要事項説明書で確認したいポイント、前払金（入居一時金）の返還のルール、入居後に契約を解除できる期間をまとめました。',
 '''<div class="summary"><b>結論：</b>契約前に、重要事項説明書を受け取り、費用・介護体制・退去条件・前払金の返還のルールを読みます。分からない点は、その場で質問して、書面で答えをもらっておくと安心です。</div>
<h2>重要事項説明書で見る項目</h2><div class="tbl"><table><tr><th>項目</th><th>確認したいこと</th></tr>
<tr><th>費用</th><td>入居時の費用、月額の内訳、介護保険の自己負担や、別にかかる費用</td></tr>
<tr><th>介護・医療の体制</th><td>職員の人数・夜間の体制、看護師の配置、協力医療機関</td></tr>
<tr><th>居室・設備</th><td>広さ、共用設備、ナースコールなどの安全面</td></tr>
<tr><th>退去の条件</th><td>退去を求められるケース、住み続けられる状態の範囲</td></tr>
<tr><th>運営法人</th><td>運営する法人の情報、過去の行政処分の有無</td></tr></table></div>
<h2>前払金（入居一時金）のしくみ</h2>
<p>前払金は、将来の家賃の一部をまとめて先に払うお金です。一定の期間で少しずつ償却され、償却されなかった分は、退去時に返還される約束になっています。初期償却（入居時にすぐ償却される割合）や、償却期間は、施設ごとに違うため、契約前に書面で確認してください。</p>
<h2>入居後すぐに契約を解除できる期間</h2>
<p>有料老人ホームでは、入居後一定の期間内（90日以内）に契約を解除した場合、前払金は原則として返還される仕組みがあります。実際の金額（実際に使った日数分の費用や、原状回復費用は差し引かれる）は施設で決まっているため、契約書で確認しましょう。</p>
<p class="note">制度や契約の内容は、施設と時期で異なります。最終的な内容は、契約書・重要事項説明書でご確認ください。当相談室は契約の当事者にはなりません。</p>
<p>見学時の質問は<a href="/guide/visit-checklist/">老人ホーム見学のチェックリスト</a>、費用の目安は<a href="/guide/cost/">老人ホームの費用はいくら？</a>もあわせてご覧ください。</p>
''')

art('taikyo-jouken-yuryo','老人ホームを退去しなくてはならないのはどんなとき？契約で確認したい条件',
 '入居後に老人ホームから退去を求められるのはどんなケースか、契約書で事前に確認したい条件、状態が変わったときの備えを整理しました。',
 '''<div class="summary"><b>結論：</b>老人ホームは、入居すれば最期まで住み続けられるとは限りません。「どんな状態になったら退去になるのか」を、契約前に書面で確認しておくことが、後悔を防ぐいちばんの方法です。</div>
<h2>退去になる可能性がある主なケース</h2>
<ul><li>費用の支払いが長く滞った</li><li>他の入居者や職員に対する迷惑行為・暴力が続いた</li><li>長期の入院で、退院の見込みがない</li><li>施設で対応できない医療的ケアが必要になった</li><li>施設側の事情による契約の終了（運営の変更など）</li></ul>
<p class="note">どのケースで退去になるかは、施設の種類・契約で違います。契約書の「契約解除」「退去」の欄を読んでください。</p>
<h2>契約前に質問したいこと</h2><ol class="steps"><li>「どんな状態になったら退去ですか」と具体的に聞く（認知症の進行、医療ケアの種類など）</li><li>入院したとき、何日まで部屋を確保できるか。その間の費用はどうなるか</li><li>看取りの対応の有無と、これまでの実績</li><li>退去になった場合の相談先と、次の施設探しの支援</li></ol>
<h2>状態が変わったときの備え</h2>
<p>在宅から施設へ移った後も、状態は変わります。ご家族で「次にどうするか」を話し合い、ケアマネジャーや施設の相談員に早めに相談しておくと、慌てずに次の選択肢を検討できます。特養や老健、有料老人ホームの違いは<a href="/guide/roken-vs-tokuyo/">老健と特養の違い</a>、施設の種類全体は<a href="/guide/types/">老人ホームの種類と違い</a>で確認できます。</p>
<p>契約前のチェックは<a href="/guide/yuryo-contract-check/">有料老人ホームの契約前に確認したいこと</a>にもまとめています。</p>
''')

art('mitori-taiou-shisetsu','看取り（ターミナルケア）に対応している老人ホームの選び方',
 '老人ホームで最期まで暮らせるかを確認するために、看取り対応の意味、施設の種類ごとの傾向、見学・契約前に聞きたい質問をまとめました。',
 '''<div class="summary"><b>結論：</b>「看取り対応あり」と書かれていても、対応の範囲は施設ごとに違います。どんな状態まで・どんな医療体制で・ご家族がどう関わるのかを、契約前に具体的に確認することが大切です。</div>
<h2>看取り対応とは</h2>
<p>病状が重くなったとき、施設の職員や協力する医師・訪問看護と連携し、できるだけ住み慣れた部屋で最期を迎えられるようにする対応です。施設によって、体制や基準が大きく異なります。</p>
<h2>種類ごとの傾向（一般的な傾向）</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>種類</th><th>傾向</th></tr>
<tr><td>特養</td><td>看取りに取り組む施設が多いとされるが、施設ごとに体制は異なる</td></tr>
<tr><td>介護付き有料老人ホーム</td><td>看護職員の配置や医療連携の体制は施設で差がある</td></tr>
<tr><td>住宅型有料・サ高住</td><td>外部の訪問診療・訪問看護と連携して対応する形が多い</td></tr>
<tr><td>グループホーム</td><td>対応する施設もあるが、医療的ケアの範囲に限りがある場合がある</td></tr></table>
<h2>見学・契約前に聞きたい質問</h2>
<ol class="steps"><li>これまでの看取りの実績（件数・どんな状態の方か）</li><li>看護職員の夜間の配置と、緊急時の連絡・医師の駆けつけ体制</li><li>対応できない医療的ケア（例：点滴、経管栄養、酸素など）があるか</li><li>最期が近づいたとき、ご家族は付き添い・宿泊できるか</li><li>看取りの方針について、本人・家族の意思をいつ、どう確認するか</li></ol>
<p class="note">医療の判断は、主治医・ケアマネジャーとご相談ください。</p>
<h2>退去の条件もあわせて確認</h2>
<p>看取り対応の有無とあわせて、どんな状態になったら退去になるのかも重要です。<a href="/guide/taikyo-jouken-yuryo/">老人ホームを退去しなくてはならないのはどんなとき？</a>と、<a href="/guide/yuryo-contract-check/">有料老人ホームの契約前に確認したいこと</a>もご覧ください。見学の確認点は<a href="/guide/visit-checklist/">見学のチェックリスト</a>にまとめています。</p>
''')

art('sako-ju-erabikata','サービス付き高齢者向け住宅（サ高住）の選び方｜向いている方と確認点',
 'サ高住の仕組み、介護サービスの受け方、費用の考え方、契約前に確認したい点を、他の施設との違いとあわせて整理しました。',
 '''<div class="summary"><b>結論：</b>サ高住は、「安否確認と生活相談」が付いた賃貸住宅で、介護が必要になったときは外部の介護サービスを使うのが基本です。要介護度が重くなったときの対応と、費用の内訳を契約前に確認しておくと安心です。</div>
<h2>サ高住の特徴</h2>
<ul><li>賃貸借契約（または利用権契約）で入居する住宅で、バリアフリーの構造</li><li>安否確認と生活相談のサービスが付く</li><li>食事、掃除、見守りなどのサービスは、住宅によってオプション</li><li>介護が必要な場合は、外部の介護事業所と契約して利用する形が基本</li></ul>
<h2>向いている方・向かない場合</h2>
<table><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<tr><th>向いている</th><td>自立〜軽い介護の方で、自由度の高い暮らしを望む方</td></tr>
<tr><th>注意が必要</th><td>介護度が重い、夜間の見守りが多く必要、認知症が進んでいる場合（住宅によって対応が異なる）</td></tr></table>
<h2>費用の見方</h2>
<p>家賃・共益費・生活支援サービス費・食費のほか、介護サービスの自己負担が別にかかります。月額の総額は、介護度や使うサービスで変わります。<a href="/guide/cost/">老人ホームの費用の目安</a>も参考にしてください。</p>
<h2>契約前に確認したいこと</h2>
<ol class="steps"><li>敷金・家賃以外に、入居時の費用がないか</li><li>夜間の職員の体制（常駐か、緊急通報か）</li><li>介護が重くなったとき、住み続けられるか</li><li>併設の介護事業所以外も選べるか</li><li>退去・住み替えのときの条件</li></ol>
<p>種類の違いは<a href="/guide/types/">老人ホームの種類と違い</a>で比べています。</p>
''')

art('kaigotsuki-vs-jutakugata','介護付き有料老人ホームと住宅型有料老人ホームの違い｜費用と介護の受け方',
 '介護付きと住宅型の違いを、介護サービスの受け方、費用の考え方、向いている方の面から整理しました。選ぶ前に確認したいことも解説します。',
 '''<div class="summary"><b>結論：</b>介護付きは、施設の職員が介護サービスを提供し、費用が定額に近い形が多いのが特徴です。住宅型は、必要な介護サービスを外部の事業所から使う形で、使う量によって費用が変わります。</div>
<h2>違いの整理</h2>
<table><colgroup><col style="width:22%"><col style="width:39%"><col style="width:39%"></colgroup>
<tr><th>項目</th><th>介護付き</th><th>住宅型</th></tr>
<tr><td>介護サービス</td><td>施設の職員が提供（特定施設入居者生活介護の指定）</td><td>外部の介護事業所と個別に契約して利用</td></tr>
<tr><td>費用の形</td><td>介護度ごとの定額で、月額の見通しが立てやすい</td><td>家賃・食費などに加え、使った介護サービス分が必要</td></tr>
<tr><td>介護が重くなったとき</td><td>施設内で対応する体制がある</td><td>サービスの量が増え、費用も増える。限界の基準を確認</td></tr></table>
<h2>どちらを選ぶかの考え方</h2>
<ul><li>今は元気で、将来に備えたい：住宅型で、必要になってから介護を足す選択肢も</li><li>すでに介護度が高い：介護付き、または特養など、介護体制を重視</li><li>費用を読みやすくしたい：定額に近い介護付き</li></ul>
<h2>確認したいこと</h2>
<p>どちらも、入居時の費用（前払金）と、退去・状態が変わったときの対応を確認してください。<a href="/guide/yuryo-contract-check/">契約前に確認したいこと</a>に詳しくまとめています。特養や老健との違いは<a href="/guide/roken-vs-tokuyo/">老健と特養の違い</a>をご覧ください。</p>
''')

art('short-stay-tsukaikata','ショートステイの使い方｜在宅介護の負担を軽くする方法と、申込みの流れ',
 'ショートステイ（短期入所）の仕組み、使える場面、申込みの流れ、利用前に確認したいことを整理しました。在宅介護を続けながら休息をとる方法として解説します。',
 '''<div class="summary"><b>結論：</b>ショートステイは、介護するご家族の用事や休息のために、数日〜数週間、施設に泊まって介護を受けられる介護保険のサービスです。ケアマネジャーに相談して早めに予約を取ると、使いやすくなります。</div>
<h2>ショートステイとは</h2>
<p>要介護・要支援の認定を受けた方が、特養などの施設に短期間宿泊するサービスです。食事・入浴・排せつなどの介護や、機能訓練を受けられます。使える日数や費用は、要介護度や支給限度額などの条件で変わります。</p>
<h2>使われる主な場面</h2>
<ul><li>介護するご家族の病気・冠婚葬祭・出張</li><li>介護の疲れで、休息が必要なとき</li><li>退院後、自宅の準備が整うまでの間</li><li>施設入居を検討していて、体験として使いたいとき</li></ul>
<h2>申込みの流れ</h2>
<ol class="steps"><li>担当のケアマネジャーに相談する（ケアプランに組み込む）</li><li>利用したい施設に、空き状況を確認して予約する</li><li>持ち物・服薬・医療情報を施設に伝える</li><li>利用後は、本人の様子をケアマネジャーと共有する</li></ol>
<h2>注意したいこと</h2>
<ul><li>人気のある時期（年末年始・連休）は、早めに予約が埋まる</li><li>食費・滞在費などは、介護保険の自己負担とは別にかかる</li><li>慣れない環境で、本人が不安になる場合がある。短い日数から試す方法も</li></ul>
<p>要介護認定がまだの場合は、<a href="/guide/youkaigo-nintei-flow/">要介護認定の申請から結果まで</a>をご覧ください。施設入居を考え始めたら、<a href="/guide/types/">施設の種類と違い</a>もあわせてご確認ください。</p>
''')

art('zaitaku-kaigo-genkai','在宅介護の限界を感じたら｜施設を考えるサインと、家族でできる準備',
 '在宅介護が難しくなってきたときのサイン、施設入居を考え始める目安、ご家族でできる準備、ケアマネジャーへの相談の仕方を整理しました。',
 '''<div class="summary"><b>結論：</b>「介護する人の心身が限界に近い」「本人の安全を守れなくなってきた」と感じたら、施設を考え始めるタイミングです。一人で抱えず、ケアマネジャーや地域包括支援センターに早めに相談してください。</div>
<h2>施設を考え始めるサインの例</h2>
<ul><li>介護する人の睡眠不足・疲れが続き、体調をくずしている</li><li>夜間の見守りや排せつの介助が増え、休めない</li><li>転倒や徘徊など、本人の安全に不安がある</li><li>仕事や自分の生活との両立が難しい</li><li>介護で、家族の関係がぎくしゃくしてきた</li></ul>
<h2>家族でできる準備</h2>
<ol class="steps"><li><b>状況を書き出す</b>：いつ・何に困っているかを記録する</li><li><b>家族で話し合う</b>：誰が何をどこまでできるか、費用はどう分担するか</li><li><b>相談する</b>：ケアマネジャー・地域包括支援センターに現状を伝える</li><li><b>情報を集める</b>：費用・施設の種類・見学を、早めに</li></ol>
<h2>施設以外の選択肢も</h2>
<p>デイサービスやショートステイを増やす、訪問介護を入れるなどで、在宅を続けられる場合もあります。<a href="/guide/short-stay-tsukaikata/">ショートステイの使い方</a>も参考にしてください。</p>
<h2>本人の気持ちを大切に</h2>
<p>ご本人が施設を望まないこともあります。いきなり決めず、見学や体験から始める方法があります。<a href="/guide/visit-checklist/">見学のチェックリスト</a>と、<a href="/guide/ninchisho-group-home/">認知症の方の施設の選び方</a>もご覧ください。</p>
''')

art('fufu-nyukyo-shisetsu','夫婦で一緒に入れる老人ホームの探し方｜2人部屋の考え方と確認したい条件',
 '夫婦で一緒に老人ホームへ入居したいときの探し方、2人部屋・隣同士の部屋の考え方、要介護度が違う場合の注意、確認したい条件を整理しました。',
 '''<div class="summary"><b>結論：</b>夫婦で一緒に入れる施設は、<b>居室の形（2人部屋・隣室）と、片方の介護度が変わったときの対応</b>が選ぶポイントです。施設の種類や空き状況で選択肢が変わるため、早めに条件を整理して、複数の施設を比べましょう。</div>
<h2>夫婦入居の主な形</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>形</th><th>特徴</th></tr>
<tr><td>2人部屋（夫婦部屋）</td><td>同じ部屋で暮らせる。数が少なく、空きを待つ場合がある</td></tr>
<tr><td>隣り合う個室</td><td>プライバシーを保ちつつ、近くで過ごせる</td></tr>
<tr><td>別々の施設</td><td>介護度が大きく異なる場合などに、選ぶ方法もある</td></tr></table>
<h2>施設の種類ごとの傾向（一般的な傾向）</h2>
<ul><li>有料老人ホーム・サ高住：夫婦で入れる部屋がある施設が見られる</li><li>特養：原則として、要介護3以上など、入居条件があり、夫婦での入居は施設で異なる</li><li>グループホーム：認知症の診断など、条件がある</li></ul>
<p>種類ごとの違いは<a href="/guide/types/">老人ホームの種類と違い</a>で整理しています。</p>
<h2>確認したいこと</h2>
<ol class="steps"><li>夫婦が同じ部屋に入れる条件（年齢・要介護度・健康状態）</li><li>片方の介護度が上がったとき、同じ部屋に住み続けられるか</li><li>片方が入院・亡くなったとき、部屋や費用がどうなるか</li><li>2人分の費用の合計と、入居一時金の扱い</li></ol>
<p>退去の条件は<a href="/guide/taikyo-jouken-yuryo/">老人ホームを退去しなくてはならないのはどんなとき？</a>、契約前の確認は<a href="/guide/yuryo-contract-check/">有料老人ホームの契約前に確認したいこと</a>、費用は<a href="/guide/cost/">老人ホームの費用の目安</a>をご覧ください。</p>
''')

art('tokuyo-machi-kikan','特養の待機期間はどのくらい？待っている間にできることと、他の選択肢',
 '特別養護老人ホーム（特養）の申込みから入居までの待機の考え方、優先される事情、待っている間にできること、他の施設を検討する目安を整理しました。',
 '''<div class="summary"><b>結論：</b>特養は、費用が比較的抑えやすい一方、<b>待機が長くなる地域・施設があります</b>。待機期間は一律に言えないため、申込み先の施設に状況を聞きつつ、待っている間の過ごし方と、他の施設の検討を並行して進めるのが現実的です。</div>
<h2>特養の入居条件の考え方</h2>
<p>特養は、原則として、要介護3以上の方が対象です（やむを得ない事情がある場合は、要介護1・2でも対象になる特例があります）。申込みの順番だけでなく、介護の必要性や家庭の状況を点数にして、入居の優先度を決める施設が多くあります。</p>
<h2>待っている間にできること</h2>
<ol class="steps"><li>複数の特養に申し込む（申込みの数に決まりはなく、施設ごとの条件を確認）</li><li>ケアマネジャーに、申込み状況と、在宅の支援について相談する</li><li>ショートステイを利用して、介護の負担を減らす（<a href="/guide/short-stay-tsukaikata/">ショートステイの使い方</a>）</li><li>他の種類の施設も、並行して検討する</li></ol>
<h2>他の選択肢</h2>
<table><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<tr><th>施設</th><th>特徴</th></tr>
<tr><td>老健</td><td>在宅復帰を目指す施設。期間に目安がある（<a href="/guide/roken-vs-tokuyo/">老健と特養の違い</a>）</td></tr>
<tr><td>有料老人ホーム・サ高住</td><td>費用は高めだが、入居までの期間が短い場合がある</td></tr>
<tr><td>グループホーム</td><td>認知症の方向け（<a href="/guide/ninchisho-group-home/">認知症の方の施設の選び方</a>）</td></tr></table>
<p>申込みの流れは<a href="/guide/tokuyo-flow/">特養に入るまでの流れ</a>、退院が決まっている場合は<a href="/guide/discharge/">退院後すぐ入れる老人ホームの探し方</a>もご覧ください。</p>
''')

art('nyukyo-ichijikin-shokyaku','老人ホームの入居一時金とは？償却と、途中で退去したときの返還の考え方',
 '有料老人ホームの入居一時金（前払金）の仕組み、初期償却と償却期間、短期間で退去した場合の返還の考え方、契約前の確認点を整理しました。',
 '''<div class="summary"><b>結論：</b>入居一時金は、家賃などを前払いする仕組みで、<b>「初期償却」と「償却期間」</b>によって、途中で退去したときに戻る金額が変わります。契約書と重要事項説明書で、返還の計算方法を確認しておくことが大切です。</div>
<h2>入居一時金（前払金）とは</h2>
<p>入居時にまとめて支払う費用で、将来の家賃や居住費の一部を前払いする性質があります。施設によって、一時金が不要で月額払いのみの施設もあります。</p>
<h2>初期償却と償却期間</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>用語</th><th>意味</th></tr>
<tr><td>初期償却</td><td>入居時に、一時金の一定割合を施設が受け取り、返還の対象にならない部分</td></tr>
<tr><td>償却期間</td><td>残りの金額を、一定の期間で月ごとに償却していく期間</td></tr>
<tr><td>返還金</td><td>退去・死亡のとき、未償却の残りが戻る金額</td></tr></table>
<h2>短期間で退去する場合</h2>
<p>入居後の一定期間内（目安として、入居後3か月以内）に契約を解除した場合は、一時金が一定の範囲で返還される取り決めが、制度として設けられています。具体的な期間・条件・金額の計算は、契約書で確認してください。</p>
<h2>契約前に聞きたいこと</h2>
<ol class="steps"><li>初期償却の割合と、償却期間は何年か</li><li>途中退去・死亡のとき、返還金の計算方法</li><li>一時金が戻る時期と、手続き</li><li>保全措置（施設が倒産した場合の備え）の有無</li></ol>
<p>全体の確認点は<a href="/guide/yuryo-contract-check/">有料老人ホームの契約前に確認したいこと</a>、費用の考え方は<a href="/guide/cost/">老人ホームの費用の目安</a>をご覧ください。</p>
''')

art('kaigo-hoken-futan-wariai','介護保険の自己負担割合（1〜3割）と、施設費用の見通しの立て方',
 '介護保険サービスの自己負担割合が1〜3割に分かれる仕組み、施設費用で自己負担の対象になる部分とならない部分、確認の方法を整理しました。',
 '''<div class="summary"><b>結論：</b>介護保険のサービスは、所得などに応じて、自己負担が<b>1割・2割・3割</b>のいずれかになります。ただし、施設の費用のうち、食費・居住費・日常生活費などは、介護保険の対象外の部分もあります。まず自分の負担割合を確認し、施設の見積もりで内訳を見ましょう。</div>
<h2>負担割合の確認方法</h2>
<ul><li>要介護認定を受けると、「介護保険負担割合証」が届く</li><li>負担割合は、前年の所得などをもとに、毎年見直される</li><li>わからない場合は、市区町村の介護保険の窓口、またはケアマネジャーに確認する</li></ul>
<h2>施設費用の内訳のイメージ</h2>
<table><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<tr><th>項目</th><th>介護保険の自己負担</th></tr>
<tr><td>介護サービス費</td><td>負担割合に応じた自己負担（1〜3割）</td></tr>
<tr><td>居住費（家賃）・食費</td><td>施設による。介護保険の対象外の場合が多い</td></tr>
<tr><td>日常生活費</td><td>日用品・理美容代など。実費</td></tr>
<tr><td>医療費</td><td>別途、医療保険の自己負担</td></tr></table>
<h2>見積もりで確認すること</h2>
<ol class="steps"><li>月額の中の、介護サービス費と、それ以外の費用の内訳</li><li>負担割合が変わった場合の、月額の変化</li><li>加算（人員配置・サービスの内容による追加）の有無</li></ol>
<p>負担が大きくなったときの軽減制度は、市区町村の窓口やケアマネジャーに確認できます。費用の全体像は<a href="/guide/cost/">老人ホームの費用の目安</a>、認定の流れは<a href="/guide/youkaigo-nintei-flow/">要介護認定の申請から結果まで</a>をご覧ください。</p>
<p class="note">制度の内容や金額は変わることがあります。最新の情報は、お住まいの市区町村の窓口でご確認ください。</p>
''')

art('kaigo-hiyou-gen-seido','施設の費用が負担になったときに確認したい制度｜高額介護サービス費など',
 '老人ホーム・介護サービスの費用の負担を軽くする可能性のある制度（高額介護サービス費、負担軽減の仕組みなど）の考え方と、相談先を整理しました。',
 '''<div class="summary"><b>結論：</b>介護の費用が重いときは、<b>「高額介護サービス費」など、負担を軽くする制度</b>が使える場合があります。対象や金額は、世帯の所得や施設の種類で変わるため、市区町村の窓口やケアマネジャーに、早めに相談してください。</div>
<h2>確認したい制度の例</h2>
<table><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<tr><th>制度</th><th>内容の目安</th></tr>
<tr><td>高額介護サービス費</td><td>1か月の介護サービスの自己負担が、世帯の上限額を超えた分が、あとから払い戻される仕組み</td></tr>
<tr><td>特定入所者介護サービス費</td><td>特養などの施設で、所得が低い方の食費・居住費の負担を軽くする仕組み（条件あり）</td></tr>
<tr><td>医療費の控除など</td><td>医療・介護の費用は、税の控除の対象になる場合がある</td></tr></table>
<p>上限額や条件は、所得や世帯の状況で変わります。具体的な金額は、市区町村の介護保険の窓口でご確認ください。</p>
<h2>申請と相談の進め方</h2>
<ol class="steps"><li>ケアマネジャーに、費用の負担が重いことを相談する</li><li>市区町村の介護保険の窓口で、対象になる制度と、申請方法を聞く</li><li>必要な書類（所得・通帳の写しなど）を準備する</li><li>申請が必要な制度は、期限に注意する</li></ol>
<h2>費用を見直す視点</h2>
<ul><li>施設の種類を見直す（特養・老健・サ高住など）</li><li>月額の内訳を確認し、不要なオプションがないかを確認する</li><li>在宅サービスとの組み合わせを検討する</li></ul>
<p>費用の全体像は<a href="/guide/cost/">老人ホームの費用の目安</a>、自己負担割合は<a href="/guide/kaigo-hoken-futan-wariai/">介護保険の自己負担割合</a>、種類の違いは<a href="/guide/types/">老人ホームの種類と違い</a>をご覧ください。</p>
<p class="note">制度は変わることがあります。最新の内容は、窓口でご確認ください。</p>
''')

art('kengaku-fukusou-mochimono','老人ホーム見学の服装・持ち物・当日の動き方｜聞き忘れを防ぐ準備',
 '老人ホームの見学に行くときの服装、持ち物、当日の流れ、確認しておきたい時間帯や質問を整理しました。ご本人と家族の準備にお使いください。',
 '''<div class="summary"><b>結論：</b>見学は、<b>動きやすい服装と、聞きたいことのメモ</b>があれば十分です。できれば、食事や活動の時間帯に合わせて訪問し、職員の対応・入居者の様子・においや清潔さを、自分の目で確かめましょう。</div>
<h2>持ち物のチェック</h2>
<table><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<tr><th>持ち物</th><th>理由</th></tr>
<tr><td>質問のメモ・筆記用具</td><td>聞き忘れを防ぐ。回答をその場で書き留める</td></tr>
<tr><td>ご本人の状態が分かるメモ</td><td>要介護度、持病、服薬、困りごとを伝えやすい</td></tr>
<tr><td>介護保険証の写し（あれば）</td><td>要介護度の確認や、費用の説明で使うことがある</td></tr>
<tr><td>スマートフォン・カメラ</td><td>撮影してよいか、先に確認してから使う</td></tr>
<tr><td>室内用の靴・靴下</td><td>脱ぎ履きしやすいものが便利</td></tr></table>
<h2>服装の考え方</h2>
<ul><li>動きやすく、清潔感のある服装で十分</li><li>強い香水は控える（においに敏感な入居者がいる）</li><li>居室や設備の見学で歩くため、歩きやすい靴で</li></ul>
<h2>当日の動き方</h2>
<ol class="steps"><li>可能なら、昼食の時間帯など、普段の様子が分かる時間に予約する</li><li>居室・食堂・浴室・共用部を、順に見せてもらう</li><li>職員が入居者にどう声をかけているかを見る</li><li>費用の内訳と、契約までの流れを、最後に確認する</li></ol>
<p>聞くべき項目の一覧は<a href="/guide/visit-checklist/">施設見学のチェックリスト</a>、費用の見方は<a href="/guide/cost/">老人ホームの費用の目安</a>をご覧ください。</p>
''')

art('ninchisho-shoki-soudan','認知症かもしれないと思ったら｜最初の相談先と、施設探しの前にできること',
 '家族の物忘れが気になり始めたときの相談先（地域包括支援センター・かかりつけ医など）と、受診・介護の準備、施設探しの考え方を整理しました。',
 '''<div class="summary"><b>結論：</b>認知症かもしれないと感じたら、<b>まず「地域包括支援センター」か、かかりつけ医に相談</b>してください。早めに相談することで、受診や介護サービスの準備を、落ち着いて進められます。診断は、医療機関で行います。</div>
<h2>最初の相談先</h2>
<table><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<tr><th>相談先</th><th>できること</th></tr>
<tr><td>地域包括支援センター</td><td>介護や暮らしの総合相談。介護保険の申請の案内</td></tr>
<tr><td>かかりつけ医</td><td>最初の受診。専門の医療機関への紹介</td></tr>
<tr><td>市区町村の窓口</td><td>介護保険や、地域のサービスの情報</td></tr></table>
<h2>相談の前にメモしておくこと</h2>
<ul><li>気になる変化（いつ頃から、どんな場面で）</li><li>持病、服用中の薬</li><li>困っていること（火の消し忘れ、金銭管理、外出など）</li></ul>
<h2>進める順番</h2>
<ol class="steps"><li>相談先に連絡し、受診や介護保険の申請について聞く</li><li>必要に応じて、要介護認定の申請をする（<a href="/guide/youkaigo-nintei-flow/">要介護認定の流れ</a>）</li><li>在宅での暮らしを続けられるかを、家族とケアマネジャーで検討する</li><li>難しくなったら、施設の種類を比べる（<a href="/guide/ninchisho-group-home/">認知症とグループホーム</a>）</li></ol>
<p>在宅介護の限界の考え方は<a href="/guide/zaitaku-kaigo-genkai/">在宅介護の限界</a>もご覧ください。</p>
<p class="note">認知症の診断や治療は、医療機関で行います。ここでは、一般的な相談の進め方を整理しています。</p>
''')

art('seikatsuhogo-shisetsu-nyukyo','生活保護を受けている場合や、費用が心配な場合の施設探し｜相談の進め方',
 '生活保護を受けている方や、費用の面で不安がある方が施設を探すときの、相談先・施設の選択肢・確認点を整理しました。',
 '''<div class="summary"><b>結論：</b>費用に不安があっても、施設の選択肢がなくなるわけではありません。<b>市区町村の福祉の窓口やケアマネジャーに、早めに相談</b>し、受け入れ可能な施設の種類や、使える制度を確認しましょう。受け入れの条件は、施設や地域で異なります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<tr><th>項目</th><th>内容</th></tr>
<tr><td>相談先</td><td>市区町村の福祉の窓口、地域包括支援センター、ケアマネジャー</td></tr>
<tr><td>施設の種類</td><td>特別養護老人ホームなど、費用の負担を抑えやすい施設の可能性。受け入れ条件は施設ごとに確認</td></tr>
<tr><td>負担を軽くする制度</td><td>（<a href="/guide/kaigo-hiyou-gen-seido/">高額介護サービス費など</a>）。対象は状況で変わる</td></tr></table>
<h2>進める順番</h2>
<ol class="steps"><li>担当の窓口・ケアマネジャーに、状況を正直に相談する</li><li>要介護認定を受けているか確認する（まだなら申請する）</li><li>受け入れ可能な施設の種類と、空き状況を聞く</li><li>見学し、費用の内訳と、契約の条件を確認する</li></ol>
<h2>気をつけたいこと</h2>
<ul><li>入居一時金や、保証人の条件が、施設ごとに違う</li><li>待機が必要になる場合がある（<a href="/guide/tokuyo-machi-kikan/">特養の待機期間</a>）</li><li>その場で契約を迫られても、持ち帰って確認する</li></ul>
<p>施設の種類の違いは<a href="/guide/types/">老人ホームの種類と違い</a>をご覧ください。</p>
<p class="note">制度の対象や条件は、状況や自治体で変わります。最新の内容は、窓口でご確認ください。</p>
''')

art('iryo-taiou-shisetsu-erabikata','持病・医療的なケアが必要な方の施設選び｜確認したい対応範囲',
 '持病や医療的なケア（たんの吸引・経管栄養・インスリンなど）が必要な方が施設を選ぶときに、事前に確認したい対応範囲と質問例を整理しました。',
 '''<div class="summary"><b>結論：</b>医療的なケアが必要な場合、<b>施設ごとに「できること」が大きく違います</b>。入居を決める前に、必要なケアの内容を具体的に伝え、対応できるか、できない場合はどうなるかを、書面で確認してください。</div>
<h2>確認したい項目</h2>
<table><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<tr><th>項目</th><th>確認すること</th></tr>
<tr><td>必要なケアの対応</td><td>たん吸引・経管栄養・インスリン注射・酸素など、必要なケアに対応できるか</td></tr>
<tr><td>看護職員の体制</td><td>看護師が常駐する時間帯、夜間の体制</td></tr>
<tr><td>協力医療機関</td><td>提携する病院・診療所、往診の有無</td></tr>
<tr><td>急変時の対応</td><td>救急搬送の流れ、家族への連絡方法</td></tr>
<tr><td>退去の条件</td><td>状態が変わったとき、住み続けられるか</td></tr></table>
<h2>質問の例</h2>
<ul><li>今のケアは、そのまま続けられますか</li><li>状態が重くなったとき、どこまで対応できますか</li><li>入院した場合、部屋はどうなりますか</li></ul>
<h2>進め方</h2>
<ol class="steps"><li>主治医・ケアマネジャーに、必要なケアの内容を整理してもらう</li><li>候補の施設へ、具体的に伝えて、対応可否を聞く</li><li>見学し、医療体制の説明を受ける</li><li>契約前に、重要事項説明書で再確認する</li></ol>
<p>看取りの対応は<a href="/guide/mitori-taiou-shisetsu/">看取りに対応している施設の選び方</a>、種類の違いは<a href="/guide/kaigotsuki-vs-jutakugata/">介護付きと住宅型の違い</a>もご覧ください。</p>
''')

art('nyukyo-mimoto-hoshounin','老人ホームの入居で求められる身元保証人とは｜いない場合の考え方と相談先',
 '老人ホームの入居時に求められる身元保証人・連帯保証人の役割と、保証人を立てられない場合の考え方、確認点を整理しました。',
 '''<div class="summary"><b>結論：</b>施設によっては、入居時に<b>身元保証人（身元引受人）</b>を求められます。立てられない場合でも、<b>保証人が不要な施設や、代わりの仕組み</b>を用意している施設があるため、まず相談してみましょう。条件は施設ごとに異なります。</div>
<h2>保証人に求められる主な役割</h2>
<table><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<tr><th>役割</th><th>内容の例</th></tr>
<tr><td>緊急時の連絡</td><td>体調の急変や、事故のときの連絡先</td></tr>
<tr><td>費用の支払い</td><td>支払いが滞った場合の対応</td></tr>
<tr><td>退去・死亡時の対応</td><td>荷物の引き取り、手続きの窓口</td></tr></table>
<h2>保証人を立てられないとき</h2>
<ul><li>親族以外でも認められるかを、施設に確認する</li><li>保証人が不要な施設、保証会社や専門の事業者を利用できる施設を探す</li><li>成年後見の制度など、専門家への相談も検討する</li></ul>
<h2>確認したいこと</h2>
<ol class="steps"><li>契約書に書かれた、保証人の責任の範囲</li><li>保証人を変更できるかどうか</li><li>代わりの仕組みを使う場合の費用</li></ol>
<p>契約の確認点は<a href="/guide/yuryo-contract-check/">有料老人ホームの契約で確認したいこと</a>、退去の条件は<a href="/guide/discharge/">退去・住み替えの考え方</a>をご覧ください。</p>
<p class="note">法的な判断が必要な場合は、専門家にご相談ください。</p>
''')

art('menkai-kazoku-shisetsu','施設に入居した家族との面会｜頻度・時間・持ち物と、離れて暮らす家族ができること',
 '老人ホームに入居した家族との面会について、事前に確認したい面会のルール、訪問の頻度の考え方、持ち物、離れて暮らす場合の連絡の工夫を整理しました。',
 '''<div class="summary"><b>結論：</b>面会のルールは<b>施設ごとに違い</b>、時間帯・予約の要否・人数などの決まりがあります。入居前に確認し、無理のない頻度で、ご本人の様子を見に行けるよう、家族で役割を決めておくと安心です。</div>
<h2>入居前に確認したい面会のルール</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>確認すること</th></tr>
<tr><td>時間帯</td><td>面会できる曜日・時間</td></tr>
<tr><td>予約</td><td>事前の連絡が必要か</td></tr>
<tr><td>人数・場所</td><td>同時に面会できる人数、居室か共用スペースか</td></tr>
<tr><td>感染対策</td><td>体調確認、マスクなどの決まり</td></tr>
<tr><td>差し入れ</td><td>食べ物・花・日用品の持ち込みの可否</td></tr></table>
<h2>頻度の考え方</h2>
<ul><li>入居直後は、環境に慣れるまで、短くてもこまめに顔を見せる</li><li>遠方の家族は、訪問のほかに、電話・手紙・ビデオ通話を組み合わせる</li><li>家族の間で、訪問の当番を決めておく</li></ul>
<h2>面会のときに見ておきたいこと</h2>
<ol class="steps"><li>ご本人の表情・食事・体重・身だしなみの変化</li><li>居室の清潔さ、においの有無</li><li>職員への、ご本人の様子の確認と、気づいた点の相談</li></ol>
<p>施設選びの確認点は<a href="/guide/visit-checklist/">施設見学のチェックリスト</a>、入居後の住み替えは<a href="/guide/discharge/">退去・住み替えの考え方</a>をご覧ください。</p>
''')

art('shisetsu-kujou-soudan-saki','施設のサービスに不安・不満があるときの相談先｜まず施設へ、それでも解決しないとき',
 '老人ホームのサービスや対応に不安・不満があるときの、伝え方、記録の残し方、施設内外の相談窓口の考え方を整理しました。',
 '''<div class="summary"><b>結論：</b>不安や不満は、<b>まず施設の担当者に具体的に伝え</b>、それでも改善しない場合に、<b>外部の相談窓口</b>を利用するのが基本の流れです。気になる点は、日時・内容を、メモで残しておきましょう。</div>
<h2>相談の流れ</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>段階</th><th>内容</th></tr>
<tr><td>1. 施設の担当者</td><td>職員・ケアマネジャー・施設長へ、具体的に伝える</td></tr>
<tr><td>2. 施設の相談窓口</td><td>苦情の受付窓口がある場合、書面や面談で伝える</td></tr>
<tr><td>3. 外部の窓口</td><td>市区町村の介護保険の窓口や、地域包括支援センターなどに相談する</td></tr></table>
<h2>伝えるときのコツ</h2>
<ul><li>「いつ・どこで・何があったか」を、事実で伝える</li><li>感情的にならず、どうしてほしいかを、添える</li><li>日時・職員名・やり取りを、メモや写真で残す</li></ul>
<h2>外部に相談する前に</h2>
<ol class="steps"><li>契約書や重要事項説明書の該当部分を確認する（<a href="/guide/yuryo-contract-check/">有料老人ホームの契約確認</a>）</li><li>家族で、どうなれば解決とするかを、整理する</li><li>住み替えも選択肢に入れる場合は、条件を確認する（<a href="/guide/discharge/">退去・住み替え</a>）</li></ol>
<p>施設の種類と体制の違いは<a href="/guide/types/">老人ホームの種類と違い</a>もご覧ください。</p>
''')

art('short-stay-kara-nyukyo','ショートステイから入居につなげる考え方｜お試しと入居の違い、確認したいこと',
 'ショートステイを利用してから施設入居を検討するときの、メリット・注意点、入居との違い、進め方を整理しました。',
 '''<div class="summary"><b>結論：</b>ショートステイは、<b>施設の雰囲気や、ご本人との相性を知る機会</b>になりますが、入居とは条件や費用の扱いが異なります。その施設へ入居できる保証ではないため、早めに入居の希望を伝え、手続きを並行して進めましょう。</div>
<h2>ショートステイと入居の違い</h2>
<table><colgroup><col style="width:24%"><col style="width:38%"><col style="width:38%"></colgroup>
<tr><th>項目</th><th>ショートステイ</th><th>入居</th></tr>
<tr><td>期間</td><td>短期間の滞在</td><td>継続して暮らす</td></tr>
<tr><td>契約</td><td>利用ごとの手続き</td><td>入居契約</td></tr>
<tr><td>費用</td><td>利用日数に応じた支払い</td><td>入居一時金・月額費用など</td></tr></table>
<h2>利用してみて確認したいこと</h2>
<ul><li>ご本人が、落ち着いて過ごせたか</li><li>食事・入浴・夜間の対応</li><li>職員の声かけ・連絡の丁寧さ</li><li>体調の変化と、そのときの対応</li></ul>
<h2>進め方</h2>
<ol class="steps"><li>ケアマネジャーに、入居を検討していることを伝える</li><li>ショートステイ中に、入居の条件・空き状況を、施設に確認する</li><li>複数の施設を比べる（<a href="/guide/types/">老人ホームの種類と違い</a>）</li></ol>
<p>ショートステイの使い方は<a href="/guide/short-stay-tsukaikata/">ショートステイの使い方</a>、在宅介護の限界は<a href="/guide/zaitaku-kaigo-genkai/">在宅介護の限界</a>をご覧ください。</p>
''')

art('jutakugata-hiyou-kangaekata','住宅型有料老人ホームの費用の考え方｜月額の内訳と、介護サービス費が変わる理由',
 '住宅型有料老人ホームの費用の内訳（家賃・食費・管理費・介護サービス費など）と、利用するサービスで月額が変わる理由、確認点を整理しました。',
 '''<div class="summary"><b>結論：</b>住宅型有料老人ホームの月額は、<b>施設に支払う費用</b>と、<b>外部の介護サービスの利用料</b>に分かれることが多く、使うサービスの量で総額が変わります。見学のときは、「今の状態で、月にいくらかかるか」を、具体的に試算してもらいましょう。</div>
<h2>月額費用の内訳</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>内容</th></tr>
<tr><td>家賃・管理費</td><td>居室や共用部の利用料</td></tr>
<tr><td>食費</td><td>食事の提供にかかる費用</td></tr>
<tr><td>生活支援の費用</td><td>見守り・安否確認などのサービス</td></tr>
<tr><td>介護サービス費</td><td>外部の事業所から受ける介護の自己負担分（利用量で変わる）</td></tr>
<tr><td>その他</td><td>医療費・日用品・理美容など</td></tr></table>
<h2>確認したいこと</h2>
<ul><li>要介護度が上がったとき、月額がどう変わるか</li><li>日中・夜間に、どのくらいの介護を受けられるか</li><li>費用の内訳が、書面で示されているか</li></ul>
<h2>試算の頼み方</h2>
<ol class="steps"><li>ご本人の要介護度・今必要な介護を、伝える</li><li>ケアマネジャーが作る計画で、利用するサービスを、確認する</li><li>月額の総額を、書面で出してもらう</li></ol>
<p>種類の違いは<a href="/guide/kaigotsuki-vs-jutakugata/">介護付きと住宅型の違い</a>、費用の全体像は<a href="/guide/cost/">老人ホームの費用の目安</a>、負担割合は<a href="/guide/kaigo-hoken-futan-wariai/">介護保険の自己負担割合</a>をご覧ください。</p>
''')

art('nyuin-go-shisetsu-modoreru','入院したら施設の部屋はどうなる？退院後の戻り方と、契約で確認したいこと',
 '施設の入居者が入院した場合の、部屋の扱い・費用・退院後の受け入れについて、契約前に確認したいことを整理しました。',
 '''<div class="summary"><b>結論：</b>入院したときの<b>部屋の確保・費用の扱い・退院後の受け入れ</b>は、施設や契約で異なります。入居前に確認し、書面で残しておくと、いざというときに慌てずに済みます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>確認すること</th></tr>
<tr><td>部屋の確保</td><td>入院中に、部屋を何日まで確保できるか</td></tr>
<tr><td>費用</td><td>入院中も、家賃・管理費がかかるか。食費の扱い</td></tr>
<tr><td>退院後の受け入れ</td><td>医療的なケアが必要になったときに、戻れるか</td></tr>
<tr><td>退去の条件</td><td>入院が長引いた場合の取り決め</td></tr></table>
<h2>医療の体制もあわせて確認</h2>
<ul><li>協力医療機関や、往診の体制（<a href="/guide/iryo-taiou-shisetsu-erabikata/">持病・医療的なケアが必要な方の施設選び</a>）</li><li>急変時の連絡方法と、家族への連絡の順番</li></ul>
<h2>契約前の進め方</h2>
<ol class="steps"><li>重要事項説明書で、入院時の扱いを確認する</li><li>不明な点は、書面やメールで回答をもらう</li><li>家族で、入院時の連絡体制を決めておく</li></ol>
<p>契約の確認点は<a href="/guide/yuryo-contract-check/">有料老人ホームの契約で確認したいこと</a>、退去の考え方は<a href="/guide/discharge/">退去・住み替えの考え方</a>、身元保証は<a href="/guide/nyukyo-mimoto-hoshounin/">身元保証人の考え方</a>をご覧ください。</p>
''')

art('sako-ju-hiyou-kangaekata','サービス付き高齢者向け住宅（サ高住）の費用の考え方｜初期費用・月額・介護サービス費',
 'サ高住に入居するときの初期費用（敷金など）、月額の内訳、介護サービス費が別にかかる仕組みと、見学時に確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>サ高住の費用は、<b>家賃などの住まいの費用</b>と、<b>必要に応じて使う介護サービス費</b>に分かれます。「月額がいくらか」だけでなく、<b>今の状態で、介護を受けた場合の総額</b>を試算してもらいましょう。</div>
<h2>費用の内訳</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>内容</th></tr>
<tr><td>初期費用</td><td>敷金など。入居一時金を設けている住宅もあるため、契約書で確認</td></tr>
<tr><td>家賃・共益費</td><td>住まいの利用料。地域や広さで差がある</td></tr>
<tr><td>生活支援サービス費</td><td>安否確認・生活相談など、住宅の基本サービス</td></tr>
<tr><td>食費</td><td>食事を頼む場合にかかる費用</td></tr>
<tr><td>介護サービス費</td><td>外部の事業所を使った分の自己負担（利用量で変わる）</td></tr></table>
<h2>見学のときに確認したいこと</h2>
<ul><li>月額に含まれるサービスと、別料金のサービスの区別</li><li>要介護度が上がったときの、費用と対応</li><li>夜間の見守りや、緊急時の対応</li></ul>
<h2>試算の頼み方</h2>
<ol class="steps"><li>ご本人の要介護度と、今必要な介護を伝える</li><li>ケアマネジャーのプランで、サービスの量を確認する</li><li>月額の総額を、書面で出してもらう</li></ol>
<p>サ高住の選び方は<a href="/guide/sako-ju-erabikata/">サ高住の選び方</a>、住宅型有料との費用の考え方は<a href="/guide/jutakugata-hiyou-kangaekata/">住宅型有料老人ホームの費用</a>、全体の目安は<a href="/guide/cost/">老人ホームの費用の目安</a>をご覧ください。</p>
<p class="note">費用や制度は、施設や自治体、時期で変わります。最新の内容は、各施設・窓口でご確認ください。</p>
''')

art('fufu-hiyou-kangaekata','夫婦で老人ホームに入るときの費用の考え方｜2人分でどう変わるか',
 '夫婦で同じ施設に入居する場合の費用が、1人の場合とどう違うのか、2人部屋の扱いや、片方だけ介護が必要な場合の考え方を整理しました。',
 '''<div class="summary"><b>結論：</b>夫婦で入居しても、費用が<b>単純に2倍になるとは限りません</b>。部屋の使い方（1人部屋を2つか、2人部屋か）と、<b>それぞれの介護度</b>で総額が変わるため、2人分の試算を書面でもらいましょう。</div>
<h2>費用が変わるポイント</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>居室の費用</td><td>2人部屋か、別々の部屋かで、家賃・管理費が変わる</td></tr>
<tr><td>食費・管理費</td><td>1人ごとにかかる場合が多い</td></tr>
<tr><td>介護サービス費</td><td>それぞれの要介護度で、自己負担が決まる</td></tr>
<tr><td>入居一時金</td><td>1人ごと、または2人で1つなど、施設で扱いが違う</td></tr></table>
<h2>片方だけ介護が必要な場合</h2>
<ul><li>介護が必要な方に合わせた施設に、元気な方も一緒に入れるか確認する</li><li>将来、もう一方が介護を必要としたときの対応を聞いておく</li><li>どちらかが先に退去・入院したときの、部屋と費用の扱いを確認する</li></ul>
<h2>進め方</h2>
<ol class="steps"><li>2人の要介護度と希望（同室・隣室）を整理する</li><li>夫婦での入居を受け入れている施設を探す（<a href="/guide/fufu-nyukyo-shisetsu/">夫婦で入れる施設</a>）</li><li>2人分の月額を、書面で試算してもらう</li></ol>
<p>費用全体の考え方は<a href="/guide/cost/">老人ホームの費用の目安</a>、入居一時金は<a href="/guide/nyukyo-ichijikin-shokyaku/">入居一時金と償却</a>をご覧ください。</p>
''')

art('nyukyo-mae-mochimono','老人ホームに入居するときの持ち物｜準備するもの・持ち込めないもの',
 '老人ホームに入居するときの持ち物の一般的な準備、施設に確認したい持ち込みのルール、名前の記入などの準備を整理しました。',
 '''<div class="summary"><b>結論：</b>入居時の持ち物は、<b>施設が用意するものと、自分で用意するもの</b>が施設ごとに違います。荷物を揃える前に、<b>持ち物のリストと持ち込みのルール</b>を施設に確認しましょう。</div>
<h2>一般的な持ち物の例</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>分類</th><th>例</th></tr>
<tr><td>衣類</td><td>普段着、下着、寝間着、靴（脱ぎ履きしやすいもの）</td></tr>
<tr><td>日用品</td><td>歯ブラシ、タオル、洗面用具など</td></tr>
<tr><td>書類・証書類</td><td>保険証、介護保険証、負担割合証など</td></tr>
<tr><td>思い出の品</td><td>家族の写真、使い慣れた小物</td></tr></table>
<h2>確認しておきたいこと</h2>
<ul><li>家具や家電を持ち込めるか、大きさの制限</li><li>火を使う物や、貴重品の扱い</li><li>衣類への名前の記入や、洗濯の方法</li><li>薬の管理を、誰がするか</li></ul>
<h2>準備の進め方</h2>
<ol class="steps"><li>施設から持ち物リストをもらう</li><li>今ある物から、必要な物を選ぶ</li><li>名前を書き、入居日に合わせて運ぶ</li></ol>
<p>見学の持ち物は<a href="/guide/kengaku-fukusou-mochimono/">見学のときの服装・持ち物</a>に、見学の確認点は<a href="/guide/visit-checklist/">見学チェックリスト</a>にまとめています。</p>
''')

art('shisetsu-shokuji-kakunin','老人ホームの食事で確認したいこと｜献立・食事形態・アレルギー・費用',
 '老人ホームの食事について、見学のときに確認したい献立、食べやすい食事形態、アレルギーや治療食への対応、食費の考え方を整理しました。',
 '''<div class="summary"><b>結論：</b>食事は毎日のことなので、見学では<b>味・食事形態・対応の幅</b>を確認します。できれば<b>試食</b>をお願いし、食べる様子や食堂の雰囲気も見ておきましょう。</div>
<h2>見学のときの確認項目</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>確認すること</th></tr>
<tr><td>献立</td><td>1か月の献立表、選択メニューの有無</td></tr>
<tr><td>食事形態</td><td>きざみ・ミキサー・とろみなど、食べやすい形への対応</td></tr>
<tr><td>治療食・アレルギー</td><td>塩分制限・糖尿病食・アレルギーの対応範囲</td></tr>
<tr><td>調理の場所</td><td>施設内で調理するか、外部の配食か</td></tr>
<tr><td>食費</td><td>1日あたりの食費と、欠食時の扱い</td></tr></table>
<h2>あわせて見たいこと</h2>
<ul><li>食事の介助が必要なときの、人手と時間</li><li>食堂の雰囲気や、食べる時間の自由度</li><li>家族が一緒に食事できるか</li></ul>
<h2>進め方</h2>
<ol class="steps"><li>ご本人の食べ方・食事制限を整理する</li><li>見学の際に、試食や献立表をお願いする</li><li>対応範囲を、書面で確認する</li></ol>
<p>医療的な対応は<a href="/guide/iryo-taiou-shisetsu-erabikata/">持病・医療的なケアが必要な方の施設選び</a>、見学の流れは<a href="/guide/visit-checklist/">見学チェックリスト</a>をご覧ください。</p>
''')

art('shisetsu-rehabili-taisei','老人ホームのリハビリ体制の確認点｜機能訓練指導員・通所リハとの違い',
 '老人ホームのリハビリや機能訓練の体制について、機能訓練指導員の役割、訪問・通所のリハビリとの違い、見学で確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>リハビリの体制は施設で差があります。「リハビリあり」と書かれていても、<b>誰が・どのくらいの頻度で・何をするのか</b>を具体的に確認しましょう。</div>
<h2>リハビリの形の違い</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>形</th><th>内容</th></tr>
<tr><td>施設内の機能訓練</td><td>機能訓練指導員などが、日常の動作を保つ訓練をする</td></tr>
<tr><td>訪問リハビリ</td><td>外部の事業所の専門職が、居室に訪問する</td></tr>
<tr><td>通所リハビリ</td><td>外部の施設に通って、訓練を受ける</td></tr></table>
<h2>見学で確認したいこと</h2>
<ul><li>リハビリの専門職（理学療法士など）が、いるか、外部から来るか</li><li>1人あたりの頻度と時間、個別か集団か</li><li>追加の費用がかかるか（<a href="/guide/kaigotsuki-vs-jutakugata/">介護付きと住宅型の違い</a>で、サービスの範囲が変わります）</li></ul>
<h2>進め方</h2>
<ol class="steps"><li>ご本人の目標（歩く・食べるなど）を整理する</li><li>主治医やケアマネジャーに、必要なリハビリを確認する</li><li>施設の体制と、合っているかを見比べる</li></ol>
<p>医療面の対応は<a href="/guide/iryo-taiou-shisetsu-erabikata/">施設の医療対応の確認点</a>、費用は<a href="/guide/cost/">老人ホームの費用の目安</a>をご覧ください。</p>
''')

art('kyoshitsu-kojitsu-tashoshitsu','老人ホームの居室の種類｜個室・2人部屋・多床室の違いと選び方',
 '老人ホームの居室（個室・2人部屋・多床室など）の違いと、費用・プライバシー・見守りの面での考え方、見学で確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>居室のタイプは、<b>費用・プライバシー・見守りやすさ</b>のバランスで選びます。個室は落ち着きやすい一方、費用が高めになる傾向があります。ご本人の性格や体調に合うか、<b>見学で部屋の様子を確認</b>しましょう。</div>
<h2>居室の種類と特徴</h2>
<table><colgroup><col style="width:22%"><col style="width:39%"><col style="width:39%"></colgroup>
<tr><th>種類</th><th>特徴</th><th>考えたいこと</th></tr>
<tr><td>個室</td><td>自分の空間を持てる</td><td>費用が高めになりやすい。孤立しないよう交流の機会も確認</td></tr>
<tr><td>2人部屋</td><td>同室の人と過ごす</td><td>相性や生活リズムの違い。夫婦での利用を認める施設もある</td></tr>
<tr><td>多床室</td><td>複数人で1部屋</td><td>費用は抑えやすい。プライバシーの工夫を確認</td></tr></table>
<h2>見学で確認したいこと</h2>
<ul><li>部屋の広さ・収納・トイレや洗面の有無</li><li>ナースコールなど、緊急時の連絡の仕組み</li><li>持ち込める家具・思い出の品（<a href="/guide/nyukyo-mae-mochimono/">入居時の持ち物</a>）</li></ul>
<h2>進め方</h2>
<ol class="steps"><li>ご本人の希望と、費用の上限を整理する</li><li>見学で、実際の居室を見せてもらう（<a href="/guide/visit-checklist/">見学チェックリスト</a>）</li><li>居室の費用の内訳を、書面で確認する（<a href="/guide/cost/">老人ホームの費用の目安</a>）</li></ol>
<p>夫婦で入居する場合は<a href="/guide/fufu-nyukyo-shisetsu/">夫婦で入れる施設</a>もご覧ください。</p>
''')

art('nyukyo-shinsa-nagare','老人ホームの入居審査とは？面談・書類・確認される内容の流れ',
 '老人ホームの入居審査（面談・健康状態の確認・書類）で確認される内容と、一般的な流れ、準備しておきたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>入居の審査は、<b>ご本人の状態が、その施設で受け入れられるかを確認する</b>ためのものです。面談や書類で、健康状態・介護の必要度・費用の支払いなどを確認されるのが一般的です。事前に情報を整理しておくとスムーズです。</div>
<h2>一般的な流れ</h2>
<ol class="steps"><li>見学・相談を行い、申し込みをする</li><li>面談（本人・家族）や、現在の生活状況の確認</li><li>健康状態に関する書類（診療情報など）の提出</li><li>施設での検討後、入居の可否の連絡</li><li>契約・入居日の調整</li></ol>
<h2>確認される内容の例</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>内容</th></tr>
<tr><td>健康・介護の状態</td><td>要介護度、持病、必要な医療的ケア</td></tr>
<tr><td>生活の様子</td><td>食事・排泄・移動など、日常の動作</td></tr>
<tr><td>費用の支払い</td><td>入居金・月額の支払いの見通し</td></tr>
<tr><td>身元の確認</td><td>連絡先・保証人など（<a href="/guide/nyukyo-mimoto-hoshounin/">身元保証人の考え方</a>）</td></tr></table>
<h2>準備しておきたいこと</h2>
<ul><li>介護保険証、診断書・服薬の情報</li><li>ケアマネジャーからの情報</li><li>持病や医療的ケアの内容（<a href="/guide/iryo-taiou-shisetsu-erabikata/">医療対応の確認点</a>）</li></ul>
<p>審査の基準は施設ごとに異なります。入居条件の考え方は<a href="/guide/taikyo-jouken-yuryo/">有料老人ホームの入居・退去の条件</a>、契約前の確認は<a href="/guide/yuryo-contract-check/">契約で確認したいこと</a>をご覧ください。</p>
''')

art('shisetsu-hiyou-kazoku-futan','老人ホームの費用は誰が払う？家族の負担と、事前に話し合っておくこと',
 '老人ホームの費用を、本人の年金・貯蓄・家族の支援などで、どう組み立てるかの考え方と、家族で事前に話し合っておきたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>費用は、まず<b>ご本人の年金や貯蓄で、どこまでまかなえるか</b>を確認するのが基本です。足りない場合に家族が支援するときは、<b>誰が・いくら・いつまで</b>を、話し合って決めておくと、あとのもめごとを避けやすくなります。</div>
<h2>費用の組み立て</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>財源</th><th>考えること</th></tr>
<tr><td>年金・収入</td><td>毎月入る金額と、月額費用の比較</td></tr>
<tr><td>貯蓄・資産</td><td>入居金や、長く続いた場合の備え</td></tr>
<tr><td>家族の支援</td><td>負担できる範囲と期間、きょうだいでの分担</td></tr>
<tr><td>公的な制度</td><td>負担を軽くする制度が使えるか（<a href="/guide/kaigo-hiyou-gen-seido/">介護費用を減らす制度</a>）</td></tr></table>
<h2>話し合っておくこと</h2>
<ul><li>支援する人と金額、期間</li><li>ご本人の資産の管理を、誰が行うか</li><li>状況が変わったとき（費用が上がる・退去する）の対応</li></ul>
<h2>進め方</h2>
<ol class="steps"><li>ご本人の収入と資産を、整理する</li><li>想定する施設の月額と入居金を、試算する（<a href="/guide/cost/">老人ホームの費用の目安</a>）</li><li>家族で話し合い、記録しておく</li></ol>
<p>生活保護を受けている場合や費用が心配な場合は<a href="/guide/seikatsuhogo-shisetsu-nyukyo/">費用が心配な場合の施設探し</a>もご覧ください。</p>
''')

art('shisetsu-kinkyu-renraku','施設に入居した家族の急変・緊急時の連絡｜連絡先と対応の確認点',
 '老人ホームに入居している家族に急な変化があったときの、連絡の流れ、家族が事前に決めておきたい連絡先・対応方針、施設に確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>緊急時は、<b>誰に・どの順番で連絡が来るか</b>を、入居前に施設と確認しておくことが大切です。連絡がつかない時間帯の対応や、救急搬送の方針も、あらかじめ決めておくと、慌てずに済みます。</div>
<h2>施設に確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>確認すること</th></tr>
<tr><td>連絡の順番</td><td>複数の家族がいる場合、誰に先に連絡するか</td></tr>
<tr><td>夜間の対応</td><td>職員の体制、医療機関との連携</td></tr>
<tr><td>救急搬送</td><td>搬送先、付き添いの有無</td></tr>
<tr><td>延命・看取りの意向</td><td>本人と家族の考えを、施設と共有する（<a href="/guide/mitori-taiou-shisetsu/">看取り対応の施設</a>）</td></tr></table>
<h2>家族で決めておくこと</h2>
<ul><li>連絡を受ける人と、代わりの人</li><li>夜間・仕事中でも、連絡が取れる方法</li><li>本人の意向（分かる範囲で）の共有</li></ul>
<h2>進め方</h2>
<ol class="steps"><li>入居前に、施設の対応を書面か説明で確認する</li><li>家族で連絡先と優先順位を決め、施設に伝える</li><li>変更があれば、すぐに施設へ連絡する</li></ol>
<p>入院時の部屋の扱いは<a href="/guide/nyuin-go-shisetsu-modoreru/">入院したら施設の部屋はどうなる？</a>、医療面は<a href="/guide/iryo-taiou-shisetsu-erabikata/">施設の医療対応</a>をご覧ください。</p>
''')

art('kaigo-kyugyo-shigoto-ryoritsu','親の介護と仕事の両立｜介護休業などの制度と、施設探しを進める順番',
 '親の介護が必要になったときの仕事との両立について、介護休業などの制度の確認先と、施設探しや相談を進める順番を整理しました。',
 '''<div class="summary"><b>結論：</b>介護が始まったときは、<b>一人で抱え込まず、制度と相談先を早めに確認する</b>ことが大切です。介護休業などの仕組みは、勤務先や公的な窓口で内容を確認できます。休業は、<b>施設や在宅サービスの体制を整える時間</b>として考えるのが一般的です。</div>
<h2>最初に確認すること</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>相談先</th><th>内容</th></tr>
<tr><td>勤務先（人事・上司）</td><td>介護休業・介護休暇・働き方の調整の制度と手続き</td></tr>
<tr><td>地域包括支援センター</td><td>介護の相談、サービスの案内</td></tr>
<tr><td>ケアマネジャー</td><td>介護サービスの計画づくり</td></tr></table>
<p class="note">制度の内容や条件は、法令や勤務先の規定で決まります。具体的な内容は、勤務先や公的な窓口でご確認ください。</p>
<h2>進める順番</h2>
<ol class="steps"><li>要介護認定の申請を行う（<a href="/guide/youkaigo-nintei-flow/">要介護認定の流れ</a>）</li><li>在宅で続けるか、施設を探すかを考える（<a href="/guide/zaitaku-kaigo-genkai/">在宅介護の限界</a>）</li><li>施設を探す場合は、見学の予約を早めに入れる（<a href="/guide/visit-checklist/">見学チェックリスト</a>）</li></ol>
<h2>両立のために</h2>
<ul><li>きょうだいや家族で、役割と連絡のルールを決める</li><li>ショートステイなどで、休める時間をつくる（<a href="/guide/short-stay-tsukaikata/">ショートステイの使い方</a>）</li></ul>
<p>費用の不安は<a href="/guide/kaigo-hiyou-gen-seido/">介護費用を減らす制度</a>もご覧ください。</p>
''')

art('shisetsu-recreation-katsudou','老人ホームのレクリエーション・日中の過ごし方｜見学で確認したいこと',
 '老人ホームのレクリエーションや日中の過ごし方について、施設ごとの違いと、見学で確認したい点、本人に合うかの見方を整理しました。',
 '''<div class="summary"><b>結論：</b>日中の過ごし方は、施設によって大きく違います。<b>活動の内容より、「本人が無理なく参加できるか」</b>を見学で確認すると、入居後のミスマッチを減らせます。</div>
<h2>見学で確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>確認すること</th></tr>
<tr><td>活動の種類</td><td>体操・創作・音楽・外出など、どんな活動があるか</td></tr>
<tr><td>参加の自由度</td><td>参加は任意か、休みたいときはどうなるか</td></tr>
<tr><td>実施の頻度</td><td>週に何回か、曜日や時間帯はどうか</td></tr>
<tr><td>追加の費用</td><td>材料費や外出の費用がかかるか</td></tr></table>
<h2>本人に合うかの見方</h2>
<ul><li>これまでの趣味や、好きだったことと合うか</li><li>集団が苦手な場合に、静かに過ごせる場所があるか</li><li>入居者の様子が、楽しそうかどうか</li></ul>
<h2>進め方</h2>
<ol class="steps"><li>見学のときに、1日のスケジュールを見せてもらう</li><li>可能なら、活動の様子を見学する（<a href="/guide/visit-checklist/">見学のチェックポイント</a>）</li><li>体験入居ができるか、聞いてみる</li></ol>
<p>リハビリの体制は<a href="/guide/shisetsu-rehabili-taisei/">施設のリハビリ体制</a>、食事は<a href="/guide/shisetsu-shokuji-kakunin/">施設の食事</a>もご覧ください。</p>
''')

art('shisetsu-shokuin-taisei','老人ホームの職員体制の見方｜人数・夜間・医療のつながりを確認する',
 '老人ホームを選ぶときの職員体制の確認ポイント（人数の見方・夜間の体制・医療との連携・職員の定着）を、見学や質問の例とあわせて整理しました。',
 '''<div class="summary"><b>結論：</b>職員体制は、<b>人数だけでなく、時間帯ごとの体制と、医療・看護との連携</b>を確認すると、実際の暮らしやすさが見えてきます。数字は、施設の説明と書面で確認しましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>質問の例</th></tr>
<tr><td>日中の体制</td><td>介護職員は何人で、何人の入居者を担当するか</td></tr>
<tr><td>夜間の体制</td><td>夜勤は何人か、看護師は常駐か（<a href="/guide/iryo-taiou-shisetsu-erabikata/">医療対応</a>）</td></tr>
<tr><td>職員の入れ替わり</td><td>勤続年数の長い職員は、どのくらいいるか</td></tr>
<tr><td>相談のしやすさ</td><td>家族が相談する窓口は誰か</td></tr></table>
<h2>見学での見方</h2>
<ul><li>職員が、入居者に声をかけている様子</li><li>ナースコールへの対応の速さ</li><li>職員の挨拶や、表情</li></ul>
<h2>進め方</h2>
<ol class="steps"><li>気になる点を、質問リストにまとめる</li><li>見学で、実際に質問する（<a href="/guide/visit-checklist/">見学のチェックポイント</a>）</li><li>説明が書面で確認できるか、聞く</li></ol>
<p>緊急時の対応は<a href="/guide/shisetsu-kinkyu-renraku/">急変・緊急時の連絡</a>もご覧ください。</p>
''')

art('mitori-go-shisetsu-tetsuzuki','施設で家族を看取った後の手続き｜退去・精算・手続きの確認点',
 '老人ホームで家族を看取った後の、退去の手続き、費用の精算、必要な手続きの流れと、事前に施設に確認しておきたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>看取りの後は、<b>施設の退去手続きと精算</b>が先に必要になります。必要な手続きや期限は、施設ごと、契約ごとに異なるため、入居前に確認しておくと慌てずに済みます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>確認すること</th></tr>
<tr><td>居室の明け渡し</td><td>荷物の引き取りの期限と、方法</td></tr>
<tr><td>費用の精算</td><td>月額費用の日割り、返還金の有無（<a href="/guide/nyukyo-ichijikin-shokyaku/">入居一時金</a>）</td></tr>
<tr><td>書類</td><td>退去・精算に必要な書類と、受け取り方</td></tr></table>
<h2>家族が行う手続きの例</h2>
<ul><li>役所での届出（死亡の届出など）</li><li>年金・保険・各種サービスの手続き</li><li>葬儀の準備</li></ul>
<p class="note">必要な手続きや期限は、状況によって異なります。役所や専門家に確認してください。</p>
<h2>進め方</h2>
<ol class="steps"><li>入居前の契約書で、退去・精算のルールを確認する</li><li>看取りの対応の方針を、施設と話し合っておく（<a href="/guide/mitori-taiou-shisetsu/">看取り対応の施設</a>）</li><li>その時が来たら、施設の案内に従って進める</li></ol>
''')

art('seinen-kouken-shisetsu-nyukyo','成年後見制度と施設入居｜契約や費用の支払いで困るとき',
 '本人の判断が難しくなったときの、施設入居の契約や費用の支払いの進め方と、成年後見制度の考え方、相談先を整理しました。',
 '''<div class="summary"><b>結論：</b>本人の判断が難しくなると、<b>入居契約や財産の管理</b>で困ることがあります。成年後見制度は、その選択肢の1つです。仕組みや手続きは、専門窓口で確認しましょう。</div>
<h2>困りやすい場面</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>場面</th><th>考え方</th></tr>
<tr><td>入居契約</td><td>本人が契約の内容を理解できるか</td></tr>
<tr><td>費用の支払い</td><td>本人の口座から、支払いができるか</td></tr>
<tr><td>家の売却など</td><td>本人の財産を、誰がどう管理するか</td></tr></table>
<h2>相談先</h2>
<ul><li>地域包括支援センター</li><li>市区町村の相談窓口、社会福祉協議会</li><li>弁護士・司法書士・社会福祉士などの専門家</li></ul>
<p class="note">制度の内容や手続きは、法令で定められています。個別の判断は、専門窓口でご確認ください。</p>
<h2>進め方</h2>
<ol class="steps"><li>本人の状態と、困っていることを整理する（<a href="/guide/ninchisho-shoki-soudan/">認知症の初期の相談</a>）</li><li>相談先で、制度の利用が合うか確認する</li><li>入居の身元保証などの確認も進める（<a href="/guide/nyukyo-mimoto-hoshounin/">身元保証人</a>）</li></ol>
''')

art('shisetsu-sumikae-timing','老人ホームの住み替えを考えるタイミング｜判断の目安と進め方',
 '今の老人ホームから別の施設へ住み替えを考えるときの、判断の目安（介護度・費用・医療・環境）と、進め方、確認したいことを整理しました。',
 '''<div class="summary"><b>結論：</b>住み替えは、<b>今の施設で対応できないことが増えたとき</b>や、費用・環境が合わなくなったときに検討されます。まず今の施設に相談し、そのうえで次の施設を探す順番が進めやすいです。</div>
<h2>検討されやすい場面</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>場面</th><th>考え方</th></tr>
<tr><td>介護度が上がった</td><td>今の施設で、対応が続けられるか確認する</td></tr>
<tr><td>医療が必要になった</td><td>医療対応のある施設を探す（<a href="/guide/iryo-taiou-shisetsu-erabikata/">施設の医療対応</a>）</td></tr>
<tr><td>費用が負担になった</td><td>費用を減らす制度や、別の種類の施設を確認する（<a href="/guide/kaigo-hiyou-gen-seido/">介護費用を減らす制度</a>）</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>今の施設に、状況と今後の見通しを相談する</li><li>退去の条件と、返還金の有無を契約書で確認する（<a href="/guide/yuryo-contract-check/">契約の確認点</a>）</li><li>次の施設を探し、見学する（<a href="/guide/visit-checklist/">見学のチェックポイント</a>）</li></ol>
<h2>気をつけたいこと</h2>
<ul><li>住み替えは、本人の負担が大きい。環境の変化への配慮を</li><li>退去と入居の日程を、重ならないように調整する</li></ul>
''')

art('shisetsu-nyuyoku-haisetsu-kaijo','老人ホームの入浴・排せつの介助｜見学で確認したいこと',
 '老人ホームでの入浴や排せつの介助について、施設ごとの違いと、見学・相談で確認したいこと（頻度・方法・プライバシー）を整理しました。',
 '''<div class="summary"><b>結論：</b>入浴や排せつの介助は、<b>頻度・方法・本人の気持ちへの配慮</b>が施設ごとに違います。毎日の暮らしに直結するため、見学で具体的に質問しておくと安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>確認すること</th></tr>
<tr><td>入浴の頻度</td><td>週に何回か、曜日や時間は決まっているか</td></tr>
<tr><td>入浴の方法</td><td>個浴か機械浴か、身体の状態に合わせた方法があるか</td></tr>
<tr><td>排せつの介助</td><td>トイレ誘導か、おむつの使用か、本人の意向をどう確認するか</td></tr>
<tr><td>プライバシー</td><td>同性介助の希望が可能か</td></tr>
<tr><td>追加費用</td><td>おむつ代などが別料金か</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>本人の現在の状態と、希望を整理する</li><li>見学で、実際の介助の流れを聞く（<a href="/guide/visit-checklist/">見学のチェックポイント</a>）</li><li>費用の内訳を、書面で確認する（<a href="/guide/cost/">老人ホームの費用の目安</a>）</li></ol>
<p>職員体制は<a href="/guide/shisetsu-shokuin-taisei/">職員体制の見方</a>、食事は<a href="/guide/shisetsu-shokuji-kakunin/">施設の食事</a>もご覧ください。</p>
''')

art('shisetsu-menkai-rule','老人ホームの面会のルール｜頻度・時間・外出外泊の確認点',
 '老人ホームに入居した家族との面会のルールについて、施設ごとの違いと、入居前に確認したいこと（時間・頻度・外出・外泊）を整理しました。',
 '''<div class="summary"><b>結論：</b>面会のルールは、施設の方針や、感染症の状況で変わります。<b>面会の時間・回数・場所・外出や外泊の可否</b>を、入居前に確認しておくと、家族の関わり方を考えやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>確認すること</th></tr>
<tr><td>面会の時間・頻度</td><td>面会できる時間帯、予約の要否</td></tr>
<tr><td>面会の場所</td><td>居室か、共用スペースか</td></tr>
<tr><td>外出・外泊</td><td>可否と、届け出の方法</td></tr>
<tr><td>状況による変更</td><td>感染症の流行時のルールの変わり方</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>家族がどのくらい会いに行けるか、考える</li><li>見学で、面会のルールを質問する（<a href="/guide/visit-checklist/">見学のチェックポイント</a>）</li><li>遠方の場合は、連絡の方法も確認する（<a href="/guide/shisetsu-kinkyu-renraku/">緊急時の連絡</a>）</li></ol>
<p>面会のしやすさは、施設選びの大切な視点です。<a href="/guide/menkai-kazoku-shisetsu/">面会と家族の関わり</a>もご覧ください。</p>
''')

art('oya-shisan-shisetsu-hiyou-souzoku','親の資産と施設費用の考え方｜入居前に家族で確認したいこと',
 '親が老人ホームに入居するときの費用を、親の収入・貯蓄でまかなえるかを考える手順と、家族で確認したいことを整理しました。',
 '''<div class="summary"><b>結論：</b>施設の費用は、<b>親の収入・貯蓄で何年まかなえるか</b>を試算してから、施設の種類を選ぶと、無理のない計画を立てやすくなります。家族で情報を共有し、お金の管理方法も決めておきましょう。</div>
<h2>整理したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>確認すること</th></tr>
<tr><td>収入</td><td>年金などの、毎月の収入</td></tr>
<tr><td>貯蓄・資産</td><td>預貯金、自宅などの扱い</td></tr>
<tr><td>支出</td><td>施設の月額、医療費、日用品</td></tr>
<tr><td>お金の管理</td><td>誰が、どう管理するか（<a href="/guide/seinen-kouken-shisetsu-nyukyo/">成年後見制度と施設入居</a>）</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>親の収入と資産を、家族で整理する</li><li>想定する施設の月額を、試算する（<a href="/guide/cost/">老人ホームの費用の目安</a>）</li><li>費用を減らす制度を確認する（<a href="/guide/kaigo-hiyou-gen-seido/">介護費用を減らす制度</a>）</li></ol>
<p class="note">資産や税金に関わる判断は、状況によって異なります。専門家や公的な窓口にご相談ください。</p>
<p>家族の負担は<a href="/guide/shisetsu-hiyou-kazoku-futan/">家族の費用負担</a>もご覧ください。</p>
''')

art('kaigo-kubun-henko-shisetsu','要介護度の区分変更｜施設に入居中・入居前に確認したいこと',
 '要介護度が合わなくなったと感じたときの、区分変更の申請の考え方と、施設への影響、相談先を整理しました。',
 '''<div class="summary"><b>結論：</b>心身の状態が変わったときは、<b>要介護度の見直し（区分変更）を申請できる</b>場合があります。結果によって、使えるサービスや費用が変わるため、ケアマネジャーや施設に相談してから進めましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>確認すること</th></tr>
<tr><td>状態の変化</td><td>以前より、介助が増えたかどうか</td></tr>
<tr><td>申請の窓口</td><td>市区町村の窓口。ケアマネジャーが相談に乗る</td></tr>
<tr><td>費用への影響</td><td>要介護度で、自己負担が変わる場合がある</td></tr>
<tr><td>施設との関係</td><td>入居の条件が、要介護度に関係する場合がある</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>状態の変化を、メモにまとめる</li><li>ケアマネジャーや施設に相談する</li><li>必要なら、市区町村の窓口で申請する（<a href="/guide/youkaigo-nintei-flow/">要介護認定の流れ</a>）</li></ol>
<p class="note">制度の内容は、法令や市区町村で決まります。最新の内容を、窓口でご確認ください。</p>
<p>費用の考え方は<a href="/guide/kaigo-hoken-futan-wariai/">介護保険の自己負担割合</a>もご覧ください。</p>
''')

art('shisetsu-kengaku-ato-kotowari','見学後に施設を断るとき｜失礼にならない伝え方と、決める前の整理',
 '老人ホームの見学のあと、入居を見送るときの伝え方と、見学後に比べて決めるための整理の仕方をまとめました。',
 '''<div class="summary"><b>結論：</b>見学のあとに見送る場合は、<b>早めに、簡潔に、お礼とあわせて伝える</b>のが基本です。理由を細かく説明する必要はありません。比べて決めるために、見学の記録を残しておきましょう。</div>
<h2>伝え方の例</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>場面</th><th>考え方</th></tr>
<tr><td>連絡の手段</td><td>電話またはメールなど、施設から案内された方法で</td></tr>
<tr><td>内容</td><td>見学のお礼と、見送る旨を簡潔に</td></tr>
<tr><td>タイミング</td><td>決まったら、なるべく早く</td></tr></table>
<h2>決める前の整理</h2>
<ul><li>見学した施設を、費用・立地・介助・雰囲気で、表にして比べる</li><li>家族で、優先したい点を話し合う</li><li>迷う場合は、再見学や体験入居も検討する</li></ul>
<h2>進め方</h2>
<ol class="steps"><li>見学の直後に、気づいた点をメモする（<a href="/guide/visit-checklist/">見学のチェックポイント</a>）</li><li>候補を絞り、比べる</li><li>見送る施設には、早めに連絡する</li></ol>
<p>施設選びの全体は<a href="/guide/types/">老人ホームの種類</a>、困ったときの相談先は<a href="/guide/shisetsu-kujou-soudan-saki/">施設への相談先</a>もご覧ください。</p>
''')

art('shisetsu-kango-haichi-kakunin','施設の看護師配置の確認｜医療的なケアが必要なときの見方',
 '老人ホームの看護師配置について、昼夜の体制や対応できる医療ケアを、見学や問い合わせで確認するポイントを整理しました。',
 '''<div class="summary"><b>結論：</b>医療的なケアが必要な場合は、<b>看護師がいるか</b>ではなく、<b>いつ（昼夜）・どこまで対応できるか</b>を具体的に確認します。施設の種類によって配置の考え方が異なります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>聞き方の例</th></tr>
<tr><td>日中の配置</td><td>看護師は何時から何時までいるか</td></tr>
<tr><td>夜間の体制</td><td>夜間は呼び出し対応か、常駐か</td></tr>
<tr><td>対応できるケア</td><td>たんの吸引、経管栄養、インスリン注射など</td></tr>
<tr><td>協力医療機関</td><td>急変時の連絡先と、搬送の流れ</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>今必要なケアと、今後増えそうなケアを主治医に確認する</li><li>見学の前に、聞きたいことを書き出す（<a href="/guide/visit-checklist/">見学のチェックポイント</a>）</li><li>医療対応の範囲を、書面や重要事項説明で確認する</li></ol>
<p class="note">配置や対応範囲は、施設ごとに異なり、変更されることもあります。入居前に最新の内容をご確認ください。</p>
<p>医療面の選び方は<a href="/guide/iryo-taiou-shisetsu-erabikata/">医療対応のある施設の選び方</a>、緊急時は<a href="/guide/shisetsu-kinkyu-renraku/">緊急連絡の確認</a>もご覧ください。</p>
''')

art('kojishitsu-tashoshitsu-hiyou-sa','個室と多床室の費用の違い｜選ぶときに考えたいこと',
 '老人ホームの個室と多床室で、費用や暮らし方がどう変わるのか、選ぶときの考え方と確認点を整理しました。',
 '''<div class="summary"><b>結論：</b>個室と多床室は、<b>費用だけでなく、プライバシー・安心感・介助のしやすさ</b>も違います。本人の性格と、家族の負担のバランスで考えると決めやすくなります。</div>
<h2>違いの整理</h2>
<table><colgroup><col style="width:24%"><col style="width:38%"><col style="width:38%"></colgroup>
<tr><th>項目</th><th>個室</th><th>多床室</th></tr>
<tr><td>費用</td><td>居住費が高めになる傾向</td><td>居住費は抑えやすい傾向</td></tr>
<tr><td>プライバシー</td><td>保ちやすい</td><td>同室の人との調整が必要</td></tr>
<tr><td>見守り</td><td>部屋の外から気づきにくいことも</td><td>職員の目が届きやすい場合も</td></tr>
<tr><td>お金の面の制度</td><td colspan="2">所得に応じた軽減の対象かは、自治体や窓口で確認</td></tr></table>
<h2>選ぶときの視点</h2>
<ul><li>本人が、一人の時間を大切にするタイプか</li><li>夜間の物音や、同室の人との相性が心配か</li><li>月々の支払いを、長く続けられるか</li></ul>
<p class="note">費用や軽減制度の内容は、施設や自治体で異なります。最新の内容を窓口でご確認ください。</p>
<p>部屋の形態の詳細は<a href="/guide/kyoshitsu-kojitsu-tashoshitsu/">居室の種類</a>、費用の全体は<a href="/guide/cost/">老人ホームの費用</a>をご覧ください。</p>
''')

art('nyukyo-mae-kenkou-shindansho','入居前の健康診断書・診療情報の準備｜取り寄せの流れと注意点',
 '老人ホームへの入居前に求められることが多い健康診断書や診療情報の、準備の流れと確認したいことを整理しました。',
 '''<div class="summary"><b>結論：</b>入居の申込みでは、<b>健康診断書や診療情報提供書</b>を求められることがあります。<b>書式・提出期限・費用</b>を施設に先に確認し、主治医に早めに依頼しましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>書式</td><td>施設指定の様式があるか</td></tr>
<tr><td>検査項目</td><td>感染症の検査など、必要な項目の有無</td></tr>
<tr><td>提出期限</td><td>申込みから入居までの日程に合わせる</td></tr>
<tr><td>費用</td><td>医療機関ごとに設定が異なる</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>施設に、必要書類と様式を確認する</li><li>主治医や医療機関に、作成を依頼する</li><li>服薬の内容（お薬手帳）も、あわせて整理する</li></ol>
<ul><li>作成に日数がかかる場合があるため、余裕をもって依頼する</li><li>診断書の有効期限が決まっていることもある</li></ul>
<p>入居審査の全体は<a href="/guide/nyukyo-shinsa-nagare/">入居審査の流れ</a>、持ち物は<a href="/guide/nyukyo-mae-mochimono/">入居前の持ち物</a>もご覧ください。</p>
''')

art('ninchisho-shisetsu-minukikata','認知症の方に合う施設の見分け方｜見学で見たいポイント',
 '認知症の方の施設選びで、見学のときに確認したい環境や、職員の関わり方、費用以外の見分け方をまとめました。',
 '''<div class="summary"><b>結論：</b>認知症の方の施設選びでは、<b>職員の声かけ・生活の流れ・環境の落ち着き</b>を見学で確かめます。症状や性格に合うかは、短い見学だけでは分かりにくいため、複数回の訪問も検討しましょう。</div>
<h2>見学で見たいところ</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>見るポイント</th></tr>
<tr><td>職員の関わり</td><td>声かけが穏やかか、ゆったり待っているか</td></tr>
<tr><td>環境</td><td>迷いにくい動線か、落ち着ける場所があるか</td></tr>
<tr><td>一日の過ごし方</td><td>活動の内容と、休息のとり方</td></tr>
<tr><td>安全の工夫</td><td>外出時の見守りと、事故の防ぎ方</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>本人の症状と、困りごとを整理する（<a href="/guide/ninchisho-shoki-soudan/">認知症の初期相談</a>）</li><li>グループホームなどの選択肢を比べる（<a href="/guide/ninchisho-group-home/">グループホーム</a>）</li><li>見学は、時間帯を変えて複数回行う</li></ol>
<p class="note">施設ごとに受け入れ条件や対応が異なります。入居前に、現在の状態を正直に伝えて相談してください。</p>
<p>見学の基本は<a href="/guide/visit-checklist/">見学のチェックポイント</a>をご覧ください。</p>
''')

art('shisetsu-kazokukai-unei-sanka','施設の家族会・運営への参加｜入居後の関わり方の考え方',
 '老人ホームの家族会や運営懇談会など、入居後に家族が関われる場の考え方と、確認しておきたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>家族会や運営懇談会は、<b>入居後の不安や要望を伝える場</b>になります。入居前に、<b>開催の有無・頻度・参加方法</b>を確認しておくと、入居後の関わり方を考えやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>聞き方の例</th></tr>
<tr><td>家族会の有無</td><td>定期的な集まりはあるか</td></tr>
<tr><td>運営への意見</td><td>要望を伝える窓口や方法はあるか</td></tr>
<tr><td>面会・行事</td><td>家族が参加できる行事は何か</td></tr>
<tr><td>情報共有</td><td>日々の様子の連絡方法と頻度</td></tr></table>
<h2>関わり方の考え方</h2>
<ul><li>無理のない範囲で、参加できる方法を選ぶ</li><li>要望は、感情的にならず、事実と希望を分けて伝える</li><li>困ったときは、施設の相談窓口や外部の窓口も使える</li></ul>
<p>面会の決まりは<a href="/guide/shisetsu-menkai-rule/">面会のルール</a>、苦情や相談は<a href="/guide/shisetsu-kujou-soudan-saki/">施設への相談先</a>をご覧ください。</p>
''')

art('shisetsu-shokuji-keitai-kangaekata','施設の食事形態の確認｜きざみ食・ミキサー食などへの対応',
 '老人ホームでの、きざみ食やミキサー食など食事の形態への対応について、入居前に確認したいことを整理しました。',
 '''<div class="summary"><b>結論：</b>食べにくさがある場合は、<b>施設がどの食事形態に対応できるか</b>を入居前に確認します。かかりつけ医や歯科医の意見も参考にしましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>食事の形態</td><td>普通食・きざみ食・ミキサー食など、対応できる種類</td></tr><tr><td>とろみ</td><td>飲み物のとろみの調整の有無</td></tr><tr><td>食事の介助</td><td>見守りや介助の体制</td></tr><tr><td>アレルギー・制限</td><td>食べられない物や、医師の指示への対応</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>今の食べ方と、困りごとを整理する</li><li>施設に、対応できる形態と、変更の手順を聞く（<a href="/guide/shisetsu-shokuji-kakunin/">食事の確認</a>）</li><li>見学のときに、実際の食事の様子を見せてもらう</li></ol>
<p class="note">対応の範囲は、施設ごとに異なります。入居前に最新の内容をご確認ください。</p>
<p>医療面の対応は<a href="/guide/iryo-taiou-shisetsu-erabikata/">医療対応のある施設の選び方</a>、見学の見方は<a href="/guide/visit-checklist/">見学のチェックポイント</a>もご覧ください。</p>
''')

art('shisetsu-mimamori-kiki-ict','施設の見守り機器・ICTの確認｜安心につながる設備の見方',
 '老人ホームで使われる見守りセンサーやICT機器について、入居前に確認したいことと、見学での見方を整理しました。',
 '''<div class="summary"><b>結論：</b>見守り機器は、<b>何を検知し、誰がどう対応するか</b>まで確認すると、安心につながります。機器があることと、運用の体制は別に確かめましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>機器の種類</td><td>センサー、カメラ、呼び出しボタンなど</td></tr><tr><td>通知の方法</td><td>職員への連絡の方法と、対応の流れ</td></tr><tr><td>プライバシー</td><td>居室内での使い方と、同意の取り方</td></tr><tr><td>家族への共有</td><td>状況の連絡の方法と頻度</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>施設に、導入している機器と対応の流れを聞く</li><li>見学のときに、実際の運用を確認する（<a href="/guide/visit-checklist/">見学のチェックポイント</a>）</li><li>気になる点は、書面で確認する</li></ol>
<p class="note">設備の内容は、施設ごとに異なります。入居前に最新の内容をご確認ください。</p>
<p>緊急時の連絡は<a href="/guide/shisetsu-kinkyu-renraku/">緊急連絡の確認</a>、職員体制は<a href="/guide/shisetsu-shokuin-taisei/">職員体制の確認</a>もご覧ください。</p>
''')

art('nyukyo-go-iryouhi-kangaekata','入居後の医療費の考え方｜施設での通院・薬代・立て替え',
 '老人ホームに入居したあとの医療費について、通院や薬代、立て替えの考え方と、確認したいことを整理しました。',
 '''<div class="summary"><b>結論：</b>入居後の医療費は、<b>月額費用とは別</b>にかかることが多いため、<b>通院の方法・薬の受け取り・立て替えの扱い</b>を入居前に確認しましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>通院</td><td>付き添いの有無と、費用の扱い</td></tr><tr><td>薬代</td><td>受け取りと、管理の方法</td></tr><tr><td>立て替え</td><td>施設が立て替える場合の、精算の方法</td></tr><tr><td>往診・訪問診療</td><td>協力医療機関の有無</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>今の通院先と、頻度を整理する</li><li>施設に、通院の付き添いと費用の扱いを確認する</li><li>月額費用の見積もりに、医療費の目安も入れる（<a href="/guide/cost/">老人ホームの費用</a>）</li></ol>
<p class="note">医療費の自己負担や制度は、状況で異なります。窓口で最新の内容をご確認ください。</p>
<p>費用の全体は<a href="/guide/shisetsu-hiyou-kazoku-futan/">家族の負担の考え方</a>、減免は<a href="/guide/kaigo-hiyou-gen-seido/">介護費用の減免制度</a>もご覧ください。</p>
''')

art('shisetsu-gaishutsu-gaihaku-rule','施設での外出・外泊のルール｜入居前に確認したいこと',
 '老人ホームでの外出や外泊について、ルールと手続き、家族が確認しておきたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>外出・外泊の可否は、<b>施設の種類と運営の方針</b>で異なります。希望がある場合は、<b>届け出の方法や付き添いの条件</b>を入居前に確認しましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>届け出</td><td>事前の申請が必要か、期限はいつか</td></tr><tr><td>付き添い</td><td>家族の付き添いが必要か</td></tr><tr><td>体調の確認</td><td>外出前後の、健康状態の確認</td></tr><tr><td>薬・持ち物</td><td>外泊中の薬の渡し方</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>外出や外泊の希望を、家族で整理する</li><li>施設に、ルールと手続きを聞く</li><li>初めての外泊は、短い時間から試す</li></ol>
<p class="note">ルールは施設ごとに異なり、変更されることもあります。最新の内容をご確認ください。</p>
<p>面会のルールは<a href="/guide/shisetsu-menkai-rule/">面会のルール</a>、種類ごとの違いは<a href="/guide/types/">老人ホームの種類</a>もご覧ください。</p>
''')

art('shisetsu-nyukyo-oya-kimochi-seiri','親の施設入居を決めるときの気持ちの整理｜家族で話し合うポイント',
 '親の老人ホーム入居を考えるときの、家族の気持ちの整理と、話し合いの進め方を整理しました。',
 '''<div class="summary"><b>結論：</b>入居の決断は、<b>本人の希望と、家族の負担</b>の両方を見て進めます。気持ちの迷いは自然なことなので、<b>一人で抱え込まず、相談できる窓口</b>も活用しましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>本人の気持ち</td><td>どこで、どう暮らしたいか</td></tr><tr><td>家族の状況</td><td>介護できる時間と、体力・費用の余裕</td></tr><tr><td>選択肢</td><td>在宅サービスや短期入所なども含めて比べる</td></tr><tr><td>相談先</td><td>地域包括支援センターなどの窓口</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>本人と家族の希望を、紙に書き出す</li><li>在宅の限界と、施設の選択肢を比べる（<a href="/guide/zaitaku-kaigo-genkai/">在宅介護の限界</a>）</li><li>まず短期入所から試す方法も考える（<a href="/guide/short-stay-tsukaikata/">ショートステイの使い方</a>）</li></ol>
<p>苦情や不安の相談先は<a href="/guide/shisetsu-kujou-soudan-saki/">施設への相談先</a>、入居の流れは<a href="/guide/nyukyo-shinsa-nagare/">入居審査の流れ</a>もご覧ください。</p>
''')

art('shisetsu-nyukyomachi-sugoshikata','入居待ちの間の過ごし方｜特養などの順番待ちで備えておくこと',
 '特別養護老人ホームなどで入居を待つ間の、在宅での過ごし方や、サービスの使い方、備えておきたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>入居待ちの間は、<b>在宅サービスや短期入所</b>を使いながら、<b>連絡が来たときにすぐ動ける準備</b>をしておくと安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>在宅サービス</td><td>訪問介護・デイサービスなどの利用</td></tr><tr><td>短期入所</td><td>一時的な預かりの利用（<a href="/guide/short-stay-tsukaikata/">ショートステイの使い方</a>）</td></tr><tr><td>連絡体制</td><td>施設からの連絡を受ける人と、連絡先の確認</td></tr><tr><td>書類の準備</td><td>診断書や持ち物の準備</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>今の介護の状況を整理する</li><li>ケアマネジャーに、待機中の支援を相談する</li><li>入居の連絡が来たときの手順を、家族で決める（<a href="/guide/nyukyo-shinsa-nagare/">入居審査の流れ</a>）</li></ol>
<p class="note">待機の状況は、施設や地域で異なります。最新の内容を各施設にご確認ください。</p>
<p>待機期間の考え方は<a href="/guide/tokuyo-machi-kikan/">特養の待機期間</a>、全体の選択肢は<a href="/guide/types/">老人ホームの種類</a>もご覧ください。</p>
''')

art('shisetsu-taikyo-genjou-kaifuku','施設を退去するときの費用と手続き｜居室の原状回復の考え方',
 '老人ホームを退去するときの、居室の原状回復や費用の精算、手続きの流れを整理しました。',
 '''<div class="summary"><b>結論：</b>退去のときは、<b>契約書にある精算の条件</b>を確認します。居室の原状回復の範囲や、費用の負担は、入居前に書面で把握しておきましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>精算の対象</td><td>家賃・食費・未払いの費用など</td></tr><tr><td>原状回復</td><td>通常の使用による傷みと、そうでない傷みの扱い</td></tr><tr><td>返還金</td><td>入居一時金などの返還の有無と時期</td></tr><tr><td>手続き</td><td>退去の連絡の期限と、必要な書類</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>契約書の退去の条項を確認する（<a href="/guide/yuryo-contract-check/">契約書の確認</a>）</li><li>退去の連絡を、期限までに行う</li><li>荷物の搬出と、居室の確認に立ち会う</li></ol>
<p class="note">精算の内容は、契約によって異なります。契約書でご確認ください。</p>
<p>退去の条件は<a href="/guide/taikyo-jouken-yuryo/">有料老人ホームの退去条件</a>、一時金は<a href="/guide/nyukyo-ichijikin-shokyaku/">入居一時金の償却</a>もご覧ください。</p>
''')

art('shisetsu-pet-ka-kangaekata','ペットと暮らせる老人ホームの探し方｜条件と確認したいこと',
 'ペットと一緒に入居できる老人ホームを探すときの、条件と確認したいことを整理しました。',
 '''<div class="summary"><b>結論：</b>ペット可の施設は多くありません。<b>飼える動物の種類・頭数・お世話の担当</b>など、条件を細かく確認して比べましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>対象の動物</td><td>犬・猫など、受け入れる種類と大きさ</td></tr><tr><td>お世話の担当</td><td>入居者本人か、職員の補助があるか</td></tr><tr><td>費用</td><td>追加の費用や、預かりの有無</td></tr><tr><td>将来の備え</td><td>本人が世話できなくなったときの対応</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>希望の条件を整理する</li><li>ペット可の施設に、条件を問い合わせる（<a href="/guide/visit-checklist/">見学のチェックポイント</a>）</li><li>将来の預け先も、家族で相談しておく</li></ol>
<p class="note">受け入れの条件は、施設ごとに異なります。事前にご確認ください。</p>
<p>施設の種類は<a href="/guide/types/">老人ホームの種類</a>、住宅型は<a href="/guide/sako-ju-erabikata/">サ高住の選び方</a>もご覧ください。</p>
''')

art('shisetsu-yakan-taisei-kakunin','施設の夜間の体制を確認する｜職員数と緊急時の対応',
 '老人ホームの夜間の職員体制と、緊急時の対応を、見学や問い合わせで確認するポイントを整理しました。',
 '''<div class="summary"><b>結論：</b>夜間は、<b>職員の人数・看護師の有無・緊急時の連絡の流れ</b>を確認します。日中の体制とは異なることが多いため、具体的に聞きましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>職員の人数</td><td>夜間に何人で、何人の入居者を見るか</td></tr><tr><td>看護師</td><td>常駐か、呼び出し対応か</td></tr><tr><td>巡回</td><td>見回りの頻度と方法</td></tr><tr><td>緊急時</td><td>救急搬送や、家族への連絡の流れ</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>夜間の体制について、聞きたいことを書き出す</li><li>見学や面談で、具体的に質問する（<a href="/guide/shisetsu-shokuin-taisei/">職員体制の確認</a>）</li><li>緊急時の連絡の方法を、書面で確認する（<a href="/guide/shisetsu-kinkyu-renraku/">緊急連絡の確認</a>）</li></ol>
<p class="note">体制は施設ごとに異なり、変更されることもあります。最新の内容をご確認ください。</p>
<p>医療面は<a href="/guide/iryo-taiou-shisetsu-erabikata/">医療対応のある施設の選び方</a>もご覧ください。</p>
''')

art('kaigo-hoken-koushin-shinsa-kakunin','要介護認定の更新と施設入居｜更新のときに確認したいこと',
 '要介護認定の更新の時期と、施設に入居している場合の手続きの考え方を整理しました。',
 '''<div class="summary"><b>結論：</b>認定には<b>有効期間</b>があり、期限が来る前に<b>更新の申請</b>が必要です。入居中の場合は、施設が手続きを支援することもあるため、事前に確認しましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>有効期間</td><td>認定の通知書に記載された期間を確認</td></tr><tr><td>更新の申請</td><td>期間の終わる前に、市区町村へ申請</td></tr><tr><td>施設の支援</td><td>申請や調査の立ち会いの対応</td></tr><tr><td>区分の変更</td><td>状態が変わったときの変更申請</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>認定の有効期間を、書類で確認する</li><li>施設とケアマネジャーに、更新の手続きを相談する</li><li>区分が変わる場合の費用の影響を確認する（<a href="/guide/kaigo-kubun-henko-shisetsu/">区分変更と施設費用</a>）</li></ol>
<p class="note">手続きの方法や期間は、市区町村で異なります。窓口で最新の内容をご確認ください。</p>
<p>認定の流れは<a href="/guide/youkaigo-nintei-flow/">要介護認定の流れ</a>もご覧ください。</p>
''')

art('shisetsu-online-menkai-kangaekata','施設でのオンライン面会｜遠方の家族が確認したいこと',
 '老人ホームでのオンライン面会について、対応の有無や、確認したいこと、使うときの工夫を整理しました。',
 '''<div class="summary"><b>結論：</b>遠方の家族には、<b>オンライン面会の対応があるか</b>を入居前に確認すると安心です。対応の方法や時間は施設ごとに異なります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>対応の有無</td><td>オンライン面会ができる施設か</td></tr><tr><td>使う機器</td><td>施設の端末か、家族の機器か</td></tr><tr><td>時間・回数</td><td>予約の方法と、時間の目安</td></tr><tr><td>本人の様子</td><td>画面に慣れにくい場合の工夫</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>見学のときに、オンライン面会の対応を質問する</li><li>予約の方法と、必要な機器を確認する</li><li>対面の面会との使い分けを、家族で相談する（<a href="/guide/shisetsu-menkai-rule/">面会のルール</a>）</li></ol>
<p class="note">対応は施設ごとに異なります。契約の前に、書面や説明でご確認ください。</p>
<p>面会全般は<a href="/guide/menkai-kazoku-shisetsu/">家族の面会</a>、見守りは<a href="/guide/shisetsu-mimamori-kiki-ict/">見守り機器とICT</a>もご覧ください。</p>
''')

art('kogaku-kaigo-service-hi-shisetsu','高額介護サービス費と施設の費用｜確認したい考え方',
 '介護サービスの利用者負担が重くなったときの、高額介護サービス費の考え方と、施設の費用との関係を整理しました。',
 '''<div class="summary"><b>結論：</b>介護サービスの自己負担が一定の額を超えたとき、<b>超えた分が戻る制度</b>があります。対象となる費用や上限の額は、所得などで変わるため、市区町村で確認しましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>対象になる費用</td><td>介護保険のサービスの自己負担分</td></tr><tr><td>対象にならない費用</td><td>食費・居住費など、対象外の項目がある</td></tr><tr><td>上限の額</td><td>所得の区分で異なる</td></tr><tr><td>申請の方法</td><td>市区町村の窓口で確認</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>利用料の明細から、介護保険の自己負担分を確認する</li><li>市区町村の窓口で、対象になるかを相談する（<a href="/guide/kaigo-hoken-futan-wariai/">介護保険の負担割合</a>）</li><li>施設の費用の内訳を確認する（<a href="/guide/shisetsu-hiyou-kazoku-futan/">施設費用と家族の負担</a>）</li></ol>
<p class="note">制度の内容は年度で変わります。最新の情報を、公的な窓口でご確認ください。</p>
<p>費用を抑える制度は<a href="/guide/kaigo-hiyou-gen-seido/">費用を減らす制度</a>、全体の費用は<a href="/guide/cost/">老人ホームの費用</a>もご覧ください。</p>
''')

art('shisetsu-mitori-doui-kakunin','施設の看取りの同意書｜書面で確認したいこと',
 '老人ホームで看取りの対応を受けるときの、同意書や説明の内容と、家族が確認したいことを整理しました。',
 '''<div class="summary"><b>結論：</b>看取りの対応は、<b>どこまで施設で対応するか</b>を、書面と説明で確認しておくことが大切です。本人の意思と家族の考えを、早めに話し合いましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>対応の範囲</td><td>施設で行える医療や介護の範囲</td></tr><tr><td>医療との連携</td><td>協力医療機関や訪問診療の体制</td></tr><tr><td>同意の内容</td><td>本人・家族が了承する項目</td></tr><tr><td>変更の方法</td><td>状況が変わったときの見直し</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>入居前に、看取りの方針と対応の範囲を質問する</li><li>書面を読み、不明な点は説明を受ける（<a href="/guide/mitori-taiou-shisetsu/">看取りの対応</a>）</li><li>本人の意思を確認して、家族で共有する</li></ol>
<p class="note">看取りの対応は施設ごとに異なります。書面と説明で、ご確認ください。</p>
<p>看取り後の手続きは<a href="/guide/mitori-go-shisetsu-tetsuzuki/">看取り後の手続き</a>、医療面は<a href="/guide/iryo-taiou-shisetsu-erabikata/">医療対応の選び方</a>もご覧ください。</p>
''')

art('nyukyo-jibyou-shinkoku-kangaekata','入居のときの持病や既往歴の伝え方｜申告で確認したいこと',
 '施設に入居するときの、持病や既往歴の伝え方と、確認される内容、伝え忘れを防ぐ工夫を整理しました。',
 '''<div class="summary"><b>結論：</b>持病や服薬は、<b>入居前に正確に伝える</b>ことが基本です。受け入れの可否や対応は、状態によって変わるため、早めに相談しましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>持病・既往歴</td><td>診断名と、治療の経過</td></tr><tr><td>服薬</td><td>薬の名前と量、飲む時間</td></tr><tr><td>かかりつけ</td><td>病院名と、連絡先</td></tr><tr><td>アレルギー</td><td>食べ物や薬のアレルギー</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>かかりつけ医に、情報の整理を相談する（<a href="/guide/nyukyo-mae-kenkou-shindansho/">入居前の健康診断書</a>）</li><li>持病・服薬を一枚のメモにまとめる</li><li>施設に伝えて、受け入れの対応を確認する（<a href="/guide/nyukyo-shinsa-nagare/">入居審査の流れ</a>）</li></ol>
<p class="note">受け入れの可否は施設ごとに異なります。事前にご相談ください。</p>
<p>医療の体制は<a href="/guide/iryo-taiou-shisetsu-erabikata/">医療対応の選び方</a>、入居の条件は<a href="/guide/taikyo-jouken-yuryo/">退去条件の確認</a>もご覧ください。</p>
''')

art('shisetsu-kazoku-renraku-tantou-kimekata','施設との連絡窓口を家族で決める｜きょうだいがいるときの進め方',
 '老人ホームに入居する親について、施設との連絡窓口を家族の中で決める方法と、情報共有の工夫を整理しました。',
 '''<div class="summary"><b>結論：</b>施設との連絡は、<b>窓口になる人を1人決めて、情報を家族で共有</b>すると、連絡の行き違いが減ります。緊急時の連絡先も、あわせて決めておきましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>窓口の人</td><td>連絡を受ける主な担当を決める</td></tr><tr><td>緊急連絡先</td><td>夜間・休日に連絡がつく順番</td></tr><tr><td>情報共有</td><td>メモやメッセージで、家族に伝える</td></tr><tr><td>費用の相談</td><td>支払いの担当と、話し合いの方法</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>家族で話し合い、窓口になる人を決める</li><li>施設に、窓口と緊急連絡先を伝える（<a href="/guide/shisetsu-kinkyu-renraku/">緊急連絡の確認</a>）</li><li>連絡の内容を、家族に共有する</li></ol>
<p class="note">家族の事情はさまざまです。無理のない分担を話し合いましょう。</p>
<p>家族の話し合いは<a href="/guide/shisetsu-kazokukai-unei-sanka/">家族会への参加</a>、親の気持ちは<a href="/guide/shisetsu-nyukyo-oya-kimochi-seiri/">親の気持ちの整理</a>もご覧ください。</p>
''')

art('seinen-kouken-hiyou-shisetsu-kangaekata','成年後見の費用の考え方｜施設入居のときに確認したいこと',
 '施設入居の場面で成年後見制度を使うとき、どんな費用がかかるのかを確認する観点を整理しました。金額は個別に異なります。',
 '''<div class="summary"><b>結論：</b>成年後見には、<b>申立ての費用と、続けてかかる報酬</b>があります。金額は状況で変わるため、家庭裁判所や専門家に確認しましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>申立ての費用</td><td>書類や手続きにかかる費用。事前に確認する</td></tr><tr><td>専門家の報酬</td><td>依頼する場合に、内容と金額を確認</td></tr><tr><td>続く費用</td><td>後見人への報酬が、続く場合がある</td></tr><tr><td>相談先</td><td>地域包括支援センターや市区町村の窓口</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>なぜ制度が必要かを、ご家族で整理する</li><li>市区町村や地域包括支援センターに、相談する</li><li>費用の見通しを、窓口や専門家に確認する</li><li>施設の入居の時期と、手続きの順番を考える</li></ol>
<p class="note">制度の内容や費用は変わることがあります。最新の情報は、窓口でご確認ください。</p>
<p><a href="/guide/seinen-kouken-shisetsu-nyukyo/">成年後見と施設入居</a>、<a href="/guide/oya-shisan-shisetsu-hiyou-souzoku/">親の資産と施設費用</a>もご覧ください。</p>
''')

art('shisetsu-nyuyoku-kaisuu-kakunin','施設の入浴回数の確認｜見学のときに聞いておきたいこと',
 '老人ホームの入浴の回数や方法は施設ごとに違います。見学で確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>入浴は、<b>回数・方法・時間帯</b>を見学で聞いておくと、入居後のイメージがつきやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>回数</td><td>週に何回か。希望で変えられるか</td></tr><tr><td>方法</td><td>個浴・機械浴など、身体の状態に合うか</td></tr><tr><td>時間帯</td><td>午前・午後、曜日の決まり</td></tr><tr><td>介助</td><td>同性介助の希望が通るか</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>入浴の回数と方法を、見学で質問する</li><li>ご本人の身体の状態に合うか、確認する</li><li>追加の希望があれば、費用の有無も聞く</li><li>結果を、施設ごとにメモして比べる</li></ol>
<p class="note">入浴の体制は、介護度や人員で変わることがあります。入居前に確認してください。</p>
<p><a href="/guide/shisetsu-nyuyoku-haisetsu-kaijo/">入浴・排泄の介助</a>、<a href="/guide/visit-checklist/">見学のチェック項目</a>もご覧ください。</p>
''')

art('shisetsu-shokuji-keitai-henkou-taiou','施設で食事の形態を変えたいとき｜家族が確認したいこと',
 '飲み込みの状態などで、食事の形態を変える場合の確認点を整理しました。施設の看護職・介護職への相談が基本です。',
 '''<div class="summary"><b>結論：</b>食事の形態は、<b>本人の状態を見て、施設の専門職と相談して</b>決めます。ご家族は、希望と経過を共有しましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>きっかけ</td><td>むせる、食べにくそうなど、気づいた様子</td></tr><tr><td>相談先</td><td>施設の看護職・介護職・管理栄養士</td></tr><tr><td>食事の形態</td><td>刻み・やわらか食など、施設の対応を確認</td></tr><tr><td>費用</td><td>形態による追加の費用の有無</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>気づいた様子を、施設に具体的に伝える</li><li>施設で、食事の形態の見直しを相談する</li><li>変更後の様子を、家族も確認する</li><li>必要なら、医師の意見も確認する</li></ol>
<p class="note">食事の判断は、医療や介護の専門職の確認が必要です。ご家族だけで決めないでください。</p>
<p><a href="/guide/shisetsu-shokuji-keitai-kangaekata/">食事の形態の考え方</a>、<a href="/guide/shisetsu-shokuji-kakunin/">施設の食事の確認</a>もご覧ください。</p>
''')

art('nyukyo-hoshounin-inai-kangaekata','入居時の保証人がいないとき｜施設に相談したいこと',
 '老人ホームの入居で、保証人や身元引受人を求められたとき、立てられない場合の相談の仕方を整理しました。',
 '''<div class="summary"><b>結論：</b>保証人が立てられないときは、<b>早めに施設へ事情を伝えて、代わりの方法を相談</b>しましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>求められる内容</td><td>身元引受・連帯保証など、施設で異なる</td></tr><tr><td>立てられない理由</td><td>親族がいない、遠方など</td></tr><tr><td>代わりの方法</td><td>保証の仕組みを使えるか、施設に確認</td></tr><tr><td>相談先</td><td>施設の相談員・地域包括支援センター</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>契約書で、保証人に求められる内容を確認する</li><li>立てられない事情を、施設に相談する</li><li>代わりの方法がないか、施設に聞く</li><li>必要なら、地域包括支援センターにも相談する</li></ol>
<p class="note">対応は施設によって違います。契約の前に、書面で確認しましょう。</p>
<p><a href="/guide/nyukyo-mimoto-hoshounin/">身元保証人の考え方</a>、<a href="/guide/yuryo-contract-check/">有料老人ホームの契約確認</a>もご覧ください。</p>
''')

art('shisetsu-sentaku-meiire-kaigo-kangaekata','施設での洗濯と衣類の名前つけ｜入居前に確認したいこと',
 '老人ホームでの洗濯の扱いや、衣類の名前つけの準備について、入居前に確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>洗濯は、<b>施設で行うのか、家族が持ち帰るのか</b>を確認し、衣類には名前をつけておくと紛失を防げます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>洗濯の扱い</td><td>施設で洗うか、家族が行うか</td></tr><tr><td>費用</td><td>洗濯の費用が別にかかるか</td></tr><tr><td>衣類</td><td>量や素材、名前の書き方</td></tr><tr><td>持ち込みのルール</td><td>季節の衣類の入れ替え</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>洗濯の扱いと費用を、施設に確認する</li><li>衣類に、名前をつけておく</li><li>季節ごとの入れ替えの方法を聞く</li><li>持ち物の一覧を、家族で共有する</li></ol>
<p class="note">素材によっては、施設の洗濯で傷むことがあります。事前に相談してください。</p>
<p><a href="/guide/nyukyo-mae-mochimono/">入居前の持ち物</a>、<a href="/guide/kengaku-fukusou-mochimono/">見学の服装・持ち物</a>もご覧ください。</p>
''')

art('shisetsu-kyoshitsu-setsubi-kakunin','施設の居室の設備｜見学で確認したいこと',
 '老人ホームの居室にある設備や、持ち込める物を、見学で確認する観点を整理しました。',
 '''<div class="summary"><b>結論：</b>居室は、<b>備え付けの設備と、持ち込める物</b>を事前に確認しておくと、入居の準備がしやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>備え付け</td><td>ベッド・収納・トイレなど、ある物と無い物</td></tr><tr><td>持ち込み</td><td>家具や家電の持ち込みの可否</td></tr><tr><td>広さ</td><td>持ち込む物が入るか</td></tr><tr><td>安全</td><td>手すりや、緊急の呼び出しの設備</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>見学で、居室の設備と広さを見る</li><li>持ち込みたい物を、リストにして質問する</li><li>結果を、施設ごとにメモして比べる（<a href="/guide/kyoshitsu-kojitsu-tashoshitsu/">個室・多床室の違い</a>）</li></ol>
<p class="note">設備や持ち込みの条件は、施設や部屋で異なります。</p>
<p><a href="/guide/visit-checklist/">見学のチェック項目</a>、<a href="/guide/nyukyo-mae-mochimono/">入居前の持ち物</a>もご覧ください。</p>
''')

art('shisetsu-riyoubi-ribiyou-kakunin','施設の理美容｜訪問理美容と費用の確認',
 '老人ホームでの散髪や美容について、訪問サービスの有無や費用の確認点を整理しました。',
 '''<div class="summary"><b>結論：</b>理美容は、<b>施設で受けられるか、費用はどうか</b>を入居前に聞いておくと、入居後に困りにくくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>提供方法</td><td>訪問の理美容があるか、外出して行うか</td></tr><tr><td>費用</td><td>施設の料金とは別かどうか</td></tr><tr><td>頻度</td><td>月に何回くらい来るか</td></tr><tr><td>希望</td><td>これまで通っていた店との関係</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>入居前に、理美容の取り扱いを施設に聞く</li><li>費用が別に必要かを確認する</li><li>ご本人の希望を、施設に伝える</li></ol>
<p class="note">対応は施設によって異なります。契約の前に、書面で確認しましょう。</p>
<p><a href="/guide/shisetsu-recreation-katsudou/">施設のレクリエーション</a>、<a href="/guide/nyukyo-go-iryouhi-kangaekata/">入居後の医療費の考え方</a>もご覧ください。</p>
''')

art('nyukyo-mae-kenkou-shindan-jiki','入居前の健康診断はいつ受ける？｜書類の有効期間の確認',
 '老人ホームの入居で求められる健康診断書について、受ける時期と確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>健康診断書は、<b>提出の期限と、診断の日からの有効期間</b>を施設に確認してから受けると、やり直しを防げます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>提出先の指定</td><td>施設が決めた書式があるか</td></tr><tr><td>期間</td><td>診断から提出までの目安</td></tr><tr><td>検査項目</td><td>追加の検査が必要か</td></tr><tr><td>費用</td><td>診断書の費用は自己負担になる場合がある</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>施設に、診断書の書式と提出期限を聞く</li><li>かかりつけ医に、依頼の時期を相談する</li><li>入居の日程に合わせて、受診の日を決める</li></ol>
<p class="note">求められる内容は、施設によって異なります。事前にご確認ください。</p>
<p><a href="/guide/nyukyo-mae-kenkou-shindansho/">入居前の健康診断書</a>、<a href="/guide/nyukyo-shinsa-nagare/">入居審査の流れ</a>もご覧ください。</p>
''')

art('shisetsu-menkai-jikan-kakunin','施設の面会時間｜平日・休日の違いと確認したいこと',
 '老人ホームの面会時間や、予約の要否について、見学のときに確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>面会は、<b>時間帯・予約の要否・同行者の人数</b>を確認しておくと、通いやすさがイメージできます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>時間帯</td><td>平日と休日で違うか</td></tr><tr><td>予約</td><td>事前の連絡が必要か</td></tr><tr><td>人数</td><td>同時に面会できる人数</td></tr><tr><td>場所</td><td>居室か、共用の部屋か</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>見学のときに、面会のルールを質問する</li><li>通う家族の予定と、照らし合わせる</li><li>不明点は、書面で確認する（<a href="/guide/shisetsu-menkai-rule/">面会ルールの確認</a>）</li></ol>
<p class="note">感染症の流行などで、面会の方法が変わることがあります。</p>
<p><a href="/guide/shisetsu-online-menkai-kangaekata/">オンライン面会の考え方</a>、<a href="/guide/menkai-kazoku-shisetsu/">家族の面会</a>もご覧ください。</p>
''')

art('shisetsu-juusho-henkou-tetsuzuki','施設に入居したときの住所の手続き｜住民票の扱い',
 '老人ホームへ入居するときの、住所や住民票に関する手続きの考え方と、確認先を整理しました。',
 '''<div class="summary"><b>結論：</b>住所の手続きは、<b>住民票を移すかどうか</b>と、<b>各種の手続きの宛先</b>を整理してから進めましょう。扱いは自治体と施設で異なります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>住民票</td><td>移すか、そのままにするかを確認</td></tr><tr><td>郵便物</td><td>転送や、宛先の変更</td></tr><tr><td>介護保険</td><td>保険者や、手続き先に影響がないか確認</td></tr><tr><td>その他</td><td>金融機関や、各種の登録先</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>施設に、住民票の扱いを聞く</li><li>市区町村の窓口で、手続きを確認する</li><li>変更が必要な宛先を、一覧にして順に進める</li></ol>
<p class="note">制度の扱いは、自治体や状況で変わります。窓口で最新の情報をご確認ください。</p>
<p><a href="/guide/nyukyo-jibyou-shinkoku-kangaekata/">入居時の持病の伝え方</a>、<a href="/guide/nyukyo-mae-mochimono/">入居前の持ち物</a>もご覧ください。</p>
''')

art('shisetsu-nichiyouhin-hiyou-kakunin','施設で別にかかる日用品の費用｜入居前に確認したいこと',
 '老人ホームで、月額とは別にかかることのある日用品などの費用について、入居前に確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>日用品は、<b>月額に含まれる物と、別にかかる物</b>を入居前に確認しておくと、想定外の出費を減らせます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>含まれる物</td><td>月額に含まれる日用品の範囲</td></tr><tr><td>別にかかる物</td><td>おむつ・衣類・消耗品などの扱い</td></tr><tr><td>支払いの方法</td><td>実費の精算の仕方</td></tr><tr><td>明細</td><td>内訳を、確認できるか</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>契約書や重要事項の説明で、費用の範囲を確認する</li><li>別にかかる物を、リストにして質問する</li><li>見学のときに、実際の請求の例を聞く（<a href="/guide/shisetsu-hiyou-kazoku-futan/">家族の費用負担</a>）</li></ol>
<p class="note">費用の扱いは、施設や契約で異なります。書面での確認をおすすめします。</p>
<p><a href="/guide/cost/">老人ホームの費用の考え方</a>、<a href="/guide/visit-checklist/">見学のチェック項目</a>もご覧ください。</p>
''')

art('shisetsu-kaden-mochikomi-kakunin','施設への家電の持ち込み｜確認したいルール',
 '老人ホームに、テレビや電気ポットなどの家電を持ち込むときの、確認したいルールを整理しました。',
 '''<div class="summary"><b>結論：</b>家電の持ち込みは、<b>可否と、安全面のルール</b>を入居前に確認しておくと、入居の準備が進めやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>持ち込みの可否</td><td>家電の種類ごとの決まり</td></tr><tr><td>安全</td><td>火を使う物や、発熱する物の扱い</td></tr><tr><td>電気代</td><td>別に費用がかかるか</td></tr><tr><td>設置</td><td>コンセントの位置と、置く場所</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>持ち込みたい家電を、リストにする</li><li>施設に、可否と費用を聞く</li><li>入居前に、設置の場所を確認する（<a href="/guide/nyukyo-mae-mochimono/">入居前の持ち物</a>）</li></ol>
<p class="note">施設によっては、持ち込めない家電があります。事前にご確認ください。</p>
<p><a href="/guide/shisetsu-kyoshitsu-setsubi-kakunin/">居室の設備の確認</a>、<a href="/guide/kengaku-fukusou-mochimono/">見学の服装・持ち物</a>もご覧ください。</p>
''')

art('shisetsu-kazoku-houmon-hindo-kangaekata','入居後の家族の訪問の頻度｜無理のない通い方の考え方',
 '親が老人ホームに入居したあとの、家族の訪問の頻度や通い方の考え方を整理しました。',
 '''<div class="summary"><b>結論：</b>訪問の頻度は、<b>ご本人の様子と、家族の事情の両方</b>を見て決めると、続けやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>ご本人の様子</td><td>訪問を楽しみにしているか、疲れていないか</td></tr><tr><td>家族の事情</td><td>距離・仕事・育児などの状況</td></tr><tr><td>連絡手段</td><td>電話やオンラインとの組み合わせ</td></tr><tr><td>分担</td><td>きょうだいがいれば、順番を決める</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>無理のない頻度を、家族で話し合う</li><li>訪問以外の連絡方法も用意する（<a href="/guide/shisetsu-online-menkai-kangaekata/">オンライン面会の考え方</a>）</li><li>様子を見て、頻度を見直す</li></ol>
<p class="note">正解の頻度はありません。ご本人と家族が安心できる形を探してください。</p>
<p><a href="/guide/shisetsu-kazoku-renraku-tantou-kimekata/">連絡窓口の決め方</a>、<a href="/guide/shisetsu-menkai-jikan-kakunin/">面会時間の確認</a>もご覧ください。</p>
''')

art('shisetsu-houmon-shika-kakunin','施設での歯科・口腔ケア｜訪問歯科の有無を確認する',
 '老人ホームでの歯科の受診や、口腔ケアの体制について、入居前に確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>歯や口の健康は、<b>訪問歯科の有無と、日常の口腔ケアの体制</b>を確認しておくと、入居後に安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>訪問歯科</td><td>定期的に来てもらえるか</td></tr><tr><td>日常のケア</td><td>歯みがきや入れ歯の手入れの介助</td></tr><tr><td>受診の方法</td><td>通院の付き添いの有無</td></tr><tr><td>費用</td><td>診療や付き添いの費用の扱い</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>入居前に、歯科の対応を施設に聞く</li><li>ご本人の歯や入れ歯の状況を、伝える</li><li>かかりつけの歯科がある場合は、通院の方法を相談する</li></ol>
<p class="note">対応は、施設や契約で異なります。書面や説明で確認してください。</p>
<p><a href="/guide/iryo-taiou-shisetsu-erabikata/">医療対応から選ぶ</a>、<a href="/guide/shisetsu-kango-haichi-kakunin/">看護師の配置の確認</a>もご覧ください。</p>
''')

art('shisetsu-bousai-hinan-kunren-kakunin','施設の防災・避難訓練の確認｜見学で聞いておきたいこと',
 '老人ホームの防災や避難訓練の体制について、見学のときに確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>防災は、<b>訓練の頻度と、夜間の体制</b>を聞いておくと、施設の備えを判断する材料になります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>避難訓練</td><td>年に何回行っているか</td></tr><tr><td>夜間の体制</td><td>夜間の人数と、対応の流れ</td></tr><tr><td>備蓄</td><td>食料・水などの備え</td></tr><tr><td>家族への連絡</td><td>災害時の連絡の方法</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>見学のときに、防災の取り組みを質問する</li><li>災害時の家族への連絡方法を確認する（<a href="/guide/shisetsu-kinkyu-renraku/">緊急連絡の確認</a>）</li><li>結果を、施設ごとにメモして比べる</li></ol>
<p class="note">立地や建物によって、備えは異なります。分からない点は、遠慮なく質問してください。</p>
<p><a href="/guide/shisetsu-yakan-taisei-kakunin/">夜間の体制の確認</a>、<a href="/guide/visit-checklist/">見学のチェック項目</a>もご覧ください。</p>
''')

art('shisetsu-kojinjouhou-toriatsukai-kakunin','施設での個人情報の扱い｜入居前に確認したいこと',
 '老人ホームに入居するときの、個人情報や健康情報の扱いについて、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>個人情報は、<b>何を、誰と共有するか</b>を入居前に確認しておくと、安心して手続きを進められます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>集める情報</td><td>健康状態・既往歴・家族の連絡先など</td></tr><tr><td>共有の範囲</td><td>医療機関や、ほかの職員との共有</td></tr><tr><td>写真・記録</td><td>行事の写真などの扱い</td></tr><tr><td>同意書</td><td>書面の内容と、同意の範囲</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>同意書の内容を、読んで確認する</li><li>共有の範囲で、不安な点を質問する</li><li>写真の扱いなど、希望があれば伝える（<a href="/guide/shisetsu-kujou-soudan-saki/">困ったときの相談先</a>）</li></ol>
<p class="note">書面は、署名の前に、不明な点を確認しておきましょう。</p>
<p><a href="/guide/nyukyo-shinsa-nagare/">入居審査の流れ</a>、<a href="/guide/yuryo-contract-check/">契約書の確認</a>もご覧ください。</p>
''')

art('nyukyo-go-kusuri-kanri-shisetsu','入居後の薬の管理｜施設での預かりと、家族が確認したいこと',
 '老人ホームに入居したあとの、薬の管理の方法と、家族が確認しておきたい点を整理しました。',
 '''<div class="summary"><b>結論：</b>薬の管理は、<b>誰が、どのように管理するか</b>を入居前に確認しておくと、飲み忘れや間違いを減らせます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>管理の担当</td><td>施設の職員か、ご本人か</td></tr><tr><td>お薬手帳</td><td>持ち込みと、更新の方法</td></tr><tr><td>受診</td><td>かかりつけの医療機関との連携</td></tr><tr><td>変更</td><td>薬が変わったときの連絡</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>今の薬と、お薬手帳を整理する</li><li>施設に、薬の管理の方法を聞く（<a href="/guide/iryo-taiou-shisetsu-erabikata/">医療対応から選ぶ</a>）</li><li>薬の変更時の連絡方法を決める</li></ol>
<p class="note">薬の内容は、主治医や薬剤師の指示に沿ってください。</p>
<p><a href="/guide/shisetsu-kango-haichi-kakunin/">看護師の配置の確認</a>、<a href="/guide/nyukyo-mae-kenkou-shindansho/">入居前の健康診断書</a>もご覧ください。</p>
''')

art('shisetsu-shokuji-arerugi-taiou-kakunin','施設の食事とアレルギー・苦手な食べ物｜対応を確認する',
 '老人ホームの食事で、アレルギーや苦手な食べ物への対応について、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>食事の配慮は、<b>対応できる範囲と、伝え方</b>を入居前に確認しておくことが大切です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>アレルギー</td><td>対応の可否と、伝える方法</td></tr><tr><td>苦手な物</td><td>代わりの食事の有無</td></tr><tr><td>食事の形態</td><td>刻み・ミキサーなどの対応</td></tr><tr><td>費用</td><td>特別な食事の追加費用</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>アレルギーや苦手な物を、リストにする</li><li>施設に、対応の範囲を聞く（<a href="/guide/shisetsu-shokuji-kakunin/">食事の確認</a>）</li><li>入居後も、様子を見て、必要なら見直しを相談する</li></ol>
<p class="note">アレルギーは、命に関わることがあります。書面などで、職員に共有してください。</p>
<p><a href="/guide/shisetsu-shokuji-keitai-kangaekata/">食事の形態の考え方</a>、<a href="/guide/shisetsu-shokuji-keitai-henkou-taiou/">食事形態の変更への対応</a>もご覧ください。</p>
''')

art('kaigo-futan-gendogaku-shisetsu-kakunin','介護保険の負担限度額認定｜施設の食費・居住費で確認したいこと',
 '介護保険施設の食費や居住費に関わる、負担限度額の制度の考え方と、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>負担限度額は、<b>所得や資産などの条件で、食費・居住費の負担が軽くなる場合がある制度</b>です。対象かどうかは、自治体への確認が必要です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>対象の施設</td><td>介護保険施設などが対象となる場合がある</td></tr><tr><td>条件</td><td>所得や預貯金などによる</td></tr><tr><td>申請</td><td>自治体の窓口で手続きをする</td></tr><tr><td>確認</td><td>お住まいの自治体の案内で、最新の内容を確認</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>入居を考える施設が、対象かを確認する</li><li>自治体の窓口で、条件と申請の方法を聞く（<a href="/guide/kaigo-hiyou-gen-seido/">介護費用を減らす制度</a>）</li><li>必要な書類をそろえて、申請する</li></ol>
<p class="note">制度の内容は、変更されることがあります。最新の情報を、自治体で確認してください。</p>
<p><a href="/guide/kogaku-kaigo-service-hi-shisetsu/">高額介護サービス費</a>、<a href="/guide/kaigo-hoken-futan-wariai/">介護保険の負担割合</a>もご覧ください。</p>
''')

art('shisetsu-menkai-kiroku-kazoku-kakunin','施設の面会の記録と、様子の共有｜家族が確認したいこと',
 '老人ホームでの面会の記録や、ご本人の様子の共有について、家族が確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>様子の共有は、<b>どんな方法で、どのくらいの頻度で伝えてもらえるか</b>を確認しておくと、離れていても安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>面会の記録</td><td>来訪者の記録や、予約の方法</td></tr><tr><td>様子の共有</td><td>電話・書面・連絡アプリなど</td></tr><tr><td>頻度</td><td>定期の報告か、変化があったときか</td></tr><tr><td>担当</td><td>連絡の窓口になる職員</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>施設に、様子の共有の方法を質問する</li><li>家族の連絡の窓口を決める（<a href="/guide/shisetsu-kazoku-renraku-tantou-kimekata/">連絡窓口の決め方</a>）</li><li>必要なら、報告の頻度を相談する</li></ol>
<p class="note">共有の方法は、施設ごとに異なります。入居前に確認しておきましょう。</p>
<p><a href="/guide/shisetsu-menkai-jikan-kakunin/">面会時間の確認</a>、<a href="/guide/shisetsu-online-menkai-kangaekata/">オンライン面会の考え方</a>もご覧ください。</p>
''')

art('shisetsu-sentaku-irui-kanri-kakunin','施設での洗濯・衣類の管理｜名前付けと費用で確認したいこと',
 '老人ホームでの洗濯や衣類の管理について、入居前に確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>洗濯や衣類は、<b>誰が洗うか・名前付けの方法・費用</b>を入居前に確認しておくと、準備を進めやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>洗濯の担当</td><td>施設が行うか、家族が行うか</td></tr><tr><td>名前付け</td><td>衣類への記名の方法</td></tr><tr><td>費用</td><td>洗濯の費用が月額に含まれるか</td></tr><tr><td>衣類の量</td><td>必要な枚数と、季節ごとの入れ替え</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>洗濯の担当と費用を、施設に確認する</li><li>必要な枚数を聞いて、衣類を準備する（<a href="/guide/nyukyo-mae-mochimono/">入居前の持ち物</a>）</li><li>入居後の入れ替えの方法も確認する</li></ol>
<p class="note">洗濯できない素材の衣類は、扱いが難しい場合があります。入居前に、施設へご相談ください。</p>
<p><a href="/guide/shisetsu-nichiyouhin-hiyou-kakunin/">別にかかる日用品の費用</a>、<a href="/guide/shisetsu-kaden-mochikomi-kakunin/">家電の持ち込み</a>もご覧ください。</p>
''')

art('shisetsu-riyoubi-riyou-hiyou-kakunin','施設の理美容サービス｜訪問理美容の有無と費用を確認する',
 '老人ホームの理美容サービスについて、訪問理美容の有無や費用の確認点を整理しました。',
 '''<div class="summary"><b>結論：</b>理美容は、<b>訪問の頻度と、料金・予約の方法</b>を確認しておくと、入居後も身だしなみを保ちやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>訪問の有無</td><td>定期的に訪問があるか</td></tr><tr><td>料金</td><td>カットなどの料金は、実費か</td></tr><tr><td>予約</td><td>申し込みの方法</td></tr><tr><td>外出</td><td>近隣の理美容室を使えるか</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>入居前に、理美容サービスの有無を聞く</li><li>料金と予約の方法を確認する（<a href="/guide/shisetsu-hiyou-kazoku-futan/">家族の費用負担</a>）</li><li>ご本人の希望を、伝えておく</li></ol>
<p class="note">サービスの内容や料金は、施設によって異なります。書面などで確認してください。</p>
<p><a href="/guide/shisetsu-recreation-katsudou/">施設のレクリエーション活動</a>、<a href="/guide/shisetsu-gaishutsu-gaihaku-rule/">外出・外泊のルール</a>もご覧ください。</p>
''')

art('nyukyo-go-tentou-yobou-shisetsu-kakunin','入居後の転倒への備え｜施設での対策と、家族が確認したいこと',
 '老人ホームでの転倒への備えについて、施設の対策と、家族が確認しておきたい点を整理しました。',
 '''<div class="summary"><b>結論：</b>転倒は、<b>環境の整備と、見守りの体制</b>の両方で備えます。事故が起きたときの連絡も、入居前に確認しておきましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>環境</td><td>手すりや、段差の有無</td></tr><tr><td>見守り</td><td>夜間や移動時の見守りの体制</td></tr><tr><td>事故時の対応</td><td>連絡の方法と、医療機関への受診</td></tr><tr><td>ご本人の状態</td><td>歩行の状態や、使っている補助具</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>見学のときに、環境と見守りを確認する</li><li>事故が起きたときの、連絡の流れを聞く（<a href="/guide/shisetsu-kinkyu-renraku/">緊急連絡の確認</a>）</li><li>ご本人の状態を、施設に正確に伝える</li></ol>
<p class="note">転倒をゼロにすることは難しいため、備えと連絡の体制を確認しておくことが大切です。</p>
<p><a href="/guide/shisetsu-rehabili-taisei/">リハビリ体制の確認</a>、<a href="/guide/shisetsu-yakan-taisei-kakunin/">夜間の体制の確認</a>もご覧ください。</p>
''')

art('shisetsu-yakan-call-taiou-kakunin','夜間のナースコール・呼び出しの対応｜見学で聞いておきたいこと',
 '老人ホームの夜間の呼び出しの対応について、見学で確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>夜間の呼び出しは、<b>職員の人数と、駆けつけるまでの流れ</b>を聞いておくと、夜間の安心感を比べやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>職員の人数</td><td>夜間の配置の人数</td></tr><tr><td>呼び出し方法</td><td>ナースコールなどの設備</td></tr><tr><td>対応の流れ</td><td>呼び出しから駆けつけるまで</td></tr><tr><td>記録</td><td>夜間の様子の記録と共有</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>見学のときに、夜間の体制を質問する</li><li>呼び出し設備を、実際に見せてもらう（<a href="/guide/shisetsu-yakan-taisei-kakunin/">夜間の体制の確認</a>）</li><li>複数の施設で、答えを比べる</li></ol>
<p class="note">夜間の体制は、施設ごと・フロアごとに異なる場合があります。具体的に質問してください。</p>
<p><a href="/guide/shisetsu-kango-haichi-kakunin/">看護師の配置の確認</a>、<a href="/guide/visit-checklist/">見学のチェック項目</a>もご覧ください。</p>
''')

art('shisetsu-okozukai-kinsen-kanri-kakunin','施設での小遣い・金銭の管理｜預かりのルールを確認する',
 '老人ホームでの小遣いや金銭の管理について、預かりのルールと確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>金銭の管理は、<b>誰が管理するか・使途の記録・家族への報告</b>を入居前に確認しておくと、トラブルを防ぎやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>管理者</td><td>ご本人・家族・施設の誰が管理するか</td></tr><tr><td>預かり</td><td>施設が預かるかどうか</td></tr><tr><td>記録</td><td>出し入れの記録の有無</td></tr><tr><td>報告</td><td>家族への報告の方法と頻度</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>ご本人の希望と、必要な金額を整理する</li><li>施設の預かりのルールを、書面で確認する</li><li>記録の確認の方法を、決めておく（<a href="/guide/seinen-kouken-shisetsu-nyukyo/">成年後見と施設入居</a>）</li></ol>
<p class="note">貴重品や金銭は、施設によって、預かれない場合があります。事前にご確認ください。</p>
<p><a href="/guide/shisetsu-hiyou-kazoku-futan/">家族の費用負担</a>、<a href="/guide/shisetsu-kazoku-renraku-tantou-kimekata/">連絡窓口の決め方</a>もご覧ください。</p>
''')

art('shisetsu-kyoshitsu-kagi-privacy-kakunin','施設の居室の鍵とプライバシー｜入居前に確認したいこと',
 '老人ホームの居室の鍵や、プライバシーの扱いについて、入居前に確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>居室の鍵や出入りのルールは、<b>安全とプライバシーのバランス</b>を、入居前に確認しておくと安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>鍵</td><td>居室に鍵がかかるか、誰が持つか</td></tr><tr><td>職員の出入り</td><td>見回りや介助での出入りのルール</td></tr><tr><td>貴重品</td><td>保管の方法と、預かりの可否</td></tr><tr><td>来訪者</td><td>家族以外の来訪の扱い</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>見学のときに、鍵と出入りのルールを聞く</li><li>貴重品の保管方法を確認する（<a href="/guide/shisetsu-okozukai-kinsen-kanri-kakunin/">小遣い・金銭の管理</a>）</li><li>ご本人の希望を、施設に伝える</li></ol>
<p class="note">ルールは、施設や居室のタイプによって異なります。書面などで確認してください。</p>
<p><a href="/guide/shisetsu-kyoshitsu-setsubi-kakunin/">居室の設備の確認</a>、<a href="/guide/kyoshitsu-kojitsu-tashoshitsu/">個室と多床室の違い</a>もご覧ください。</p>
''')

art('shisetsu-nenmatsu-nenshi-sugoshikata-kakunin','施設での年末年始の過ごし方｜行事・面会・外泊で確認したいこと',
 '老人ホームでの年末年始の行事や、面会・外泊の取り扱いについて、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>年末年始は、<b>行事の内容と、面会・外泊の可否</b>を事前に確認しておくと、家族の予定を立てやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>行事</td><td>年末年始のイベントや、食事の内容</td></tr><tr><td>面会</td><td>年末年始の面会可能な日と時間</td></tr><tr><td>外泊・外出</td><td>帰省できるかと、手続き</td></tr><tr><td>体制</td><td>職員の体制が変わるかどうか</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>年末が近づく前に、施設に予定を聞く</li><li>面会や外泊の希望がある場合は、早めに伝える（<a href="/guide/shisetsu-gaishutsu-gaihaku-rule/">外出・外泊のルール</a>）</li><li>ご本人の体調を見て、無理のない過ごし方を決める</li></ol>
<p class="note">年末年始の対応は、施設ごとに異なります。直前になる前に、確認しておきましょう。</p>
<p><a href="/guide/shisetsu-menkai-jikan-kakunin/">面会時間の確認</a>、<a href="/guide/shisetsu-recreation-katsudou/">施設のレクリエーション活動</a>もご覧ください。</p>
''')

art('nyukyo-go-taichou-fuchou-renraku-kakunin','入居後の体調不良のとき｜連絡と受診の流れを確認する',
 '老人ホームに入居したあとの、体調不良のときの連絡と、受診の流れについて、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>体調不良のときは、<b>誰に・どの順番で連絡が来るか</b>と、受診の方法を、入居前に確認しておくと安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>連絡の方法</td><td>電話など、連絡の手段と順番</td></tr><tr><td>受診</td><td>協力医療機関の有無と、通院の付き添い</td></tr><tr><td>家族の判断</td><td>家族の同意が必要な場面</td></tr><tr><td>記録</td><td>状態の記録と、共有の方法</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>体調不良時の連絡の流れを、施設に聞く</li><li>かかりつけ医や、協力医療機関を確認する（<a href="/guide/iryo-taiou-shisetsu-erabikata/">医療対応から選ぶ</a>）</li><li>家族の連絡先を、最新の状態にしておく</li></ol>
<p class="note">体制は施設によって異なります。分からない点は、入居前に、遠慮なく質問してください。</p>
<p><a href="/guide/shisetsu-kinkyu-renraku/">緊急連絡の確認</a>、<a href="/guide/nyukyo-jibyou-shinkoku-kangaekata/">持病の伝え方</a>もご覧ください。</p>
''')

art('shisetsu-shokuin-soudan-kankei-dukuri','施設の職員への相談の仕方｜家族が関係を築くために',
 '老人ホームの職員に、家族が相談したり、要望を伝えたりするときの、考え方を整理しました。',
 '''<div class="summary"><b>結論：</b>職員への相談は、<b>事実と希望を分けて、具体的に伝える</b>と、受け止めてもらいやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>伝える内容</td><td>困っている事実と、希望を分ける</td></tr><tr><td>相手</td><td>まず担当の職員か、相談窓口か</td></tr><tr><td>方法</td><td>口頭か、書面か</td></tr><tr><td>頻度</td><td>小さな気づきも、早めに共有する</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>相談したい内容を、メモにまとめる</li><li>担当の職員や窓口に、時間をとってもらう（<a href="/guide/shisetsu-kujou-soudan-saki/">困ったときの相談先</a>）</li><li>話した内容と、その後の対応を、記録しておく</li></ol>
<p class="note">感謝の言葉を添えると、お互いに話しやすくなります。気になることは、早めに伝えましょう。</p>
<p><a href="/guide/shisetsu-kazoku-renraku-tantou-kimekata/">連絡窓口の決め方</a>、<a href="/guide/shisetsu-menkai-kiroku-kazoku-kakunin/">面会の記録と様子の共有</a>もご覧ください。</p>
''')

art('shisetsu-yuubin-takuhai-uketori-kakunin','施設での郵便・宅配の受け取り｜ご本人宛ての荷物の扱い',
 '老人ホームでの、ご本人宛ての郵便や宅配の受け取りについて、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>郵便や宅配は、<b>誰が受け取り、どう渡されるか</b>を、入居前に確認しておくと、行き違いを防げます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>受け取り</td><td>施設の窓口か、居室か</td></tr><tr><td>住所の届け出</td><td>住所変更の手続きの範囲</td></tr><tr><td>大切な書類</td><td>役所などからの通知の扱い</td></tr><tr><td>通販など</td><td>ご本人が注文した荷物の扱い</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>施設に、郵便・宅配の扱いを聞く</li><li>住所変更が必要な手続きを、整理する（<a href="/guide/shisetsu-juusho-henkou-tetsuzuki/">住所変更の手続き</a>）</li><li>大切な書類は、家族にも届くよう工夫する</li></ol>
<p class="note">重要な書類を見落とさないために、転送の設定なども検討してください。</p>
<p><a href="/guide/shisetsu-nichiyouhin-hiyou-kakunin/">別にかかる日用品の費用</a>、<a href="/guide/shisetsu-kojinjouhou-toriatsukai-kakunin/">個人情報の扱い</a>もご覧ください。</p>
''')

art('shisetsu-gyouji-sanka-kakunin','施設の行事への参加｜内容と、家族ができることの確認',
 '老人ホームの行事について、内容と、ご本人の参加の仕方、家族ができることを整理しました。',
 '''<div class="summary"><b>結論：</b>行事は、<b>内容・参加の自由度・家族の関われる場面</b>を、入居前に確認しておくと、入居後の暮らしを想像しやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>内容</td><td>季節の行事や、日常のレクリエーション</td></tr><tr><td>参加</td><td>参加は自由か、体調に合わせた配慮があるか</td></tr><tr><td>家族</td><td>家族が参加できる行事の有無</td></tr><tr><td>写真・報告</td><td>様子を共有してもらえるか</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>年間の行事の予定を、施設に聞く</li><li>ご本人の好みや体力に合うかを、考える（<a href="/guide/shisetsu-recreation-katsudou/">施設のレクリエーション活動</a>）</li><li>家族が参加できる行事の案内方法を確認する</li></ol>
<p class="note">行事の内容や頻度は、施設によって異なります。見学のときに、実際の様子を聞いてみてください。</p>
<p><a href="/guide/shisetsu-menkai-rule/">面会のルール</a>、<a href="/guide/shisetsu-kazokukai-unei-sanka/">家族会の運営と参加</a>もご覧ください。</p>
''')

art('shisetsu-seikatsu-rizumu-kakunin','施設での1日の生活リズム｜起床・食事・就寝の確認',
 '老人ホームでの、起床や食事、就寝などの1日の流れについて、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>生活リズムは、<b>施設の1日の流れと、ご本人の習慣</b>が合うかを確認しておくと、入居後に慣れやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>起床・就寝</td><td>時間の決まりの有無と、柔軟さ</td></tr><tr><td>食事</td><td>時間と、場所（食堂か居室か）</td></tr><tr><td>入浴</td><td>曜日や時間帯</td></tr><tr><td>自由時間</td><td>過ごし方や、外出の可否</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>ご本人の普段の1日を、書き出す</li><li>施設の1日の流れと、見比べる（<a href="/guide/shisetsu-shokuji-kakunin/">食事の確認</a>）</li><li>合わない点は、調整できるか質問する</li></ol>
<p class="note">施設には、決まった流れがあります。ご本人の習慣と違う点は、早めに相談してください。</p>
<p><a href="/guide/shisetsu-nyuyoku-kaisuu-kakunin/">入浴の回数</a>、<a href="/guide/shisetsu-nyukyomachi-sugoshikata/">入居待ちの過ごし方</a>もご覧ください。</p>
''')

art('shisetsu-shokuin-koutai-kakunin','施設の職員の入れ替わり｜見学のときに確認したいこと',
 '老人ホームの職員の入れ替わりについて、見学のときに確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>職員の入れ替わりは、<b>定着の状況と、引き継ぎの仕組み</b>を聞いておくと、ケアの安定を考える材料になります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>定着</td><td>職員の勤続年数の傾向を、聞いてみる</td></tr><tr><td>体制</td><td>人数と、時間帯ごとの配置</td></tr><tr><td>引き継ぎ</td><td>担当が変わるときの伝え方</td></tr><tr><td>相談窓口</td><td>困ったときに話せる人</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>見学のときに、職員体制について質問する（<a href="/guide/shisetsu-shokuin-taisei/">職員体制の確認</a>）</li><li>担当の職員が変わるときの連絡方法を聞く</li><li>家族が相談できる窓口を確認する（<a href="/guide/shisetsu-kujou-soudan-saki/">困ったときの相談先</a>）</li></ol>
<p class="note">回答は、施設ごとに異なります。数字で示されない場合も、説明の様子を参考にしてください。</p>
<p><a href="/guide/shisetsu-kango-haichi-kakunin/">看護職員の配置</a>、<a href="/guide/visit-checklist/">見学チェックリスト</a>もご覧ください。</p>
''')

art('shisetsu-care-plan-minaoshi-kakunin','ケアプランの見直し｜家族が確認したい場面と伝え方',
 '老人ホームでのケアプランの見直しについて、家族が確認したい場面と、伝え方を整理しました。',
 '''<div class="summary"><b>結論：</b>ケアプランは、<b>見直しの時期と、家族が意見を伝える場</b>を確認しておくと、ご本人の希望を反映しやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>見直しの時期</td><td>定期的か、状態が変わったときか</td></tr><tr><td>家族の参加</td><td>説明を受けたり、意見を伝えたりする場</td></tr><tr><td>ご本人の希望</td><td>好みや、やりたいことの伝え方</td></tr><tr><td>記録</td><td>変更の内容を、書面でもらえるか</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>見直しの時期と流れを、施設に聞く</li><li>ご本人の希望や気になる点を、メモにまとめる</li><li>変更の内容を、書面などで確認する（<a href="/guide/kaigo-kubun-henko-shisetsu/">要介護度の変更と施設</a>）</li></ol>
<p class="note">見直しの進め方は、施設や状況によって異なります。気になることは、早めに伝えてください。</p>
<p><a href="/guide/shisetsu-kazoku-renraku-tantou-kimekata/">連絡窓口の決め方</a>、<a href="/guide/youkaigo-nintei-flow/">要介護認定の流れ</a>もご覧ください。</p>
''')

art('shisetsu-nyukyosha-doushi-kankei-kakunin','入居者同士の関係｜トラブルのときの施設の対応を確認する',
 '老人ホームでの入居者同士の関係について、トラブルがあったときの対応を、事前に確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>入居者同士の関係は、<b>困ったときの相談先と、施設の対応の流れ</b>を、入居前に確認しておくと安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>相談先</td><td>家族やご本人が話せる窓口</td></tr><tr><td>対応の流れ</td><td>状況の確認と、対応の進め方</td></tr><tr><td>居室・席</td><td>環境を変える対応ができるか</td></tr><tr><td>記録</td><td>出来事の記録と、家族への連絡</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>見学のときに、トラブル時の対応を質問する</li><li>ご本人の様子の変化に、早めに気づけるよう、面会で話を聞く（<a href="/guide/menkai-kazoku-shisetsu/">家族の面会</a>）</li><li>困ったときは、まず施設の窓口に相談する</li></ol>
<p class="note">人間関係は、慣れるまでに時間がかかることもあります。ご本人の気持ちを、ゆっくり聞いてください。</p>
<p><a href="/guide/shisetsu-kujou-soudan-saki/">困ったときの相談先</a>、<a href="/guide/shisetsu-recreation-katsudou/">施設のレクリエーション活動</a>もご覧ください。</p>
''')

art('nyukyo-go-ishi-ouchin-kakunin','入居後の医師の往診｜頻度と、家族への連絡を確認する',
 '老人ホームでの医師の往診について、頻度や、家族への連絡の仕方を、入居前に確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>往診は、<b>頻度・担当の医師・家族への連絡</b>を、入居前に確認しておくと、体調の変化があったときも安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>頻度</td><td>定期の往診が、どのくらいあるか</td></tr><tr><td>担当医</td><td>協力医療機関か、かかりつけ医を続けられるか</td></tr><tr><td>家族への連絡</td><td>診察の結果の伝え方</td></tr><tr><td>費用</td><td>医療費の扱い</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>往診の体制を、施設に聞く（<a href="/guide/iryo-taiou-shisetsu-erabikata/">医療対応から選ぶ</a>）</li><li>かかりつけ医を続けたいかを、整理する</li><li>医療費の扱いを確認する（<a href="/guide/nyukyo-go-iryouhi-kangaekata/">入居後の医療費の考え方</a>）</li></ol>
<p class="note">往診の体制は、施設によって異なります。分からない点は、入居前に質問してください。</p>
<p><a href="/guide/nyukyo-go-taichou-fuchou-renraku-kakunin/">体調不良のときの連絡</a>、<a href="/guide/shisetsu-kinkyu-renraku/">緊急連絡の確認</a>もご覧ください。</p>
''')

art('shisetsu-kyoshitsu-ondo-kakunin','施設の居室の温度管理｜空調と、ご本人の感じ方の確認',
 '老人ホームの居室の温度管理について、空調の仕組みと、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>居室の温度は、<b>空調の仕組みと、ご本人が調整できるか</b>を確認しておくと、暑さ寒さのストレスを減らしやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>空調</td><td>個別に調整できるか、共用か</td></tr><tr><td>設定</td><td>施設の決まった温度があるか</td></tr><tr><td>ご本人の感じ方</td><td>暑さ・寒さの訴え方</td></tr><tr><td>持ち込み</td><td>ひざ掛けなど、使える物</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>見学のとき、居室の空調について質問する（<a href="/guide/shisetsu-kyoshitsu-setsubi-kakunin/">居室の設備の確認</a>）</li><li>ご本人の好みの温度を、施設に伝える</li><li>季節の変わり目に、様子を確認する</li></ol>
<p class="note">感じ方は、人によって異なります。ご本人の訴えを、職員に伝えやすい形にしておきましょう。</p>
<p><a href="/guide/kyoshitsu-kojitsu-tashoshitsu/">個室と多床室の違い</a>、<a href="/guide/shisetsu-kaden-mochikomi-kakunin/">家電の持ち込み</a>もご覧ください。</p>
''')

art('shisetsu-menkai-shitsu-kankyou-kakunin','施設での面会の場所｜居室・面会室・共用スペースの違い',
 '老人ホームでの面会の場所について、居室や面会室、共用スペースの違いと、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>面会の場所は、<b>どこで、どのくらい落ち着いて過ごせるか</b>を確認しておくと、訪問の計画が立てやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>居室</td><td>入れるか、人数の決まり</td></tr><tr><td>面会室</td><td>予約が必要か</td></tr><tr><td>共用スペース</td><td>ほかの入居者との関わり</td></tr><tr><td>外出</td><td>近くで過ごせる場所</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>面会できる場所を、施設に聞く（<a href="/guide/shisetsu-menkai-rule/">面会のルール</a>）</li><li>ご本人が落ち着く場所を、選ぶ</li><li>時間帯も、あわせて確認する（<a href="/guide/shisetsu-menkai-jikan-kakunin/">面会時間の確認</a>）</li></ol>
<p class="note">面会の決まりは、施設や状況によって変わります。訪問の前に、最新の内容を確認してください。</p>
<p><a href="/guide/shisetsu-online-menkai-kangaekata/">オンライン面会</a>、<a href="/guide/shisetsu-kazoku-houmon-hindo-kangaekata/">家族の訪問頻度</a>もご覧ください。</p>
''')

art('shisetsu-kazoku-tegami-denwa-kakunin','施設に入った家族との電話・手紙｜連絡の取り方を確認する',
 '老人ホームに入った家族と、電話や手紙でやり取りするときの、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>電話や手紙は、<b>取り次ぎの方法と、時間帯</b>を確認しておくと、ご本人との連絡を続けやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>電話</td><td>居室に電話があるか、職員が取り次ぐか</td></tr><tr><td>時間帯</td><td>かけてよい時間</td></tr><tr><td>手紙・荷物</td><td>届け方と、渡し方</td></tr><tr><td>ご本人の状態</td><td>聞こえや、読みやすさ</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>施設に、電話や手紙の扱いを聞く</li><li>ご本人が使いやすい手段を、選ぶ（<a href="/guide/shisetsu-yuubin-takuhai-uketori-kakunin/">郵便・宅配の受け取り</a>）</li><li>定期的に連絡する時間を、決めておく</li></ol>
<p class="note">ご本人の状態によって、使いやすい手段は変わります。無理のない形で続けてください。</p>
<p><a href="/guide/shisetsu-kazoku-renraku-tantou-kimekata/">連絡窓口の決め方</a>、<a href="/guide/shisetsu-nyukyo-oya-kimochi-seiri/">親の気持ちの整理</a>もご覧ください。</p>
''')

art('shisetsu-keiyaku-kaiyaku-shoumei-kakunin','施設の契約の解約条件｜契約前に書面で確認したいこと',
 '老人ホームの契約について、解約の条件を、契約前に書面で確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>解約の条件は、<b>いつ・どんな場合に・何が返るか</b>を、契約前に書面で確認しておくのが基本です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>解約の場合</td><td>本人の希望や、入院などの場合の扱い</td></tr><tr><td>通知</td><td>事前に伝える期間</td></tr><tr><td>返金</td><td>入居一時金などの扱い</td></tr><tr><td>原状回復</td><td>居室の扱いと、費用</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>契約書の、解約にあたる部分を読む</li><li>分からない点を、書面で質問する（<a href="/guide/yuryo-contract-check/">有料老人ホームの契約の確認</a>）</li><li>説明の内容を、記録しておく</li></ol>
<p class="note">契約の内容は、施設ごとに異なります。気になる点は、署名の前に、確認しておきましょう。</p>
<p><a href="/guide/nyukyo-ichijikin-shokyaku/">入居一時金の償却</a>、<a href="/guide/shisetsu-taikyo-genjou-kaifuku/">退去時の原状回復</a>もご覧ください。</p>
''')

art('shisetsu-menkai-fukusou-mochimono-kakunin','施設に面会へ行くときの服装と持ち物｜確認しておきたいこと',
 '老人ホームに面会へ行くときの、服装や持ち物について、事前に確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>面会の服装や持ち物は、<b>施設のルール</b>を事前に確認し、ご本人の負担にならない物を選ぶと安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>服装</td><td>特に決まりがあるか、動きやすさ</td></tr><tr><td>持ち物</td><td>差し入れの可否と、食べ物のルール</td></tr><tr><td>手指の消毒</td><td>入口での手順</td></tr><tr><td>体調</td><td>自分の体調が悪いときの対応</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>面会のルールを、施設に確認する（<a href="/guide/shisetsu-menkai-rule/">面会のルール</a>）</li><li>差し入れの可否を聞く</li><li>当日の持ち物を、前日に準備する</li></ol>
<p class="note">面会のルールは、施設や時期によって変わることがあります。行く前に、最新の案内を確認してください。</p>
<p><a href="/guide/shisetsu-menkai-jikan-kakunin/">面会の時間の確認</a>、<a href="/guide/shisetsu-menkai-shitsu-kankyou-kakunin/">面会する部屋の環境</a>もご覧ください。</p>
''')

art('shisetsu-nyuyoku-kibou-tsutaekata','施設の入浴について希望を伝える｜好みや不安の共有のしかた',
 '老人ホームでの入浴について、ご本人の好みや不安を、施設に伝えるときのポイントを整理しました。',
 '''<div class="summary"><b>結論：</b>入浴は、<b>好み・不安・体調</b>を、事前に職員へ共有しておくと、安心して過ごしやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>好み</td><td>お湯の温度や、入る時間帯</td></tr><tr><td>不安</td><td>介助されることへの抵抗感</td></tr><tr><td>体調</td><td>皮膚の状態や、持病</td></tr><tr><td>希望の回数</td><td>施設の決まりとの兼ね合い</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>ご本人の好みや、不安を聞いておく</li><li>入浴の仕組みを、施設に確認する（<a href="/guide/shisetsu-nyuyoku-kaisuu-kakunin/">入浴の回数の確認</a>）</li><li>希望をケアの担当者に伝える（<a href="/guide/shisetsu-nyuyoku-haisetsu-kaijo/">入浴・排せつの介助</a>）</li></ol>
<p class="note">施設の体制により、希望に沿えない場合もあります。事前に、話し合っておきましょう。</p>
<p><a href="/guide/shisetsu-care-plan-minaoshi-kakunin/">ケアプランの見直し</a>、<a href="/guide/shisetsu-kazoku-renraku-tantou-kimekata/">家族の連絡担当の決め方</a>もご覧ください。</p>
''')

art('shisetsu-pet-menkai-kakunin','施設でのペットとの面会｜連れていけるか、確認したいこと',
 '老人ホームのご本人にペットを会わせたいときの、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>ペットの面会は、<b>施設のルールと、衛生面の条件</b>を事前に確認することが大切です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>可否</td><td>ペットを連れて入れるか</td></tr><tr><td>場所</td><td>居室か、決まった場所か</td></tr><tr><td>衛生</td><td>ワクチンや、ケージの条件</td></tr><tr><td>他の入居者</td><td>アレルギーや、苦手な方への配慮</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>ペットの面会ができるか、施設に聞く（<a href="/guide/shisetsu-pet-ka-kangaekata/">ペット可の考え方</a>）</li><li>条件を、書面で確認する</li><li>当日の移動や、ペットの負担を考える</li></ol>
<p class="note">ペットの面会は、認めていない施設もあります。事前の確認が欠かせません。</p>
<p><a href="/guide/shisetsu-menkai-rule/">面会のルール</a>、<a href="/guide/shisetsu-nyukyo-oya-kimochi-seiri/">親御さんの気持ちの整理</a>もご覧ください。</p>
''')

art('shisetsu-nyukyo-ochitsuku-made-kangaekata','入居後に落ち着くまでの期間｜ご本人と家族ができること',
 '老人ホームに入居したあと、ご本人が環境に慣れるまでの、家族ができることを整理しました。',
 '''<div class="summary"><b>結論：</b>入居直後は、<b>環境の変化</b>で、気持ちが不安定になることもあります。焦らず、少しずつ慣れていく見方が大切です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>最初の期間</td><td>環境になれるまで、個人差がある</td></tr><tr><td>家族の関わり</td><td>無理のない面会や連絡</td></tr><tr><td>職員との共有</td><td>ご本人の様子の伝え合い</td></tr><tr><td>思い出の物</td><td>なじみの物を居室に置く</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>入居後の様子を、職員に聞く（<a href="/guide/shisetsu-nyukyomachi-sugoshikata/">入居までの過ごし方</a>）</li><li>なじみの物を持ち込む（<a href="/guide/nyukyo-mae-mochimono/">入居前の持ち物</a>）</li><li>気になる変化は、早めに伝える</li></ol>
<p class="note">慣れるまでの期間は人それぞれです。気になるときは、職員に相談してください。</p>
<p><a href="/guide/shisetsu-kazoku-houmon-hindo-kangaekata/">家族の訪問頻度の考え方</a>、<a href="/guide/shisetsu-nyukyo-oya-kimochi-seiri/">親御さんの気持ちの整理</a>もご覧ください。</p>
''')

art('shisetsu-hokensho-shorui-kanri-kakunin','施設での保険証・書類の管理｜預け方と、確認したいこと',
 '老人ホームでの、保険証や重要書類の管理について、預け方や、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>保険証や書類は、<b>誰が、どこで管理するか</b>を、入居時に確認しておくと、更新や手続きがスムーズです。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>保管場所</td><td>施設で預かるか、家族が持つか</td></tr><tr><td>更新時</td><td>更新の案内の受け取り先</td></tr><tr><td>コピー</td><td>家族の手元にも写しを残す</td></tr><tr><td>個人情報</td><td>取り扱いのルール</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>管理の方法を、入居時に確認する</li><li>書類の写しを、家族でも保管する（<a href="/guide/kaigo-hoken-koushin-shinsa-kakunin/">介護保険の更新</a>）</li><li>個人情報の扱いを確認する（<a href="/guide/shisetsu-kojinjouhou-toriatsukai-kakunin/">個人情報の取り扱い</a>）</li></ol>
<p class="note">書類の預かり方は、施設ごとに異なります。署名の前に、内容を確認してください。</p>
<p><a href="/guide/kaigo-futan-gendogaku-shisetsu-kakunin/">負担の限度額の確認</a>、<a href="/guide/nyukyo-go-iryouhi-kangaekata/">入居後の医療費の考え方</a>もご覧ください。</p>
''')

art('shisetsu-mitori-kazoku-junbi-kakunin','看取り期に家族が準備しておくこと｜施設と確認したい連絡と付き添い',
 '老人ホームで看取り期を迎えるときに、家族が準備しておきたいことと、施設に確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>看取り期は、<b>連絡の方法と、付き添いのルール</b>を、早めに施設と確認しておくと、慌てずに済みます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>連絡</td><td>夜間も含めた連絡の方法</td></tr><tr><td>付き添い</td><td>泊まれるか、面会の時間</td></tr><tr><td>希望</td><td>ご本人と家族の希望を伝える</td></tr><tr><td>手続き</td><td>その後の流れの確認</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>施設の看取りの方針を、確認する（<a href="/guide/mitori-taiou-shisetsu/">看取り対応の施設</a>）</li><li>家族で、希望を話し合う（<a href="/guide/shisetsu-mitori-doui-kakunin/">看取りの同意の確認</a>）</li><li>その後の手続きを確認する（<a href="/guide/mitori-go-shisetsu-tetsuzuki/">看取り後の手続き</a>）</li></ol>
<p class="note">看取りの体制は、施設によって異なります。入居前や、早い段階で確認しておくと安心です。</p>
<p><a href="/guide/shisetsu-kinkyu-renraku/">緊急連絡の確認</a>、<a href="/guide/shisetsu-kazoku-renraku-tantou-kimekata/">家族の連絡担当の決め方</a>もご覧ください。</p>
''')

art('shisetsu-nyukyo-mae-ie-katazuke-kakunin','入居前の実家の片付け｜進める時期と、家族で確認したいこと',
 '親御さんの老人ホーム入居にあわせて、実家を片付けるときの、時期と確認したいことを整理しました。',
 '''<div class="summary"><b>結論：</b>実家の片付けは、<b>入居の準備と並行して、少しずつ</b>進めると、負担を分けやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>時期</td><td>入居前か、入居後か</td></tr><tr><td>持っていく物</td><td>居室に持ち込める物の確認</td></tr><tr><td>残す物</td><td>思い出の物や、大切な書類</td></tr><tr><td>家の今後</td><td>住み続けるか、手放すか</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>持ち込める物を、施設に確認する（<a href="/guide/nyukyo-mae-mochimono/">入居前の持ち物</a>）</li><li>家の今後を、家族で話し合う（<a href="/guide/shisetsu-sumikae-timing/">住み替えの時期</a>）</li><li>片付けは、本人の気持ちを聞きながら進める（<a href="/guide/shisetsu-nyukyo-oya-kimochi-seiri/">親御さんの気持ちの整理</a>）</li></ol>
<p class="note">実家の物には、思い出が詰まっています。急がず、ご本人の気持ちを大切に進めましょう。</p>
<p><a href="/guide/oya-shisan-shisetsu-hiyou-souzoku/">親の資産と施設費用</a>、<a href="/guide/kengaku-fukusou-mochimono/">見学の服装と持ち物</a>もご覧ください。</p>
''')

art('shisetsu-kazoku-kinkyo-houkoku-kakunin','施設からの近況報告の方法｜家族が確認しておきたいこと',
 '老人ホームから、ご本人の近況をどのように家族へ伝えてもらえるか、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>近況の報告は、<b>方法・頻度・内容</b>を、入居時に確認しておくと、離れていても様子が分かりやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>方法</td><td>電話・手紙・アプリなど</td></tr><tr><td>頻度</td><td>定期の報告があるか</td></tr><tr><td>内容</td><td>健康・食事・過ごし方</td></tr><tr><td>連絡先</td><td>誰に連絡が入るか</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>報告の方法を、施設に聞く</li><li>連絡先を決めておく（<a href="/guide/shisetsu-kazoku-renraku-tantou-kimekata/">家族の連絡担当の決め方</a>）</li><li>必要なら、家族会や面会で補う（<a href="/guide/shisetsu-kazokukai-unei-sanka/">家族会への参加</a>）</li></ol>
<p class="note">報告の方法や頻度は、施設によって異なります。希望がある場合は、早めに伝えましょう。</p>
<p><a href="/guide/shisetsu-mimamori-kiki-ict/">見守り機器とICT</a>、<a href="/guide/shisetsu-menkai-rule/">面会のルール</a>もご覧ください。</p>
''')

art('shisetsu-shumi-mochikomi-kakunin','施設に趣味の物を持ち込む｜楽器・手芸・本などの確認ポイント',
 '老人ホームに、趣味の道具や楽しみの物を持ち込むときの、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>趣味の物は、<b>安全面と、置く場所</b>を確認すると、持ち込みやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>種類</td><td>楽器・手芸・本・園芸など</td></tr><tr><td>安全</td><td>刃物や火を使う物の扱い</td></tr><tr><td>場所</td><td>居室に置けるか、共用部で使うか</td></tr><tr><td>音</td><td>周囲への配慮</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>持ち込みたい物を、リストにする</li><li>施設に、持ち込める物を確認する（<a href="/guide/shisetsu-kaden-mochikomi-kakunin/">家電の持ち込み</a>）</li><li>活動の場を確認する（<a href="/guide/shisetsu-recreation-katsudou/">レクリエーション活動</a>）</li></ol>
<p class="note">持ち込みの決まりは、施設ごとに異なります。事前に、確認しておきましょう。</p>
<p><a href="/guide/shisetsu-kyoshitsu-setsubi-kakunin/">居室の設備の確認</a>、<a href="/guide/nyukyo-mae-mochimono/">入居前の持ち物</a>もご覧ください。</p>
''')

art('shisetsu-kengaku-barrier-free-kakunin','施設の見学でバリアフリーを確認する｜車いすの動きやすさの見方',
 '老人ホームを見学するときに、車いすでの動きやすさや、バリアフリーの状況を確認する点を整理しました。',
 '''<div class="summary"><b>結論：</b>バリアフリーは、<b>段差・廊下の幅・トイレや浴室</b>の3点を、実際に歩いて確認すると分かりやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>段差</td><td>出入口や、居室の入口</td></tr><tr><td>廊下</td><td>車いすですれ違えるか</td></tr><tr><td>トイレ・浴室</td><td>介助しやすい広さか</td></tr><tr><td>手すり</td><td>必要な場所についているか</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>見学のときに、確認項目を持っていく（<a href="/guide/visit-checklist/">見学のチェックリスト</a>）</li><li>実際に歩いて、動きを確かめる</li><li>気になる点を、あとで質問する（<a href="/guide/shisetsu-kengaku-ato-kotowari/">見学後の断り方</a>）</li></ol>
<p class="note">使いやすさは、ご本人の状態によって変わります。できればご本人と一緒に見学しましょう。</p>
<p><a href="/guide/shisetsu-rehabili-taisei/">リハビリの体制</a>、<a href="/guide/kyoshitsu-kojitsu-tashoshitsu/">個室と多床室の違い</a>もご覧ください。</p>
''')

art('shisetsu-shokuji-konomi-tsutaekata','施設に食事の好みを伝える｜好き嫌いと食べ方の伝え方',
 '老人ホームに、ご本人の食事の好みや食べ方を伝えるときの、伝え方と確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>食事の好みは、<b>好きな物・苦手な物・食べ方の癖</b>を、入居前にメモで渡しておくと伝わりやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>好きな物</td><td>よく食べていた料理</td></tr><tr><td>苦手な物</td><td>食べられない物と、理由</td></tr><tr><td>食べ方</td><td>ゆっくり食べる、など</td></tr><tr><td>対応</td><td>施設で調整できる範囲</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>ご本人の好みを、メモにまとめる</li><li>施設に、調整できる範囲を聞く（<a href="/guide/shisetsu-shokuji-kakunin/">食事の確認</a>）</li><li>形態や、アレルギーは別に伝える（<a href="/guide/shisetsu-shokuji-arerugi-taiou-kakunin/">食事のアレルギー対応</a>）</li></ol>
<p class="note">食事の内容は、施設の体制で異なります。希望は早めに、相談しましょう。</p>
<p><a href="/guide/shisetsu-shokuji-keitai-kangaekata/">食事の形態の考え方</a>、<a href="/guide/shisetsu-menkai-fukusou-mochimono-kakunin/">面会の服装と持ち物</a>もご覧ください。</p>
''')

art('shisetsu-ishi-henkou-kakunin','入居後のかかりつけ医の考え方｜施設の医師と通院の確認点',
 '老人ホームに入居したあとの、かかりつけ医や施設の医師との関わり方と、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>入居後の医療は、<b>協力医療機関と、今のかかりつけ医</b>をどう使い分けるかを、先に確認しておくと安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>協力医療機関</td><td>定期的な診察の有無</td></tr><tr><td>かかりつけ医</td><td>今の先生を続けられるか</td></tr><tr><td>通院</td><td>付き添いは誰がするか</td></tr><tr><td>情報共有</td><td>薬や病歴を伝える</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>今のかかりつけ医と、通院の頻度を整理する</li><li>施設の医療体制を確認する（<a href="/guide/nyukyo-go-iryouhi-kangaekata/">入居後の医療費の考え方</a>）</li><li>薬や病歴を、施設に伝える（<a href="/guide/nyukyo-go-kusuri-kanri-shisetsu/">薬の管理の確認</a>）</li></ol>
<p class="note">医療の体制は、施設の種類で異なります。入居前に、直接聞いて確認してください。</p>
<p><a href="/guide/shisetsu-kinkyu-renraku/">緊急連絡の確認</a>、<a href="/guide/shisetsu-hokensho-shorui-kanri-kakunin/">保険証など書類の管理</a>もご覧ください。</p>
''')

art('shisetsu-ninchisho-kengaku-point','認知症の方の施設見学｜スタッフの関わり方と環境の見方',
 '認知症のご家族の施設を見学するときに、スタッフの関わり方や環境で見たい点を整理しました。',
 '''<div class="summary"><b>結論：</b>認知症の方の見学は、<b>声かけの様子・環境の分かりやすさ・過ごし方</b>の3点を見ると、違いが分かりやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>声かけ</td><td>スタッフの話し方と、待つ姿勢</td></tr><tr><td>環境</td><td>迷いにくい配置や、表示</td></tr><tr><td>過ごし方</td><td>日中の活動と、落ち着ける場所</td></tr><tr><td>安全</td><td>見守りと、出入りの管理</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>見学の目的と、聞きたいことを整理する</li><li>ご本人の様子に合う環境かを見る（<a href="/guide/ninchisho-shisetsu-minukikata/">認知症の施設の見方</a>）</li><li>気になった点を、後で質問する（<a href="/guide/visit-checklist/">見学のチェックリスト</a>）</li></ol>
<p class="note">合う環境は、ご本人の状態で変わります。できればご本人の様子も、一緒に確認しましょう。</p>
<p><a href="/guide/ninchisho-group-home/">グループホーム</a>、<a href="/guide/shisetsu-kengaku-barrier-free-kakunin/">見学でバリアフリーを確認する</a>もご覧ください。</p>
''')

art('shisetsu-kojinjouhou-doui-kakunin','施設の個人情報の同意書｜内容と確認したい点',
 '老人ホームの入居時にサインする、個人情報に関する同意書の内容と、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>同意書は、<b>どの情報を、誰と共有するか</b>を読んで、分からない点は署名の前に聞くのが基本です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>共有先</td><td>医療機関や、家族など</td></tr><tr><td>目的</td><td>何のために使うか</td></tr><tr><td>範囲</td><td>写真や、記録の扱い</td></tr><tr><td>期間</td><td>保管される期間</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>同意書を、持ち帰って読む</li><li>分からない言葉は、質問する（<a href="/guide/shisetsu-kojinjouhou-toriatsukai-kakunin/">個人情報の取り扱い</a>）</li><li>家族で、内容を共有する</li></ol>
<p class="note">同意の範囲は、あとから相談できる場合もあります。まず、施設に確認しましょう。</p>
<p><a href="/guide/shisetsu-keiyaku-kaiyaku-shoumei-kakunin/">契約と解約の確認</a>、<a href="/guide/shisetsu-hokensho-shorui-kanri-kakunin/">保険証など書類の管理</a>もご覧ください。</p>
''')

art('shisetsu-sentaku-kakunin','施設の洗濯の扱い｜名前書きと、持ち帰りの確認点',
 '老人ホームでの洗濯の扱いについて、名前書きや持ち帰りなど、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>洗濯は、<b>誰が洗うか・費用・名前の付け方</b>を入居前に確認しておくと、衣類のトラブルを防ぎやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>洗う人</td><td>施設か、家族か</td></tr><tr><td>費用</td><td>料金に含まれるか</td></tr><tr><td>名前</td><td>記名の方法</td></tr><tr><td>素材</td><td>洗えない素材の扱い</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>衣類の洗濯の方法を、施設に確認する</li><li>記名の方法を確認する（<a href="/guide/nyukyo-mae-mochimono/">入居前の持ち物</a>）</li><li>持ち帰りが必要な物を決める（<a href="/guide/shisetsu-riyoubi-riyou-hiyou-kakunin/">利用料の確認</a>）</li></ol>
<p class="note">洗濯の対応は、施設によって異なります。入居前に確認しておきましょう。</p>
<p><a href="/guide/shisetsu-kyoshitsu-setsubi-kakunin/">居室の設備の確認</a>、<a href="/guide/shisetsu-shumi-mochikomi-kakunin/">趣味の物の持ち込み</a>もご覧ください。</p>
''')

art('shisetsu-kodoku-kouryuu-kakunin','施設での交流と孤立を防ぐ｜スタッフの関わりと家族ができること',
 '老人ホームでご本人が孤立しないための、スタッフの関わりと、家族ができることを整理しました。',
 '''<div class="summary"><b>結論：</b>交流の機会は、<b>活動への参加・スタッフとの会話・家族の面会</b>の3つで支えると、孤立を防ぎやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>活動</td><td>レクリエーションなどの参加状況</td></tr><tr><td>会話</td><td>スタッフとの日常の会話</td></tr><tr><td>面会</td><td>家族の訪問や連絡</td></tr><tr><td>様子</td><td>表情や、食欲の変化</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>施設に、日頃の過ごし方を聞く（<a href="/guide/shisetsu-recreation-katsudou/">レクリエーション活動</a>）</li><li>面会や連絡の頻度を考える（<a href="/guide/shisetsu-kazoku-houmon-hindo-kangaekata/">家族の訪問頻度</a>）</li><li>気になる変化は、早めに伝える（<a href="/guide/shisetsu-kazoku-kinkyo-houkoku-kakunin/">近況報告の方法</a>）</li></ol>
<p class="note">参加のしやすさは、ご本人の状態や性格で変わります。無理のない形で相談しましょう。</p>
<p><a href="/guide/shisetsu-menkai-rule/">面会のルール</a>、<a href="/guide/shisetsu-online-menkai-kangaekata/">オンライン面会の考え方</a>もご覧ください。</p>
''')

art('shisetsu-sumaho-tablet-riyou-kakunin','施設でスマホやタブレットを使う｜持ち込みと利用の確認点',
 '老人ホームでスマートフォンやタブレットを使いたいときの、持ち込みと利用で確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>スマホやタブレットは、<b>充電・保管・通信環境</b>を確認すると、家族との連絡に活用しやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>持ち込み</td><td>居室で使えるか</td></tr><tr><td>充電</td><td>充電の場所と、安全面</td></tr><tr><td>通信</td><td>Wi-Fiなどの有無</td></tr><tr><td>管理</td><td>紛失や、操作の支援</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>使いたい目的を、整理する（<a href="/guide/shisetsu-online-menkai-kangaekata/">オンライン面会の考え方</a>）</li><li>施設に、利用の決まりを確認する</li><li>必要なら、操作の支援を相談する</li></ol>
<p class="note">機器の扱いは、施設ごとに決まりが異なります。入居前に確認しておきましょう。</p>
<p><a href="/guide/shisetsu-shumi-mochikomi-kakunin/">趣味の物の持ち込み</a>、<a href="/guide/shisetsu-kyoshitsu-setsubi-kakunin/">居室の設備の確認</a>もご覧ください。</p>
''')

art('shisetsu-youbou-tsutaekata','施設への要望の伝え方｜相談しやすい進め方',
 '老人ホームに、ケアや生活への要望を伝えるときの、相談しやすい進め方を整理しました。',
 '''<div class="summary"><b>結論：</b>要望は、<b>事実と希望を分けて</b>、担当者に具体的に伝えると、話し合いが進みやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>事実</td><td>いつ・何があったか</td></tr><tr><td>希望</td><td>どうしてほしいか</td></tr><tr><td>相手</td><td>まず担当のスタッフへ</td></tr><tr><td>記録</td><td>伝えた日と内容を残す</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>気になったことを、メモにまとめる</li><li>担当者に、落ち着いて伝える（<a href="/guide/shisetsu-kazoku-renraku-tantou-kimekata/">家族の連絡担当の決め方</a>）</li><li>解決しないときは、相談先を確認する（<a href="/guide/shisetsu-kazokukai-unei-sanka/">家族会への参加</a>）</li></ol>
<p class="note">伝え方に迷うときは、まず施設の相談窓口に、確認してみましょう。</p>
<p><a href="/guide/shisetsu-kazoku-kinkyo-houkoku-kakunin/">近況報告の方法</a>、<a href="/guide/shisetsu-menkai-kiroku-kazoku-kakunin/">面会の記録</a>もご覧ください。</p>
''')

art('shisetsu-koromogae-kakunin','施設での衣替えの進め方｜季節ごとの衣類の入れ替えを確認する',
 '老人ホームで季節ごとの衣替えをするときの、進め方と、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>衣替えは、<b>誰が行うか・保管場所・洗濯の扱い</b>を、事前に確認しておくとスムーズです。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>担当</td><td>家族か、施設か</td></tr><tr><td>保管</td><td>居室の収納の広さ</td></tr><tr><td>洗濯</td><td>洗い方と、記名</td></tr><tr><td>時期</td><td>気温に合わせた入れ替え</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>衣替えの担当を、施設に確認する</li><li>衣類の量を、収納に合わせて調整する（<a href="/guide/shisetsu-sentaku-kakunin/">施設の洗濯の扱い</a>）</li><li>持ち帰る衣類の保管を考える</li></ol>
<p class="note">収納の広さは、居室で異なります。持ち込む量を、事前に確認しましょう。</p>
<p><a href="/guide/nyukyo-mae-mochimono/">入居前の持ち物</a>、<a href="/guide/shisetsu-kyoshitsu-setsubi-kakunin/">居室の設備の確認</a>もご覧ください。</p>
''')

art('shisetsu-nyuin-shitsu-kakuho-kakunin','入院したときの居室｜退去との関係と費用の確認点',
 '入居中に入院することになったとき、居室や費用がどう扱われるか、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>入院したときの扱いは、<b>居室を確保できる期間と、費用の扱い</b>を、契約の内容で確認するのが基本です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>期間</td><td>居室を確保できる日数</td></tr><tr><td>費用</td><td>入院中の月額の扱い</td></tr><tr><td>連絡</td><td>入院の連絡先と手続き</td></tr><tr><td>退去</td><td>長期になった場合の扱い</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>契約書で、入院時の扱いを確認する（<a href="/guide/shisetsu-keiyaku-kaiyaku-shoumei-kakunin/">契約と解約の確認</a>）</li><li>施設に、具体的な運用を聞く</li><li>家族の連絡方法を決める（<a href="/guide/shisetsu-kinkyu-renraku/">緊急連絡の確認</a>）</li></ol>
<p class="note">入院時の扱いは、施設や契約で異なります。入居前に、確認しておくと安心です。</p>
<p><a href="/guide/nyukyo-go-iryouhi-kangaekata/">入居後の医療費の考え方</a>、<a href="/guide/shisetsu-ishi-henkou-kakunin/">入居後のかかりつけ医</a>もご覧ください。</p>
''')

art('shisetsu-oyatsu-mochikomi-kakunin','施設にお菓子や飲み物を持ち込む｜確認したい決まりと注意点',
 '老人ホームに、お菓子や飲み物を持ち込むときの、確認したい決まりと注意点を整理しました。',
 '''<div class="summary"><b>結論：</b>食べ物の持ち込みは、<b>食事の制限・保管・賞味期限</b>の3点を、事前に施設へ確認すると安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>制限</td><td>食事の形態や、アレルギー</td></tr><tr><td>保管</td><td>居室で保管できるか</td></tr><tr><td>期限</td><td>賞味期限の管理</td></tr><tr><td>量</td><td>食べきれる量</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>持ち込みたい物を、施設に伝える（<a href="/guide/shisetsu-shokuji-kakunin/">食事の確認</a>）</li><li>食事の形態に合うか確認する（<a href="/guide/shisetsu-shokuji-keitai-kangaekata/">食事の形態の考え方</a>）</li><li>保管と、管理の方法を決める</li></ol>
<p class="note">持ち込みの可否は、施設とご本人の状態で変わります。事前に相談しましょう。</p>
<p><a href="/guide/shisetsu-shokuji-arerugi-taiou-kakunin/">食事のアレルギー対応</a>、<a href="/guide/shisetsu-menkai-fukusou-mochimono-kakunin/">面会の服装と持ち物</a>もご覧ください。</p>
''')

art('shisetsu-kagu-mochikomi-kakunin','施設の居室に家具を持ち込む｜大きさと安全面の確認点',
 '老人ホームの居室に、自宅の家具を持ち込むときの、大きさと安全面の確認点を整理しました。',
 '''<div class="summary"><b>結論：</b>家具の持ち込みは、<b>居室の広さ・動線・転倒への安全</b>を確認してから、決めるのがおすすめです。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>広さ</td><td>居室に収まる大きさ</td></tr><tr><td>動線</td><td>車いすや歩行の妨げにならないか</td></tr><tr><td>安全</td><td>倒れにくい固定</td></tr><tr><td>設備</td><td>備え付けの家具との重なり</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>居室の広さと備え付けの設備を、確認する（<a href="/guide/shisetsu-kyoshitsu-setsubi-kakunin/">居室の設備の確認</a>）</li><li>持ち込める家具を、施設に確認する</li><li>安全な配置を、相談する</li></ol>
<p class="note">持ち込める家具は、施設ごとに決まりが異なります。入居前に確認しておきましょう。</p>
<p><a href="/guide/nyukyo-mae-mochimono/">入居前の持ち物</a>、<a href="/guide/shisetsu-nyukyo-mae-ie-katazuke-kakunin/">入居前の実家の片付け</a>もご覧ください。</p>
''')

art('shisetsu-shintai-kousoku-houshin-kakunin','施設の身体拘束の方針を確認する｜見学や契約のときに聞くこと',
 '老人ホームの身体拘束に関する方針について、見学や契約のときに確認したいことを整理しました。',
 '''<div class="summary"><b>結論：</b>方針の確認は、<b>基本の考え方・やむを得ない場合の手順・家族への説明</b>の3点を聞くと、施設の姿勢が見えやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>考え方</td><td>拘束をしない方針かどうか</td></tr><tr><td>手順</td><td>やむを得ない場合の決まり</td></tr><tr><td>説明</td><td>家族への説明と同意</td></tr><tr><td>記録</td><td>対応の記録の扱い</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>施設の方針を、見学のときに聞く（<a href="/guide/visit-checklist/">見学のチェックリスト</a>）</li><li>契約書の記載も確認する（<a href="/guide/shisetsu-keiyaku-kaiyaku-shoumei-kakunin/">契約と解約の確認</a>）</li><li>不安な点は、相談先に確認する（<a href="/guide/shisetsu-kujou-soudan-saki/">苦情・相談の窓口</a>）</li></ol>
<p class="note">方針の内容は、施設によって異なります。納得できるまで、質問しましょう。</p>
<p><a href="/guide/ninchisho-shisetsu-minukikata/">認知症の施設の見方</a>、<a href="/guide/shisetsu-ninchisho-kengaku-point/">認知症の方の施設見学</a>もご覧ください。</p>
''')

art('shisetsu-nyukyo-go-kazoku-zaiakukan','入居後の家族の気持ち｜罪悪感との向き合い方と、できること',
 '親御さんが施設に入居した後に、家族が感じやすい気持ちとの向き合い方を整理しました。',
 '''<div class="summary"><b>結論：</b>入居後の罪悪感は、<b>面会・連絡・施設との協力</b>で、できることを続けると、少しずつ和らぐことがあります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>気持ち</td><td>自然な感情として受け止める</td></tr><tr><td>面会</td><td>無理のない頻度で</td></tr><tr><td>連絡</td><td>施設と情報を共有する</td></tr><tr><td>相談</td><td>家族や専門窓口に話す</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>気持ちを、否定せず受け止める</li><li>面会や連絡の形を決める（<a href="/guide/shisetsu-kazoku-houmon-hindo-kangaekata/">家族の訪問頻度</a>）</li><li>必要なら、相談窓口を使う（<a href="/guide/shisetsu-kujou-soudan-saki/">苦情・相談の窓口</a>）</li></ol>
<p class="note">ご家族の心の負担が大きいときは、無理をせず、身近な人や専門の窓口にも相談してください。</p>
<p><a href="/guide/shisetsu-kodoku-kouryuu-kakunin/">施設での交流と孤立を防ぐ</a>、<a href="/guide/shisetsu-kazoku-kinkyo-houkoku-kakunin/">近況報告の方法</a>もご覧ください。</p>
''')

art('shisetsu-kouku-care-kuchi-kakunin','施設での口腔ケアの確認｜歯みがきや入れ歯の扱いを聞く',
 '老人ホームでの口腔ケア（歯みがきや入れ歯の手入れ）について、入居前に確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>口腔ケアは、<b>誰が行うか・頻度・入れ歯の管理</b>を確認すると、食事や体調の面でも安心しやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>担当</td><td>本人か、スタッフの介助か</td></tr><tr><td>頻度</td><td>毎食後など</td></tr><tr><td>入れ歯</td><td>洗浄と、保管の方法</td></tr><tr><td>歯科</td><td>訪問歯科の有無</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>ご本人の普段の口腔ケアを、整理する</li><li>施設の対応を確認する（<a href="/guide/shisetsu-houmon-shika-kakunin/">訪問歯科の確認</a>）</li><li>必要な道具を、準備する（<a href="/guide/nyukyo-mae-mochimono/">入居前の持ち物</a>）</li></ol>
<p class="note">口の中の状態は、食事の様子にも関わります。気になる点は、早めに施設へ伝えましょう。</p>
<p><a href="/guide/shisetsu-shokuji-keitai-kangaekata/">食事の形態の考え方</a>、<a href="/guide/shisetsu-ishi-henkou-kakunin/">入居後のかかりつけ医</a>もご覧ください。</p>
''')

art('shisetsu-menkai-yoyaku-kakunin','施設の面会は予約が必要？｜確認したいことと伝え方',
 '老人ホームでの面会の予約について、確認したいことと、伝え方を整理しました。',
 '''<div class="summary"><b>結論：</b>面会の予約は、<b>必要かどうか・受付の方法・変更のルール</b>を事前に施設へ確認すると、スムーズに進められます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>必要性</td><td>予約が必要か、当日でもよいか</td></tr><tr><td>方法</td><td>電話・メールなど</td></tr><tr><td>時間</td><td>面会できる時間帯</td></tr><tr><td>変更</td><td>キャンセルや変更の連絡</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>施設に、予約のルールを確認する（<a href="/guide/shisetsu-menkai-rule/">面会のルール</a>）</li><li>面会の時間帯を確認する（<a href="/guide/shisetsu-menkai-jikan-kakunin/">面会時間の確認</a>）</li><li>家族で、訪問の予定を共有する</li></ol>
<p class="note">予約のルールは、施設や時期によって変わることがあります。訪問のたびに確認しておくと安心です。</p>
<p><a href="/guide/shisetsu-online-menkai-kangaekata/">オンライン面会の考え方</a>、<a href="/guide/shisetsu-kazoku-houmon-hindo-kangaekata/">家族の訪問頻度</a>もご覧ください。</p>
''')

art('shisetsu-iryou-taisei-kakunin','施設の医療体制の確認｜協力医療機関と夜間の対応を聞く',
 '老人ホームの医療体制について、協力医療機関や夜間の対応など、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>医療体制は、<b>協力医療機関・看護職員の体制・夜間の対応</b>の3点を、見学や契約の前に確認するのがおすすめです。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>協力医療機関</td><td>どの病院と連携しているか</td></tr><tr><td>看護職員</td><td>日中・夜間の体制</td></tr><tr><td>夜間</td><td>急な体調変化のときの流れ</td></tr><tr><td>費用</td><td>医療に関わる費用の扱い</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>見学のときに、医療体制を質問する（<a href="/guide/visit-checklist/">見学のチェックリスト</a>）</li><li>費用の扱いを確認する（<a href="/guide/nyukyo-go-iryouhi-kangaekata/">入居後の医療費の考え方</a>）</li><li>ご本人の持病と照らして考える</li></ol>
<p class="note">医療体制の内容は、施設の種類や運営によって異なります。具体的な体制は、施設へ確認してください。</p>
<p><a href="/guide/shisetsu-yakan-taisei-kakunin/">夜間の体制の確認</a>、<a href="/guide/nyukyo-go-kusuri-kanri-shisetsu/">入居後の薬の管理</a>もご覧ください。</p>
''')

art('shisetsu-keiyakusho-yomikata-kakunin','施設の契約書の読み方｜確認したい項目と質問のしかた',
 '老人ホームの契約書を読むときに、確認したい項目と、質問のしかたを整理しました。',
 '''<div class="summary"><b>結論：</b>契約書は、<b>費用・解約の条件・退去の条件</b>の3つを中心に読み、分からない点は書面で確認すると安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>費用</td><td>月額と、別にかかる費用</td></tr><tr><td>解約</td><td>解約の手続きと返還の扱い</td></tr><tr><td>退去</td><td>退去を求められる条件</td></tr><tr><td>変更</td><td>料金や規則の変更の通知</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>契約書と重要事項説明書を、事前にもらう</li><li>気になる項目に印をつける（<a href="/guide/shisetsu-keiyaku-kaiyaku-shoumei-kakunin/">契約と解約の確認</a>）</li><li>分からない点を、質問してまとめる</li></ol>
<p class="note">契約の判断は、内容に納得してから行いましょう。迷うときは、家族や専門の相談窓口にも相談できます。</p>
<p><a href="/guide/shisetsu-kujou-soudan-saki/">苦情・相談の窓口</a>、<a href="/guide/nyukyo-mimoto-hoshounin/">身元保証人の考え方</a>もご覧ください。</p>
''')

art('shisetsu-kyuuhen-taiou-kakunin','入居中の急な体調変化への対応｜施設の流れと家族への連絡を確認する',
 '老人ホームで入居者の体調が急に変わったときの、施設の対応の流れと、家族への連絡について確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>急な体調変化への対応は、<b>連絡の順番・受診の判断・家族への連絡の基準</b>を入居前に確認しておくと安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>連絡</td><td>誰に、どの順番で連絡するか</td></tr><tr><td>受診</td><td>救急搬送や受診の判断</td></tr><tr><td>家族</td><td>連絡する基準と、時間帯</td></tr><tr><td>同意</td><td>延命などの意向の確認</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>施設に、対応の流れを聞く</li><li>家族の連絡先を、複数登録する（<a href="/guide/shisetsu-kinkyu-renraku/">緊急時の連絡</a>）</li><li>ご本人の意向を、家族で話し合っておく</li></ol>
<p class="note">対応の流れは、施設ごとに異なります。契約前に、具体的に確認しておきましょう。</p>
<p><a href="/guide/shisetsu-iryou-taisei-kakunin/">施設の医療体制の確認</a>、<a href="/guide/shisetsu-yakan-call-taiou-kakunin/">夜間のコールの対応</a>もご覧ください。</p>
''')

art('shisetsu-taiken-nyukyo-kakunin','体験入居の確認｜期間・費用・見ておきたい点',
 '老人ホームの体験入居について、期間や費用、体験中に見ておきたい点を整理しました。',
 '''<div class="summary"><b>結論：</b>体験入居は、<b>期間・費用・体験中に見る点</b>を事前に確認しておくと、入居後の暮らしを具体的に想像しやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>期間</td><td>何泊できるか</td></tr><tr><td>費用</td><td>体験の料金と、含まれる内容</td></tr><tr><td>見る点</td><td>食事・職員の対応・夜の様子</td></tr><tr><td>本人</td><td>ご本人の感想</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>体験の可否と条件を、施設に確認する（<a href="/guide/visit-checklist/">見学のチェックリスト</a>）</li><li>食事や生活リズムを確認する（<a href="/guide/shisetsu-seikatsu-rizumu-kakunin/">生活リズムの確認</a>）</li><li>ご本人の感想を聞いて、比べる</li></ol>
<p class="note">体験入居ができるかどうかや、費用は、施設によって異なります。事前に確認してください。</p>
<p><a href="/guide/shisetsu-shokuji-kakunin/">食事の確認</a>、<a href="/guide/shisetsu-nyukyomachi-sugoshikata/">入居待ちの過ごし方</a>もご覧ください。</p>
''')

art('shisetsu-shitsunai-ondo-kakunin','施設の室温・空調の確認｜季節ごとの過ごしやすさを見学で見る',
 '老人ホームの室温や空調について、季節ごとの過ごしやすさを見学で確認する点を整理しました。',
 '''<div class="summary"><b>結論：</b>室温の確認は、<b>居室と共用部の温度・空調の調整方法・季節ごとの対応</b>を見学で聞くと、暮らしの様子が見えやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>居室</td><td>温度の調整のしやすさ</td></tr><tr><td>共用部</td><td>廊下や食堂の温度差</td></tr><tr><td>調整</td><td>ご本人が操作できるか</td></tr><tr><td>季節</td><td>冬の寒さ・夏の暑さへの対応</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>見学のときに、室温と空調を確認する（<a href="/guide/visit-checklist/">見学のチェックリスト</a>）</li><li>居室の設備も確認する（<a href="/guide/shisetsu-kyoshitsu-setsubi-kakunin/">居室の設備の確認</a>）</li><li>ご本人の好みを、施設へ伝える</li></ol>
<p class="note">快適な温度は、人によって異なります。ご本人の感じ方も、施設に伝えておきましょう。</p>
<p><a href="/guide/shisetsu-seikatsu-rizumu-kakunin/">生活リズムの確認</a>、<a href="/guide/shisetsu-menkai-shitsu-kankyou-kakunin/">面会室の環境</a>もご覧ください。</p>
''')

art('shisetsu-kaigo-ninteikubun-henkou-kakunin','入居後に要介護度が変わったら｜費用と住み続けられるかの確認',
 '入居後に要介護度が変わったときの、費用や、住み続けられるかについて確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>要介護度が変わったときは、<b>費用の変わり方・住み続けられる条件・住み替えの可能性</b>を、契約前に確認しておくと安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>費用</td><td>介護サービスの費用の変化</td></tr><tr><td>条件</td><td>住み続けられる要介護度</td></tr><tr><td>住み替え</td><td>必要になる場合の流れ</td></tr><tr><td>連絡</td><td>変更の手続きと連絡</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>契約書で、条件を確認する（<a href="/guide/shisetsu-keiyaku-kaiyaku-shoumei-kakunin/">契約と解約の確認</a>）</li><li>費用の変わり方を聞く（<a href="/guide/shisetsu-hiyou-kazoku-futan/">施設の費用と家族の負担</a>）</li><li>住み替えの考え方も知っておく（<a href="/guide/youkaigo-nintei-flow/">要介護認定の流れ</a>）</li></ol>
<p class="note">制度や費用の扱いは、施設や契約の内容で異なります。具体的な条件は、施設に確認してください。</p>
<p><a href="/guide/kaigo-hoken-futan-wariai/">介護保険の負担割合</a>、<a href="/guide/shisetsu-iryou-taisei-kakunin/">施設の医療体制の確認</a>もご覧ください。</p>
''')

art('shisetsu-hokengai-service-hiyou-kakunin','施設の保険外サービスの費用の確認｜何が別料金かを聞く',
 '老人ホームで、介護保険の対象外になるサービスの費用について、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>保険外のサービスは、<b>内容・料金・頼み方</b>を一覧にしてもらうと、月々の費用を見通しやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>内容</td><td>日用品・理美容・外出の付き添いなど</td></tr><tr><td>料金</td><td>1回ごと・月額など</td></tr><tr><td>頼み方</td><td>申し込みの手順</td></tr><tr><td>明細</td><td>請求書での確認</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>料金表をもらう</li><li>毎月かかりそうな物を、書き出す（<a href="/guide/shisetsu-nichiyouhin-hiyou-kakunin/">日用品の費用の確認</a>）</li><li>利用日にかかる費用も確認する（<a href="/guide/shisetsu-riyoubi-riyou-hiyou-kakunin/">利用日の費用の確認</a>）</li></ol>
<p class="note">保険外のサービスの内容や料金は、施設によって異なります。見学の時に確認してください。</p>
<p><a href="/guide/shisetsu-hiyou-kazoku-futan/">施設の費用と家族の負担</a>、<a href="/guide/nyukyo-ichijikin-shokyaku/">入居一時金の償却</a>もご覧ください。</p>
''')

art('shisetsu-tsuuin-tsukisoi-kakunin','施設に入居後の通院の付き添い｜誰が担うかと費用を確認する',
 '老人ホームに入居した後の通院の付き添いについて、誰が担うかと、費用の確認点を整理しました。',
 '''<div class="summary"><b>結論：</b>通院の付き添いは、<b>家族が行う範囲・施設が行う範囲・費用</b>を、入居前に確認しておくと、後から困りにくくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>担当</td><td>家族か、施設か</td></tr><tr><td>範囲</td><td>送迎・診察への同席など</td></tr><tr><td>費用</td><td>付き添いの料金</td></tr><tr><td>連絡</td><td>結果の共有の方法</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>施設の方針を、聞く（<a href="/guide/shisetsu-iryou-taisei-kakunin/">施設の医療体制の確認</a>）</li><li>家族の対応できる日を整理する（<a href="/guide/shisetsu-kazoku-renraku-tantou-kimekata/">家族の連絡担当の決め方</a>）</li><li>費用の扱いを確認する（<a href="/guide/nyukyo-go-iryouhi-kangaekata/">入居後の医療費の考え方</a>）</li></ol>
<p class="note">付き添いの範囲は、施設やご本人の状態で変わります。事前に確認しておきましょう。</p>
<p><a href="/guide/shisetsu-ishi-henkou-kakunin/">入居後のかかりつけ医</a>、<a href="/guide/shisetsu-kinkyu-renraku/">緊急時の連絡</a>もご覧ください。</p>
''')

art('shisetsu-fuufu-betsubetsu-kyoshitsu-kakunin','夫婦で入居するときの居室の確認｜同室と別室の考え方',
 '夫婦で老人ホームに入居するときの、同じ居室と別々の居室の考え方を整理しました。',
 '''<div class="summary"><b>結論：</b>夫婦入居は、<b>同室か別室か・費用・どちらかの状態が変わったとき</b>を、先に確認しておくと安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>同室</td><td>広さと、設備</td></tr><tr><td>別室</td><td>近い部屋を選べるか</td></tr><tr><td>費用</td><td>2人分の費用の考え方</td></tr><tr><td>変化</td><td>どちらかが入院・転居する場合</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>夫婦それぞれの希望を、聞く</li><li>施設に、夫婦入居の条件を確認する（<a href="/guide/fufu-nyukyo-shisetsu/">夫婦で入居できる施設</a>）</li><li>費用の見通しを立てる（<a href="/guide/fufu-hiyou-kangaekata/">夫婦の費用の考え方</a>）</li></ol>
<p class="note">夫婦での入居の条件は、施設によって異なります。見学の時に相談してください。</p>
<p><a href="/guide/kyoshitsu-kojitsu-tashoshitsu/">個室・多床室の違い</a>、<a href="/guide/visit-checklist/">見学のチェックリスト</a>もご覧ください。</p>
''')

art('shisetsu-iryouhi-koujo-kakunin','施設の費用と医療費控除の確認｜対象になるかの相談先',
 '老人ホームの費用が医療費控除の対象になるかについて、確認の進め方と相談先を整理しました。',
 '''<div class="summary"><b>結論：</b>費用の一部が対象になる場合がありますが、<b>施設の種類や契約内容</b>によって異なります。領収書の内訳を確認し、税務署や専門家へ相談しましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>内訳</td><td>介護・医療・食費・居住費</td></tr><tr><td>書類</td><td>領収書や、費用の明細</td></tr><tr><td>契約</td><td>施設の種類と、契約内容</td></tr><tr><td>相談</td><td>税務署や、税理士</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>施設に、費用の内訳が分かる書類をお願いする</li><li>領収書を、年ごとに保管する</li><li>対象になるかは、税務署などで確認する（<a href="/guide/cost/">老人ホームの費用</a>）</li></ol>
<p class="note">対象かどうかは、状況によって異なります。自己判断せず、公的な窓口で確認してください。</p>
<p><a href="/guide/nyukyo-go-iryouhi-kangaekata/">入居後の医療費</a>、<a href="/guide/shisetsu-hiyou-kazoku-futan/">家族の費用負担</a>もご覧ください。</p>
''')

art('shisetsu-hiyou-shiharai-houhou-kakunin','施設の費用の支払い方法の確認｜引き落とし・振込・立て替えの考え方',
 '老人ホームの費用の支払い方法について、引き落としや振込の確認点を整理しました。',
 '''<div class="summary"><b>結論：</b>支払い方法は、<b>引き落とし・振込・現金のどれか</b>と、<b>誰の口座か</b>を、契約前に確認しておくと、手続きが進めやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>方法</td><td>引き落とし・振込・現金</td></tr><tr><td>口座</td><td>ご本人かご家族の口座か</td></tr><tr><td>時期</td><td>請求と支払いの日</td></tr><tr><td>変更</td><td>口座を変えるときの手続き</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>施設に、支払い方法の選択肢を確認する</li><li>口座の管理を誰が行うか、家族で決める</li><li>契約書の記載も読む（<a href="/guide/shisetsu-keiyakusho-yomikata-kakunin/">契約書の読み方</a>）</li></ol>
<p class="note">口座の管理は、家族で話し合い、記録を残しておくと安心です。</p>
<p><a href="/guide/yuryo-contract-check/">有料老人ホームの契約確認</a>もご覧ください。</p>
''')

art('shisetsu-kyoshitsu-mizumawari-kakunin','居室の洗面・トイレの確認｜見学で見たい水まわりの設備',
 '老人ホームの居室の洗面やトイレについて、見学で確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>水まわりは、<b>居室内にあるか・使いやすさ・掃除や介助のしやすさ</b>を見ると、暮らしの様子が見えやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>位置</td><td>居室内か、共用か</td></tr><tr><td>広さ</td><td>動きやすい広さか</td></tr><tr><td>手すり</td><td>必要な場所にあるか</td></tr><tr><td>清掃</td><td>掃除の頻度と方法</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>見学のときに、水まわりを実際に見る（<a href="/guide/visit-checklist/">見学のチェックリスト</a>）</li><li>ご本人が使う場面を、想像して確認する</li><li>居室の設備も見る（<a href="/guide/shisetsu-kyoshitsu-setsubi-kakunin/">居室の設備</a>）</li></ol>
<p class="note">設備は、施設や居室のタイプによって異なります。見学のときに、確認しましょう。</p>
<p><a href="/guide/kyoshitsu-kojitsu-tashoshitsu/">個室・多床室の違い</a>もご覧ください。</p>
''')

art('shisetsu-kengaku-memo-kakikata','施設見学のメモの書き方｜比べやすくするための記録のコツ',
 '老人ホームの見学で、後から比べやすくなるメモの書き方を整理しました。',
 '''<div class="summary"><b>結論：</b>メモは、<b>同じ項目を同じ順番で</b>書き残すと、複数の施設を比べやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>項目</td><td>費用・設備・人・雰囲気</td></tr><tr><td>写真</td><td>撮影の許可を、確認</td></tr><tr><td>質問</td><td>聞いたことと、答え</td></tr><tr><td>印象</td><td>ご本人の様子</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>見学の前に、確認項目をそろえる（<a href="/guide/visit-checklist/">見学のチェックリスト</a>）</li><li>当日、同じ順番で書き残す</li><li>見学後に、断るときの連絡も整える（<a href="/guide/shisetsu-kengaku-ato-kotowari/">見学後の断り方</a>）</li></ol>
<p class="note">写真を撮るときは、施設に許可を取りましょう。</p>
<p><a href="/guide/shisetsu-kinkyu-renraku/">緊急連絡の確認</a>もご覧ください。</p>
''')

art('shisetsu-jiko-houkoku-kakunin','施設で事故があったときの報告の確認｜連絡の流れと記録',
 '老人ホームで転倒などがあったときの、家族への報告の流れと記録について確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>報告は、<b>連絡の基準・連絡手段・記録の残し方</b>を、入居前に聞いておくと安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>基準</td><td>どんなときに連絡があるか</td></tr><tr><td>手段</td><td>電話・書面など</td></tr><tr><td>記録</td><td>経過の記録を見られるか</td></tr><tr><td>再発防止</td><td>対応の説明</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>連絡の基準を、施設に確認する</li><li>連絡先を最新にしておく（<a href="/guide/shisetsu-kinkyu-renraku/">緊急連絡の確認</a>）</li><li>医療の体制も確認する（<a href="/guide/shisetsu-iryou-taisei-kakunin/">医療体制</a>）</li></ol>
<p class="note">報告の方法は、施設によって異なります。契約書や重要事項説明書も確認しましょう。</p>
<p><a href="/guide/nyukyo-go-tentou-yobou-shisetsu-kakunin/">転倒予防の確認</a>もご覧ください。</p>
''')

art('shisetsu-tooku-kazoku-kakawarikata','遠方に住む家族の関わり方｜入居後の連絡・見守りの工夫',
 '遠方に住む家族が、入居後の親とどう関わるかについて、連絡や見守りの工夫を整理しました。',
 '''<div class="summary"><b>結論：</b>遠方でも、<b>連絡の頻度・施設の窓口・訪問の予定</b>を決めておくと、関わりを続けやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>連絡</td><td>電話・手紙・ビデオ通話</td></tr><tr><td>窓口</td><td>施設の担当者</td></tr><tr><td>訪問</td><td>会いに行く予定</td></tr><tr><td>分担</td><td>近くの家族との役割</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>施設の連絡窓口を、確認する（<a href="/guide/shisetsu-kazoku-renraku-tantou-kimekata/">家族の連絡担当</a>）</li><li>オンライン面会の可否を確認する（<a href="/guide/shisetsu-online-menkai-kangaekata/">オンライン面会</a>）</li><li>訪問の頻度を、無理なく決める（<a href="/guide/shisetsu-kazoku-houmon-hindo-kangaekata/">訪問の頻度</a>）</li></ol>
<p class="note">関わり方は、家族の状況とご本人の希望によって異なります。無理のない形を、話し合いましょう。</p>
<p><a href="/guide/shisetsu-kazoku-kinkyo-houkoku-kakunin/">家族への近況報告</a>もご覧ください。</p>
''')

art('shisetsu-kakaritsukei-tsuduke-kakunin','入居後もかかりつけ医を続けられるか｜通院と施設の医療体制の確認',
 '入居後も、これまでのかかりつけ医に通えるかについて、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>かかりつけ医を続けるかは、<b>通院の手段・付き添い・施設の協力医療機関</b>を、入居前に確認しておくと安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>通院</td><td>移動の手段と時間</td></tr><tr><td>付き添い</td><td>誰が付き添うか</td></tr><tr><td>協力医療機関</td><td>施設が連携する病院</td></tr><tr><td>情報共有</td><td>これまでの病歴の伝え方</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>現在のかかりつけ医に、入居の予定を伝える</li><li>施設の医療体制を確認する（<a href="/guide/shisetsu-iryou-taisei-kakunin/">医療体制</a>）</li><li>通院の付き添いも確認する（<a href="/guide/shisetsu-tsuuin-tsukisoi-kakunin/">通院の付き添い</a>）</li></ol>
<p class="note">対応は、施設によって異なります。契約前に、書面でも確認しましょう。</p>
<p><a href="/guide/iryo-taiou-shisetsu-erabikata/">医療対応で選ぶ施設</a>もご覧ください。</p>
''')

art('shisetsu-nenkin-hiyou-barance-kangaekata','年金と施設の費用のバランスの考え方｜無理のない支払いの見通し',
 '老人ホームの費用と、ご本人の収入のバランスを、無理のない見通しとして考えるときのポイントを整理しました。',
 '''<div class="summary"><b>結論：</b>費用は、<b>毎月の支払い・使えるお金・何年続けるか</b>を並べて、無理のない範囲かを見ておくと、後から困りにくくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>毎月</td><td>月額費用の合計</td></tr><tr><td>収入</td><td>年金などの収入</td></tr><tr><td>貯蓄</td><td>不足分の見通し</td></tr><tr><td>期間</td><td>何年を想定するか</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>月額費用の内訳を、確認する（<a href="/guide/cost/">老人ホームの費用</a>）</li><li>追加の費用も見る（<a href="/guide/shisetsu-hokengai-service-hiyou-kakunin/">保険外サービスの費用</a>）</li><li>家族で、負担を話し合う（<a href="/guide/shisetsu-hiyou-kazoku-futan/">家族の費用負担</a>）</li></ol>
<p class="note">制度や金額は、状況によって異なります。市区町村や専門家に相談しましょう。</p>
<p><a href="/guide/kaigo-hoken-futan-wariai/">介護保険の自己負担割合</a>もご覧ください。</p>
''')

art('shisetsu-oiwai-kinenbi-kakunin','施設での誕生日・お祝いの過ごし方の確認｜家族ができること',
 '施設での誕生日やお祝いの過ごし方について、確認したい点と、家族ができることを整理しました。',
 '''<div class="summary"><b>結論：</b>お祝いは、<b>施設の行事・家族が参加できるか・持ち込める物</b>を確認しておくと、準備しやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>行事</td><td>施設での祝い方</td></tr><tr><td>参加</td><td>家族が同席できるか</td></tr><tr><td>持ち込み</td><td>食べ物や、贈り物</td></tr><tr><td>連絡</td><td>事前に伝える担当</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>施設に、誕生日の扱いを聞く（<a href="/guide/shisetsu-gyouji-sanka-kakunin/">行事への参加</a>）</li><li>持ち込める物を確認する（<a href="/guide/shisetsu-oyatsu-mochikomi-kakunin/">おやつの持ち込み</a>）</li><li>面会の予約をする（<a href="/guide/shisetsu-menkai-yoyaku-kakunin/">面会の予約</a>）</li></ol>
<p class="note">ルールは、施設によって異なります。事前に確認しましょう。</p>
<p><a href="/guide/shisetsu-recreation-katsudou/">レクリエーション・活動</a>もご覧ください。</p>
''')

art('shisetsu-hizashi-mado-kakunin','居室の日当たり・窓からの眺めの確認｜見学で見たい点',
 '居室の日当たりや、窓からの眺めについて、見学で確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>日当たりと眺めは、<b>向き・窓の大きさ・時間帯</b>を見学で確認すると、毎日の過ごしやすさを想像しやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>向き</td><td>日が入る時間帯</td></tr><tr><td>窓</td><td>大きさと、開けやすさ</td></tr><tr><td>眺め</td><td>外の景色や、隣の建物</td></tr><tr><td>まぶしさ</td><td>カーテンなどの調整</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>見学の時間帯を、変えて確認できるか聞く（<a href="/guide/visit-checklist/">見学のチェックリスト</a>）</li><li>居室の設備も見る（<a href="/guide/shisetsu-kyoshitsu-setsubi-kakunin/">居室の設備</a>）</li><li>室温も確認する（<a href="/guide/shisetsu-shitsunai-ondo-kakunin/">室温・空調</a>）</li></ol>
<p class="note">居室によって、日当たりや眺めは異なります。希望の居室が空いているかも確認しましょう。</p>
<p><a href="/guide/kyoshitsu-kojitsu-tashoshitsu/">個室・多床室の違い</a>もご覧ください。</p>
''')

art('shisetsu-sanpo-sotoasobi-kakunin','施設での散歩・屋外で過ごす時間の確認｜見学で聞きたいこと',
 '施設での散歩や屋外で過ごす時間について、見学で確認したいことを整理しました。',
 '''<div class="summary"><b>結論：</b>散歩や屋外の時間は、<b>頻度・付き添い・天候のときの代わり</b>を聞いておくと、毎日の過ごし方を想像しやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>頻度</td><td>週に何回ほどか</td></tr><tr><td>付き添い</td><td>職員やボランティアの体制</td></tr><tr><td>場所</td><td>庭・敷地内・周辺の道</td></tr><tr><td>天候</td><td>雨や暑さのときの代わり</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>見学で、屋外の環境を見る（<a href="/guide/visit-checklist/">見学のチェックリスト</a>）</li><li>活動の様子も聞く（<a href="/guide/shisetsu-recreation-katsudou/">レクリエーション・活動</a>）</li><li>外出のルールも確認する（<a href="/guide/shisetsu-gaishutsu-gaihaku-rule/">外出・外泊のルール</a>）</li></ol>
<p class="note">体の状態によって、散歩の可否は異なります。ご本人の状態を伝えて相談しましょう。</p>
<p><a href="/guide/shisetsu-yakan-taisei-kakunin/">夜間の体制</a>もご覧ください。</p>
''')

art('shisetsu-heya-kazari-sakuhin-kakunin','居室に写真や飾りをおけるか｜持ち込みの確認ポイント',
 '居室に写真や飾りをおけるかについて、見学のときに確認したいことを整理しました。',
 '''<div class="summary"><b>結論：</b>居室の飾りは、<b>壁に貼れるか・置ける大きさ・安全面</b>を確認すると、住み慣れた雰囲気をつくりやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>壁</td><td>画びょうやテープの可否</td></tr><tr><td>置き場所</td><td>棚や窓辺の使い方</td></tr><tr><td>大きさ</td><td>額や飾りの大きさ</td></tr><tr><td>安全</td><td>倒れたり、落ちたりしないか</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>居室の広さと設備を見る（<a href="/guide/shisetsu-kyoshitsu-setsubi-kakunin/">居室の設備</a>）</li><li>持ち込める物を聞く（<a href="/guide/shisetsu-kagu-mochikomi-kakunin/">家具の持ち込み</a>）</li><li>趣味の物も確認する（<a href="/guide/shisetsu-shumi-mochikomi-kakunin/">趣味の物の持ち込み</a>）</li></ol>
<p class="note">施設ごとにルールが異なります。入居前に、書面で確認しましょう。</p>
<p><a href="/guide/nyukyo-mae-mochimono/">入居前の持ち物</a>もご覧ください。</p>
''')

art('shisetsu-kansenshou-taisaku-kakunin','施設の感染症対策の確認｜季節ごとの体制と面会への影響',
 '施設の感染症対策について、見学で確認したいことと、面会への影響を整理しました。',
 '''<div class="summary"><b>結論：</b>感染症対策は、<b>日ごろの対策・発生時の対応・面会の扱い</b>を聞いておくと、安心して選びやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>日ごろ</td><td>手洗いや換気、消毒の取り組み</td></tr><tr><td>発生時</td><td>連絡の方法と、居室の扱い</td></tr><tr><td>面会</td><td>制限がかかる場合の決まり</td></tr><tr><td>予防接種</td><td>ご本人の希望の確認</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>見学で、清潔さや換気の様子を見る</li><li>面会の決まりを確認する（<a href="/guide/shisetsu-menkai-rule/">面会のルール</a>）</li><li>医療体制も聞く（<a href="/guide/shisetsu-iryou-taisei-kakunin/">医療体制</a>）</li></ol>
<p class="note">対応は施設や時期によって変わります。最新の内容を、直接確認してください。</p>
<p><a href="/guide/shisetsu-kinkyu-renraku/">緊急時の連絡</a>もご覧ください。</p>
''')

art('shisetsu-toire-kaijo-setsubi-kakunin','施設のトイレ・排せつの介助の確認｜居室の設備と体制',
 '施設のトイレや排せつの介助について、見学で確認したいことを整理しました。',
 '''<div class="summary"><b>結論：</b>トイレや排せつは、<b>居室内の設備・介助の方法・夜間の対応</b>を確認すると、ご本人の尊厳を守りやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>設備</td><td>居室内か、共用か</td></tr><tr><td>介助</td><td>必要なときの手伝い方</td></tr><tr><td>夜間</td><td>巡回や呼び出しの体制</td></tr><tr><td>プライバシー</td><td>配慮の仕方</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>見学でトイレの広さや手すりを見る（<a href="/guide/shisetsu-kengaku-barrier-free-kakunin/">バリアフリー</a>）</li><li>介助の体制を聞く（<a href="/guide/shisetsu-nyuyoku-haisetsu-kaijo/">入浴・排せつの介助</a>）</li><li>夜間の体制も確認する（<a href="/guide/shisetsu-yakan-call-taiou-kakunin/">夜間のコール対応</a>）</li></ol>
<p class="note">必要な介助は、ご本人の状態で異なります。事前に状態を伝えて相談しましょう。</p>
<p><a href="/guide/shisetsu-kyoshitsu-mizumawari-kakunin/">居室の水まわり</a>もご覧ください。</p>
''')

art('shisetsu-kaigo-ninteichousa-tachiai-kakunin','更新の認定調査に立ち会うとき｜施設で聞いておきたいこと',
 '入居中の更新の認定調査に、家族が立ち会うときの、施設で聞いておきたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>認定調査は、<b>日程・立ち会いの可否・普段の様子の伝え方</b>を施設と確認しておくと、落ち着いて臨めます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>日程</td><td>調査の日と時間</td></tr><tr><td>立ち会い</td><td>家族が同席できるか</td></tr><tr><td>伝えること</td><td>普段の様子のメモ</td></tr><tr><td>連絡</td><td>結果の知らせ方</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>施設の担当者に、調査の予定を聞く</li><li>普段の様子をメモにまとめる（<a href="/guide/youkaigo-nintei-flow/">要介護認定の流れ</a>）</li><li>区分が変わったときの対応も見る（<a href="/guide/kaigo-kubun-henko-shisetsu/">区分変更と施設</a>）</li></ol>
<p class="note">調査の進め方は、自治体によって異なります。通知の内容を確認してください。</p>
<p><a href="/guide/shisetsu-kaigo-ninteikubun-henkou-kakunin/">認定区分の変更の確認</a>もご覧ください。</p>
''')


# ---------- 共通部品 ----------
def sd_org():
    return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"Organization","name":NAME,"url":DOM+"/","founder":{"@type":"Person","name":"田中 賢斗"},"areaServed":"東京都","address":{"@type":"PostalAddress","addressRegion":"東京都","addressLocality":"目黒区","addressCountry":"JP"}},ensure_ascii=False)+'</script>\n'

FAQ = [
 ('相談は本当に無料ですか？','はい。ご相談・施設探し・見学の日程調整まで無料です。ご入居が決まった場合に施設の運営事業者から紹介料を受け取ることがありますが、ご相談者さまの費用に上乗せされることはありません。'),
 ('まだ入居するか決めていなくても相談できますか？','はい。「いつかのために費用を知りたい」「在宅と施設のどちらがよいか迷っている」という段階のご相談も歓迎です。'),
 ('どの地域に対応していますか？','東京23区を中心に、ご家族が通える範囲の近隣の市（千葉県・神奈川県・埼玉県の一部など）もご相談に応じます。'),
 ('電話で相談できますか？','現在はフォームとメールで受け付けています。フォームは24時間受け付けており、内容を確認して'+REPLY+'にご返信します。'),
 ('本人が嫌がっています。どうすればいいですか？','いきなり入居を決めず、まず見学や体験入居から始める方法があります。ご家族だけでのご相談も歓迎です。'),
 ('個人情報はどう扱われますか？','ご相談内容は施設探しのためだけに使います。施設に情報をお伝えするのは、ご相談者さまの同意をいただいてからです。'),
]
def sd_faq():
    return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},ensure_ascii=False)+'</script>\n'

def area_grid():
    out = []
    for slug,name in WARDS:
        if slug in AREAS: out.append(f'<a class="area" href="/area/{slug}/">{name}<small>くわしく見る</small></a>')
        else: out.append(f'<a class="area" style="border-color:var(--line);color:var(--ink)" href="/contact.html?area={name}">{name}<small>相談を受付中</small></a>')
    return '<div class="grid areas">'+''.join(out)+'</div>'

GIMG={'shisetsu-tooku-kazoku-kakawarikata':'family','shisetsu-kakaritsukei-tsuduke-kakunin':'care','shisetsu-nenkin-hiyou-barance-kangaekata':'consult','shisetsu-oiwai-kinenbi-kakunin':'family','shisetsu-hizashi-mado-kakunin':'facility','shisetsu-iryouhi-koujo-kakunin':'consult','shisetsu-hiyou-shiharai-houhou-kakunin':'consult','shisetsu-kyoshitsu-mizumawari-kakunin':'facility','shisetsu-kengaku-memo-kakikata':'home','shisetsu-jiko-houkoku-kakunin':'care','shisetsu-shitsunai-ondo-kakunin':'facility','shisetsu-kaigo-ninteikubun-henkou-kakunin':'consult','shisetsu-hokengai-service-hiyou-kakunin':'care','shisetsu-tsuuin-tsukisoi-kakunin':'family','shisetsu-fuufu-betsubetsu-kyoshitsu-kakunin':'home','shisetsu-menkai-yoyaku-kakunin':'family','shisetsu-iryou-taisei-kakunin':'care','shisetsu-keiyakusho-yomikata-kakunin':'consult','shisetsu-kyuuhen-taiou-kakunin':'care','shisetsu-taiken-nyukyo-kakunin':'facility','shisetsu-oyatsu-mochikomi-kakunin':'care','shisetsu-kagu-mochikomi-kakunin':'home','shisetsu-shintai-kousoku-houshin-kakunin':'consult','shisetsu-nyukyo-go-kazoku-zaiakukan':'family','shisetsu-kouku-care-kuchi-kakunin':'facility','shisetsu-kodoku-kouryuu-kakunin':'care','shisetsu-sumaho-tablet-riyou-kakunin':'consult','shisetsu-youbou-tsutaekata':'consult','shisetsu-koromogae-kakunin':'home','shisetsu-nyuin-shitsu-kakuho-kakunin':'facility','shisetsu-shokuji-konomi-tsutaekata':'care','shisetsu-ishi-henkou-kakunin':'consult','shisetsu-ninchisho-kengaku-point':'facility','shisetsu-kojinjouhou-doui-kakunin':'consult','shisetsu-sentaku-kakunin':'home','shisetsu-mitori-kazoku-junbi-kakunin':'family','shisetsu-nyukyo-mae-ie-katazuke-kakunin':'home','shisetsu-kazoku-kinkyo-houkoku-kakunin':'consult','shisetsu-shumi-mochikomi-kakunin':'care','shisetsu-kengaku-barrier-free-kakunin':'facility','shisetsu-menkai-fukusou-mochimono-kakunin':'family','shisetsu-nyuyoku-kibou-tsutaekata':'care','shisetsu-pet-menkai-kakunin':'home','shisetsu-nyukyo-ochitsuku-made-kangaekata':'consult','shisetsu-hokensho-shorui-kanri-kakunin':'facility','nyukyo-go-ishi-ouchin-kakunin':'care','shisetsu-kyoshitsu-ondo-kakunin':'home','shisetsu-menkai-shitsu-kankyou-kakunin':'family','shisetsu-kazoku-tegami-denwa-kakunin':'consult','shisetsu-keiyaku-kaiyaku-shoumei-kakunin':'facility','shisetsu-gyouji-sanka-kakunin':'family','shisetsu-seikatsu-rizumu-kakunin':'home','shisetsu-shokuin-koutai-kakunin':'consult','shisetsu-care-plan-minaoshi-kakunin':'care','shisetsu-nyukyosha-doushi-kankei-kakunin':'facility','shisetsu-kyoshitsu-kagi-privacy-kakunin':'home','shisetsu-nenmatsu-nenshi-sugoshikata-kakunin':'family','nyukyo-go-taichou-fuchou-renraku-kakunin':'care','shisetsu-shokuin-soudan-kankei-dukuri':'consult','shisetsu-yuubin-takuhai-uketori-kakunin':'facility','shisetsu-sentaku-irui-kanri-kakunin':'home','shisetsu-riyoubi-riyou-hiyou-kakunin':'family','nyukyo-go-tentou-yobou-shisetsu-kakunin':'care','shisetsu-yakan-call-taiou-kakunin':'facility','shisetsu-okozukai-kinsen-kanri-kakunin':'consult','shisetsu-kojinjouhou-toriatsukai-kakunin':'consult','nyukyo-go-kusuri-kanri-shisetsu':'care','shisetsu-shokuji-arerugi-taiou-kakunin':'facility','kaigo-futan-gendogaku-shisetsu-kakunin':'home','shisetsu-menkai-kiroku-kazoku-kakunin':'family','shisetsu-nichiyouhin-hiyou-kakunin':'consult','shisetsu-kaden-mochikomi-kakunin':'home','shisetsu-kazoku-houmon-hindo-kangaekata':'family','shisetsu-houmon-shika-kakunin':'care','shisetsu-bousai-hinan-kunren-kakunin':'facility','shisetsu-kyoshitsu-setsubi-kakunin':'home','shisetsu-riyoubi-ribiyou-kakunin':'care','nyukyo-mae-kenkou-shindan-jiki':'consult','shisetsu-menkai-jikan-kakunin':'family','shisetsu-juusho-henkou-tetsuzuki':'facility','shisetsu-online-menkai-kangaekata':'family','kogaku-kaigo-service-hi-shisetsu':'consult','shisetsu-mitori-doui-kakunin':'care','nyukyo-jibyou-shinkoku-kangaekata':'facility','shisetsu-kazoku-renraku-tantou-kimekata':'home','menkai-kazoku-shisetsu':'family','shisetsu-kujou-soudan-saki':'consult','short-stay-kara-nyukyo':'home','jutakugata-hiyou-kangaekata':'facility','nyuin-go-shisetsu-modoreru':'care','ninchisho-group-home':'care','roken-vs-tokuyo':'facility','youkaigo-nintei-flow':'consult','yuryo-contract-check':'home','taikyo-jouken-yuryo':'family','mitori-taiou-shisetsu':'care','sako-ju-erabikata':'home','kaigotsuki-vs-jutakugata':'facility','short-stay-tsukaikata':'consult','zaitaku-kaigo-genkai':'family','fufu-nyukyo-shisetsu':'home','tokuyo-machi-kikan':'care','nyukyo-ichijikin-shokyaku':'consult','kaigo-hoken-futan-wariai':'facility','kaigo-hiyou-gen-seido':'family','kengaku-fukusou-mochimono':'home','ninchisho-shoki-soudan':'consult','seikatsuhogo-shisetsu-nyukyo':'family','iryo-taiou-shisetsu-erabikata':'care','nyukyo-mimoto-hoshounin':'facility','types':'facility','cost':'consult','tokuyo-flow':'care','discharge':'family','visit-checklist':'home','sako-ju-hiyou-kangaekata':'home','fufu-hiyou-kangaekata':'family','nyukyo-mae-mochimono':'consult','shisetsu-shokuji-kakunin':'facility','shisetsu-rehabili-taisei':'care','kyoshitsu-kojitsu-tashoshitsu':'home','nyukyo-shinsa-nagare':'consult','shisetsu-hiyou-kazoku-futan':'family','shisetsu-kinkyu-renraku':'care','kaigo-kyugyo-shigoto-ryoritsu':'facility','shisetsu-recreation-katsudou':'home','shisetsu-shokuin-taisei':'care','mitori-go-shisetsu-tetsuzuki':'care','seinen-kouken-shisetsu-nyukyo':'consult','shisetsu-sumikae-timing':'family','shisetsu-nyuyoku-haisetsu-kaijo':'care','shisetsu-menkai-rule':'family','oya-shisan-shisetsu-hiyou-souzoku':'consult','kaigo-kubun-henko-shisetsu':'facility','shisetsu-kengaku-ato-kotowari':'home','shisetsu-kango-haichi-kakunin':'care','kojishitsu-tashoshitsu-hiyou-sa':'home','nyukyo-mae-kenkou-shindansho':'consult','ninchisho-shisetsu-minukikata':'care','shisetsu-kazokukai-unei-sanka':'family','shisetsu-shokuji-keitai-kangaekata':'facility','shisetsu-mimamori-kiki-ict':'care','nyukyo-go-iryouhi-kangaekata':'consult','shisetsu-gaishutsu-gaihaku-rule':'family','shisetsu-nyukyo-oya-kimochi-seiri':'home','shisetsu-nyukyomachi-sugoshikata':'care','shisetsu-taikyo-genjou-kaifuku':'consult','shisetsu-pet-ka-kangaekata':'home','shisetsu-yakan-taisei-kakunin':'care','kaigo-hoken-koushin-shinsa-kakunin':'facility','seinen-kouken-hiyou-shisetsu-kangaekata':'consult','shisetsu-nyuyoku-kaisuu-kakunin':'care','shisetsu-shokuji-keitai-henkou-taiou':'care','nyukyo-hoshounin-inai-kangaekata':'family','shisetsu-sentaku-meiire-kaigo-kangaekata':'home','shisetsu-sanpo-sotoasobi-kakunin':'care','shisetsu-heya-kazari-sakuhin-kakunin':'home','shisetsu-kansenshou-taisaku-kakunin':'care','shisetsu-toire-kaijo-setsubi-kakunin':'facility','shisetsu-kaigo-ninteichousa-tachiai-kakunin':'consult'}
def guide_cards():
    return '<div class="grid">'+''.join(f'<a class="card ph" href="/guide/{s}/"><img src="/assets/img/{GIMG.get(s,"family")}.webp" alt="" loading="lazy"><div><h3>{t.split("｜")[0]}</h3><p>{d[:58]}…</p></div></a>' for s,t,d,b in ARTICLES)+'</div>'

# ---------- トップ ----------
top = head(f'{NAME}｜東京23区の老人ホーム・介護施設探しを無料でお手伝い','東京23区で老人ホーム・介護施設を探しているご家族のための無料相談窓口です。ご本人の状態・ご予算・希望の地域から、合う施設の候補選び・費用の比較・見学の日程調整までお手伝いします。','/',sd_org()+sd_faq())
_qf = quickform('老人ホーム入居相談室（rojinhome-soudan.com）',
  '<label>希望の地域（区・市・駅など）</label><input name="area" data-l="希望地域" required placeholder="例）江戸川区、小岩駅の近く">'
  '<label>ご本人の状態</label><select name="care" data-l="要介護度"><option value="">選ばない</option>'+''.join(f'<option>{x}</option>' for x in ['自立','要支援1・2','要介護1','要介護2','要介護3','要介護4','要介護5','申請中','分からない'])+'</select>'
  '<label>メールアドレス</label><input name="email" type="email" required placeholder="返信を受け取るアドレス">'
  '<label>困っていること <span style="font-weight:400;color:#777">（任意）</span></label><textarea name="body0" data-l="内容" rows="2" placeholder="例）母が来月退院予定で、自宅での介護が難しい"></textarea>',
  title='まずは30秒で、気軽に相談', btn='無料で入居相談する', note='送信すると、ご相談内容を施設探しのために取り扱うことに同意したものとします。施設に情報を伝える前には、あらためて確認のご連絡をします。')
top += rich_hero('/assets/img/consult.webp','東京23区・相談無料・24時間受付',
  '老人ホーム探し、<br><em>ご家族だけで抱えこまないでください。</em>',
  '地域とご本人の状態を送るだけ。ご予算・通いやすさに合う施設を探して、費用の比較から見学の日程調整までお手伝いします。',
  ['相談・施設探しは無料',f'{REPLY}にご返信','無理な勧誘なし','電話不要'], _qf)
top += trust([('free','相談も施設探しも無料','ご相談者さまの負担はありません'),('mail','電話しなくてOK','フォームとメールだけ'),('clock','24時間受付',f'{REPLY}にご返信'),('hand','無理にすすめません','情報収集だけでも大丈夫')])
top += f'''<section id="flow"><div class="wrap">{sec_head('HOW IT WORKS','連絡したあと、どうなる？','フォームを送ったあとのことは、こちらで進めます。あなたがやることは、最初の連絡だけです。')}
{timeline([('フォームを送る','地域とご本人の状態だけ。分からない項目は空欄で大丈夫です。','30秒〜3分'),('メールでご返信',f'確認したいことと、候補の考え方をご連絡します。',REPLY),('候補の提案・見学調整','条件に合う施設の費用・特徴・空き状況を比べてお伝えし、見学日程を調整します。','状況に合わせて')])}
<div class="two"><div class="me"><h3>ご家族がやること</h3><ul><li>フォームに地域とご本人の状態を書く</li><li>提案された候補を見比べる</li><li>見学して、納得できた施設を選ぶ</li></ul></div><div class="we"><h3>こちらがやること</h3><ul><li>条件に合う施設を探す</li><li>費用・空き状況の確認、見学の日程調整</li><li>契約までの疑問に、中立の立場で相談に乗る</li></ul></div></div>
<p class="note" style="text-align:center;margin-top:14px">契約は、ご本人・ご家族と施設の間で直接結びます。入居後のご相談も受け付けます。</p>
<p style="text-align:center;margin-top:20px"><a class="btn shine" href="/contact.html">無料で入居相談する</a></p></div></section>
<section class="white"><div class="wrap">{sec_head('WORRIES','こんなお悩みはありませんか？','施設探しは、多くのご家族にとって初めての経験です。')}
<div class="grid">
<div class="card"><div class="icon">🏥</div><h3>退院までに決めないといけない</h3><p>病院から退院の日を言われたが、自宅で介護するのは難しい。</p></div>
<div class="card"><div class="icon">💴</div><h3>費用がいくらかかるか分からない</h3><p>月額や入居金の幅が大きく、何を比べればいいか分からない。</p></div>
<div class="card"><div class="icon">🏠</div><h3>施設の種類が多すぎる</h3><p>特養・有料老人ホーム・サ高住…どれが合うのか分からない。</p></div>
<div class="card"><div class="icon">⏰</div><h3>仕事をしながら探す時間がない</h3><p>平日に何か所も問い合わせたり見学したりするのが難しい。</p></div>
</div></div></section>
<section id="compare"><div class="wrap">{sec_head('COMPARE','ほかの探し方と比べて','どれが良い悪いではなく、「まず何から始めるか」で選びやすいように並べました。')}
{compare(['老人ホーム入居相談室','老人ホーム検索・紹介サイト','自分で施設に問い合わせ'],[
 ('最初にすること','地域とご本人の状態を送るだけ','条件を入力して施設を検索','施設を調べて、1か所ずつ連絡'),
 ('費用の比較・空き状況の確認','お手伝いします','○','自分で確認'),
 ('見学日程の調整','お手伝いします','サイトによる','自分で調整'),
 ('電話番号の入力','不要（メールで返信）','サイトによる','施設ごとに電話'),
 ('おすすめの決め方','紹介料の有無で変えません','サイトによる','－'),
 ('相談の費用','無料','無料のサイトが多い','－'),
])}
<p class="note" style="margin-top:12px">比較は一般的な傾向をまとめたものです。サービスによって異なります。</p></div></section>
<section class="white" id="areas"><div class="wrap">{sec_head('AREA','東京23区の区から探す','区ごとの施設の傾向、費用の目安、公的な相談先をまとめています。ほかの区も、ご相談はすべて受け付けています。')}
{area_grid()}</div></section>
<section><div class="wrap">{sec_head('TYPES','老人ホーム・介護施設の種類','ご本人の要介護度・認知症の有無・ご予算で、合う施設の種類が変わります。')}
<img src="/assets/img/facility.webp" alt="穏やかに過ごす高齢の方々" loading="lazy" style="width:100%;aspect-ratio:21/8;object-fit:cover;border-radius:16px;margin-bottom:18px"><div class="grid">{''.join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a,b in TYPES)}</div>
<p style="margin-top:18px;text-align:center"><a href="/guide/types/">施設の種類と違いをくわしく見る →</a></p></div></section>
<section class="white"><div class="wrap">{sec_head('OUR POLICY','当相談室が大切にしていること','施設選びは、ご本人のこれからの暮らしを決める大切なことです。ご本人とご家族の気持ちを第一に、中立の立場で候補を一緒に考えます。')}
<div class="grid">
<div class="card"><h3>ご本人に合うことを最優先</h3><p>紹介料の有無や金額で、おすすめする施設を変えることはありません。</p></div>
<div class="card"><h3>無理にすすめません</h3><p>情報収集だけ、在宅介護を続けるかの相談だけでも大丈夫です。</p></div>
<div class="card"><h3>個人情報は同意のうえで</h3><p>施設にご相談内容をお伝えするのは、ご相談者さまの同意をいただいてからです。</p></div>
</div>{DISCLOSE}</div></section>
<section><div class="wrap">{sec_head('GUIDE','施設選びガイド','初めての施設探しで知っておきたいことをまとめました。')}{guide_cards()}</div></section>
<section class="white"><div class="wrap" style="max-width:820px">{sec_head('FAQ','よくあるご質問')}{faq(FAQ)}</div></section>
'''+final_cta('老人ホーム探しは、まず気軽にご相談ください。','情報収集だけでも大丈夫です。フォームは30秒から送れます。',label='無料で入居相談する')+FOOT
w('/index.html', top)

# ---------- 区ページ ----------
for slug,a in AREAS.items():
    ward = dict(WARDS)[slug]
    c,cld = crumb([('トップ','/'),('区から探す','/#areas'),(ward,None)])
    h = head(a['title'],a['desc'],f'/area/{slug}/',cld,'article')
    others = ' '.join(f'<a href="/area/{s}/">{dict(WARDS)[s]}</a>' for s in AREAS if s!=slug)
    h += f'''<div class="page-hero" style="background-image:url(/assets/img/{a.get('img','care')}.webp)"></div><div class="page-head"><div class="wrap">{c}<h1>{a['h1']}</h1><p class="meta">更新日：{TODAY}</p></div></div>
<section><div class="wrap article">{a['body']}{CTA}{DISCLOSE}
<h2>施設選びガイド</h2><ul>{''.join(f'<li><a href="/guide/{s}/">{t.split("｜")[0]}</a></li>' for s,t,d,b in ARTICLES)}</ul>
<p class="note">ほかの区：{others}　／　<a href="/#areas">23区すべてを見る</a></p></div></section>'''+FOOT
    w(f'/area/{slug}/', h)

# ---------- 記事 ----------
for slug,title,desc,body in ARTICLES:
    short = title.split('｜')[0]
    c,cld = crumb([('トップ','/'),('施設選びガイド','/guide/'),(short,None)])
    ld = '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"Article","headline":title,"description":desc,"datePublished":TODAY,"dateModified":TODAY,"author":{"@type":"Organization","name":NAME},"publisher":{"@type":"Organization","name":NAME},"mainEntityOfPage":DOM+f'/guide/{slug}/'},ensure_ascii=False)+'</script>\n'
    rel = ''.join(f'<li><a href="/guide/{s}/">{t.split("｜")[0]}</a></li>' for s,t,d,b in ARTICLES if s!=slug)
    areas = ' '.join(f'<a href="/area/{s}/">{dict(WARDS)[s]}</a>' for s in AREAS)
    h = head(title,desc,f'/guide/{slug}/',cld+ld,'article')
    h += f'''<div class="page-head"><div class="wrap">{c}<h1>{title}</h1><p class="meta">更新日：{TODAY}</p></div></div>
<section><div class="wrap article"><img class="eye" src="/assets/img/{GIMG.get(slug,'family')}.webp" alt="" loading="lazy">{body}{CTA}{DISCLOSE}
<h2>あわせて読みたい</h2><ul>{rel}</ul><p class="note">区ごとの情報：{areas}　／　<a href="/#areas">23区から探す</a></p></div></section>'''+FOOT
    w(f'/guide/{slug}/', h)

c,cld = crumb([('トップ','/'),('施設選びガイド',None)])
w('/guide/', head(f'施設選びガイド｜{NAME}','老人ホーム・介護施設を初めて探すご家族向けに、施設の種類、費用、特養の申込み、退院後の施設探し、見学のポイントをまとめました。','/guide/',cld)+
  f'<div class="page-head"><div class="wrap">{c}<h1>施設選びガイド</h1></div></div><section><div class="wrap">{guide_cards()}{CTA}</div></section>'+FOOT)

# ---------- 相談フォーム ----------
opts = lambda xs: ''.join(f'<option>{x}</option>' for x in xs)
form = head(f'無料の入居相談フォーム｜{NAME}','老人ホーム・介護施設の入居相談フォームです。希望の地域とご相談内容だけで送れます。'+REPLY+'にメールでご返信します。','/contact.html','<style>.fixed-cta{display:none!important}</style>')
form += f'''<div class="page-head"><div class="wrap"><h1>無料の入居相談フォーム</h1><p class="meta" style="margin:6px 0 0">必須は3つだけ。分からない項目は空欄で大丈夫です。</p></div></div>
<section><div class="wrap"><div class="ct-wrap"><div>
<form id="f" class="sf" novalidate>
<label>希望の地域（区・市・駅など）<span class="opt">必須</span></label><input name="area" id="area" placeholder="例）江戸川区、小岩駅の近く" required>
<label>ご相談内容<span class="opt">必須</span></label><textarea name="body" rows="5" required placeholder="例）母（82歳・要介護2）が来月退院予定です。自宅での介護が難しく、江戸川区か近くで月20万円くらいの施設を探しています。"></textarea>
<label>メールアドレス<span class="opt">必須（返信先）</span></label><input name="email" type="email" autocomplete="email" required>
<label>お名前<span class="opt">任意（ニックネーム可）</span></label><input name="name" autocomplete="name">
<details><summary>もう少し詳しく伝える（任意）</summary>
<label>入居を考えている方とのご関係</label><select name="relation"><option value="">選ばない</option>{opts(['ご本人','子','配偶者','子の配偶者','兄弟姉妹','その他のご親族','ケアマネジャー・病院の相談員','その他'])}</select>
<label>年齢</label><select name="age"><option value="">選ばない</option>{opts(['64歳以下','65〜74歳','75〜84歳','85〜94歳','95歳以上'])}</select>
<label>要介護度</label><select name="care"><option value="">選ばない</option>{opts(['自立','要支援1・2','要介護1','要介護2','要介護3','要介護4','要介護5','申請中','分からない'])}</select>
<label>いまどちらにいらっしゃいますか</label><select name="now"><option value="">選ばない</option>{opts(['ご自宅','病院（入院中）','老健など別の施設','その他'])}</select>
<label>月々のご予算（目安）</label><select name="budget"><option value="">選ばない</option>{opts(['15万円未満','15〜20万円','20〜25万円','25〜30万円','30〜40万円','40万円以上','分からない'])}</select>
<label>入居の希望時期</label><select name="when"><option value="">選ばない</option>{opts(['できるだけ早く（1か月以内）','1〜3か月以内','半年以内','情報収集の段階'])}</select>
<label>気になること（複数可）</label><div class="chk">{''.join(f'<label><input type="checkbox" name="needs" value="{x}">{x}</label>' for x in ['認知症がある','医療的なケアが必要','退院の日が決まっている','費用を抑えたい','夫婦で入りたい','本人が入居に前向きでない'])}</div>
</details>
<input name="website" style="display:none" tabindex="-1" autocomplete="off">
<div class="chk" style="margin-top:18px"><label><input type="checkbox" name="consent" value="1" required><a href="/privacy.html" target="_blank">プライバシーポリシー</a>に同意し、ご相談内容（健康状態や要介護度を含む）を施設探しのために取り扱うことに同意します。施設に情報を伝える前には、あらためて確認のご連絡をします。</label></div>
<button class="btn shine big" type="submit" id="sb">この内容で相談する（無料）</button>
<p id="msg" style="text-align:center;font-weight:700"></p>
<p class="qn">病名など詳しい内容は、ご返信のあとに必要な範囲で伺います。ここでは書ける範囲で大丈夫です。</p>
{DISCLOSE}
</form></div>
<aside class="ct-side"><h3>送信したあとの流れ</h3><ol><li>内容を確認して、{REPLY}にメールで返信します</li><li>条件に合う施設の候補・費用・空き状況をお伝えします</li><li>見学の日程を調整します。契約はご本人・ご家族と施設の間で直接結びます</li></ol><p class="note" style="margin:10px 0 0">相談も施設探しも無料。当相談室から営業の電話をすることはありません。</p></aside></div></div></section>
<script>
const q=new URLSearchParams(location.search).get('area');if(q)document.getElementById('area').value=q;
document.getElementById('f').addEventListener('submit',async e=>{{e.preventDefault();const f=e.target,m=document.getElementById('msg'),b=document.getElementById('sb');
const d=Object.fromEntries(new FormData(f));d.needs=[...f.querySelectorAll('[name=needs]:checked')].map(x=>x.value).join('、');d.consent=f.consent.checked;
if(!d.email||!d.area||!d.body||!d.consent){{m.textContent='必須の項目と同意のチェックをご確認ください。';m.style.color='#c8553d';return}}
const T={{relation:'ご関係',age:'年齢',care:'要介護度',now:'現在の場所',area:'希望地域',budget:'予算(月)',when:'希望時期',needs:'気になること'}};const ls=[];for(const k of Object.keys(T)){{if(d[k])ls.push(T[k]+': '+d[k])}}d.name=d.name||'（未記入）';d.type='老人ホーム入居相談室（rojinhome-soudan.com）';d.company=d.area;d.body=['【老人ホーム入居相談室の相談】'].concat(ls,['','--- 内容 ---',d.body,'','※要配慮個人情報の取扱いに同意済み。施設へ伝える前に再確認する。']).join('\\n');
b.disabled=true;m.textContent='送信しています…';m.style.color='';
try{{const r=await fetch('/api/contact',{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify(d)}});const j=await r.json();
if(j.ok){{f.innerHTML='<div class="cta-box"><b>ご相談を受け付けました。</b><p>{REPLY}に、ご入力のメールアドレスへご返信します。迷惑メールフォルダもご確認ください。</p></div>';scrollTo(0,0)}}else{{m.textContent=j.error||'送信に失敗しました。';m.style.color='#c8553d';b.disabled=false}}}}
catch(_){{m.textContent='送信に失敗しました。時間をおいて再度お試しください。';m.style.color='#c8553d';b.disabled=false}}}});
</script>'''+FOOT
w('/contact.html', form)

# ---------- 運営者・プライバシー ----------
w('/about.html', head(f'運営者情報｜{NAME}',f'{NAME}の運営者情報と、相談のしくみ、紹介料についてご説明します。','/about.html',sd_org())+f'''<div class="page-head"><div class="wrap"><h1>運営者情報</h1></div></div>
<section><div class="wrap article"><table>
<tr><th>名称</th><td>{NAME}</td></tr><tr><th>運営者</th><td>田中 賢斗（個人事業）</td></tr><tr><th>所在地</th><td>東京都目黒区</td></tr>
<tr><th>事業内容</th><td>老人ホーム・介護施設の入居相談、施設探し・おつなぎ、見学の日程調整</td></tr>
<tr><th>対応地域</th><td>東京23区を中心とした首都圏</td></tr><tr><th>お問い合わせ</th><td><a href="/contact.html">相談フォーム</a>（{REPLY}にメールでご返信）</td></tr></table>
<h2>相談のしくみ</h2><p>当相談室は、老人ホーム・介護施設を運営する事業者ではありません。ご相談内容をもとに、条件に合う施設の候補を比べてお伝えし、ご希望があれば見学の日程を調整します。入居の契約は、ご本人・ご家族と施設の間で直接結ばれます。</p>
<p>当相談室は介護保険の居宅介護支援（ケアプランの作成）や、医療に関する判断は行いません。介護保険のサービスについてはケアマネジャーや区の窓口に、医療についてはかかりつけ医にご相談ください。</p>
<h2>紹介料について</h2>{DISCLOSE}
<p>入居お祝い金などの金品の提供は行っていません。</p></div></section>'''+FOOT)

w('/privacy.html', head(f'プライバシーポリシー｜{NAME}',f'{NAME}における個人情報の取り扱いについて。','/privacy.html')+f'''<div class="page-head"><div class="wrap"><h1>プライバシーポリシー</h1></div></div>
<section><div class="wrap article"><p>{NAME}（運営者：田中 賢斗、以下「当相談室」）は、ご相談者さまの個人情報を次のとおり取り扱います。</p>
<h2>1. 取得する情報</h2><p>お名前、メールアドレス、入居を考えている方とのご関係・年齢・要介護度・お住まいの状況、希望の地域・ご予算・時期、ご相談内容。ご相談内容には、健康状態など、個人情報保護法上の「要配慮個人情報」が含まれることがあります。</p>
<h2>2. 利用目的</h2><ul><li>ご相談への回答、施設の候補のご提案</li><li>施設への空き状況の確認、見学の日程調整</li><li>サービス改善のための統計的な分析（個人を特定しない形）</li></ul>
<h2>3. 第三者への提供</h2><p>施設への空き状況の確認や見学の調整のため、ご相談内容を施設に伝えることがあります。その場合は、<b>伝える施設と内容について、事前にご相談者さまの同意をいただきます</b>。法令に基づく場合を除き、同意なく第三者に提供することはありません。</p>
<h2>4. 要配慮個人情報</h2><p>健康状態などの要配慮個人情報は、ご相談フォームでの同意をいただいたうえで、施設探しに必要な範囲でのみ取得・利用します。</p>
<h2>5. 安全管理</h2><p>個人情報は、アクセスできる人を限定し、漏えい・紛失を防ぐための措置をとって管理します。不要になった情報は適切に削除します。</p>
<h2>6. 外部サービスの利用</h2><p>フォームの送信にはメール送信サービスを、サイトの利用状況の把握にはアクセス解析ツールを利用することがあります。</p>
<h2>7. 開示・訂正・削除</h2><p>ご本人からの開示・訂正・利用停止・削除のご依頼には、ご本人確認のうえ対応します。<a href="/contact.html">相談フォーム</a>からご連絡ください。</p>
<p class="meta">制定日：{TODAY}</p></div></section>'''+FOOT)

# ---------- css / robots / sitemap ----------
os.makedirs(os.path.join(OUT,'assets'),exist_ok=True)
open(os.path.join(OUT,'assets/style.css'),'w').write(CSS)
open(os.path.join(OUT,'assets/rich.js'),'w',encoding='utf-8').write(RICH_JS)
open(os.path.join(OUT,'robots.txt'),'w').write(f'User-agent: *\nAllow: /\nSitemap: {DOM}/sitemap.xml\n')
urls = ['/','/guide/','/contact.html','/about.html','/privacy.html']+[f'/area/{s}/' for s in AREAS]+[f'/guide/{s}/' for s,*_ in ARTICLES]
open(os.path.join(OUT,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{DOM}{u}</loc><lastmod>{TODAY}</lastmod></url>\n' for u in urls)+'</urlset>\n')
print('built', len(urls), 'pages ->', OUT)
