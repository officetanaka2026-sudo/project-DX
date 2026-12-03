(function(){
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
