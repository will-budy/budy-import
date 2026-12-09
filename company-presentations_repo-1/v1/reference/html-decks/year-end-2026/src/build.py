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
h='';pts=[]
for i,c in enumerate(cols):
    x=104+i*200
    rows=''.join(f'<div class="pt-p{" m" if j==mv[i] else ""}"><i>{PERSON}</i><span>{r}</span></div>' for j,r in enumerate(c))
    h+=f'<div class="pt-col" style="left:{x}px;top:262px"><div class="hd"><em>{BLDG}</em><span class="lbl">Account {i+1:02d}</span></div><div class="pt-card" style="height:510px">{rows}</div></div>'
    pts.append((x+39,262+42+16+48+mv[i]*96))
pts.append((1316,508))
d=f'M{pts[0][0]} {pts[0][1]}'
for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
    dx=(x1-x0)/2; d+=f' C{x0+dx} {y0} {x1-dx} {y1} {x1} {y1}'
S['pattern']=S['pattern'].replace('%%PATTERN%%',h+f'<svg class="pt-svg" viewBox="0 0 1600 900"><path d="{d}"/></svg>')
S['interviews']=S['interviews'].replace('%%DOTS%%',''.join(f'<i style="animation-delay:{.2+k*.018:.3f}s"></i>' for k in range(74)))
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
o[1]=o[1].replace('Inbox · Mail','CEO · Inbox').replace('mail.yourcompany.com/inbox','mail.yourcompany.com/ceo').replace('<b>Inbox</b>','<b>CEO’s inbox</b>')
order=[S['cut'],S['agenda'],S['pattern'],o[0],o[1],S['interviews'],S['gap'],S['builder'],o[2],o[3],o[4],S['you'],S['invite'],S['ways'],S['questions'],S['appendix'],S['stories'],S['split']]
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
