// v2 motion layer: reveal on scroll, data-aware video, podcast player
(function(){
var d=document,root=d.documentElement;root.classList.remove('no-js');
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
// reveal
try{var rv=d.querySelectorAll('.rv');if(!('IntersectionObserver' in window)||reduce){rv.forEach(function(e){e.classList.add('in-view')})}
else{var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in-view');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});rv.forEach(function(e){io.observe(e)});
var tk=0;function sweep(){tk=0;var h=innerHeight*1.05;rv.forEach(function(e){if(!e.classList.contains('in-view')&&e.getBoundingClientRect().top<h)e.classList.add('in-view')})}
addEventListener('scroll',function(){if(!tk)tk=requestAnimationFrame(sweep)},{passive:true});addEventListener('load',sweep);sweep()}}catch(e){}
// video only on good connections: phones on data keep the still poster
var c=navigator.connection||{},lite=c.saveData||/(^|-)2g|3g/.test(c.effectiveType||'');
var vids=d.querySelectorAll('video[data-src]');
function load(v){if(v.src)return;v.src=v.getAttribute('data-src');var p=v.play();if(p&&p.catch)p.catch(function(){})}
if(!lite&&!reduce&&'IntersectionObserver' in window){var vo=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting){if(!v.src)load(v);else if(!v.dataset.paused)v.play().catch(function(){})}else if(v.src)v.pause()})},{threshold:.25});vids.forEach(function(v){vo.observe(v)})}
// play/pause button
d.querySelectorAll('[data-pp]').forEach(function(b){var v=b.parentNode.querySelector('video');if(!v)return;
function ic(play){b.innerHTML=play?'<svg viewBox="0 0 14 14"><path d="M2 1l11 6-11 6z"/></svg>':'<svg viewBox="0 0 14 14"><rect x="2" y="1" width="3.5" height="12"/><rect x="8.5" y="1" width="3.5" height="12"/></svg>';b.setAttribute('aria-label',play?'Play video':'Pause video')}
if(lite||reduce)ic(true);
b.addEventListener('click',function(){if(!v.src){load(v);delete v.dataset.paused;ic(false);return}if(v.paused){delete v.dataset.paused;v.play();ic(false)}else{v.dataset.paused=1;v.pause();ic(true)}})});
// podcast: newest episode in the visitor's language, Spotify loads only on tap
try{var A=window.AFTS,box=d.querySelector('[data-player]');if(A&&box){
var eps=A.news.filter(function(n){return n.href&&typeof n.href==='object'&&/open\.spotify\.com\/episode/.test(n.href.en||'')}).sort(function(a,b){return a.date<b.date?1:-1});
var ep=eps[0];function L(){return(root.lang||'en').slice(0,2)}
function title(){var h=ep.h[L()]||ep.h.en;return h.replace(/^[^:]+:\s*/,'')}
function paint(){var s=box.querySelector('[data-ep]');if(s)s.textContent=title()}
if(ep){paint();d.querySelectorAll('.lr').forEach(function(x){x.addEventListener('change',function(){setTimeout(paint,0)})});
box.querySelector('.playb').addEventListener('click',function(){var u=(ep.href[L()]||ep.href.en),id=u.split('/episode/')[1].split('?')[0];
var f=box.querySelector('iframe');if(!f){f=d.createElement('iframe');f.loading='lazy';f.allow='autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture';f.title=title();box.appendChild(f)}
f.src='https://open.spotify.com/embed/episode/'+id+'?utm_source=afritechsports'})}else box.hidden=true}}catch(e){}
})();

// MatchIQ promo in the visitor's language (paths use the page's base, so it works on /advisory/ too); Croatian on request
(function(){var v=document.querySelector('video[data-lv]');if(!v)return;var have={en:1,fr:1,sw:1,pt:1,hr:1},pick=null;
var base=(document.body&&document.body.getAttribute('data-base'))||'';
var row=document.querySelectorAll('[data-vl]');
function set(){var l=pick||(document.documentElement.lang||'en').slice(0,2);if(!have[l])l='en';var src=base+'assets/media/matchiq-promo-'+l+'.mp4';
row.forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-vl')===l?'true':'false')});
if(v.dataset.cur===src)return;var playing=!v.paused;v.dataset.cur=src;v.poster=base+'assets/media/matchiq-promo-'+l+'.jpg';v.querySelector('source').src=src;v.load();if(playing||pick)v.play().catch(function(){})}
set();row.forEach(function(b){b.addEventListener('click',function(){pick=b.getAttribute('data-vl');set()})});
document.querySelectorAll('.lr').forEach(function(x){x.addEventListener('change',function(){pick=null;setTimeout(set,0)})})})();
// Count-up figures
(function(){var els=document.querySelectorAll('[data-count]');if(!els.length||!('IntersectionObserver' in window))return;
if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return;
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;io.unobserve(e.target);var el=e.target,end=+el.getAttribute('data-count'),t0=null;
function step(ts){if(!t0)t0=ts;var k=Math.min(1,(ts-t0)/1400),v=Math.round(end*(1-Math.pow(1-k,3)));el.textContent=v;if(k<1)requestAnimationFrame(step)}el.textContent='0';requestAnimationFrame(step)})},{threshold:.6});
els.forEach(function(e){io.observe(e)})})();
// Feature videos: start playing when on screen; sound comes on with the visitor's first tap, click or key
(function(){var vids=[].slice.call(document.querySelectorAll('video[data-auto]'));if(!vids.length)return;
var c=navigator.connection||{},lite=c.saveData||/(^|-)2g/.test(c.effectiveType||'');
var unlocked=false,current=null;
function btn(v){return v.parentNode.querySelector('[data-sound]')}
function withSound(v){vids.forEach(function(o){if(o!==v){o.muted=true;var b=btn(o);if(b)b.hidden=false}});v.muted=false;v.volume=1;var b=btn(v);if(b)b.hidden=true;var p=v.play();if(p&&p.catch)p.catch(function(){v.muted=true;if(b)b.hidden=false})}
vids.forEach(function(v){var b=btn(v);if(b)b.addEventListener('click',function(e){e.stopPropagation();unlocked=true;withSound(v)});
v.addEventListener('volumechange',function(){var b=btn(v);if(b)b.hidden=!v.muted});
v.addEventListener('play',function(){current=v})});
if(!lite&&'IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;
if(e.isIntersecting&&e.intersectionRatio>=.5){if(v.dataset.stopped)return;if(unlocked)withSound(v);else{v.muted=true;v.play().catch(function(){})}}
else if(!v.paused){v._auto=1;v.pause()}})},{threshold:[0,.5]});vids.forEach(function(v){io.observe(v);v.addEventListener('pause',function(){if(v._auto){v._auto=0;return}if(!v.ended)v.dataset.stopped=1});v.addEventListener('play',function(){delete v.dataset.stopped})})}
function unlock(){if(unlocked)return;unlocked=true;var v=vids.filter(function(x){return !x.paused})[0];if(v)withSound(v)}
['pointerdown','keydown','touchstart'].forEach(function(ev){document.addEventListener(ev,unlock,{once:true,passive:true})});
})();
// v4: full-screen menu
(function(){var b=document.querySelector('.menu-btn'),m=document.getElementById('menu');if(!b||!m)return;var root=document.documentElement;
function set(o){root.classList.toggle('menu-open',o);b.setAttribute('aria-expanded',o);m.setAttribute('aria-hidden',!o);if(o){var f=m.querySelector('a,button');if(f)setTimeout(function(){f.focus()},300)}}
b.addEventListener('click',function(){set(!root.classList.contains('menu-open'))});
m.addEventListener('click',function(e){if(e.target.closest('a,button'))set(false)});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&root.classList.contains('menu-open')){set(false);b.focus()}})})();
// v4: roll-over text on buttons and menu links (letters stagger in the menu)
(function(){function letters(n){var w=document.createTreeWalker(n,NodeFilter.SHOW_TEXT,null),list=[],x;while(x=w.nextNode())list.push(x);var i=0;list.forEach(function(tn){var f=document.createDocumentFragment();tn.nodeValue.split('').forEach(function(c){if(c===' '){f.appendChild(document.createTextNode(' '));return}var s=document.createElement('span');s.className='ch';s.style.setProperty('--i',i++);s.textContent=c;f.appendChild(s)});tn.parentNode.replaceChild(f,tn)})}
function roll(el,split){if(el.querySelector('.rl'))return;var ar=el.querySelector(':scope>.ar');if(ar)el.removeChild(ar);var inner=el.innerHTML.trim();el.innerHTML='<span class="rl"><span class="r1">'+inner+'</span><span class="r2" aria-hidden="true">'+inner+'</span></span>';if(ar)el.appendChild(ar);if(split){el.querySelectorAll('.r1,.r2').forEach(letters)}}
document.querySelectorAll('.btn:not([data-p]),.menu-btn .mb-l').forEach(function(el){roll(el,false)});
document.querySelectorAll('.mlist .ml').forEach(function(el){roll(el,true)})})();
// v4: hero project showcase, auto-advancing with wipe and phone flip
(function(){var sh=document.querySelector('[data-show]');if(!sh)return;var D=5200,mons=sh.querySelectorAll('.mon .sl'),phs=sh.querySelectorAll('.ph .sl'),meta=sh.querySelectorAll('.smeta'),dots=sh.querySelectorAll('.dots button'),pp=sh.querySelector('[data-show-pp]'),i=0,timer=null,paused=false;
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
sh.style.setProperty('--dur',D+'ms');
function ld(img){if(img&&img.dataset.src){img.src=img.dataset.src;img.removeAttribute('data-src')}}
function go(n){i=(n+mons.length)%mons.length;[mons,phs,meta,dots].forEach(function(g){g.forEach(function(e,k){e.classList.toggle('on',k===i)})});ld(mons[(i+1)%mons.length]);ld(phs[(i+1)%phs.length]);
dots.forEach(function(d){d.style.animation='none';d.offsetHeight;d.style.animation=''});arm()}
function arm(){clearTimeout(timer);if(!paused)timer=setTimeout(function(){go(i+1)},D)}
dots.forEach(function(d,k){d.addEventListener('click',function(){go(k)})});
var ico=function(p){pp.innerHTML=p?'<svg viewBox="0 0 14 14"><path d="M2 1l11 6-11 6z"/></svg>':'<svg viewBox="0 0 14 14"><rect x="2" y="1" width="3.5" height="12"/><rect x="8.5" y="1" width="3.5" height="12"/></svg>';pp.setAttribute('aria-label',p?'Play the showcase':'Pause the showcase')};
pp.addEventListener('click',function(){paused=!paused;sh.classList.toggle('paused',paused);ico(paused);if(paused)clearTimeout(timer);else arm()});
if(reduce){paused=true;sh.classList.add('paused');ico(true)}
ld(mons[1]);ld(phs[1]);arm();
document.addEventListener('visibilitychange',function(){if(document.hidden)clearTimeout(timer);else arm()})})();
// v4: tap to flip cards on touch screens
(function(){document.querySelectorAll('.fc').forEach(function(c){c.addEventListener('click',function(e){if(e.target.closest('a,button'))return;if(window.matchMedia('(hover:none)').matches)c.classList.toggle('flipped')})})})();
// v6: product galleries cross-fade with a slow zoom
(function(){document.querySelectorAll('[data-gal]').forEach(function(g){var im=g.querySelectorAll('.g'),d=g.querySelectorAll('.gdots i'),i=0;if(im.length<2)return;
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;if(reduce)return;
function go(n){i=n%im.length;im.forEach(function(x,k){x.classList.toggle('on',k===i)});d.forEach(function(x,k){x.classList.toggle('on',k===i)})}
var t=null;function start(){if(!t)t=setInterval(function(){go(i+1)},3800)}function stop(){clearInterval(t);t=null}
if('IntersectionObserver' in window){new IntersectionObserver(function(es){es.forEach(function(e){e.isIntersecting?start():stop()})}).observe(g)}else start();
d.forEach(function(x,k){x.addEventListener('click',function(){go(k)})})})})();
// Live Tournament Desk: header ticker + homepage cards from the latest desk news (only when now.py shows a live desk)
(function(){var A=window.AFTS,root=document.documentElement;if(!A||!A.news||!document.querySelector('[data-desk-ticker],[data-desk-cards]'))return;
var items=A.news.filter(function(n){var h=typeof n.href==='string'?n.href:'';return /tournament-desk\/qatar-u17-2026/.test(h)}).sort(function(a,b){return a.date<b.date?1:-1});
var base=document.body.getAttribute('data-base')||'';
function L(){return (root.lang||'en').slice(0,2)}
function fmt(d,l){try{return new Date(d+'T12:00:00Z').toLocaleDateString(l==='sw'?'sw-KE':l==='pt'?'pt-BR':l==='hr'?'hr-HR':l,{day:'numeric',month:'short'})}catch(e){return d}}
function paint(){var l=L();
document.querySelectorAll('[data-desk-ticker] .lb-run').forEach(function(run){run.textContent='';var list=items.slice(0,6);if(!list.length)return;
for(var k=0;k<2;k++)list.forEach(function(n){var a=document.createElement('a');a.href=n.href;a.target='_blank';a.rel='noopener';var s=document.createElement('small');s.textContent=fmt(n.date,l);a.appendChild(s);a.appendChild(document.createTextNode(n.h[l]||n.h.en));run.appendChild(a)});
run.style.setProperty('--lb-dur',Math.max(90,list.length*22)+'s')});
document.querySelectorAll('[data-desk-cards]').forEach(function(box){box.textContent='';items.slice(0,3).forEach(function(n,i){var a=document.createElement('a');a.className='dl-card';a.href=n.href;a.target='_blank';a.rel='noopener';
var s=document.createElement('small');s.textContent=(i===0?({en:'Latest',fr:'Dernier',sw:'Mpya kabisa',pt:'Mais recente',hr:'Najnovije'}[l])+' · ':'')+fmt(n.date,l);var b=document.createElement('b');b.textContent=n.h[l]||n.h.en;var p=document.createElement('span');p.textContent=n.p[l]||n.p.en;var e=document.createElement('em');e.textContent={en:'Read the match report →',fr:'Lire le rapport →',sw:'Soma ripoti ya mechi →',pt:'Ler o relatório →',hr:'Pročitajte izvještaj →'}[l];
a.appendChild(s);a.appendChild(b);a.appendChild(p);a.appendChild(e);box.appendChild(a)})});
document.querySelectorAll('[data-days-to]').forEach(function(el){var d=Math.ceil((Date.parse(el.getAttribute('data-days-to')+'T20:00:00+03:00')-Date.now())/864e5);el.textContent=d>0?d:0})}
paint();document.querySelectorAll('.lr').forEach(function(x){x.addEventListener('change',function(){setTimeout(paint,0)})})})();

/* v7 hero (4 Dec 2026): photos and news slides cross-fade every 7 s; a news slide leaves after its date + 7 days.
   Stops while the pointer or keyboard focus is on it, and for prefers-reduced-motion. Alt text follows the chosen language. */
(function(){try{var d=document,hx=d.querySelector('[data-hs]');
function lang(){var c=d.querySelector('input[name="lang"]:checked')||d.querySelector('input[id^="l-"]:checked');return c?c.id.replace('l-',''):'en'}
function alts(){var l=lang();d.querySelectorAll('img[data-alt-en]').forEach(function(i){var a=i.getAttribute('data-alt-'+l)||i.getAttribute('data-alt-en');if(a)i.alt=a})}
alts();d.addEventListener('change',function(e){if(e.target&&/^l-/.test(e.target.id||''))alts()});
if(!hx)return;var media=hx.querySelector('.hx-media');if(!media)return;
var today=new Date(Date.now()+3*36e5).toISOString().slice(0,10); // the day in Nairobi
[].slice.call(media.querySelectorAll('.hs[data-until]')).forEach(function(x){if(x.getAttribute('data-until')<=today)x.parentNode.removeChild(x)});
var im=[].slice.call(media.querySelectorAll('.hs')),dots=media.querySelector('.hs-dots');
if(dots){dots.innerHTML='';im.forEach(function(){dots.appendChild(d.createElement('i'))})}
var dl=dots?dots.querySelectorAll('i'):[];
function load(x){var g=x.querySelector('img')||x;if(g.dataset&&g.dataset.src&&!g.getAttribute('src')){g.src=g.dataset.src}}
var i=0;im.forEach(function(x,k){x.classList.toggle('on',k===0)});if(im[0])load(im[0]);if(dl[0])dl[0].classList.add('on');
var pp=hx.querySelector('[data-hs-pp]');if(im.length<2){if(pp)pp.hidden=true;if(dots)dots.hidden=true;return}
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches,paused=reduce,hover=false;
function show(n){load(im[n]);im[i].classList.remove('on');im[n].classList.add('on');if(dl[i])dl[i].classList.remove('on');if(dl[n])dl[n].classList.add('on');i=n;load(im[(n+1)%im.length])}
if(pp){if(reduce)pp.setAttribute('aria-pressed','true');pp.addEventListener('click',function(){paused=!paused;pp.setAttribute('aria-pressed',paused?'true':'false')})}
media.addEventListener('mouseenter',function(){hover=true});media.addEventListener('mouseleave',function(){hover=false});
media.addEventListener('focusin',function(){hover=true});media.addEventListener('focusout',function(){hover=false});
load(im[1]);setInterval(function(){if(!paused&&!hover&&!d.hidden)show((i+1)%im.length)},7000)}catch(e){}})();

/* v7 menu bar: one dropdown open at a time, close on outside tap or Escape; language picker closes once a language is chosen */
(function(){var d=document;var dds=[].slice.call(d.querySelectorAll('.dd7,.lang7'));if(!dds.length)return;
dds.forEach(function(x){x.addEventListener('toggle',function(){if(x.open)dds.forEach(function(o){if(o!==x)o.open=false})})});
d.addEventListener('click',function(e){dds.forEach(function(o){if(o.open&&!o.contains(e.target))o.open=false})});
d.addEventListener('keydown',function(e){if(e.key==='Escape')dds.forEach(function(o){if(o.open){o.open=false;var s=o.querySelector('summary');if(s)s.focus()}})});
d.querySelectorAll('.lang7 label').forEach(function(l){l.addEventListener('click',function(){setTimeout(function(){dds.forEach(function(o){if(o.classList.contains('lang7'))o.open=false})},0)})});
d.querySelectorAll('.dd7-panel a').forEach(function(a){a.addEventListener('click',function(){dds.forEach(function(o){o.open=false})})})})();

/* v7: a link to a section that sits inside a folded block opens the fold first (menu links, old links like advisory/#cv) */
(function(){var d=document;function go(){var h=location.hash.slice(1);if(!h)return;var t=d.getElementById(decodeURIComponent(h));if(!t)return;
var p=t,opened=false;while(p&&p!==d.body){if(p.tagName==='DETAILS'&&!p.open){p.open=true;opened=true}p=p.parentNode}
if(opened)setTimeout(function(){t.scrollIntoView({block:'start'})},30)}
go();window.addEventListener('hashchange',go);
d.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*="#"]');if(!a)return;var u=new URL(a.href,location.href);if(u.pathname===location.pathname&&u.hash){setTimeout(go,0)}})})();

/* v7 live bar: slower, and a finger on it holds it still while you read */
(function(){var d=document;d.querySelectorAll('.lb-tick').forEach(function(t){var r;t.addEventListener('touchstart',function(){clearTimeout(r);t.classList.add('hold')},{passive:true});
t.addEventListener('touchend',function(){r=setTimeout(function(){t.classList.remove('hold')},4000)},{passive:true})})})();

// Beyond the Scoreboard motion: plays once in view, then Replay
(function(){var b=document.querySelectorAll('.sb');if(!b.length)return;
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var lite=navigator.connection&&(navigator.connection.saveData||/2g/.test(navigator.connection.effectiveType||''));
if(reduce||lite||!('IntersectionObserver' in window))return;
b.forEach(function(el){el.classList.add('armed');var btn=el.querySelector('.sb-replay'),t;
function play(){el.classList.remove('play','done');void el.offsetWidth;el.classList.add('play');clearTimeout(t);t=setTimeout(function(){el.classList.add('done')},11049)}
if(btn)btn.addEventListener('click',play);
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){io.unobserve(el);play()}})},{threshold:.35});io.observe(el)})})();

// News motion cards (Andrew, 29 Nov 2026, 5B-D): each matchday's scores count up once when the item comes into view
(function(){try{if(!('IntersectionObserver' in window))return;if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return;
function run(g){var bs=g.querySelectorAll('b[data-to]'),t0=null;function st(ts){if(!t0)t0=ts;var p=Math.min(1,(ts-t0)/900),e=1-Math.pow(1-p,3);
bs.forEach(function(b){var v=b.getAttribute('data-to').split('-');b.textContent=Math.round(v[0]*e)+'-'+Math.round(v[1]*e)});if(p<1)requestAnimationFrame(st)}requestAnimationFrame(st)}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){io.unobserve(e.target);run(e.target)}})},{threshold:.4});
function arm(){document.querySelectorAll('.nsc:not([data-mo])').forEach(function(g){g.setAttribute('data-mo','1');io.observe(g)})}
arm();setTimeout(arm,500)}catch(e){}})();
/* Sports Technology card: this week's photo (changes every Monday, Doha time), even if the site was not rebuilt (Andrew, 6 Dec 2026) */
(function(){try{var i=document.querySelector('img[data-rot]');if(!i)return;var r=JSON.parse(i.getAttribute('data-rot'));
var now=new Date(Date.now()+3*36e5),s=new Date(r.start+'T00:00:00Z'),w=Math.floor((now-s)/6048e5),n=r.photos.length,p=r.photos[((w%n)+n)%n];
var pre=(i.getAttribute('src')||'').split('assets/')[0];if(i.getAttribute('src')!==pre+p[0]){i.src=pre+p[0];['en','fr','sw','pt','hr'].forEach(function(k,j){i.setAttribute('data-alt-'+k,p[j+1]||p[1])});
var l=(document.documentElement.lang||'en').slice(0,2);i.alt=i.getAttribute('data-alt-'+l)||p[1];i.classList.remove('tall')}}catch(e){}})();
// 3D pitch analyses: the list comes from the MatchIQ library's 3d/index.json, so new matches join on their own
(function(){try{var d=document,u=d.querySelector('[data-p3d]');if(!u||!window.fetch)return;
fetch(u.getAttribute('data-p3d')).then(function(r){return r.json()}).then(function(j){var L=['en','fr','sw','pt','hr'];
function t(o){return L.map(function(l){var s=d.createElement('span');s.className='t t-'+l;s.lang=l;s.textContent=o[l]||o.en;return s.outerHTML}).join('')}
j.matches.sort(function(a,b){return (b.date||'')<(a.date||'')?-1:(b.date||'')>(a.date||'')?1:0}); // newest first
u.innerHTML=j.matches.map(function(m){return '<li style="margin:6px 0">'+L.map(function(l){return '<a class="t t-'+l+'" lang="'+l+'" target="_blank" rel="noopener" href="'+(m.url[l]||m.url.en)+'"><b>'+(m.title[l]||m.title.en)+'</b></a>'}).join('')+'<br><small>'+t(m.when)+'</small></li>'}).join('');u.hidden=false}).catch(function(){})}catch(e){}})();
/* one-language main heading (free website check, 17 Dec 2026): swap it in when the language changes on the page */
(function(){var h=document.querySelector('h1[data-h1]');if(!h)return;var m;try{m=JSON.parse(h.getAttribute('data-h1'))}catch(e){return}
function set(){var c=document.querySelector('.lr:checked');var l=c?c.id.slice(2):'en';if(m[l])h.innerHTML=m[l]}
document.querySelectorAll('.lr').forEach(function(x){x.addEventListener('change',function(){setTimeout(set,0)})});
/* also when the page picks the language itself (a saved choice or ?lang=) */set();setTimeout(set,0);window.addEventListener('load',set)})();

/* News page: a pinned item (the course) stays on top until its last day, then takes its place by date, even if the site was not rebuilt (Andrew, 23 Dec 2026) */
(function(){try{var d=document;[].slice.call(d.querySelectorAll('.ni[data-pin]')).forEach(function(p){if(Date.now()<Date.parse(p.getAttribute('data-pin')))return;
p.removeAttribute('data-pin');var day=p.getAttribute('data-date'),all=[].slice.call(d.querySelectorAll('.newsp .ni[data-date]')).filter(function(x){return x!==p});
var next=all.filter(function(x){return x.getAttribute('data-date')<=day})[0];if(!next)return;
if(next.parentNode===p.parentNode){p.parentNode.insertBefore(p,next);return}
var m=next.closest('.nmonth');if(!m||m.getAttribute('data-date')!==day.slice(0,7)){p.parentNode.appendChild(p);return}
next.parentNode.insertBefore(p,next);[].forEach.call(m.querySelectorAll('summary .t'),function(s){s.textContent=s.textContent.replace(/· (\d+)/,function(_,n){return '· '+(+n+1)})})})}catch(e){}})();
