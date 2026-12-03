# 共通の「リッチ表現」キット（問い合わせ獲得重視）。各サイトの build.py から import して使う。
# CSS変数 --main --acc --bg --line --ink --sub を各サイトのものに合わせて使う。
import json

RICH_CSS = r"""
/* ===== rich kit ===== */
html{scroll-behavior:smooth}
header{background:rgba(255,255,255,.9)!important;-webkit-backdrop-filter:saturate(1.5) blur(10px);backdrop-filter:saturate(1.5) blur(10px);transition:box-shadow .3s}
header.sh{box-shadow:0 6px 24px -14px rgba(0,0,0,.35)}
html.js .rv{opacity:0;transform:translateY(22px);transition:opacity .75s ease,transform .75s cubic-bezier(.2,.7,.2,1)}
html.js .rv.in{opacity:1;transform:none}
.card{transition:transform .28s ease,box-shadow .28s ease,border-color .28s}
a.card:hover{transform:translateY(-4px);box-shadow:0 16px 32px -16px rgba(0,0,0,.3)}
.card.ph{overflow:hidden}.card.ph img{transition:transform .7s ease}a.card.ph:hover img{transform:scale(1.07)}
.btn{position:relative;overflow:hidden;transition:transform .2s,box-shadow .2s;box-shadow:0 8px 20px -10px rgba(0,0,0,.45)}
.btn:hover{transform:translateY(-2px);box-shadow:0 12px 24px -10px rgba(0,0,0,.5)}
.btn.shine:after{content:"";position:absolute;top:0;left:-60%;width:40%;height:100%;background:linear-gradient(100deg,transparent,rgba(255,255,255,.55),transparent);transform:skewX(-20deg);animation:shine 5s ease-in-out infinite}
@keyframes shine{0%,55%{left:-60%}100%{left:130%}}
/* hero */
.rh{position:relative;overflow:hidden;color:#fff;background:#222}
.rh-bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;animation:kb 26s ease-in-out infinite alternate}
@keyframes kb{from{transform:scale(1.02)}to{transform:scale(1.13) translate(-1.5%,-1%)}}
.rh-ov{position:absolute;inset:0;background:linear-gradient(100deg,rgba(14,20,18,.82) 0%,rgba(14,20,18,.55) 52%,rgba(14,20,18,.2) 100%)}
.rh-in{position:relative;display:grid;grid-template-columns:1.15fr .85fr;gap:36px;align-items:center;padding-top:64px;padding-bottom:64px}
.rh .badge{display:inline-block;background:var(--acc);color:#222;font-weight:800;padding:5px 14px;border-radius:999px;font-size:14px;margin-bottom:16px}
.rh h1{font-size:clamp(28px,4.6vw,46px);line-height:1.38;margin:0 0 16px;letter-spacing:.01em;text-shadow:0 2px 18px rgba(0,0,0,.35)}
.rh h1 em{font-style:normal;background:linear-gradient(transparent 64%,rgba(255,255,255,.28) 64%)}
.rh .lead-p{font-size:17px;margin:0 0 20px;opacity:.97;max-width:560px}
.chips{list-style:none;padding:0;margin:0 0 6px;display:flex;flex-wrap:wrap;gap:8px}
.chips li{background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.4);backdrop-filter:blur(4px);border-radius:999px;padding:5px 14px;font-weight:700;font-size:14.5px}
.chips li:before{content:"✓ ";color:var(--acc)}
.rh-in>div,.rh-in>form{animation:up .9s cubic-bezier(.2,.7,.2,1) both}.rh-in>form{animation-delay:.18s}
@keyframes up{from{opacity:0;transform:translateY(26px)}to{opacity:1;transform:none}}
/* quick form */
.qf{background:#fff;color:var(--ink);border-radius:16px;padding:22px 22px 18px;box-shadow:0 24px 50px -20px rgba(0,0,0,.6)}
.qf h2{font-size:19px;margin:0 0 2px;color:var(--ink)}.qf .qs{margin:0 0 12px;font-size:13.5px;color:var(--sub)}
.qf label{display:block;font-weight:700;font-size:13.5px;margin:10px 0 4px}
.qf input,.qf select,.qf textarea{width:100%;padding:11px 12px;border:1px solid #cfd6d3;border-radius:10px;font-size:16px;font-family:inherit;background:#fff;color:var(--ink)}
.qf input:focus,.qf select:focus,.qf textarea:focus{outline:3px solid color-mix(in srgb,var(--main) 28%,transparent);border-color:var(--main)}
.qf .btn{width:100%;margin-top:14px;text-align:center;padding:14px 10px;border:0;cursor:pointer}
.qf .qn{font-size:12px;color:var(--sub);margin:8px 0 0;line-height:1.6}.qf .qm{font-weight:700;margin:8px 0 0;color:var(--main)}
/* trust strip */
.ts{background:#fff;border-bottom:1px solid var(--line)}.ts .wrap{display:grid;grid-template-columns:repeat(4,1fr);gap:0}
.ts .it{display:flex;align-items:center;gap:12px;padding:18px 14px;border-right:1px solid var(--line)}.ts .it:last-child{border-right:0}
.ts svg{flex:none;width:34px;height:34px;color:var(--main)}.ts b{display:block;font-size:15px;line-height:1.4}.ts span{font-size:12.5px;color:var(--sub);line-height:1.5;display:block}
/* section heading */
.sec-h{text-align:center;margin-bottom:34px}.sec-h .ey{display:block;color:var(--main);font-weight:800;letter-spacing:.14em;font-size:12.5px;margin-bottom:6px}
.sec-h h2{margin:0 0 10px}.sec-h h2:after{content:"";display:block;width:46px;height:4px;border-radius:4px;background:var(--acc);margin:12px auto 0}.sec-h .lead{margin:0 auto;max-width:640px}
/* compare */
.cmp{overflow-x:auto;-webkit-overflow-scrolling:touch;border-radius:16px;border:1px solid var(--line);background:#fff}
.cmp table{width:100%;border-collapse:collapse;min-width:640px;font-size:15px}.cmp th,.cmp td{padding:14px 14px;border-bottom:1px solid var(--line);text-align:center;vertical-align:middle;line-height:1.6}
.cmp thead th{background:#f6f6f3;font-size:14px;color:var(--sub)}.cmp tbody th{text-align:left;font-weight:700;background:#fcfcfa;width:22%}
.cmp .us{background:color-mix(in srgb,var(--main) 8%,#fff);color:var(--ink);font-weight:700}.cmp thead .us{background:var(--main);color:#fff;font-size:15px}
.cmp .ok{color:var(--main);font-weight:800;font-size:18px}.cmp .no{color:#a8a8a8}
.cmp tr:last-child th,.cmp tr:last-child td{border-bottom:0}
/* next-steps timeline */
.tl{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:18px;counter-reset:t}
.tl li{counter-increment:t;position:relative;background:#fff;border:1px solid var(--line);border-radius:16px;padding:26px 20px 20px;text-align:center}
.tl li:before{content:counter(t);position:absolute;top:-17px;left:50%;transform:translateX(-50%);width:34px;height:34px;border-radius:50%;background:var(--main);color:#fff;font-weight:800;line-height:34px;box-shadow:0 0 0 5px var(--bg)}
.tl li:not(:last-child):after{content:"";position:absolute;top:50%;right:-19px;width:20px;height:2px;background:var(--line)}
.tl b{display:block;font-size:17px;margin-bottom:4px}.tl p{margin:0;font-size:14.5px;color:var(--sub)}.tl .tm{display:inline-block;margin-top:8px;background:var(--bg);border-radius:999px;padding:2px 12px;font-size:12.5px;font-weight:700;color:var(--main)}
.two{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:26px}
.two>div{border-radius:16px;padding:20px 22px}.two .me{background:#fff;border:1px solid var(--line)}.two .we{background:color-mix(in srgb,var(--main) 9%,#fff);border:1px solid color-mix(in srgb,var(--main) 26%,#fff)}
.two h3{margin:0 0 8px;font-size:16px}.two ul{margin:0;padding-left:1.2em;font-size:15px}
/* faq */
details.q{background:#fff;border:1px solid var(--line);border-radius:12px;margin:0 0 10px;padding:0;overflow:hidden}
details.q summary{cursor:pointer;list-style:none;padding:16px 46px 16px 18px;font-weight:700;position:relative}details.q summary::-webkit-details-marker{display:none}
details.q summary:before{content:"Q";color:var(--main);font-weight:800;margin-right:10px}
details.q summary:after{content:"+";position:absolute;right:18px;top:50%;transform:translateY(-50%);font-size:22px;color:var(--main);transition:transform .25s}
details.q[open] summary:after{transform:translateY(-50%) rotate(45deg)}details.q p{margin:0;padding:0 18px 16px;color:var(--sub)}
/* final cta */
.fin{position:relative;overflow:hidden;color:#fff;text-align:center;padding:64px 0;background:linear-gradient(135deg,var(--main),color-mix(in srgb,var(--main) 70%,#000))}
.fin:before{content:"";position:absolute;inset:-40% -10% auto auto;width:520px;height:520px;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.16),transparent 65%)}
.fin h2{color:#fff;margin:0 0 10px;position:relative}.fin p{margin:0 0 22px;opacity:.95;position:relative}.fin .btn{position:relative;font-size:18px;padding:16px 38px}
/* floating cta */
.fcta{position:fixed;right:18px;bottom:18px;z-index:30;transform:translateY(90px);opacity:0;transition:.4s}.fcta.on{transform:none;opacity:1}
.fcta a{display:block;background:var(--acc);color:#222;font-weight:800;text-decoration:none;padding:13px 22px;border-radius:999px;box-shadow:0 10px 26px -8px rgba(0,0,0,.5)}
/* simplified contact form */
.sf label{display:block;font-weight:700;margin:16px 0 5px}.sf .opt{font-weight:400;color:var(--sub);font-size:13px;margin-left:6px}
.sf input,.sf select,.sf textarea{width:100%;padding:12px;border:1px solid #cfd6d3;border-radius:10px;font-size:16px;font-family:inherit}
.sf input:focus,.sf select:focus,.sf textarea:focus{outline:3px solid color-mix(in srgb,var(--main) 28%,transparent);border-color:var(--main)}
.sf details{margin-top:16px;border:1px dashed var(--line);border-radius:10px;padding:10px 14px;background:#fff}.sf summary{cursor:pointer;font-weight:700;color:var(--main)}
.sf .big{width:100%;padding:16px;font-size:18px;border:0;cursor:pointer;margin-top:18px;text-align:center}
.sf .qn{font-size:12.5px;color:var(--sub);margin:10px 0 0}
.sf .chk label{display:inline-block;font-weight:400;margin:4px 12px 4px 0}.sf .chk input{width:auto;margin-right:4px}
.ct-wrap{display:grid;grid-template-columns:1.2fr .8fr;gap:30px;align-items:start}.ct-side{background:#fff;border:1px solid var(--line);border-radius:16px;padding:20px}
.ct-side h3{margin:0 0 8px;font-size:16px}.ct-side ol{margin:0;padding-left:1.3em;font-size:14.5px}.ct-side li{margin-bottom:6px}
@media(max-width:900px){.rh-in{grid-template-columns:1fr;padding-top:36px;padding-bottom:36px;gap:24px}.ts .wrap{grid-template-columns:1fr 1fr}.ts .it:nth-child(2){border-right:0}.ts .it{border-bottom:1px solid var(--line)}.tl{grid-template-columns:1fr}.tl li:not(:last-child):after{display:none}.two{grid-template-columns:1fr}.ct-wrap{grid-template-columns:1fr}.rh-ov{background:linear-gradient(180deg,rgba(14,20,18,.78),rgba(14,20,18,.5))}}
@media(max-width:640px){.fcta{left:12px;right:12px;bottom:12px}.fcta a{text-align:center}body{padding-bottom:70px}}
@media(prefers-reduced-motion:reduce){.rh-bg,.btn.shine:after,.rh-in>*{animation:none!important}html.js .rv{opacity:1;transform:none;transition:none}}
"""

RICH_JS = r"""(function(){
var d=document;
// reveal
var sel='section .card,section .tl li,section .steps li,section .sec-h,section h2,section .lead,.cmp,.two>div,details.q,.ts .it,.fin>.wrap>*';
var els=[].slice.call(d.querySelectorAll(sel));
els.forEach(function(e){if(!e.closest('.rh')&&!e.closest('.article')){e.classList.add('rv')}});
var rv=[].slice.call(d.querySelectorAll('.rv'));
if('IntersectionObserver' in window){
 var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){var t=x.target,sib=t.parentNode?[].indexOf.call(t.parentNode.children,t):0;t.style.transitionDelay=Math.min(sib,6)*70+'ms';t.classList.add('in');io.unobserve(t)}})},{threshold:.12,rootMargin:'0px 0px -6% 0px'});
 rv.forEach(function(e){io.observe(e)});
}else{rv.forEach(function(e){e.classList.add('in')})}
// header shadow + floating cta
var h=d.querySelector('header');var f=d.createElement('div');f.className='fcta';
var cur=location.pathname;
if(!d.querySelector('.fixed-cta')&&!/contact/.test(cur)){f.innerHTML='<a href="/contact.html">'+(window.RICH_CTA||'無料で相談する（30秒）')+'</a>';d.body.appendChild(f)}
function sc(){var y=window.scrollY||0;if(h)h.classList.toggle('sh',y>8);f.classList.toggle('on',y>420)}
window.addEventListener('scroll',sc,{passive:true});sc();
// quick form
[].forEach.call(d.querySelectorAll('form.qf'),function(form){
 form.addEventListener('submit',function(e){e.preventDefault();
  var m=form.querySelector('.qm'),b=form.querySelector('button');b.disabled=true;m.textContent='送信中です…';
  var g={};[].forEach.call(form.elements,function(el){if(el.name)g[el.name]=el});
  var lines=[];[].forEach.call(form.elements,function(el){if(el.name&&el.dataset.l&&el.value)lines.push('【'+el.dataset.l+'】'+el.value)});
  var o={website:g.website?g.website.value:'',type:form.dataset.type,company:g.area?g.area.value:'',name:(g.name&&g.name.value)||'（未記入）',email:g.email.value,body:lines.join('\n')+'\n【簡易フォームからの送信】'};
  fetch('/api/contact',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(o)}).then(function(r){return r.json()}).then(function(j){
   if(j.ok){form.reset();m.textContent='送信しました。2営業日以内にメールでご返信します。';}else{m.textContent=j.error||'送信に失敗しました。';b.disabled=false}
  }).catch(function(){m.textContent='送信に失敗しました。時間をおいて再度お試しください。';b.disabled=false});
 })});
})();
"""

def js_flag():
    return "<script>document.documentElement.className+=' js'</script>"

ICON = {
 'free':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M9 8l3 4 3-4M8.5 13h7M8.5 16h7M12 12v6"/></svg>',
 'mail':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
 'clock':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 'hand':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-4.5-7-10a4 4 0 017-2.6A4 4 0 0119 11c0 5.5-7 10-7 10z"/></svg>',
 'shield':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5L16 9.5"/></svg>',
 'pin':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s7-6 7-11a7 7 0 10-14 0c0 5 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>',
}

def trust(items):
    """items: [(icon, 太字, 補足)]"""
    return '<div class="ts"><div class="wrap">'+''.join(f'<div class="it">{ICON[i]}<div><b>{t}</b><span>{s}</span></div></div>' for i,t,s in items)+'</div></div>'

def sec_head(eyebrow, h2, lead=''):
    return f'<div class="sec-h"><span class="ey">{eyebrow}</span><h2>{h2}</h2>'+(f'<p class="lead">{lead}</p>' if lead else '')+'</div>'

def compare(cols, rows):
    """cols: [自社, 比較1, 比較2]; rows: [(項目, 自社, 比較1, 比較2)]  値は '◎' '○' '△' '×' か文章"""
    def cell(v,us=False):
        cls=' class="us"' if us else ''
        if v in ('◎','○'): return f'<td{cls}><span class="ok">{v}</span></td>'
        if v in ('△','×'): return f'<td{cls}><span class="no">{v}</span></td>'
        return f'<td{cls}>{v}</td>'
    h='<div class="cmp"><table><thead><tr><th></th><th class="us">'+cols[0]+'</th>'+''.join(f'<th>{c}</th>' for c in cols[1:])+'</tr></thead><tbody>'
    for r in rows:
        h+=f'<tr><th>{r[0]}</th>'+cell(r[1],True)+''.join(cell(v) for v in r[2:])+'</tr>'
    return h+'</tbody></table></div>'

def timeline(items):
    """items: [(見出し, 説明, 時間)]"""
    return '<ol class="tl">'+''.join(f'<li><b>{t}</b><p>{p}</p><span class="tm">{m}</span></li>' for t,p,m in items)+'</ol>'

def faq(items):
    return ''.join(f'<details class="q"><summary>{q}</summary><p>{a}</p></details>' for q,a in items)

def final_cta(h, p, label='無料で相談する（30秒）', href='/contact.html'):
    return f'<section class="fin"><div class="wrap"><h2>{h}</h2><p>{p}</p><a class="btn shine" href="{href}">{label}</a></div></section>'

def quickform(type_, fields, title='まずは30秒で相談', sub='分かる範囲で大丈夫です。写真や詳しい内容は、返信後で構いません。', btn='無料で相談する', note='送信内容は、相談への対応とおつなぎの目的にのみ使います。'):
    """fields: HTML（label+input...）。name=area/name/email、data-l=メール本文の見出し"""
    return (f'<form class="qf" data-type="{type_}" novalidate onsubmit="return false"><h2>{title}</h2><p class="qs">{sub}</p>'
            '<input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">'
            f'{fields}<button class="btn shine" type="submit">{btn}</button><p class="qm" role="status"></p><p class="qn">{note}<a href="/privacy.html">プライバシーポリシー</a></p></form>')

def rich_hero(img, badge, h1, lead, chips, form_html):
    return (f'<div class="rh"><img class="rh-bg" src="{img}" alt="" fetchpriority="high"><div class="rh-ov"></div><div class="wrap rh-in"><div>'
            f'<span class="badge">{badge}</span><h1>{h1}</h1><p class="lead-p">{lead}</p><ul class="chips">'+''.join(f'<li>{c}</li>' for c in chips)+f'</ul></div>{form_html}</div></div>')

def install(out_dir, css_ref=None):
    import os
    os.makedirs(os.path.join(out_dir,'assets'),exist_ok=True)
    open(os.path.join(out_dir,'assets/rich.js'),'w',encoding='utf-8').write(RICH_JS)
