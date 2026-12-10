import base64, html, os, sys
os.chdir(sys.argv[1])
s = open('index.html').read().replace('data-title="Title"','data-title="Meet BudyII"')

# 1. engine hooks: expose controls and report slide changes
s = s.replace(
    "function go(n,toEnd){cur=Math.max(0,Math.min(frames.length-1,n));step=toEnd?maxSteps(cur):0;setSteps(cur,step);fit();location.hash=cur+1;}",
    "function go(n,toEnd){cur=Math.max(0,Math.min(frames.length-1,n));step=toEnd?maxSteps(cur):0;setSteps(cur,step);fit();try{history.replaceState(null,'','#'+(cur+1))}catch(e){}if(window.onDeck)onDeck(cur);}")
s = s.replace("function toggle(){overview=!overview;",
    "window.DECK={go:n=>{if(overview)toggle();go(n)},next:()=>next(),prev:()=>prev(),grid:()=>toggle(),cur:()=>cur,isGrid:()=>overview,titles:frames.map(f=>f.querySelector('.slide').dataset.title)};\n  function toggle(){overview=!overview;if(window.onDeck)setTimeout(()=>onDeck(cur),0);")
# keep keys out of the slide menu; let digits jump
s = s.replace("addEventListener('keydown',e=>{ if(e.target.isContentEditable) return;",
    "addEventListener('keydown',e=>{ if(e.target.isContentEditable||e.target.closest&&e.target.closest('#nav')) return;")
# 1b. shared-element flight between slide 1 and 2: elements with the same data-fly key
#     glide from where they were to where they land (FLIP), instead of cutting.
OLDGO="function go(n,toEnd){cur=Math.max(0,Math.min(frames.length-1,n));step=toEnd?maxSteps(cur):0;setSteps(cur,step);fit();try{history.replaceState(null,'','#'+(cur+1))}catch(e){}if(window.onDeck)onDeck(cur);}"
NEWGO="""function flyRects(f){return [...f.querySelectorAll('[data-fly]')].map(e=>[e.dataset.fly,e.getBoundingClientRect()]);}
  function flyPlay(f,from){const sc=f.getBoundingClientRect().width/1600; if(!sc) return;
    from.forEach(([k,a])=>{const e=f.querySelector('[data-fly="'+k+'"]'); if(!e) return; const b=e.getBoundingClientRect(); if(!b.width||!b.height) return;
      e.style.transition='none'; e.style.transform='translate('+((a.left-b.left)/sc)+'px,'+((a.top-b.top)/sc)+'px) scale('+(a.width/b.width)+','+(a.height/b.height)+')';
      void e.offsetWidth; e.style.transition='transform 1.1s cubic-bezier(.7,0,.2,1)'; e.style.transform='';
      setTimeout(()=>{e.style.transition='';},1200);}); }
  function go(n,toEnd){const from=cur,fly=!overview&&n!==from&&((from===0&&n===1)||(from===1&&n===0));const rects=fly?flyRects(frames[from]):null;
    const hv=i=>frames[i].querySelector('.slide').dataset.hold,tg=Math.max(0,Math.min(frames.length-1,n)),hold=!overview&&tg!==from&&!!hv(from)&&hv(from)===hv(tg);
    frames.forEach(f=>{f.style.animation='';f.classList.remove('hold');});
    cur=tg;step=toEnd?maxSteps(cur):0;setSteps(cur,step);if(fly)frames[cur].style.animation='none';if(hold)frames[cur].classList.add('hold');fit();
    if(fly)flyPlay(frames[cur],rects);
    try{history.replaceState(null,'','#'+(cur+1))}catch(e){}if(window.onDeck)onDeck(cur);}"""
assert OLDGO in s
s = s.replace(OLDGO, NEWGO)
assert 'window.DECK' in s and 'onDeck(cur);}' in s

# 1c. footer: slide number only (drop the slide title next to it)
OLDPG="n.textContent=(i+1)+' / '+frames.length+' · '+sl.dataset.title;"
assert OLDPG in s
s = s.replace(OLDPG, "n.textContent=(i+1)+' / '+frames.length;")
# 2. fit: fill the screen, centered, on a dark stage
css = """
/* ===== v2: presenter chrome ===== */
html,body{background:#050505}
body:not(.overview) .frame{box-shadow:none}
body.overview{background:#0b0b0b}
#hud{display:none!important}
body.overview .slide *{animation:none!important}
#nav{position:fixed;left:50%;bottom:18px;transform:translateX(-50%);display:flex;align-items:center;gap:4px;padding:6px;border-radius:999px;background:rgba(18,18,20,.88);border:1px solid #2a2a2e;box-shadow:0 10px 30px rgba(0,0,0,.4);font-family:var(--sans);z-index:60;transition:opacity .35s,transform .35s;backdrop-filter:blur(8px)}
body.idle #nav{opacity:0;transform:translate(-50%,12px);pointer-events:none}
#nav button{all:unset;cursor:pointer;height:40px;min-width:40px;padding:0 10px;border-radius:999px;display:grid;place-items:center;color:#d8d6d2;font-size:15px;box-sizing:border-box}
#nav button:hover{background:#2a2a2e;color:#fff}
#nav button:focus-visible{outline:2px solid var(--blue)}
#nav svg{width:18px;height:18px;stroke:currentColor;fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
#nav .pos{gap:10px;display:flex;align-items:center;padding:0 14px;min-width:220px;justify-content:space-between}
#nav .pos b{font-family:var(--mono);font-weight:400;color:var(--blue);font-size:14px}
#nav .pos span{max-width:190px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#nav .sep{width:1px;height:22px;background:#2a2a2e;margin:0 2px}
#menu{position:fixed;left:50%;bottom:78px;transform:translateX(-50%);width:360px;max-height:70vh;overflow:auto;padding:8px;border-radius:16px;background:rgba(18,18,20,.96);border:1px solid #2a2a2e;box-shadow:0 20px 50px rgba(0,0,0,.5);z-index:61;display:none;font-family:var(--sans)}
#menu.open{display:block}
#menu button{all:unset;box-sizing:border-box;cursor:pointer;width:100%;display:grid;grid-template-columns:38px 1fr;align-items:center;padding:9px 12px;border-radius:10px;color:#cfcbc6;font-size:16px}
#menu button i{font-style:normal;font-family:var(--mono);font-size:13px;color:#77736f}
#menu button:hover,#menu button:focus-visible{background:#2a2a2e;color:#fff;outline:none}
#menu button.on{color:var(--blue)}#menu button.on i{color:var(--blue)}
#menu .hint{font-family:var(--mono);font-size:11px;letter-spacing:.08em;color:#77736f;padding:8px 12px 4px;text-transform:uppercase}
#jump{position:fixed;left:50%;top:40%;transform:translate(-50%,-50%);font:800 120px var(--sans);color:#fff;background:rgba(0,0,0,.7);border-radius:24px;padding:10px 40px;z-index:62;display:none}
"""
s = s.replace('</style>', css + '</style>', 1)

nav = """<div id="nav" role="toolbar" aria-label="Slide controls">
<button id="nv-p" aria-label="Previous (left arrow)" title="Previous (←)"><svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg></button>
<button id="nv-m" class="pos" aria-haspopup="true" aria-expanded="false" title="Go to a slide (M)"><b id="nv-n">1 / 17</b><span id="nv-t"></span></button>
<button id="nv-n2" aria-label="Next (right arrow)" title="Next (→)"><svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg></button>
<i class="sep"></i>
<button id="nv-g" aria-label="All slides (G)" title="All slides (G)"><svg viewBox="0 0 24 24"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg></button>
<button id="nv-f" aria-label="Full screen (F)" title="Full screen (F)"><svg viewBox="0 0 24 24"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg></button>
</div><div id="menu" role="menu"></div><div id="jump"></div>
<script>
{
const D=window.DECK,N=D.titles.length,$=id=>document.getElementById(id);
const menu=$('menu'),mBtn=$('nv-m');
menu.innerHTML='<div class="hint">Type a number, then Enter</div>'+D.titles.map((t,i)=>'<button role="menuitem" data-i="'+i+'"><i>'+String(i+1).padStart(2,'0')+'</i><span></span></button>').join('');
menu.querySelectorAll('button').forEach((b,i)=>{b.querySelector('span').textContent=D.titles[i];b.onclick=()=>{D.go(i);closeM()}});
const openM=()=>{menu.classList.add('open');mBtn.setAttribute('aria-expanded','true');const on=menu.querySelector('.on');(on||menu.querySelector('button')).focus();};
const closeM=()=>{menu.classList.remove('open');mBtn.setAttribute('aria-expanded','false');};
window.onDeck=i=>{$('nv-n').textContent=(i+1)+' / '+N;$('nv-t').textContent=D.isGrid()?'All slides':D.titles[i];menu.querySelectorAll('button').forEach((b,j)=>b.classList.toggle('on',j===i));};
mBtn.onclick=e=>{e.stopPropagation();menu.classList.contains('open')?closeM():openM()};
$('nv-p').onclick=()=>D.prev();$('nv-n2').onclick=()=>D.next();$('nv-g').onclick=()=>D.grid();
const fs=()=>{try{document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()}catch(e){}};
$('nv-f').onclick=fs;
document.addEventListener('click',e=>{if(!e.target.closest('#menu,#nv-m'))closeM()});
menu.addEventListener('keydown',e=>{const bs=[...menu.querySelectorAll('button')],k=bs.indexOf(document.activeElement);
 if(e.key==='ArrowDown'){e.preventDefault();bs[Math.min(bs.length-1,k+1)].focus()}else if(e.key==='ArrowUp'){e.preventDefault();bs[Math.max(0,k-1)].focus()}else if(e.key==='Escape'){closeM();mBtn.focus()}});
let buf='',bt;const jump=$('jump');
addEventListener('keydown',e=>{
 if(e.target.isContentEditable||e.target.closest('#menu'))return;
 if(/^[0-9]$/.test(e.key)){buf=(buf+e.key).slice(-2);jump.textContent=buf;jump.style.display='block';clearTimeout(bt);bt=setTimeout(()=>{buf='';jump.style.display='none'},1500);return}
 if(e.key==='Enter'&&buf){const n=+buf;buf='';jump.style.display='none';if(n>=1&&n<=N)D.go(n-1);return}
 if(e.key==='m'||e.key==='M'){menu.classList.contains('open')?closeM():openM()}
 else if(e.key==='f'||e.key==='F'){fs()}
 else if(e.key==='Home'){D.go(0)}else if(e.key==='End'){D.go(N-1)}
});
let it;const wake=()=>{document.body.classList.remove('idle');clearTimeout(it);it=setTimeout(()=>{if(!menu.classList.contains('open'))document.body.classList.add('idle')},2500)};
addEventListener('mousemove',wake);addEventListener('keydown',wake);wake();
onDeck(D.cur());
}
</script>"""
s = s.replace('</body></html>', nav + '</body></html>')
assert nav in s
open('index.html', 'w').write(s)

# 3. single self-contained file
def uri(f):
    ext = 'jpeg' if f.endswith('.jpg') else 'png'
    return f'data:image/{ext};base64,' + base64.b64encode(open(f, 'rb').read()).decode()
files = ['budy-logo.png', 'budyii-logo.png', 'budyii-bot.png', 'gokul.jpg']
U = {f: uri(f) for f in files}
one = s
a = open('arch.html').read()
for f in files:
    one = one.replace(f'"{f}"', f'"{U[f]}"')
    a = a.replace(f'"{f}"', f'"{U[f]}"')
one = one.replace('src="arch.html"', 'srcdoc="' + html.escape(a, quote=True) + '"')
left = [f for f in files + ['arch.html'] if f in one]
assert not left, left
open('../BudyII-Year-End-Update.html', 'w').write(one)
print('ok', len(one))
