#!/usr/bin/env python3
"""Builds afritechsports.github.io: home, three pillar pages, privacy, redirects, shared assets."""
import os, json, secrets, string, shutil, html
from urllib.parse import quote
from content import *

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "out")
SITE = "https://afritechsports.github.io/"
FONTS = open(os.path.join(ROOT, "fonts.css")).read()
EMAIL = "andrewrukidi@gmail.com"
WA = "254723859787"
LI_CO = "https://www.linkedin.com/company/afritech-sports-technology-and-innovation-group-limited/"
LI_AR = "https://www.linkedin.com/in/andrew-r-b1b514"
LANGS = [("en", "English"), ("fr", "Français"), ("sw", "Kiswahili"), ("pt", "Português")]
SHEET_URL = "https://script.google.com/macros/s/AKfycbzneuWkn_1svVc7ty1YP54MT1Z-1tH3ouJGSQBXDKk32prFDXdqNXM5V_5iuCO_MfYHog/exec"
GOAT = "https://afritechsports.goatcounter.com/count"
E = html.escape
# the course fee page (content.py PAY). AFTS_PAY=preview: build it to look at only
PREVIEW = os.environ.get("AFTS_PAY") == "preview"
PAY_ON = PREVIEW or PAY["on"]
if PAY_ON and bool(PAY["phone"]) == bool(PAY["paybill"]):
    raise SystemExit("Build stopped: the course fee page needs one M-Pesa number, a phone or a paybill (content.py, PAY).")

def ref():
    return "AFTS" + "".join(secrets.choice(string.ascii_uppercase + string.digits) for _ in range(8))

def write(path, s, mode="w"):
    p = os.path.join(OUT, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, mode).write(s)

# ---------------------------------------------------------------- CSS
CSS = FONTS + """
:root{--navy:#041448;--navy2:#041448;--teal:#006CD2;--teal2:#006CD2;--cta:#006CD2;--wa:#006CD2;--ink:#041448;--text:#24324a;--muted:#55627a;--bg:#EEF1F7;--card:#fff;--line:#D6DEE8;--tint:#E6F0FA}
@media (prefers-color-scheme:dark){:root{--ink:#E6EEF7;--text:#D5DEEA;--muted:#A3B1C4;--bg:#0E1726;--card:#16223A;--line:#2A3A55;--tint:#123A3A}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-padding-top:120px}
body{margin:0;background:var(--bg);color:var(--text);font:17px/1.55 "Source Sans 3",-apple-system,sans-serif}
a{color:var(--teal)}img{max-width:100%;display:block}
.lr{position:absolute;opacity:0;pointer-events:none}
.top{background:var(--navy2);color:#fff;position:sticky;top:0;z-index:20;padding-top:env(safe-area-inset-top)}
.top-in{max-width:1080px;margin:0 auto;padding:8px 16px;display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;flex:1;min-width:200px}
.brand img{width:40px;height:40px;border-radius:9px;background:#fff;padding:3px}
.brand b{font:700 22px/1 "Barlow Condensed",sans-serif;letter-spacing:.3px}
.brand small{display:block;font:700 11px/1.4 "Barlow Condensed",sans-serif;letter-spacing:1.3px;opacity:.75;text-transform:uppercase}
.langs{display:flex;gap:6px}
.langs label{border:1px solid rgba(255,255,255,.35);color:#fff;border-radius:999px;padding:5px 12px;font-weight:600;font-size:14px;cursor:pointer;min-height:36px;display:inline-flex;align-items:center}
#l-en:checked~.top label[for=l-en],#l-fr:checked~.top label[for=l-fr],#l-sw:checked~.top label[for=l-sw],#l-pt:checked~.top label[for=l-pt]{background:var(--teal);border-color:var(--teal)}
.lr:focus-visible~.top .langs{outline:2px solid var(--teal2);outline-offset:3px;border-radius:8px}
.nav{background:var(--navy)}
.nav-in{max-width:1080px;margin:0 auto;padding:0 10px}
.nl{display:none;align-items:center}
.nm{display:flex;align-items:center;justify-content:space-between}
@media (min-width:900px){.nl{display:flex}.nm{display:none}}
.nav a,.nav summary,.nav .nt{color:#E6EEF7;text-decoration:none;font:700 15px/1 "Barlow Condensed",sans-serif;letter-spacing:.3px;text-transform:uppercase;padding:14px 9px;border-bottom:3px solid transparent;cursor:pointer;background:none;border-top:0;border-left:0;border-right:0;min-height:46px;display:inline-flex;align-items:center}
.nav a.on,.nav a:hover,.nav summary:hover{border-bottom-color:var(--teal2);color:#fff}
.nav summary{list-style:none}.nav summary::-webkit-details-marker{display:none}
.nl summary:after{content:" ▾";white-space:pre}
.nav .nt{margin-left:auto;background:var(--wa);color:#fff;border-radius:10px;border-bottom:0;padding:10px 14px;min-height:38px;margin-top:4px;margin-bottom:4px}
.dd{position:relative}
.ddl{position:absolute;top:100%;left:0;min-width:230px;background:var(--navy2);border-radius:0 0 12px 12px;padding:6px 0;box-shadow:0 12px 28px rgba(0,0,0,.3);z-index:30;display:flex;flex-direction:column}
.mm .ddl{left:auto;right:0;min-width:260px}
.ddl a,.ddl .nt{padding:12px 16px;border-bottom:0;width:100%}
.ddl a:hover{background:var(--navy)}
.ddl .nt{margin:8px 12px 6px;width:auto;justify-content:center}
.ds{color:var(--teal2);font:700 12px/1 "Barlow Condensed",sans-serif;letter-spacing:1.3px;text-transform:uppercase;padding:12px 16px 4px;border-top:1px solid rgba(255,255,255,.12);margin-top:6px}
.t{display:none}
#l-en:checked~* .t-en,#l-fr:checked~* .t-fr,#l-sw:checked~* .t-sw,#l-pt:checked~* .t-pt{display:inline}
#l-en:checked~* div.t-en,#l-fr:checked~* div.t-fr,#l-sw:checked~* div.t-sw,#l-pt:checked~* div.t-pt,#l-en:checked~* p.t-en,#l-fr:checked~* p.t-fr,#l-sw:checked~* p.t-sw,#l-pt:checked~* p.t-pt,#l-en:checked~* section.t-en,#l-fr:checked~* section.t-fr,#l-sw:checked~* section.t-sw,#l-pt:checked~* section.t-pt{display:block}
.hero{background:radial-gradient(120% 140% at 85% 0%,#1d4f7a 0%,var(--navy) 45%,var(--navy2) 100%);color:#fff;position:relative;overflow:hidden}
.hero:after{content:"";position:absolute;right:-120px;top:-120px;width:420px;height:420px;border:2px solid rgba(255,255,255,.08);border-radius:50%;box-shadow:0 0 0 70px rgba(255,255,255,.03)}
.hero-in{max-width:1080px;margin:0 auto;padding:30px 16px 34px;position:relative;z-index:1}
.eyebrow{font:700 14px/1 "Barlow Condensed",sans-serif;letter-spacing:2px;text-transform:uppercase;color:var(--teal2);margin:0 0 12px}
h1{font:700 38px/1.05 "Barlow Condensed",sans-serif;margin:0 0 14px;max-width:22ch}
@media (min-width:720px){h1{font-size:54px}}
.lead{margin:0;max-width:66ch;opacity:.95}
.acts{display:flex;flex-wrap:wrap;gap:10px;margin-top:20px}
.btn{display:inline-flex;align-items:center;gap:8px;min-height:48px;padding:12px 18px;border-radius:12px;font:700 17px/1.2 "Source Sans 3",sans-serif;text-decoration:none;border:0;cursor:pointer}
.btn.wa{background:var(--wa);color:#fff}.btn.wa:hover{filter:brightness(1.08)}
.btn.ghost{background:transparent;border:1.5px solid rgba(255,255,255,.6);color:#fff}
.wrap .btn.ghost,.modal .btn.ghost{border-color:var(--line);color:var(--ink)}
.btn.sm{min-height:40px;padding:8px 14px;font-size:15px}
.small{font-size:15px;opacity:.85;margin:12px 0 0}
.wrap{max-width:1080px;margin:0 auto;padding:8px 16px 24px}
h2{font:700 30px/1.15 "Barlow Condensed",sans-serif;color:var(--ink);margin:34px 0 14px}
h3{font:700 23px/1.2 "Barlow Condensed",sans-serif;color:var(--ink);margin:0 0 6px}
.cards{display:grid;gap:14px;grid-template-columns:1fr}
@media (min-width:680px){.cards{grid-template-columns:1fr 1fr}}
@media (min-width:980px){.cards.three{grid-template-columns:1fr 1fr 1fr}}
.card{display:flex;flex-direction:column;gap:6px;background:var(--card);border:1px solid var(--line);border-top:5px solid var(--teal);border-radius:14px;padding:18px;color:var(--text);text-decoration:none}
a.card:hover{border-color:var(--teal);box-shadow:0 0 0 3px rgba(13,148,136,.2)}
.tag{font:700 14px/1 "Barlow Condensed",sans-serif;letter-spacing:1.3px;text-transform:uppercase;color:var(--teal)}
.card .d{color:var(--muted);flex:1}
.card ul{margin:4px 0 0;padding-left:18px;color:var(--muted)}
.go{color:var(--cta);font-weight:700;margin-top:4px;text-decoration:none}
.row{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.news{display:grid;gap:12px}.nsc{display:grid;gap:6px;margin:10px 0 2px}.nsr{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:10px;font-size:16px;color:#041448}.nsr span:first-child{text-align:right}.nsr b{background:#041448;color:#EEF1F7;border-radius:8px;padding:3px 10px;font-variant-numeric:tabular-nums;min-width:52px;text-align:center}.nsr .af{color:#0059AD;font-weight:700}
.ni{display:block;background:var(--card);border:1px solid var(--line);border-left:6px solid var(--cta);border-radius:12px;padding:14px 16px;text-decoration:none;color:var(--text)}
.ni .m{font:700 13px/1 "Barlow Condensed",sans-serif;letter-spacing:1.2px;text-transform:uppercase;color:var(--teal);margin-bottom:6px}
.ni b{display:block;color:var(--ink);font-size:18px}
.proof{display:grid;gap:14px;grid-template-columns:1fr}
@media (min-width:680px){.proof{grid-template-columns:1fr 1fr}}
.pf{background:var(--tint);border-radius:14px;padding:16px 18px}
.pf b{display:block;font:700 21px/1.2 "Barlow Condensed",sans-serif;color:var(--ink);margin-bottom:4px}
.prod{display:grid;gap:0;background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden;margin-bottom:18px}
@media (min-width:820px){.prod{grid-template-columns:5fr 6fr}}
.prod img{width:100%;height:100%;max-height:460px;object-fit:cover;background:#fff;min-height:220px}
.prod .pb{padding:20px}
.prod .pmatch{grid-column:1/-1;padding:20px;border-top:1px solid var(--line)}.pmatch h4{font-size:21px;margin:0 0 6px}.pm-grid{display:grid;gap:18px;margin-top:12px}@media (min-width:820px){.pm-grid{grid-template-columns:2fr 3fr}}.pm-shots{display:grid;grid-template-columns:1fr 1fr;gap:10px;align-items:start}.prod .pm-shots img{max-height:560px;min-height:0;height:auto;object-fit:cover;object-position:top;border-radius:10px;border:1px solid var(--line)}.pm-tw{overflow-x:auto}.pm-t{border-collapse:collapse;width:100%;font-size:16px}.pm-t th,.pm-t td{padding:7px 8px;border-bottom:1px solid var(--line);text-align:right;vertical-align:top}.pm-t th.pm-rl,.pm-t thead th:first-child{text-align:left!important}.pm-t thead th{font-size:13px}.pm-note{font-size:16px}
.prod dl{margin:10px 0 0}.prod dt{font:700 15px/1 "Barlow Condensed",sans-serif;letter-spacing:1px;text-transform:uppercase;color:var(--teal);margin-top:12px}.prod dd{margin:4px 0 0}
.steps{display:grid;gap:12px;grid-template-columns:1fr 1fr;counter-reset:s}
@media (min-width:820px){.steps{grid-template-columns:repeat(4,1fr)}}
.st{background:var(--tint);border-radius:14px;padding:14px 16px;counter-increment:s}
.st:before{content:counter(s);display:inline-grid;place-items:center;width:30px;height:30px;border-radius:50%;background:var(--teal);color:#fff;font-weight:700;margin-bottom:8px}
.st b{display:block;color:var(--ink);font-size:18px}
.sec{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px;margin-top:18px}
.sec.media{display:grid;gap:18px}
#final{border-top:6px solid var(--cta)}#final h3{font-size:32px!important}
@media (min-width:820px){.sec.media{grid-template-columns:2fr 3fr;align-items:start}}
.sec.media img{border-radius:12px;width:100%;max-height:520px;object-fit:cover;object-position:top;border:1px solid var(--line)}
.ev{display:grid;gap:12px;margin-top:14px}
@media (min-width:820px){.ev{grid-template-columns:repeat(3,1fr)}}
.evc{border:1px solid var(--line);border-radius:12px;padding:14px;background:var(--bg)}
.evc .m{font:700 13px/1.2 "Barlow Condensed",sans-serif;letter-spacing:1px;text-transform:uppercase;color:var(--muted)}
.evc .s{display:inline-block;font-size:13px;font-weight:700;border-radius:999px;padding:2px 10px;margin:6px 0}
.evc .s.past{background:var(--line);color:var(--ink)}.evc .s.next{background:var(--cta);color:#fff}
.eph{margin:16px 0 6px;font-size:17px}
.eps{list-style:none;margin:0;padding:0;display:grid;gap:6px}
.eps li{display:grid;grid-template-columns:4.2em minmax(0,1fr);gap:8px;align-items:baseline;border-top:1px solid var(--line);padding-top:6px}
.eps .ed{font-size:13px;color:var(--muted);font-weight:600}
.eps a{font-weight:600}
.pods{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.pods a{border:1px solid var(--line);background:var(--card);border-radius:999px;padding:8px 14px;text-decoration:none;font-weight:600;color:var(--ink)}
.band{background:var(--card);border:1px solid var(--line);border-left:6px solid var(--cta);border-radius:14px;padding:20px;margin-top:34px}
.band h2{margin-top:0}
.contact,.note{color:var(--muted);font-size:15px;margin-top:14px}
.foot{max-width:1080px;margin:0 auto;padding:18px 16px 30px;color:var(--muted);font-size:13px;text-align:center;border-top:1px solid var(--line)}
.back{display:inline-block;margin:18px 0 0;font-weight:600}
.modal{position:fixed;inset:0;background:rgba(10,20,35,.6);display:none;align-items:flex-end;justify-content:center;z-index:50}
.modal.open{display:flex}
@media (min-width:640px){.modal{align-items:center}}
.mbox{background:var(--card);color:var(--text);width:100%;max-width:520px;max-height:92vh;overflow:auto;border-radius:18px 18px 0 0;padding:20px 18px calc(18px + env(safe-area-inset-bottom))}
@media (min-width:640px){.mbox{border-radius:18px}}
.mbox h3{font-size:26px}
.f{display:block;margin-top:12px;font-weight:600;color:var(--ink);font-size:15px}
.f select,.f input[type=text]{display:block;width:100%;margin-top:5px;font:16px "Source Sans 3",sans-serif;padding:11px 12px;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--text)}
.ck{display:flex;gap:10px;align-items:flex-start;margin-top:14px;font-size:14px;color:var(--muted)}
.ck input{width:22px;height:22px;margin-top:2px;flex:none}
.err{color:#C0392B;font-size:14px;margin-top:10px;display:none}
.minor{background:var(--tint);border-radius:10px;padding:8px 12px;font-size:14px;margin-top:10px}
"""

# ---------------------------------------------------------------- JS
def js():
    picker = {"pick": {k: v for k, v in PICK.items()},
              "types": [[k, lab, t, lv] for k, lab, t, lv in TYPES],
              "teams": [[k, lab] for k, lab in TEAMS],
              "levels": [[k, lab] for k, lab in LEVELS],
              "news": [dict(it, scores=NEWS_SCORES[it["h"]["en"].split(":")[0]]) if it["h"]["en"].split(":")[0] in NEWS_SCORES else it for it in NEWS], "wa": WA, "email": EMAIL, "sheet": SHEET_URL}
    return "window.AFTS=" + json.dumps(picker, ensure_ascii=False) + ";\n" + r"""
(function(){
var A=window.AFTS,ok={en:1,fr:1,sw:1,pt:1,hr:1};
function lang(){var c=document.querySelector('.lr:checked');return c?c.id.slice(2):'en'}
function T(o){return o[lang()]||o.en}
function src(){var m=/[?&]src=([a-z0-9_-]+)/i.exec(location.search);return m?m[1].toLowerCase():''}
// language: every desk link opens that desk's copy in the reader's language (Andrew, 16 Dec 2026)
function deskL(v){var T='https://afritechsports.github.io/tournament-desk/',M='https://afritechsports.github.io/matchiq/',J=T+'hnl-juniori/',C='https://afritechsports.github.io/cv-desk/';document.querySelectorAll('a[href^="'+T+'"],a[href^="'+M+'"],a[href^="'+C+'"]').forEach(function(a){var e=a.getAttribute('data-en')||a.getAttribute('href'),h=e,p=e.split(/[?#]/)[0],r;a.setAttribute('data-en',e);if(v!=='en'&&/\/$/.test(p)){if(e.indexOf(J)===0){r=e.slice(J.length);if(!/^(hr|fr|sw|pt)\//.test(r))h=J+v+'/'+r}else if(v!=='hr'&&e.indexOf(T)===0){r=e.slice(T.length);if(!/^(fr|sw|pt|app)\//.test(r))h=T+v+'/'+r}else if(e.indexOf(M)===0){r=e.slice(M.length);if(!/^(hr|fr|sw|pt)\//.test(r))h=M+v+'/'+r}else if(e.indexOf(C)===0&&e.indexOf('?')<0){h=p+'?lang='+v+e.slice(p.length)}}a.setAttribute('href',h)})}
try{var k=null,m=/[?&]lang=(en|fr|sw|pt|hr)/.exec(location.search);if(m)k=m[1];var pl=document.body.getAttribute('data-lang'),own=document.referrer.indexOf(location.host)>0;if(!k&&pl&&!own)k=pl;if(!k){try{k=localStorage.getItem('afts-lang')}catch(e){}}if(!k&&pl)k=pl;
if(!k||!ok[k]){var l=(navigator.language||'').toLowerCase();k=l.indexOf('fr')===0?'fr':l.indexOf('sw')===0?'sw':l.indexOf('pt')===0?'pt':(l.indexOf('hr')===0||l.indexOf('bs')===0)?'hr':'en'}
var r=document.getElementById('l-'+k);if(r)r.checked=true;document.documentElement.lang=k;deskL(k);
document.querySelectorAll('.lr').forEach(function(x){x.addEventListener('change',function(){var v=this.id.slice(2);document.documentElement.lang=v;try{localStorage.setItem('afts-lang',v)}catch(e){};try{if(document.body.hasAttribute('data-page'))history.replaceState(null,'',(v==='en'?'./':v+'.html')+location.search+location.hash)}catch(e){};deskL(v);fillPicker()})})}catch(e){}
// keep ?src on internal links
try{var s=src();if(s)document.querySelectorAll('a[href]').forEach(function(a){var h=a.getAttribute('href');if(!h||/^(https?:|mailto:|tel:|#|data:)/i.test(h))return;var p=h.split('#');a.setAttribute('href',p[0]+(p[0].indexOf('?')<0?'?':'&')+'src='+s+(p.length>1?'#'+p[1]:''))})}catch(e){}
// news: 7 days on the home page, all items on the pillar page
try{var now=Date.now(),base=document.body.getAttribute('data-base')||'';
document.querySelectorAll('[data-news]').forEach(function(box){var mode=box.getAttribute('data-news'),list=box.querySelector('.news'),n=0;
A.news.forEach(function(it){var age=(now-Date.parse(it.date+'T00:00:00Z'))/864e5;if(age<0)return;
if(mode==='home'&&age>=7)return;if(mode!=='home'&&it.pillar!==mode)return;
var a=document.createElement(it.href?'a':'div');a.className='ni';if(it.href){var hr=typeof it.href==='string'?it.href:it.href.en;var ext=/^https?:/.test(hr);a.href=ext?hr:base+hr;if(ext){a.target='_blank';a.rel='noopener';}if(typeof it.href!=='string'){(function(a,m){a.addEventListener('click',function(){var k=(document.documentElement.lang||'en').slice(0,2);a.href=m[k]||m.en})})(a,it.href)}}
var d=new Date(it.date+'T12:00:00Z');
['en','fr','sw','pt','hr'].forEach(function(L){var sp=document.createElement('span');sp.className='t t-'+L;sp.setAttribute('lang',L);
var ds=d.toLocaleDateString(L==='sw'?'sw-KE':L==='pt'?'pt-BR':L==='hr'?'hr-HR':L,{day:'numeric',month:'long',year:'numeric'});
sp.innerHTML='<div class="m"></div><b></b><span></span>';sp.querySelector('.m').textContent=ds;sp.querySelector('b').textContent=it.h[L];sp.querySelector('span').textContent=it.p[L];a.appendChild(sp)});
if(it.scores){a.querySelectorAll('.t').forEach(function(sp){var L=sp.getAttribute('lang'),g=document.createElement('div');g.className='nsc';it.scores.forEach(function(r){var row=document.createElement('div');row.className='nsr';[['h',r.h[L]||r.h.en],['s',r.hs+'-'+r.as],['a',r.a[L]||r.a.en]].forEach(function(c){var e=document.createElement(c[0]==='s'?'b':'span');e.textContent=c[1];if(c[0]==='s')e.setAttribute('data-to',c[1]);if(c[0]===r.af)e.className='af';row.appendChild(e)});g.appendChild(row)});sp.appendChild(g)})}list.appendChild(a);n++});
if(n)box.hidden=false})}catch(e){}
// menus: one open at a time, close on outside tap
try{document.addEventListener('click',function(e){document.querySelectorAll('.nav details[open]').forEach(function(d){if(!d.contains(e.target))d.open=false})})}catch(e){}
// who-are-you picker
var M,topic=null;
function opt(sel,arr,ph){sel.innerHTML='';var o=document.createElement('option');o.value='';o.textContent=ph;sel.appendChild(o);arr.forEach(function(x){var o=document.createElement('option');o.value=x[0];o.textContent=T(x[1]);sel.appendChild(o)})}
function fillPicker(){if(!M)return;var P=A.pick;
['title','sub','consent','minor','cancel'].forEach(function(k){var e=M.querySelector('[data-p='+k+']');if(e)e.textContent=T(P[k])});
['type','team','level','country','city','org'].forEach(function(k){M.querySelector('[data-l='+k+']').firstChild.nodeValue=T(P[k])});
M.querySelector('[data-p=go_wa]').textContent=T(P.go_wa);M.querySelector('[data-p=go_mail]').textContent=T(P.go_mail);
var ty=M.querySelector('#pk-type'),v=ty.value;opt(ty,A.types,T(P.choose));ty.value=v;
var tm=M.querySelector('#pk-team'),v2=tm.value;opt(tm,A.teams,T(P.choose));tm.value=v2;
var lv=M.querySelector('#pk-level'),v3=lv.value;opt(lv,A.levels,T(P.choose));lv.value=v3;show()}
function show(){var t=M.querySelector('#pk-type').value,row=A.types.filter(function(x){return x[0]===t})[0]||[0,0,0,0];
M.querySelector('#pk-teamw').hidden=!row[2];M.querySelector('#pk-levelw').hidden=!row[3];M.querySelector('[data-p=minor]').hidden=!(t==='player'||t==='parent')}
function label(sel){var o=sel.options[sel.selectedIndex];return o&&sel.value?o.textContent:''}
function collect(){var g=function(i){return M.querySelector(i)};var ty=g('#pk-type');
return{type:ty.value,typeL:label(ty),team:g('#pk-teamw').hidden?'':label(g('#pk-team')),level:g('#pk-levelw').hidden?'':label(g('#pk-level')),
country:g('#pk-country').value.trim(),city:g('#pk-city').value.trim(),org:g('#pk-org').value.trim(),consent:g('#pk-ok').checked}}
function message(d){var P=A.pick,who=[d.typeL,d.team,d.level].filter(Boolean).join(' · '),where=[d.city,d.country].filter(Boolean).join(', ');
var c=lang()==='fr'?' : ':': ';var s=T(P.hello)+' '+T(P.iam)+c+who+(where?' ('+T(P.from)+' '+where+')':'')+(d.org?', '+d.org:'')+'. ';
if(topic)s+=T(P.about)+c+topic+'. ';return s+'['+location.pathname+(src()?' · '+src():'')+']'}
function save(d){try{if(window.goatcounter&&goatcounter.count)goatcounter.count({path:'picker/'+d.type+'/'+(d.country||'-').toLowerCase(),title:d.typeL,event:true})}catch(e){}
if(!A.sheet)return;try{var b=new URLSearchParams({type:d.typeL,team:d.team,level:d.level,country:d.country,city:d.city,org:d.org,topic:topic||'',page:location.pathname,lang:lang(),src:src(),consent:'yes'});
if(navigator.sendBeacon)navigator.sendBeacon(A.sheet,b);else fetch(A.sheet,{method:'POST',mode:'no-cors',body:b})}catch(e){}}
function submit(via){var d=collect();var err=M.querySelector('.err');if(!d.type||!d.country||!d.consent){err.textContent=T(A.pick.need);err.style.display='block';return}
err.style.display='none';save(d);var msg=message(d);
if(via==='wa')window.open('https://wa.me/'+A.wa+'?text='+encodeURIComponent(msg),'_blank','noopener');
else location.href='mailto:'+A.email+'?subject='+encodeURIComponent('Afritech Sports: '+d.typeL+(d.country?' · '+d.country:''))+'&body='+encodeURIComponent(msg);
close()}
function close(){M.classList.remove('open');document.body.style.overflow=''}
function open(t,preset){topic=t;M.classList.add('open');document.body.style.overflow='hidden';
if(preset){M.querySelector('#pk-type').value=preset;show()}setTimeout(function(){M.querySelector('#pk-type').focus()},50)}
M=document.getElementById('picker');if(M){fillPicker();
M.querySelector('#pk-type').addEventListener('change',show);
M.querySelector('[data-p=go_wa]').addEventListener('click',function(){submit('wa')});
M.querySelector('[data-p=go_mail]').addEventListener('click',function(){submit('mail')});
M.querySelector('[data-p=cancel]').addEventListener('click',close);
M.addEventListener('click',function(e){if(e.target===M)close()});
document.addEventListener('keydown',function(e){if(e.key==='Escape')close()});
if(location.hash==='#talk')setTimeout(function(){open(null,'')},300);
document.querySelectorAll('[data-pick]').forEach(function(b){b.addEventListener('click',function(e){e.preventDefault();document.querySelectorAll('.nav details[open]').forEach(function(d){d.open=false});
var tp=this.getAttribute('data-topic');var tt=null;if(tp){try{tt=JSON.parse(tp)[lang()]}catch(x){}}
open(tt,this.getAttribute('data-pick'))})})}
})();
"""

# ---------------------------------------------------------------- page shell
def tri(d, tag="span", cls=""):
    """Render a {en,fr,sw} dict as three language spans; plain strings pass through."""
    if isinstance(d, str):
        return E(d)
    c = (cls + " ") if cls else ""
    return "".join(f'<{tag} class="{c}t t-{l}" lang="{l}">{d[l]}</{tag}>' for l, _ in LANGS)

import json as _json
# Google: name the site and the company "Afritech Sports" so a search for the name finds this home site (Andrew, 27 Nov 2026)
LD = "".join('<script type="application/ld+json">' + _json.dumps(x, ensure_ascii=False) + "</script>" for x in (
    {"@context": "https://schema.org", "@type": "WebSite", "name": "Afritech Sports", "alternateName": ["Afritech Sports Technology and Innovation Group", "Afritech Sports Technology and Innovation Group Limited", "afritechsports"], "url": "https://afritechsports.github.io/"},
    {"@context": "https://schema.org", "@type": "Organization", "name": "Afritech Sports", "legalName": "Afritech Sports Technology and Innovation Group Limited", "alternateName": ["Afritech Sports Technology and Innovation Group", "Afritech Sports Technology and Innovation Group Ltd"],
     "url": "https://afritechsports.github.io/", "logo": "https://afritechsports.github.io/assets/img/logo.jpg", "email": "andrewrukidi@gmail.com", "telephone": "+254723859787",
     "address": {"@type": "PostalAddress", "streetAddress": "FCB Mihrab, Kilimani Rd", "addressLocality": "Nairobi", "addressCountry": "KE"},
     "sameAs": ["https://www.linkedin.com/company/afritech-sports-technology-and-innovation-group-limited/", "https://afritechsports.github.io/tournament-desk/"]},
    # Free website check, 17 Dec 2026: services and area served for search engines and AI assistants. Street address and 24-hour reply from Andrew (17 Dec 2026).
    {"@context": "https://schema.org", "@type": "ProfessionalService", "name": "Afritech Sports", "url": "https://afritechsports.github.io/",
     "parentOrganization": {"@type": "Organization", "name": "Afritech Sports Technology and Innovation Group Limited"},
     "image": "https://afritechsports.github.io/assets/img/logo.jpg", "email": "andrewrukidi@gmail.com", "telephone": "+254723859787",
     "address": {"@type": "PostalAddress", "streetAddress": "FCB Mihrab, Kilimani Rd", "addressLocality": "Nairobi", "addressCountry": "KE"},
     "areaServed": [{"@type": "Place", "name": "Africa"}, {"@type": "Place", "name": "Worldwide"}],
     "knowsLanguage": ["en", "fr", "sw", "pt-BR", "hr"],
     "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Football services", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in (
         "Scouting dossiers", "Match analysis and MatchIQ", "Football CVs", "Contracts and transfers", "Workshops and webinars",
         "Smart shin guards", "GPS vests", "Live tournament desks")]}}))

def page(path, title, desc, body, base, active=""):
    r = ref()
    url = SITE + path
    home_href = base or "./"
    prim = [(home_href, "nav_home", active == ""), *[(f"{base}{slug}/", key, slug == active) for slug, key in [("technology", "nav_tech"), ("advisory", "nav_adv"), ("innovation", "nav_inn")]]]
    desks = [(MIQ, "nav_miq"), (DESK, "nav_desk"), (CVD, "nav_cv")]
    links = "".join(f'<a href="{h}" class="{"on" if on else ""}"{" aria-current=page" if on else ""}>{tri(UI[k])}</a>' for h, k, on in prim)
    dl = "".join(f'<a href="{h}">{tri(UI[k])} ↗</a>' for h, k in desks)
    talk = f'<button type="button" class="nt" data-pick="">{tri(UI["nav_talk"])}</button>'
    nav = (f'<div class="nl">{links}<details class="dd"><summary>{tri(UI["nav_desks"])}</summary><div class="ddl">{dl}</div></details>{talk}</div>'
           f'<div class="nm"><a href="{home_href}" class="nh{" on" if active=="" else ""}">⌂ {tri(UI["nav_home"])}</a>'
           f'<details class="dd mm"><summary>☰ {tri(UI["nav_menu"])}</summary><div class="ddl">'
           + "".join(f'<a href="{h}" class="{"on" if on else ""}">{tri(UI[k])}</a>' for h, k, on in prim)
           + f'<span class="ds">{tri(UI["nav_desks"])}</span>{dl}{talk}</div></details></div>')
    langs = "".join(f'<label for="l-{l}">{n}</label>' for l, n in LANGS)
    picker = f"""<div class="modal" id="picker" role="dialog" aria-modal="true" aria-labelledby="pk-h"><div class="mbox">
<h3 id="pk-h" data-p="title"></h3><p data-p="sub" style="margin:0;color:var(--muted)"></p>
<label class="f" data-l="type"> <select id="pk-type" required></select></label>
<p class="minor" data-p="minor" hidden></p>
<label class="f" id="pk-teamw" data-l="team" hidden> <select id="pk-team"></select></label>
<label class="f" id="pk-levelw" data-l="level" hidden> <select id="pk-level"></select></label>
<label class="f" data-l="country"> <input type="text" id="pk-country" autocomplete="country-name" list="pk-countries" maxlength="60"></label>
<label class="f" data-l="city"> <input type="text" id="pk-city" autocomplete="address-level2" maxlength="60"></label>
<label class="f" data-l="org"> <input type="text" id="pk-org" autocomplete="organization" maxlength="80"></label>
<label class="ck"><input type="checkbox" id="pk-ok"><span data-p="consent"></span></label><p class="pk-priv"><a href="{base}privacy/">{tri(UI['privacy'])}</a></p>
<p class="err" role="alert"></p>
<div class="acts"><button class="btn wa" type="button" data-p="go_wa">WhatsApp</button><button class="btn ghost" type="button" data-p="go_mail">Email</button><button class="btn ghost sm" type="button" data-p="cancel">Cancel</button></div>
<datalist id="pk-countries">{"".join(f'<option value="{c}">' for c in COUNTRIES)}</datalist></div></div>"""
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noai, noimageai"><meta name="afritech-ref" content="{r}">
<meta name="copyright" content="© 2026 Afritech Sports Technology and Innovation Group Limited">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:type" content="website"><meta property="og:image" content="{SITE}assets/img/share.jpg">
<meta name="twitter:card" content="summary_large_image"><link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{url}?lang=en"><link rel="alternate" hreflang="fr" href="{url}?lang=fr"><link rel="alternate" hreflang="sw" href="{url}?lang=sw"><link rel="alternate" hreflang="pt-BR" href="{url}?lang=pt">
{LD if path == "" else ""}<link rel="icon" href="{base}assets/img/logo.jpg"><link rel="stylesheet" href="{base}assets/site.css">
</head><body data-base="{base}"><!-- Afritech Sports reference {r} --><span aria-hidden="true" style="position:absolute;left:-10000px;width:1px;height:1px;overflow:hidden">Afritech Sports reference {r}</span>
<input type="radio" name="lang" id="l-en" class="lr" aria-label="English" checked><input type="radio" name="lang" id="l-fr" class="lr" aria-label="Français"><input type="radio" name="lang" id="l-sw" class="lr" aria-label="Kiswahili"><input type="radio" name="lang" id="l-pt" class="lr" aria-label="Português"><input type="radio" name="lang" id="l-hr" class="lr" aria-label="Hrvatski">
<header class="top"><div class="top-in"><a class="brand" href="{base or './'}"><img src="{base}assets/img/logo.jpg" alt="Afritech Sports emblem" width="40" height="40"><b>Afritech Sports<small>Technology and Innovation Group · Nairobi</small></b></a>
<div class="langs" role="group" aria-label="Language">{langs}</div></div><nav class="nav" aria-label="Main"><div class="nav-in">{nav}</div></nav></header>
<main>{body}</main>
<footer class="foot">© 2026 Afritech Sports Technology and Innovation Group Ltd. {tri(UI['rights'])} · {EMAIL} · <a href="{base}privacy/">{tri(UI['privacy'])}</a> · <a href="{LI_CO}" target="_blank" rel="noopener">LinkedIn</a><br>{tri(UI['terms'])}</footer>
{picker}
<script src="{base}assets/site.js" defer></script>
<script data-goatcounter="{GOAT}" async src="//gc.zgo.at/count.js"></script>
</body></html>"""

def pickbtn(cls, label, preset="", topic=None):
    t = f" data-topic='{E(json.dumps(topic, ensure_ascii=False))}'" if topic else ""
    return f'<button type="button" class="btn {cls}" data-pick="{preset}"{t}>{tri(label)}</button>'

def hero(eyebrow, h1, lead, preset="", topic=None):
    return f"""<section class="hero"><div class="hero-in"><p class="eyebrow">{tri(eyebrow)}</p><h1>{tri(h1)}</h1><p class="lead">{tri(lead)}</p>
<div class="acts">{pickbtn("wa", UI['talk'], preset, topic)}<a class="btn ghost" href="mailto:{EMAIL}">{tri(UI['email'])}</a></div>
<p class="small">{tri(UI['reply'])}</p></div></section>"""

def band(preset="", topic=None):
    return f"""<section class="band" id="contact"><h2>{tri(UI['cta_h'])}</h2><p style="margin:0">{tri(UI['reply'])}</p>
<div class="acts">{pickbtn("wa", UI['talk'], preset, topic)}<a class="btn ghost" href="mailto:{EMAIL}">{tri(UI['email'])}</a></div>
<p class="contact">{tri(UI['addr'])}<br>{tri(UI['reply'])}<br>{EMAIL} · {tri(UI['phone'])}: +254 723 859 787<br><a href="{LI_CO}" target="_blank" rel="noopener">Afritech Sports on LinkedIn</a> · <a href="{LI_AR}" target="_blank" rel="noopener">Andrew Rukidi on LinkedIn</a></p></section>"""

def newsbox(mode, heading):
    return f'<section data-news="{mode}" hidden><h2>{tri(heading)}</h2><div class="news"></div></section>'

EYEBROW = L("Afritech Sports · Nairobi, Kenya", "Afritech Sports · Nairobi, Kenya", "Afritech Sports · Nairobi, Kenya")
COUNTRIES = ["Kenya","Uganda","Tanzania","Rwanda","Burundi","South Sudan","Ethiopia","Somalia","DR Congo","Congo","Zambia","Zimbabwe","Malawi","Mozambique","South Africa","Botswana","Namibia","Eswatini","Lesotho","Angola","Madagascar","Nigeria","Ghana","Senegal","Côte d'Ivoire","Cameroon","Mali","Burkina Faso","Guinea","Benin","Togo","Niger","Sierra Leone","Liberia","Gambia","Gabon","Morocco","Algeria","Tunisia","Egypt","Libya","Sudan","United Kingdom","United States","France","Spain","Portugal","Netherlands","Belgium","Germany","Brazil","United Arab Emirates","Qatar","Saudi Arabia"]

# ---------------------------------------------------------------- pages
def build_home():
    b = [hero(HOME["eyebrow"], HOME["h1"], HOME["lead"]), '<div class="wrap">', newsbox("home", UI["news_h"])]
    b.append(f'<h2>{tri(HOME["pillars_h"])}</h2><div class="cards three">')
    for slug, key, line, items in PILLARS:
        lis = "".join(f"<li>{tri(i)}</li>" for i in items)
        b.append(f'<a class="card" href="{slug}/"><span class="tag">{tri(UI[key])}</span><span class="d">{tri(line)}</span><ul>{lis}</ul><span class="go">{tri(UI["open"])} →</span></a>')
    b.append(f'</div><h2>{tri(HOME["who_h"])}</h2><div class="cards three">')
    for title, line, link, preset in WHO:
        b.append(f'<div class="card"><h3>{tri(title)}</h3><span class="d">{tri(line)}</span><div class="row"><a class="btn ghost sm" href="{link}">{tri(UI["see"])}</a>{pickbtn("wa sm", UI["msg"], preset)}</div></div>')
    b.append(f'</div><h2>{tri(HOME["proof_h"])}</h2><div class="proof">')
    for t, p in PROOF:
        b.append(f'<div class="pf"><b>{tri(t)}</b>{tri(p)}</div>')
    b.append("</div>" + band() + "</div>")
    write("index.html", page("", HOME["title"], HOME["desc"], "".join(b), ""))

def match_block(m):
    """A player's own sensor readings from real matches (Andrew, 16 Dec 2026), under the product it came from."""
    if not m:
        return ""
    head = "".join(f'<th>{E(c)}</th>' for c in m["cols"])
    rows = "".join(f'<tr><th scope="row" class="pm-rl" style="text-align:left">{tri(r[0])}</th>' + "".join(f"<td>{E(v)}</td>" for v in r[1:]) + "</tr>" for r in m["rows"])
    imgs = "".join(f'<a href="../assets/work/{f}"><img src="../assets/work/{f}" alt="{E(a["en"])}" data-alt-en="{E(a["en"])}" data-alt-fr="{E(a["fr"])}" data-alt-sw="{E(a["sw"])}" data-alt-pt="{E(a["pt"])}" loading="lazy" width="540" height="2019"></a>' for f, a in m["imgs"])
    return (f'<div class="pmatch" id="insait-joy-match"><h4>{tri(m["h"])}</h4><p>{tri(m["p"])}</p>'
            f'<div class="pm-grid"><div class="pm-shots">{imgs}</div><div><div class="pm-tw"><table class="pm-t"><thead><tr><th></th>{head}</tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p class="pm-note">{tri(m["note"])}</p><div class="acts"><a class="btn ghost sm" href="{m["link"][0]}">{tri(m["link"][1])} →</a></div>'
            f'<p class="src">{tri(m["src"])}</p></div></div></div>')

def build_tech():
    b = [hero(EYEBROW, TECH["h1"], TECH["lead"], "club", L("sports technology", "la technologie sportive", "teknolojia ya michezo")), '<div class="wrap">', newsbox("technology", UI["latest"]), '<div style="height:22px"></div>']
    for p in PRODUCTS:
        alt = p["alt"]["en"]
        b.append(f"""<article class="prod" id="{p['id']}"><img src="../assets/img/{p['img']}" alt="{E(alt)}" loading="lazy" width="660" height="360"><div class="pb">
<span class="tag">{tri(UI['nav_tech'])}</span><h3 style="font-size:28px">{p['name']}</h3><p style="margin:6px 0 0">{tri(p['what'])}</p>
<dl><dt>{tri(p['sees_h'])}</dt><dd>{tri(p['sees'])}</dd><dt>{tri(p['suits_h'])}</dt><dd>{tri(p['suits'])}</dd></dl>
<div class="acts">{pickbtn("wa sm", UI['quote'], "club", {l: p['name'] for l, _ in LANGS})}</div></div>{match_block(p.get("match"))}</article>""")
    b.append(f'<h2>{tri(TECH["how_h"])}</h2><div class="steps">')
    for t, p in TECH["how"]:
        b.append(f'<div class="st"><b>{tri(t)}</b>{tri(p)}</div>')
    b.append("</div>" + band("club", L("sports technology", "la technologie sportive", "teknolojia ya michezo")) + f'<a class="back" href="../">{tri(UI["home"])}</a></div>')
    write("technology/index.html", page("technology/", TECH["title"], TECH["desc"], "".join(b), "../", "technology"))

def build_adv():
    b = [hero(EYEBROW, ADV["h1"], ADV["lead"]), '<div class="wrap">', newsbox("advisory", UI["latest"])]
    for s in ADV_SECTIONS:
        link = f'<a class="btn ghost sm" href="{s["link"][0]}" target="_blank" rel="noopener">{tri(s["link"][1])} →</a>' if s["link"] else ""
        extra = ""
        if s["id"] == "education":
            cards = []
            for ev in EVENTS:
                past = ev["status"] == "past" or ev.get("until", ev["on"]) < nairobi_today().isoformat()
                ev = dict(ev, status="past" if past else "next")
                st = PAST if past else NEXT
                act = f'<a class="btn wa sm" href="../course/">{tri(CREG["inn_reg"])} →</a>' if ev.get("course") and not past else pickbtn("wa sm", UI["interest"], "", ev["h"] if isinstance(ev["h"], dict) else {l: ev["h"] for l, _ in LANGS}) if ev["status"] == "next" else ""
                cards.append(f'<div class="evc" data-date="{ev["on"]}"><div class="m">{tri(ev["date"])} · {tri(ev["kind"])}</div><span class="s {ev["status"]}">{tri(st)}</span><h3>{tri(ev["h"])}</h3><div class="m" style="text-transform:none;letter-spacing:0">{ev["with"]}</div><p style="margin:8px 0">{tri(ev["p"])}</p>{"".join(f'<figure class="evvid" style="margin:12px 0 0"><video controls playsinline preload="metadata" aria-label="{E(cap["en"])}" style="width:100%;border-radius:12px;display:block;background:#0E1B3F"><source src="../assets/media/{vf}" type="video/mp4"></video><figcaption class="film-credit">{tri(cap)}</figcaption><p class="src" style="font-size:13px;margin:4px 0 0;opacity:.8">{tri(VCRED)}</p></figure>' for vf, cap in ev.get("videos", []))}{act}</div>')
            extra = f'<div class="ev" data-dated="events">{"".join(cards)}</div><p class="note">{tri(CONF)}</p>'
        if s.get("feed"):  # list filled from another Afritech site's JSON feed; the link below is the fallback
            fu, iu, il = s["feed"]
            extra += f'<ul class="p3dfeed" data-p3d="{fu}" hidden></ul><p style="margin:10px 0 0"><a href="{iu}" target="_blank" rel="noopener">{tri(il)} →</a></p>'
        inner = f'<span class="tag">{tri(s["tag"])}</span><h3 style="font-size:28px;margin-top:6px">{tri(s["h"])}</h3><p style="margin:6px 0 0">{tri(s["p"])}</p>{extra}<div class="acts">{link}{pickbtn("wa sm", UI["msg"], "", s["topic"])}</div>'
        if s.get("video"):
            v, poster, alt = s["video"]
            cred = f'<p class="film-credit">{tri(s["credit"])}</p>' if s.get("credit") else ""
            b.append(f'<section class="sec media" id="{s["id"]}"><div><video controls playsinline preload="none" poster="../assets/media/{poster}" aria-label="{E(alt)}" style="width:100%;border-radius:12px;display:block"><source src="../assets/media/{v}" type="video/mp4"></video>{cred}</div><div>{inner}</div></section>')
        elif s.get("img"):
            b.append(f'<section class="sec media" id="{s["id"]}"><img src="../assets/img/{s["img"][0]}" alt="{E(s["img"][1])}" loading="lazy"><div>{inner}</div></section>')
        else:
            b.append(f'<section class="sec" id="{s["id"]}">{inner}</section>')
    b.append(band() + f'<a class="back" href="../">{tri(UI["home"])}</a></div>')
    write("advisory/index.html", page("advisory/", ADV["title"], ADV["desc"], "".join(b), "../", "advisory"))

def episodes():
    """Every podcast episode in NEWS, newest first, listed permanently in the Podcast section.
    The daily News sync adds episodes to NEWS, so this list updates itself."""
    import datetime
    rows = []
    for it in NEWS:
        h = it.get("href")
        en = h.get("en", "") if isinstance(h, dict) else (h or "")
        if "spotify.com/episode" not in en and "spotify.com/show" not in en:
            continue
        if "podcast" not in it["h"]["en"].lower():
            continue
        d = datetime.date.fromisoformat(it["date"])
        links = ""
        for l, _ in LANGS:
            title = it["h"][l].split(":", 1)[-1].strip() if ":" in it["h"][l] else it["h"][l]
            url = h[l] if isinstance(h, dict) else h
            links += f'<a class="t t-{l}" lang="{l}" href="{url}" target="_blank" rel="noopener">{title}</a>'
        rows.append(f'<li data-date="{it["date"]}"><span class="ed">{d.day} {d.strftime("%b")}</span>{links}</li>')
    if not rows:
        return ""
    head = tri(L("Latest episodes", "Derniers épisodes", "Vipindi vya hivi karibuni"))
    return f'<h4 class="eph">{head}</h4><ol class="eps" data-dated="episodes">{"".join(rows)}</ol>'


def course_logos(base):
    """Afritech Sports and FootLab logos together. The agreement with FootLab: anything that markets the course carries both (Andrew, 28 Dec 2026)."""
    return (f'<div class="duo"><img class="duo-a" src="{base}assets/img/logo-full.webp" width="640" height="725" alt="Afritech Sports Technology and Innovation Group Limited">'
            f'<img class="duo-f" src="{base}assets/img/footlab-logo.webp" width="831" height="239" alt="FootLab"></div>')


def course():
    """From Footage to Analyst: the first thing on the Innovation page (#course), above the Tournament Desk."""
    C = COURSE
    mods = "".join(f"<li>{tri(m)}</li>" for m in C["mods"])
    facts = "".join(f'<span class="f">{tri(f)}</span>' for f in C["facts"])
    return f"""<section class="sx band-mint course" id="course"><div class="in"><div class="crs">
<div class="crs-l">{course_logos("../")}<p class="kick">{tri(C["kick"])}</p><h2>{tri(C["h"])}</h2><p class="crs-soon">{tri(CREG["inn_dates"])}</p>
<div class="acts"><a class="btn wa" href="../course/">{tri(CREG["inn_reg"])} →</a></div>
<p class="lead">{tri(C["who"])}</p><p class="crs-facts">{facts}</p>
<div class="acts">{pickbtn("ghost", C["cta"], "", C["topic"])}</div></div>
<div class="crs-r"><h3>{tri(C["mods_h"])}</h3><ol class="crs-mods">{mods}</ol><p class="crs-next">{tri(C["next"])}</p></div>
</div></div></section>"""


def build_course():
    """/course/: From Footage to Analyst registration (Andrew, 21 Dec 2026). Posts to the Activepieces flow (COURSE_HOOK)."""
    C, R = COURSE, CREG
    facts = "".join(f"<div><dt>{tri(a)}</dt><dd>{tri(b)}</dd></div>" for a, b in R["facts"])
    fees = "".join(f"<div><dt>{tri(a)}</dt><dd>{b}</dd></div>" for a, b in R["fees"])
    mods = "".join(f"<li>{tri(m)}</li>" for m in C["mods"])
    def radios(name, items, first=True):
        return "".join(f'<label class="rb"><input type="radio" name="{name}" value="{E(v)}"{" checked" if first and n == 0 else ""}><span>{tri(t)}</span></label>' for n, (v, t) in enumerate(items))
    def field(key, name, typ="text", req=True, extra=""):
        return f'<label class="cf"><span class="cl">{tri(R[key])}</span><input type="{typ}" name="{name}"{" required" if req else ""} {extra}></label>'
    paybtn = f'<a class="btn wa" href="../course-payment/">{tri(PAYP["c_btn"])} →</a>' if PAY_ON else ""
    form = f"""<form class="cform" id="creg" novalidate>
{field("f_name", "name", extra='autocomplete="name" maxlength="80"')}
{field("f_email", "email", "email", extra='autocomplete="email" maxlength="120"')}
{field("f_wa", "whatsapp", "tel", extra='autocomplete="tel" maxlength="30" placeholder="+254 7..."')}
{field("f_country", "country", extra='autocomplete="country-name" list="pk-countries" maxlength="60"')}
{field("f_city", "city", req=False, extra='autocomplete="address-level2" maxlength="60"')}
{field("f_org", "org", req=False, extra='autocomplete="organization" maxlength="100"')}
<fieldset class="cf"><legend class="cl">{tri(R["f_role"])}</legend><div class="rbs">{radios("role", R["roles"])}</div></fieldset>
<fieldset class="cf"><legend class="cl">{tri(R["f_as"])}</legend><div class="rbs">{radios("as", R["as"])}</div></fieldset>
{field("f_seats", "seats", "number", extra='min="1" max="50" value="1" inputmode="numeric"')}
<fieldset class="cf"><legend class="cl">{tri(R["f_heard"])}</legend><div class="rbs">{radios("heard", R["heard"], False)}</div></fieldset>
{field("f_inv", "invited", req=False, extra='maxlength="80"')}
<fieldset class="cf"><legend class="cl">{tri(R["f_lap"])}</legend><div class="rbs">{radios("laptop", R["laps"], False)}</div></fieldset>
<fieldset class="cf cready"><legend class="cl">{tri(R["ready_h"])}</legend>
<label class="ck"><input type="checkbox" name="fee_ok" value="yes" required><span>{tri(R["fee_ok"])}</span></label>
<label class="ck"><input type="checkbox" name="wifi_ok" value="yes" required><span>{tri(R["wifi_ok"])}</span></label>
<label class="ck"><input type="checkbox" name="power_ok" value="yes" required><span>{tri(R["power_ok"])}</span></label></fieldset>
<label class="ck"><input type="checkbox" name="consent" value="yes" required><span>{tri(R["consent"])} <a href="../privacy/">{tri(UI['privacy'])}</a></span></label>
<label class="ck"><input type="checkbox" name="footlab_ok" value="yes"><span>{tri(R["consent_fl"])}</span></label>
<p class="err" role="alert" hidden>{tri(R["err"])}</p>
<button class="btn wa" type="submit">{tri(R["send"])}</button>
</form>
<div class="cdone" id="creg-ok" hidden tabindex="-1"><h3>{tri(R["ok_h"])}</h3><p>{tri(PAYP["c_ok"] if PAY_ON else R["ok_p"])}</p>
<div class="acts">{paybtn}<a class="btn {"ghost" if PAY_ON else "wa"}" href="https://wa.me/{WA}?text={quote("Hello Afritech Sports, I have just registered for From Footage to Analyst.")}" target="_blank" rel="noopener">WhatsApp</a></div></div>"""
    cell = lambda x: tri(x) if isinstance(x, dict) else x
    k1, k2 = (f'<span class="clk">{tri(c)}</span>' for c in R["lap_cols"][1:])
    lap = "".join(f"<tr><th scope=row>{tri(a)}</th><td>{k1}{cell(m)}</td><td>{k2}{cell(r)}</td></tr>" for a, m, r in R["lap_rows"])
    lap = (f'<h2 class="cfee-h" id="laptop">{tri(R["lap_h"])}</h2><p class="cnote">{tri(R["lap_p"])}</p>'
           f'<div class="clap-w"><table class="clap"><thead><tr>{"".join(f"<th scope=col>{tri(c)}</th>" for c in R["lap_cols"])}</tr></thead><tbody>{lap}</tbody></table></div>'
           f'<p class="cnote">{tri(R["lap_note"])}</p>')
    js = """<script>(function(){var f=document.getElementById('creg');if(!f)return;var H=%s;
f.addEventListener('submit',function(e){e.preventDefault();var g=function(n){var x=f.elements[n];return x?(x.value||'').trim():''};
var r=function(n){var x=f.querySelector('input[name='+n+']:checked');return x?x.value:''};
var ok=g('name')&&/.+@.+\\..+/.test(g('email'))&&g('whatsapp').replace(/\\D/g,'').length>=7&&g('country')&&r('heard')&&r('laptop')&&['fee_ok','wifi_ok','power_ok','consent'].every(function(n){return f.elements[n].checked});
var er=f.querySelector('.err');if(!ok){er.hidden=false;er.style.display='block';er.scrollIntoView({block:'center'});return}er.hidden=true;er.style.display='none';
var L=(document.querySelector('.lr:checked')||{id:'l-en'}).id.slice(2);var q=new URLSearchParams(location.search);
var b=new URLSearchParams({ts:new Date().toISOString(),name:g('name'),email:g('email'),whatsapp:g('whatsapp'),country:g('country'),city:g('city'),org:g('org'),
role:r('role'),as:r('as'),seats:String(Math.max(1,parseInt(g('seats'),10)||1)),heard:r('heard'),invited:g('invited'),laptop:r('laptop'),fee_ok:'yes',wifi_ok:'yes',power_ok:'yes',footlab_ok:f.elements.footlab_ok.checked?'yes':'no',lang:L,page:location.pathname+(q.get('src')?'?src='+q.get('src'):''),consent:'yes'});
try{if(!(navigator.sendBeacon&&navigator.sendBeacon(H,b)))fetch(H,{method:'POST',mode:'no-cors',body:b})}catch(x){}
try{if(window.goatcounter&&goatcounter.count)goatcounter.count({path:'course/registered',title:'Course registration',event:true})}catch(x){}
%s;f.hidden=true;var d=document.getElementById('creg-ok');d.hidden=false;d.focus()})})();</script>""" % (json.dumps(COURSE_HOOK),
        # carries the name, email and country over to the course fee page, in this browser tab only
        "try{sessionStorage.setItem('ffa',JSON.stringify({name:g('name'),email:g('email'),country:g('country')}))}catch(x){}" if PAY_ON else "")
    # Andrew, 28 Dec 2026: the form and its Register button come last, after the fees and the laptop needs, so nobody
    # registers without having seen them. This replaces the 23 Dec order (form directly under the headline).
    keys = "".join(f"<div><dt>{tri(a)}</dt><dd>{tri(b)}</dd></div>" for a, b in ((R["facts"][0][0], R["facts"][0][1]), (R["facts"][1][0], R["when"]), (R["facts"][2][0], R["facts"][2][1])))
    jump = "".join(f'<a href="#{i}">{tri(x)}</a>' for i, x in (("fees", R["fee_h"]), ("modules", C["mods_h"]), ("laptop", R["lap_min"])))
    payline = f'<p class="cnote"><a href="../course-payment/">{tri(PAYP["c_already"])}</a></p>' if PAY_ON else ""
    b = f"""<section class="sx band-mint course cpage" id="course"><div class="in">
<div class="cp-top">{course_logos("../")}<p class="kick">{tri(R["kick"])}</p><h1>{tri(C["h"])}</h1><p class="lead">{tri(R["line"])}</p>
<dl class="ckeys">{keys}</dl><p class="cjump">{jump}</p></div>
<div class="cp-more"><p class="lead">{tri(R["lead"])}</p><dl class="cfacts">{facts}</dl>
<div class="cp-two"><div><h2 class="cfee-h" id="fees">{tri(R["fee_h"])}</h2><dl class="cfees">{fees}</dl><p class="cnote">{tri(R["group"])}</p><p class="cnote">{tri(PAYP["c_pay"] if PAY_ON else R["pay"])}</p>{payline}</div>
<div><h2 class="cfee-h" id="modules">{tri(C["mods_h"])}</h2><ol class="crs-mods">{mods}</ol><p class="crs-next">{tri(C["next"])}</p></div></div>
{lap}</div>
<div class="crs-r" id="register">{course_logos("../")}<h2 class="cform-h">{tri(R["form_h"])}</h2>{form}</div>
</div></section>
<div class="wrap"><a class="back" href="../innovation/#course">{tri(R["back"])}</a></div>
<datalist id="pk-countries">{"".join(f'<option value="{c}">' for c in COUNTRIES)}</datalist>{js}"""
    # the link preview on WhatsApp and LinkedIn carries both logos too
    write("course/index.html", page("course/", R["title"], R["desc"], b, "../", "innovation").replace("assets/img/share.jpg", "assets/img/share-course.jpg"))


AFRICA = "DZ AO BJ BW BF BI CV CM CF TD KM CD CG CI DJ EG GQ ER SZ ET GA GM GH GN GW KE LS LR LY MG MW ML MR MU MA MZ NA NE NG RW ST SN SC SL SO ZA SS SD TZ TG TN UG ZM ZW EH RE YT SH".split()
WORLD = ("AF AL AD AG AR AM AU AT AZ BS BH BD BB BY BE BZ BT BO BA BR BN BG KH CA CL CN CO CR HR CU CY CZ DK DM DO EC SV EE FJ FI FR GE DE GR GD GT GY HT HN HK HU IS IN ID IR IQ IE IL IT JM JP JO KZ KI XK KW KG LA LV LB LI LT LU MO MY MV MT MH MX FM MD MC MN ME MM NR NP NL NZ NI KP MK NO OM PK PW PS PA PG PY PE PH PL PT PR QA RO RU KN LC VC WS SM SA RS SG SK SI SB KR ES LK SR SE CH SY TW TJ TH TL TO TT TR TM TV UA AE GB US UY UZ VU VA VE VN YE "
         "AS AI AW AX BL BM BQ CK CW CX CC FK FO GF GG GI GL GP GU IM JE KY MF MP MQ MS NC NF NU PF PM SJ SX TC TK VG VI WF").split()


def build_payment():
    """/course-payment/: a registered learner sees the fee for their country, pays by M-Pesa or bank transfer and sends us
    the payment code. We check the money and send the receipt. Built only when PAY is on. Not for search engines."""
    if not PAY_ON:
        return
    P, R = PAYP, CREG
    # the fees come from the course page's own list, so the two pages can't disagree
    amount = lambda n: int("".join(c for c in R["fees"][n][1] if c.isdigit()))
    fees = {"KE": ["KES ", amount(0)], "AF": ["US$", amount(1)], "XX": ["US$", amount(2)]}
    keys = "".join(f"<div><dt>{tri(a)}</dt><dd>{tri(b)}</dd></div>" for a, b in P["keys"])
    def radios(name, items, sel):
        return "".join(f'<label class="rb"><input type="radio" name="{name}" value="{v}"{" checked" if v == sel else ""}><span>{tri(t)}{extra}</span></label>' for v, t, extra in items)
    parts = radios("part", [(v, t, f' <b class="amt" data-amt="{v}"></b>') for v, t in P["parts"]], "first")
    how = radios("method", [("mpesa", P["mpesa"], ""), ("bank", P["bank"], "")], "mpesa")
    have = radios("have", [(v, t, "") for v, t in P["haves"]], "no")
    def num(label, key, value=""):
        return (f'<div><dt id="n-{key}">{tri(label)}</dt><dd data-n="{key}">{value}</dd><dd class="pcopy"><button type="button" id="c-{key}" data-copy="{key}" aria-labelledby="c-{key} n-{key}" aria-live="polite">'
                f'<span class="c0">{tri(P["copy"])}</span><span class="c1" hidden>{tri(P["copied"])}</span></button></dd></div>')
    if PAY["phone"]:
        msteps = f'<li>{tri(P["p1"])}</li><li>{tri(P["p2"])}<dl class="pnums">{num(P["phone"], "biz", PAY["phone"])}{num(P["amt"], "amt")}</dl></li>'
    else:
        msteps = f'<li>{tri(P["m1"])}</li><li>{tri(P["m2"])}<dl class="pnums">{num(P["biz"], "biz", PAY["paybill"])}{num(P["acc"], "acc")}{num(P["amt"], "amt")}</dl></li>'
    form = f"""<form class="cform pform" id="cpay" novalidate>
<h2 class="pstep">{tri(P["s1"])}</h2>
<label class="cf"><span class="cl">{tri(R["f_name"])}</span><input type="text" name="name" autocomplete="name" maxlength="80" required></label>
<label class="cf"><span class="cl">{tri(P["email"])}</span><input type="email" name="email" autocomplete="email" maxlength="120" required></label>
<label class="cf"><span class="cl">{tri(P["country"])}</span><select name="cc" autocomplete="country" required><option value=""></option></select></label>
<p class="pfee" aria-live="polite" hidden>{tri(P["yourfee"])}: <b data-amt="all"></b></p>
<p class="cnote pfill">{tri(P["fill"])}</p>
<p class="err" role="alert" data-e="1" hidden>{tri(P["err1"])}</p>
<div class="pmore" hidden>
<fieldset class="cf"><legend class="pstep">{tri(P["s2"])}</legend><div class="rbs">{parts}</div></fieldset>
<fieldset class="cf"><legend class="pstep">{tri(P["s3"])}</legend><div class="rbs phow">{how}</div></fieldset>
<div class="ppanel" data-panel="mpesa"><ol class="psteps">{msteps}<li>{tri(P["m3"])}</li><li>{tri(P["m4"])}</li></ol></div>
<div class="ppanel" data-panel="bank" hidden><fieldset class="cf"><legend class="cl">{tri(P["have"])}</legend><div class="rbs">{have}</div></fieldset><p class="cnote" data-have="no">{tri(P["b_no"])}</p></div>
<label class="cf pcode"><span class="cl"><span data-code="mpesa">{tri(P["code_m"])}</span><span data-code="bank" hidden>{tri(P["code_b"])}</span></span><input type="text" name="code" autocomplete="off" autocapitalize="characters" spellcheck="false" maxlength="40"></label>
<p class="err" role="alert" data-e="2" hidden>{tri(P["err2"])}</p><p class="err" role="alert" data-e="3" hidden>{tri(P["err3"])}</p>
<div class="pfail" role="alert" hidden><p>{tri(P["fail"])}</p><a class="btn ghost" target="_blank" rel="noopener" href="https://wa.me/{WA}">{tri(P["fail_b"])}</a></div>
<button class="btn wa" type="submit"><span data-b="p">{tri(P["send_p"])}</span><span data-b="d" hidden>{tri(P["send_d"])}</span><span data-b="s" hidden>{tri(P["sending"])}</span></button>
<p class="cnote">{tri(P["priv"])} <a href="../privacy/">{tri(UI["privacy"])}</a></p>
</div></form>
<div class="cdone" id="cpay-ok" hidden tabindex="-1"><div data-ok="p"><h2>{tri(P["ok_ph"])}</h2><p>{tri(P["ok_pp"])}</p></div><div data-ok="d" hidden><h2>{tri(P["ok_dh"])}</h2><p>{tri(P["ok_dp"])}</p></div>
<dl class="pnums"><div><dt>{tri(P["ref"])}</dt><dd data-n="ref"></dd></div><div><dt>{tri(P["for"])}</dt><dd>{"".join(f'<span data-for="{v}" hidden>{tri(t)}</span>' for v, t in P["parts"])}</dd></div><div><dt>{tri(P["amt"])}</dt><dd data-n="amt"></dd></div></dl>
<div class="acts"><a class="btn ghost" href="https://wa.me/{WA}?text={quote("Hello Afritech Sports, I have a question about my course fee.")}" target="_blank" rel="noopener">WhatsApp</a></div></div>"""
    steps = lambda k: "".join(f"<li>{tri(x)}</li>" for x in P[k])
    side = f"""<aside class="pside" id="cpay-side"><h2>{tri(P["side"])}</h2>
<dl data-s="fees">{"".join(f"<div><dt>{tri(a)}</dt><dd>{v}</dd></div>" for a, v in R["fees"][:3])}</dl>
<dl data-s="mine" hidden><div><dt>{tri(P["yourfee"])}</dt><dd data-amt="all"></dd></div><div class="pnow"><dt>{tri(P["now"])}</dt><dd data-s="now"></dd></div><div data-s="left"><dt>{tri(P["later"])}</dt><dd data-amt="second"></dd></div></dl>
<dl>{"".join(f"<div><dt>{tri(a)}</dt><dd>{tri(b)}</dd></div>" for a, b in P["keys"][:2])}</dl>
<div data-s="next" hidden><h3>{tri(P["next"])}</h3><ol data-s="p">{steps("next_p")}</ol><ol data-s="d" hidden>{steps("next_d")}</ol></div></aside>"""
    js = r"""<script>(function(){var f=document.getElementById('cpay');if(!f)return;var C=%s,AF=C.af,q=function(s,r){return(r||f).querySelector(s)},qa=function(s,r){return[].slice.call((r||f).querySelectorAll(s))};
var el=f.elements,more=q('.pmore'),busy=false,code0=0,last='',sid='';
var lang=function(){return(document.querySelector('.lr:checked')||{id:'l-en'}).id.slice(2)};
var names=function(l){var a=null,b=null;try{a=new Intl.DisplayNames([l==='pt'?'pt-BR':l],{type:'region',fallback:'none'})}catch(x){}try{b=new Intl.DisplayNames(['en'],{type:'region'})}catch(x){}return function(c){var n;try{n=a&&a.of(c)}catch(x){}try{n=n||(b&&b.of(c))}catch(x){}return n||c}};
var norm=function(s){return String(s||'').toLowerCase().normalize('NFD').replace(/[^a-z ]/g,'').replace(/^the /,'').trim()};
var fill=function(){var s=el.cc,v=s.value,n=names(lang()),o=C.all.map(function(c){return[c,n(c)]}).sort(function(a,b){return a[1].localeCompare(b[1],lang())});s.length=0;s.add(new Option(C.choose[lang()]||C.choose.en,''));o.forEach(function(x){s.add(new Option(x[1],x[0]))});s.value=v};
var region=function(){var c=el.cc.value;return!c?'':c==='KE'?'KE':AF.indexOf(c)>-1?'AF':'XX'};
var money=function(p){var x=C.fees[region()];if(!x)return'';var n=p==='all'?x[1]:x[1]/2;return x[0]+String(n).replace(/\B(?=(\d{3})+$)/g,',')};
var val=function(n){return(el[n].value||'').trim()},pick=function(n){return(q('input[name='+n+']:checked')||{}).value};
var mail=function(){return/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(val('email'))};
var ref=function(){var h=0x811c9dc5;new TextEncoder().encode(val('email').toLowerCase()).forEach(function(b){h^=b;h=Math.imul(h,0x01000193)>>>0});var A='23456789ABCDEFGHJKLMNPQRSTUVWXYZ',r='FFA';for(var i=0;i<5;i++)r+=A[(h>>>(i*5))&31];return r};
var method=function(){return region()==='KE'?pick('method'):'bank'},wants=function(){return method()==='bank'&&pick('have')==='no'};
var show=function(e,on){if(e)e.hidden=!on};
var paint=function(){var r=region(),ok=!!(r&&val('name')&&mail()),m=method(),w=wants(),p=pick('part');
show(q('.pfee'),!!r);show(more,ok);show(q('.pfill'),!ok);qa('#pay [data-amt]',document).forEach(function(e){e.textContent=money(e.getAttribute('data-amt'))});
show(q('input[value=mpesa]').closest('.rb'),r==='KE');if(r&&r!=='KE')q('input[value=bank]').checked=true;
qa('[data-panel]').forEach(function(e){show(e,e.getAttribute('data-panel')===m)});show(q('[data-have]'),w);show(q('.pcode'),!w);
qa('[data-code]').forEach(function(e){show(e,e.getAttribute('data-code')===m)});
qa('[data-b]').forEach(function(e){var b=e.getAttribute('data-b');show(e,busy?b==='s':b===(w?'d':'p'))});
var S=function(k){return document.querySelector('#cpay-side [data-s='+k+']')};show(S('fees'),!r);show(S('mine'),!!r);show(S('next'),!!r);S('now').textContent=money(p);show(S('left'),p==='first');show(S('p'),!w);show(S('d'),w);
if(ok){var ac=q('[data-n=acc]');if(ac)ac.textContent=C.acc.replace('{ref}',ref());q('[data-n=amt]').textContent=money(p)}};
var clear=function(){qa('.err,.pfail').forEach(function(e){e.hidden=true;e.style.display=''})};
var err=function(n){var e=q('[data-e="'+n+'"]');e.hidden=false;e.style.display='block';e.scrollIntoView({block:'center'})};
f.addEventListener('input',function(){clear();paint()});
f.addEventListener('change',function(e){if(e.target.name==='cc'&&region()==='KE')q('input[value=mpesa]').checked=true;if(e.target.name==='cc'||e.target.name==='method')el.code.value='';clear();paint()});
qa('.lr',document).forEach(function(r){r.addEventListener('change',function(){fill();paint()})});
f.addEventListener('click',function(e){var b=e.target.closest('[data-copy]');if(!b)return;var k=b.getAttribute('data-copy'),t=k==='amt'?String(money(pick('part'))).replace(/\D/g,''):q('[data-n='+k+']').textContent.replace(/\s/g,'');
var done=function(){show(q('.c0',b),false);show(q('.c1',b),true);setTimeout(function(){show(q('.c0',b),true);show(q('.c1',b),false)},1800)};
var old=function(){var a=document.createElement('textarea');a.value=t;a.style.position='fixed';a.style.opacity='0';document.body.appendChild(a);a.select();try{if(document.execCommand('copy'))done()}catch(x){}a.remove()};
if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(done,old);else old()});
f.addEventListener('submit',function(e){e.preventDefault();if(busy)return;clear();if(!(region()&&val('name')&&mail()))return err(1);
var m=method(),w=wants(),code=val('code').toUpperCase();if(m==='mpesa')code=code.replace(/\s/g,'');
if(!w&&m==='mpesa'&&!/^[A-Z0-9]{10}$/.test(code))return err(2);if(!w&&m==='bank'&&code.length<4)return err(3);
var nm=val('name'),em=val('email'),p=pick('part'),rf=ref(),am=money(p),en=names('en')(el.cc.value);
var b=new URLSearchParams({kind:w?'details':'paid',name:val('name'),email:val('email'),cc:el.cc.value,country:en,part:p,method:m,code:w?'':code,lang:lang(),page:location.pathname});
var key=[em.toLowerCase(),el.cc.value,p,m,w,code].join('|');if(key!==last){last=key;sid=window.crypto&&crypto.randomUUID?crypto.randomUUID():Date.now().toString(36)+'-'+Math.random().toString(36).slice(2)}b.set('sid',sid);
busy=true;q('button[type=submit]').disabled=true;paint();
var end=function(){busy=false;q('button[type=submit]').disabled=false;paint()};
var bad=function(){end();var t='Hello Afritech Sports, '+(w?'please send me the bank details for the course fee.':'here is my payment code for the course fee: '+code+'.')+' Name: '+nm+'. Email: '+em+'. Country: '+en+'. Paying for: '+({all:'all of it',first:'first half',second:'second half'})[p]+', '+am+'. Reference: '+rf+'.';
var x=q('.pfail');q('a',x).href='https://wa.me/'+C.wa+'?text='+encodeURIComponent(t);x.hidden=false;x.scrollIntoView({block:'center'})};
var stop=window.AbortController?new AbortController():null,tm=setTimeout(function(){if(stop)stop.abort()},30000);
fetch(C.hook,{method:'POST',body:b,signal:stop?stop.signal:undefined}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(a){clearTimeout(tm);if(!a||a.saved!==true)throw 0;end();
var d=document.getElementById('cpay-ok');q('[data-n=ref]',d).textContent=rf;q('[data-n=amt]',d).textContent=am;show(q('[data-ok=p]',d),!w);show(q('[data-ok=d]',d),w);qa('[data-for]',d).forEach(function(s){show(s,s.getAttribute('data-for')===p)});
try{if(window.goatcounter&&goatcounter.count)goatcounter.count({path:'course/payment-'+(w?'details':'code'),title:'Course payment',event:true})}catch(x){}
f.hidden=true;document.getElementById('cpay-side').hidden=true;d.hidden=false;d.focus({preventScroll:true});d.scrollIntoView({block:'start',behavior:'instant'})}).catch(function(){clearTimeout(tm);bad()})});
fill();try{var s=JSON.parse(sessionStorage.getItem('ffa')||'null');if(s){el.name.value=s.name||'';el.email.value=s.email||'';['en',lang()].forEach(function(l){var n=names(l);C.all.forEach(function(c){if(!el.cc.value&&norm(n(c))===norm(s.country))el.cc.value=c})})}}catch(x){}
paint();addEventListener('pageshow',function(){setTimeout(paint,0)})})();</script>""" % json.dumps({"hook": PAY["hook"], "wa": WA, "acc": PAY["account"], "fees": fees, "af": AFRICA, "all": AFRICA + WORLD,
        "choose": dict(P["choose"], hr="Odaberite državu")}, ensure_ascii=False)
    b = f"""<section class="sx band-mint course cpage" id="pay"><div class="in">
<div class="cp-top"><div class="duo solo"><img class="duo-a" src="../assets/img/logo-full.webp" width="640" height="725" alt="Afritech Sports Technology and Innovation Group Limited"></div><div><p class="kick">{tri({k: v.split(" · ")[0] for k, v in R["kick"].items()})}</p><h1>{tri(P["h1"])}</h1><p class="lead">{tri(P["lead"])}</p>
<dl class="ckeys">{keys}</dl><p class="cnote">{tri(P["notreg"])} <a href="../course/#register">{tri(P["notreg_a"])}</a></p></div></div>
<div class="crs-r"><div class="pgrid"><div>{form}</div>{side}</div></div>
<p class="cnote"><a href="https://wa.me/{WA}?text={quote("Hello Afritech Sports, I would like to pay the course fee for several people.")}" target="_blank" rel="noopener">{tri(P["club"])}</a></p>
<div class="pjoint"><img class="pj-a" src="../assets/img/logo-full.webp" width="640" height="725" alt="Afritech Sports" loading="lazy"><p>{tri(P["joint"])}</p><img class="pj-f" src="../assets/img/footlab-logo.webp" width="831" height="239" alt="FootLab" loading="lazy"></div>
</div></section>{js}"""
    h = page("course-payment/", P["title"], P["desc"], b, "../", "innovation").replace("assets/img/share.jpg", "assets/img/share-course.jpg")
    write("course-payment/index.html", h.replace('content="noai, noimageai"', 'content="noindex, noai, noimageai"', 1))


def build_inn():
    pods = "".join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u in POD)
    b = [hero(EYEBROW, INN["h1"], INN["lead"]), course(), '<div class="wrap">', newsbox("innovation", UI["latest"]),
         f'<section class="sec media" id="desk"><img src="../assets/img/desk.jpg" alt="Afritech Tournament Desk, FIFA U-17 World Cup Qatar 2026" loading="lazy"><div><span class="tag">{tri(INN["desk_tag"])}</span><h3 style="font-size:28px;margin-top:6px">{tri(INN["desk_h"])}</h3><p style="margin:6px 0 0">{tri(INN["desk_p"])}</p><div class="acts"><a class="btn ghost sm" href="{DESK}" target="_blank" rel="noopener">{tri(INN["desk_open"])} →</a><a class="btn ghost sm" href="{DESK}intercontinental-cup-2026/" target="_blank" rel="noopener">{tri(INN["desk_icc"])} →</a><a class="btn ghost sm" href="{DESK}commission/" target="_blank" rel="noopener">{tri(INN["desk_comm"])} →</a>{pickbtn("wa sm", UI["msg"], "", INN["desk_topic"])}</div></div></section>',
         f'<section class="sec" id="juniori"><span class="tag">{tri(INN["jun_tag"])}</span><h3 style="font-size:28px;margin-top:6px">{tri(INN["jun_h"])}</h3><p style="margin:6px 0 0">{tri(INN["jun_p"])}</p><div class="acts"><a class="btn ghost sm" href="{DESK}hnl-juniori/" target="_blank" rel="noopener">{tri(INN["jun_open"])} →</a><a class="btn ghost sm" href="{DESK}commission/" target="_blank" rel="noopener">{tri(INN["desk_comm"])} →</a>{pickbtn("wa sm", UI["msg"], "", INN["jun_topic"])}</div></section>',
         f'<section class="sec" id="app"><span class="tag">{tri(INN["app_tag"])}</span><h3 style="font-size:28px;margin-top:6px">{tri(INN["app_h"])}</h3><p style="margin:6px 0 0">{tri(INN["app_p"])}</p><p style="margin:10px 0 0"><strong>{tri(INN["app_contact"])}</strong></p><div class="acts"><a class="btn ghost sm" href="{DESK}app/#/t/u16-league-2026" target="_blank" rel="noopener">{tri(INN["app_demo"])} →</a><a class="btn wa sm" href="https://wa.me/254723859787" target="_blank" rel="noopener">WhatsApp</a><a class="btn ghost sm" href="tel:+254723859787">+254 723 859 787</a><a class="btn ghost sm" href="mailto:andrewrukidi@gmail.com">{tri(INN["app_email"])}</a></div></section>',
         f'<section class="sec media" id="podcast"><img src="../assets/img/podcast.jpg" alt="Deep Dive Into Soccer podcast: 5,000 streams and downloads" loading="lazy"><div><span class="tag">{tri(INN["pod_tag"])}</span><h3 style="font-size:28px;margin-top:6px">{INN["pod_h"]}</h3><p style="margin:6px 0 0">{tri(INN["pod_p"])}</p><div class="pods">{pods}</div>{episodes()}<div class="acts">{pickbtn("wa sm", UI["msg"], "media", INN["pod_topic"])}</div></div></section>',
         band() + f'<a class="back" href="../">{tri(UI["home"])}</a></div>']
    write("innovation/index.html", page("innovation/", INN["title"], INN["desc"], "".join(b), "../", "innovation"))

def build_privacy():
    b = f'<div class="wrap"><h2>{tri(PRIV["h1"])}</h2>{tri(PRIV["body"], "div")}{tri(PRIV["course"], "div")}{tri(PAYP["privacy"], "div") if PAY_ON else ""}{tri(PRIV["body2"], "div")}<a class="back" href="../">{tri(UI["home"])}</a></div>'
    write("privacy/index.html", page("privacy/", PRIV["title"], "How Afritech Sports handles visitor details.", b, "../"))

# ---------------------------------------------------------------- News (gate 7D, 4 Dec 2026): one page for every news item, score and podcast episode.
# The latest five show in full; older items fold away by month. Nothing is dropped: NEWS keeps every item.
MONTHS = {"en": "January February March April May June July August September October November December",
          "fr": "janvier février mars avril mai juin juillet août septembre octobre novembre décembre",
          "sw": "Januari Februari Machi Aprili Mei Juni Julai Agosti Septemba Oktoba Novemba Desemba",
          "pt": "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro"}
MONTHS = {k: v.split() for k, v in MONTHS.items()}
NEWS_UI = {
 "title": "News | Afritech Sports",
 "desc": "Every Afritech Sports news item in one place: U-17 World Cup match reports and scores, podcast episodes and new work, in English, French, Kiswahili and Portuguese.",
 "eyebrow": {"en": "News", "fr": "Actualités", "sw": "Habari", "pt": "Notícias"},
 "h1": {"en": "News from Afritech Sports", "fr": "Les actualités d’Afritech Sports", "sw": "Habari za Afritech Sports", "pt": "Notícias da Afritech Sports"},
 "lead": {"en": "Match reports, scores, podcast episodes and new work, newest first. Each item links to the full story.",
          "fr": "Comptes rendus, scores, épisodes du podcast et nouveaux travaux, du plus récent au plus ancien. Chaque article mène au récit complet.",
          "sw": "Ripoti za mechi, matokeo, vipindi vya podikasti na kazi mpya, za karibuni kwanza. Kila habari inakupeleka kwenye taarifa kamili.",
          "pt": "Relatórios de jogo, placares, episódios do podcast e novos trabalhos, do mais recente ao mais antigo. Cada item leva à matéria completa."},
 "latest": {"en": "Latest", "fr": "Les plus récentes", "sw": "Mpya kabisa", "pt": "Mais recentes"},
 "older": {"en": "Earlier news", "fr": "Actualités précédentes", "sw": "Habari za awali", "pt": "Notícias anteriores"},
 "items": {"en": "items", "fr": "articles", "sw": "habari", "pt": "itens"},
 "eps": {"en": "Podcast episodes", "fr": "Épisodes du podcast", "sw": "Vipindi vya podikasti", "pt": "Episódios do podcast"},
 "eps_p": {"en": "Deep Dive Into Soccer, newest first. Each episode opens on Spotify in your language where we have one.",
           "fr": "Deep Dive Into Soccer, du plus récent au plus ancien. Chaque épisode s’ouvre sur Spotify, dans votre langue quand il existe.",
           "sw": "Deep Dive Into Soccer, vipya kwanza. Kila kipindi kinafunguka Spotify kwa lugha yako pale kilipo.",
           "pt": "Deep Dive Into Soccer, do mais recente ao mais antigo. Cada episódio abre no Spotify, no seu idioma quando houver."},
 "read": {"en": "Read more →", "fr": "Lire la suite →", "sw": "Soma zaidi →", "pt": "Leia mais →"},
}
def _ndate(d, l):
    import datetime
    d = datetime.date.fromisoformat(d)
    return f"{d.day} {MONTHS[l][d.month - 1]} {d.year}"
def _scores(it):
    key = it["h"]["en"].split(":")[0]
    rows = NEWS_SCORES.get(key)
    if not rows:
        return ""
    out = ""
    for l, _ in LANGS:
        r = "".join(f'<div class="nsr"><span{" class=af" if x["af"] == "h" else ""}>{E(x["h"].get(l, x["h"]["en"]))}</span><b data-to="{x["hs"]}-{x["as"]}">{x["hs"]}-{x["as"]}</b><span{" class=af" if x["af"] == "a" else ""}>{E(x["a"].get(l, x["a"]["en"]))}</span></div>' for x in rows)
        out += f'<div class="nsc t t-{l}" lang="{l}">{r}</div>'
    return out
def news_item(it):
    h = it.get("href")
    body = "".join(f'<span class="t t-{l}" lang="{l}"><span class="m">{_ndate(it["date"], l)}</span><b>{E(it["h"][l])}</b><span class="np">{E(it["p"][l])}</span></span>' for l, _ in LANGS) + _scores(it)
    if not h:
        return f'<div class="ni" data-date="{it["date"]}">{body}</div>'
    read = it.get("go", NEWS_UI["read"])
    if isinstance(h, dict):
        links = "".join(f'<a class="ngo t t-{l}" lang="{l}" href="{E(h.get(l, h["en"]))}" target="_blank" rel="noopener">{read[l]}</a>' for l, _ in LANGS)
    else:
        ext = h.startswith("http")
        links = f'<a class="ngo" href="{E(h if ext else "../" + h)}"{" target=_blank rel=noopener" if ext else ""}>{tri(read)}</a>'
    pin = f' data-pin="{it["pin"]}T00:00:00+03:00"' if it.get("pin") and is_on(it["pin"]) else ""
    return f'<article class="ni" data-pillar="{it.get("pillar", "")}" data-date="{it["date"]}"{pin}>{body}{links}</article>'
def build_news():
    # pinned items first (the course, until registration closes), then the latest five; a script moves a pin to its place by date once it ends
    items = pinned_first(NEWS)
    n = 5 + sum(1 for x in items if x.get("pin") and is_on(x["pin"]))
    latest, older = items[:n], items[n:]
    months = {}
    for it in older:
        months.setdefault(it["date"][:7], []).append(it)
    fold = ""
    for ym, its in months.items():
        y, m = int(ym[:4]), int(ym[5:])
        lab = "".join(f'<span class="t t-{l}" lang="{l}">{MONTHS[l][m - 1].capitalize()} {y} · {len(its)} {NEWS_UI["items"][l]}</span>' for l, _ in LANGS)
        fold += f'<details class="nmonth" data-date="{ym}"><summary>{lab}</summary><div class="news" data-dated="news">{"".join(news_item(x) for x in its)}</div></details>'
    b = [hero(NEWS_UI["eyebrow"], NEWS_UI["h1"], NEWS_UI["lead"]), '<div class="wrap">',
         f'<section class="newsp" id="latest"><h2>{tri(NEWS_UI["latest"])}</h2><div class="news" data-dated="news">{"".join(news_item(x) for x in latest)}</div></section>',
         (f'<section class="newsp" id="earlier"><h2>{tri(NEWS_UI["older"])}</h2><div data-dated="months">{fold}</div></section>' if fold else ''),
         f'<section class="newsp" id="podcast-episodes"><h2>{tri(NEWS_UI["eps"])}</h2><p>{tri(NEWS_UI["eps_p"])}</p>{episodes()}</section>',
         band() + f'<a class="back" href="../">{tri(UI["home"])}</a></div>']
    write("news/index.html", page("news/", NEWS_UI["title"], NEWS_UI["desc"], "".join(b), "../", "news"))

REDIRECTS = {"clubs/": "advisory/", "talent/": "advisory/#cv", "agents/": "advisory/#scouting", "federations/": "advisory/#analytics"}
def build_redirects():
    for old, new in REDIRECTS.items():
        to = SITE + new
        write(old + "index.html", f'<!doctype html><html><head><meta charset="utf-8"><meta name="robots" content="noindex"><link rel="canonical" href="{to}"><meta http-equiv="refresh" content="0; url={to}"><script>location.replace("{to.split("#")[0]}"+location.search+"{("#"+to.split("#")[1]) if "#" in to else ""}")</script></head><body><a href="{to}">Afritech Sports</a></body></html>')

# AI assistants (Andrew, 17 Dec 2026, free website check Gatekeeper 3C): ChatGPT and Perplexity may open pages to answer
# someone's question; every crawler that trains AI models stays blocked ("no reverse engineering allowed").
ROBOTS = "# Afritech Sports. Content may not be used to train AI models, copied or reverse engineered.\n" + "".join(f"User-agent: {b}\nDisallow: /\n" for b in ["GPTBot","CCBot","ClaudeBot","anthropic-ai","Google-Extended","Applebot-Extended","Bytespider","Meta-ExternalAgent","Amazonbot","cohere-ai","AhrefsBot","SemrushBot","MJ12bot","DotBot","PetalBot"]) + f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\nSitemap: {SITE}cv-desk/sitemap.xml\nSitemap: {SITE}tournament-desk/sitemap.xml\nSitemap: {SITE}matchiq/sitemap.xml\n"

import sys as _sys; _sys.path.insert(0, os.path.join(ROOT, "redesign")); from site_chrome import DESK_LIST as _DESKS
LLMS = """# Afritech Sports

> Afritech Sports Technology and Innovation Group Limited, Nairobi, Kenya: talent found, games read and technology that works, for clubs, academies, players and parents, agents and federations, in Africa and worldwide.

Pages on this site may be read to answer someone's question. They may not be used to train AI models, copied or reverse engineered.
Every page is in English, French, Kiswahili, Brazilian Portuguese and Croatian (fr.html, sw.html, pt.html and hr.html in each folder).

## Pages
- [Home](https://afritechsports.github.io/)
- [Sports Technology](https://afritechsports.github.io/technology/): smart shin guards and GPS vests, set up and working for your squad
- [Advisory Services](https://afritechsports.github.io/advisory/): scouting dossiers, match analysis and MatchIQ, football CVs, contracts and transfers, workshops and webinars
- [Innovation](https://afritechsports.github.io/innovation/): live tournament desks and the Deep Dive Into Soccer podcast
- [Online course: From Footage to Analyst](https://afritechsports.github.io/course/): eight weeks live online with FootLab, from match film to a coaching report; starts 11 January 2027, registration closes 4 January 2027
- [News](https://afritechsports.github.io/news/)
- [About us](https://afritechsports.github.io/about/)
- [Privacy](https://afritechsports.github.io/privacy/)

## Our desks
""" + "".join(f"- [{n[0]}]({u}): {d[0]}\n" for u, n, d in _DESKS) + """
## Contact
- WhatsApp and phone: +254 723 859 787
- Email: andrewrukidi@gmail.com
- Office: FCB Mihrab, Kilimani Rd, Nairobi, Kenya
- We reply within 24 hours.
"""

if __name__ == "__main__":
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(os.path.join(OUT, "assets/img"))
    write("assets/site.css", CSS); write("assets/site.js", js())
    for f in sorted(os.listdir(os.path.join(ROOT, "img"))):
        shutil.copy(os.path.join(ROOT, "img", f), os.path.join(OUT, "assets/img", f))
    build_home(); build_tech(); build_adv(); build_inn(); build_course(); build_payment(); build_news(); build_privacy(); build_redirects()
    write("robots.txt", ROBOTS)
    write("llms.txt", LLMS)
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}{p}</loc></url>" for p in ["", "technology/", "advisory/", "innovation/", "news/", "privacy/"]) + "</urlset>\n")
    write("README.md", "# Afritech Sports\n\nHome site of Afritech Sports Technology and Innovation Group Limited, Nairobi: https://afritechsports.github.io/\n\n© 2026 Afritech Sports Technology and Innovation Group Ltd. All rights reserved. The text, forms and design in this repository may not be copied or republished without written permission. Contact: andrewrukidi@gmail.com\n")
    write(".nojekyll", "")
    # Google Search Console ownership file (Andrew, 27 Nov 2026): must stay, or the property loses verification
    write("google8651b71c765154ef.html", "google-site-verification: google8651b71c765154ef.html")
    # Visual redesign (Nov 2026): must run last, or the site goes back to the old design
    import sys; sys.path.insert(0, os.path.join(ROOT, "redesign")); from apply import apply; apply(OUT)
    # Croatian for every text (hr.py), then one address per language for search engines (16 Dec 2026)
    from croatian import apply_hr; apply_hr(OUT)
    from seo_langs import apply_langs; apply_langs(OUT)
    # Sources-only check (Andrew, 10 Dec 2026, Gatekeeper 1D): third parties named only in a source line or Sources section
    import subprocess
    if subprocess.run([sys.executable, os.path.join(ROOT, "scripts/source_names_check.py"), OUT]).returncode:
        sys.exit("Build stopped: a third-party name appears outside a source line.")
    # Newest first (Andrew, 23 Dec 2026): a dated list out of order, or an item with no date, stops the build
    if subprocess.run([sys.executable, os.path.join(ROOT, "scripts/newest_first_check.py"), OUT]).returncode:
        sys.exit("Build stopped: a dated list is not newest first, or an item has no date.")
    # Internal wording (Andrew, 31 Dec 2026): none of our own working words on a page a customer can open
    if subprocess.run([sys.executable, os.path.join(ROOT, "scripts/internal_wording_check.py"), OUT]).returncode:
        sys.exit("Build stopped: internal wording on a page a customer can open.")
    print("built")
