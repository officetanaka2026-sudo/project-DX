# ペットシッターさがし 静的サイト生成。使い方: python3 build.py <出力先> <ドメイン 例 https://petsitter-sagashi.com>
# 区ページは AREAS、記事は art() を足して再生成すれば、sitemap・一覧・内部リンクまで自動で更新される。
import sys, os, json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from richkit import *
OUT = sys.argv[1]; DOM = sys.argv[2].rstrip('/')
NAME = 'ペットシッターさがし'
TAG = '東京23区のペットシッター紹介'
TODAY = '2027-01-02'
REPLY = '1営業日以内'
FEE = '20%'
os.makedirs(OUT, exist_ok=True)

CSS = """:root{--ink:#33302c;--sub:#6b655e;--main:#d4733a;--main2:#e58c52;--acc:#3b8b7e;--bg:#fbf8f4;--card:#fff;--line:#ebe3da;--soft:#fdf0e6}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}body{margin:0;font-family:"Hiragino Sans","Noto Sans JP","Yu Gothic",sans-serif;color:var(--ink);line-height:1.9;background:var(--bg);font-size:17px}
a{color:var(--main)}img{max-width:100%}.wrap{max-width:1040px;margin:auto;padding:0 20px}
header{background:#fff;border-bottom:1px solid var(--line);position:sticky;top:0;z-index:10}
header .wrap{display:flex;justify-content:space-between;align-items:center;min-height:64px;gap:12px}
.logo{font-weight:800;font-size:18px;text-decoration:none;color:var(--ink);display:flex;align-items:center;gap:10px;line-height:1.3}
.logo i{display:inline-block;width:36px;height:36px;border-radius:50%;background:var(--main);color:#fff;font-style:normal;font-size:18px;text-align:center;line-height:36px;flex:none}
.logo small{display:block;font-size:11.5px;font-weight:400;color:var(--sub)}
nav a{margin-left:16px;text-decoration:none;color:var(--ink);font-size:15px}nav a.cta{background:var(--main);color:#fff;padding:9px 18px;border-radius:999px;font-weight:800}
.hero{background:linear-gradient(135deg,#d4733a,#e8a15f);color:#fff;padding:64px 0 56px}
.hero .badge{display:inline-block;background:#fff;color:var(--main);font-weight:800;padding:4px 14px;border-radius:999px;font-size:14px;margin-bottom:16px}
.hero h1{font-size:clamp(27px,5vw,42px);line-height:1.45;margin:0 0 16px}.hero p{font-size:18px;opacity:.97;margin:0 0 22px;max-width:720px}
.hero ul{list-style:none;padding:0;margin:0 0 26px;display:flex;flex-wrap:wrap;gap:8px 18px;font-weight:700}.hero ul li:before{content:"✓ "}
.doors{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px;max-width:820px}
.door{background:#fff;color:var(--ink);border-radius:16px;padding:20px 22px;text-decoration:none;display:block;box-shadow:0 4px 16px rgba(0,0,0,.12)}
.door b{display:block;font-size:20px;color:var(--main)}.door span{font-size:15px;color:var(--sub)}.door.s b{color:var(--acc)}
.btn{display:inline-block;background:var(--main);color:#fff;padding:15px 34px;border-radius:999px;font-weight:800;text-decoration:none;border:0;font-size:17px;cursor:pointer}
.btn.g{background:var(--acc)}
section{padding:56px 0}section.white{background:#fff}h2{font-size:clamp(23px,3.5vw,29px);margin:0 0 8px;line-height:1.5}.lead{color:var(--sub);margin:0 0 26px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.grid.areas{grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:10px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px;text-decoration:none;color:var(--ink);display:block}
.card h3{margin:0 0 6px;font-size:19px;color:var(--main)}.card p{margin:0;font-size:15px;color:var(--sub)}
a.card:hover{border-color:var(--main);box-shadow:0 2px 10px rgba(212,115,58,.15)}
.area{background:#fff;border:1px solid var(--line);border-radius:10px;padding:10px;text-align:center;text-decoration:none;color:var(--ink);font-weight:700}
a.area.pub{border-color:var(--main);color:var(--main)}a.area:hover{background:var(--soft)}.area small{display:block;font-weight:400;font-size:12px;color:var(--sub)}
.steps{counter-reset:s;list-style:none;padding:0;margin:0;display:grid;gap:12px}
.steps li{counter-increment:s;background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 18px 14px 60px;position:relative}
.steps li:before{content:counter(s);position:absolute;left:16px;top:13px;width:30px;height:30px;border-radius:50%;background:var(--main);color:#fff;text-align:center;line-height:30px;font-weight:800}
.steps.g li:before{background:var(--acc)}
.page-head{background:#fff;border-bottom:1px solid var(--line);padding:28px 0}.page-head h1{margin:0;font-size:clamp(23px,4vw,31px);line-height:1.5}
.crumb{font-size:13px;color:var(--sub);margin-bottom:6px}.crumb a{color:var(--sub)}
.article{max-width:780px}.article h2{margin-top:2em;padding-left:12px;border-left:5px solid var(--main)}.article h3{margin-top:1.5em}
table{width:100%;border-collapse:collapse;margin:1em 0;background:#fff}th,td{border:1px solid var(--line);padding:9px 11px;text-align:left;vertical-align:top;font-size:15.5px}th{background:var(--soft)}
.tbl{overflow-x:auto}
.summary{background:#fff6ea;border-left:5px solid var(--main);padding:14px 18px;border-radius:8px}
.meta{color:var(--sub);font-size:14px}.note{color:var(--sub);font-size:14px}
.cta-box{background:#fff;border:2px solid var(--main);border-radius:14px;padding:22px;margin:2em 0;text-align:center}.cta-box p{margin:.4em 0 1em}
details{background:#fff;border:1px solid var(--line);border-radius:10px;padding:12px 16px;margin:10px 0}summary{font-weight:700;cursor:pointer}
form label{display:block;font-weight:700;margin:20px 0 6px}form .req{background:#c8553d;color:#fff;font-size:12px;padding:1px 7px;border-radius:4px;margin-left:6px;vertical-align:2px}
form .opt{background:#9aa5ab;color:#fff;font-size:12px;padding:1px 7px;border-radius:4px;margin-left:6px;vertical-align:2px}
form input,form select,form textarea{width:100%;padding:12px;border:1px solid #d6ccc1;border-radius:8px;font-size:17px;font-family:inherit;background:#fff}
form .chk label{display:inline-block;font-weight:400;margin:4px 16px 4px 0}form .chk input{width:auto;margin-right:6px;transform:scale(1.2)}
footer{background:#33302c;color:#e2dbd3;padding:36px 0 90px;font-size:14px}footer a{color:#e2dbd3;margin-right:16px}
.disclose{background:#fff;border:1px solid var(--line);border-radius:8px;padding:10px 14px;font-size:14px;color:var(--sub);margin:18px 0}
.hero .wrap.two{display:grid;grid-template-columns:1.15fr .85fr;gap:36px;align-items:center}
.hero-ph{position:relative}.hero-ph img{width:100%;border-radius:22px;box-shadow:0 12px 36px rgba(0,0,0,.25);display:block;aspect-ratio:4/3;object-fit:cover}
.hero-ph .sm{position:absolute;width:42%;border:5px solid #fff;border-radius:16px;box-shadow:0 6px 18px rgba(0,0,0,.2);aspect-ratio:1;object-fit:cover}.hero-ph .sm.a{left:-26px;bottom:-26px}.hero-ph .sm.b{right:-14px;top:-22px;width:34%}
.card img{width:100%;aspect-ratio:3/2;object-fit:cover;border-radius:10px;margin-bottom:12px;display:block}
.banner{width:100%;max-height:340px;object-fit:cover;border-radius:16px;margin:0 0 22px;display:block}
.credit{font-size:12px;color:var(--sub);margin-top:6px}
.fixed-cta{display:none}
@media(max-width:860px){.hero .wrap.two{grid-template-columns:1fr}.hero-ph{display:none}}
@media(max-width:700px){nav{display:none}.logo{font-size:17px}.logo small{display:none}
.fixed-cta{display:flex;gap:8px;position:fixed;left:0;right:0;bottom:0;background:rgba(255,255,255,.97);border-top:1px solid var(--line);padding:10px 12px;z-index:20}.fixed-cta .btn{flex:1;padding:12px 6px;font-size:15px;text-align:center}}
"""

CSS += RICH_CSS + '.rh .badge{background:#fff;color:var(--main)}.chips li:before{color:#fff}.fin .btn{background:#fff;color:var(--main)}.btn.shine:after{background:linear-gradient(100deg,transparent,rgba(255,255,255,.7),transparent)}'

def head(title, desc, path, extra='', og='website', noindex=False):
    url = DOM + path
    ni = '<meta name="robots" content="noindex">\n' if noindex else ''
    return f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
{ni}<meta property="og:type" content="{og}"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta name="twitter:card" content="summary">
{extra}<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/style.css">{js_flag()}<script src="/assets/rich.js" defer></script>
</head><body>
<header><div class="wrap"><a class="logo" href="/"><i>🐾</i><span>{NAME}<small>{TAG}</small></span></a>
<nav><a href="/#areas">区から探す</a><a href="/guide/">ガイド</a><a href="/sitter/">シッターの方へ</a><a href="/about.html">運営者</a><a class="cta" href="/request.html">シッターを探す</a></nav></div></header>
'''
FOOT = f'''<footer><div class="wrap">
<p><a href="/">トップ</a><a href="/#areas">区から探す</a><a href="/guide/">ペットシッターの選び方ガイド</a><a href="/sitter/">ペットシッターの方へ（登録）</a><a href="/terms.html">利用規約</a><a href="/about.html">運営者情報</a><a href="/privacy.html">プライバシーポリシー</a></p>
<p>{NAME}は、飼い主さまと、第一種動物取扱業（保管）の登録を受けたペットシッターをおつなぎする紹介サービスです。お世話の契約は飼い主さまとシッターの間で直接結ばれ、当サービスは動物をお預かりしません。飼い主さまのご利用は無料です。</p>
<p class="credit">写真：Pexels（Pexels License）</p><p>© {NAME}</p></div></footer>
<div class="fixed-cta"><a class="btn" href="/request.html">シッターを探す（無料）</a><a class="btn g" href="/sitter/">シッター登録</a></div>
</body></html>
'''
DISCLOSE = f'<div class="disclose">【しくみと手数料】{NAME}は紹介サービスです。飼い主さまのご利用は無料で、紹介料もかかりません。ご紹介したシッターとのお世話の契約が決まった場合、シッターから当サービスへ手数料をいただきます。手数料の有無によって、ご紹介するシッターの順番を変えることはありません。</div>'

def crumb(items):
    lis = ' › '.join(f'<a href="{u}">{t}</a>' if u else t for t,u in items)
    ld = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":t,"item":DOM+(u or '')} for i,(t,u) in enumerate(items) if u is not None or i==len(items)-1]}
    return f'<div class="crumb">{lis}</div>', '<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>\n'

def w(path, html):
    p = os.path.join(OUT, path.lstrip('/'))
    if p.endswith('/'): p += 'index.html'
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p,'w',encoding='utf-8').write(html)

CTA = f'<div class="cta-box"><b>どこで何をしたいか教えてください。合うシッターを探します</b><p>地域・ペットの種類・日程を書くだけで大丈夫です。{REPLY}にメールでご返信します。ご利用は無料です。</p><a class="btn" href="/request.html">無料でシッターを探す</a></div>'

# ---------- メニュー ----------
MENUS = [
 ('旅行・帰省のお留守番','数日〜1週間ほど家を空けるときに、ご自宅へ毎日うかがって、ごはん・お水・トイレ・お散歩・遊び・様子の報告をします。'),
 ('定期の訪問（お散歩・お世話）','お仕事で帰りが遅い日など、週に1〜数回、決まった曜日にうかがいます。同じシッターが続けて担当するので、ペットも慣れやすくなります。'),
 ('入院・出張のときの長めのお世話','急な入院や長い出張のときに、数週間単位でお世話を続けます。鍵の受け渡しや緊急時の連絡先を事前に決めておきます。'),
 ('老犬・老猫のケア','食事の介助、投薬（獣医師の指示がある範囲）、床ずれ予防の体位変換、通院の付き添いの相談など、シニア期のお世話をお手伝いします。'),
 ('猫のお留守番','環境の変化が苦手な猫は、ペットホテルより自宅でのお留守番が向いていることがあります。トイレ掃除・ごはん・体調の確認をします。'),
]

# ---------- 区 ----------
WARDS = [('chiyoda','千代田区'),('chuo','中央区'),('minato','港区'),('shinjuku','新宿区'),('bunkyo','文京区'),('taito','台東区'),('sumida','墨田区'),('koto','江東区'),('shinagawa','品川区'),('meguro','目黒区'),('ota','大田区'),('setagaya','世田谷区'),('shibuya','渋谷区'),('nakano','中野区'),('suginami','杉並区'),('toshima','豊島区'),('kita','北区'),('arakawa','荒川区'),('itabashi','板橋区'),('nerima','練馬区'),('adachi','足立区'),('katsushika','葛飾区'),('edogawa','江戸川区')]

COMMON_AREA = '''<h2>依頼の前に決めておくこと</h2>
<ol class="steps"><li>ペットの種類・頭数・年齢、持病やお薬の有無</li><li>お世話してほしい日程と、1日の訪問回数（猫は1日1回、犬は1日2回が多い）</li><li>鍵の受け渡し方法（事前の打ち合わせで手渡し、など）</li><li>緊急時の連絡先と、かかりつけの動物病院</li></ol>
<h2>料金の目安</h2>
<div class="tbl"><table><tr><th>内容</th><th>目安</th></tr>
<tr><td>1回の訪問（30〜60分）</td><td>約3,000〜5,000円＋交通費</td></tr>
<tr><td>2頭目以降</td><td>1頭あたり約500〜1,500円の追加</td></tr>
<tr><td>事前の打ち合わせ（顔合わせ）</td><td>無料〜数千円（シッターによる）</td></tr>
<tr><td>年末年始・お盆など</td><td>割増になることが多い</td></tr></table></div>
<p class="note">※料金はシッターごとに決まっています。おつなぎの際に、各シッターの料金をお伝えします。くわしくは<a href="/guide/price/">ペットシッターの料金相場</a>をご覧ください。</p>
'''

def area_faq(ward):
    return f'''<h2>よくあるご質問</h2>
<details><summary>{ward}に住んでいるシッターを紹介してもらえますか？</summary><p>{ward}や近くの区で活動しているシッターを優先しておつなぎします。ご依頼の時期に対応できるシッターがいない場合は、正直にその旨をお伝えします。</p></details>
<details><summary>シッターが動物取扱業の登録をしているか、どう確認していますか？</summary><p>登録の際に、登録番号・登録した自治体・有効期限と、登録証の写しを確認しています。おつなぎのときに登録番号もお伝えします。東京23区で活動するシッターの多くは、東京都に登録しています。</p></details>
<details><summary>急ぎの依頼でも大丈夫ですか？</summary><p>ご相談いただけますが、初めての方は事前の打ち合わせ（顔合わせ）が必要なため、旅行などの予定が決まったら早めのご依頼がおすすめです。年末年始・ゴールデンウィーク・お盆は予約が埋まりやすくなります。</p></details>
'''

AREAS = {}
AREAS['setagaya'] = dict(
 title='世田谷区のペットシッター｜料金の目安・選び方・紹介（無料）',
 desc='世田谷区でペットシッターを探す方へ。犬・猫のお留守番や定期のお散歩、老犬老猫のケアに対応できる、動物取扱業の登録を確認済みのシッターを、無料で探しておつなぎします。料金の目安や頼み方もまとめました。',
 h1='世田谷区でペットシッターを探す方へ',
 body='''<div class="summary"><b>この記事の要点：</b>世田谷区は23区の中でも住宅地が広く、犬・猫と暮らすご家庭の多い区です。旅行や帰省のお留守番だけでなく、共働きのご家庭の「平日の定期のお散歩」や、シニア犬・シニア猫のお世話の相談も増えています。シッターは、動物取扱業の登録番号と、事前の打ち合わせで決めることを確認してから選びましょう。</div>
<h2>世田谷区のエリアごとの特徴</h2>
<div class="tbl"><table><tr><th>エリア</th><th>主な駅</th><th>ご依頼で多い内容</th></tr>
<tr><td>三軒茶屋・下北沢・池尻</td><td>田園都市線・小田急線・京王井の頭線</td><td>マンションで暮らす猫のお留守番、小型犬のお散歩</td></tr>
<tr><td>二子玉川・用賀・桜新町</td><td>田園都市線・大井町線</td><td>戸建てでの中・大型犬のお散歩、旅行時のお留守番</td></tr>
<tr><td>成城・千歳船橋・経堂</td><td>小田急線</td><td>シニア犬の定期のお世話、長めの帰省のお留守番</td></tr>
<tr><td>烏山・千歳烏山・芦花公園</td><td>京王線</td><td>猫の多頭飼いのお留守番</td></tr>
<tr><td>駒沢・深沢・等々力</td><td>田園都市線・大井町線</td><td>公園でのお散歩を含む定期の訪問</td></tr></table></div>
<p>世田谷区は駒沢オリンピック公園や砧公園など、大きな公園が多い区です。いつものお散歩コースがある場合は、打ち合わせでシッターに伝えておくと、ペットも落ち着いて過ごせます。</p>
'''+COMMON_AREA+'''<h2>世田谷区の飼い主さま向けの手続き</h2>
<p>犬の登録や狂犬病予防注射の手続きは、世田谷区の窓口で行います。ペットシッターの動物取扱業の登録は区ではなく<b>東京都</b>が受け付けています。</p>
''')

AREAS['meguro'] = dict(
 img='cat-eyes',
 title='目黒区のペットシッター｜料金の目安・選び方・紹介（無料）',
 desc='目黒区でペットシッターを探す方へ。犬・猫のお留守番、平日の定期のお散歩、老犬老猫のケアに対応できる、動物取扱業の登録を確認済みのシッターを、無料で探しておつなぎします。',
 h1='目黒区でペットシッターを探す方へ',
 body='''<div class="summary"><b>この記事の要点：</b>目黒区はマンションで犬・猫と暮らすご家庭が多く、「ペットホテルより自宅で留守番させたい」というご相談が多い地域です。小型犬・猫のお留守番、出張時の長めのお世話、シニア期のケアまで、条件に合うシッターを探しておつなぎします。</div>
<h2>目黒区のエリアごとの特徴</h2>
<div class="tbl"><table><tr><th>エリア</th><th>主な駅</th><th>ご依頼で多い内容</th></tr>
<tr><td>中目黒・祐天寺・学芸大学</td><td>東急東横線</td><td>マンションでの猫・小型犬のお留守番</td></tr>
<tr><td>自由が丘・都立大学</td><td>東急東横線・大井町線</td><td>小型犬の定期のお散歩</td></tr>
<tr><td>目黒・不動前・西小山</td><td>JR山手線・東急目黒線</td><td>出張時の長めのお世話</td></tr>
<tr><td>駒場・大岡山周辺</td><td>京王井の頭線・東急目黒線</td><td>シニア犬・シニア猫のケア</td></tr></table></div>
<p>目黒川沿いや林試の森公園など、お散歩コースが決まっているワンちゃんも多い地域です。お散歩のルートや、苦手なもの（自転車・ほかの犬など）は打ち合わせで共有しましょう。</p>
'''+COMMON_AREA+'''<h2>目黒区の飼い主さま向けの手続き</h2>
<p>犬の登録や狂犬病予防注射の手続きは、目黒区の窓口で行います。ペットシッターの動物取扱業の登録は区ではなく<b>東京都</b>が受け付けています。</p>
''')

AREAS['edogawa'] = dict(
 img='cavalier',
 title='江戸川区のペットシッター｜料金の目安・選び方・紹介（無料）',
 desc='江戸川区でペットシッターを探す方へ。犬・猫のお留守番、定期のお散歩、老犬老猫のケアに対応できる、動物取扱業の登録を確認済みのシッターを、無料で探しておつなぎします。',
 h1='江戸川区でペットシッターを探す方へ',
 body='''<div class="summary"><b>この記事の要点：</b>江戸川区は戸建て・マンションともにファミリー層が多く、帰省や旅行のときのお留守番、中型犬のお散歩、多頭飼いのご相談が多い地域です。訪問の距離で交通費が変わるため、近くで活動するシッターを選ぶと料金を抑えやすくなります。</div>
<h2>江戸川区のエリアごとの特徴</h2>
<div class="tbl"><table><tr><th>エリア</th><th>主な駅</th><th>ご依頼で多い内容</th></tr>
<tr><td>葛西・西葛西・南葛西</td><td>東京メトロ東西線</td><td>共働き家庭の平日の定期のお散歩</td></tr>
<tr><td>小岩・北小岩・南小岩</td><td>JR総武線</td><td>猫のお留守番、帰省時のお世話</td></tr>
<tr><td>一之江・瑞江・船堀</td><td>都営新宿線</td><td>多頭飼いのお留守番</td></tr>
<tr><td>篠崎・鹿骨</td><td>都営新宿線</td><td>戸建てでの中・大型犬のお散歩</td></tr>
<tr><td>平井・小松川</td><td>JR総武線</td><td>シニア犬・シニア猫のケア</td></tr></table></div>
<p>葛西臨海公園や篠崎公園など、広い公園が多いのも江戸川区の特徴です。お散歩の時間や距離の希望は、打ち合わせで決めておきましょう。</p>
'''+COMMON_AREA+'''<h2>江戸川区の飼い主さま向けの手続き</h2>
<p>犬の登録や狂犬病予防注射の手続きは、江戸川区の窓口で行います。ペットシッターの動物取扱業の登録は区ではなく<b>東京都</b>が受け付けています。</p>
''')

ARTIMG={'inu-hamigaki-azukeru-mae-kakunin':'cavalier','pet-shougatsu-taberumono-chuui':'shiba','pet-nukege-kegawa-care-azukeru-mae':'white-dog','pet-taiju-kanri-azukeru-mae-kakunin':'cat-orange','pet-haisetsu-kiroku-tsukekata-rusuban':'kitten-bed','inu-crate-narashi-rusuban-mae':'puppies','neko-carry-case-narasu-azukeru-mae':'cat-orange','pet-tsukin-hiruma-rusuban-kangaekata':'shiba','inu-kamu-kuse-azukeru-mae-tsutaekata':'two-dogs','pet-azukesaki-kaeri-ato-keika-kansatsu':'white-dog','neko-sabishigari-rusuban-kangaekata':'cat-eyes','hamster-kago-seisou-rusuban-kakunin':'puppies','pet-nomi-dani-yobou-azukeru-mae-kakunin':'shiba','inu-ichinichi-sugoshikata-tsutaekata':'cavalier','pet-rusuban-kodomo-setsumei-kangaekata':'kitten-bed','pet-sitter-houmon-kaisuu-kangaekata':'cat-eyes','inu-harness-lead-sanpo-sitter-tsutaekata':'shiba','pet-kaigai-ryokou-rusuban-kangaekata':'white-dog','pet-jibyou-azukeru-mae-kakunin':'two-dogs','pet-hitomishiri-kowagari-azukesaki-erabi':'cat-scarf','inu-kamigusse-azukesaki-kangaekata':'shiba','pet-hoken-seikyuu-junbi-kakunin':'white-dog','neko-kakureru-sitter-houmon-kangaekata':'cat-orange','hitorigurashi-nyuin-pet-azukesaki-junbi':'two-dogs','pet-mukae-no-hi-junbi-kakunin':'cat-scarf','pet-rusuban-teiden-taisaku':'puppies','inu-norimono-yoi-azukesaki-ikidou':'shiba','sitter-shitsumon-list-kangaekata':'white-dog','pet-mainichi-kansatsu-point-sitter':'cavalier','pet-azukeru-hi-asa-junbi-kakunin':'cat-eyes','koureiken-sanpo-sitter-kakunin':'white-dog','pet-anshin-goods-mochikomi-kakunin':'kitten-bed','neko-mizunomi-basho-fuyasu-rusuban':'cat-orange','pet-kyuu-shucchou-junbi-kangaekata':'two-dogs','kotori-rusuban-kakunin':'cat-scarf','pet-azukeru-mae-shokuji-narasu-kangaekata':'puppies','neko-stress-sain-rusuban-kakunin':'cat-eyes','inu-sitter-kao-awase-nareru-kufu':'shiba','pet-rusuban-ie-seiri-kiken-kakunin':'white-dog','pet-sitter-tojitsu-nagare-kakunin':'kitten-bed','pet-rusuban-shoumei-curtain-kangaekata':'cat-eyes','usagi-kanmou-ki-rusuban':'white-dog','inu-oyatsu-chiiku-omocha-rusuban':'puppies','sitter-doujin-keizoku-riyou-kangaekata':'shiba','pet-rusuban-onkyou-tv-oto-kangaekata':'kitten-bed','koureineko-suibun-hokyu-kakunin':'cat-eyes','sitter-tsuika-ryoukin-kakunin':'puppies','inu-kaminari-hanabi-kowagari-rusuban':'two-dogs','pet-rusuban-yoyuu-shokuryou-zaiko':'kitten-bed','hamster-fuyu-hoon-rusuban':'cat-scarf','inu-natsu-sanpo-rusuban-chuui':'shiba','neko-rusuban-asobi-kangaekata':'cat-orange','pet-rusuban-kaden-anzen-kakunin':'white-dog','sitter-seikaku-kuse-tsutaekata':'cavalier','pet-rusuban-kiroku-tsukekata':'cat-scarf','pet-rusuban-shitsudo-kangaekata':'white-dog','usagi-natsu-rusuban-taisaku':'cat-eyes','sitter-hoken-kakunin-mikata':'cavalier','pet-azukesaki-shokai-houmon-kakunin':'two-dogs','pet-azukeru-aida-renraku-houhou-kimekata':'cat-orange','inu-rusuban-undou-busoku-taisaku':'cavalier','pet-azukesaki-mochimono-list-kakunin':'two-dogs','pet-hikkoshi-ato-rusuban-naraseru':'puppies','neko-tatou-toilet-kazu-kangaekata':'cat-scarf','sitter-shikaku-toroku-kakunin-mikata':'shiba','pet-takuhai-rusuban-taiou':'shiba','neko-tsumetogi-kagu-kizu-rusuban':'cat-eyes','senior-cat-kaigo-tsutaekata':'cat-orange','usagi-fuyu-hoon-rusuban':'white-dog','pet-yoru-rusuban-sugoshikata':'kitten-bed','pet-raihousha-rusuban-taiou':'puppies','neko-toilet-suna-kanri-rusuban':'cat-orange','pet-azukesaki-cancel-kitei-kakunin':'kitten-bed','senior-dog-kaigo-tsutaekata':'white-dog','kotori-fuyu-hoon-rusuban':'cat-eyes','pet-tsume-brush-tsutaekata':'shiba','pet-sanpo-route-tsutaekata':'cavalier','tatou-inu-azukekata-kangaekata':'two-dogs','fuyu-danbou-pet-rusuban-chuui':'cat-scarf','pet-kusuri-hokan-rusuban':'white-dog','inu-mudaboe-rusuban-taisaku':'puppies','neko-itazura-rusuban-taisaku':'cat-orange','pet-azukesaki-kengaku-point':'white-dog','pet-gohan-ryou-tsutaekata':'cavalier','pet-vaccine-shoumei-junbi':'two-dogs','dog-sanpo-ame-yuki-taiou':'shiba','pet-toilet-shitsuke-rusuban':'puppies','pet-osewa-card-memo-sakusei':'white-dog','sitter-houmon-jikantai-kimekata':'cat-orange','sitter-hajimete-riyou-fuan-kaishou':'cavalier','sitter-ryoukin-uchiwake':'white-dog','pet-rusuban-jikan-nagasa-kangaekata':'shiba','pet-jidou-kyuujiki-tsukaikata':'cat-orange','sitter-yoyaku-cancel-kangaekata':'cavalier','pet-azukesaki-hikaku-hyou-tsukurikata':'two-dogs','sitter-kuchikomi-mikata':'cavalier','tori-usagi-kisetsu-taisaku':'kitten-bed','kisei-pet-azukekata':'two-dogs','pet-taichou-henka-houkoku-kikata':'cat-scarf','pet-azukeru-mae-kenkou-kakunin':'white-dog','tatou-neko-azukekata-kangaekata':'cat-orange','pet-doukou-dekinai-ryokou':'two-dogs','pet-mae-yoyaku-kikan':'white-dog','pet-tobira-dasshutsu-rusuban':'shiba','pet-kyoumi-shiiku-shitsuke-taiou':'cavalier','inu-bunri-fuan-rusuban':'two-dogs','kodomo-koneko-rusuban':'puppies','sitter-sagashikata-chuui':'cavalier','rusuban-bouhan-pet-ie':'shiba','hamster-small-rusuban':'cat-eyes','cat-tato-rusuban':'kitten-bed','senior-cat-rusuban':'cat-scarf','pet-kion-natsu-fuyu-rusuban':'white-dog','pet-hoken-shitteoku':'cavalier','hikkoshi-tsuin-tsukisoi':'two-dogs','dog-rusuban':'puppies','small-animal-rusuban':'cat-eyes','travel-pet-checklist':'cat-orange','sitter-trouble-prevention':'shiba','pet-emergency-rusuban':'cavalier','price':'white-dog','registration':'shiba','cat-rusuban':'kitten-bed','senior':'cavalier','first-meeting':'cat-scarf','hotel-vs-sitter':'two-dogs','nenmatsu-nenshi-azukeru':'cat-orange','cat-gohan-mizu-rusuban':'kitten-bed','tatou-gai-sitter':'two-dogs','dog-sanpo-daiko':'shiba','hizuke-ippaku-rusuban':'puppies','rabbit-bird-sitter':'cat-eyes','sitter-price-hikaku':'white-dog','shiba-kobata-inu-sitter':'shiba','pet-kusuri-toyaku':'cavalier','shucchou-kaerari-sitter':'cat-scarf','reptile-fish-rusuban':'cat-eyes','kagi-azukekata-pet-sitter':'two-dogs','sitter-houkoku-shashin-kakunin':'cat-orange','pet-hotel-erabikata':'puppies','pet-camera-rusuban-tsukaikata':'white-dog','dog-sanpo-jikan-hindo':'shiba','pet-saigai-hinan-azukesaki':'two-dogs','senior-dog-rusuban-azukekata':'cavalier','cat-carrier-nareru':'cat-orange','pet-nyuin-chuu-sugoshikata':'cavalier','doubutsu-byouin-azukari-kangaekata':'white-dog','inu-rusuban-goods':'shiba','pet-hikkoshi-junbi':'cat-orange','pet-mimawari-hindo-kangaekata':'two-dogs','koinu-rusuban-kangaekata':'puppies','choukyuu-kyuka-pet-azukesaki':'two-dogs','neko-ryokou-tsureteiku-azukeru':'cat-eyes','sitter-keiyaku-kiyaku-kakunin':'white-dog','pet-rouka-kaigo-rusuban':'cavalier','sitter-okotowari-keisu':'puppies','inu-mimi-care-azukeru-mae-kakunin':'cavalier','pet-sanpo-ato-ashi-fuki-azukeru-mae-kakunin':'shiba','usagi-haru-kisetsu-rusuban-kangaekata':'white-dog','pet-azukesaki-shiharai-houhou-kakunin':'two-dogs','pet-azukeru-mae-hi-hajimete-sitter-yousu-kaisetsu':'cat-scarf'}
# ---------- 記事 ----------
ARTICLES = []
def art(slug,title,desc,body):
    ARTICLES.append((slug,title,desc,body))

art('price','ペットシッターの料金相場はいくら？1回の料金・追加料金・安く頼むコツ',
 'ペットシッターの料金の目安を、1回の訪問料金・頭数の追加・交通費・繁忙期の割増に分けて整理しました。ペットホテルとの比べ方や、料金を抑えるコツも紹介します。',
 '''<div class="summary"><b>結論：</b>ペットシッターの料金は、1回（30〜60分）でおよそ3,000〜5,000円に交通費を足した金額が目安です。比べるときは「1回の料金」だけでなく、頭数の追加、交通費、打ち合わせ料、繁忙期の割増まで含めた<b>合計</b>で比べましょう。</div>
<h2>料金の内訳と目安</h2>
<div class="tbl"><table><tr><th>項目</th><th>目安</th><th>ポイント</th></tr>
<tr><td>基本料金（30〜60分）</td><td>約3,000〜5,000円</td><td>時間が長いほど高くなる</td></tr>
<tr><td>2頭目以降</td><td>約500〜1,500円/頭</td><td>猫の多頭飼いは割安なことが多い</td></tr>
<tr><td>交通費</td><td>実費 or 距離で定額</td><td>近くのシッターほど安い</td></tr>
<tr><td>事前の打ち合わせ</td><td>無料〜数千円</td><td>初回のみが一般的</td></tr>
<tr><td>鍵の預かり</td><td>無料〜数千円</td><td>定期の依頼で鍵を預ける場合</td></tr>
<tr><td>繁忙期の割増</td><td>1回あたり数百〜数千円</td><td>年末年始・GW・お盆</td></tr></table></div>
<p class="note">※一般的な目安です。実際の料金はシッターごとに違います。</p>
<h2>3泊4日の旅行のときの例</h2>
<p>猫1匹で、1日1回の訪問を4日間頼む場合、基本料金4,000円×4回＋交通費で、合計はおよそ1.8〜2.2万円になります。犬で1日2回の訪問が必要な場合は、その倍が目安です。</p>
<h2>ペットホテルとの比べ方</h2>
<p>ペットホテルは1泊あたりの料金で、送り迎えは飼い主さまが行います。ペットシッターは自宅に来てもらうため、送り迎えがなく、ペットが慣れた環境で過ごせます。多頭飼いや、環境の変化が苦手な猫・シニアの子は、シッターのほうが合計の負担が小さくなることがあります。</p>
<h2>料金を抑えるコツ</h2>
<ul><li>近くで活動するシッターを選び、交通費を抑える</li><li>繁忙期を避けるか、早めに予約する</li><li>定期の依頼にして、毎回の打ち合わせ料をなくす</li><li>猫は、体調に問題がなければ1日1回の訪問にする</li></ul>
''')

art('registration','ペットシッターの「動物取扱業の登録番号」とは？安心なシッターの見分け方',
 'ペットシッターは、動物愛護管理法にもとづく第一種動物取扱業（保管）の登録が必要です。登録番号の確認のしかた、標識に書かれていること、安心して頼めるシッターの見分け方を解説します。',
 '''<div class="summary"><b>結論：</b>お金をもらってペットのお世話をするペットシッターは、動物を預からない訪問型でも、<b>第一種動物取扱業（保管）</b>の登録が必要です。依頼する前に、登録番号・登録した自治体・有効期限を確認しましょう。</div>
<h2>第一種動物取扱業とは</h2>
<p>動物の販売・保管・貸出し・訓練・展示などを、事業として行う人や会社は、動物愛護管理法にもとづいて、事業所のある都道府県など（政令指定都市・中核市を含む）の登録を受ける必要があります。ペットシッターは「保管」にあたり、動物や施設を持っていない場合も登録の対象です。</p>
<h2>登録している事業者が守ること</h2>
<ul><li>登録番号などを書いた<b>標識</b>を、事業所やウェブサイトなどに掲示する</li><li>事業所ごとに<b>動物取扱責任者</b>を置く</li><li>登録は<b>5年ごと</b>に更新する</li></ul>
<h2>確認したい項目</h2>
<div class="tbl"><table><tr><th>項目</th><th>見るポイント</th></tr>
<tr><td>登録番号</td><td>標識やウェブサイトに書かれているか</td></tr>
<tr><td>登録した自治体</td><td>東京23区で活動するシッターは、多くが東京都の登録</td></tr>
<tr><td>種別</td><td>「保管」が含まれているか</td></tr>
<tr><td>有効期限</td><td>期限が切れていないか</td></tr>
<tr><td>動物取扱責任者</td><td>名前が書かれているか</td></tr>
<tr><td>保険</td><td>万一のけが・物損に備える賠償責任保険に入っているか</td></tr></table></div>
<h2>{NAME}での確認</h2>
<p>当サービスでは、シッターの登録を受け付ける際に、登録番号・自治体・種別・有効期限・動物取扱責任者と、登録証の写しを確認しています。有効期限が切れたシッターはおつなぎしません。</p>
<p class="note">出典：環境省「第一種動物取扱業者の規制」 https://www.env.go.jp/nature/dobutsu/aigo/1_law/trader.html</p>
'''.replace('{NAME}',NAME))

art('cat-rusuban','猫のお留守番は何日まで大丈夫？ペットシッターを頼むべきケースと準備',
 '猫だけでお留守番させられる日数の目安と、ペットシッターを頼んだほうがよいケース、頼むときの準備をまとめました。旅行や帰省の前にご確認ください。',
 '''<div class="summary"><b>結論：</b>健康な成猫でも、ごはん・お水・トイレの状態を考えると、猫だけでのお留守番は<b>1泊2日まで</b>を目安にする方が多いです。2泊以上、または子猫・シニア猫・持病のある猫は、ペットシッターに毎日見てもらうと安心です。</div>
<h2>シッターを頼んだほうがよいケース</h2>
<ul><li>2泊以上家を空ける</li><li>子猫、シニア猫、持病やお薬のある猫</li><li>多頭飼いで、ごはんの取り合いがある</li><li>夏・冬で、エアコンが止まると危ない時期</li><li>トイレが汚れていると我慢してしまう猫</li></ul>
<h2>ペットホテルよりシッターが向いている理由</h2>
<p>猫は環境の変化に敏感で、移動やほかの動物の気配がストレスになることがあります。いつもの家で過ごせるシッターのほうが、落ち着いて過ごせる猫が多いです。</p>
<h2>頼むときの準備</h2>
<ol class="steps"><li>ごはん・おやつ・お薬の量と保管場所を書き出す</li><li>トイレの砂とゴミの捨て方を決める</li><li>隠れやすい場所を伝えておく（姿が見えないときの確認のため）</li><li>かかりつけの動物病院と緊急連絡先を伝える</li><li>エアコンの設定と、窓・ドアの開け閉めのルールを決める</li></ol>
''')

art('senior','老犬・老猫の介護はペットシッターに頼める？できること・できないこと',
 'シニア犬・シニア猫のお世話をペットシッターに頼むときに、できること・できないこと、頼み方のポイントをまとめました。仕事や入院でお世話が難しいときの参考にしてください。',
 '''<div class="summary"><b>結論：</b>食事の介助、トイレのお世話、体位変換、様子の見守りなどは、ペットシッターに頼めることが多いです。注射や点滴などの<b>医療行為は獣医師の仕事</b>なので、シッターには頼めません。お薬は、獣医師の指示がある飲み薬などに限り、シッターと相談して決めましょう。</div>
<h2>頼めることが多いこと</h2>
<ul><li>食事・水分補給の介助（ふやかしたフード、流動食など）</li><li>おむつ交換、トイレの補助</li><li>寝たきりの子の体位変換、床ずれの予防</li><li>短いお散歩、歩行の補助</li><li>獣医師の指示がある飲み薬の投与（シッターによる）</li><li>様子の記録と、飼い主さまへの報告</li></ul>
<h2>頼めないこと</h2>
<ul><li>注射・点滴・皮下輸液などの医療行為</li><li>診断や、お薬の量の判断</li></ul>
<h2>頼み方のポイント</h2>
<ol class="steps"><li>かかりつけの獣医師に、お世話の内容と注意点を確認しておく</li><li>シニア期のお世話の経験があるシッターを選ぶ</li><li>急に具合が悪くなったときの連絡の順番と、病院に連れて行くかどうかを決めておく</li><li>同じシッターに定期的に来てもらい、普段の様子を知ってもらう</li></ol>
''')

art('first-meeting','ペットシッターの事前打ち合わせ（顔合わせ）で確認すること｜鍵の預け方も',
 'ペットシッターに初めて頼むときの事前打ち合わせで確認すること、鍵の預け方・返し方、当日の報告のもらい方をチェックリストにまとめました。',
 '''<div class="summary"><b>結論：</b>初めてのシッターには、お世話の前に<b>ご自宅で打ち合わせ</b>をしてもらいましょう。ペットとの相性を見るだけでなく、お世話の手順・鍵・緊急時の対応を決めておくことで、当日のトラブルを防げます。</div>
<h2>打ち合わせで確認すること</h2>
<ul><li>ごはん・おやつ・お薬の量と時間</li><li>トイレの片付け方、ゴミの出し方</li><li>お散歩のコース・時間、苦手なもの</li><li>エアコン・照明・カーテンの扱い</li><li>入ってはいけない部屋</li><li>かかりつけの動物病院、緊急連絡先</li><li>報告のしかた（写真・動画・メッセージ）</li><li>キャンセルの規定と、料金の支払い方法</li></ul>
<h2>鍵の預け方</h2>
<ul><li>打ち合わせのときに手渡しし、<b>預かり証</b>をもらう</li><li>返してもらう方法（最終日にポストへ、など）を決める</li><li>定期の依頼で鍵を預けたままにする場合は、保管方法を確認する</li></ul>
<h2>契約の前に確認すること</h2>
<p>第一種動物取扱業（保管）の登録番号、賠償責任保険の加入、料金とキャンセル規定を、書面かメッセージで確認しておきましょう。</p>
''')

art('hotel-vs-sitter','ペットシッターとペットホテルの違い｜どっちがいい？選び方の目安',
 'ペットシッターとペットホテルの違いを、料金・ペットの負担・送り迎え・向いているケースで比べました。旅行や出張の前に、どちらを選ぶか迷っている方向けです。',
 '''<div class="summary"><b>結論：</b>猫、シニアの子、多頭飼い、環境の変化が苦手な子は<b>ペットシッター</b>、人や動物に慣れていて、長い時間そばに人がいてほしい子は<b>ペットホテル</b>が向いていることが多いです。</div>
<div class="tbl"><table><tr><th></th><th>ペットシッター</th><th>ペットホテル</th></tr>
<tr><th>過ごす場所</th><td>いつもの自宅</td><td>ホテルの部屋・ケージ</td></tr>
<tr><th>送り迎え</th><td>不要</td><td>飼い主さまが行う</td></tr>
<tr><th>人がいる時間</th><td>訪問の30〜60分</td><td>営業時間中はスタッフがいる</td></tr>
<tr><th>多頭飼い</th><td>割安になりやすい</td><td>頭数分かかる</td></tr>
<tr><th>向いている子</th><td>猫、シニア、多頭、環境変化が苦手な子</td><td>人なつこい犬、長時間の見守りが必要な子</td></tr></table></div>
<h2>迷ったときの考え方</h2>
<ul><li>移動や知らない場所でストレスを感じやすい → シッター</li><li>1日に何度も様子を見る必要がある → ホテルか、シッターに1日2〜3回訪問してもらう</li><li>鍵を他人に預けたくない → ホテル</li></ul>
''')

art('dog-rusuban','犬のお留守番は何時間まで？旅行・出張で家を空けるときの預け方',
 '犬を家に残して出かけるとき、何時間までなら大丈夫なのか。留守番の考え方、泊まりがけのときの選択肢、ペットシッターに頼むときの準備を、犬の年齢や性格別に整理しました。',
 '''<div class="summary"><b>結論：</b>犬のお留守番の「何時間まで」は、年齢・体調・排泄の習慣で大きく違い、一律の正解はありません。ただし、泊まりがけで家を空ける場合は、<b>排泄・食事・散歩のために、人が訪問するか、預けるか</b>を決めておく必要があります。</div>
<h2>留守番の長さを考えるポイント</h2>
<div class="tbl"><table><tr><th>状態</th><th>考え方</th></tr>
<tr><th>子犬</th><td>排泄の間隔が短く、こまめな世話が必要。長時間は避ける</td></tr>
<tr><th>成犬</th><td>個体差が大きい。日常の留守番に慣れていても、泊まりは別の話</td></tr>
<tr><th>老犬・持病あり</th><td>排泄・体調の見守りが欠かせない。短い間隔での確認が望ましい</td></tr>
<tr><th>分離不安がある</th><td>長い留守番は、吠え・破壊・体調不良につながることがある</td></tr></table></div>
<h2>泊まりがけの選択肢</h2>
<ul><li><b>ペットシッター：</b>自宅に来てもらい、食事・水・排泄の処理・散歩・遊びを任せる。環境が変わらない</li><li><b>ペットホテル・預かり：</b>送り迎えが必要。環境が変わるので、慣れが必要な子もいる</li><li><b>家族・友人に頼む：</b>気心は知れているが、緊急時の対応や、頼む側の負担も考える</li></ul>
<p>どれが向いているかは、<a href="/guide/hotel-vs-sitter/">ペットシッターとペットホテルの違い</a>も参考にしてください。</p>
<h2>留守番前に準備すること</h2>
<ol class="steps"><li>水を複数か所に置き、室温を一定に保つ（夏・冬は特に）</li><li>誤飲しそうな物、コード、薬、食品を片付ける</li><li>かかりつけの動物病院の連絡先を、見える場所に貼る</li><li>ペットシッターを頼む場合は、事前の打ち合わせで、散歩のルート・食事の量・好き嫌いを伝える（<a href="/guide/first-meeting/">事前打ち合わせで確認すること</a>）</li></ol>
<h2>頼むときの料金の考え方</h2>
<p>犬は1日に複数回の訪問が必要になることがあり、猫より費用が増えやすくなります。目安は<a href="/guide/price/">ペットシッターの料金相場</a>にまとめています。</p>
''')

art('small-animal-rusuban','うさぎ・ハムスター・小鳥の旅行中の預け方｜小動物のお留守番の注意',
 'うさぎ、ハムスター、小鳥などの小動物を、旅行や出張で預けるときの考え方を整理しました。留守番のリスク、ペットシッターに頼めるか、事前に確認することを解説します。',
 '''<div class="summary"><b>結論：</b>小動物は、体が小さく体調の変化が急に出ることがあるため、旅行中も<b>毎日、人が様子を見られる環境</b>が安心です。自動給餌器や水だけに頼らず、訪問や預かりを検討してください。</div>
<h2>小動物のお留守番で心配なこと</h2>
<ul><li><b>温度管理：</b>夏の暑さ、冬の寒さに弱い種類が多い。エアコンの故障や停電のリスクも</li><li><b>食事・水の不足：</b>給水ボトルの故障や、餌の食べ残し・食べ過ぎ</li><li><b>体調の急変：</b>食欲や排泄の変化は、早く気づくことが大切</li><li><b>脱走・事故：</b>ケージの隙間や、誤飲しやすい物</li></ul>
<h2>預け方の選択肢</h2>
<div class="tbl"><table><tr><th>方法</th><th>特徴</th><th>注意点</th></tr>
<tr><th>ペットシッターの訪問</th><td>いつもの環境で、世話と体調の確認をしてもらう</td><td>小動物への対応経験があるかを事前に確認</td></tr>
<tr><th>動物病院・ペットショップの預かり</th><td>専門のスタッフがいる場合がある</td><td>受け入れる動物の種類・期間は施設による。連れて行く負担もある</td></tr>
<tr><th>家族・友人</th><td>気軽に頼める</td><td>飼育の知識が必要。緊急時の連絡先を残す</td></tr></table></div>
<h2>シッターに頼むときに伝えること</h2>
<ol class="steps"><li>種類・年齢・持病、普段の食事の量・種類</li><li>ケージの掃除の手順と、使う道具の場所</li><li>温度・湿度の管理の方法（エアコンの設定など）</li><li>かかりつけの動物病院と、緊急時の連絡先</li></ol>
<p class="note">小動物（エキゾチックアニマル）は、種類によって必要な飼育環境が大きく違います。対応できるシッターは限られることがあるため、依頼時に、種類と希望を詳しくお伝えください。</p>
<p>シッターの選び方は<a href="/guide/registration/">動物取扱業の登録番号とは？</a>、打ち合わせの内容は<a href="/guide/first-meeting/">事前打ち合わせで確認すること</a>をご覧ください。</p>
''')

art('travel-pet-checklist','旅行前のペット準備チェックリスト｜シッターを頼む前に整理すること',
 '旅行や出張でペットを残すときに、シッターに頼む前に準備したいことをチェックリストにまとめました。食事・健康情報・鍵・緊急連絡先・留守中の環境の整え方まで、順に確認できます。',
 '''<div class="summary"><b>結論：</b>旅行前の準備は、<b>「ペットの情報」「家の情報」「緊急時の連絡先」</b>の3つを書面（メモ）にまとめておくと、シッターへの引き継ぎがスムーズで、留守中の不安も減ります。</div>
<h2>ペットの情報</h2>
<ul><li>名前・年齢・性格（人見知り、苦手な音や場所）</li><li>食事の種類・量・回数・食べない時の様子</li><li>持病・投薬の方法とタイミング</li><li>ワクチン接種・予防薬の状況（接種証明書を用意できると安心）</li><li>排泄の場所・頻度・普段と違うときのサイン</li></ul>
<h2>家の情報</h2>
<ul><li>玄関・鍵の扱い（預ける方法を事前に決める）</li><li>餌・おやつ・トイレ用品・掃除道具の場所</li><li>入ってほしくない部屋、触れてほしくない物</li><li>ごみの出し方、洗濯物の扱い（依頼の範囲を決める）</li><li>エアコンの設定、カーテンの開閉</li></ul>
<h2>緊急時の連絡先</h2>
<ul><li>飼い主さま本人の連絡先と、連絡がつかない場合の代理の人</li><li>かかりつけの動物病院（名前・電話・診察時間）と、夜間の対応先</li><li>体調急変時の対応の希望（連れて行ってよいか、費用はどうするか）</li></ul>
<h2>依頼前の確認</h2>
<ol class="steps"><li>日程（行き帰りの時間）を決める</li><li>訪問の回数・時間を決める</li><li>事前の顔合わせの日を決める（<a href="/guide/first-meeting/">事前打ち合わせで確認すること</a>）</li><li>料金の総額（交通費・追加料金・繁忙期の割増）を確認する（<a href="/guide/price/">料金相場</a>）</li><li>シッターの登録番号を確認する（<a href="/guide/registration/">安心なシッターの見分け方</a>）</li></ol>
<p>繁忙期は早めに予約が埋まることがあります。日程が決まったら、できるだけ早めにご相談ください。</p>
''')

art('sitter-trouble-prevention','ペットシッターのトラブルを防ぐには｜依頼前・当日・終了後の確認',
 'ペットシッターを頼むときに起こりやすいトラブルと、その防ぎ方を整理しました。鍵の預け方、料金・キャンセルの取り決め、連絡方法、報告の受け取り方など、依頼前に確認したいことをまとめています。',
 '''<div class="summary"><b>結論：</b>トラブルの多くは、<b>依頼前の取り決めがあいまい</b>なことから起きます。料金・訪問内容・緊急時の対応・キャンセル・鍵の扱いを、書面かメッセージで残しておくと、後から確認できて安心です。</div>
<h2>起こりやすいトラブルの例</h2>
<div class="tbl"><table><tr><th>場面</th><th>よくある行き違い</th><th>防ぐ方法</th></tr>
<tr><th>料金</th><td>交通費・追加料金・割増が後から分かった</td><td>総額と内訳を、事前に書面で確認する</td></tr>
<tr><th>訪問内容</th><td>散歩や掃除など、頼んだつもりの内容が含まれていなかった</td><td>依頼する内容をメモにして共有する</td></tr>
<tr><th>体調急変</th><td>病院に連れて行く判断、費用で意見が分かれた</td><td>対応の希望と、費用負担を事前に決める</td></tr>
<tr><th>キャンセル</th><td>直前の変更で料金を請求された</td><td>キャンセルの条件を、依頼前に確認する</td></tr>
<tr><th>鍵・室内</th><td>鍵の保管・返却の方法が不安</td><td>預け方・返し方・記録を決めておく</td></tr></table></div>
<h2>依頼前に確認したいこと</h2>
<ul><li>第一種動物取扱業（保管）の登録番号と有効期限（<a href="/guide/registration/">登録番号とは？</a>）</li><li>賠償責任保険に加入しているか</li><li>訪問ごとの報告（写真・メッセージ）の有無と方法</li><li>緊急時の連絡の流れ</li></ul>
<h2>当日・終了後</h2>
<ol class="steps"><li>訪問のたびの報告を確認し、気になる点はすぐ伝える</li><li>帰宅後、ペットの様子と部屋の状態を確認する</li><li>気になる点があれば、早めにシッターに連絡する</li><li>料金のお支払い・鍵の返却を確認する</li></ol>
<p class="note">当サイトは、飼い主さまとシッターの間の契約・お支払いには関与しません。取り決めは、飼い主さまとシッターの間で確認してください。</p>
<p>打ち合わせの進め方は<a href="/guide/first-meeting/">事前打ち合わせで確認すること</a>もご覧ください。</p>
''')

art('pet-emergency-rusuban','留守中にペットの体調が急変したら｜依頼前に決めておきたい緊急時の対応',
 'ペットの留守中に体調が急変した場合に備えて、依頼前に決めておきたいことを整理しました。かかりつけ病院の連絡先、費用の負担、連れて行く判断の基準、シッターへの伝え方を解説します。',
 '''<div class="summary"><b>結論：</b>留守中の急変に備えるには、<b>「誰が判断するか」「どの病院へ行くか」「費用はどうするか」</b>を、出発前に決めてシッターに伝えておくことが大切です。連絡がつかない時間があっても、動けるようにしておきましょう。</div>
<h2>出発前に決めておくこと</h2>
<ul><li><b>判断者：</b>飼い主さま本人に連絡がつかない場合に、代わりに判断する人</li><li><b>病院：</b>かかりつけの動物病院の名前・電話・診察時間。夜間・休日の対応先も調べておく</li><li><b>移動手段：</b>シッターが連れて行く場合の方法（タクシー、シッターの車など）と費用</li><li><b>費用：</b>診察・治療費の上限と、立て替えの有無、精算の方法</li><li><b>希望：</b>どこまで治療を希望するか（高齢のペットなど、事前に考えを伝える）</li></ul>
<h2>シッターに渡しておく情報</h2>
<ol class="steps"><li>持病・アレルギー・服用中の薬</li><li>ワクチン・予防の記録</li><li>普段の食欲・排泄・様子（変化に気づくため）</li><li>病院の診察券と、飼い主さまの同意が分かるメモ</li></ol>
<h2>急変のサインの例</h2>
<p>ぐったりして動かない、呼吸が荒い、嘔吐・下痢を繰り返す、食べ物や水を受けつけない、けいれんなどは、早めに動物病院へ相談が必要な場合があります。判断に迷うときは、かかりつけの病院に電話で相談してもらうよう、伝えておくと安心です。</p>
<p class="note">当サイトや、シッターは、診断や治療の判断をする立場ではありません。体調に不安のあるペットは、事前にかかりつけの獣医師にも、旅行中の過ごし方を相談してください。</p>
<p>高齢のペットのシッターについては<a href="/guide/senior/">老犬・老猫の介護はペットシッターに頼める？</a>、準備の全体は<a href="/guide/travel-pet-checklist/">旅行前のペット準備チェックリスト</a>もご覧ください。</p>
''')

art('nenmatsu-nenshi-azukeru','年末年始・お正月のペットの預け方｜早めの予約と、帰省・旅行前の準備',
 '年末年始に帰省や旅行でペットを残すときの預け方を、ペットシッター・ペットホテル・家族や友人への依頼の比較、予約の時期、準備のポイントとあわせて整理しました。',
 '''<div class="summary"><b>結論：</b>年末年始は、ペットシッターもペットホテルも予約が早く埋まりやすい時期です。日程が決まったら、できるだけ早めに依頼先を決め、初めての場合は顔合わせの日も確保しておくと安心です。</div>
<h2>預け方の選択肢</h2>
<table><colgroup><col style="width:24%"><col style="width:40%"><col style="width:36%"></colgroup>
<tr><th>方法</th><th>特徴</th><th>向いているペット</th></tr>
<tr><td>ペットシッター</td><td>おうちで世話を受けられ、環境が変わらない</td><td>環境の変化が苦手な子、猫、高齢の子</td></tr>
<tr><td>ペットホテル</td><td>施設に預ける。送り迎えが必要</td><td>人や他の動物に慣れている子</td></tr>
<tr><td>家族・友人</td><td>費用を抑えやすい。お願いできる人がいる場合</td><td>相手の家やペットの扱いに慣れている子</td></tr></table>
<p>違いの詳しい比べ方は<a href="/guide/hotel-vs-sitter/">ペットシッターとペットホテルの違い</a>で解説しています。</p>
<h2>予約の時期の目安</h2>
<ul><li>年末年始は希望が集中しやすいため、日程が決まったらすぐに相談する</li><li>初めて頼む場合は、顔合わせの日を、出発の少し前に確保する</li><li>料金は、繁忙期に変わる場合があるため、見積もりで確認する</li></ul>
<h2>出発前の準備</h2>
<ol class="steps"><li>ペットの情報（食事・持病・性格）をメモにまとめる（<a href="/guide/travel-pet-checklist/">旅行前のペット準備チェックリスト</a>）</li><li>かかりつけの動物病院の休診日を確認し、緊急時の対応先を決める（<a href="/guide/pet-emergency-rusuban/">留守中の体調急変への備え</a>）</li><li>食事や備品は、日数より多めに用意する</li><li>顔合わせで、鍵の預け方や訪問の時間帯を決める（<a href="/guide/first-meeting/">事前打ち合わせで確認すること</a>）</li></ol>
<h2>注意したいこと</h2>
<p>年末年始は動物病院が休みになることが多く、夜間・休日に診てもらえる病院の連絡先を調べておくことが大切です。シッターの登録の確認は、<a href="/guide/registration/">動物取扱業の登録番号</a>をご覧ください。</p>
''')

art('cat-gohan-mizu-rusuban','猫の留守番中のごはん・水・トイレはどうする？自動給餌器とシッターの使い分け',
 '猫が留守番をするときのごはん・水・トイレの準備と、自動給餌器や自動給水器を使う場合の注意点、ペットシッターに頼むほうがよいケースを整理しました。',
 '''<div class="summary"><b>結論：</b>猫の留守番では、ごはん・水・トイレを「多めに置く」だけでは不安が残ります。1泊程度ならまだしも、2泊以上や、子猫・高齢猫・持病のある子は、毎日様子を見られるシッターの訪問のほうが安心です。</div>
<h2>ごはん・水・トイレの準備</h2>
<ul><li><b>ごはん</b>：自動給餌器は、機械の故障や詰まりで出なくなることがある。出発前に動作を確かめておく</li><li><b>水</b>：器を複数置き、自動給水器も併用すると安心</li><li><b>トイレ</b>：数を増やし、砂を多めに入れる。汚れていると、使わなくなる猫もいる</li></ul>
<h2>機械に頼るときの注意</h2>
<p>自動給餌器は便利ですが、停電、電池切れ、フードの詰まり、猫が倒す、といったトラブルも起こりえます。長い留守番では、機械だけに任せず、<b>誰かが様子を見に来る日</b>を作っておくことをおすすめします。</p>
<h2>日数とお世話の目安</h2>
<table><colgroup><col style="width:24%"><col style="width:76%"></colgroup>
<tr><th>日数</th><th>考え方</th></tr>
<tr><td>日帰り〜1泊</td><td>元気な成猫なら、準備次第で留守番が可能な場合もある</td></tr>
<tr><td>2泊以上</td><td>毎日の様子確認・トイレ掃除ができる人を頼む</td></tr>
<tr><td>子猫・高齢猫・持病あり</td><td>短い日数でも、シッターの訪問や預け先を検討</td></tr></table>
<p>日数ごとの詳しい考え方は<a href="/guide/cat-rusuban/">猫のお留守番は何日まで大丈夫？</a>、高齢の子は<a href="/guide/senior/">老犬・老猫の介護はペットシッターに頼める？</a>をご覧ください。</p>
<h2>シッターに頼むときの伝え方</h2>
<p>食事の量・種類、食べないときの様子、トイレの場所、隠れる場所などをメモにまとめておくと、引き継ぎがスムーズです。<a href="/guide/travel-pet-checklist/">旅行前のペット準備チェックリスト</a>も参考にしてください。</p>
''')

art('tatou-gai-sitter','犬や猫を複数飼っているとき、ペットシッターはどう頼む？多頭飼いの依頼のコツ',
 '多頭飼いのご家庭がペットシッターを頼むときの、訪問時間の考え方、料金の確認点、性格や相性の伝え方、事前の顔合わせで確認することを整理しました。',
 '''<div class="summary"><b>結論：</b>多頭飼いでは、頭数が増えるほどお世話の時間が長くなるため、訪問の時間と追加料金の決まり方を、依頼前に確認しておくことが大切です。ペット同士の相性や、それぞれの性格・食事の違いも、事前にシッターへ伝えておきます。</div>
<h2>多頭飼いで確認したいこと</h2>
<ul><li>頭数による料金の変わり方（追加料金があるか、時間の延長か）</li><li>1回の訪問時間の中で、全員のお世話ができるか</li><li>ごはんの種類や量が、頭ごとに違う場合の伝え方</li><li>ケンカや、食べ物の取り合いの有無</li></ul>
<h2>事前に伝えておくこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>内容の例</th></tr>
<tr><td>性格</td><td>人見知り、噛みやすい、逃げやすい</td></tr>
<tr><td>相性</td><td>仲がよい組み合わせ、離しておく組み合わせ</td></tr>
<tr><td>食事</td><td>頭ごとの食事、療法食、早食いの子</td></tr>
<tr><td>健康</td><td>持病、投薬、苦手な処置</td></tr></table>
<h2>顔合わせで見てもらうこと</h2>
<p>多頭の場合は、顔合わせで、<b>全員の様子を実際に見てもらう</b>ことが重要です。誰がどこで過ごすか、ごはんの場所、ケージの扱いなどを確認します。詳しくは<a href="/guide/first-meeting/">事前打ち合わせで確認すること</a>をご覧ください。</p>
<h2>料金の見方</h2>
<p>料金は、頭数・時間・訪問回数で変わります。一般的な考え方は<a href="/guide/price/">ペットシッターの料金相場</a>にまとめています。見積もりで、追加料金の条件を確認してください。</p>
<h2>トラブルを防ぐために</h2>
<p>依頼前・当日・終了後の確認は、<a href="/guide/sitter-trouble-prevention/">ペットシッターのトラブルを防ぐには</a>もご覧ください。</p>
''')

art('dog-sanpo-daiko','犬の散歩代行はペットシッターに頼める？仕事の日・留守の日の使い方',
 '犬の散歩を、ペットシッターに頼む場合の内容、頼めること・頼みにくいこと、頻度と時間の決め方、依頼前に確認したいことを解説します。',
 '''<div class="summary"><b>結論：</b>犬の散歩は、ペットシッターに「訪問してお世話をする中の一つ」として頼めることが多いです。ただし、犬の性格や体力、散歩のコース・ルールによっては、対応できないこともあるため、事前に条件を伝えて確認します。</div>
<h2>頼める場面</h2>
<ul><li>仕事で、日中に散歩の時間が取れない日</li><li>出張・旅行中の、毎日の散歩</li><li>体調や、けがで、飼い主さまが散歩に出られないとき</li></ul>
<h2>事前に確認しておきたいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>確認内容</th></tr>
<tr><td>犬の性格</td><td>引っ張り、他の犬や人への反応、拾い食い</td></tr>
<tr><td>コース・時間</td><td>いつものコース、避けたい場所、散歩の長さ</td></tr>
<tr><td>持ち物</td><td>リード・ハーネス・ふん処理の用品</td></tr>
<tr><td>天候</td><td>雨や猛暑・極寒の日の扱い（短くする・中止する）</td></tr></table>
<h2>頼みにくいケース</h2>
<ul><li>大型で力が強く、引っ張りのある犬は、対応できるシッターが限られることがある</li><li>他の犬に強く反応する場合は、事前の相談が必要</li><li>持病や高齢で、散歩の負担に配慮が必要な場合は、獣医師の指示を共有する</li></ul>
<h2>料金と依頼の流れ</h2>
<p>1回の時間と、訪問回数で料金が変わります。<a href="/guide/price/">ペットシッターの料金相場</a>をご覧ください。初めての場合は、<a href="/guide/first-meeting/">顔合わせ</a>で、犬との相性や、リードの扱いを確認することをおすすめします。留守番の考え方は<a href="/guide/dog-rusuban/">犬のお留守番は何時間まで？</a>もあわせてご覧ください。</p>
''')

art('hizuke-ippaku-rusuban','日帰り・1泊のお出かけ、ペットの留守番はどうする？短い外出の備え方',
 '日帰りや1泊の外出で、犬・猫を留守番させるときの考え方、準備と注意点、シッターに頼むほうがよいケース、頼み方の流れを整理しました。',
 '''<div class="summary"><b>結論：</b>日帰りや1泊程度の外出でも、ペットの年齢・健康・性格によって、留守番が難しいことがあります。元気な成猫や成犬なら準備次第で対応できる場合もありますが、子犬・子猫・高齢の子・持病のある子は、短くても人の目が必要です。</div>
<h2>留守番を考えるときの目安</h2>
<table><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<tr><th>ペット</th><th>考え方</th></tr>
<tr><td>元気な成猫</td><td>水・トイレ・ごはんを整えれば、日帰り〜1泊は可能な場合もある</td></tr>
<tr><td>犬（成犬）</td><td>トイレ・散歩の間隔に注意。長い時間は避ける</td></tr>
<tr><td>子犬・子猫</td><td>短時間でも、世話が必要。長く空けない</td></tr>
<tr><td>高齢・持病あり</td><td>体調の急変に備え、人が様子を見られる体制を</td></tr></table>
<h2>出かける前の備え</h2>
<ul><li>室温（夏の暑さ、冬の寒さ）を整える。エアコンの設定を確認する</li><li>水を複数用意し、こぼれにくい器にする</li><li>誤飲の危険のある物、コードや薬を片付ける</li><li>緊急時の連絡先を、見える所に貼る</li></ul>
<h2>シッターに頼むとき</h2>
<p>1回だけの訪問から頼めるシッターもあります。初めての場合は、顔合わせの時間も必要です。頼むまでの流れは<a href="/guide/first-meeting/">事前打ち合わせで確認すること</a>、犬・猫の考え方は<a href="/guide/dog-rusuban/">犬のお留守番</a>・<a href="/guide/cat-rusuban/">猫のお留守番</a>をご覧ください。</p>
<p>急な体調不良への備えは<a href="/guide/pet-emergency-rusuban/">留守中にペットの体調が急変したら</a>にまとめています。</p>
''')

art('rabbit-bird-sitter','うさぎ・小鳥のお世話はシッターに頼める？留守中の温度・食事・ケージの注意',
 'うさぎや小鳥など小動物を留守番させるときの注意点、シッターに頼める内容、温度管理や食事、ケージまわりの伝え方、依頼前の確認点を整理しました。',
 '''<div class="summary"><b>結論：</b>うさぎや小鳥は、<b>温度・食事・ケージの清潔</b>が体調に直結するため、数日の留守でも、人が毎日様子を見るほうが安心です。動物ごとに必要な世話が違うので、シッターには、種類ごとの習慣を、事前に具体的に伝えましょう。</div>
<h2>留守中に気をつけたいこと</h2>
<table><colgroup><col style="width:24%"><col style="width:76%"></colgroup>
<tr><th>項目</th><th>注意点</th></tr>
<tr><td>温度</td><td>暑さ・寒さに弱い。エアコンの設定や、日当たりを確認する</td></tr>
<tr><td>食事</td><td>牧草・ペレット・水など、量と回数を決めておく。食べない様子は体調不良のサイン</td></tr>
<tr><td>ケージ</td><td>排せつ物の掃除、床材の交換、脱走防止の確認</td></tr>
<tr><td>放鳥・運動</td><td>必要な場合は、安全な方法と時間を伝える</td></tr></table>
<h2>シッターに伝えること</h2>
<ol class="steps"><li>種類・年齢・性格（人に慣れているか）</li><li>食事の内容・量・与える時間</li><li>かかりつけの動物病院（エキゾチックアニマルに対応しているか）</li><li>触れ方・出し方など、してほしくないこと</li></ol>
<h2>依頼前の確認</h2>
<ul><li>小動物の世話の経験があるシッターか</li><li>緊急時の連絡と、病院への連れて行き方</li><li>訪問の頻度と、1回の時間</li></ul>
<p>同じ小動物の留守番は<a href="/guide/small-animal-rusuban/">うさぎ・ハムスター・小鳥の旅行中の預け方</a>でも解説しています。依頼前の準備は<a href="/guide/travel-pet-checklist/">旅行前のペット準備チェックリスト</a>、登録の確認は<a href="/guide/registration/">動物取扱業の登録番号</a>をご覧ください。</p>
''')

art('sitter-price-hikaku','ペットシッターの料金の比べ方｜1回の料金・追加料金・キャンセル料の見方',
 'ペットシッターの料金を比べるときに確認したい、基本料金・時間・追加料金・交通費・キャンセル料の見方と、見積もりで確認したいことを整理しました。',
 '''<div class="summary"><b>結論：</b>ペットシッターの料金は、<b>基本料金だけでなく、時間・頭数・交通費・追加料金・キャンセル料</b>を含めた総額で比べると、見落としが減ります。見積もりでは、何が料金に含まれているかを書面で確認しましょう。</div>
<h2>料金が変わる主な要素</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>要素</th><th>内容</th></tr>
<tr><td>訪問時間</td><td>1回の長さ（30分・60分など）</td></tr>
<tr><td>訪問回数</td><td>1日に何回行くか、泊まりの有無</td></tr>
<tr><td>頭数</td><td>2頭目以降の追加料金の有無</td></tr>
<tr><td>交通費</td><td>距離やエリアによる加算</td></tr>
<tr><td>時期</td><td>年末年始など繁忙期の料金</td></tr>
<tr><td>追加のお世話</td><td>散歩、投薬、掃除、洗濯など</td></tr></table>
<h2>見積もりで確認すること</h2>
<ol class="steps"><li>基本料金に含まれる内容と、含まれない内容</li><li>追加料金が出る条件（延長、頭数、投薬など）</li><li>キャンセル料の条件と期限</li><li>支払いの方法とタイミング</li></ol>
<h2>比べるときの視点</h2>
<ul><li>総額（日数×回数＋追加分＋交通費）で比べる</li><li>登録番号や保険など、安心の条件も含めて見る（<a href="/guide/registration/">動物取扱業の登録番号</a>）</li><li>顔合わせで、相性と説明の丁寧さも確認する</li></ul>
<p>料金の一般的な考え方は<a href="/guide/price/">ペットシッターの料金相場</a>、ホテルとの違いは<a href="/guide/hotel-vs-sitter/">ペットシッターとペットホテルの違い</a>をご覧ください。</p>
''')

art('shiba-kobata-inu-sitter','犬種・性格別のシッター依頼のコツ｜怖がり・やんちゃ・大型犬のときに伝えること',
 '怖がりな犬、やんちゃな犬、大型犬など、性格や体格に合わせてシッターへ伝えたいこと、顔合わせで確認すること、トラブルを防ぐ工夫を整理しました。',
 '''<div class="summary"><b>結論：</b>犬の性格や体格によって、シッターに伝えるべきことは変わります。<b>「怖がる場面」「興奮しやすい場面」「力の強さ」</b>を、事前の顔合わせでしっかり共有すると、お世話が安全で、犬も落ち着いて過ごせます。</div>
<h2>タイプ別に伝えたいこと</h2>
<table><colgroup><col style="width:24%"><col style="width:76%"></colgroup>
<tr><th>タイプ</th><th>伝えたいこと</th></tr>
<tr><td>怖がり・人見知り</td><td>苦手な音・動作、距離の取り方、落ち着く場所。無理に触らない</td></tr>
<tr><td>やんちゃ・興奮しやすい</td><td>吠え・飛びつきの場面、玄関での出入りの注意</td></tr>
<tr><td>大型犬</td><td>力の強さ、引っ張りの癖、散歩のコースと注意点</td></tr>
<tr><td>噛み癖がある</td><td>噛む場面と、避けたい接し方。事前に伝える</td></tr></table>
<h2>顔合わせで確認すること</h2>
<ol class="steps"><li>犬がシッターに慣れる様子（距離・におい・おやつ）</li><li>リード・ハーネス・首輪の扱い方</li><li>玄関・鍵・脱走防止の手順</li><li>体調の変化や、困ったときの連絡方法</li></ol>
<h2>トラブルを防ぐ工夫</h2>
<ul><li>玄関の二重扉や、ゲートで脱走を防ぐ</li><li>慣れるまで、短い訪問から始める</li><li>気になったことは、記録（写真・メモ）で共有してもらう</li></ul>
<p>顔合わせの流れは<a href="/guide/first-meeting/">事前打ち合わせで確認すること</a>、散歩を頼む場合は<a href="/guide/dog-sanpo-daiko/">犬の散歩代行</a>、トラブル予防は<a href="/guide/sitter-trouble-prevention/">ペットシッターのトラブルを防ぐには</a>をご覧ください。</p>
''')

art('pet-kusuri-toyaku','持病・投薬があるペットのシッター依頼｜薬の渡し方と、できる範囲の確認',
 '持病や投薬が必要なペットをシッターに頼むときに、伝えるべきこと、できる範囲とできない範囲、獣医師への確認、緊急時の備えを整理しました。',
 '''<div class="summary"><b>結論：</b>持病や投薬があるペットは、シッターに<b>薬の種類・量・時間・与え方</b>を書面で伝え、できる範囲を事前に確認しておくことが大切です。医療行為にあたる内容は、シッターでは対応できないことがあるため、かかりつけの獣医師にも相談しましょう。</div>
<h2>シッターに伝えること</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>内容</th></tr>
<tr><td>病名・症状</td><td>現在の状態と、悪化のサイン</td></tr>
<tr><td>薬</td><td>名前、量、与える時間、与え方（食事に混ぜるなど）</td></tr>
<tr><td>食事</td><td>療法食、与えてはいけない物</td></tr>
<tr><td>緊急時</td><td>かかりつけの病院、夜間の対応先、連れて行ってよいか</td></tr></table>
<h2>シッターができる範囲の確認</h2>
<ul><li>飲み薬・目薬など、一般的な投薬は対応できるか</li><li>注射や皮下点滴など、医療的な処置は、獣医師の指導のもとで、可能かを確認</li><li>無理にできないことは、病院での預かりも検討する</li></ul>
<h2>事前の準備</h2>
<ol class="steps"><li>かかりつけの獣医師に、留守中の過ごし方を相談する</li><li>薬は、日数分より多めに用意して、わかる場所に置く</li><li>投薬の手順を、メモや写真で残す</li><li>顔合わせで、実際に与え方を見てもらう</li></ol>
<p>高齢の子は<a href="/guide/senior/">老犬・老猫の介護はペットシッターに頼める？</a>、体調が急変したときの備えは<a href="/guide/pet-emergency-rusuban/">留守中にペットの体調が急変したら</a>をご覧ください。</p>
<p class="note">医療の判断は、獣医師にご相談ください。</p>
''')

art('shucchou-kaerari-sitter','出張・帰省で何泊もペットを残すときのシッター依頼｜日数別の考え方',
 '出張や帰省で数日〜1週間ほどペットを残す場合の、日数別のお世話の考え方、訪問回数、泊まりのシッターとの違い、依頼の流れを整理しました。',
 '''<div class="summary"><b>結論：</b>数日以上の留守では、<b>1日1回〜2回の訪問か、泊まりでのお世話か</b>を、ペットの年齢・性格・健康状態で決めます。日数が長くなるほど、見守りの頻度と、緊急時の連絡体制が大切になります。</div>
<h2>日数別の考え方</h2>
<table><colgroup><col style="width:24%"><col style="width:76%"></colgroup>
<tr><th>日数</th><th>考え方の例</th></tr>
<tr><td>1〜2泊</td><td>1日1〜2回の訪問で、ごはん・水・トイレ・様子の確認</td></tr>
<tr><td>3〜5泊</td><td>毎日の訪問に加え、遊びや触れ合いの時間も確保</td></tr>
<tr><td>1週間以上</td><td>訪問の回数を増やす、泊まりの対応など、体制を相談する</td></tr></table>
<h2>訪問と泊まりの違い</h2>
<ul><li>訪問：決めた時間に来て、お世話をして帰る。料金は回数と時間で変わる</li><li>泊まり：シッターが家に滞在する。対応できるシッターが限られ、料金も異なる</li></ul>
<h2>依頼の流れ</h2>
<ol class="steps"><li>日程と、ペットの情報を整理する（<a href="/guide/travel-pet-checklist/">旅行前のペット準備チェックリスト</a>）</li><li>早めに、シッターへ相談する（繁忙期は埋まりやすい）</li><li>顔合わせで、鍵の預け方・お世話の手順を決める（<a href="/guide/first-meeting/">事前打ち合わせ</a>）</li><li>留守中は、写真や報告で様子を確認する</li></ol>
<p>犬の留守番の考え方は<a href="/guide/dog-rusuban/">犬のお留守番は何時間まで？</a>、猫は<a href="/guide/cat-rusuban/">猫のお留守番は何日まで？</a>、料金は<a href="/guide/price/">ペットシッターの料金相場</a>をご覧ください。</p>
''')

art('cat-tato-rusuban','猫を多頭で飼っているときの留守番｜頭数が増えると変わるお世話と、シッターへの伝え方',
 '猫を複数飼っている家庭の留守番で、ごはん・トイレ・ケンカの心配など頭数が増えると変わる点と、シッターに伝えておきたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>多頭の留守番は、<b>1頭ずつの食事量・トイレの数・仲の良さ</b>を事前に整理しておくことが大切です。頭数が増えると、お世話の時間も長くなるため、訪問の時間や料金の考え方を、早めに相談しましょう。</div>
<h2>頭数が増えると変わること</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>確認すること</th></tr>
<tr><td>ごはん</td><td>1頭ずつ食べる量・種類が違う場合は、分けて準備する</td></tr>
<tr><td>トイレ</td><td>頭数に合ったトイレの数と、場所。汚れ具合の確認</td></tr>
<tr><td>仲の良さ</td><td>ケンカしやすい組み合わせ、隠れ場所の有無</td></tr>
<tr><td>健康チェック</td><td>1頭ずつ、食欲・排泄・様子を確認する</td></tr></table>
<h2>シッターに伝えておきたいこと</h2>
<ul><li>それぞれの名前・見た目・性格・持病</li><li>お薬が必要な子と、その方法（<a href="/guide/pet-kusuri-toyaku/">お薬があるペット</a>）</li><li>脱走しやすい場所、苦手なこと</li></ul>
<h2>依頼の進め方</h2>
<ol class="steps"><li>頭数と、ごはん・トイレの手順をメモにまとめる</li><li>顔合わせで、猫たちとの様子を見てもらう（<a href="/guide/first-meeting/">事前打ち合わせ</a>）</li><li>訪問時間と、料金の条件を確認する（<a href="/guide/price/">料金相場</a>）</li></ol>
<p>猫の留守番の基本は<a href="/guide/cat-rusuban/">猫のお留守番は何日まで？</a>、ごはんと水は<a href="/guide/cat-gohan-mizu-rusuban/">猫のごはんと水の準備</a>をご覧ください。</p>
''')

art('senior-cat-rusuban','シニア猫の留守番｜年齢で変わる注意点と、見守りの頻度の考え方',
 '高齢の猫を留守番させるときの注意点（食事・水・トイレ・体調の変化）と、見守りの頻度、シッターに伝えておきたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>シニア猫は、<b>体調が急に変わることがある</b>ため、若い猫より短い間隔での見守りが安心です。留守にする日数が長い場合は、毎日の訪問を検討し、かかりつけの動物病院の連絡先を共有しておきましょう。</div>
<h2>シニア猫で気をつけたいこと</h2>
<table><colgroup><col style="width:26%"><col style="width:74%"></colgroup>
<tr><th>項目</th><th>内容</th></tr>
<tr><td>食事</td><td>食べる量が減っていないか。ふだんの食べ方との違い</td></tr>
<tr><td>水</td><td>飲む量の変化。置く場所を増やす</td></tr>
<tr><td>トイレ</td><td>出入りしやすい高さか。回数・量の変化</td></tr>
<tr><td>体調</td><td>歩き方、毛づやなど、普段との違い</td></tr>
<tr><td>室温</td><td>寒さ・暑さに弱くなることがある</td></tr></table>
<h2>留守番とシッターの考え方</h2>
<ul><li>持病やお薬がある場合は、<a href="/guide/pet-kusuri-toyaku/">お薬の対応</a>を相談する</li><li>シニアのペットの全般的な注意は<a href="/guide/senior/">高齢のペットの留守番</a>もご覧ください</li><li>かかりつけ医・緊急時の連絡先を、書いて残す（<a href="/guide/pet-emergency-rusuban/">緊急時の備え</a>）</li></ul>
<h2>準備の順番</h2>
<ol class="steps"><li>出発前に、体調に不安がないか確認する</li><li>ごはん・水・トイレの手順をメモに書く</li><li>シッターと顔合わせをして、様子の伝え方を決める</li></ol>
''')

art('pet-kion-natsu-fuyu-rusuban','夏と冬の留守番の室温管理｜エアコン・暖房の使い方と、見守りの目安',
 '夏の暑さ・冬の寒さの中で、犬や猫を留守番させるときの室温管理の考え方と、エアコンの使い方、シッターの見守りの目安を整理しました。',
 '''<div class="summary"><b>結論：</b>留守番の室温は、<b>夏はエアコンで暑さを防ぎ、冬は寒さの対策をする</b>のが基本です。機器の故障や停電も起こりえるため、数日の留守では、訪問の見守りを組み合わせると安心です。</div>
<h2>季節ごとの注意</h2>
<table><colgroup><col style="width:22%"><col style="width:78%"></colgroup>
<tr><th>季節</th><th>考え方</th></tr>
<tr><td>夏</td><td>エアコンをつけて留守にする。日の当たる場所を避け、水を複数置く</td></tr>
<tr><td>冬</td><td>暖房や毛布で寒さを防ぐ。やけどや火事を防ぐため、器具の安全を確認</td></tr>
<tr><td>梅雨・季節の変わり目</td><td>湿気や急な気温の変化に注意</td></tr></table>
<h2>留守にする前の確認</h2>
<ul><li>エアコンの設定と、リモコンの置き場所</li><li>ペットが触れる位置に、危険な器具がないか</li><li>水とごはんが、十分にあるか（<a href="/guide/cat-gohan-mizu-rusuban/">ごはんと水の準備</a>）</li></ul>
<h2>見守りの組み合わせ</h2>
<ol class="steps"><li>見守りカメラなどで、室温と様子を確認する</li><li>数日の留守は、シッターの訪問を入れる（<a href="/guide/hotel-vs-sitter/">ホテルとシッターの違い</a>）</li><li>停電や故障のときの連絡先を決める</li></ol>
<p>犬の留守番は<a href="/guide/dog-rusuban/">犬のお留守番は何時間まで？</a>、猫は<a href="/guide/cat-rusuban/">猫のお留守番は何日まで？</a>もご覧ください。</p>
''')

art('pet-hoken-shitteoku','ペット保険と、留守中の緊急時の備え｜依頼前に確認しておきたいこと',
 'ペット保険の有無や、動物病院の連絡先、シッターに伝える情報など、留守中の緊急時に備えて確認しておきたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>留守中の急な体調不良に備えて、<b>かかりつけの動物病院・連絡先・保険の情報</b>をまとめて、シッターに伝えておくと安心です。保険の補償の内容は商品で異なるため、契約書で確認してください。</div>
<h2>まとめておく情報</h2>
<table><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<tr><th>情報</th><th>内容</th></tr>
<tr><td>動物病院</td><td>かかりつけ病院の名前・連絡先・診察時間、夜間の連絡先</td></tr>
<tr><td>保険</td><td>加入の有無、会社名、証券番号、連絡方法</td></tr>
<tr><td>持病・お薬</td><td>病名、服用中の薬、アレルギー</td></tr>
<tr><td>連絡先</td><td>飼い主、旅行先で連絡がつく手段、近くの家族・友人</td></tr></table>
<h2>依頼前の確認</h2>
<ol class="steps"><li>急変時に、誰が連絡を受けて、どう判断するか決める</li><li>受診が必要なときの、費用の扱いと、同意の取り方を確認する</li><li>書面やメッセージで、取り決めを残す</li></ol>
<p>緊急時の流れは<a href="/guide/pet-emergency-rusuban/">留守中のペットの緊急時</a>、トラブルを防ぐ方法は<a href="/guide/sitter-trouble-prevention/">シッター依頼のトラブル予防</a>をご覧ください。</p>
<p class="note">保険の内容は、会社や契約で異なります。詳細は、加入している保険会社へご確認ください。</p>
''')

art('hikkoshi-tsuin-tsukisoi','引っ越しや通院の日にペットを預けたいとき｜短時間のお世話・付き添いの考え方',
 '引っ越しの日や、通院・入院の日など、短時間ペットを預けたい場面で、シッターに頼める内容と、準備・確認点を整理しました。',
 '''<div class="summary"><b>結論：</b>引っ越しや通院など、<b>家を空ける時間が数時間〜1日</b>の場面でも、シッターが短時間のお世話や見守りに対応できる場合があります。内容は事業者や個人で異なるため、事前に何を頼めるかを確認しましょう。</div>
<h2>場面ごとの考え方</h2>
<table><colgroup><col style="width:26%"><col style="width:74%"></colgroup>
<tr><th>場面</th><th>頼める内容の例</th></tr>
<tr><td>引っ越しの日</td><td>作業中、別の場所での見守り。不安な子の様子の確認</td></tr>
<tr><td>家族の通院・入院</td><td>家での食事・トイレのお世話、短時間の見守り</td></tr>
<tr><td>急な外出</td><td>時間を区切った訪問</td></tr></table>
<h2>引っ越しの日の注意</h2>
<ul><li>脱走しやすいため、ドアの開け閉めに注意する</li><li>移動用のケースに、事前に慣らしておく</li><li>新居でも、落ち着ける場所を先に用意する</li></ul>
<h2>依頼の流れ</h2>
<ol class="steps"><li>日時と、必要なお世話（ごはん・トイレ・見守り）を整理する</li><li>早めに、シッターへ相談する</li><li>顔合わせ・鍵の受け渡しの方法を決める（<a href="/guide/first-meeting/">事前打ち合わせ</a>）</li></ol>
<p>料金の考え方は<a href="/guide/price/">ペットシッターの料金相場</a>、日帰りの頼み方は<a href="/guide/hizuke-ippaku-rusuban/">日帰り・1泊の留守番</a>もご覧ください。</p>
''')

art('kodomo-koneko-rusuban','子犬・子猫のお留守番｜月齢で変わる注意点と、シッターに頼むときの考え方',
 '子犬や子猫を留守番させるときの、月齢ごとの注意点（食事・トイレ・体温・誤飲）と、シッターに頼むときの考え方、準備を整理しました。',
 '''<div class="summary"><b>結論：</b>子犬・子猫は、<b>食事の回数が多く、体調が変わりやすい</b>ため、成犬・成猫と同じ留守番の長さは、むずかしい場合があります。月齢や健康状態を、かかりつけの動物病院に相談し、短い間隔での見守りを前提に、準備しましょう。</div>
<h2>気をつけたいこと</h2>
<table><colgroup><col style="width:26%"><col style="width:74%"></colgroup>
<tr><th>項目</th><th>内容</th></tr>
<tr><td>食事</td><td>月齢により、回数・量が違う。決められた時間にあげる必要がある</td></tr>
<tr><td>トイレ</td><td>まだ覚えていない場合は、汚れた場所の確認と掃除が必要</td></tr>
<tr><td>体温・室温</td><td>寒さや暑さに弱い。寝床と温度の管理</td></tr>
<tr><td>誤飲・事故</td><td>コード・小物・観葉植物などを、片付ける</td></tr>
<tr><td>ワクチン</td><td>接種の状況によって、外出や他の動物との接触の注意が変わる</td></tr></table>
<h2>シッターに頼むときの考え方</h2>
<ul><li>食事の時間と量、与え方を、紙に書いて渡す</li><li>子犬・子猫の対応の経験があるか、確認する</li><li>気になる様子があったときの、連絡と受診の流れを決めておく（<a href="/guide/pet-hoken-shitteoku/">ペット保険と緊急時の備え</a>）</li></ul>
<h2>準備の順番</h2>
<ol class="steps"><li>かかりつけ医に、留守番の可否と注意点を相談する</li><li>部屋の危険を、片付ける</li><li>顔合わせで、様子を見てもらう（<a href="/guide/first-meeting/">事前打ち合わせ</a>）</li></ol>
<p>犬は<a href="/guide/dog-rusuban/">犬のお留守番は何時間まで？</a>、猫は<a href="/guide/cat-rusuban/">猫のお留守番は何日まで？</a>をご覧ください。</p>
''')

art('sitter-sagashikata-chuui','ペットシッターの探し方と、依頼前に確認したいこと｜失敗しないための基準',
 'ペットシッターを探すときの方法と、依頼前に確認したい項目（登録・経験・保険・連絡・料金の条件）を、初めて頼む方向けに整理しました。',
 '''<div class="summary"><b>結論：</b>シッター選びは、<b>料金だけでなく、登録や保険の有無、経験、連絡の取りやすさ</b>で比べるのが基本です。大切なペットと家に入る人なので、顔合わせ(打ち合わせ)をして、安心できるかを確かめてから依頼しましょう。</div>
<h2>確認したい項目</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>確認すること</th></tr>
<tr><td>登録など</td><td>事業として行う場合の登録の有無（<a href="/guide/registration/">動物取扱業の登録</a>）</td></tr>
<tr><td>経験</td><td>犬・猫・小動物など、対応した種類</td></tr>
<tr><td>保険・補償</td><td>事故やけがが起きたときの対応</td></tr>
<tr><td>連絡</td><td>報告の方法（写真・メッセージ）、緊急時の連絡</td></tr>
<tr><td>料金</td><td>基本料金・追加料金・キャンセルの条件</td></tr></table>
<h2>探し方の例</h2>
<ul><li>シッターの仲介サービスを使う</li><li>地域の事業者に、直接問い合わせる</li><li>かかりつけ医や、知人から聞く</li></ul>
<h2>依頼までの流れ</h2>
<ol class="steps"><li>日程と、ペットの情報を整理して、複数の候補へ連絡する</li><li>顔合わせで、手順・鍵の預け方・連絡方法を決める（<a href="/guide/first-meeting/">事前打ち合わせ</a>）</li><li>条件を、メッセージや書面で残す</li></ol>
<p>料金の考え方は<a href="/guide/price/">ペットシッターの料金相場</a>、トラブルを防ぐ方法は<a href="/guide/sitter-trouble-prevention/">シッター依頼のトラブル予防</a>をご覧ください。</p>
''')

art('rusuban-bouhan-pet-ie','留守中の防犯とペット｜家に入る人への鍵・情報の渡し方と、安心の工夫',
 'シッターなど他の人に家に入ってもらうときの、防犯の考え方、鍵の預け方、見られたくない物の整理、記録の残し方を整理しました。',
 '''<div class="summary"><b>結論：</b>シッターに家に入ってもらうときは、<b>鍵の渡し方・入ってよい範囲・貴重品の保管</b>をあらかじめ決めておくと、お互いに安心です。信頼できる相手を選び、取り決めを書面やメッセージで残しましょう。</div>
<h2>決めておくこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>内容</th></tr>
<tr><td>鍵の渡し方</td><td>直接の手渡し・鍵付きボックスなど、返却の方法も決める</td></tr>
<tr><td>入ってよい範囲</td><td>お世話に必要な部屋を、伝える</td></tr>
<tr><td>貴重品</td><td>見えない場所に保管する、または持ち出す</td></tr>
<tr><td>記録</td><td>訪問時間・お世話の内容を、報告してもらう</td></tr></table>
<h2>安心のための工夫</h2>
<ul><li>お世話に必要な物を、まとめて置いておく</li><li>入室禁止の部屋は、あらかじめ伝える</li><li>見守りカメラを使う場合は、事前に相手に伝える（撮影の扱いは、取り決めておく）</li></ul>
<h2>進め方</h2>
<ol class="steps"><li>顔合わせで、人柄と、説明の丁寧さを確認する</li><li>鍵・範囲・報告の方法を、書面で残す</li><li>お世話の後、鍵の返却を確認する</li></ol>
<p>相手の選び方は<a href="/guide/sitter-sagashikata-chuui/">ペットシッターの探し方</a>、トラブル予防は<a href="/guide/sitter-trouble-prevention/">シッター依頼のトラブル予防</a>をご覧ください。</p>
''')

art('hamster-small-rusuban','ハムスターなど小動物の留守番｜温度・ごはん・ケージの確認と、預け方の選択肢',
 'ハムスターなどの小動物を留守番させるときの、温度・ごはん・水・ケージの確認と、預け方の選択肢（シッター・ペットホテル・知人）を整理しました。',
 '''<div class="summary"><b>結論：</b>小動物は、<b>室温の変化と、水・ごはんの切れ</b>が負担になりやすいため、数日の留守でも、準備と見守りが大切です。種類によって必要な環境が違うため、飼育の方法に詳しい人に、預け方を相談しましょう。</div>
<h2>留守番前の確認</h2>
<table><colgroup><col style="width:26%"><col style="width:74%"></colgroup>
<tr><th>項目</th><th>確認すること</th></tr>
<tr><td>室温</td><td>暑さ・寒さの対策。エアコンの使い方（<a href="/guide/pet-kion-natsu-fuyu-rusuban/">夏と冬の室温管理</a>）</td></tr>
<tr><td>水・ごはん</td><td>量は足りるか。給水器の不具合がないか</td></tr>
<tr><td>ケージ</td><td>掃除、脱走しない扉・鍵</td></tr>
<tr><td>体調</td><td>出発前に、食欲・動きを確認する</td></tr></table>
<h2>預け方の選択肢</h2>
<ul><li>シッターに、訪問してもらう</li><li>小動物を預かれるペットホテルや、動物病院を探す</li><li>飼育に詳しい知人に、お願いする</li></ul>
<h2>頼むときのポイント</h2>
<ol class="steps"><li>種類ごとの飼育の経験があるか、確認する</li><li>ごはん・掃除・様子の見方を、書面で渡す</li><li>体調が悪いときの連絡先を、決めておく</li></ol>
<p>うさぎ・鳥の場合は<a href="/guide/rabbit-bird-sitter/">うさぎ・鳥のシッター</a>、小動物の基本は<a href="/guide/small-animal-rusuban/">小動物のお留守番</a>をご覧ください。</p>
''')

art('inu-bunri-fuan-rusuban','留守番で吠える・落ち着かない犬｜分離不安の見分け方と、シッター・動物病院への相談',
 '留守番中に吠える、物を壊す、落ち着かないなど、犬の様子が気になるときの考え方と、シッターや動物病院に相談するときのポイントを整理しました。',
 '''<div class="summary"><b>結論：</b>留守番での吠えや破壊は、<b>不安・退屈・運動不足など、原因がさまざま</b>です。一人で原因を決めつけず、留守中の様子を記録して、動物病院やトレーナーに相談しましょう。数日の留守は、シッターの見守りも選択肢です。</div>
<h2>気になる様子の例</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>様子</th><th>考えられること</th></tr>
<tr><td>長く吠え続ける</td><td>不安・退屈・外の物音への反応など</td></tr>
<tr><td>物を壊す・掘る</td><td>不安、運動や遊びの不足</td></tr>
<tr><td>粗相をする</td><td>不安、体調、トイレの環境</td></tr>
<tr><td>帰宅時に興奮しすぎる</td><td>留守の時間への不安の可能性</td></tr></table>
<h2>まずやってみること</h2>
<ul><li>留守中の様子を、カメラなどで記録する</li><li>出かける前に、散歩や遊びで、体を動かす</li><li>出かけるときと帰宅時を、淡々と行う</li></ul>
<h2>相談の流れ</h2>
<ol class="steps"><li>体調の問題がないか、動物病院で確認する</li><li>必要に応じて、しつけの専門家に相談する</li><li>留守が長い日は、シッターの訪問を入れる（<a href="/guide/dog-rusuban/">犬のお留守番は何時間まで？</a>）</li></ol>
<p>シッターへの伝え方は<a href="/guide/first-meeting/">事前打ち合わせ</a>、散歩の依頼は<a href="/guide/dog-sanpo-daiko/">犬の散歩代行</a>をご覧ください。</p>
''')

art('reptile-fish-rusuban','爬虫類・熱帯魚の留守番｜温度・ライト・エサの確認と、預け方の考え方',
 'ヘビ・トカゲなどの爬虫類や熱帯魚を留守番させるときの、温度・ライト・水・エサの確認と、シッターや知人に頼むときの伝え方を整理しました。',
 '''<div class="summary"><b>結論：</b>爬虫類や魚は、<b>温度・ライト・水の管理</b>が命に関わります。数日の留守でも、機器の不具合に備えた準備が必要です。種類ごとに必要な環境が違うので、<b>飼育に詳しい人</b>に頼めるかを先に確認しましょう。</div>
<h2>留守番前の確認</h2>
<table><colgroup><col style="width:26%"><col style="width:74%"></colgroup>
<tr><th>項目</th><th>確認すること</th></tr>
<tr><td>温度</td><td>ヒーター・サーモスタットが正常に動いているか</td></tr>
<tr><td>ライト・タイマー</td><td>点灯時間の設定、切れていないか</td></tr>
<tr><td>水・ろ過</td><td>水量、ろ過器やエアーポンプの動作</td></tr>
<tr><td>エサ</td><td>留守中に与える量と回数（自動給餌器を使う場合は、事前に試す）</td></tr></table>
<h2>頼むときのポイント</h2>
<ul><li>種類ごとの飼育経験があるか、確認する</li><li>機器の位置・操作・異常時の対応を、写真つきで渡す</li><li>体調が悪いときの連絡先（飼い主・専門の動物病院）を決めておく</li></ul>
<h2>進め方</h2>
<ol class="steps"><li>留守の日数と、必要な世話（エサ・水換え・温度確認）を書き出す</li><li>世話をお願いできる人を探す（<a href="/guide/sitter-sagashikata-chuui/">シッターの探し方</a>）</li><li>初回の打ち合わせで、機器の使い方を実際に見てもらう（<a href="/guide/first-meeting/">事前打ち合わせ</a>）</li></ol>
<p>うさぎ・鳥は<a href="/guide/rabbit-bird-sitter/">うさぎ・鳥のシッター</a>、ハムスターなどは<a href="/guide/hamster-small-rusuban/">小動物の留守番</a>をご覧ください。種類によっては、対応できるシッターが限られます。</p>
''')

art('kagi-azukekata-pet-sitter','ペットシッターに家の鍵を預けるとき｜渡し方・返却・不安なときの考え方',
 'ペットシッターに家の鍵を預けるときの渡し方（手渡し・キーボックスなど）、返却の確認、防犯面で不安なときに確かめたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>鍵の預け方には、<b>手渡し・キーボックス・スマートロック</b>などがあり、それぞれ長所と注意点があります。どれを選ぶ場合も、<b>誰が・いつ・どこで受け取り、返すか</b>を、書面などで残しておくと安心です。</div>
<h2>鍵の渡し方の比べ方</h2>
<table><colgroup><col style="width:24%"><col style="width:38%"><col style="width:38%"></colgroup>
<tr><th>方法</th><th>良い点</th><th>注意点</th></tr>
<tr><td>手渡し</td><td>顔を合わせて渡せる</td><td>日程を合わせる必要がある</td></tr>
<tr><td>キーボックス</td><td>会わずに受け渡せる</td><td>暗証番号の管理、使い終わったあとの変更</td></tr>
<tr><td>スマートロック</td><td>期間を決めて、鍵を使える人を管理しやすい</td><td>設置が必要。電池切れや通信に注意</td></tr></table>
<h2>決めておきたいこと</h2>
<ul><li>預かる期間と、返却の日時・方法</li><li>合鍵を作らない・第三者に渡さない取り決め</li><li>鍵を紛失したときの連絡と対応</li></ul>
<h2>進め方</h2>
<ol class="steps"><li>初回の打ち合わせで、シッターに会い、家の様子を見てもらう</li><li>鍵の受け渡し方法を、お互い確認して決める</li><li>返却・暗証番号の変更を、終わったあとに確認する</li></ol>
<p>防犯の考え方は<a href="/guide/rusuban-bouhan-pet-ie/">留守中の防犯とペット</a>、トラブル予防は<a href="/guide/sitter-trouble-prevention/">シッターとのトラブルを防ぐには</a>、登録の確認は<a href="/guide/registration/">動物取扱業の登録番号</a>もご覧ください。</p>
''')

art('sitter-houkoku-shashin-kakunin','ペットシッターの報告（写真・動画・連絡）で確認したいこと｜何をどのくらい届けてもらえる？',
 'ペットシッターに頼んだとき、留守中の様子をどんな形で報告してもらえるのか。写真・動画・メッセージの内容と、依頼前に確認したいことを整理しました。',
 '''<div class="summary"><b>結論：</b>報告の形（写真・動画・文章）や頻度は、<b>シッターごとに違います</b>。留守中の安心につながるので、依頼前に<b>「いつ・何を・どの方法で」届けてもらえるか</b>を確認しましょう。</div>
<h2>報告の内容の例</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>確認すること</th></tr>
<tr><td>ごはん・水</td><td>食べた量、飲んだ量</td></tr>
<tr><td>トイレ</td><td>排泄の回数・様子（いつもと違うか）</td></tr>
<tr><td>様子</td><td>元気さ、気になる動き（写真・動画）</td></tr>
<tr><td>部屋の状態</td><td>温度・戸締まりの確認</td></tr></table>
<h2>依頼前に決めておくこと</h2>
<ul><li>報告の方法（メッセージアプリ・メール・報告書など）</li><li>連絡が来る時間帯と、急ぎの連絡の基準</li><li>気になる様子があったときの対応（動物病院への連れて行き方など）（<a href="/guide/pet-emergency-rusuban/">留守中の緊急時</a>）</li></ul>
<h2>進め方</h2>
<ol class="steps"><li>気になる点（食欲・薬・トイレなど）を、先にリストにする</li><li>打ち合わせで、報告してほしい内容を伝える（<a href="/guide/first-meeting/">事前打ち合わせ</a>）</li><li>1回目の報告を見て、足りなければ頼み方を調整する</li></ol>
<p>犬の留守番は<a href="/guide/dog-rusuban/">犬のお留守番</a>、猫は<a href="/guide/cat-rusuban/">猫のお留守番</a>、旅行前の準備は<a href="/guide/travel-pet-checklist/">旅行前のチェックリスト</a>もご覧ください。</p>
''')

art('pet-hotel-erabikata','ペットホテルの選び方｜見学で確認したいことと、預ける前の準備',
 '旅行や出張でペットホテルを使うときの、見学で確認したい点（環境・スタッフ・緊急時の対応）と、預ける前の準備を整理しました。',
 '''<div class="summary"><b>結論：</b>ペットホテルは、<b>清潔さ・預かり中の過ごし方・緊急時の対応</b>を、事前に見学して確かめるのが安心です。環境の変化が苦手な子には、<b>自宅で過ごせるシッター</b>との比較も検討しましょう。</div>
<h2>見学で確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>確認すること</th></tr>
<tr><td>環境</td><td>清潔さ、においの管理、温度・換気</td></tr>
<tr><td>過ごし方</td><td>ケージの広さ、散歩・運動の時間</td></tr>
<tr><td>スタッフ</td><td>常駐しているか、夜間の見守り体制</td></tr>
<tr><td>緊急時</td><td>提携の動物病院、連絡の方法</td></tr>
<tr><td>預かりの条件</td><td>ワクチン接種の証明など、必要な書類</td></tr></table>
<h2>預ける前の準備</h2>
<ul><li>ワクチンの接種状況と、必要な書類を確認する</li><li>普段のごはんや、使い慣れたタオルなどを用意する</li><li>持病や薬、性格の注意点を伝える</li></ul>
<h2>ホテルとシッターで迷ったら</h2>
<p>環境が変わると食欲が落ちる、他の動物が苦手などの場合は、自宅で世話を受けられるシッターが合うことがあります。違いは<a href="/guide/hotel-vs-sitter/">ペットホテルとシッターの違い</a>で整理しています。</p>
<ol class="steps"><li>日数と、ペットの性格・体調を整理する</li><li>ホテルを見学し、シッターと比べる（<a href="/guide/sitter-price-hikaku/">料金の比べ方</a>）</li><li>決めたら、早めに予約する</li></ol>
<p>年末年始・連休は早く埋まりやすいため、<a href="/guide/nenmatsu-nenshi-azukeru/">年末年始の預け先</a>もあわせてご覧ください。</p>
''')

art('pet-camera-rusuban-tsukaikata','見守りカメラで留守番のペットを確認するとき｜使い方と、カメラだけでは分からないこと',
 'ペットの見守りカメラを留守番で使うときの活用方法と、カメラだけでは分からないこと、長い留守でシッターの訪問を組み合わせる考え方を整理しました。',
 '''<div class="summary"><b>結論：</b>見守りカメラは、<b>様子を確認する助け</b>になりますが、<b>ごはんやトイレの世話、体調の変化の細かい確認はできません</b>。数日の留守では、カメラとシッターの訪問を組み合わせると安心です。</div>
<h2>カメラで分かること・分からないこと</h2>
<table><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<tr><th>分かること</th><th>分からないこと</th></tr>
<tr><td>動いているか、寝ているか</td><td>食べた量・飲んだ量</td></tr>
<tr><td>部屋の様子</td><td>においや、ふんの状態、細かい体調</td></tr>
<tr><td>吠え・物音（音声つきの場合）</td><td>倒れていないかなど、画角の外の様子</td></tr></table>
<h2>使うときの注意</h2>
<ul><li>電源・通信が切れると見られない。事前に動作を確認する</li><li>ペットが線をかじらない位置に置く</li><li>シッターが入る場合は、カメラがあることを事前に伝える（<a href="/guide/rusuban-bouhan-pet-ie/">留守中の防犯とペット</a>）</li></ul>
<h2>組み合わせの考え方</h2>
<ol class="steps"><li>半日〜1日の留守：カメラ中心でも、水・室温の準備を丁寧に</li><li>1泊以上の留守：ごはん・トイレの世話のため、シッターの訪問や預け先を検討する（<a href="/guide/dog-rusuban/">犬は何時間まで？</a>・<a href="/guide/cat-rusuban/">猫のお留守番</a>）</li><li>カメラで気になる様子があったときの連絡先を、決めておく（<a href="/guide/pet-emergency-rusuban/">緊急時</a>）</li></ol>
<p>留守中の報告の受け取り方は<a href="/guide/sitter-houkoku-shashin-kakunin/">シッターの報告で確認したいこと</a>をご覧ください。</p>
''')

art('dog-sanpo-jikan-hindo','犬の散歩は1日何回・何分？年齢・犬種別の考え方と、散歩代行を使う場面',
 '犬の散歩の回数・時間の考え方を、子犬・成犬・老犬や体格別に整理し、仕事や出張で散歩に行けないときの散歩代行・シッターの使い方をまとめました。',
 '''<div class="summary"><b>結論：</b>散歩の回数や時間は、<b>年齢・体格・犬種・体調</b>で適切な量が変わります。一律の正解はないため、愛犬の様子（運動不足のサイン・疲れすぎのサイン）を見ながら調整し、行けない日は散歩代行などの手を借りましょう。</div>
<h2>犬の状態別の考え方</h2>
<table><colgroup><col style="width:24%"><col style="width:76%"></colgroup>
<tr><th>状態</th><th>考え方</th></tr>
<tr><td>子犬</td><td>ワクチン接種の状況を確認してから外に出す。短い時間を、こまめに</td></tr>
<tr><td>成犬</td><td>体格・犬種で運動量が違う。獣医師や飼育書で目安を確認する</td></tr>
<tr><td>老犬</td><td>無理をさせず、体調を見て短めに。暑さ寒さに注意</td></tr>
<tr><td>持病がある</td><td>獣医師に、運動の量を相談する</td></tr></table>
<h2>運動のサインを見る</h2>
<ul><li>運動不足のサイン：家で落ち着かない、物を壊す、吠えが増える</li><li>疲れすぎのサイン：息が荒い、歩きたがらない、翌日に足を気にする</li></ul>
<h2>行けない日の選択肢</h2>
<ol class="steps"><li>家族や知人にお願いする</li><li>散歩代行を使う（<a href="/guide/dog-sanpo-daiko/">犬の散歩代行</a>）</li><li>泊まりがけの場合は、シッターの訪問を組み合わせる（<a href="/guide/dog-rusuban/">犬のお留守番は何時間まで？</a>）</li></ol>
<p>留守番での吠えや落ち着かなさは<a href="/guide/inu-bunri-fuan-rusuban/">留守番で吠える・落ち着かない犬</a>、夏冬の散歩は<a href="/guide/pet-kion-natsu-fuyu-rusuban/">夏と冬の室温・温度管理</a>もご覧ください。</p>
''')

art('pet-saigai-hinan-azukesaki','災害や急な避難のときのペットの預け先と備え｜同行避難・預かり先の考え方',
 '地震や台風などの災害でペットを連れて避難するときの考え方（同行避難）、普段からできる備え、預け先の準備を整理しました。',
 '''<div class="summary"><b>結論：</b>災害時は、<b>ペットと一緒に避難（同行避難）することが基本</b>とされています。避難所での受け入れ方は自治体や施設で異なるため、普段から<b>避難先の確認・持ち出し品・預け先の相談</b>をしておくと安心です。</div>
<h2>普段からの備え</h2>
<table><colgroup><col style="width:26%"><col style="width:74%"></colgroup>
<tr><th>項目</th><th>内容</th></tr>
<tr><td>避難先の確認</td><td>自治体の避難所の、ペットの受け入れルールを調べる</td></tr>
<tr><td>持ち出し品</td><td>フード・水・薬・トイレ用品・リード・キャリー</td></tr>
<tr><td>健康管理</td><td>ワクチン接種の記録、迷子札・マイクロチップ</td></tr>
<tr><td>しつけ</td><td>キャリーに慣れる、他の人や動物のそばで落ち着く練習</td></tr></table>
<h2>預け先の考え方</h2>
<ul><li>親族・知人など、遠方の預け先をあらかじめ相談しておく</li><li>ペットホテルや動物病院の対応を、平時に確認する（<a href="/guide/pet-hotel-erabikata/">ペットホテルの選び方</a>）</li><li>留守中の災害に備え、緊急時の連絡先を決めておく（<a href="/guide/pet-emergency-rusuban/">留守中の緊急時</a>）</li></ul>
<h2>進め方</h2>
<ol class="steps"><li>自治体の案内で、ペットの避難ルールを確認する</li><li>持ち出し品を、人の防災袋とは別にまとめる</li><li>家族で、避難の分担と連絡のルールを決める</li></ol>
<p>留守中のペットの安全は<a href="/guide/rusuban-bouhan-pet-ie/">留守中の防犯とペット</a>もご覧ください。</p>
<p class="note">避難所の対応は、自治体や災害の状況で変わります。最新の情報は、お住まいの自治体の案内でご確認ください。</p>
''')

art('senior-dog-rusuban-azukekata','老犬の留守番と預け方｜体調の変化に合わせたシッター・預け先の選び方',
 '高齢の犬を留守番させるときの注意と、体調や介護の状況に合わせたシッター・預け先の選び方、依頼前に伝えたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>老犬は、<b>体調の変化が出やすく、環境の変化が負担になりやすい</b>ため、慣れた自宅で世話を受けられるシッターの訪問が選択肢になります。持病・食事・排泄・薬の状況を、具体的に伝えて、対応できる人かを確認しましょう。</div>
<h2>留守番で気をつけたいこと</h2>
<table><colgroup><col style="width:26%"><col style="width:74%"></colgroup>
<tr><th>項目</th><th>確認すること</th></tr>
<tr><td>排泄</td><td>回数と間隔、粗相への対応、トイレシートの準備</td></tr>
<tr><td>食事・水</td><td>食べやすい形、与える量と回数</td></tr>
<tr><td>薬</td><td>種類・量・時間（<a href="/guide/pet-kusuri-toyaku/">薬の投与の頼み方</a>）</td></tr>
<tr><td>室温・床</td><td>暑さ寒さ、すべりにくい床</td></tr></table>
<h2>預け方の比べ方</h2>
<ul><li>自宅へのシッター訪問：環境が変わらず、負担が少ない場合がある</li><li>ペットホテル・動物病院：医療の体制があるか、老犬の預かりに対応しているか</li><li>介護が必要な場合は、対応できる範囲を事前に確認する</li></ul>
<h2>依頼前の進め方</h2>
<ol class="steps"><li>かかりつけの獣医師に、留守中の注意点を確認する</li><li>体調・性格・日課を、書面でまとめる</li><li>事前の打ち合わせで、実際に会って対応を確認する（<a href="/guide/first-meeting/">事前打ち合わせ</a>）</li></ol>
<p>高齢のペット全般は<a href="/guide/senior/">高齢のペットのシッター</a>、猫は<a href="/guide/senior-cat-rusuban/">高齢猫の留守番</a>、緊急時は<a href="/guide/pet-emergency-rusuban/">留守中の緊急時</a>をご覧ください。</p>
''')

art('cat-carrier-nareru','猫のキャリーに慣れてもらう方法｜移動・通院・預けるときのストレスを減らす',
 '猫が移動や通院、預けるときに使うキャリーに慣れてもらう進め方と、嫌がるときの工夫、移動時の注意点を整理しました。',
 '''<div class="summary"><b>結論：</b>キャリーは、<b>普段から置いておき、安心できる場所にする</b>ことで、嫌がりにくくなります。急に入れると強いストレスになるため、日ごろから少しずつ慣らし、通院や預けるときに備えましょう。</div>
<h2>慣らし方のステップ</h2>
<ol class="steps"><li>キャリーを、部屋に出しっぱなしにする（扉は外すか、開けておく）</li><li>中に、毛布やおやつを入れ、自分から入るようにする</li><li>扉を閉める時間を、少しずつ延ばす</li><li>短い時間、持ち上げて移動する練習をする</li></ol>
<h2>嫌がるときの工夫</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>状況</th><th>工夫</th></tr>
<tr><td>入りたがらない</td><td>上から入れられるタイプを使う。においのついたタオルを入れる</td></tr>
<tr><td>鳴き続ける</td><td>キャリーにカバーをかけて、暗く落ち着ける環境にする</td></tr>
<tr><td>移動で緊張する</td><td>揺らさず運ぶ。体調が不安なら獣医師に相談する</td></tr></table>
<h2>預けるときの備え</h2>
<ul><li>ホテルや病院への移動で使う場合は、普段から慣らしておく（<a href="/guide/hotel-vs-sitter/">ペットホテルとシッターの違い</a>）</li><li>環境の変化が苦手な猫は、自宅で世話を受けるシッターも選択肢（<a href="/guide/cat-rusuban/">猫のお留守番</a>）</li></ul>
<p>引っ越しや通院の日の預け方は<a href="/guide/hikkoshi-tsuin-tsukisoi/">引っ越しや通院の日の預け方</a>もご覧ください。</p>
''')

art('sitter-okotowari-keisu','シッターに依頼を断られることはある？伝えておきたい性格・健康状態と、対応の考え方',
 'ペットシッターに依頼するときに、対応が難しいと言われることがあるケース（噛み癖・攻撃性・感染症など）と、正直に伝える理由、断られたときの対応を整理しました。',
 '''<div class="summary"><b>結論：</b>シッターは、ペットと自分の安全のため、<b>対応できる範囲を決めている</b>ことがあります。噛み癖や病気などの情報は、<b>最初に正直に伝える</b>ことで、合う人を見つけやすくなります。断られても、他の方法が見つかる場合があります。</div>
<h2>伝えておきたい情報</h2>
<table><colgroup><col style="width:26%"><col style="width:74%"></colgroup>
<tr><th>項目</th><th>伝える内容</th></tr>
<tr><td>性格</td><td>噛む・威嚇する・人見知りなど、具体的な場面</td></tr>
<tr><td>健康状態</td><td>持病・投薬・感染症の有無</td></tr>
<tr><td>日課</td><td>散歩・食事・トイレのルール</td></tr>
<tr><td>家の環境</td><td>他のペット、鍵、入ってほしくない場所</td></tr></table>
<h2>対応が難しいと言われるケースの例</h2>
<ul><li>強い攻撃性があり、安全の確保が難しい</li><li>医療的な処置が必要で、専門の対応が求められる</li><li>種類や頭数が、そのシッターの経験の範囲を超える</li></ul>
<h2>断られたときの進め方</h2>
<ol class="steps"><li>理由を聞き、別の方法（慣らしの期間・複数回の打ち合わせ）がないか相談する</li><li>種類や状況に対応できるシッターを、探し直す（<a href="/guide/sitter-sagashikata-chuui/">シッターの探し方</a>）</li><li>ペットホテルや動物病院、知人など、他の預け先も検討する（<a href="/guide/pet-hotel-erabikata/">ペットホテルの選び方</a>）</li></ol>
<p>トラブルを防ぐ工夫は<a href="/guide/sitter-trouble-prevention/">シッターとのトラブルを防ぐには</a>、初回の打ち合わせは<a href="/guide/first-meeting/">事前打ち合わせ</a>をご覧ください。</p>
''')

art('pet-nyuin-chuu-sugoshikata','ペットが入院・通院中のお世話｜退院後の留守番と、シッターに伝えること',
 'ペットが入院したあとや通院中に、留守番やシッターを使うときに確認したいこと（投薬・食事・安静・連絡先）と、伝えておきたい情報を整理しました。',
 '''<div class="summary"><b>結論：</b>入院や通院のあとは、<b>獣医師の指示（食事・投薬・安静）を、お世話をする人に正確に伝える</b>ことが最優先です。不安な場合は、シッターに任せる範囲を、かかりつけの動物病院に相談しましょう。</div>
<h2>伝えておきたいこと</h2>
<table><colgroup><col style="width:26%"><col style="width:74%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>投薬</td><td>薬の種類・量・時間・飲ませ方（<a href="/guide/pet-kusuri-toyaku/">投薬の依頼</a>）</td></tr>
<tr><td>食事</td><td>指示された食事の種類・量、与えてはいけない物</td></tr>
<tr><td>安静・運動</td><td>散歩の制限、ケージでの安静など</td></tr>
<tr><td>緊急時</td><td>かかりつけの病院の連絡先と、受診の判断</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>退院時に、獣医師の指示をメモにまとめる</li><li>シッターに、指示とメモを共有する（<a href="/guide/first-meeting/">事前打ち合わせ</a>）</li><li>様子の報告の方法を決めておく（<a href="/guide/sitter-houkoku-shashin-kakunin/">報告・写真の確認</a>）</li></ol>
<p class="note">医療的な処置が必要な場合は、シッターが対応できないことがあります。事前に確認してください。</p>
<p>緊急時の備えは<a href="/guide/pet-emergency-rusuban/">留守中の緊急時の備え</a>もご覧ください。</p>
''')

art('doubutsu-byouin-azukari-kangaekata','動物病院でのペットの預かりという選択肢｜向いている場面と確認したいこと',
 '旅行や出張のときに、動物病院でペットを預かってもらう場合の考え方と、向いている場面、事前に確認したいこと（持病・料金・面会）を整理しました。',
 '''<div class="summary"><b>結論：</b>動物病院の預かりは、<b>持病や投薬があり、医療面の安心がほしいとき</b>に検討しやすい方法です。ただし、実施の有無や条件は病院ごとに異なるため、事前に問い合わせが必要です。</div>
<h2>向いている場面</h2>
<table><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<tr><th>場面</th><th>考え方</th></tr>
<tr><td>持病・投薬がある</td><td>体調の変化にすぐ対応してもらえる</td></tr>
<tr><td>高齢で体調が心配</td><td>医療面の見守りが期待できる（<a href="/guide/senior/">高齢のペットの預け方</a>）</td></tr>
<tr><td>普段から通っている</td><td>慣れた環境と、状態を知っている獣医師</td></tr></table>
<h2>事前に確認したいこと</h2>
<ul><li>預かりを行っているか、対象の動物と期間</li><li>料金と、追加の費用</li><li>ケージの環境、1日の過ごし方</li><li>必要な予防接種の条件</li></ul>
<h2>他の方法との違い</h2>
<p>ペットホテルやシッターとの違いは<a href="/guide/hotel-vs-sitter/">ホテルとシッターの違い</a>、ホテルの選び方は<a href="/guide/pet-hotel-erabikata/">ペットホテルの選び方</a>をご覧ください。</p>
<p class="note">預かりの条件は、病院によって異なります。事前に問い合わせて確認してください。</p>
''')

art('inu-rusuban-goods','犬の留守番に役立つグッズの考え方｜安全に過ごすための準備',
 '犬が留守番をするときに、安全と快適さのために準備したいもの（水・トイレ・温度管理・おもちゃ）と、避けたいものを整理しました。',
 '''<div class="summary"><b>結論：</b>留守番のグッズは、<b>安全・水と食事・トイレ・温度</b>の4つを基準に選ぶと、迷いにくくなります。誤飲しやすい物は、置かないようにしましょう。</div>
<h2>準備したいもの</h2>
<table><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>水</td><td>こぼれにくい容器で、量を多めに用意する</td></tr>
<tr><td>トイレ</td><td>普段と同じ場所・種類にする</td></tr>
<tr><td>温度管理</td><td>夏・冬の室温に注意（<a href="/guide/pet-kion-natsu-fuyu-rusuban/">夏・冬の留守番</a>）</td></tr>
<tr><td>見守り</td><td>カメラの使い方（<a href="/guide/pet-camera-rusuban-tsukaikata/">ペットカメラ</a>）</td></tr></table>
<h2>避けたいこと</h2>
<ul><li>誤飲しやすい小さなおもちゃ・ひも</li><li>届く範囲にある、危険な物（コード・薬・食べ物）</li><li>普段と違う環境で、いきなり長時間にする</li></ul>
<h2>進め方</h2>
<ol class="steps"><li>留守番する部屋の危険な物を、片付ける</li><li>短い時間から、慣らす（<a href="/guide/dog-rusuban/">犬の留守番</a>）</li><li>長く空ける場合は、シッターも検討する</li></ol>
<p>留守中の防犯は<a href="/guide/rusuban-bouhan-pet-ie/">留守中の防犯</a>もご覧ください。</p>
''')

art('pet-hikkoshi-junbi','ペットがいる家の引っ越し準備｜当日の預け方と、新居での慣らし方',
 'ペットがいる家の引っ越しで、荷造りや当日のペットの過ごし方、シッターに預ける選択肢、新居での慣らし方を整理しました。',
 '''<div class="summary"><b>結論：</b>引っ越し当日は、人の出入りや音で、ペットが脱走・ストレスの危険にさらされやすい日です。<b>当日は別の場所で過ごしてもらう</b>と、安全に進めやすくなります。</div>
<h2>当日の過ごし方の選択肢</h2>
<table><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<tr><th>方法</th><th>考え方</th></tr>
<tr><td>シッターに預ける</td><td>慣れた人に、自宅や別の場所で見てもらう（<a href="/guide/first-meeting/">事前打ち合わせ</a>）</td></tr>
<tr><td>ペットホテル</td><td>1日だけ預ける（<a href="/guide/pet-hotel-erabikata/">ホテルの選び方</a>）</td></tr>
<tr><td>知人に預ける</td><td>環境と相性を確認する</td></tr></table>
<h2>準備のポイント</h2>
<ul><li>荷造りは、早めに少しずつ進める</li><li>ドアや窓の開閉に注意し、脱走を防ぐ</li><li>新居では、トイレやベッドを先に設置する</li><li>迷子対策として、情報の更新を確認する</li></ul>
<h2>進め方</h2>
<ol class="steps"><li>引っ越し日の預け先を、早めに決める</li><li>新居の安全を確認してから、ペットを迎える</li><li>しばらくは、様子を見ながら慣らす</li></ol>
<p>通院の付き添いなどは<a href="/guide/hikkoshi-tsuin-tsukisoi/">引っ越し・通院の付き添い</a>もご覧ください。</p>
''')

art('pet-mimawari-hindo-kangaekata','シッターの訪問は1日何回がよい？ペットの種類・年齢別の考え方',
 'ペットシッターの訪問回数を決めるときの考え方を、犬・猫・小動物、年齢や持病の有無などの条件別に整理しました。',
 '''<div class="summary"><b>結論：</b>訪問回数は、<b>ペットの種類・年齢・健康状態・留守にする日数</b>で変わります。目安は一律ではないため、事前の打ち合わせで、シッターと相談して決めましょう。</div>
<h2>条件別の考え方</h2>
<table><colgroup><col style="width:30%"><col style="width:70%"></colgroup>
<tr><th>条件</th><th>考え方</th></tr>
<tr><td>犬</td><td>散歩・トイレのため、回数を多めに考える（<a href="/guide/dog-sanpo-daiko/">散歩の代行</a>）</td></tr>
<tr><td>猫</td><td>食事・水・トイレの確認が中心（<a href="/guide/cat-rusuban/">猫の留守番</a>）</td></tr>
<tr><td>高齢・持病</td><td>回数や滞在時間を増やすことを検討する</td></tr>
<tr><td>小動物</td><td>環境の維持が中心（<a href="/guide/small-animal-rusuban/">小動物の留守番</a>）</td></tr></table>
<h2>決めるときの視点</h2>
<ul><li>ペットが、1回の訪問の間隔に耐えられるか</li><li>料金が、回数や時間でどう変わるか（<a href="/guide/price/">料金の目安</a>）</li><li>報告の方法と頻度</li></ul>
<h2>進め方</h2>
<ol class="steps"><li>ペットの日課と、留守の日数を整理する</li><li>シッターに希望と状況を伝え、提案を受ける</li><li>初回は、様子を見ながら調整する</li></ol>
<p>全体の流れは<a href="/guide/first-meeting/">事前打ち合わせ</a>もご覧ください。</p>
''')

art('koinu-rusuban-kangaekata','子犬の留守番はいつから？時間と預け方の考え方',
 '子犬を留守番させるときの時間の考え方と、慣らし方、シッターに頼む場合の伝えておきたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>子犬は、<b>長時間の留守番に向かない</b>ことが多く、月齢や健康状態に合わせて、短い時間から慣らすのが基本です。不安があるときは、かかりつけの獣医師に相談し、シッターなどの利用も検討しましょう。</div>
<h2>考え方のポイント</h2>
<table><colgroup><col style="width:26%"><col style="width:74%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>時間</td><td>短い時間から始め、様子を見ながら延ばす</td></tr>
<tr><td>環境</td><td>安全な空間で、誤飲しやすい物を置かない（<a href="/guide/inu-rusuban-goods/">留守番グッズの考え方</a>）</td></tr>
<tr><td>食事・トイレ</td><td>子犬は回数が多いため、日課を確認する</td></tr>
<tr><td>ワクチン</td><td>接種の状況を、獣医師に確認する</td></tr></table>
<h2>シッターに頼むとき</h2>
<ul><li>月齢と、ワクチンの状況を伝える</li><li>食事の回数・量、トイレの習慣を共有する</li><li>初回は事前打ち合わせで、様子を見てもらう（<a href="/guide/first-meeting/">事前打ち合わせ</a>）</li></ul>
<p>犬の留守番の全体は<a href="/guide/dog-rusuban/">犬の留守番</a>もご覧ください。</p>
''')

art('choukyuu-kyuka-pet-azukesaki','年末年始・長期休暇のペットの預け先｜早めに決めたいこと',
 '年末年始やお盆、ゴールデンウィークなどの長期休暇に、ペットの預け先を探すときの選択肢と、早めに確認したいことを整理しました。',
 '''<div class="summary"><b>結論：</b>長期休暇は、ペットホテルやシッターの予約が<b>早く埋まりやすい</b>時期です。日程が決まったら、預け先の候補を早めに確認しておきましょう。</div>
<h2>預け先の選択肢</h2>
<table><colgroup><col style="width:26%"><col style="width:74%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>シッター</td><td>自宅で過ごせる。訪問回数と料金を確認する（<a href="/guide/nenmatsu-nenshi-azukeru/">年末年始の預け方</a>）</td></tr>
<tr><td>ペットホテル</td><td>環境と、ワクチンなどの条件を確認する（<a href="/guide/pet-hotel-erabikata/">ペットホテルの選び方</a>）</td></tr>
<tr><td>動物病院</td><td>持病がある場合に検討する（<a href="/guide/doubutsu-byouin-azukari-kangaekata/">動物病院の預かり</a>）</td></tr></table>
<h2>早めにやること</h2>
<ol class="steps"><li>日程と、預けたい期間を確認する</li><li>候補に、空きと料金を問い合わせる</li><li>事前の打ち合わせや慣らしの日程を決める</li></ol>
<p class="note">料金や予約の受付時期は、サービスごとに異なります。直接ご確認ください。</p>
''')

art('neko-ryokou-tsureteiku-azukeru','猫は連れて行く？預ける？旅行のときの判断の考え方',
 '猫を連れて旅行するか、自宅で預けるかを考えるときの判断の考え方と、猫の性格・健康状態別の注意点を整理しました。',
 '''<div class="summary"><b>結論：</b>猫は環境の変化に敏感なため、<b>多くの場合、慣れた自宅でお世話を受ける</b>方法が負担になりにくいとされます。ただし、性格や健康状態、旅行の内容で判断が変わります。</div>
<h2>判断の視点</h2>
<table><colgroup><col style="width:26%"><col style="width:74%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>性格</td><td>環境の変化に強いか、人見知りか</td></tr>
<tr><td>健康状態</td><td>持病や投薬があるか（<a href="/guide/pet-kusuri-toyaku/">投薬の依頼</a>）</td></tr>
<tr><td>旅行の日数</td><td>日帰りか、数日か</td></tr>
<tr><td>移動手段</td><td>キャリーに慣れているか（<a href="/guide/cat-carrier-nareru/">キャリーに慣らす</a>）</td></tr></table>
<h2>自宅で預ける場合</h2>
<ul><li>食事・水・トイレの確認が、シッターの中心になる（<a href="/guide/cat-rusuban/">猫の留守番</a>）</li><li>日数が長い場合は、訪問回数を増やす</li></ul>
<p>全体の比較は<a href="/guide/hotel-vs-sitter/">ホテルとシッターの違い</a>もご覧ください。</p>
''')

art('sitter-keiyaku-kiyaku-kakunin','シッターに頼む前の契約・規約の確認｜キャンセル・事故・鍵の扱い',
 'ペットシッターに依頼する前に確認したい契約・規約の項目（キャンセル・事故時の対応・鍵の預かり・追加料金）を整理しました。',
 '''<div class="summary"><b>結論：</b>依頼の前に、<b>キャンセル・事故やけがの対応・鍵の扱い・追加料金</b>を、書面や画面で確認しておくと、トラブルを防ぎやすくなります。わからない点は、依頼前に質問しましょう。</div>
<h2>確認したい項目</h2>
<table><colgroup><col style="width:26%"><col style="width:74%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>キャンセル</td><td>期限と、料金の扱い</td></tr>
<tr><td>事故・けが</td><td>起きたときの連絡と、費用の考え方</td></tr>
<tr><td>鍵の扱い</td><td>預かりの方法と、返却のタイミング（<a href="/guide/kagi-azukekata-pet-sitter/">鍵の預け方</a>）</td></tr>
<tr><td>追加料金</td><td>延長・交通費・夜間などの条件（<a href="/guide/sitter-price-hikaku/">料金の比べ方</a>）</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>規約や料金表を読み、不明点をメモする</li><li>事前の打ち合わせで質問する（<a href="/guide/first-meeting/">事前打ち合わせ</a>）</li><li>合意した内容を、書面やメッセージで残す</li></ol>
<p>トラブルの予防は<a href="/guide/sitter-trouble-prevention/">シッターとのトラブルを防ぐには</a>もご覧ください。</p>
''')

art('pet-rouka-kaigo-rusuban','老いたペットの介護と留守番｜食事・排せつ・見守りで気をつけたいこと',
 '年を重ねたペットの介護が必要になったときの、留守番の考え方と、食事・排せつ・見守りで気をつけたいこと、シッターに伝えたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>介護が必要なペットは、<b>留守にする時間を短くし、食事・排せつ・体位の変換</b>の対応を、お世話をする人にきちんと伝えることが大切です。体調に不安があるときは、獣医師に相談しましょう。</div>
<h2>気をつけたいこと</h2>
<table><colgroup><col style="width:26%"><col style="width:74%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>食事・水</td><td>食べやすい形や、介助の方法</td></tr>
<tr><td>排せつ</td><td>失敗しやすい場合の、掃除やシートの工夫</td></tr>
<tr><td>体の向き・床ずれ</td><td>寝たきりの場合の、体位の変換</td></tr>
<tr><td>見守り</td><td>カメラや、訪問の回数（<a href="/guide/pet-camera-rusuban-tsukaikata/">ペットカメラ</a>）</td></tr></table>
<h2>シッターに頼むとき</h2>
<ul><li>介護の内容を、具体的に伝える（<a href="/guide/senior-dog-rusuban-azukekata/">老犬の預け方</a>、<a href="/guide/senior-cat-rusuban/">老猫の留守番</a>）</li><li>対応できる範囲を、事前に確認する</li><li>緊急時の連絡先を共有する（<a href="/guide/pet-emergency-rusuban/">緊急時の備え</a>）</li></ul>
<p class="note">医療的な処置が必要な場合は、シッターが対応できないことがあります。獣医師やシッターと相談してください。</p>
''')

art('tatou-neko-azukekata-kangaekata','多頭飼いの猫を預けるときの考え方｜相性・環境・シッターへの伝え方',
 '猫を複数飼っているときの、留守番やシッターの利用で気をつけたい相性・環境・伝えておきたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>多頭飼いの猫は、<b>相性や、食事・トイレの数</b>を整理して伝えると、シッターもお世話をしやすくなります。環境を変えない自宅での留守番を、まず検討しましょう。</div>
<h2>整理しておきたいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>猫同士の相性</td><td>仲が悪い組み合わせや、別々にする必要があるか</td></tr>
<tr><td>食事</td><td>猫ごとの量、種類、食べるペース</td></tr>
<tr><td>トイレ</td><td>数と場所、掃除の頻度</td></tr>
<tr><td>体調・薬</td><td>猫ごとの持病や、投薬の方法</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>猫ごとの特徴をメモにまとめる</li><li>初回の打ち合わせで、シッターに顔合わせをしてもらう（<a href="/guide/first-meeting/">初回の打ち合わせ</a>）</li><li>訪問の回数と時間を、猫の数に合わせて相談する</li></ol>
<p class="note">頭数が多い場合は、料金や対応の条件が変わることがあります。事前に確認してください。</p>
<p>基本の考え方は<a href="/guide/tatou-gai-sitter/">多頭飼いのシッター利用</a>や<a href="/guide/cat-tato-rusuban/">多頭の猫の留守番</a>もご覧ください。</p>
''')

art('pet-doukou-dekinai-ryokou','ペットを連れて行けない旅行の備え｜預け先の選び方と準備',
 'ペットを連れて行けない旅行のときの、預け先の選び方と、出発前に準備しておきたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>連れて行けない旅行では、<b>預け先の種類と日程の余裕</b>が大切です。ペットの性格や健康状態に合う方法を、早めに決めておきましょう。</div>
<h2>預け先の種類</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>方法</th><th>考え方</th></tr>
<tr><td>自宅で留守番＋訪問</td><td>環境を変えずにすむ。訪問の回数を相談（<a href="/guide/dog-rusuban/">犬の留守番</a>）</td></tr>
<tr><td>ペットホテル</td><td>預かり設備がある。ワクチンなどの条件を確認（<a href="/guide/pet-hotel-erabikata/">ペットホテルの選び方</a>）</td></tr>
<tr><td>知人・家族</td><td>お世話の方法を、書面で渡す</td></tr></table>
<h2>出発前の準備</h2>
<ol class="steps"><li>預け先を、日程が決まったら早めに予約する</li><li>食事・薬・かかりつけの病院の情報を、メモにまとめる</li><li>緊急時の連絡先を共有する（<a href="/guide/pet-emergency-rusuban/">緊急時の備え</a>）</li></ol>
<p>全体の準備は<a href="/guide/travel-pet-checklist/">旅行前のチェックリスト</a>もご覧ください。</p>
''')

art('pet-mae-yoyaku-kikan','ペットの預け先はいつまでに予約する？｜繁忙期の考え方',
 'ペットホテルやシッターの予約の時期と、年末年始・連休などの繁忙期に早めに動く理由を整理しました。',
 '''<div class="summary"><b>結論：</b>連休や年末年始は、預け先が埋まりやすくなります。<b>日程が決まったら、できるだけ早く</b>問い合わせるのが基本です。</div>
<h2>早めに動きたい時期</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>時期</th><th>考え方</th></tr>
<tr><td>年末年始</td><td>受付の日程が限られることがある（<a href="/guide/nenmatsu-nenshi-azukeru/">年末年始の預け方</a>）</td></tr>
<tr><td>大型連休</td><td>早い段階で、予約が埋まることがある</td></tr>
<tr><td>お盆・夏休み</td><td>暑さへの対応も、あわせて確認</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>旅行や帰省の日程が決まったら、すぐ問い合わせる</li><li>初回利用は、打ち合わせや面談の日程も確保する</li><li>予約の変更・取消の条件を確認する</li></ol>
<p class="note">受付の期間や条件は、事業者ごとに異なります。各事業者に最新の内容をご確認ください。</p>
<p>預け方の選択は<a href="/guide/hotel-vs-sitter/">ホテルとシッターの違い</a>もご覧ください。</p>
''')

art('pet-tobira-dasshutsu-rusuban','留守番中のペットの脱走を防ぐ｜玄関・窓・ベランダの確認',
 '留守番やシッターの訪問のときに起きやすい、ペットの脱走を防ぐための玄関・窓・ベランダの確認ポイントを整理しました。',
 '''<div class="summary"><b>結論：</b>脱走は、<b>ドアや窓を開ける一瞬</b>に起きやすくなります。出発前に、出入口の安全を点検し、シッターにも伝えておきましょう。</div>
<h2>確認したい場所</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>場所</th><th>考え方</th></tr>
<tr><td>玄関</td><td>ドアの開閉時に飛び出さないよう、仕切りを設ける</td></tr>
<tr><td>窓・網戸</td><td>鍵と、網戸の外れやすさを確認</td></tr>
<tr><td>ベランダ</td><td>柵の隙間や、足場になる物がないか</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>出発前に、出入口を点検する</li><li>シッターに、出入りの手順を伝える（<a href="/guide/kagi-azukekata-pet-sitter/">鍵の預け方</a>）</li><li>迷子対策（名札・マイクロチップ）を確認する</li></ol>
<p>防犯面は<a href="/guide/rusuban-bouhan-pet-ie/">留守番中の防犯</a>、緊急時は<a href="/guide/pet-emergency-rusuban/">緊急時の備え</a>もご覧ください。</p>
''')

art('pet-kyoumi-shiiku-shitsuke-taiou','シッターに伝えたいペットの性格・しつけ｜初回の打ち合わせメモ',
 'シッターにペットの性格やしつけの状況を伝えるときの、初回の打ち合わせメモの作り方と、書いておきたい項目を整理しました。',
 '''<div class="summary"><b>結論：</b>性格やくせは、<b>具体的な場面とあわせて</b>メモにすると伝わりやすくなります。初回の打ち合わせの前に、書き出しておきましょう。</div>
<h2>メモに書きたいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>書き方の例</th></tr>
<tr><td>苦手なこと</td><td>来客、掃除機、散歩中の他の犬など</td></tr>
<tr><td>好きなこと</td><td>おもちゃ、ごほうび、遊び方</td></tr>
<tr><td>しつけ</td><td>「待て」「おいで」など、通じる声かけ</td></tr>
<tr><td>体調・習慣</td><td>食事の時間、散歩のコース、薬</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>家族で、気づいていることを出し合う</li><li>メモを打ち合わせの前に、シッターに共有する</li><li>初回の顔合わせで、実際の様子を見てもらう（<a href="/guide/first-meeting/">初回の打ち合わせ</a>）</li></ol>
<p>依頼前の確認は<a href="/guide/sitter-sagashikata-chuui/">シッター探しの注意点</a>もご覧ください。</p>
''')

art('sitter-kuchikomi-mikata','シッターの口コミの見方｜評価の数字だけで決めないための確認点',
 'ペットシッターを探すときの口コミや評価の見方と、数字だけで判断しないための確認ポイントを整理しました。',
 '''<div class="summary"><b>結論：</b>口コミは<b>参考の一つ</b>です。評価の数字だけでなく、<b>自分のペットの状況に近い内容か</b>を見て、最終的には打ち合わせで確かめましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>内容の具体性</td><td>どんな場面で、何をしてもらったか</td></tr><tr><td>ペットの種類・状況</td><td>自分の家と近い条件か</td></tr><tr><td>件数と時期</td><td>古い口コミだけでないか</td></tr><tr><td>運営側の返信</td><td>トラブルへの対応の姿勢</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>口コミで、気になる点を書き出す</li><li>問い合わせのときに、その点を質問する（<a href="/guide/sitter-sagashikata-chuui/">シッター探しの注意点</a>）</li><li>初回の打ち合わせで、実際の対応を確認する（<a href="/guide/first-meeting/">初回の打ち合わせ</a>）</li></ol>
<p>トラブルの予防は<a href="/guide/sitter-trouble-prevention/">トラブル予防</a>、契約の確認は<a href="/guide/sitter-keiyaku-kiyaku-kakunin/">契約・規約の確認</a>もご覧ください。</p>
''')

art('tori-usagi-kisetsu-taisaku','鳥・うさぎの季節ごとの留守番対策｜暑さ・寒さで気をつけたいこと',
 '鳥やうさぎを留守番させるときの、夏の暑さ・冬の寒さへの対策と、シッターに伝えたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>鳥やうさぎは<b>温度の変化に敏感</b>です。長く留守にするときは、<b>室温の管理方法</b>を決め、お世話をする人にも具体的に伝えましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>夏</td><td>直射日光を避け、風通しと室温を確認</td></tr><tr><td>冬</td><td>すきま風を防ぎ、保温の方法を確認</td></tr><tr><td>飲み水・食事</td><td>量と、取り替えのタイミング</td></tr><tr><td>様子の確認</td><td>体調の変化に気づくポイント</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段の室温と、ペットの様子をメモにまとめる</li><li>シッターに、温度管理の方法を伝える（<a href="/guide/rabbit-bird-sitter/">うさぎ・鳥のシッター</a>）</li><li>訪問の回数と時間を相談する</li></ol>
<p class="note">種類や個体によって適した環境は異なります。かかりつけの獣医師にも相談してください。</p>
<p>室温の考え方は<a href="/guide/pet-kion-natsu-fuyu-rusuban/">夏・冬の留守番の室温</a>、小動物全般は<a href="/guide/small-animal-rusuban/">小動物の留守番</a>もご覧ください。</p>
''')

art('kisei-pet-azukekata','帰省のときのペットの預け方｜連れて行く・預けるを決める考え方',
 '帰省のときに、ペットを連れて行くか預けるかを決める考え方と、預け先ごとの確認点を整理しました。',
 '''<div class="summary"><b>結論：</b>帰省では、<b>移動の負担と、滞在先の環境</b>を見て、連れて行くか預けるかを決めます。預ける場合は、日程が決まったら早めに動きましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>連れて行く場合</td><td>移動時間、滞在先でのルール、ペットの性格</td></tr><tr><td>自宅で留守番</td><td>訪問のシッターを利用する</td></tr><tr><td>ホテルに預ける</td><td>予約の時期と、ワクチンなどの条件</td></tr><tr><td>家族・知人</td><td>お世話の方法を、書面で渡す</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>帰省の日程が決まったら、預け先を探す</li><li>ペットの性格に合う方法を選ぶ（<a href="/guide/hotel-vs-sitter/">ホテルとシッターの違い</a>）</li><li>お世話のメモと、緊急時の連絡先を用意する（<a href="/guide/pet-emergency-rusuban/">緊急時の備え</a>）</li></ol>
<p>年末年始は<a href="/guide/nenmatsu-nenshi-azukeru/">年末年始の預け方</a>、旅行前の準備は<a href="/guide/travel-pet-checklist/">旅行前のチェックリスト</a>もご覧ください。</p>
''')

art('pet-taichou-henka-houkoku-kikata','留守番中のペットの体調変化｜シッターからの報告の受け取り方',
 '留守番中にペットの体調が変わったときの、シッターからの報告の受け取り方と、対応を決めておく考え方を整理しました。',
 '''<div class="summary"><b>結論：</b>体調の変化が起きたときのために、<b>連絡の方法と、判断の基準</b>を先に決めておくと安心です。写真や動画つきの報告を依頼しておきましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>連絡の方法</td><td>電話・メッセージなど、すぐ見られる手段</td></tr><tr><td>報告の内容</td><td>食欲・排せつ・元気・写真</td></tr><tr><td>判断の基準</td><td>どの状態になったら病院へ連れて行くか</td></tr><tr><td>病院の情報</td><td>かかりつけの連絡先と、診察の方法</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段の様子をメモにまとめて、シッターに共有する</li><li>緊急時の連絡先と、判断の基準を決める（<a href="/guide/pet-emergency-rusuban/">緊急時の備え</a>）</li><li>報告の形式を、事前に相談する（<a href="/guide/sitter-houkoku-shashin-kakunin/">報告・写真の確認</a>）</li></ol>
<p class="note">体調の判断は、かかりつけの獣医師に相談してください。</p>
<p>投薬が必要なときは<a href="/guide/pet-kusuri-toyaku/">薬の投与</a>もご覧ください。</p>
''')

art('pet-azukeru-mae-kenkou-kakunin','ペットを預ける前の健康確認｜予防やチェックの準備',
 'ペットホテルやシッターを利用する前に、確認しておきたい健康面の準備と、預け先に伝えたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>預ける前に、<b>健康状態と予防の記録</b>を確認しておくと、預け先も安心して受け入れられます。条件は預け先ごとに異なるため、早めに問い合わせましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>予防の記録</td><td>ワクチンなどの接種の記録</td></tr><tr><td>持病・薬</td><td>現在の状態と、投薬の方法</td></tr><tr><td>食事</td><td>量・種類・アレルギー</td></tr><tr><td>性格・くせ</td><td>苦手なことや、注意点</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>かかりつけの病院で、健康状態を確認する</li><li>預け先に、必要な書類や条件を聞く（<a href="/guide/pet-hotel-erabikata/">ペットホテルの選び方</a>）</li><li>情報を一枚のメモにまとめて渡す</li></ol>
<p class="note">必要な書類や条件は、預け先ごとに異なります。事前にご確認ください。</p>
<p>預ける全般は<a href="/guide/travel-pet-checklist/">旅行前のチェックリスト</a>、初回の確認は<a href="/guide/first-meeting/">初回の打ち合わせ</a>もご覧ください。</p>
''')

art('sitter-ryoukin-uchiwake','ペットシッターの料金の内訳｜基本料金と追加料金の見方',
 'ペットシッターの見積で確認したい、基本料金・追加料金・交通費などの内訳と、比べるときの考え方を整理しました。',
 '''<div class="summary"><b>結論：</b>料金は<b>金額の総額だけでなく、何が含まれているか</b>で比べるのが基本です。訪問の時間、頭数、追加の作業の扱いを、見積の段階で確認しましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>基本料金</td><td>訪問1回あたりの時間と、含まれる作業（ごはん・水・トイレ・遊びなど）</td></tr><tr><td>追加料金</td><td>頭数、投薬、夜間・早朝、年末年始などの扱い</td></tr><tr><td>交通費</td><td>訪問先までの費用が含まれるかどうか</td></tr><tr><td>キャンセル</td><td>直前の変更やキャンセルの条件</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>同じ条件（日数・回数・頭数）で、複数の見積を取る</li><li>項目ごとに、含まれる作業と追加になる作業を書き出す</li><li>不明な点は、依頼の前に質問して文面で残す（<a href="/guide/sitter-price-hikaku/">料金の比べ方</a>）</li></ol>
<p class="note">料金は事業者ごとに異なります。個別の金額は、見積でご確認ください。</p>
<p>料金の全体像は<a href="/guide/price/">料金の考え方</a>、契約の確認は<a href="/guide/sitter-keiyaku-kiyaku-kakunin/">契約・規約の確認</a>もご覧ください。</p>
''')

art('pet-rusuban-jikan-nagasa-kangaekata','ペットのお留守番は何時間まで？長さを考えるときの目安',
 '犬や猫のお留守番の時間の長さを考えるときの、年齢・性格・環境による違いと、長くなるときの備えを整理しました。',
 '''<div class="summary"><b>結論：</b>お留守番の長さに、<b>一律の正解はありません</b>。年齢・体調・性格・室内の環境で変わるため、長くなるときは見守りや訪問を組み合わせて考えましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>年齢</td><td>子犬・子猫、高齢のペットは、短い間隔での確認が望ましい場合があります</td></tr><tr><td>体調</td><td>持病や投薬があるときは、獣医師に相談</td></tr><tr><td>環境</td><td>室温・水・トイレ・安全な過ごし場所</td></tr><tr><td>性格</td><td>分離不安や、いたずらの傾向</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段の留守番の長さと、そのときの様子を記録する</li><li>長くなる日は、見守りカメラやシッターの訪問を検討する（<a href="/guide/pet-camera-rusuban-tsukaikata/">見守りカメラ</a>）</li><li>室温と水の量を、出発前に確認する</li></ol>
<p class="note">体調に不安があるときは、かかりつけの獣医師にご相談ください。</p>
<p>見回りの頻度は<a href="/guide/pet-mimawari-hindo-kangaekata/">見回りの頻度</a>、<a href="/guide/dog-rusuban/">犬のお留守番</a>もご覧ください。</p>
''')

art('pet-jidou-kyuujiki-tsukaikata','自動給餌器でお留守番｜使うときの注意と、シッターとの併用',
 '自動給餌器を使ってペットに留守番をしてもらうときの注意点と、シッターの訪問と組み合わせる考え方を整理しました。',
 '''<div class="summary"><b>結論：</b>自動給餌器は<b>ごはんの時間を保つ助け</b>になりますが、体調の確認はできません。数日以上の留守では、訪問での確認と組み合わせると安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>試運転</td><td>旅行の前に、数日かけて普段の食事の時間で試す</td></tr><tr><td>故障への備え</td><td>停電・つまり・電池切れの可能性を考える</td></tr><tr><td>水の確保</td><td>給水器の量と、清潔さ</td></tr><tr><td>確認できないこと</td><td>食欲・排せつ・元気は、機械では分からない</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>出発の1週間ほど前から、実際の食事で使ってみる</li><li>残量や動作を、見守りカメラなどで確認できるようにする</li><li>日数が長いときは、シッターの訪問を併用する（<a href="/guide/hotel-vs-sitter/">ホテルとシッターの違い</a>）</li></ol>
<p class="note">食事の量や種類は、かかりつけの獣医師の指示に従ってください。</p>
<p>水・ごはんの管理は<a href="/guide/cat-gohan-mizu-rusuban/">猫のごはんと水</a>もご覧ください。</p>
''')

art('sitter-yoyaku-cancel-kangaekata','ペットシッターの予約変更・キャンセル｜決めておきたいルール',
 'ペットシッターの予約を変更・キャンセルするときの、確認したい条件と、依頼前に聞いておきたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>予定が変わることに備えて、<b>変更・キャンセルの条件</b>は、依頼の前に確認しておくのが基本です。期限や費用のルールは事業者ごとに異なります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>連絡の期限</td><td>何日前までなら変更・キャンセルできるか</td></tr><tr><td>費用</td><td>期限を過ぎたときの扱い</td></tr><tr><td>天候・体調</td><td>荒天やペットの体調不良のときの扱い</td></tr><tr><td>連絡手段</td><td>変更を伝える方法と、返信までの目安</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>申込みの前に、規約やサイトで条件を読む</li><li>不明な点は、文面で質問して記録しておく</li><li>予定が変わりそうなときは、早めに連絡する（<a href="/guide/sitter-keiyaku-kiyaku-kakunin/">契約・規約の確認</a>）</li></ol>
<p class="note">条件は事業者ごとに異なります。個別の内容は、事前にご確認ください。</p>
<p>契約のトラブルを防ぐには<a href="/guide/sitter-trouble-prevention/">トラブル予防</a>もご覧ください。</p>
''')

art('pet-azukesaki-hikaku-hyou-tsukurikata','ペットの預け先を比べる表の作り方｜ホテル・シッター・病院',
 'ペットの預け先を比べるときに、条件を表にまとめる方法と、見る項目の例を整理しました。',
 '''<div class="summary"><b>結論：</b>預け先は、<b>同じ項目で並べて比べる</b>と決めやすくなります。料金だけでなく、ペットの負担や、体調への対応も一緒に見ましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>預け方</td><td>自宅で見てもらうか、施設に預けるか</td></tr><tr><td>費用</td><td>総額と、追加になる項目</td></tr><tr><td>体調への対応</td><td>急変時の連絡と、病院との連携</td></tr><tr><td>事前準備</td><td>書類・健康確認・打ち合わせの有無</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>候補を2〜3つに絞る</li><li>項目を決めて、同じ表に書き入れる</li><li>迷う点は問い合わせて、回答を表に足す（<a href="/guide/pet-hotel-erabikata/">ペットホテルの選び方</a>）</li></ol>
<p class="note">条件は預け先ごとに異なります。最新の内容は、各事業者へご確認ください。</p>
<p>違いの全体像は<a href="/guide/hotel-vs-sitter/">ホテルとシッターの違い</a>、<a href="/guide/doubutsu-byouin-azukari-kangaekata/">動物病院での預かり</a>もご覧ください。</p>
''')

art('dog-sanpo-ame-yuki-taiou','雨の日・雪の日の犬の散歩代行｜天候が悪いときの決めごと',
 '犬の散歩代行を頼むときに、雨や雪など天候が悪い日の対応を、事前に決めておく考え方を整理しました。',
 '''<div class="summary"><b>結論：</b>天候が悪い日は、<b>散歩の時間を短くするか、室内で過ごすか</b>を、依頼の前に決めておくと安心です。対応は事業者ごとに異なるため、確認しましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>悪天候の対応</td><td>散歩を短くする・中止する・日を変える</td></tr><tr><td>濡れた後の世話</td><td>タオルで拭く場所と、足の汚れの扱い</td></tr><tr><td>室内の遊び</td><td>散歩の代わりに行う内容</td></tr><tr><td>連絡の方法</td><td>中止や変更を、いつ誰に伝えるか</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>天候が悪い日の対応を、依頼の前に質問する</li><li>中止や変更の連絡の方法と、費用の扱いを確認する（<a href="/guide/sitter-yoyaku-cancel-kangaekata/">予約変更・キャンセル</a>）</li><li>散歩の頻度と時間を決める（<a href="/guide/dog-sanpo-jikan-hindo/">散歩の時間と頻度</a>）</li></ol>
<p class="note">犬の体調や年齢で、適した散歩は変わります。心配なときは、かかりつけの獣医師にご相談ください。</p>
<p>散歩代行の全体は<a href="/guide/dog-sanpo-daiko/">犬の散歩代行</a>、留守番の注意は<a href="/guide/dog-rusuban/">犬のお留守番</a>もご覧ください。</p>
''')

art('pet-toilet-shitsuke-rusuban','留守番中のトイレの失敗｜預ける前に伝えておきたいこと',
 '留守番やシッターの利用中にトイレの失敗が起きたときの対応と、預ける前に伝えておきたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>トイレの失敗は、環境の変化で<b>普段より起きやすくなる</b>ことがあります。普段のくせと、失敗したときの対応を、シッターに伝えておきましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>普段のくせ</td><td>場所・時間・回数のパターン</td></tr><tr><td>環境の変化</td><td>留守番や来客で、落ち着かなくなる</td></tr><tr><td>失敗したとき</td><td>叱らずに片付ける、などの方針</td></tr><tr><td>体調のサイン</td><td>回数や様子が普段と違うとき</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段のトイレの様子を、メモにまとめる</li><li>失敗したときの対応の方針を、シッターに共有する（<a href="/guide/first-meeting/">初回の打ち合わせ</a>）</li><li>普段と違う様子は、報告してもらう（<a href="/guide/sitter-houkoku-shashin-kakunin/">報告・写真の確認</a>）</li></ol>
<p class="note">回数や様子が普段と大きく違うときは、獣医師にご相談ください。</p>
<p>体調の変化は<a href="/guide/pet-taichou-henka-houkoku-kikata/">体調変化の報告</a>、子犬の留守番は<a href="/guide/koinu-rusuban-kangaekata/">子犬の留守番</a>もご覧ください。</p>
''')

art('pet-osewa-card-memo-sakusei','ペットのお世話メモの作り方｜シッターに渡す情報の整理',
 'シッターやペットホテルに渡す、お世話メモの作り方と、書いておきたい項目を整理しました。',
 '''<div class="summary"><b>結論：</b>お世話メモは、<b>食事・トイレ・体調・性格・緊急連絡先</b>を一枚にまとめると、預け先が普段の様子をつかみやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>食事</td><td>量・回数・種類、与えてはいけない物</td></tr><tr><td>トイレ・散歩</td><td>場所・回数・時間</td></tr><tr><td>体調・薬</td><td>持病、投薬の方法と時間</td></tr><tr><td>性格・くせ</td><td>苦手なことや、落ち着く方法</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段の1日の流れを、書き出す</li><li>項目ごとに、一枚のメモにまとめる</li><li>打ち合わせで見せて、質問に答える（<a href="/guide/first-meeting/">初回の打ち合わせ</a>）</li></ol>
<p class="note">情報は変わることがあります。預ける前に、最新の内容に直しましょう。</p>
<p>健康面の準備は<a href="/guide/pet-azukeru-mae-kenkou-kakunin/">預ける前の健康確認</a>、投薬は<a href="/guide/pet-kusuri-toyaku/">薬の投与</a>もご覧ください。</p>
''')

art('sitter-houmon-jikantai-kimekata','シッターの訪問時間帯の決め方｜朝・昼・夜でどう違う？',
 'ペットシッターの訪問を、朝・昼・夜のどの時間帯にするかを考えるときの、ペットの生活リズムとの合わせ方を整理しました。',
 '''<div class="summary"><b>結論：</b>訪問の時間帯は、<b>ペットの食事や排せつのリズム</b>に合わせて決めると、負担が少なくなります。希望の時間帯が埋まっていることもあるため、早めに相談しましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>朝</td><td>ごはんとトイレの時間に合わせやすい</td></tr><tr><td>昼</td><td>日中が長い留守の合間の確認に向く</td></tr><tr><td>夜</td><td>夕食や夜のトイレに合わせる</td></tr><tr><td>回数</td><td>1日1回か、複数回か</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>ペットの1日のリズムを書き出す</li><li>訪問の回数と時間帯の希望を、事業者に伝える（<a href="/guide/pet-mimawari-hindo-kangaekata/">見回りの頻度</a>）</li><li>希望の日程が取れるかを、早めに確認する（<a href="/guide/pet-mae-yoyaku-kikan/">予約の時期</a>）</li></ol>
<p class="note">訪問の時間や回数は、事業者によって異なります。事前にご確認ください。</p>
<p>料金の考え方は<a href="/guide/sitter-ryoukin-uchiwake/">料金の内訳</a>、留守番の長さは<a href="/guide/pet-rusuban-jikan-nagasa-kangaekata/">留守番の長さ</a>もご覧ください。</p>
''')

art('sitter-hajimete-riyou-fuan-kaishou','初めてペットシッターを使う不安｜よくある心配と、確認の仕方',
 '初めてペットシッターを利用するときの不安と、事前に確認できること、安心して頼むための準備を整理しました。',
 '''<div class="summary"><b>結論：</b>初めての利用は、<b>不安に思う点を事前に書き出して、質問する</b>ことで解消しやすくなります。顔合わせや打ち合わせの機会を活用しましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>知らない人が家に入る</td><td>事前の顔合わせと、鍵の受け渡しの方法</td></tr><tr><td>ペットの様子</td><td>報告の方法と、写真の有無</td></tr><tr><td>もしものとき</td><td>緊急時の連絡と対応</td></tr><tr><td>費用</td><td>見積の内訳と、追加料金</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>不安な点を書き出して、質問リストにする</li><li>顔合わせで、人柄と対応を確認する（<a href="/guide/first-meeting/">初回の打ち合わせ</a>）</li><li>契約や規約の内容を読んで、不明点を確認する（<a href="/guide/sitter-keiyaku-kiyaku-kakunin/">契約・規約の確認</a>）</li></ol>
<p class="note">無理に決めず、納得できるまで質問しましょう。</p>
<p>選び方は<a href="/guide/sitter-sagashikata-chuui/">シッターの探し方の注意</a>、トラブル予防は<a href="/guide/sitter-trouble-prevention/">トラブル予防</a>もご覧ください。</p>
''')

art('inu-mudaboe-rusuban-taisaku','犬の留守番中の無駄吠え対策｜預ける前に確認しておきたいこと',
 '留守番中や預けている間の犬の吠えについて、原因の考え方と、シッターに伝えておきたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>吠えが気になるときは、<b>きっかけを書き出して、シッターに共有</b>しておくと対応しやすくなります。近隣への配慮も、事前に相談しましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>吠えるきっかけ</td><td>来客・物音・お留守番の不安など、気づいた場面</td></tr><tr><td>時間帯</td><td>よく吠える時間を伝える</td></tr><tr><td>日頃の対応</td><td>普段の声かけや落ち着かせ方</td></tr><tr><td>近隣への配慮</td><td>訪問時の出入りの注意</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段の吠える場面を、メモにまとめる</li><li>シッターに、きっかけと対応の方法を伝える（<a href="/guide/pet-osewa-card-memo-sakusei/">お世話カードの作り方</a>）</li><li>慣れない場合は、顔合わせで様子を見てもらう</li></ol>
<p class="note">吠えが強い、体調の変化が疑われるときは、獣医師に相談してください。</p>
<p><a href="/guide/inu-bunri-fuan-rusuban/">分離不安が心配なとき</a>、<a href="/guide/dog-rusuban/">犬の留守番</a>もご覧ください。</p>
''')

art('neko-itazura-rusuban-taisaku','猫の留守番中のいたずら対策｜部屋の安全を確認する',
 '猫の留守番で起こりがちな、かじる・倒す・入り込むなどのいたずらへの備えを、部屋の安全の観点から整理しました。',
 '''<div class="summary"><b>結論：</b>猫のいたずらは、<b>危ない物を先に片付けておく</b>ことで、事故を防ぎやすくなります。シッターにも、注意する場所を共有しましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>かじる物</td><td>コード類や観葉植物など、口に入ると危ない物</td></tr><tr><td>倒れる物</td><td>高い所の物や、不安定な置き物</td></tr><tr><td>入り込む場所</td><td>すき間や、閉じ込められそうな場所</td></tr><tr><td>窓・扉</td><td>脱走につながる開け閉めの確認</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>部屋を猫の目線で見直して、危ない物を片付ける</li><li>注意する場所を、シッターに伝える</li><li>留守中の様子を、写真や報告で確認する（<a href="/guide/sitter-houkoku-shashin-kakunin/">報告・写真の確認</a>）</li></ol>
<p class="note">植物など、猫に有害な物は種類があります。心配な物は、獣医師にご確認ください。</p>
<p><a href="/guide/cat-rusuban/">猫の留守番</a>、<a href="/guide/pet-tobira-dasshutsu-rusuban/">扉からの脱走対策</a>もご覧ください。</p>
''')

art('pet-azukesaki-kengaku-point','ペットの預け先を見学するときのポイント｜確認したいこと',
 'ペットホテルなど預け先を、事前に見学するときに確認したい点を整理しました。ペットの様子と設備を見る観点です。',
 '''<div class="summary"><b>結論：</b>預け先は、<b>可能なら事前に見学</b>し、環境・清潔さ・スタッフの対応を見て決めると、預けたあとの不安が減ります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>環境</td><td>静かさ、温度、ほかのペットとの距離</td></tr><tr><td>清潔さ</td><td>においや、掃除の様子</td></tr><tr><td>スタッフ</td><td>質問への答え方、ペットへの接し方</td></tr><tr><td>もしものとき</td><td>体調不良時の対応や連絡の流れ</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>見学できるか、事前に問い合わせる</li><li>チェックしたい点をメモして、見学する</li><li>比べて決める（<a href="/guide/pet-azukesaki-hikaku-hyou-tsukurikata/">預け先の比較表</a>）</li></ol>
<p class="note">見学の可否や条件は、施設ごとに異なります。事前にご確認ください。</p>
<p><a href="/guide/pet-hotel-erabikata/">ペットホテルの選び方</a>、<a href="/guide/hotel-vs-sitter/">ホテルとシッターの違い</a>もご覧ください。</p>
''')

art('pet-gohan-ryou-tsutaekata','ペットのごはんの量を、シッターへ伝える方法',
 '留守中や預けるときに、ごはんの種類・量・回数をシッターへ伝える方法を、書き方の例とあわせて整理しました。',
 '''<div class="summary"><b>結論：</b>ごはんは、<b>種類・量・回数・時間</b>をメモにして渡すと、行き違いを防げます。普段と違う指示は、特に具体的に書きましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>種類</td><td>フードの名前、おやつの扱い</td></tr><tr><td>量</td><td>1回の量。計量カップなど目安を決める</td></tr><tr><td>回数・時間</td><td>1日の回数と、時間帯</td></tr><tr><td>注意点</td><td>食べないとき、与えてはいけない物</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段のごはんの内容を、メモにまとめる</li><li>量が分かる目安を用意する</li><li>食べない・残すときの連絡方法を決める（<a href="/guide/pet-taichou-henka-houkoku-kikata/">体調変化の報告</a>）</li></ol>
<p class="note">療法食など、特別な食事は、かかりつけの獣医師の指示に沿って伝えてください。</p>
<p><a href="/guide/cat-gohan-mizu-rusuban/">猫のごはんと水</a>、<a href="/guide/pet-osewa-card-memo-sakusei/">お世話カード</a>もご覧ください。</p>
''')

art('pet-vaccine-shoumei-junbi','預ける前のワクチン証明の準備｜確認したいこと',
 'ペットホテルなどに預けるとき、ワクチンの証明を求められる場合の準備と、確認のしかたを整理しました。',
 '''<div class="summary"><b>結論：</b>ワクチンの証明は、<b>預け先によって求められる内容が違う</b>ため、予約のときに確認し、早めに準備しておきましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>求められるか</td><td>証明書の提出が必要か、預け先に確認</td></tr><tr><td>書類</td><td>接種した日が分かる書類を用意</td></tr><tr><td>期間</td><td>接種から預けるまでの期間の決まり</td></tr><tr><td>持ち物</td><td>提出の方法（原本・写しなど）</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>預け先に、必要な書類を聞く</li><li>手元の書類を探して、内容を確認する</li><li>不足があれば、かかりつけの動物病院に相談する</li></ol>
<p class="note">接種の時期や種類は、ペットの状態によります。かかりつけの獣医師にご相談ください。</p>
<p><a href="/guide/pet-azukeru-mae-kenkou-kakunin/">預ける前の健康確認</a>、<a href="/guide/pet-mae-yoyaku-kikan/">予約の時期</a>もご覧ください。</p>
''')

art('pet-tsume-brush-tsutaekata','ペットの爪切り・ブラッシングはどう伝える？｜シッターへのお願いの範囲',
 '留守中のお世話で、爪切りやブラッシングを頼むかどうかの考え方と、伝え方を整理しました。',
 '''<div class="summary"><b>結論：</b>爪切りやブラッシングは、<b>頼む範囲を先に決めて、嫌がる様子も含めて伝える</b>と、お願いしやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>頼むかどうか</td><td>日常のお世話に含めるか、別にするか</td></tr><tr><td>嫌がる様子</td><td>触られるのを嫌がる場所や、反応</td></tr><tr><td>頻度</td><td>普段のブラッシングの頻度</td></tr><tr><td>無理をしない</td><td>嫌がるときは、中止してよいと伝える</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段のケアの内容を、メモにまとめる</li><li>シッターに、頼むかどうかと範囲を相談する（<a href="/guide/pet-osewa-card-memo-sakusei/">お世話カードの作り方</a>）</li><li>嫌がるときの対応を、決めておく</li></ol>
<p class="note">爪切りなどは、けがにつながることもあります。難しいときは、動物病院やトリミングサロンに相談してください。</p>
<p><a href="/guide/sitter-ryoukin-uchiwake/">シッター料金の内訳</a>、<a href="/guide/sitter-okotowari-keisu/">お断りされるケース</a>もご覧ください。</p>
''')

art('pet-sanpo-route-tsutaekata','犬の散歩ルートを、シッターに伝える方法',
 '犬の散歩をシッターに頼むときの、ルートや注意点の伝え方を整理しました。',
 '''<div class="summary"><b>結論：</b>散歩は、<b>ルートと避けたい場所、時間の目安</b>を伝えておくと、安心して任せられます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>ルート</td><td>いつも歩く道と、距離の目安</td></tr><tr><td>避けたい場所</td><td>交通量の多い道、苦手な犬がいる場所</td></tr><tr><td>持ち物</td><td>リード・ハーネス・排泄物の袋</td></tr><tr><td>緊急時</td><td>迷子や体調不良のときの連絡</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>いつもの散歩の様子を、メモにする</li><li>避けたい場所と、苦手なものを伝える（<a href="/guide/dog-sanpo-daiko/">散歩代行の考え方</a>）</li><li>リードなどの使い方を、顔合わせで確認する</li></ol>
<p class="note">散歩中の脱走を防ぐため、首輪やハーネスの状態を、事前に確認してください。</p>
<p><a href="/guide/dog-sanpo-jikan-hindo/">散歩の時間と頻度</a>、<a href="/guide/dog-sanpo-ame-yuki-taiou/">雨・雪の日の散歩</a>もご覧ください。</p>
''')

art('tatou-inu-azukekata-kangaekata','多頭飼いの犬を預けるときの考え方｜ホームとシッターの選び方',
 '複数の犬を飼っている場合の、預け方の考え方と、シッターに伝えておきたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>多頭飼いの犬は、<b>犬同士の相性と、1頭ずつの性格</b>を伝えたうえで、預け方を選ぶと安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>犬同士の相性</td><td>一緒にいても落ち着くか。離す必要があるか</td></tr><tr><td>食事</td><td>ごはんの場所と、取り合いの有無</td></tr><tr><td>散歩</td><td>一緒に行くか、1頭ずつか</td></tr><tr><td>費用</td><td>頭数による料金の違い</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>それぞれの性格と、相性を整理する</li><li>シッターに、頭数での対応が可能かを確認する</li><li>料金の条件を、見積で確認する（<a href="/guide/sitter-price-hikaku/">料金の比べ方</a>）</li></ol>
<p class="note">頭数による追加の料金や、対応の可否は、シッターによって異なります。</p>
<p><a href="/guide/tatou-gai-sitter/">多頭飼いのシッター</a>、<a href="/guide/tatou-neko-azukekata-kangaekata/">多頭飼いの猫の預け方</a>もご覧ください。</p>
''')

art('fuyu-danbou-pet-rusuban-chuui','冬の留守番の暖房｜ペットの寒さ対策で確認したいこと',
 '冬にペットを留守番させるときの、暖房や寒さ対策で、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>冬の留守番は、<b>暖房器具の安全と、ペットが寒さを避けられる場所</b>を整えておくことが大切です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>暖房器具</td><td>倒れたり、かじったりしない配置か</td></tr><tr><td>温度</td><td>部屋の温度を、確認できる方法</td></tr><tr><td>寒さを避ける場所</td><td>ベッドや毛布の用意</td></tr><tr><td>水</td><td>凍る・減るなどのないよう確認</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>暖房器具の安全を、事前に見直す</li><li>ペットが移動できる、暖かい場所を用意する</li><li>留守中の確認の方法を、シッターに相談する（<a href="/guide/pet-kion-natsu-fuyu-rusuban/">夏冬の温度管理</a>）</li></ol>
<p class="note">暖房器具は、火災ややけどのおそれがあります。使い方に注意してください。</p>
<p><a href="/guide/pet-camera-rusuban-tsukaikata/">見守りカメラの使い方</a>、<a href="/guide/rusuban-bouhan-pet-ie/">留守番中の防犯</a>もご覧ください。</p>
''')

art('pet-kusuri-hokan-rusuban','ペットの薬の保管と、シッターへの渡し方',
 '留守中に薬が必要なペットについて、薬の保管と、シッターへの渡し方の確認点を整理しました。',
 '''<div class="summary"><b>結論：</b>薬は、<b>種類・量・時間・保管場所</b>をメモにして渡すと、与え間違いを防げます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>種類・量</td><td>薬の名前と、1回の量</td></tr><tr><td>時間</td><td>与える時間と、食事との関係</td></tr><tr><td>保管</td><td>置き場所と、温度の注意</td></tr><tr><td>与え方</td><td>嫌がるときのコツ、飲まないときの連絡</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>獣医師の指示を、メモにまとめる</li><li>与え方を、顔合わせで見せる（<a href="/guide/pet-kusuri-toyaku/">薬の投与の考え方</a>）</li><li>飲まなかったときの連絡方法を決める</li></ol>
<p class="note">薬の内容や量は、獣医師の指示に沿ってください。不明点は、動物病院に確認してください。</p>
<p><a href="/guide/pet-azukeru-mae-kenkou-kakunin/">預ける前の健康確認</a>、<a href="/guide/pet-emergency-rusuban/">緊急時の対応</a>もご覧ください。</p>
''')

art('pet-raihousha-rusuban-taiou','留守中に来客があるとき、ペットとシッターの対応で確認したいこと',
 '留守中に宅配や来客があるときの、ペットの安全とシッターへの伝え方の確認点を整理しました。',
 '''<div class="summary"><b>結論：</b>来客があるときは、<b>玄関での脱走防止と、出る・出ないの決まり</b>を先に伝えておくと安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>玄関の脱走</td><td>ドアを開けるときの注意と、ゲートの有無</td></tr><tr><td>出る・出ない</td><td>宅配などに出るかどうかの決まり</td></tr><tr><td>吠えやすさ</td><td>インターホンへの反応</td></tr><tr><td>事前の連絡</td><td>来客や配達の予定の共有</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>来客や配達の予定が分かれば、シッターに伝える</li><li>玄関での脱走を防ぐ方法を、顔合わせで確認する（<a href="/guide/pet-tobira-dasshutsu-rusuban/">扉からの脱走対策</a>）</li><li>出ない場合の対応を、メモに書く</li></ol>
<p class="note">鍵の扱いや立ち入りの範囲は、事前に書面などで確認しておくと安心です。</p>
<p><a href="/guide/kagi-azukekata-pet-sitter/">鍵の預け方</a>、<a href="/guide/inu-mudaboe-rusuban-taisaku/">留守番の無駄吠え対策</a>もご覧ください。</p>
''')

art('neko-toilet-suna-kanri-rusuban','猫のトイレ砂の管理｜留守中の交換とシッターへの伝え方',
 '猫のトイレ砂の種類や交換の頻度を、シッターへ伝えるときの確認点を整理しました。',
 '''<div class="summary"><b>結論：</b>猫は砂の種類や置き場所に敏感なので、<b>普段のやり方をそのまま伝える</b>ことが大切です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>砂の種類</td><td>普段使っている種類と置き場所</td></tr><tr><td>掃除の頻度</td><td>1日の回数と、処理の方法</td></tr><tr><td>予備</td><td>砂や袋の予備の場所</td></tr><tr><td>様子の変化</td><td>量や色が普段と違うときの連絡</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段のトイレの使い方を、メモにまとめる</li><li>予備の砂や袋の場所を、シッターに伝える</li><li>変化があったときの連絡方法を決める（<a href="/guide/pet-taichou-henka-houkoku-kikata/">体調変化の報告の決め方</a>）</li></ol>
<p class="note">排泄の様子が普段と違うときは、動物病院に相談してください。</p>
<p><a href="/guide/cat-rusuban/">猫の留守番</a>、<a href="/guide/pet-toilet-shitsuke-rusuban/">留守番中のトイレ</a>もご覧ください。</p>
''')

art('pet-azukesaki-cancel-kitei-kakunin','ペットの預け先のキャンセル規定｜予約前に確認したいこと',
 'ペットホテルやシッターを予約するときの、キャンセル規定の確認点を整理しました。',
 '''<div class="summary"><b>結論：</b>キャンセルは、<b>いつまでに連絡すれば無料か、料金がかかる条件</b>を予約前に確認しておくと安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>期限</td><td>何日前までなら無料か</td></tr><tr><td>料金</td><td>当日や直前の場合の負担</td></tr><tr><td>連絡方法</td><td>電話・メールなど、受け付けの方法</td></tr><tr><td>体調不良</td><td>ペットの体調が悪いときの扱い</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>予約前に、キャンセル規定を書面などで確認する</li><li>旅行や出張の予定が変わりやすい時期は、規定の条件も見て選ぶ（<a href="/guide/sitter-yoyaku-cancel-kangaekata/">予約とキャンセルの考え方</a>）</li><li>変更の連絡は、早めにする</li></ol>
<p class="note">規定の内容は、お店やシッターによって異なります。</p>
<p><a href="/guide/sitter-keiyaku-kiyaku-kakunin/">契約と規約の確認</a>、<a href="/guide/pet-hotel-erabikata/">ペットホテルの選び方</a>もご覧ください。</p>
''')

art('senior-dog-kaigo-tsutaekata','老犬の介護を、シッターへ伝える方法',
 '介護が必要な老犬を預けるときに、シッターへ伝えておきたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>老犬の介護は、<b>1日の流れと、してほしいこと・しないでほしいこと</b>を具体的に伝えるのが近道です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>食事</td><td>量・形状・与え方</td></tr><tr><td>排泄</td><td>トイレの介助の有無と、失敗したときの対応</td></tr><tr><td>寝床</td><td>床ずれを防ぐ工夫や、体位の変え方</td></tr><tr><td>通院・薬</td><td>持病と、かかりつけ医の情報</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>1日の世話の流れを、順番にメモにする</li><li>介助の方法を、顔合わせで見てもらう（<a href="/guide/senior-dog-rusuban-azukekata/">老犬の預け方</a>）</li><li>対応できるかどうかを、事前に確認する</li></ol>
<p class="note">介護の範囲や、対応の可否は、シッターによって異なります。かかりつけ医の指示を優先してください。</p>
<p><a href="/guide/pet-rouka-kaigo-rusuban/">老いたペットの留守番</a>、<a href="/guide/pet-kusuri-hokan-rusuban/">薬の保管と渡し方</a>もご覧ください。</p>
''')

art('kotori-fuyu-hoon-rusuban','小鳥の冬の保温｜留守番中に確認したいこと',
 '冬に小鳥を留守番させるときの、保温と見守りの確認点を整理しました。',
 '''<div class="summary"><b>結論：</b>小鳥は寒さの影響を受けやすいので、<b>温度の目安と、ケージの置き場所</b>を整えておくことが大切です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>温度</td><td>部屋の温度を、確認できる方法</td></tr><tr><td>保温器具</td><td>器具の安全と、やけどやコードへの注意</td></tr><tr><td>置き場所</td><td>すきま風や直射日光の当たらない場所</td></tr><tr><td>見守り</td><td>様子を確認する方法と、頻度</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>ケージの置き場所と、保温の方法を見直す</li><li>シッターに、鳥の扱いの経験を確認する（<a href="/guide/rabbit-bird-sitter/">うさぎ・鳥のシッター</a>）</li><li>変化があったときの連絡先を、決めておく</li></ol>
<p class="note">適切な温度は、種類や個体で異なります。かかりつけの獣医師に確認してください。</p>
<p><a href="/guide/tori-usagi-kisetsu-taisaku/">鳥・うさぎの季節対策</a>、<a href="/guide/fuyu-danbou-pet-rusuban-chuui/">冬の暖房の留守番</a>もご覧ください。</p>
''')

art('pet-takuhai-rusuban-taiou','留守中の宅配の受け取り｜ペットがいる家で確認したいこと',
 '留守中に宅配が届くときの、ペットの安全と、受け取りの決め方の確認点を整理しました。',
 '''<div class="summary"><b>結論：</b>宅配は、<b>玄関での脱走防止と、受け取りの方法</b>を決めておくと、ペットがいる家でも安心して頼めます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>受け取り方</td><td>置き配・宅配ボックス・日時指定など</td></tr><tr><td>インターホン</td><td>鳴ったときのペットの反応</td></tr><tr><td>玄関の扱い</td><td>ドアを開けるときの脱走への注意</td></tr><tr><td>シッターへの依頼</td><td>受け取りまで頼むかどうか</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>留守中の宅配は、できるだけ受け取り方を決めておく</li><li>玄関の脱走防止の方法を確認する（<a href="/guide/pet-tobira-dasshutsu-rusuban/">扉からの脱走対策</a>）</li><li>シッターに頼む場合は、範囲を事前に相談する</li></ol>
<p class="note">受け取りを頼む場合は、鍵や立ち入りの範囲を、事前に書面などで確認しておくと安心です。</p>
<p><a href="/guide/pet-raihousha-rusuban-taiou/">留守中の来客への対応</a>、<a href="/guide/kagi-azukekata-pet-sitter/">鍵の預け方</a>もご覧ください。</p>
''')

art('neko-tsumetogi-kagu-kizu-rusuban','猫の爪とぎと家具の傷｜留守番前に整えておきたいこと',
 '猫が留守中に爪とぎをするときの、家具の傷への備えと、シッターへの伝え方を整理しました。',
 '''<div class="summary"><b>結論：</b>爪とぎは、<b>やりやすい場所と素材を用意</b>しておくと、家具の傷を減らしやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>爪とぎの場所</td><td>普段よく使う場所と、素材</td></tr><tr><td>家具の保護</td><td>傷つけられたくない場所の対策</td></tr><tr><td>留守中の様子</td><td>普段と違う様子のとき、シッターへ伝える</td></tr><tr><td>爪の状態</td><td>伸びすぎていないか</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>爪とぎの場所と、好みの素材を確認する</li><li>傷つけられたくない場所を、カバーなどで保護する</li><li>普段のくせを、シッターへメモで伝える（<a href="/guide/pet-osewa-card-memo-sakusei/">お世話カードの作り方</a>）</li></ol>
<p class="note">爪とぎの好みは、猫によって異なります。気になるときは、動物病院に相談してください。</p>
<p><a href="/guide/neko-itazura-rusuban-taisaku/">猫のいたずら対策</a>、<a href="/guide/pet-tsume-brush-tsutaekata/">爪切りとブラッシングの伝え方</a>もご覧ください。</p>
''')

art('senior-cat-kaigo-tsutaekata','老猫の介護を、シッターへ伝える方法',
 '介護が必要な老猫を預けるときに、シッターへ伝えておきたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>老猫の介護は、<b>1日の流れと、してほしいこと・しないでほしいこと</b>を具体的に伝えると、安心して任せやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>食事・水</td><td>量・形状・与え方</td></tr><tr><td>排泄</td><td>トイレの介助の有無と、失敗したときの対応</td></tr><tr><td>寝床</td><td>落ち着ける場所と、段差の配慮</td></tr><tr><td>通院・薬</td><td>持病と、かかりつけ医の情報</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>1日の世話の流れを、順番にメモにする</li><li>介助の方法を、顔合わせで見てもらう（<a href="/guide/senior-cat-rusuban/">老猫の留守番</a>）</li><li>対応できるかどうかを、事前に確認する</li></ol>
<p class="note">介護の範囲や対応の可否は、シッターによって異なります。かかりつけ医の指示を優先してください。</p>
<p><a href="/guide/senior-dog-kaigo-tsutaekata/">老犬の介護の伝え方</a>、<a href="/guide/pet-kusuri-hokan-rusuban/">薬の保管と渡し方</a>もご覧ください。</p>
''')

art('usagi-fuyu-hoon-rusuban','うさぎの冬の留守番｜保温と見守りで確認したいこと',
 '冬にうさぎを留守番させるときの、温度管理と見守りの確認点を整理しました。',
 '''<div class="summary"><b>結論：</b>うさぎは暑さに弱い一方、冬は<b>急な冷え込みへの備えと、ケージの置き場所</b>の見直しが大切です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>温度</td><td>部屋の温度を、確認できる方法</td></tr><tr><td>置き場所</td><td>すきま風や、暖房の風が直接当たらない場所</td></tr><tr><td>保温用品</td><td>器具の安全と、かじられない工夫</td></tr><tr><td>見守り</td><td>様子を確認する方法と頻度</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>ケージの置き場所を、見直す</li><li>保温用品の安全を確認する（<a href="/guide/tori-usagi-kisetsu-taisaku/">鳥・うさぎの季節対策</a>）</li><li>変化があったときの連絡先を決める</li></ol>
<p class="note">適切な温度は、個体や環境で異なります。かかりつけの獣医師に確認してください。</p>
<p><a href="/guide/kotori-fuyu-hoon-rusuban/">小鳥の冬の保温</a>、<a href="/guide/rabbit-bird-sitter/">うさぎ・鳥のシッター</a>もご覧ください。</p>
''')

art('pet-yoru-rusuban-sugoshikata','夜の留守番｜ペットが夜を安心して過ごすための準備',
 '夜に家を空けるときの、ペットの過ごし方と、シッターに伝えておきたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>夜の留守番は、<b>照明・温度・寝床・夜間の見守り方法</b>を整えておくと、ペットが落ち着きやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>照明</td><td>真っ暗にするか、小さな明かりを残すか</td></tr><tr><td>温度</td><td>夜間の冷え込みや、暖房の扱い</td></tr><tr><td>寝床</td><td>普段の寝る場所を、変えない</td></tr><tr><td>見守り</td><td>夜間の確認の方法と、連絡手段</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段の夜の過ごし方を、メモにする</li><li>夜間の見守り方法を、シッターに相談する（<a href="/guide/pet-camera-rusuban-tsukaikata/">見守りカメラの使い方</a>）</li><li>緊急時の連絡先を、決めておく</li></ol>
<p class="note">夜間の対応は、シッターによって異なります。依頼の前に、範囲を確認してください。</p>
<p><a href="/guide/hizuke-ippaku-rusuban/">1泊の留守番</a>、<a href="/guide/pet-emergency-rusuban/">緊急時の対応</a>もご覧ください。</p>
''')

art('inu-rusuban-undou-busoku-taisaku','犬の留守番中の運動不足｜散歩と遊びで整えたいこと',
 '留守番が続く犬の運動不足について、散歩や遊びで整えたい点と、シッターへの伝え方を整理しました。',
 '''<div class="summary"><b>結論：</b>運動不足は、<b>留守番の前後の散歩と、室内での遊び</b>で補うと、落ち着いて過ごしやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>散歩</td><td>留守番の前後の時間と、量の目安</td></tr><tr><td>室内の遊び</td><td>知育おもちゃなど、安全に遊べる物</td></tr><tr><td>シッター</td><td>散歩の代行や、遊びの時間を頼むか</td></tr><tr><td>様子</td><td>落ち着きのなさや、いたずらの増減</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段の運動量を、メモにする</li><li>散歩の代行の有無を、シッターに相談する（<a href="/guide/dog-sanpo-daiko/">散歩代行の考え方</a>）</li><li>様子を見て、量を見直す</li></ol>
<p class="note">必要な運動量は、犬種や年齢で異なります。気になるときは、動物病院に相談してください。</p>
<p><a href="/guide/dog-sanpo-jikan-hindo/">散歩の時間と頻度</a>、<a href="/guide/inu-mudaboe-rusuban-taisaku/">留守番の無駄吠え対策</a>もご覧ください。</p>
''')

art('pet-azukesaki-mochimono-list-kakunin','ペットを預けるときの持ち物リスト｜ホテル・シッター別の考え方',
 'ペットを預けるときに用意したい持ち物を、ホテルとシッターの場合で整理しました。',
 '''<div class="summary"><b>結論：</b>持ち物は、<b>普段使っている物を中心に、必要な書類もまとめて</b>用意すると、預けたあとも落ち着きやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>食事</td><td>普段のフードと、予備の量</td></tr><tr><td>お世話用品</td><td>リード・ケージ・トイレ用品など</td></tr><tr><td>書類</td><td>ワクチン証明書など、必要な物</td></tr><tr><td>薬・連絡先</td><td>薬の説明と、緊急時の連絡先</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>預け先に、必要な持ち物を確認する</li><li>リストを作って、前日までにそろえる（<a href="/guide/pet-vaccine-shoumei-junbi/">ワクチン証明書の準備</a>）</li><li>名前を書いて、預ける物を整理する</li></ol>
<p class="note">持ち込める物や、預かれない物は、預け先によって異なります。事前にご確認ください。</p>
<p><a href="/guide/travel-pet-checklist/">旅行時のチェックリスト</a>、<a href="/guide/pet-hotel-erabikata/">ペットホテルの選び方</a>もご覧ください。</p>
''')

art('pet-hikkoshi-ato-rusuban-naraseru','引っ越し直後のペットの留守番｜環境の変化で気をつけたいこと',
 '引っ越しのあと、新しい家でペットを留守番させるときに、気をつけたい点を整理しました。',
 '''<div class="summary"><b>結論：</b>引っ越し直後は、<b>新しい環境に慣れるまで、短い留守番から</b>始めると、負担を減らしやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>慣れる時間</td><td>ペットが落ち着くまでの様子を見る</td></tr><tr><td>安全</td><td>脱走しやすい場所や、危険な物の確認</td></tr><tr><td>トイレ・寝床</td><td>普段の物を、早めに置く</td></tr><tr><td>留守番の時間</td><td>短い時間から、少しずつ延ばす</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>新しい家の安全を、先に確認する</li><li>普段使っている物を、同じように置く（<a href="/guide/pet-hikkoshi-junbi/">引っ越しの準備</a>）</li><li>短い留守番から、様子を見ながら延ばす</li></ol>
<p class="note">ペットの慣れる早さは、個体によって異なります。長く落ち着かないときは、動物病院に相談してください。</p>
<p><a href="/guide/pet-rusuban-jikan-nagasa-kangaekata/">留守番の時間の考え方</a>、<a href="/guide/pet-tobira-dasshutsu-rusuban/">扉からの脱走対策</a>もご覧ください。</p>
''')

art('neko-tatou-toilet-kazu-kangaekata','猫の多頭飼いのトイレの数｜留守番中に確認したいこと',
 '猫を複数飼っているときの、トイレの数や置き場所の考え方と、留守中の確認点を整理しました。',
 '''<div class="summary"><b>結論：</b>多頭飼いのトイレは、<b>頭数に合わせた数と、置き場所の分散</b>を考えると、トラブルを減らしやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>数</td><td>頭数に合わせて、余裕のある数を考える</td></tr><tr><td>置き場所</td><td>1か所に集めず、分散させる</td></tr><tr><td>掃除</td><td>留守中の掃除の頻度</td></tr><tr><td>様子</td><td>失敗や、体調の変化がないか</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>今のトイレの数と置き場所を、見直す</li><li>留守中の掃除の頻度を、シッターに相談する（<a href="/guide/tatou-neko-azukekata-kangaekata/">多頭飼いの猫の預け方</a>）</li><li>変化があったときの連絡方法を決める</li></ol>
<p class="note">猫によって、トイレの好みは異なります。排泄の様子が違うときは、動物病院に相談してください。</p>
<p><a href="/guide/neko-toilet-suna-kanri-rusuban/">猫のトイレ砂の管理</a>、<a href="/guide/pet-toilet-shitsuke-rusuban/">留守番中のトイレ</a>もご覧ください。</p>
''')

art('sitter-shikaku-toroku-kakunin-mikata','シッターの登録や経験の見方｜依頼の前に確認したいこと',
 'ペットシッターを選ぶときの、登録や経験の確認の仕方を整理しました。',
 '''<div class="summary"><b>結論：</b>シッターは、<b>登録の有無と、経験や対応の範囲</b>を、依頼の前に直接確認するのが基本です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>登録</td><td>動物取扱業の登録の有無を、確認する</td></tr><tr><td>経験</td><td>対応できる動物の種類と、経験</td></tr><tr><td>保険</td><td>万一のときの備えの有無</td></tr><tr><td>対応範囲</td><td>頼めること・頼めないこと</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>確認したい項目を、リストにする</li><li>登録や保険の有無を、直接質問する（<a href="/guide/registration/">動物取扱業の登録</a>）</li><li>顔合わせで、対応の範囲を確認する</li></ol>
<p class="note">確認の方法や、必要な登録は、制度で定められています。詳しくは、自治体の案内をご確認ください。</p>
<p><a href="/guide/sitter-sagashikata-chuui/">シッター探しの注意点</a>、<a href="/guide/first-meeting/">初回の顔合わせ</a>もご覧ください。</p>
''')

art('pet-rusuban-shitsudo-kangaekata','留守番中の部屋の湿度｜ペットが過ごしやすい環境づくり',
 '留守番中のペットのために、部屋の湿度をどう考えるかと、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>湿度は、<b>温度とあわせて、乾燥と蒸れの両方</b>に気を配ると、ペットが過ごしやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>乾燥</td><td>冬は、喉や皮膚への影響を考える</td></tr><tr><td>蒸れ</td><td>梅雨や夏は、湿気がこもらないようにする</td></tr><tr><td>温度</td><td>湿度とあわせて、温度も確認する</td></tr><tr><td>換気</td><td>留守中の空気の通り道</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段の部屋の湿度を、湿度計で確認する</li><li>エアコンや加湿器の使い方を決める（<a href="/guide/pet-kion-natsu-fuyu-rusuban/">夏と冬の温度管理</a>）</li><li>シッターに、確認してほしい点を伝える</li></ol>
<p class="note">適した環境は、動物の種類によって異なります。心配なときは、動物病院に相談してください。</p>
<p><a href="/guide/fuyu-danbou-pet-rusuban-chuui/">冬の暖房の注意</a>、<a href="/guide/pet-jidou-kyuujiki-tsukaikata/">自動給餌器の使い方</a>もご覧ください。</p>
''')

art('usagi-natsu-rusuban-taisaku','うさぎの夏の留守番｜暑さ対策で確認したいこと',
 'うさぎを夏に留守番させるときの、暑さ対策と、シッターへ伝えたい点を整理しました。',
 '''<div class="summary"><b>結論：</b>うさぎは暑さが苦手なため、<b>室温の管理と、水分の確保</b>を中心に準備しておくことが大切です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>室温</td><td>エアコンの設定と、日当たりの確認</td></tr><tr><td>水分</td><td>給水器の数と、水の量</td></tr><tr><td>ケージの位置</td><td>直射日光や、風の通りを確認</td></tr><tr><td>様子</td><td>食欲や、ぐったりしていないか</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>留守中の室温の管理方法を決める</li><li>水とフードの量を、余裕を持って用意する（<a href="/guide/rabbit-bird-sitter/">うさぎや鳥のシッター</a>）</li><li>変化があったときの連絡方法を決める</li></ol>
<p class="note">適した室温は、個体によって異なります。不安なときは、動物病院に相談してください。</p>
<p><a href="/guide/tori-usagi-kisetsu-taisaku/">うさぎや鳥の季節対策</a>、<a href="/guide/small-animal-rusuban/">小動物の留守番</a>もご覧ください。</p>
''')

art('sitter-hoken-kakunin-mikata','シッターの保険の確認の仕方｜万一のときの備えを聞く',
 'ペットシッターを選ぶときに、保険や補償について確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>保険は、<b>加入の有無と、補償の範囲</b>を、依頼の前に直接確認しておくのが基本です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>加入の有無</td><td>賠償責任の保険に入っているか</td></tr><tr><td>補償の範囲</td><td>どんな場合に対象になるか</td></tr><tr><td>手続き</td><td>万一のときの連絡と流れ</td></tr><tr><td>自分の保険</td><td>ペット保険の内容も確認する</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>聞きたいことを、リストにする</li><li>加入の有無と、補償の範囲を質問する（<a href="/guide/pet-hoken-shitteoku/">ペット保険の基礎知識</a>）</li><li>説明の内容を、書面などで残す</li></ol>
<p class="note">補償の内容は、シッターごと・保険ごとに異なります。分からない点は、遠慮なく質問してください。</p>
<p><a href="/guide/sitter-trouble-prevention/">トラブルを防ぐ考え方</a>、<a href="/guide/sitter-keiyaku-kiyaku-kakunin/">契約書や規約の確認</a>もご覧ください。</p>
''')

art('pet-azukesaki-shokai-houmon-kakunin','預け先を初めて訪れるとき｜見学で確認したいこと',
 'ペットの預け先を初めて訪れるときに、確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>初めての預け先は、<b>見学の場で、環境と対応の両方</b>を確認しておくと、預けたあとの不安を減らせます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>環境</td><td>清潔さや、スペースの広さ</td></tr><tr><td>対応</td><td>お世話の流れと、連絡の方法</td></tr><tr><td>ペットの様子</td><td>慣れそうかどうか</td></tr><tr><td>条件</td><td>料金・時間・キャンセルのルール</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>見学の予約をして、質問を整理する</li><li>ペットと一緒に行ける場合は、様子を見る（<a href="/guide/pet-azukesaki-kengaku-point/">預け先の見学のポイント</a>）</li><li>複数の候補を、同じ項目で比べる</li></ol>
<p class="note">見学の可否や、条件は、預け先によって異なります。事前にご確認ください。</p>
<p><a href="/guide/pet-azukesaki-hikaku-hyou-tsukurikata/">預け先の比較表の作り方</a>、<a href="/guide/hotel-vs-sitter/">ホテルとシッターの違い</a>もご覧ください。</p>
''')

art('pet-azukeru-aida-renraku-houhou-kimekata','預けている間の連絡方法｜写真や報告の頻度を決める',
 'ペットを預けている間の、連絡の方法や報告の頻度について、決めておきたい点を整理しました。',
 '''<div class="summary"><b>結論：</b>連絡は、<b>方法・頻度・緊急時の対応</b>を、預ける前に決めておくと、お互いに安心して過ごせます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>方法</td><td>メッセージやアプリなど、使う手段</td></tr><tr><td>頻度</td><td>毎回か、1日に1回かなど</td></tr><tr><td>内容</td><td>写真・食事・排泄などの報告</td></tr><tr><td>緊急時</td><td>すぐに連絡がほしい場面と、連絡先</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>希望する連絡の方法と頻度を、整理する</li><li>シッターや預け先に、事前に伝える（<a href="/guide/sitter-houkoku-shashin-kakunin/">報告や写真の確認</a>）</li><li>緊急時の連絡先を、共有する</li></ol>
<p class="note">連絡の対応は、預け先によって異なります。事前に、できる範囲を確認してください。</p>
<p><a href="/guide/pet-taichou-henka-houkoku-kikata/">体調の変化の聞き方</a>、<a href="/guide/pet-emergency-rusuban/">留守番中の緊急時</a>もご覧ください。</p>
''')

art('inu-natsu-sanpo-rusuban-chuui','夏の犬の散歩と留守番｜暑さで気をつけたいこと',
 '夏に犬を散歩させるときや、留守番をさせるときに、暑さで気をつけたい点を整理しました。',
 '''<div class="summary"><b>結論：</b>夏の犬は、<b>散歩の時間帯と、地面の熱さ</b>に気を配ることが大切です。留守番では、室温と水分も忘れずに確認しましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>時間帯</td><td>朝や夜など、涼しい時間に行く</td></tr><tr><td>地面</td><td>アスファルトの熱さを、手で確かめる</td></tr><tr><td>水分</td><td>散歩や留守番中の水の用意</td></tr><tr><td>様子</td><td>息が荒い・ぐったりしていないか</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>散歩の時間帯を、涼しいときに変える</li><li>地面の熱さを確認してから歩く（<a href="/guide/dog-sanpo-jikan-hindo/">散歩の時間と頻度</a>）</li><li>留守番中の室温を整える（<a href="/guide/pet-kion-natsu-fuyu-rusuban/">夏と冬の温度管理</a>）</li></ol>
<p class="note">暑さへの強さは、犬種や年齢で異なります。様子がおかしいときは、すぐに動物病院に相談してください。</p>
<p><a href="/guide/dog-sanpo-ame-yuki-taiou/">雨や雪の日の散歩</a>、<a href="/guide/dog-sanpo-daiko/">散歩代行</a>もご覧ください。</p>
''')

art('neko-rusuban-asobi-kangaekata','猫の留守番中の遊び｜退屈とストレスを減らす工夫',
 '猫が留守番中に退屈しないための、遊びや環境の工夫を整理しました。',
 '''<div class="summary"><b>結論：</b>留守番中の猫は、<b>安全に遊べるおもちゃと、落ち着ける場所</b>を用意すると、退屈やストレスを減らしやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>おもちゃ</td><td>誤飲しにくい、安全な物</td></tr><tr><td>高い場所</td><td>キャットタワーなど、上れる場所</td></tr><tr><td>隠れ場所</td><td>落ち着ける、静かな場所</td></tr><tr><td>窓辺</td><td>外が見える場所</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段の遊び方と、好みを確認する</li><li>安全なおもちゃを、いくつか用意する（<a href="/guide/neko-itazura-rusuban-taisaku/">猫のいたずら対策</a>）</li><li>ひもなど、危険な物は片付ける</li></ol>
<p class="note">遊びの好みは、猫によって異なります。誤飲のおそれのある物は、置かないでください。</p>
<p><a href="/guide/cat-rusuban/">猫の留守番</a>、<a href="/guide/pet-camera-rusuban-tsukaikata/">見守りカメラの使い方</a>もご覧ください。</p>
''')

art('pet-rusuban-kaden-anzen-kakunin','留守番中の家電とコードの安全確認｜ペットのいる家で',
 'ペットを留守番させるときに、家電やコードまわりで確認したい安全の点を整理しました。',
 '''<div class="summary"><b>結論：</b>留守番の前は、<b>コード・家電・熱を出す物</b>を中心に、ペットの届く範囲を確認しておくと、事故を減らしやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>コード</td><td>かじれないよう、まとめるか隠す</td></tr><tr><td>熱を出す物</td><td>ヒーターなどの扱い</td></tr><tr><td>スイッチ</td><td>ペットが触れても動かない工夫</td></tr><tr><td>水まわり</td><td>倒れやすい物がないか</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>ペットの目線で、部屋を見て回る</li><li>コードや小物を、届かない場所へ移す（<a href="/guide/rusuban-bouhan-pet-ie/">留守番の防犯と安全</a>）</li><li>出かける前に、もう一度確認する</li></ol>
<p class="note">安全の対策は、ペットの種類や性格で変わります。いたずらの様子を見て、見直してください。</p>
<p><a href="/guide/fuyu-danbou-pet-rusuban-chuui/">冬の暖房の注意</a>、<a href="/guide/pet-emergency-rusuban/">留守番中の緊急時</a>もご覧ください。</p>
''')

art('sitter-seikaku-kuse-tsutaekata','シッターにペットの性格やクセを伝える｜メモの作り方',
 'ペットシッターに、ペットの性格や、クセを伝えるときの、メモの作り方を整理しました。',
 '''<div class="summary"><b>結論：</b>性格やクセは、<b>具体的な場面と、対応のしかた</b>をセットで伝えると、シッターが動きやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>好き・苦手</td><td>好きな物や、苦手なこと</td></tr><tr><td>クセ</td><td>触られると嫌がる場所など</td></tr><tr><td>反応</td><td>来客や物音への反応</td></tr><tr><td>対応</td><td>困ったときの落ち着かせ方</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段の様子を、思い出して書き出す</li><li>お世話カードにまとめる（<a href="/guide/pet-osewa-card-memo-sakusei/">お世話カードの作り方</a>）</li><li>顔合わせのときに、直接伝える（<a href="/guide/first-meeting/">初回の顔合わせ</a>）</li></ol>
<p class="note">伝える内容は、多すぎないよう、大事な点から書くのがおすすめです。</p>
<p><a href="/guide/sitter-hajimete-riyou-fuan-kaishou/">初めて利用する不安</a>、<a href="/guide/pet-taichou-henka-houkoku-kikata/">体調の変化の聞き方</a>もご覧ください。</p>
''')

art('pet-rusuban-kiroku-tsukekata','留守番中のペットの記録のつけ方｜食事・排泄・様子',
 '留守番中のペットの食事や排泄、様子を、記録しておく方法を整理しました。',
 '''<div class="summary"><b>結論：</b>記録は、<b>食事・排泄・様子</b>の3点を簡単にメモするだけでも、体調の変化に気づきやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>食事</td><td>量と、食べ方</td></tr><tr><td>排泄</td><td>回数と、状態</td></tr><tr><td>様子</td><td>元気さや、気になる行動</td></tr><tr><td>共有</td><td>シッターや家族と、見られる形にする</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>記録する項目を、3つに絞る</li><li>メモや写真で、毎日残す（<a href="/guide/sitter-houkoku-shashin-kakunin/">シッターの報告と写真の確認</a>）</li><li>変化があったら、動物病院に相談する</li></ol>
<p class="note">記録は、続けられる簡単な形が一番です。気になる変化があれば、早めに相談してください。</p>
<p><a href="/guide/pet-gohan-ryou-tsutaekata/">ごはんの量の伝え方</a>、<a href="/guide/pet-toilet-shitsuke-rusuban/">留守番中のトイレ</a>もご覧ください。</p>
''')

art('koureineko-suibun-hokyu-kakunin','高齢の猫の水分補給｜留守番とお世話で確認したいこと',
 '高齢の猫の水分補給について、留守番やシッター利用のときに確認したい点を整理しました。',
 '''<div class="summary"><b>結論：</b>高齢の猫は、<b>飲む量の変化</b>に気づけることが大切です。水の置き場所と回数を決め、シッターにも伝えておきましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>置き場所</td><td>寝床の近くなど、行きやすい所に複数置く</td></tr><tr><td>水の様子</td><td>毎日取り替え、器も清潔に</td></tr><tr><td>飲む量</td><td>いつもより多い・少ないを記録</td></tr><tr><td>食事</td><td>ウェットフードなど、普段の食事内容</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段の飲み方を、数日メモしておく</li><li>水の器を、家の中の数か所に置く（<a href="/guide/cat-gohan-mizu-rusuban/">猫のごはんと水の留守番</a>）</li><li>変化があれば、動物病院に相談する</li></ol>
<p class="note">飲む量の目安は、猫の体調や食事で異なります。気になるときは、かかりつけの動物病院に相談してください。</p>
<p><a href="/guide/senior-cat-kaigo-tsutaekata/">高齢猫の介護の伝え方</a>、<a href="/guide/senior-cat-rusuban/">高齢猫の留守番</a>もご覧ください。</p>
''')

art('sitter-tsuika-ryoukin-kakunin','シッターの追加料金の確認｜依頼前に聞いておきたいこと',
 'ペットシッターを頼む前に、追加料金がかかるかどうかを確認するポイントを整理しました。',
 '''<div class="summary"><b>結論：</b>追加料金は、<b>どんなときにかかるか</b>を依頼前に聞いておくと、あとから慌てずに済みます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>時間の延長</td><td>予定より長くなったときの扱い</td></tr><tr><td>頭数</td><td>ペットが増えた場合</td></tr><tr><td>交通費</td><td>訪問先までの費用の有無</td></tr><tr><td>時期</td><td>年末年始など、時期による違い</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>料金表と、含まれる内容を読む</li><li>追加がかかる場面を、1つずつ質問する（<a href="/guide/sitter-ryoukin-uchiwake/">料金の内訳</a>）</li><li>金額と条件を、文面で残してもらう</li></ol>
<p class="note">料金の決め方は、事業者ごとに異なります。この記事は一般的な確認の例です。</p>
<p><a href="/guide/sitter-keiyaku-kiyaku-kakunin/">契約と規約の確認</a>、<a href="/guide/sitter-price-hikaku/">料金の比べ方</a>もご覧ください。</p>
''')

art('inu-kaminari-hanabi-kowagari-rusuban','雷や花火が苦手な犬の留守番｜備えておきたいこと',
 '雷や花火の音が苦手な犬を、留守番させるときの備えを整理しました。',
 '''<div class="summary"><b>結論：</b>音が苦手な犬には、<b>落ち着ける場所と、音への備え</b>を用意し、留守にする日の天気も確認しておくと安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>居場所</td><td>ハウスなど、落ち着ける場所</td></tr><tr><td>音</td><td>カーテンや音楽で、外の音をやわらげる</td></tr><tr><td>逃げ出し</td><td>窓や玄関の戸締まりを確認</td></tr><tr><td>様子</td><td>怖がる様子を、シッターと共有</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>怖がる場面と様子を、書き出す</li><li>落ち着ける場所を整える（<a href="/guide/inu-mudaboe-rusuban-taisaku/">無駄吠え対策</a>）</li><li>天気や催しの予定を、シッターに伝える</li></ol>
<p class="note">怖がり方には個人差があります。強い不安が続くときは、動物病院に相談してください。</p>
<p><a href="/guide/inu-bunri-fuan-rusuban/">分離不安の留守番</a>、<a href="/guide/pet-saigai-hinan-azukesaki/">災害時の預け先</a>もご覧ください。</p>
''')

art('pet-rusuban-yoyuu-shokuryou-zaiko','留守が長いときのペット用品の在庫確認｜フードとトイレ砂',
 '留守が長くなりそうなときに、ペットのフードやトイレ用品の在庫を確認するポイントを整理しました。',
 '''<div class="summary"><b>結論：</b>日程が延びても困らないよう、<b>予定より少し多め</b>にフードとトイレ用品を用意しておくと安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>フード</td><td>普段の種類と、予備の量</td></tr><tr><td>トイレ用品</td><td>砂やシートの残り</td></tr><tr><td>薬・サプリ</td><td>続けているものの残り</td></tr><tr><td>置き場所</td><td>シッターに伝わる場所</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>日数に合わせて、必要量を計算する</li><li>不足分を買い足す（<a href="/guide/pet-azukesaki-mochimono-list-kakunin/">預け先の持ち物リスト</a>）</li><li>置き場所を、お世話カードに書く</li></ol>
<p class="note">急にフードを変えると、体調に合わないことがあります。普段のものを用意してください。</p>
<p><a href="/guide/pet-osewa-card-memo-sakusei/">お世話カードの作り方</a>、<a href="/guide/choukyuu-kyuka-pet-azukesaki/">長期休暇の預け先</a>もご覧ください。</p>
''')

art('hamster-fuyu-hoon-rusuban','ハムスターの冬の留守番｜保温と環境づくりの考え方',
 'ハムスターを冬に留守番させるときの、保温と環境づくりの考え方を整理しました。',
 '''<div class="summary"><b>結論：</b>冬は、<b>急な温度の変化</b>を避けることが大切です。ケージの置き場所と室温を、出かける前に見直しましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>置き場所</td><td>窓際や床に近い所を避ける</td></tr><tr><td>室温</td><td>急に下がらないよう、部屋全体を考える</td></tr><tr><td>巣材</td><td>保温に使う素材を適量入れる</td></tr><tr><td>確認</td><td>留守中の様子を知る方法</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>ケージの置き場所を、見直す</li><li>室温の管理を考える（<a href="/guide/pet-kion-natsu-fuyu-rusuban/">夏と冬の温度管理</a>）</li><li>不安なら、シッターの訪問を検討する（<a href="/guide/hamster-small-rusuban/">ハムスターなど小動物の留守番</a>）</li></ol>
<p class="note">適した温度は、種類や個体で異なります。迷うときは、小動物を診られる動物病院に相談してください。</p>
<p><a href="/guide/usagi-fuyu-hoon-rusuban/">うさぎの冬の保温</a>、<a href="/guide/kotori-fuyu-hoon-rusuban/">小鳥の冬の保温</a>もご覧ください。</p>
''')

art('pet-rusuban-shoumei-curtain-kangaekata','留守番中の照明とカーテン｜ペットが過ごしやすい部屋の整え方',
 '留守番中のペットのために、照明やカーテンをどうするか、考え方を整理しました。',
 '''<div class="summary"><b>結論：</b>照明とカーテンは、<b>明るさと温度、安全</b>の3点から決めると、ペットが過ごしやすい部屋に整えやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>明るさ</td><td>真っ暗にしすぎず、自然な明暗にする</td></tr><tr><td>カーテン</td><td>直射日光で暑くなりすぎないか</td></tr><tr><td>ひも・コード</td><td>ブラインドのひもなどに絡まらないか</td></tr><tr><td>照明</td><td>つけっぱなしにする場合の安全</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>部屋の日当たりを、時間帯ごとに確認する</li><li>カーテンやひもを、ペットの届く範囲で確認する（<a href="/guide/pet-kion-natsu-fuyu-rusuban/">夏と冬の温度管理</a>）</li><li>出かける前に、もう一度部屋を見渡す</li></ol>
<p class="note">好みの明るさは、ペットによって異なります。普段の様子を見ながら調整してください。</p>
<p><a href="/guide/pet-yoru-rusuban-sugoshikata/">夜の留守番の過ごし方</a>、<a href="/guide/rusuban-bouhan-pet-ie/">留守番の防犯と安全</a>もご覧ください。</p>
''')

art('usagi-kanmou-ki-rusuban','うさぎの換毛期の留守番｜お世話の引き継ぎで伝えたいこと',
 'うさぎの換毛期に留守番をさせるときの、お世話の引き継ぎで伝えたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>換毛期は、<b>毛づくろいの量と、食欲や便の様子</b>に気を配ることが大切です。シッターにも、普段との違いを伝えておきましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>抜け毛</td><td>ブラッシングの頻度と、やり方</td></tr><tr><td>食欲</td><td>食べる量に変化がないか</td></tr><tr><td>便</td><td>量や形の変化</td></tr><tr><td>環境</td><td>毛が散らからないように、床の掃除</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段のブラッシングの方法を、書き出す</li><li>食欲や便の様子を、記録してもらう（<a href="/guide/pet-rusuban-kiroku-tsukekata/">留守番中の記録のつけ方</a>）</li><li>気になる変化があれば、動物病院へ相談する</li></ol>
<p class="note">換毛の時期や程度は、個体によって異なります。気になるときは、動物病院に相談してください。</p>
<p><a href="/guide/usagi-natsu-rusuban-taisaku/">うさぎの夏の留守番</a>、<a href="/guide/rabbit-bird-sitter/">うさぎ・小鳥のシッター</a>もご覧ください。</p>
''')

art('inu-oyatsu-chiiku-omocha-rusuban','犬の留守番のおやつと知育おもちゃ｜使うときの注意点',
 '犬の留守番で、おやつや知育おもちゃを使うときの注意点を整理しました。',
 '''<div class="summary"><b>結論：</b>おやつや知育おもちゃは、<b>誤飲しにくい物を選び、量を決めて</b>使うと、退屈を減らしながら安全に過ごせます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>大きさ</td><td>犬の口に合った大きさか</td></tr><tr><td>素材</td><td>かじっても壊れにくいか</td></tr><tr><td>量</td><td>おやつの量と、食事とのバランス</td></tr><tr><td>見守り</td><td>使う間は様子が分かるようにする</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段使っている物を、確認する</li><li>留守番用に、安全な物を選ぶ（<a href="/guide/inu-rusuban-goods/">犬の留守番グッズ</a>）</li><li>おもちゃが壊れたら、すぐ取り替える</li></ol>
<p class="note">食物アレルギーなどがある場合は、使える物をかかりつけの動物病院に確認してください。</p>
<p><a href="/guide/inu-rusuban-undou-busoku-taisaku/">留守番の運動不足対策</a>、<a href="/guide/inu-mudaboe-rusuban-taisaku/">無駄吠え対策</a>もご覧ください。</p>
''')

art('sitter-doujin-keizoku-riyou-kangaekata','同じシッターに続けて頼むメリット｜ペットにも飼い主にも',
 'ペットシッターを同じ人に続けて頼むときの、良い点と、気をつけたい点を整理しました。',
 '''<div class="summary"><b>結論：</b>同じシッターに続けて頼むと、<b>ペットが慣れやすく、伝える手間も減らせる</b>と考えられます。続ける場合も、定期的な見直しをおすすめします。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>慣れ</td><td>ペットが顔を覚えやすい</td></tr><tr><td>引き継ぎ</td><td>お世話の方法を、毎回説明しなくてよい</td></tr><tr><td>予定</td><td>希望日が合わないこともある</td></tr><tr><td>見直し</td><td>お世話の内容を定期的に確認する</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>最初の利用の様子を、振り返る</li><li>お世話カードを、更新する（<a href="/guide/pet-osewa-card-memo-sakusei/">お世話カードの作り方</a>）</li><li>予定が合わないときの代わりを考える（<a href="/guide/sitter-yoyaku-cancel-kangaekata/">予約とキャンセルの考え方</a>）</li></ol>
<p class="note">相性や予定は、状況で変わります。複数の選択肢を持っておくと安心です。</p>
<p><a href="/guide/sitter-seikaku-kuse-tsutaekata/">性格やクセの伝え方</a>、<a href="/guide/sitter-kuchikomi-mikata/">口コミの見方</a>もご覧ください。</p>
''')

art('pet-rusuban-onkyou-tv-oto-kangaekata','留守番中のテレビ・音楽は必要？｜ペットの様子に合わせた考え方',
 '留守番中に、テレビや音楽をつけるかどうかの考え方を整理しました。',
 '''<div class="summary"><b>結論：</b>テレビや音楽は、<b>ペットが安心するかどうか</b>で判断します。つける場合も、音量と時間に気をつけましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>効果</td><td>静かすぎると不安になる子もいる</td></tr><tr><td>音量</td><td>大きすぎないように</td></tr><tr><td>種類</td><td>急に大きな音が出る番組は避ける</td></tr><tr><td>様子</td><td>普段の反応を観察する</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>在宅中の、音への反応を見る</li><li>留守番の日に試して、様子を記録する（<a href="/guide/pet-camera-rusuban-tsukaikata/">見守りカメラの使い方</a>）</li><li>苦手なら、つけないほうがよい場合もある</li></ol>
<p class="note">好みは、ペットによってさまざまです。様子を見ながら調整してください。</p>
<p><a href="/guide/inu-bunri-fuan-rusuban/">分離不安の留守番</a>、<a href="/guide/neko-rusuban-asobi-kangaekata/">猫の留守番中の遊び</a>もご覧ください。</p>
''')

art('pet-azukeru-mae-shokuji-narasu-kangaekata','預ける前にフードや食器に慣らす｜環境が変わるときの食事の考え方',
 'ペットを預ける前に、食事のしかたや食器に慣らしておく考え方を整理しました。',
 '''<div class="summary"><b>結論：</b>食事は、<b>普段のフードと食器</b>を預け先でも使えるようにすると、環境が変わっても食べやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>フード</td><td>普段のものを、日数分用意</td></tr><tr><td>食器</td><td>使い慣れた器を持っていく</td></tr><tr><td>量</td><td>普段の量と回数を伝える</td></tr><tr><td>様子</td><td>預けた直後は食べない子もいる</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段の食事の量と回数を、書き出す（<a href="/guide/pet-gohan-ryou-tsutaekata/">ごはんの量の伝え方</a>）</li><li>預け先でも同じ物を使えるようにする</li><li>食べ方の変化があれば、報告してもらう（<a href="/guide/pet-taichou-henka-houkoku-kikata/">体調の変化の聞き方</a>）</li></ol>
<p class="note">食欲の変化は、環境の変化によることもあります。長く食べない場合は、動物病院に相談してください。</p>
<p><a href="/guide/pet-azukesaki-mochimono-list-kakunin/">預け先の持ち物リスト</a>、<a href="/guide/cat-gohan-mizu-rusuban/">猫のごはんと水の留守番</a>もご覧ください。</p>
''')

art('neko-stress-sain-rusuban-kakunin','猫のストレスのサイン｜留守番や預けるときに気づきたい変化',
 '猫が留守番や預け先でストレスを感じているときの、気づきたい変化のサインを整理しました。',
 '''<div class="summary"><b>結論：</b>猫のストレスは、<b>食欲・トイレ・隠れる行動</b>の変化に出ることがあります。普段との違いを、記録しておきましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>食欲</td><td>食べる量が減る</td></tr><tr><td>トイレ</td><td>失敗が増える</td></tr><tr><td>行動</td><td>隠れる時間が長くなる</td></tr><tr><td>毛づくろい</td><td>過剰になる</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段の様子を、書き出しておく</li><li>変化があれば、シッターから報告してもらう（<a href="/guide/sitter-houkoku-shashin-kakunin/">シッターの報告と写真の確認</a>）</li><li>続くようなら、動物病院に相談する</li></ol>
<p class="note">変化の原因は、ストレスだけとは限りません。気になるときは、動物病院に相談してください。</p>
<p><a href="/guide/neko-rusuban-asobi-kangaekata/">猫の留守番中の遊び</a>、<a href="/guide/neko-itazura-rusuban-taisaku/">猫のいたずら対策</a>もご覧ください。</p>
''')

art('inu-sitter-kao-awase-nareru-kufu','犬がシッターに慣れるための工夫｜顔合わせの進め方',
 '犬がシッターに慣れやすくなるための、顔合わせの進め方と、工夫を整理しました。',
 '''<div class="summary"><b>結論：</b>犬の顔合わせは、<b>飼い主がそばにいる状態</b>で、少しずつ距離を縮めると、慣れやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>場所</td><td>犬がいつも過ごす場所</td></tr><tr><td>最初の距離</td><td>無理に触らず、様子を見る</td></tr><tr><td>おやつ</td><td>普段のおやつを、シッターから渡す</td></tr><tr><td>時間</td><td>短い時間から始める</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>顔合わせの日程を決める（<a href="/guide/first-meeting/">初回の顔合わせ</a>）</li><li>犬の性格や、苦手な物を伝える（<a href="/guide/sitter-seikaku-kuse-tsutaekata/">性格やクセの伝え方</a>）</li><li>慣れる様子を見て、次の予定を決める</li></ol>
<p class="note">慣れるまでの時間は、犬によって異なります。焦らず、様子を見ながら進めてください。</p>
<p><a href="/guide/pet-raihousha-rusuban-taiou/">来訪者への対応</a>、<a href="/guide/sitter-hajimete-riyou-fuan-kaishou/">初めて利用する不安</a>もご覧ください。</p>
''')

art('pet-rusuban-ie-seiri-kiken-kakunin','留守番前の家の整理｜ペットにとって危険な物を片付ける',
 '留守番の前に、ペットが口にしたり、触れたりすると危ない物を片付けるポイントを整理しました。',
 '''<div class="summary"><b>結論：</b>留守番前は、<b>誤飲しやすい小物と、薬・洗剤</b>を、ペットの届かない場所へ移しておくのが基本です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>小物</td><td>ひも・輪ゴム・小さな部品</td></tr><tr><td>薬・洗剤</td><td>届かない場所に保管</td></tr><tr><td>食べ物</td><td>出しっぱなしにしない</td></tr><tr><td>ごみ箱</td><td>ふたつきにする</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>ペットの目線で、部屋を見て回る</li><li>危険な物を、届かない場所へ移す（<a href="/guide/pet-rusuban-kaden-anzen-kakunin/">家電とコードの安全確認</a>）</li><li>出かける前に、もう一度確認する</li></ol>
<p class="note">危険な物は、ペットの種類や大きさで変わります。普段のいたずらの様子も参考にしてください。</p>
<p><a href="/guide/rusuban-bouhan-pet-ie/">留守番の防犯と安全</a>、<a href="/guide/pet-tobira-dasshutsu-rusuban/">扉からの脱出対策</a>もご覧ください。</p>
''')

art('pet-sitter-tojitsu-nagare-kakunin','シッターが来る当日の流れ｜飼い主が準備しておくこと',
 'ペットシッターが家に来る当日の流れと、飼い主が前もって準備しておくことを整理しました。',
 '''<div class="summary"><b>結論：</b>当日は、<b>鍵・お世話カード・連絡方法</b>の3点を、前日までにそろえておくと、スムーズに進みます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>鍵</td><td>預け方と、受け渡しの方法</td></tr><tr><td>お世話カード</td><td>食事・トイレ・注意点</td></tr><tr><td>連絡</td><td>出先での連絡方法</td></tr><tr><td>持ち物</td><td>フード・おやつ・薬など</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>前日までに、必要な物をそろえる（<a href="/guide/pet-osewa-card-memo-sakusei/">お世話カードの作り方</a>）</li><li>鍵の預け方を決める（<a href="/guide/kagi-azukekata-pet-sitter/">鍵の預け方</a>）</li><li>当日の連絡方法を決める（<a href="/guide/pet-azukeru-aida-renraku-houhou-kimekata/">預けている間の連絡方法</a>）</li></ol>
<p class="note">当日の流れは、シッターによって異なります。事前に、確認しておきましょう。</p>
<p><a href="/guide/sitter-houmon-jikantai-kimekata/">訪問の時間帯の決め方</a>、<a href="/guide/pet-azukesaki-shokai-houmon-kakunin/">初回の訪問の確認</a>もご覧ください。</p>
''')

art('koureiken-sanpo-sitter-kakunin','高齢犬の散歩をシッターに頼む｜距離・ペース・体調の伝え方',
 '高齢の犬の散歩をシッターに頼むときの、距離やペース、体調の伝え方を整理しました。',
 '''<div class="summary"><b>結論：</b>高齢犬の散歩は、<b>距離・ペース・休憩のタイミング</b>を具体的に伝えると、無理のない散歩になりやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>距離</td><td>普段歩く距離と、時間</td></tr><tr><td>ペース</td><td>ゆっくり歩く、立ち止まる、など</td></tr><tr><td>体調</td><td>関節や、呼吸の様子</td></tr><tr><td>天気</td><td>暑さ・寒さで中止にする基準</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段の散歩の様子を、書き出す（<a href="/guide/pet-sanpo-route-tsutaekata/">散歩ルートの伝え方</a>）</li><li>体調の注意点を、伝える（<a href="/guide/pet-taichou-henka-houkoku-kikata/">体調の変化の聞き方</a>）</li><li>中止の基準を、決めておく（<a href="/guide/inu-natsu-sanpo-rusuban-chuui/">夏の散歩の注意</a>）</li></ol>
<p class="note">体調に不安があるときは、事前に動物病院で相談しておくと安心です。</p>
<p><a href="/guide/pet-rouka-kaigo-rusuban/">高齢ペットの留守番</a>、<a href="/guide/sitter-seikaku-kuse-tsutaekata/">性格やクセの伝え方</a>もご覧ください。</p>
''')

art('pet-anshin-goods-mochikomi-kakunin','預け先に安心できる物を持たせる｜普段使いの物の選び方',
 '預け先で落ち着きやすくなるよう、普段使っている物を持たせるときの選び方を整理しました。',
 '''<div class="summary"><b>結論：</b>預け先では、<b>普段使っているベッドやタオル</b>があると、においで落ち着きやすくなることがあります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>ベッド</td><td>普段寝ている物</td></tr><tr><td>タオル</td><td>においの付いた物</td></tr><tr><td>おもちゃ</td><td>お気に入りで、安全な物</td></tr><tr><td>名前</td><td>持ち物に記名する</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>持たせたい物を、選ぶ（<a href="/guide/pet-azukesaki-mochimono-list-kakunin/">預け先の持ち物リスト</a>）</li><li>預け先に、持ち込める物を確認する</li><li>返却のしかたも、決めておく</li></ol>
<p class="note">持ち込める物は、預け先によって異なります。事前に、確認しましょう。</p>
<p><a href="/guide/pet-azukeru-mae-kenkou-kakunin/">預ける前の健康確認</a>、<a href="/guide/pet-azukesaki-kengaku-point/">預け先の見学ポイント</a>もご覧ください。</p>
''')

art('neko-mizunomi-basho-fuyasu-rusuban','猫の水飲み場を増やす｜留守番中の水分を確保する考え方',
 '猫の留守番中に、水を飲みやすくするための、水飲み場の増やし方を整理しました。',
 '''<div class="summary"><b>結論：</b>猫の水は、<b>複数の場所に置いて</b>、器の種類を変えると、飲みやすくなることがあります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>場所</td><td>普段いる場所の近くに複数</td></tr><tr><td>器</td><td>広さや、深さ</td></tr><tr><td>水の交換</td><td>汚れにくい工夫</td></tr><tr><td>こぼれ</td><td>倒れにくい物を選ぶ</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>今の水飲み場を、確認する</li><li>置く場所を増やす（<a href="/guide/cat-gohan-mizu-rusuban/">猫のごはんと水の留守番</a>）</li><li>飲む量の変化を、見る（<a href="/guide/koureineko-suibun-hokyu-kakunin/">高齢猫の水分補給</a>）</li></ol>
<p class="note">水を飲む量が急に変わったときは、動物病院に相談してください。</p>
<p><a href="/guide/neko-toilet-suna-kanri-rusuban/">猫のトイレ砂の管理</a>、<a href="/guide/pet-kion-natsu-fuyu-rusuban/">夏冬の室温管理</a>もご覧ください。</p>
''')

art('pet-kyuu-shucchou-junbi-kangaekata','急な出張でペットを預けるとき｜最低限そろえたい準備',
 '急な出張や外出が決まったときに、ペットを預けるために最低限そろえたい準備を整理しました。',
 '''<div class="summary"><b>結論：</b>急な預け先探しは、<b>連絡先・持ち物・ペットの情報</b>を、先にまとめておくと動きやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>預け先</td><td>当日対応できるか確認</td></tr><tr><td>情報</td><td>健康・性格・食事のメモ</td></tr><tr><td>持ち物</td><td>フード・薬・お気に入りの物</td></tr><tr><td>連絡</td><td>出張中の連絡方法</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>預け先の候補に、まず連絡する（<a href="/guide/pet-azukesaki-hikaku-hyou-tsukurikata/">預け先の比較表の作り方</a>）</li><li>ペットの情報を、メモにする（<a href="/guide/pet-osewa-card-memo-sakusei/">お世話カードの作り方</a>）</li><li>持ち物を準備する（<a href="/guide/pet-emergency-rusuban/">急な留守番の備え</a>）</li></ol>
<p class="note">急なときは、確認が足りなくなりがちです。分からない点は、遠慮なく聞きましょう。</p>
<p><a href="/guide/shucchou-kaerari-sitter/">出張・帰省とシッター</a>、<a href="/guide/pet-mae-yoyaku-kikan/">予約はいつまでに</a>もご覧ください。</p>
''')

art('kotori-rusuban-kakunin','小鳥の留守番｜日数別に確認したいこと',
 '小鳥を留守番させるときに、日数ごとに確認したいことを整理しました。',
 '''<div class="summary"><b>結論：</b>小鳥の留守番は、<b>水・えさ・室温</b>の3点を、日数に合わせて確認することが基本です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>日帰り</td><td>水とえさの量</td></tr><tr><td>1泊</td><td>室温の管理</td></tr><tr><td>2泊以上</td><td>世話を頼むことを検討</td></tr><tr><td>ケージ</td><td>倒れにくい置き場所</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段の水とえさの量を、確認する</li><li>室温の管理を見直す（<a href="/guide/pet-kion-natsu-fuyu-rusuban/">夏冬の室温管理</a>）</li><li>長いときは、世話を頼む（<a href="/guide/tori-usagi-kisetsu-taisaku/">鳥・うさぎの季節対策</a>）</li></ol>
<p class="note">小鳥は体調の変化が分かりにくい動物です。長期の留守番は、避けたほうが安心です。</p>
<p><a href="/guide/kotori-fuyu-hoon-rusuban/">小鳥の冬の保温</a>、<a href="/guide/hamster-small-rusuban/">ハムスターなど小動物の留守番</a>もご覧ください。</p>
''')

art('pet-rusuban-teiden-taisaku','停電のときのペットの留守番｜事前に確認したいこと',
 '留守番中に停電が起きたときのために、事前に確認しておきたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>停電への備えは、<b>室温・水・連絡の方法</b>の3点を、事前に決めておくと慌てにくくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>室温</td><td>冷暖房が止まったときの影響</td></tr><tr><td>水・えさ</td><td>電動の給水器に頼りすぎない</td></tr><tr><td>連絡</td><td>シッターや家族への連絡方法</td></tr><tr><td>照明</td><td>暗くなっても落ち着ける環境</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段使っている電化製品を、確認する（<a href="/guide/pet-rusuban-kaden-anzen-kakunin/">留守番中の家電の安全確認</a>）</li><li>室温の備えを考える（<a href="/guide/pet-kion-natsu-fuyu-rusuban/">夏冬の室温管理</a>）</li><li>緊急時の連絡方法を決める（<a href="/guide/pet-emergency-rusuban/">急な留守番の備え</a>）</li></ol>
<p class="note">停電の長さや季節によって、必要な備えは変わります。心配なときは、預け先も検討してください。</p>
<p><a href="/guide/pet-saigai-hinan-azukesaki/">災害時の避難と預け先</a>、<a href="/guide/pet-camera-rusuban-tsukaikata/">見守りカメラの使い方</a>もご覧ください。</p>
''')

art('inu-norimono-yoi-azukesaki-ikidou','犬の乗り物酔いと預け先への移動｜負担を減らす考え方',
 '犬を預け先へ連れていくときの、乗り物酔いや移動の負担を減らす考え方を整理しました。',
 '''<div class="summary"><b>結論：</b>移動の負担は、<b>食事の時間・休憩・車内の環境</b>を整えると、減らしやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>食事</td><td>移動の直前は控えめに</td></tr><tr><td>休憩</td><td>長い移動はこまめに休む</td></tr><tr><td>車内</td><td>温度と、固定のしかた</td></tr><tr><td>慣れ</td><td>短い距離から練習する</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段の移動の様子を、確認する</li><li>預け先までの時間を、確認する（<a href="/guide/pet-azukesaki-kengaku-point/">預け先の見学ポイント</a>）</li><li>酔いやすいときは、獣医師に相談する</li></ol>
<p class="note">乗り物酔いの程度は、犬によって異なります。続くようなら、動物病院に相談してください。</p>
<p><a href="/guide/pet-hotel-erabikata/">ペットホテルの選び方</a>、<a href="/guide/pet-azukeru-mae-kenkou-kakunin/">預ける前の健康確認</a>もご覧ください。</p>
''')

art('sitter-shitsumon-list-kangaekata','シッターへの質問リスト｜依頼前に聞いておきたいこと',
 'ペットシッターに依頼する前に、聞いておきたい質問を整理しました。',
 '''<div class="summary"><b>結論：</b>質問は、<b>当日の流れ・連絡方法・万一のとき</b>の3つに分けて準備すると、聞き漏らしを防げます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>当日の流れ</td><td>訪問の時間と、お世話の内容</td></tr><tr><td>連絡</td><td>報告の方法と頻度</td></tr><tr><td>万一のとき</td><td>体調不良や、急なキャンセル</td></tr><tr><td>料金</td><td>追加料金が発生する場合</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>聞きたいことを、メモにまとめる</li><li>打ち合わせで質問する（<a href="/guide/first-meeting/">初回の顔合わせ</a>）</li><li>契約内容も確認する（<a href="/guide/sitter-keiyaku-kiyaku-kakunin/">契約・規約の確認</a>）</li></ol>
<p class="note">質問に対して、分かりやすく答えてくれるかも、判断の材料になります。</p>
<p><a href="/guide/sitter-sagashikata-chuui/">シッターの探し方の注意</a>、<a href="/guide/sitter-tsuika-ryoukin-kakunin/">追加料金の確認</a>もご覧ください。</p>
''')

art('pet-mainichi-kansatsu-point-sitter','毎日見てほしいペットの様子｜シッターに伝えたい観察ポイント',
 'シッターに、毎日見てほしいペットの様子を伝えるための、観察ポイントを整理しました。',
 '''<div class="summary"><b>結論：</b>観察ポイントは、<b>食欲・排泄・動き・呼吸</b>の4つを、普段の様子と比べて伝えるのが基本です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>食欲</td><td>食べる量と、食べ方</td></tr><tr><td>排泄</td><td>回数と、状態</td></tr><tr><td>動き</td><td>元気さや、歩き方</td></tr><tr><td>呼吸</td><td>息づかいの変化</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段の様子を、書き出す（<a href="/guide/pet-osewa-card-memo-sakusei/">お世話カードの作り方</a>）</li><li>変化があったときの連絡方法を決める（<a href="/guide/pet-taichou-henka-houkoku-kikata/">体調の変化の聞き方</a>）</li><li>報告の形式を、確認する（<a href="/guide/sitter-houkoku-shashin-kakunin/">シッターの報告と写真の確認</a>）</li></ol>
<p class="note">気になる変化があるときは、早めに動物病院に相談してください。</p>
<p><a href="/guide/pet-rusuban-kiroku-tsukekata/">留守番の記録のつけ方</a>、<a href="/guide/pet-azukeru-aida-renraku-houhou-kimekata/">預けている間の連絡方法</a>もご覧ください。</p>
''')

art('pet-azukeru-hi-asa-junbi-kakunin','ペットを預ける当日の朝の準備｜持ち物と声かけの確認',
 'ペットを預ける当日の朝に、準備しておきたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>当日の朝は、<b>食事・排泄・持ち物</b>を順に確認すると、慌てずに送り出せます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>食事</td><td>量を控えめにするか、預け先に合わせる</td></tr><tr><td>排泄</td><td>出発前に済ませる</td></tr><tr><td>持ち物</td><td>フード・薬・書類</td></tr><tr><td>声かけ</td><td>落ち着いた雰囲気で見送る</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>前日までに、持ち物をまとめる（<a href="/guide/pet-azukesaki-mochimono-list-kakunin/">預け先の持ち物リスト</a>）</li><li>当日の朝の流れを、確認する</li><li>預け先に、様子を伝える（<a href="/guide/pet-azukesaki-shokai-houmon-kakunin/">初回の訪問の確認</a>）</li></ol>
<p class="note">別れ際は、飼い主が不安そうにすると、ペットにも伝わります。落ち着いて送り出しましょう。</p>
<p><a href="/guide/pet-azukeru-mae-shokuji-narasu-kangaekata/">預ける前の食事に慣らす</a>、<a href="/guide/pet-vaccine-shoumei-junbi/">ワクチン証明の準備</a>もご覧ください。</p>
''')

art('inu-kamigusse-azukesaki-kangaekata','犬の噛み癖と預け先｜事前に伝えたいことと選び方',
 '噛み癖のある犬を預けるときに、事前に伝えたいことと預け先の選び方を整理しました。',
 '''<div class="summary"><b>結論：</b>噛み癖は、<b>きっかけ・場面・これまでの経緯</b>を預け先へ正直に伝えると、安全に預けやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>きっかけ</td><td>触られる、食事中など</td></tr><tr><td>場面</td><td>来客、散歩、ブラッシングなど</td></tr><tr><td>経緯</td><td>これまでのけがや、対応</td></tr><tr><td>対応</td><td>預け先で配慮してほしいこと</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>噛む場面を、メモにまとめる</li><li>預け先に、事前に伝える（<a href="/guide/pet-osewa-card-memo-sakusei/">お世話カードの作り方</a>）</li><li>相性を、顔合わせで確認する（<a href="/guide/inu-sitter-kao-awase-nareru-kufu/">犬とシッターの顔合わせ</a>）</li></ol>
<p class="note">噛み癖が強い場合は、獣医師やトレーナーへの相談も検討してください。</p>
<p><a href="/guide/sitter-shitsumon-list-kangaekata/">シッターへの質問リスト</a>、<a href="/guide/first-meeting/">初回打ち合わせ</a>もご覧ください。</p>
''')

art('pet-hoken-seikyuu-junbi-kakunin','ペット保険の請求を預ける前に確認｜書類と連絡先の備え',
 'ペット保険を使う可能性に備えて、預ける前に確認しておきたい書類と連絡先を整理しました。',
 '''<div class="summary"><b>結論：</b>保険の備えは、<b>加入内容・かかりつけ病院・連絡先</b>を預け先に共有しておくと、慌てにくくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>加入内容</td><td>補償の範囲と、窓口</td></tr><tr><td>病院</td><td>かかりつけ病院の連絡先</td></tr><tr><td>書類</td><td>診察券や、保険証券の控え</td></tr><tr><td>連絡</td><td>飼い主の連絡手段</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>保険証券と補償内容を、確認する（<a href="/guide/pet-hoken-shitteoku/">ペット保険の知っておきたいこと</a>）</li><li>かかりつけ病院の情報を、まとめる</li><li>預け先と緊急時の対応を決める（<a href="/guide/pet-emergency-rusuban/">急な留守番の備え</a>）</li></ol>
<p class="note">補償の内容や請求の方法は、保険会社によって異なります。加入先で確認してください。</p>
<p><a href="/guide/sitter-hoken-kakunin-mikata/">シッターの保険の見方</a>、<a href="/guide/pet-taichou-henka-houkoku-kikata/">体調変化の報告</a>もご覧ください。</p>
''')

art('neko-kakureru-sitter-houmon-kangaekata','猫が隠れて出てこないとき｜シッターに伝えたいことと見守り方',
 'シッターの訪問時に猫が隠れて出てこないときの、伝えておきたいことと見守り方を整理しました。',
 '''<div class="summary"><b>結論：</b>隠れる猫には、<b>隠れ場所・好きな遊び・無理に出さない約束</b>を事前に共有すると、安心して見守れます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>隠れ場所</td><td>よく入る場所を共有</td></tr><tr><td>距離感</td><td>無理に近づかない</td></tr><tr><td>確認</td><td>えさ・水・トイレの減り方</td></tr><tr><td>報告</td><td>姿が見えない場合の連絡</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>隠れ場所を、シッターに伝える</li><li>確認してほしい点を決める（<a href="/guide/neko-stress-sain-rusuban-kakunin/">猫のストレスサイン</a>）</li><li>報告の方法を決める（<a href="/guide/sitter-houkoku-shashin-kakunin/">報告と写真の確認</a>）</li></ol>
<p class="note">姿が見えない状態が続くときは、飼い主へ連絡してもらう約束をしておくと安心です。</p>
<p><a href="/guide/cat-rusuban/">猫の留守番</a>、<a href="/guide/neko-rusuban-asobi-kangaekata/">猫の留守番中の遊び</a>もご覧ください。</p>
''')

art('hitorigurashi-nyuin-pet-azukesaki-junbi','一人暮らしで急に入院するときのペットの預け先｜備えておきたいこと',
 '一人暮らしの飼い主が急に入院するときに備えて、ペットの預け先と準備を整理しました。',
 '''<div class="summary"><b>結論：</b>急な入院への備えは、<b>預け先の候補・鍵の扱い・お世話の情報</b>を、元気なうちにまとめておくことです。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>預け先</td><td>頼める人・サービスの候補</td></tr><tr><td>鍵</td><td>預ける方法と、返却</td></tr><tr><td>情報</td><td>えさ・薬・病院</td></tr><tr><td>連絡</td><td>家族や知人への連絡先</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>預け先の候補を、複数書き出す（<a href="/guide/pet-azukesaki-hikaku-hyou-tsukurikata/">預け先の比較表の作り方</a>）</li><li>鍵の預け方を考える（<a href="/guide/kagi-azukekata-pet-sitter/">鍵の預け方</a>）</li><li>お世話の情報をまとめる（<a href="/guide/pet-osewa-card-memo-sakusei/">お世話カードの作り方</a>）</li></ol>
<p class="note">入院の長さは分からないことが多いため、短期と長期の両方を想定しておきましょう。</p>
<p><a href="/guide/pet-emergency-rusuban/">急な留守番の備え</a>、<a href="/guide/pet-nyuin-chuu-sugoshikata/">ペットの入院中の過ごし方</a>もご覧ください。</p>
''')

art('pet-mukae-no-hi-junbi-kakunin','ペットを迎えに行く日の準備｜受け取り時に確認したいこと',
 '預けたペットを迎えに行く日の準備と、受け取り時に確認したいことを整理しました。',
 '''<div class="summary"><b>結論：</b>お迎えの日は、<b>様子の確認・預け中の記録・帰宅後の過ごし方</b>を押さえると、落ち着いて受け取れます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>様子</td><td>食欲・排せつ・元気さ</td></tr><tr><td>記録</td><td>預け中の記録を受け取る</td></tr><tr><td>持ち物</td><td>預けた物の確認</td></tr><tr><td>帰宅後</td><td>静かに休ませる</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>お迎えの時間と持ち物を確認する</li><li>預け中の様子を、聞く（<a href="/guide/pet-rusuban-kiroku-tsukekata/">留守番の記録のつけ方</a>）</li><li>帰宅後の様子を観察する（<a href="/guide/pet-mainichi-kansatsu-point-sitter/">毎日見てほしいペットの様子</a>）</li></ol>
<p class="note">帰宅後に体調の変化があるときは、預け先と動物病院に相談してください。</p>
<p><a href="/guide/pet-azukeru-hi-asa-junbi-kakunin/">預ける当日の朝の準備</a>、<a href="/guide/pet-azukesaki-mochimono-list-kakunin/">預け先への持ち物リスト</a>もご覧ください。</p>
''')

art('pet-sitter-houmon-kaisuu-kangaekata','シッターの訪問は1日何回がよい？｜回数の考え方と決め方',
 '留守番中のペットへのシッターの訪問回数について、考え方と決め方を整理しました。',
 '''<div class="summary"><b>結論：</b>訪問回数は、<b>ペットの種類・年齢・留守にする時間</b>から考えると、決めやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>種類</td><td>犬・猫・小動物で必要な世話が違う</td></tr><tr><td>年齢</td><td>子どもや高齢は回数を増やす</td></tr><tr><td>時間</td><td>留守の長さと、食事・排せつの間隔</td></tr><tr><td>内容</td><td>散歩や投薬の有無</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>留守にする時間と、1日の世話を書き出す</li><li>シッターに、回数と時間帯を相談する（<a href="/guide/sitter-houmon-jikantai-kimekata/">訪問の時間帯の決め方</a>）</li><li>様子を見て、見直す（<a href="/guide/pet-mimawari-hindo-kangaekata/">見回り頻度の考え方</a>）</li></ol>
<p class="note">必要な回数は、ペットの状態によって異なります。迷うときは、かかりつけの獣医師にも相談してください。</p>
<p><a href="/guide/sitter-ryoukin-uchiwake/">シッターの料金の内訳</a>、<a href="/guide/first-meeting/">初回打ち合わせ</a>もご覧ください。</p>
''')

art('inu-harness-lead-sanpo-sitter-tsutaekata','犬の散歩のハーネス・リードをシッターに伝える｜準備と注意点',
 'シッターに犬の散歩を頼むときの、ハーネスやリードに関する準備と、伝えておきたい注意点を整理しました。',
 '''<div class="summary"><b>結論：</b>散歩の道具は、<b>つけ方・外れやすさ・引っ張り癖</b>を伝えておくと、安全に任せやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>道具</td><td>ハーネスやリードの種類</td></tr><tr><td>つけ方</td><td>サイズと、つけ方のコツ</td></tr><tr><td>癖</td><td>引っ張る・止まる場面</td></tr><tr><td>予備</td><td>予備の道具の有無</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段使う道具を、シッターに見せる</li><li>つけ方と注意点をメモにする（<a href="/guide/pet-osewa-card-memo-sakusei/">お世話カードの作り方</a>）</li><li>散歩のルートも伝える（<a href="/guide/pet-sanpo-route-tsutaekata/">散歩ルートの伝え方</a>）</li></ol>
<p class="note">道具が体に合っているか、事前に確認しておくと安心です。</p>
<p><a href="/guide/dog-sanpo-daiko/">犬の散歩代行</a>、<a href="/guide/dog-sanpo-jikan-hindo/">散歩の時間と頻度</a>もご覧ください。</p>
''')

art('pet-kaigai-ryokou-rusuban-kangaekata','海外旅行中のペットの預け先｜長期の留守番で考えること',
 '海外旅行など長期で家を空けるときの、ペットの預け先と、考えておきたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>長期の留守は、<b>預け先の候補・期間中の連絡・緊急時の対応</b>を早めに決めておくと、安心して出かけられます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>預け先</td><td>ホテル・シッター・家族や知人</td></tr><tr><td>期間</td><td>長期の受け入れ条件</td></tr><tr><td>連絡</td><td>時差を考えた連絡の方法</td></tr><tr><td>緊急</td><td>病気やけがのときの対応</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>旅行の日程が決まったら、早めに預け先を探す（<a href="/guide/pet-azukesaki-hikaku-hyou-tsukurikata/">預け先の比較表の作り方</a>）</li><li>緊急時の連絡方法を決める（<a href="/guide/pet-emergency-rusuban/">急な留守番の備え</a>）</li><li>事前に顔合わせをする（<a href="/guide/first-meeting/">初回打ち合わせ</a>）</li></ol>
<p class="note">長期の受け入れは、預け先によって条件が異なります。人気の時期は、早めに相談しましょう。</p>
<p><a href="/guide/choukyuu-kyuka-pet-azukesaki/">長期休暇の預け先</a>、<a href="/guide/pet-mae-yoyaku-kikan/">予約はいつまでに</a>もご覧ください。</p>
''')

art('pet-jibyou-azukeru-mae-kakunin','持病のあるペットを預ける前の確認｜伝えること・用意すること',
 '持病のあるペットを預けるときの、伝えておくことと、用意しておくことを整理しました。',
 '''<div class="summary"><b>結論：</b>持病がある場合は、<b>病名と症状・飲んでいる薬・緊急時の連絡先</b>を、書面にして預け先へ伝えると安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>病名</td><td>かかりつけ医の診断と、症状</td></tr><tr><td>薬</td><td>種類・量・タイミング</td></tr><tr><td>食事</td><td>制限や、療法食</td></tr><tr><td>緊急</td><td>かかりつけ病院の連絡先</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>かかりつけ医に、預けても問題ないか相談する</li><li>情報をまとめた書面を用意する（<a href="/guide/pet-osewa-card-memo-sakusei/">お世話カードの作り方</a>）</li><li>投薬の方法を、預け先へ伝える（<a href="/guide/pet-kusuri-toyaku/">ペットの投薬</a>）</li></ol>
<p class="note">預けられるかどうかは、症状と預け先によって異なります。事前に相談する姿勢で進めましょう。</p>
<p><a href="/guide/pet-azukeru-mae-kenkou-kakunin/">預ける前の健康確認</a>、<a href="/guide/pet-taichou-henka-houkoku-kikata/">体調変化の報告</a>もご覧ください。</p>
''')

art('pet-hitomishiri-kowagari-azukesaki-erabi','人見知り・怖がりなペットの預け先の選び方｜慣れさせ方のコツ',
 '人見知りや怖がりなペットを預けるときの、預け先の選び方と、慣れさせ方のコツを整理しました。',
 '''<div class="summary"><b>結論：</b>怖がりな子は、<b>少人数・静かな環境・自宅でのお世話</b>から選ぶと、負担を減らしやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>環境</td><td>静かで、落ち着ける場所</td></tr><tr><td>人数</td><td>関わる人が少ないか</td></tr><tr><td>顔合わせ</td><td>事前に会って慣らす</td></tr><tr><td>持ち物</td><td>においのついた物を持たせる</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>ペットの苦手な場面を、整理する</li><li>預け先やシッターと、顔合わせをする（<a href="/guide/sitter-hajimete-riyou-fuan-kaishou/">はじめての利用の不安を減らす</a>）</li><li>慣れた物を一緒に用意する（<a href="/guide/pet-anshin-goods-mochikomi-kakunin/">安心グッズの持ち込み</a>）</li></ol>
<p class="note">慣れるまでの時間は、ペットによって異なります。無理のない範囲で、少しずつ進めましょう。</p>
<p><a href="/guide/hotel-vs-sitter/">ホテルとシッターの違い</a>、<a href="/guide/neko-stress-sain-rusuban-kakunin/">猫のストレスサイン</a>もご覧ください。</p>
''')

art('neko-sabishigari-rusuban-kangaekata','猫は留守番でさみしくなる？｜様子の見方と、できる工夫',
 '猫の留守番でのさみしさについて、様子の見方と、できる工夫を整理しました。',
 '''<div class="summary"><b>結論：</b>猫は単独で過ごせる印象がありますが、<b>性格や年齢によって</b>、留守が負担になることもあります。普段の様子を見ながら、工夫を考えましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>様子</td><td>鳴く・食欲・隠れる</td></tr><tr><td>性格</td><td>甘えん坊か、マイペースか</td></tr><tr><td>環境</td><td>隠れ家・高い場所・窓辺</td></tr><tr><td>お世話</td><td>訪問の頻度を見直す</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>留守前後の様子を、記録しておく</li><li>落ち着ける場所と、遊べる物を用意する（<a href="/guide/neko-rusuban-asobi-kangaekata/">留守番中の遊び</a>）</li><li>様子に応じて、訪問の回数を考える（<a href="/guide/pet-sitter-houmon-kaisuu-kangaekata/">訪問は何回がよいか</a>）</li></ol>
<p class="note">様子の変化が続くときは、動物病院へ相談しましょう。</p>
<p><a href="/guide/neko-stress-sain-rusuban-kakunin/">猫のストレスサイン</a>、<a href="/guide/cat-rusuban/">猫の留守番</a>もご覧ください。</p>
''')

art('hamster-kago-seisou-rusuban-kakunin','ハムスターの留守番前のケージ掃除｜どこまでやる？',
 'ハムスターの留守番前のケージ掃除について、やっておきたいことと、控えたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>留守前は、<b>トイレ・食器・水</b>を整えて、巣の中は触りすぎないのが基本です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>トイレ</td><td>汚れた砂を取り替える</td></tr><tr><td>水・えさ</td><td>新しく入れ替える</td></tr><tr><td>巣材</td><td>大きく変えない</td></tr><tr><td>置き場</td><td>温度と直射日光</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>出発の前日までに、掃除を済ませる</li><li>留守中の温度を考える（<a href="/guide/hamster-fuyu-hoon-rusuban/">冬の保温</a>）</li><li>預け先へ、お世話の内容を伝える（<a href="/guide/pet-osewa-card-memo-sakusei/">お世話カード</a>）</li></ol>
<p class="note">掃除の範囲は、ハムスターの個体差があります。心配なときは獣医師へ相談しましょう。</p>
<p><a href="/guide/hamster-small-rusuban/">ハムスターの留守番</a>、<a href="/guide/small-animal-rusuban/">小動物の留守番</a>もご覧ください。</p>
''')

art('pet-nomi-dani-yobou-azukeru-mae-kakunin','預ける前のノミ・ダニ予防の確認｜伝えること・相談すること',
 'ペットを預ける前の、ノミ・ダニ予防の確認と、預け先へ伝えることを整理しました。',
 '''<div class="summary"><b>結論：</b>予防の状況は、<b>最後に行った時期と薬の種類</b>を控えておくと、預け先へ伝えやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>予防</td><td>最後に行った時期</td></tr><tr><td>薬</td><td>種類と、次の時期</td></tr><tr><td>体調</td><td>かゆみや、皮膚の様子</td></tr><tr><td>相談</td><td>かかりつけ医</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>予防の記録を、確認する</li><li>必要な場合は、かかりつけ医へ相談する</li><li>預け先へ伝える（<a href="/guide/pet-azukeru-mae-kenkou-kakunin/">預ける前の健康確認</a>）</li></ol>
<p class="note">予防の方法や時期は、かかりつけ医の指示に従いましょう。</p>
<p><a href="/guide/pet-vaccine-shoumei-junbi/">ワクチン証明書の準備</a>もご覧ください。</p>
''')

art('inu-ichinichi-sugoshikata-tsutaekata','犬の1日の過ごし方を預け先へ伝える｜普段のリズムのまとめ方',
 '犬の普段の1日の過ごし方を、預け先へ伝えるときのまとめ方を整理しました。',
 '''<div class="summary"><b>結論：</b>普段のリズムは、<b>食事・散歩・トイレ・休む時間</b>に分けて書き出すと、伝わりやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>食事</td><td>時間と量</td></tr><tr><td>散歩</td><td>時間帯とコース</td></tr><tr><td>トイレ</td><td>回数と場所</td></tr><tr><td>休息</td><td>寝る場所と時間</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段の1日を、時間順に書き出す</li><li>気をつけたいことを足す（<a href="/guide/pet-osewa-card-memo-sakusei/">お世話カード</a>）</li><li>預け先と、内容を確認する（<a href="/guide/first-meeting/">初回打ち合わせ</a>）</li></ol>
<p class="note">リズムは、無理のない範囲で、できるだけ普段に合わせましょう。</p>
<p><a href="/guide/dog-rusuban/">犬の留守番</a>、<a href="/guide/dog-sanpo-ame-yuki-taiou/">雨や雪の日の散歩</a>もご覧ください。</p>
''')

art('pet-rusuban-kodomo-setsumei-kangaekata','ペットを預けるとき子どもへどう伝える？｜留守の説明のしかた',
 'ペットを預けて留守にするとき、子どもへの伝え方と、気をつけたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>子どもへは、<b>いつ戻るか・誰が世話をするか・何をして待つか</b>を、短い言葉で伝えると安心しやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>時期</td><td>いつ預けて、いつ戻るか</td></tr><tr><td>世話</td><td>誰が見てくれるか</td></tr><tr><td>気持ち</td><td>さみしさを受け止める</td></tr><tr><td>役割</td><td>できる手伝いを決める</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>出発の前に、日程を一緒に確認する</li><li>預け先との顔合わせに、同席してもらう（<a href="/guide/first-meeting/">初回打ち合わせ</a>）</li><li>戻ってからの様子も、一緒に聞く（<a href="/guide/pet-rusuban-kiroku-tsukekata/">留守番の記録</a>）</li></ol>
<p class="note">伝え方は、子どもの年齢によって変わります。無理のない範囲で、話をしましょう。</p>
<p><a href="/guide/koinu-rusuban-kangaekata/">子犬の留守番</a>、<a href="/guide/kodomo-koneko-rusuban/">子猫の留守番</a>もご覧ください。</p>
''')

art('inu-crate-narashi-rusuban-mae','犬のクレート・ケージに慣らす｜預ける前にできる練習',
 '犬を預ける前の、クレートやケージに慣らす練習について、考え方を整理しました。',
 '''<div class="summary"><b>結論：</b>クレートは、<b>短い時間から・おやつなど好きな物と一緒に・無理をしない</b>で慣らすと、預けたときの負担を減らしやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>時間</td><td>数分から少しずつ延ばす</td></tr><tr><td>置き場所</td><td>落ち着ける静かな場所</td></tr><tr><td>好きな物</td><td>おやつやおもちゃ</td></tr><tr><td>無理</td><td>嫌がるときは、中断する</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>クレートを、普段から部屋に置いておく</li><li>短い時間から、扉を閉める練習をする</li><li>預け先へ、慣れ具合を伝える（<a href="/guide/pet-osewa-card-memo-sakusei/">お世話カード</a>）</li></ol>
<p class="note">慣れるまでの時間は、犬によって異なります。気になる様子があるときは、かかりつけ医に相談しましょう。</p>
<p><a href="/guide/inu-bunri-fuan-rusuban/">犬の分離不安</a>、<a href="/guide/koinu-rusuban-kangaekata/">子犬の留守番</a>もご覧ください。</p>
''')

art('neko-carry-case-narasu-azukeru-mae','猫のキャリーケースに慣らす｜預ける前・病院へ行く前の練習',
 '猫のキャリーケースに慣らす練習について、考え方を整理しました。',
 '''<div class="summary"><b>結論：</b>キャリーは、<b>普段から出しておく・中でくつろげる工夫・短い移動から</b>で慣らすと、負担を減らしやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>置き方</td><td>普段から部屋に出しておく</td></tr><tr><td>中</td><td>タオルや、においのついた物</td></tr><tr><td>移動</td><td>短い距離から</td></tr><tr><td>様子</td><td>鳴く・震えるなどの反応</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>キャリーを、部屋に置いておく</li><li>中におやつを入れて、自分から入るようにする</li><li>預け先へ、様子を伝える（<a href="/guide/neko-stress-sain-rusuban-kakunin/">猫のストレスサイン</a>）</li></ol>
<p class="note">嫌がる様子が強いときは、無理をせず、かかりつけ医に相談しましょう。</p>
<p><a href="/guide/cat-rusuban/">猫の留守番</a>もご覧ください。</p>
''')

art('pet-tsukin-hiruma-rusuban-kangaekata','平日の昼間の留守番をどうするか｜通勤中のペットのお世話の考え方',
 '通勤などで平日の昼間にペットが留守番するときの、お世話の考え方を整理しました。',
 '''<div class="summary"><b>結論：</b>平日の昼間は、<b>留守にする時間の長さ・ペットの年齢・必要なお世話</b>から、見守りの方法を考えると決めやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>時間</td><td>何時間ひとりになるか</td></tr><tr><td>年齢</td><td>子犬・高齢などの負担</td></tr><tr><td>お世話</td><td>食事・トイレ・散歩</td></tr><tr><td>方法</td><td>家族・シッター・見守りカメラ</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>留守にする時間を、書き出す</li><li>必要なお世話を整理する（<a href="/guide/pet-rusuban-jikan-nagasa-kangaekata/">留守番の時間の長さ</a>）</li><li>見守りの方法を考える（<a href="/guide/pet-camera-rusuban-tsukaikata/">見守りカメラ</a>）</li></ol>
<p class="note">適した方法は、ペットの種類や年齢によって異なります。様子を見ながら見直しましょう。</p>
<p><a href="/guide/hotel-vs-sitter/">ホテルとシッターの違い</a>もご覧ください。</p>
''')

art('inu-kamu-kuse-azukeru-mae-tsutaekata','噛み癖のある犬を預ける前に伝えること｜安全のための共有',
 '噛み癖のある犬を預けるときの、預け先へ伝えることを整理しました。',
 '''<div class="summary"><b>結論：</b>噛み癖は、<b>どんな場面で起きるか・触られて嫌な場所・これまでの対応</b>を、事前に正直に伝えることが大切です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>場面</td><td>おやつ・散歩・触られたとき</td></tr><tr><td>場所</td><td>嫌がる体の部位</td></tr><tr><td>対応</td><td>これまでの工夫</td></tr><tr><td>相談</td><td>かかりつけ医やトレーナー</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>噛んだ場面を、思い出して書き出す</li><li>預け先に、書面で伝える（<a href="/guide/pet-osewa-card-memo-sakusei/">お世話カード</a>）</li><li>顔合わせで、様子を見てもらう（<a href="/guide/first-meeting/">初回打ち合わせ</a>）</li></ol>
<p class="note">預けられるかどうかは、預け先によって異なります。事前に相談しましょう。</p>
<p><a href="/guide/inu-kamigusse-azukesaki-kangaekata/">犬の噛み癖と預け先</a>もご覧ください。</p>
''')

art('pet-azukesaki-kaeri-ato-keika-kansatsu','預けたあとのペットの様子の見方｜帰宅後に気をつけたいこと',
 'ペットを預けて帰ってきたあとの、様子の見方と、気をつけたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>帰宅後は、<b>食欲・排泄・元気</b>を数日見守り、気になることは、預け先やかかりつけ医に相談しましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>食欲</td><td>いつも通り食べるか</td></tr><tr><td>排泄</td><td>回数や、便の様子</td></tr><tr><td>元気</td><td>動きや、甘え方</td></tr><tr><td>相談</td><td>変化が続くとき</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>帰宅後は、静かに過ごせるようにする</li><li>預け先からの報告と見比べる（<a href="/guide/pet-mukae-no-hi-junbi-kakunin/">迎えの日の準備</a>）</li><li>気になる変化は、早めに相談する（<a href="/guide/pet-emergency-rusuban/">急な留守番の備え</a>）</li></ol>
<p class="note">疲れや環境の変化で、一時的に様子が変わることもあります。心配なときは、かかりつけ医に相談しましょう。</p>
<p><a href="/guide/pet-azukeru-mae-kenkou-kakunin/">預ける前の健康確認</a>もご覧ください。</p>
''')

art('inu-hamigaki-azukeru-mae-kakunin','犬の歯みがきと預ける前の確認｜口まわりのケアの伝え方',
 '犬の歯みがきなど口まわりのケアについて、預ける前に確認したいことと、預け先への伝え方を整理しました。',
 '''<div class="summary"><b>結論：</b>口まわりのケアは、<b>普段の頻度・嫌がる場所・預け先でお願いするか</b>を決めて伝えると、無理なく続けられます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>頻度</td><td>普段のケアの回数</td></tr><tr><td>嫌がる場所</td><td>触られたくない部位</td></tr><tr><td>お願い</td><td>預け先で行うか</td></tr><tr><td>様子</td><td>口臭・歯ぐきの様子</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段のケアの方法をメモする</li><li>預け先へ、お願いするかを決めて伝える（<a href="/guide/pet-osewa-card-memo-sakusei/">お世話カード</a>）</li><li>気になる様子は、かかりつけ医に相談する（<a href="/guide/pet-azukeru-mae-kenkou-kakunin/">預ける前の健康確認</a>）</li></ol>
<p class="note">ケアの方法は、犬によって異なります。かかりつけ医の指示を優先しましょう。</p>
<p><a href="/guide/pet-tsume-brush-tsutaekata/">爪切り・ブラッシングの伝え方</a>もご覧ください。</p>
''')

art('pet-shougatsu-taberumono-chuui','お正月に気をつけたいペットの食べ物｜預け先・来客時の注意',
 'お正月の食べ物について、ペットに気をつけたい点と、預け先や来客時の注意を整理しました。',
 '''<div class="summary"><b>結論：</b>お正月は、<b>人の食べ物を与えない・置き場所に注意・預け先にも伝える</b>ことで、誤食を防ぎやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>与えない</td><td>人の食べ物をあげない</td></tr><tr><td>置き場所</td><td>届かない場所に置く</td></tr><tr><td>来客</td><td>来客にも伝える</td></tr><tr><td>預け先</td><td>食事のルールを共有</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>食べ物の置き場所を、見直す</li><li>来客や預け先に、ルールを伝える（<a href="/guide/nenmatsu-nenshi-azukeru/">年末年始の預け先</a>）</li><li>食事のルールをまとめる（<a href="/guide/pet-gohan-ryou-tsutaekata/">ごはんの量の伝え方</a>）</li></ol>
<p class="note">食べてはいけない物は、種類によって異なります。心配なときは、かかりつけ医に相談しましょう。</p>
<p><a href="/guide/pet-emergency-rusuban/">急な留守番の備え</a>もご覧ください。</p>
''')

art('pet-nukege-kegawa-care-azukeru-mae','抜け毛が多い時期のケアと預ける前の確認｜ブラッシングの伝え方',
 '抜け毛が多い時期のケアと、預ける前に伝えておきたいことを整理しました。',
 '''<div class="summary"><b>結論：</b>抜け毛の時期は、<b>普段のブラッシングの頻度・使う道具・嫌がるところ</b>を、預け先へ伝えておくと、ケアが続けやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>頻度</td><td>普段のケアの回数</td></tr><tr><td>道具</td><td>使っているブラシ</td></tr><tr><td>嫌がる所</td><td>触られたくない部位</td></tr><tr><td>様子</td><td>皮膚の赤みや、かゆみ</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段のケアを、メモする</li><li>預け先に、お願いする範囲を伝える（<a href="/guide/pet-tsume-brush-tsutaekata/">爪切り・ブラッシングの伝え方</a>）</li><li>皮膚の様子が気になるときは、相談する（<a href="/guide/pet-azukeru-mae-kenkou-kakunin/">預ける前の健康確認</a>）</li></ol>
<p class="note">抜け毛の量や皮膚の状態は、個体差があります。気になるときは、かかりつけ医に相談しましょう。</p>
<p><a href="/guide/pet-osewa-card-memo-sakusei/">お世話カードの作り方</a>もご覧ください。</p>
''')

art('pet-taiju-kanri-azukeru-mae-kakunin','ペットの体重管理と預ける前の確認｜食事量の伝え方',
 'ペットの体重管理について、預ける前に確認したいことと、食事量の伝え方を整理しました。',
 '''<div class="summary"><b>結論：</b>体重管理は、<b>今の体重・1日の食事量・おやつの量</b>を、預け先へ正確に伝えることが大切です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>体重</td><td>最近の体重と変化</td></tr><tr><td>食事</td><td>1日の量と回数</td></tr><tr><td>おやつ</td><td>与える量のルール</td></tr><tr><td>運動</td><td>散歩や遊びの時間</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>体重を、測って記録する</li><li>食事量を、書き出す（<a href="/guide/pet-gohan-ryou-tsutaekata/">ごはんの量の伝え方</a>）</li><li>預け先と、おやつのルールを共有する（<a href="/guide/pet-osewa-card-memo-sakusei/">お世話カード</a>）</li></ol>
<p class="note">適した体重や食事量は、種類や年齢によって異なります。かかりつけ医に確認しましょう。</p>
<p><a href="/guide/pet-azukeru-mae-shokuji-narasu-kangaekata/">預ける前に食事に慣らす</a>もご覧ください。</p>
''')

art('pet-haisetsu-kiroku-tsukekata-rusuban','留守中の排泄の記録のしかた｜シッターと共有したいポイント',
 '留守中のペットの排泄の記録について、残し方と、シッターと共有したいポイントを整理しました。',
 '''<div class="summary"><b>結論：</b>排泄の記録は、<b>回数・形や色・いつもとの違い</b>を簡単にメモしておくと、体調の変化に気づきやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>回数</td><td>1日の回数</td></tr><tr><td>様子</td><td>形や、色</td></tr><tr><td>違い</td><td>いつもとの違い</td></tr><tr><td>共有</td><td>シッターとの共有方法</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段の排泄のパターンを、確認する</li><li>記録の方法を決める（<a href="/guide/pet-rusuban-kiroku-tsukekata/">留守番の記録</a>）</li><li>変化があったときの連絡を決める（<a href="/guide/pet-taichou-henka-houkoku-kikata/">体調変化の報告</a>）</li></ol>
<p class="note">排泄の様子が続けて変わるときは、かかりつけ医に相談しましょう。</p>
<p><a href="/guide/pet-toilet-shitsuke-rusuban/">留守番のトイレのしつけ</a>もご覧ください。</p>
''')

art('inu-mimi-care-azukeru-mae-kakunin','犬の耳のケアと預ける前の確認｜気になる様子の伝え方',
 '犬の耳のケアについて、預ける前に確認したいことと、預け先への伝え方を整理しました。',
 '''<div class="summary"><b>結論：</b>耳のケアは、<b>普段の頻度・嫌がる様子・気になる症状</b>を、預け先へ伝えておくと安心です。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>頻度</td><td>普段の耳そうじの回数</td></tr><tr><td>嫌がる様子</td><td>触られるのを嫌がるか</td></tr><tr><td>症状</td><td>かゆがる、においなど</td></tr><tr><td>お願い</td><td>預け先で行うか</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段のケアの方法を、メモする</li><li>預け先へお願いする範囲を決めて伝える（<a href="/guide/pet-osewa-card-memo-sakusei/">お世話カード</a>）</li><li>気になる様子は、かかりつけ医に相談する（<a href="/guide/pet-azukeru-mae-kenkou-kakunin/">預ける前の健康確認</a>）</li></ol>
<p class="note">耳の状態は、犬によって異なります。気になるときは、かかりつけ医に相談しましょう。</p>
<p><a href="/guide/inu-hamigaki-azukeru-mae-kakunin/">歯みがきの確認</a>もご覧ください。</p>
''')

art('pet-sanpo-ato-ashi-fuki-azukeru-mae-kakunin','散歩後の足ふきと預ける前の確認｜嫌がる子への伝え方',
 '散歩後の足ふきについて、預ける前に確認したいことと、嫌がる場合の伝え方を整理しました。',
 '''<div class="summary"><b>結論：</b>散歩後の足ふきは、<b>普段のやり方・嫌がる様子・使う道具</b>を預け先へ伝えておくと、スムーズに進みます。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>やり方</td><td>ふき方と、道具</td></tr><tr><td>嫌がる様子</td><td>触られて嫌がる部位</td></tr><tr><td>場所</td><td>玄関など、行う場所</td></tr><tr><td>汚れ</td><td>雨の日の対応</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>普段のやり方を、メモする</li><li>嫌がる場合のコツを伝える（<a href="/guide/pet-tsume-brush-tsutaekata/">爪切り・ブラッシングの伝え方</a>）</li><li>雨や雪の日の対応も共有する（<a href="/guide/dog-sanpo-ame-yuki-taiou/">雨や雪の日の散歩</a>）</li></ol>
<p class="note">足の傷や赤みに気づいたときは、かかりつけ医に相談しましょう。</p>
<p><a href="/guide/pet-sanpo-route-tsutaekata/">散歩コースの伝え方</a>もご覧ください。</p>
''')

art('usagi-haru-kisetsu-rusuban-kangaekata','うさぎの春の留守番の考え方｜換毛期と気温の変化への備え',
 'うさぎの春の留守番について、換毛期と気温の変化への備えを整理しました。',
 '''<div class="summary"><b>結論：</b>春は、<b>換毛期のケア・気温差・食事</b>に気を配ると、留守番中も安心して過ごしやすくなります。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>換毛</td><td>ブラッシングの頻度</td></tr><tr><td>気温</td><td>朝晩の温度差</td></tr><tr><td>食事</td><td>牧草や水の量</td></tr><tr><td>様子</td><td>食欲や、ふんの状態</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>ケージまわりの温度を確認する</li><li>食事と水を多めに用意する（<a href="/guide/pet-rusuban-yoyuu-shokuryou-zaiko/">食料の余裕</a>）</li><li>預け先と様子の確認方法を決める（<a href="/guide/pet-rusuban-kiroku-tsukekata/">留守番の記録</a>）</li></ol>
<p class="note">体調に変化があるときは、動物病院に相談しましょう。</p>
<p><a href="/guide/usagi-fuyu-hoon-rusuban/">うさぎの冬の保温</a>もご覧ください。</p>
''')

art('pet-azukesaki-shiharai-houhou-kakunin','預け先の支払い方法の確認｜前払い・当日払いと領収書',
 '預け先の支払い方法について、前払いや当日払い、領収書など、確認したいことを整理しました。',
 '''<div class="summary"><b>結論：</b>支払いは、<b>方法・時期・領収書・追加料金の扱い</b>を、依頼前に確認しておくと、あとで迷いません。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>方法</td><td>現金・振込・カードなど</td></tr><tr><td>時期</td><td>前払いか、当日か</td></tr><tr><td>領収書</td><td>必要なときの対応</td></tr><tr><td>追加</td><td>延長などの扱い</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>支払い方法を、事前に聞く</li><li>追加料金の条件も確認する（<a href="/guide/sitter-tsuika-ryoukin-kakunin/">追加料金の確認</a>）</li><li>キャンセル時の扱いも確認する（<a href="/guide/pet-azukesaki-cancel-kitei-kakunin/">キャンセル規定</a>）</li></ol>
<p class="note">支払い条件は、サービスごとに異なります。書面などで確認しましょう。</p>
<p><a href="/guide/sitter-ryoukin-uchiwake/">料金の内訳</a>もご覧ください。</p>
''')

art('pet-azukeru-mae-hi-hajimete-sitter-yousu-kaisetsu','初めてシッターに預けた日の様子の聞き方｜帰宅後に確認したいこと',
 '初めてシッターに預けたあと、帰宅してから確認したいことと、様子の聞き方を整理しました。',
 '''<div class="summary"><b>結論：</b>帰宅後は、<b>食事・排泄・様子の報告</b>を聞いて、次回の依頼に活かしましょう。</div>
<h2>確認したいこと</h2>
<table><colgroup><col style="width:28%"><col style="width:72%"></colgroup>
<tr><th>項目</th><th>考え方</th></tr>
<tr><td>食事</td><td>食べた量や、残し方</td></tr><tr><td>排泄</td><td>回数や様子</td></tr><tr><td>様子</td><td>落ち着いていたか</td></tr><tr><td>要望</td><td>次回への伝え事</td></tr></table>
<h2>進め方</h2>
<ol class="steps"><li>報告の内容を、受け取る（<a href="/guide/sitter-houkoku-shashin-kakunin/">報告と写真の確認</a>）</li><li>ペットの様子を観察する（<a href="/guide/pet-azukesaki-kaeri-ato-keika-kansatsu/">帰ってきてからの経過観察</a>）</li><li>次回に向けて、要望を伝える</li></ol>
<p class="note">気になる様子が続くときは、かかりつけ医に相談しましょう。</p>
<p><a href="/guide/sitter-hajimete-riyou-fuan-kaishou/">初めての利用の不安</a>もご覧ください。</p>
''')


# ---------- 共通部品 ----------
def sd_org():
    return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"Organization","name":NAME,"url":DOM+"/","founder":{"@type":"Person","name":"田中 賢斗"},"areaServed":"東京都","address":{"@type":"PostalAddress","addressRegion":"東京都","addressLocality":"目黒区","addressCountry":"JP"}},ensure_ascii=False)+'</script>\n'

FAQ = [
 ('飼い主の利用料はかかりますか？','かかりません。シッターの紹介は無料です。お世話の料金は、各シッターに直接お支払いいただきます。'),
 ('どんなシッターとつないでもらえますか？','第一種動物取扱業（保管）の登録を確認したシッターだけをおつなぎします。登録番号・有効期限・登録証の写しと、賠償責任保険の加入状況を確認しています。'),
 ('どの地域に対応していますか？','東京23区から始めています。周辺の市区も、対応できるシッターがいれば探しておつなぎします。'),
 ('犬・猫以外でも頼めますか？','うさぎ・小鳥・ハムスターなどの小動物も、対応できるシッターがいれば探しておつなぎします。ご依頼のときにお知らせください。'),
 ('契約は誰と結びますか？','お世話の契約・料金のお支払いは、飼い主さまとシッターの間で直接行います。当サービスは紹介と日程の調整のお手伝いをします。'),
]
def sd_faq():
    return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},ensure_ascii=False)+'</script>\n'

def area_grid():
    out=[]
    for s,name in WARDS:
        if s in AREAS: out.append(f'<a class="area pub" href="/area/{s}/">{name}<small>くわしく見る</small></a>')
        else: out.append(f'<a class="area" href="/request.html?area={name}">{name}<small>依頼を受付中</small></a>')
    return '<div class="grid areas">'+''.join(out)+'</div>'

def guide_cards():
    return '<div class="grid">'+''.join(f'<a class="card" href="/guide/{s}/"><h3>{t.split("｜")[0].split("？")[0]}</h3><p>{d[:60]}…</p></a>' for s,t,d,_ in ARTICLES)+'</div>'

# ---------- トップ ----------
top = head(f'{NAME}｜東京23区のペットシッター紹介（登録確認済み・飼い主は無料）',
 '東京23区で、犬・猫のお留守番や定期のお散歩、老犬老猫のケアを頼めるペットシッターを、無料で探しておつなぎします。動物取扱業の登録番号と保険を確認したシッターだけ。ペットシッターの登録も受付中です。','/',sd_org()+sd_faq())
ward_opts = ''.join(f'<option>{n}</option>' for _,n in WARDS)+'<option>23区以外の東京都</option><option>神奈川県</option><option>埼玉県</option><option>千葉県</option>'
_qf = quickform('飼い主の依頼（petsitter-sagashi.com）',
  f'<label>お住まいの地域</label><select name="area" data-l="地域" required><option value="">選んでください</option>{ward_opts}</select>'
  '<label>ペットの種類</label><select name="pet" data-l="ペット"><option value="">選ばない</option>'+''.join(f'<option>{x}</option>' for x in ['犬（小型）','犬（中型）','犬（大型）','猫','うさぎ・小動物','鳥','その他'])+'</select>'
  '<label>日程・頻度</label><input name="when" data-l="日程・頻度" required placeholder="例）12/28〜1/3 の旅行中／毎週火・木の夕方">'
  '<label>メールアドレス</label><input name="email" type="email" required placeholder="返信を受け取るアドレス">',
  title='まずは30秒で、シッターを探す', sub='詳しいことや住所は、シッターが決まってからで大丈夫です。', btn='無料でシッターを探す', note='送信すると、ご依頼内容をシッターの紹介のためにシッターへ伝えることに同意したものとします。')
top += rich_hero('/assets/img/hero.jpg','東京23区 ／ 飼い主さまは無料',
  '旅行も、お仕事の日も。<br><em>おうちに来てくれるシッターを探そう</em>',
  '地域・ペット・日程を送るだけ。動物取扱業の登録を確認したペットシッターの中から、合う人を探しておつなぎします。お世話の契約はシッターと直接です。',
  ['登録番号を確認済み','保険の加入を確認','事前に顔合わせ','飼い主さまは無料'], _qf)
top += trust([('free','飼い主さまは無料','紹介料もかかりません'),('shield','登録番号・保険を確認','確認できたシッターだけ'),('mail','電話しなくてOK','フォームとメールだけ'),('clock',f'{REPLY}にご返信','最短で数日で依頼できます')])
top += f'''<section id="flow"><div class="wrap">{sec_head('HOW IT WORKS','連絡したあと、どうなる？','フォームを送ったあとのことは、こちらで進めます。')}
{timeline([('フォームを送る','地域・ペット・日程だけ。住所は後で大丈夫です。','30秒'),('シッターをおつなぎ',f'合うシッターを探して、料金・登録番号・経験をメールでお知らせします。',REPLY),('顔合わせして、決める','ご自宅でシッターと顔合わせ。お世話の手順と鍵の受け渡しを決めます。','相性が合わなければお断りOK')])}
<div class="two"><div class="me"><h3>飼い主さまがやること</h3><ul><li>フォームに地域・ペット・日程を書く</li><li>おつなぎされたシッターを見比べる</li><li>顔合わせして、納得できたら直接契約</li></ul></div><div class="we"><h3>こちらがやること</h3><ul><li>登録番号・保険を確認したシッターを探す</li><li>料金や経験を整理して、お知らせする</li><li>顔合わせまでの疑問に相談に乗る</li></ul></div></div>
{DISCLOSE}
<p style="text-align:center;margin-top:20px"><a class="btn shine" href="/request.html">無料でシッターを探す</a></p></div></section>
<section class="white" id="menu"><div class="wrap">{sec_head('MENU','こんなときに頼めます','一度きりのお留守番から、毎週の定期のお世話まで。')}
<div class="grid">{''.join(f'<div class="card"><img src="/assets/img/{im}.jpg" alt="{a}" loading="lazy"><h3>{a}</h3><p>{b}</p></div>' for (a,b),im in zip(MENUS,['two-dogs','shiba','cavalier','white-dog','cat-scarf']))}</div></div></section>
<section id="compare"><div class="wrap">{sec_head('COMPARE','ほかの預け方と比べて','どれが良い悪いではなく、ペットの性格や日程で選びやすいように並べました。')}
{compare(['ペットシッターさがし','ペットホテル・預かり','自分で個人シッターを探す'],[
 ('ペットの過ごす場所','いつものおうち','施設','いつものおうち'),
 ('送り迎えの手間','なし','あり','なし'),
 ('登録番号・保険の確認','確認したシッターだけ','施設による','自分で確認'),
 ('事前の顔合わせ','◎','○','△'),
 ('探す手間','フォームを送るだけ','施設を比べて予約','SNSなどで探して連絡'),
 ('サービスの利用料','飼い主さまは無料（シッター料金のみ）','施設の料金','シッター料金のみ'),
])}
<p class="note" style="margin-top:12px">比較は一般的な傾向をまとめたものです。サービスによって異なります。</p></div></section>
<section class="white" id="safe"><div class="wrap">{sec_head('SAFETY','安心して頼めるしくみ')}
<div class="grid">
<div class="card"><h3>登録番号を確認</h3><p>第一種動物取扱業（保管）の登録番号・有効期限・登録証の写しを確認したシッターだけをご紹介します。</p></div>
<div class="card"><h3>保険の加入を確認</h3><p>お世話中のけがや物損に備える賠償責任保険の加入を確認しています。</p></div>
<div class="card"><h3>事前に顔合わせ</h3><p>初めてのシッターとは、お世話の前にご自宅で打ち合わせ。相性が合わなければお断りできます。</p></div>
<div class="card"><h3>同じ人に続けて頼める</h3><p>気に入ったシッターには、定期のお世話や次の旅行も続けてお願いできます。</p></div>
</div></div></section>
<section id="areas"><div class="wrap">{sec_head('AREA','区からペットシッターを探す','東京23区すべてで依頼を受け付けています。')}{area_grid()}</div></section>
<section class="white"><div class="wrap">{sec_head('GUIDE','ペットシッターの選び方ガイド','料金の相場、登録番号の見方、猫のお留守番、シニア期のお世話など。')}{guide_cards()}</div></section>
<section><div class="wrap" style="max-width:820px">{sec_head('FAQ','よくあるご質問')}{faq(FAQ)}</div></section>
<section class="white"><div class="wrap" style="max-width:820px;text-align:center"><h2>ペットシッターの方へ</h2><p class="lead">登録は無料。第一種動物取扱業（保管）の登録がある方が対象です。飼い主さまとの契約が決まったときだけ手数料をいただきます。</p><a class="btn" href="/sitter/" style="background:var(--acc)">シッター登録について見る</a></div></section>
'''+final_cta('大切なペットのお世話、まず気軽にご相談ください。','相談だけでも大丈夫です。フォームは30秒で送れます。',label='無料でシッターを探す',href='/request.html')+FOOT
w('/index.html', top)

# ---------- 区ページ ----------
for s,name in WARDS:
    if s not in AREAS: continue
    a = AREAS[s]; path=f'/area/{s}/'
    cb, cld = crumb([('トップ','/'),('区から探す','/#areas'),(f'{name}のペットシッター',None)])
    others = ''.join(f'<a href="/area/{o}/">{n}</a>　' for o,n in WARDS if o in AREAS and o!=s)
    w(path, head(a['title'],a['desc'],path,cld+sd_org())+f'''<div class="page-head"><div class="wrap">{cb}<h1>{a['h1']}</h1><p class="meta">更新日：{TODAY}</p></div></div>
<section><div class="wrap article"><img class="banner" src="/assets/img/{a.get('img','puppies')}.jpg" alt="{name}のペットシッター" loading="lazy">{a['body']}{area_faq(name)}{DISCLOSE}
<div class="cta-box"><b>{name}のペットシッターを探す</b><p>地域・ペット・日程を書くだけで、合うシッターを探しておつなぎします（無料）。</p><a class="btn" href="/request.html?area={name}">{name}で探す</a></div>
<p class="note">ほかの区：{others}<a href="/#areas">23区の一覧</a></p></div></section>'''+FOOT)

# ---------- 記事 ----------
for s,t,d,body in ARTICLES:
    path=f'/guide/{s}/'
    cb, cld = crumb([('トップ','/'),('ガイド','/guide/'),(t.split('｜')[0],None)])
    ald = '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"Article","headline":t,"description":d,"datePublished":TODAY,"dateModified":TODAY,"author":{"@type":"Organization","name":NAME},"publisher":{"@type":"Organization","name":NAME},"mainEntityOfPage":DOM+path},ensure_ascii=False)+'</script>\n'
    rel = ''.join(f'<li><a href="/guide/{o}/">{ot.split("｜")[0]}</a></li>' for o,ot,_,_ in ARTICLES if o!=s)
    w(path, head(t,d,path,cld+ald,'article')+f'''<div class="page-head"><div class="wrap">{cb}<h1>{t}</h1><p class="meta">更新日：{TODAY}　監修：{NAME}編集部</p></div></div>
<section><div class="wrap article"><img class="banner" src="/assets/img/{ARTIMG.get(s,'puppies')}.jpg" alt="{t.split('｜')[0]}" loading="lazy">{body}{CTA}<h2>ほかのガイド</h2><ul>{rel}</ul></div></section>'''+FOOT)

cb, cld = crumb([('トップ','/'),('ガイド',None)])
w('/guide/', head(f'ペットシッターの選び方ガイド｜{NAME}','ペットシッターを初めて頼む飼い主さま向けに、料金の相場、登録番号の見方、猫のお留守番、シニア期のお世話、事前の打ち合わせのポイントをまとめました。','/guide/',cld)+
 f'<div class="page-head"><div class="wrap">{cb}<h1>ペットシッターの選び方ガイド</h1></div></div><section><div class="wrap">{guide_cards()}{CTA}</div></section>'+FOOT)

# ---------- 依頼フォーム（飼い主） ----------
ward_opts = ''.join(f'<option>{n}</option>' for _,n in WARDS)+'<option>23区以外の東京都</option><option>神奈川県</option><option>埼玉県</option><option>千葉県</option>'
def form_js(kind, done):
    return f'''<script>
const p=new URLSearchParams(location.search);const a=p.get('area');if(a){{const s=document.querySelector('[name=area]');if(s)s.value=a;}}
document.getElementById('f').addEventListener('submit',async e=>{{e.preventDefault();const f=e.target,b=f.querySelector('button'),m=document.getElementById('msg');
const d=Object.fromEntries(new FormData(f));d.name=d.name||'（未記入）';d.kind='{kind}';d.pets=[...f.querySelectorAll('[name=pets]:checked')].map(x=>x.value).join('、');d.menus=[...f.querySelectorAll('[name=menus]:checked')].map(x=>x.value).join('、');
const T={{area:'地域',town:'町名・駅',pets:'ペット',petinfo:'ペット詳細',menus:'内容',when:'日程・頻度',budget:'予算',regno:'登録番号',regpref:'登録自治体',hokan:'保管を含む',regexp:'有効期限',manager:'動物取扱責任者',insurance:'保険',price:'料金'}};const ls=[];for(const k of Object.keys(d)){{if(['name','email','body','consent','website','kind'].indexOf(k)>=0||!d[k])continue;ls.push((T[k]||k)+': '+d[k])}}d.type=d.kind==='sitter'?'シッター登録申込（petsitter-sagashi.com）':'飼い主の依頼（petsitter-sagashi.com）';d.company=d.area||'';d.body=['【ペットシッターさがし】'+(d.kind==='sitter'?'シッター登録申込':'新規依頼')].concat(ls,['','--- 内容 ---',d.body||'（記入なし）']).join('\\n');
b.disabled=true;b.textContent='送信中…';
try{{const r=await fetch('/api/contact',{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify(d)}});const j=await r.json();
if(j.ok){{f.style.display='none';m.innerHTML='{done}';}}else{{m.textContent=j.error||'送信できませんでした。';b.disabled=false;b.textContent='送信する';}}}}
catch(_){{m.textContent='送信できませんでした。時間をおいて再度お試しください。';b.disabled=false;b.textContent='送信する';}}}});
</script>'''
PETS = ['犬（小型）','犬（中型）','犬（大型）','猫','うさぎ・小動物','鳥','その他']
MENU_OPTS = ['旅行・帰省のお留守番','定期の訪問（お散歩・お世話）','入院・出張のときの長めのお世話','老犬・老猫のケア']
pets_chk = ''.join(f'<label><input type="checkbox" name="pets" value="{x}">{x}</label>' for x in PETS)
menus_chk = ''.join(f'<label><input type="checkbox" name="menus" value="{x}">{x}</label>' for x in MENU_OPTS)

cb, cld = crumb([('トップ','/'),('シッターを探す',None)])
w('/request.html', head(f'ペットシッターを探す（無料の依頼フォーム）｜{NAME}',f'ペットシッターの依頼フォームです。地域・ペットの種類・日程・お世話の内容をお知らせください。{REPLY}に、合うシッターをメールでおつなぎします。','/request.html',cld+'<style>.fixed-cta{display:none!important}</style>')+f'''
<div class="page-head"><div class="wrap">{cb}<h1>ペットシッターを探す（無料）</h1><p class="meta">必須は地域・日程・メールの3つだけ。{REPLY}にメールでご返信します。ご住所や鍵のことは、シッターが決まってからで大丈夫です。</p></div></div>
<section><div class="wrap" style="max-width:760px">
<form id="f">
<label>お住まいの地域<span class="req">必須</span></label><select name="area" required><option value="">選んでください</option>{ward_opts}</select>
<label>町名・最寄り駅<span class="opt">任意</span></label><input name="town" maxlength="80" placeholder="例：三軒茶屋駅の近く">
<label>ペットの種類<span class="opt">任意</span></label><div class="chk">{pets_chk}</div>
<label>頭数・年齢・性格・持病など<span class="opt">任意</span></label><input name="petinfo" maxlength="200" placeholder="例：猫2匹（3歳・12歳）、12歳の子は腎臓の薬あり">
<label>頼みたい内容<span class="opt">任意</span></label><div class="chk">{menus_chk}</div>
<label>日程・頻度<span class="req">必須</span></label><input name="when" required maxlength="120" placeholder="例：12/28〜1/3、1日1回／毎週火・木の夕方">
<label>ご予算の目安<span class="opt">任意</span></label><select name="budget"><option value="">選んでください</option><option>1回3,000円以内</option><option>1回3,000〜5,000円</option><option>1回5,000円以上でもよい</option><option>わからない・相談したい</option></select>
<label>そのほかのご要望<span class="opt">任意</span></label><textarea name="body" rows="5" maxlength="3000" placeholder="例：女性のシッターを希望／お散歩は30分くらい／写真で報告がほしい"></textarea>
<label>メールアドレス<span class="req">必須（返信先）</span></label><input name="email" type="email" required maxlength="120" autocomplete="email">
<label>お名前<span class="opt">任意（ニックネーム可）</span></label><input name="name" maxlength="60" autocomplete="name">
<input name="website" style="display:none" tabindex="-1" autocomplete="off">
<div class="chk" style="margin-top:20px"><label><input type="checkbox" name="consent" value="1" required><a href="/terms.html" target="_blank">利用規約</a>と<a href="/privacy.html" target="_blank">プライバシーポリシー</a>に同意し、ご依頼内容をシッターの紹介のためにシッターへ伝えることに同意します。</label></div>
<p style="margin-top:24px"><button class="btn" type="submit">送信する</button></p>
</form><p id="msg"></p>{DISCLOSE}</div></section>
'''+form_js('owner','<div class="cta-box"><b>ご依頼を受け付けました。</b><p>'+REPLY+'に、ご入力のメールアドレスへご連絡します。届かない場合は迷惑メールフォルダもご確認ください。</p></div>')+FOOT)

# ---------- シッターの方へ ----------
cb, cld = crumb([('トップ','/'),('ペットシッターの方へ',None)])
w('/sitter/', head(f'ペットシッターの登録（無料）｜東京23区の依頼とおつなぎ｜{NAME}',f'東京23区で活動するペットシッターの方へ。登録は無料で、飼い主さまとの契約が決まったときだけ手数料をいただきます。第一種動物取扱業（保管）の登録がある方が対象です。','/sitter/',cld)+f'''
<div class="page-head"><div class="wrap">{cb}<h1>ペットシッターの方へ：登録して、近くの依頼を受けませんか</h1><p class="meta">登録無料 ／ 成約したときだけ手数料 ／ 東京23区</p></div></div>
<section><div class="wrap article">
<div class="summary"><b>こんな方に：</b>個人で開業しているペットシッターの方、空いている曜日を埋めたい方、定期のお客さまを増やしたい方。集客は{NAME}が行い、ご自身の料金・やり方のまま、飼い主さまと直接契約していただけます。</div>
<h2>登録の条件</h2>
<ul><li><b>第一種動物取扱業（保管）の登録</b>があること（有効期限内）</li><li>お世話中の事故に備える<b>賠償責任保険</b>に加入していること</li><li>動物愛護管理法にもとづく<b>標識の掲示・契約前の説明</b>などのルールを守っていること</li><li>初めての飼い主さまとは、お世話の前に<b>事前の打ち合わせ</b>を行うこと</li></ul>
<h2>しくみと手数料</h2>
<div class="tbl"><table><tr><th>登録料・月額</th><td>無料</td></tr>
<tr><th>手数料</th><td>ご紹介した飼い主さまとの契約が決まった場合、その飼い主さまからのお世話の料金（税抜・交通費を除く）の<b>{FEE}</b>。定期のお世話で続いた場合も、同じ飼い主さまについては<b>最初の12か月分</b>まで</td></tr>
<tr><th>支払い</th><td>月末締め、翌月にご請求（銀行振込）</td></tr>
<tr><th>料金の決め方</th><td>シッターご自身で決めてください。飼い主さまへおつなぎするときにお伝えします</td></tr>
<tr><th>契約</th><td>飼い主さまとシッターの直接契約。当サービスは紹介と日程調整のお手伝いをします</td></tr></table></div>
<h2>登録の流れ</h2>
<ol class="steps g"><li><b>登録フォームを送信</b>：登録番号・自治体・有効期限・活動エリアなどを入力</li><li><b>書類の確認</b>：ご返信のメールに、登録証と保険証券の写しを添付してください</li><li><b>確認が終わったら登録完了</b>：活動エリアの依頼が来たら、メールでお知らせします</li><li><b>受けるかどうかはご自身で判断</b>：日程・内容が合う依頼だけ受けてください</li></ol>
<h2>よくあるご質問</h2>
<details><summary>ほかのマッチングサイトや自分のお客さまと並行できますか？</summary><p>はい、並行して問題ありません。ご自身のお客さまには手数料はかかりません。</p></details>
<details><summary>依頼は受けないといけませんか？</summary><p>いいえ。日程や内容が合わない依頼はお断りいただけます。</p></details>
<details><summary>23区以外で活動していても登録できますか？</summary><p>はい。23区の近くで活動している方はご登録いただけます。依頼の地域が合えばおつなぎします。</p></details>
<div class="cta-box"><b>ペットシッターとして登録する（無料）</b><p>入力は約3分。{REPLY}に確認のメールをお送りします。</p><a class="btn g" href="/sitter-entry.html">登録フォームへ</a></div>
</div></section>'''+FOOT)

cb, cld = crumb([('トップ','/'),('ペットシッターの方へ','/sitter/'),('登録フォーム',None)])
w('/sitter-entry.html', head(f'ペットシッター登録フォーム｜{NAME}','ペットシッターの登録フォームです。第一種動物取扱業（保管）の登録番号・有効期限・活動エリアなどをご入力ください。','/sitter-entry.html',cld+'<style>.fixed-cta{display:none!important}</style>')+f'''
<div class="page-head"><div class="wrap">{cb}<h1>ペットシッター登録フォーム（無料）</h1><p class="meta">送信後、{REPLY}に確認のメールをお送りします。登録証・保険証券の写しは、そのメールへのご返信で添付してください。</p></div></div>
<section><div class="wrap" style="max-width:760px">
<form id="f">
<label>お名前（屋号があれば併記）<span class="req">必須</span></label><input name="name" required maxlength="80">
<label>メールアドレス<span class="req">必須</span></label><input name="email" type="email" required maxlength="120">
<label>第一種動物取扱業の登録番号<span class="req">必須</span></label><input name="regno" required maxlength="60" placeholder="例：東京都 動愛第○○○○号">
<label>登録した自治体<span class="req">必須</span></label><input name="regpref" required maxlength="40" placeholder="例：東京都">
<label>種別<span class="req">必須</span></label><div class="chk"><label><input type="checkbox" name="hokan" value="1" required>「保管」を含む</label></div>
<label>登録の有効期限<span class="req">必須</span></label><input name="regexp" type="date" required>
<label>動物取扱責任者のお名前<span class="req">必須</span></label><input name="manager" required maxlength="60">
<label>賠償責任保険<span class="req">必須</span></label><select name="insurance" required><option value="">選んでください</option><option>加入している</option><option>加入していない（登録までに加入予定）</option></select>
<label>活動エリア（区・市）<span class="req">必須</span></label><input name="area" required maxlength="200" placeholder="例：世田谷区、目黒区、渋谷区">
<label>対応できる動物<span class="req">必須</span></label><div class="chk">{pets_chk}</div>
<label>対応できる内容<span class="req">必須</span></label><div class="chk">{menus_chk}</div>
<label>料金の目安<span class="req">必須</span></label><input name="price" required maxlength="200" placeholder="例：猫1回40分 3,500円＋交通費、2匹目+500円">
<label>経験・資格・自己紹介<span class="opt">任意</span></label><textarea name="body" rows="5" maxlength="3000" placeholder="例：シッター歴5年。愛玩動物飼養管理士。シニア猫の投薬に対応できます。"></textarea>
<label>ウェブサイト・SNS<span class="opt">任意</span></label><input name="url" maxlength="200">
<input name="website" style="display:none" tabindex="-1" autocomplete="off">
<div class="chk" style="margin-top:20px"><label><input type="checkbox" name="consent" value="1" required><a href="/terms.html" target="_blank">利用規約</a>（シッター向けの条件・手数料を含む）と<a href="/privacy.html" target="_blank">プライバシーポリシー</a>に同意します。</label></div>
<p style="margin-top:24px"><button class="btn g" type="submit">送信する</button></p>
</form><p id="msg"></p></div></section>
'''+form_js('sitter','<div class="cta-box"><b>登録の申込みを受け付けました。</b><p>'+REPLY+'に確認のメールをお送りします。登録証と保険証券の写しを、そのメールへのご返信で添付してください。</p></div>')+FOOT)

# ---------- 運営者・規約・プライバシー ----------
w('/about.html', head(f'運営者情報｜{NAME}',f'{NAME}の運営者情報と、紹介のしくみ、手数料についてご説明します。','/about.html',sd_org())+f'''<div class="page-head"><div class="wrap"><h1>運営者情報</h1></div></div>
<section><div class="wrap article"><div class="tbl"><table>
<tr><th>サービス名</th><td>{NAME}</td></tr><tr><th>運営者</th><td>田中 賢斗（個人事業）</td></tr><tr><th>所在地</th><td>東京都目黒区</td></tr>
<tr><th>サービス内容</th><td>飼い主さまと、第一種動物取扱業（保管）の登録を受けたペットシッターの紹介</td></tr>
<tr><th>対応地域</th><td>東京23区を中心とした首都圏</td></tr><tr><th>お問い合わせ</th><td><a href="/request.html">依頼フォーム</a> ／ <a href="/sitter-entry.html">シッター登録フォーム</a>（{REPLY}にメールでご返信）</td></tr></table></div>
<h2>当サービスの役割</h2><p>当サービスは、飼い主さまとペットシッターをおつなぎする紹介サービスです。動物をお預かりすることはなく、お世話は登録を受けたシッターが行います。お世話の契約・料金のお支払いは、飼い主さまとシッターの間で直接行われます。</p>
{DISCLOSE}</div></section>'''+FOOT)

w('/terms.html', head(f'利用規約｜{NAME}',f'{NAME}の利用規約です。飼い主さま・ペットシッターの方それぞれの条件、手数料、責任の範囲を定めています。','/terms.html')+f'''<div class="page-head"><div class="wrap"><h1>利用規約</h1><p class="meta">制定日：{TODAY}</p></div></div>
<section><div class="wrap article">
<h2>第1条（本サービス）</h2><p>{NAME}（以下「本サービス」）は、ペットのお世話を依頼したい方（以下「飼い主」）と、第一種動物取扱業（保管）の登録を受けたペットシッター（以下「シッター」）を紹介するサービスです。運営者（以下「当方」）は、動物の保管・お世話を行いません。</p>
<h2>第2条（契約の当事者）</h2><p>お世話の契約は、飼い主とシッターの間で直接成立します。料金・キャンセル・鍵の取扱い・お世話の内容は、両者の間で決めていただきます。当方は契約の当事者ではありません。</p>
<h2>第3条（飼い主の利用料）</h2><p>飼い主の本サービスの利用は無料です。</p>
<h2>第4条（シッターの登録条件）</h2><ol><li>有効な第一種動物取扱業（保管）の登録を受けていること</li><li>賠償責任保険に加入していること</li><li>動物愛護管理法その他の法令（標識の掲示、契約前の説明、動物取扱責任者の選任等）を守ること</li><li>初めての飼い主とは、お世話の前に事前の打ち合わせを行うこと</li><li>登録内容（登録番号・有効期限・保険等）に変更があった場合、すぐに当方へ届け出ること</li></ol>
<p>当方は、登録時および必要に応じて、登録証・保険証券の写しの提出を求めます。条件を満たさないことがわかった場合、登録を停止します。</p>
<h2>第5条（シッターの手数料）</h2><ol><li>シッターは、本サービスで紹介を受けた飼い主との間で契約が成立した場合、その飼い主から受け取るお世話の料金（税抜・交通費を除く）の{FEE}を、手数料として当方に支払います。</li><li>同じ飼い主との継続した契約については、最初の契約から12か月の間に受け取った料金を対象とします。</li><li>シッターは毎月末に、紹介を受けた飼い主からの当月の受注内容を当方へ報告し、当方の請求にもとづき翌月末までに支払います。</li><li>本サービスで紹介を受けた飼い主と、紹介から12か月以内に本サービスを通さずに直接契約した場合も、本条の対象となります。</li></ol>
<h2>第6条（責任の範囲）</h2><p>当方は、シッターの登録の確認に努めますが、お世話の結果、事故、物損、ペットのけが・病気等について、当方の故意または重大な過失による場合を除き責任を負いません。お世話中の事故等は、飼い主とシッターの間で、シッターの加入する保険等により解決していただきます。</p>
<h2>第7条（禁止事項）</h2><ul><li>虚偽の情報の登録</li><li>法令に違反する行為、動物の虐待や不適切な飼養</li><li>本サービスで知った個人情報を、お世話以外の目的で使うこと</li><li>そのほか、当方が不適切と判断する行為</li></ul>
<h2>第8条（変更・停止）</h2><p>当方は、本規約や本サービスの内容を変更し、または本サービスを停止することがあります。重要な変更は、本サイトでお知らせします。</p>
<h2>第9条（準拠法・管轄）</h2><p>本規約は日本法に準拠し、本サービスに関する紛争は、東京地方裁判所を第一審の専属的合意管轄裁判所とします。</p>
</div></section>'''+FOOT)

w('/privacy.html', head(f'プライバシーポリシー｜{NAME}',f'{NAME}における個人情報の取り扱いについて。','/privacy.html')+f'''<div class="page-head"><div class="wrap"><h1>プライバシーポリシー</h1></div></div>
<section><div class="wrap article">
<h2>1. 取得する情報</h2><p>お名前、メールアドレス、地域、ペットの情報、ご依頼の内容、シッターの方の登録番号・保険・活動内容など、フォームでご入力いただいた情報を取得します。</p>
<h2>2. 利用目的</h2><ul><li>飼い主さまとシッターの紹介、日程の調整、ご連絡のため</li><li>シッターの登録内容の確認のため</li><li>手数料の請求のため</li><li>サービスの改善のため（個人を特定しない形での集計）</li></ul>
<h2>3. 第三者への提供</h2><p>飼い主さまのご依頼内容は、ご同意のうえ、紹介のためにシッターへお伝えします。シッターのプロフィール・料金・登録番号は、紹介のために飼い主さまへお伝えします。法令にもとづく場合を除き、ご本人の同意なく、それ以外の第三者へ提供しません。</p>
<h2>4. 管理</h2><p>取得した情報は、漏えい・紛失がないよう適切に管理し、目的を終えた後は削除します。</p>
<h2>5. 外部サービス</h2><p>フォームの送信にはメール送信サービス、サイトの運営にはホスティングサービスを利用しています。</p>
<h2>6. 開示・訂正・削除</h2><p>ご本人からの開示・訂正・利用停止・削除のご依頼には、ご本人確認のうえ対応します。<a href="/request.html">依頼フォーム</a>からご連絡ください。</p>
<h2>7. 運営者</h2><p>{NAME}　運営者 田中 賢斗（東京都目黒区）</p>
</div></section>'''+FOOT)

# ---------- css / robots / sitemap ----------
os.makedirs(os.path.join(OUT,'assets'),exist_ok=True)
open(os.path.join(OUT,'assets','style.css'),'w').write(CSS)
open(os.path.join(OUT,'assets','rich.js'),'w',encoding='utf-8').write(RICH_JS)
open(os.path.join(OUT,'robots.txt'),'w').write(f'User-agent: *\nAllow: /\nSitemap: {DOM}/sitemap.xml\n')
urls = ['/','/guide/','/request.html','/sitter/','/sitter-entry.html','/about.html','/terms.html','/privacy.html']+[f'/area/{s}/' for s in AREAS]+[f'/guide/{s}/' for s,*_ in ARTICLES]
open(os.path.join(OUT,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{DOM}{u}</loc><lastmod>{TODAY}</lastmod></url>\n' for u in urls)+'</urlset>\n')
print('ok', len(urls), 'pages')
