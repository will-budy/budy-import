import re,html,sys,os
os.chdir(sys.argv[1])
base=open('base.html').read()
imgs=[]
def keep(m): imgs.append(m.group(0)); return f'IMG{len(imgs)-1}'
t=re.sub(r'data:image/[a-z+]+;base64,[A-Za-z0-9+/=]+',keep,base)
import base64,hashlib
names={}
def fname(u):
    k=hashlib.md5(u.encode()).hexdigest()
    if k not in names:
        ext='jpg' if 'jpeg' in u[:20] else 'png'
        n={0:'budyii-logo',1:'budyii-bot',2:'gokul'}[len(names)]+'.'+ext
        open(n,'wb').write(base64.b64decode(u.split(',',1)[1])); names[k]=n
    return names[k]
parts=open('new-parts.html').read()
css=parts.split('<!--CSS-->')[1].split('<!--/CSS-->')[0]
S={m.group(1):m.group(2).strip() for m in re.finditer(r'<!--S:(\w+)-->(.*?)<!--/S-->',parts,re.S)}
# pattern columns
cols=[["CEO","COO","Regional VP","Executive Director","Sales Director"],["Owner","Administrator","Executive Director","Care Lead","Office Manager"],["CEO","CFO","VP Sales","Executive Director","IT Lead"],["President","VP Operations","Regional Director","Executive Director","Billing Lead"],["Founder","COO","Executive Director","Sales Lead","Care Lead"],["CEO","CFO","Regional VP","Executive Director","Marketing Lead"]]
mv=[1,0,0,1,0,2]
PERSON='<svg viewBox="0 0 24 24"><circle cx="12" cy="8.5" r="3.8"/><path d="M4.5 20c.6-4 3.6-6.3 7.5-6.3s6.9 2.3 7.5 6.3"/></svg>'
BLDG='<svg viewBox="0 0 24 24"><path d="M4 20V9l8-5 8 5v11"/><path d="M9 20v-5h6v5M3 20h18"/></svg>'

# ---- slide 3: diverse workplace-professional avatars (replaces the blank person icon) ----
def avatar(skin, hair, style, shirt, bg, glasses=False, beard=False, scarf=None):
    sk=skin; d=[f'<svg class="av" viewBox="0 0 48 48"><rect width="48" height="48" rx="12" fill="{bg}"/>']
    # hair behind the head
    if style=='long': d.append(f'<path d="M14 21C13 10 19 8 24 8s11 2 10 13l1.5 15h-23z" fill="{hair}"/>')
    if style=='curly': d.append(f'<ellipse cx="24" cy="17.5" rx="12.5" ry="11.5" fill="{hair}"/>')
    if style=='hijab': d.append(f'<path d="M12.5 23C11.5 10 18 7 24 7s12.5 3 11.5 16c0 8-2 13-4.5 17h-14c-2.5-4-4.5-9-4.5-17z" fill="{scarf}"/>')
    d.append(f'<path d="M6 48c0-9 8-14 18-14s18 5 18 14z" fill="{shirt}"/>')                    # shoulders
    d.append(f'<path d="M20.5 36.5 24 42l3.5-5.5" fill="#fff" opacity=".9"/>')                   # collar
    d.append(f'<rect x="21" y="28" width="6" height="8" rx="2" fill="{sk}"/>')                    # neck
    d.append(f'<ellipse cx="24" cy="21.5" rx="{7.2 if style=="hijab" else 8.4}" ry="{8.2 if style=="hijab" else 9.4}" fill="{sk}"/>')  # head
    if style=='short': d.append(f'<path d="M15.4 20.5C14.6 12 19.5 9.4 24 9.4s9.4 2.6 8.6 11.1C31 17 28 15 24 15s-7 2-8.6 5.5z" fill="{hair}"/>')
    if style=='long':  d.append(f'<path d="M15.4 19C17 12.5 21 11 24 11s7 1.5 8.6 8c-2.8-3.2-5.6-4.4-8.6-4.4s-5.8 1.2-8.6 4.4z" fill="{hair}"/>')
    if style=='bun':   d.append(f'<circle cx="24" cy="8" r="4.2" fill="{hair}"/><path d="M15.4 20.5C14.6 12 19.5 9.8 24 9.8s9.4 2.2 8.6 10.7C31 17 28 15 24 15s-7 2-8.6 5.5z" fill="{hair}"/>')
    if style=='curly': d.append(f'<path d="M15.6 19c1-5 4.4-7 8.4-7s7.4 2 8.4 7c-2.5-2.2-5.2-3-8.4-3s-5.9.8-8.4 3z" fill="{hair}"/>')
    if style=='turban':d.append(f'<ellipse cx="24" cy="12.5" rx="10.5" ry="6.6" fill="{scarf}"/><path d="M14 13.5c4 2.6 16 2.6 20 0" stroke="#0003" stroke-width="1" fill="none"/>')
    if style=='side':  d.append(f'<path d="M15.4 20.5C14.6 12 19.5 9.4 24 9.4s9.4 2.6 8.6 11.1c-1-3.5-3.5-5.6-9.6-5.4-3.2.1-5.5 2-7.6 5.4z" fill="{hair}"/>')
    if beard: d.append(f'<path d="M15.8 22c.4 10.4 16 10.4 16.4 0-2.4 4.4-14 4.4-16.4 0z" fill="{hair}"/>')
    d.append('<circle cx="20.6" cy="22" r=".95" fill="#2b2b2b"/><circle cx="27.4" cy="22" r=".95" fill="#2b2b2b"/>')
    if glasses: d.append('<g fill="none" stroke="#2b2b2b" stroke-width=".9"><circle cx="20.6" cy="22" r="3.1"/><circle cx="27.4" cy="22" r="3.1"/><path d="M23.7 22h.6"/></g>')
    d.append('<path d="M21.6 26.2c1.6 1.2 3.2 1.2 4.8 0" stroke="#2b2b2b" stroke-width=".8" fill="none" stroke-linecap="round" opacity=".7"/></svg>')
    return ''.join(d)
SK=['#f5d3b6','#e7b48a','#c98d60','#a56a42','#7b4b2e','#4f3020']
AVS=[ # skin, hair, style, shirt, bg, options
 (SK[0],'#6b4a2b','short','#2f3e57','#dbe7f4',{}),
 (SK[3],'#1d1512','long','#8a3b4a','#f4dfe3',{'glasses':True}),
 (SK[4],'#161110','curly','#1f8a8a','#d9efee',{}),
 (SK[1],'#2a2220','bun','#6b7280','#e8e9ee',{}),
 (SK[2],'#c9c3bb','side','#4a6fa5','#e1e9f5',{'beard':True}),
 (SK[0],'#b4531f','long','#6b7a3a','#ecefd9',{'glasses':True}),
 (SK[5],'#0f0c0b','short','#d9a441','#f7ecd3',{'beard':True}),
 (SK[2],'#1d1512','hijab','#2f3e57','#dbe3ef',{'scarf':'#2c6e8f'}),
 (SK[1],'#161110','short','#8b5cf6','#e9e2fa',{'glasses':True}),
 (SK[3],'#0f0c0b','turban','#222','#e4e4e4',{'beard':True,'scarf':'#d9a441'}),
 (SK[0],'#d9b56a','bun','#ef6a5b','#fbe3df',{}),
 (SK[4],'#161110','long','#22b573','#d8f1e5',{}),
 (SK[2],'#161110','side','#8a3b4a','#f1dfe3',{'glasses':True}),
 (SK[5],'#0f0c0b','curly','#0096ff','#d6ebfb',{}),
 (SK[1],'#3a2a1f','hijab','#6b7a3a','#ecefd9',{'scarf':'#8b5cf6'}),
]
def avatar_for(i,j):
    sk,hr,st,sh,bg,o=AVS[(i*7+j*3)%len(AVS)]
    return avatar(sk,hr,st,sh,bg,**o)


NAMES=["Willow Crest","Maple Grove","Harbor View","Sunrise Meadows","Cedar Ridge","Golden Oak"]
ICONS=[
 '<svg viewBox="0 0 24 24"><path d="M5 9a7 7 0 0114 0"/><path d="M12 9v12M7.5 9v6M16.5 9v6M10 9v8M14 9v8"/></svg>',                               # willow
 '<svg viewBox="0 0 24 24"><path d="M12 3l2 4 4-1-1 4 4 2-4 2 1 4-4-1-2 3-2-3-4 1 1-4-4-2 4-2-1-4 4 1z"/><path d="M12 17v4"/></svg>',                  # maple leaf
 '<svg viewBox="0 0 24 24"><circle cx="12" cy="5" r="2"/><path d="M12 7v13M7.5 12h9M5 15c0 3 3 5 7 5s7-2 7-5"/></svg>',                                 # anchor
 '<svg viewBox="0 0 24 24"><path d="M3 17h18M6 20h12"/><path d="M7 17a5 5 0 0110 0"/><path d="M12 6v2M5.6 9.6l1.4 1.4M18.4 9.6 17 11M2 13h2M20 13h2"/></svg>', # sunrise
 '<svg viewBox="0 0 24 24"><path d="M2 20 9 8l5 8 3-4 5 8z"/><path d="M9 8l1.5 2.5"/></svg>',                                                           # ridge
 '<svg viewBox="0 0 24 24"><path d="M7 11h10c0 5-2 8-5 9-3-1-5-4-5-9z"/><path d="M6 11c0-3 2.5-5 6-5s6 2 6 5"/><path d="M12 6V3"/></svg>',                # acorn
]

h='';pts=[]
for i,c in enumerate(cols):
    x=104+i*200
    rows=''.join(f'<div class="pt-p{" m" if j==mv[i] else ""}"><i>{avatar_for(i,j)}</i><span>{r}</span></div>' for j,r in enumerate(c))
    h+=f'<div class="pt-col" style="left:{x}px;top:262px"><div class="hd"><em>{ICONS[i]}</em><span class="lbl">{NAMES[i]}</span></div><div class="pt-card" style="height:510px">{rows}</div></div>'
    pts.append((x+39,262+42+16+48+mv[i]*96))
pts.append((1316,508))
d=f'M{pts[0][0]} {pts[0][1]}'
for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
    dx=(x1-x0)/2; d+=f' C{x0+dx} {y0} {x1-dx} {y1} {x1} {y1}'
S['pattern']=S['pattern'].replace('%%PATTERN%%',h+f'<svg class="pt-svg" viewBox="0 0 1600 900"><path d="{d}"/></svg>')

SHIRTS=['#2f3e57','#1f8a8a','#8a3b4a','#6b7a3a','#d9a441','#6b7280','#4a6fa5','#8b5cf6','#ef6a5b','#22b573','#0096ff','#222222']
BGS=['#dbe7f4','#f4dfe3','#d9efee','#e8e9ee','#ecefd9','#f7ecd3','#e9e2fa','#fbe3df']
def crowd(W=580):
    rows=[8,11,13,14,14,14]; sizes=[42,46,50,54,57,60]; out=[]; y=0; k=0; maxw=0
    layout=[]
    for n,s in zip(rows,sizes):
        step=s*0.74; width=(n-1)*step+s; maxw=max(maxw,width); layout.append((n,s,step,width,y)); y+=s*0.78
    f=W/maxw
    for n,s,step,width,y0 in layout:
        for c in range(n):
            sk,hr,st,sh,bg,o=AVS[(k*4+k//15)%len(AVS)]
            svg=avatar(sk,hr,st,SHIRTS[(k*5)%len(SHIRTS)],BGS[(k*3)%len(BGS)],**o)
            jx=((k*37)%11-5)*0.9; jy=((k*53)%9-4)*0.8
            x=((W/f-width)/2+c*step+jx)*f; yy=(y0+jy)*f; sz=s*f
            out.append(f'<span class="pp" style="left:{x:.1f}px;top:{yy:.1f}px;width:{sz:.1f}px;height:{sz:.1f}px;animation-delay:{.2+k*.018:.3f}s">{svg}</span>')
            k+=1
    assert k==74
    return ''.join(out)
S['interviews']=S['interviews'].replace('%%DOTS%%',crowd())
# originals
cells=re.findall(r'<div class="cell"><div class="frame">(.*?)</div></div>\n(?=<div class="cell">|</div><div id="hud">)',t,re.S)
assert len(cells)==7,len(cells)
orig=cells[:5]
# arch iframe -> own file
m=re.search(r'srcdoc="([^"]*)"',orig[3]); src=html.unescape(m.group(1))
src=re.sub(r'IMG(\d+)',lambda k:fname(imgs[int(k.group(1))]),src)
open('arch.html','w').write(src)
orig[3]=orig[3].replace(m.group(0),'src="arch.html"')
o=orig
o[1]=o[1].replace('<div class="bz-r" data-t="1"><div class="bz-av a1">F','@@F').replace('<div class="bz-r" data-t="1"><div class="bz-av a3">G','<div class="bz-r" data-t="1"><div class="bz-av a1">G').replace('@@F','<div class="bz-r" data-t="1"><div class="bz-av a3">F')
fr=re.search(r'<div class="bz-r" data-t="1"><div class="bz-av a3">F.*?</div></div></div>',o[1]).group(0)
gr=re.search(r'<div class="bz-r" data-t="1"><div class="bz-av a1">G.*?</div></div></div>',o[1]).group(0)
o[1]=o[1].replace(fr,'@@1').replace(gr,'@@2').replace('@@1',gr).replace('@@2',fr)
o[1]=o[1].replace('Your bottleneck is bandwidth, not motivation.','A builder’s life is messy. Delegate it to BudyII.').replace('data-title="The bottleneck"','data-title="A builder’s life is messy"')
o[1]=o[1].replace('Inbox · Mail','Inbox').replace('mail.yourcompany.com/inbox','mail.yourcompany.com/ceo').replace('<b>Inbox</b>','<b>CEO’s inbox</b>')
o[0]=o[0].replace('<div class="s1f1">YOUR DIGITAL TEAMMATE</div>','').replace('<section class="slide dark"','<section class="slide dark meet"',1).replace('class="s1bot"','class="s1bot" decoding="sync" loading="eager"')
assert 'YOUR DIGITAL TEAMMATE' not in o[0] and 'meet' in o[0]
# slide 8: keep the three to-do emails, add a busy calendar square under them
o[1]=re.sub(r'<div class="bz-r read">.*?</span></div></div></div>','',o[1],flags=re.S)
assert 'bz-r read' not in o[1]
o[1]=re.sub(r'<div class="bz-ah">.*?</span></div>','<span id="bzc" hidden></span>',o[1],count=1,flags=re.S)
assert 'bz-ah' not in o[1] and 'id="bzc"' in o[1]
def cal():
    P=20; blocks=[(8,9,0,2,'#0096ff','Standup'),(8.5,9.5,1,2,'#22b573','Recruiter'),(9.5,11,0,2,'#8b5cf6','Board prep'),(10,11.5,1,2,'#f59e0b','Investors'),
      (11,12,0,2,'#ec4899','Hiring'),(11.5,12.5,1,2,'#0096ff','GTM'),(12.5,13.5,0,1,'#14b8a6','Lunch: Jay'),(13.5,15,0,2,'#ef4444','Budget'),
      (14,15.5,1,2,'#22b573','Customer'),(15,16,0,2,'#8b5cf6','Product'),(15.5,16.5,1,2,'#f59e0b','Legal'),(16,17,0,2,'#ec4899','1:1s'),(16.5,17.5,1,2,'#0096ff','Board Q&A')]
    W=199; h='<div class="bz-cal"><div class="cal-h"><b>Thu</b><span>14</span><em>12 meetings</em></div><div class="cal-g">'
    for t in range(8,18): h+=f'<i class="hr" style="top:{(t-8)*P}px"><u>{t if t<=12 else t-12}</u></i>'
    for a,b,l,n,c,t in blocks:
        w=W/n; h+=f'<div class="ev" style="top:{(a-8)*P}px;height:{(b-a)*P-2}px;left:{l*w}px;width:{w-2}px;background:{c}">{t}</div>'
    return h+'</div></div><div class="bz-cs"><small>THURSDAY</small><b>12</b><span>meetings.</span><span class="m">Not one open hour.</span></div>'
o[1]=o[1].replace('\n  </div>\n  <div class="bz-pan">','\n  </div>\n  '+cal()+'\n  <div class="bz-pan">',1)
assert 'bz-cal' in o[1]
order=[S['cut'],S['agenda'],S['pattern'],S['interviews'],S['builder'],o[0],o[4],S['gap'],S['ways'],S['questions'],S['appendix'],o[2],o[1],o[3],S['stories'],S['split'],S['invite'],S['you']]
body=''.join(f'<div class="cell"><div class="frame">{s}</div></div>\n' for s in order)
head,rest=t.split('<div id="deck">\n',1)
tail='</div><div id="hud">'+rest.split('</div><div id="hud">',1)[1]
head=head.replace('<title>BudyII Deck</title>','<title>From Budy to BudyII</title><meta name="claude:search" content="A 16:9 presentation deck for a year-end business update. It tells how a senior living AI product became BudyII, a personal AI business teammate for founders and executives, with beta stories and an invitation to a private beta. Step through it with the arrow keys; press G for an overview of all slides.">')
head=head.replace('</style>',css+'\n</style>')
out=head+'<div id="deck">\n'+body+tail
out=re.sub(r'IMG(\d+)',lambda k:fname(imgs[int(k.group(1))]),out)
bz_old=re.search(r'const BZ=(\[.*?\]);',out).group(1)
import json
bz=json.loads(bz_old); bz=[bz[2],bz[1],bz[0]]
out=out.replace(bz_old,json.dumps(bz))
out=re.sub(r'<!--\nREMOVED.*?-->','',out,flags=re.S)
open('index.html','w').write(out)
print(names);print(len(order),'slides',len(out))
