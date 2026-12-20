"""Covers of SchemaScope, AIGROW, CAR-DT, mUC, HybridCAR and LightF3. (IPR: ipr_art.py, CitizenScience: langur_art.py)"""
OUT=__file__.rsplit('/_tools/',1)[0]+'/assets/trail/cover/'
T=['M-4 0C-2-30-3-50-4-64H4C3-50 3-30 6 0Z','M-46-62C-56-84-34-104-20-100-12-124 24-122 28-100 50-102 58-74 42-60 24-50-30-50-46-62Z','M-30-82C-28-96-14-102-4-98 4-112 22-108 22-98 8-96-8-78-30-82Z']
MID=('#17463f','#1f6559','#358070');FAR=('#4d7a6e','#5f9284','#78a894');OR=('#5f3722','#e8643a','#ff9a63')
tree=lambda x,y,s,c=MID:f'<g transform="translate({x} {y}) scale({s})">'+''.join(f'<path d="{p}" fill="{f}"/>' for p,f in zip(T,c))+'</g>'
def svg(n,sky,hill,body):
    open(OUT+n+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 300"><defs><linearGradient id="s" x2="0" y2="1"><stop stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient><linearGradient id="h" x2="0" y2="1"><stop stop-color="{hill[0]}"/><stop offset="1" stop-color="{hill[1]}"/></linearGradient></defs><rect width="640" height="300" fill="url(#s)"/>{body}</svg>')
G=('#2f7a6d','#4d9a82');AP=('#ffc7a0','#fff0dc');MT=('#bfe0d2','#f3faf0');DK=('#f3a98c','#ffdcbd')
hill=lambda d:f'<path d="{d}V300H0Z" fill="url(#h)"/>'
tent=lambda x,y:f'<g transform="translate({x} {y})"><path d="M-30 10 0-38 30 10Z" fill="#b8431c"/><path d="M-30 10 0-38 6 10Z" fill="#ff9a63"/><path d="M-17 10-4-18 2 10Z" fill="#4a1b0b"/></g>'
flag=lambda x,y:f'<g transform="translate({x} {y})"><path d="M-3 4V-74H3V4Z" fill="#5f3722"/><path d="M3-74C22-82 36-64 58-72V-38C36-30 22-48 3-40Z" fill="#fff6e6"/><path d="m20-58 8 8 15-16" fill="none" stroke="#1f6559" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></g>'
def road(d,c='#ffe3cf',w=13): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
rows=''.join(f'<rect x="{150+c*86}" y="{66+r*38}" width="78" height="30" rx="4" fill="{"#ffc7a0" if c==1 else ("#1f6559" if r==0 else "#e9dcc8")}"/>' for r in range(5) for c in range(4))
svg('SchemaScope',MT,G,hill('M0 214C180 190 420 226 640 196')+tree(52,232,.8)+tree(596,226,.95)+f'<rect x="134" y="50" width="368" height="212" rx="10" fill="#e6c3a3"/><rect x="134" y="50" width="368" height="205" rx="10" fill="#fff6e6"/>{rows}<path d="m428 214 62 62" stroke="#7a4a2e" stroke-width="24" stroke-linecap="round"/><circle cx="366" cy="152" r="84" fill="#0f4a4b"/><circle cx="366" cy="152" r="69" fill="#fffaf1"/><path d="M328 126H404M328 152H404M328 178H404" stroke="#ff7a3d" stroke-width="14" stroke-linecap="round"/>')
def gate(x,y,s):
    n=[(0,-34),(-34,-72),(34,-72),(-56,-112),(-14,-114),(18,-112),(58,-110),(-36,-148),(6,-154),(42,-148)];e=[(0,1),(0,2),(1,3),(1,4),(2,5),(2,6),(3,7),(4,8),(5,8),(6,9)]
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-5 0C-3-14-3-24 0-34 4-24 3-14 6 0Z" fill="#5f3722"/>'+''.join(f'<path d="M{n[a][0]} {n[a][1]}L{n[b][0]} {n[b][1]}" stroke="#5f3722" stroke-width="6"/>' for a,b in e)+''.join(f'<circle cx="{a}" cy="{b}" r="{15 if i<3 else 13}" fill="{["#ff8548","#1f6559","#358070"][i%3]}"/>' for i,(a,b) in enumerate(n))+'</g>'
sp=lambda x,y,s:f'<g transform="translate({x} {y}) scale({s})"><path d="M-3 0C-2-20-2-30 0-44 3-30 3-20 4 0Z" fill="#5f3722"/><path d="M0-40C-30-38-38-60-36-72-12-72 0-60 0-40Z" fill="#1f6559"/><path d="M0-34C26-32 36-50 34-64 12-64 0-52 0-34Z" fill="#358070"/></g>'
svg('AIGROW',AP,G,'<circle cx="112" cy="84" r="42" fill="#fff6e6"/>'+hill('M0 236C180 214 420 246 640 220')+sp(88,240,.62)+sp(190,238,1.05)+gate(330,244,.82)+gate(516,240,1.28))
st=[(70,236),(148,206),(226,232),(304,196),(382,224),(456,186),(536,206)]
on=[0,1,3,5,6]
svg('CAR-DT',DK,G,tree(34,112,.55,FAR)+tree(610,104,.6,FAR)+tree(540,100,.5,FAR)+'<path d="M0 112C200 84 440 122 640 92V300H0Z" fill="#4d9a82"/><path d="M0 150C200 128 440 160 640 134V300H0Z" fill="#8fd0d0"/><path d="M0 196C200 178 440 204 640 180V300H0Z" fill="#6bb9bd"/>'+''.join(f'<ellipse cx="{x}" cy="{y+9}" rx="34" ry="14" fill="#3d8a90"/><ellipse cx="{x}" cy="{y}" rx="34" ry="15" fill="{"#fff6e6" if i in on else "#8aa8a4"}"/>' for i,(x,y) in enumerate(st))
 +''.join(f'<path d="M{st[a][0]} {st[a][1]-4}Q{(st[a][0]+st[b][0])/2} {min(st[a][1],st[b][1])-(50 if b-a==1 else 96)} {st[b][0]} {st[b][1]-4}" fill="none" stroke="#ff7a3d" stroke-width="8" stroke-linecap="round" stroke-dasharray="1 17"/>' for a,b in zip(on,on[1:]))+''.join(f'<circle cx="{st[i][0]}" cy="{st[i][1]-3}" r="7" fill="#8f3413"/>' for i in on))
log=lambda x,y,r:f'<ellipse cx="{x}" cy="{y+16}" rx="{r}" ry="{r*.95}" fill="#5f3722"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="{r*k:.0f}" fill="{c}"/>' for k,c in[(1,'#7a4a2e'),(.9,'#f2cfa6'),(.74,'#e0b183'),(.66,'#f2cfa6'),(.52,'#e0b183'),(.44,'#f2cfa6'),(.29,'#8f3413'),(.22,'#ff7a3d')])
svg('mUC',MT,G,tree(64,170,.8,FAR)+tree(580,160,.85,FAR)+tree(320,140,.5,FAR)+hill('M0 168C180 146 440 176 640 150')+log(168,186,66)+log(330,166,84)+log(492,190,70))
hs=[.5,.68,.84,1.0,1.16,1.5]
svg('HybridCAR',AP,G,'<circle cx="530" cy="80" r="40" fill="#fff6e6"/>'+hill('M0 238C180 222 440 250 640 226')+''.join(tree(x,246,s,MID) for x,s in[(64,.62),(152,.8),(250,.98),(462,1.34),(574,1.52)])+'<ellipse cx="352" cy="250" rx="34" ry="8" fill="#1f6559"/>'+tree(352,214,1.14,OR)+'<path d="M176 92C210 36 290 22 336 50" fill="none" stroke="#8f3413" stroke-width="8" stroke-linecap="round"/><path d="m318 28 24 25-34 8" fill="none" stroke="#8f3413" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>')
import math
def rail(p0,p1,p2,p3,w0,w1):
    B=lambda t:[(1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d for a,b,c,d in zip(p0,p1,p2,p3)];o='';L=[[],[]]
    for i in range(41):
        t=i/40;x,y=B(t);w=w0+(w1-w0)*t**.6;L[0].append((x-w,y));L[1].append((x+w,y))
        if i%2==0:o+=f'<path d="M{x-w*1.45:.0f} {y:.0f}H{x+w*1.45:.0f}" stroke="#7a4a2e" stroke-width="{max(2,w*.2):.1f}"/>'
    return o+''.join('<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in l)+'" fill="none" stroke="#fff6e6" stroke-width="5"/>' for l in L)
sig=lambda x,y,s,c:f'<g transform="translate({x} {y}) scale({s})"><path d="M-5 0V-96H5V0Z" fill="#0e3034"/><rect x="-20" y="-166" width="40" height="80" rx="10" fill="#0e3034"/><circle cx="0" cy="-144" r="12" fill="{"#f2482e" if c else "#5b3434"}"/><circle cx="0" cy="-110" r="12" fill="{"#31534b" if c else "#5fe0a0"}"/></g>'
svg('LightF3',DK,G,'<path d="M0 138C120 70 230 120 340 92S540 60 640 110V300H0Z" fill="#e9a890"/>'+tree(60,164,.6,FAR)+tree(580,150,.6,FAR)+tree(500,146,.45,FAR)+hill('M0 158C200 138 440 160 640 140')+rail((262,262),(300,210),(440,200),(520,146),34,6)+rail((250,310),(270,230),(330,190),(318,150),44,7)+tree(96,262,1.05)+tree(590,268,1)+sig(160,276,1,1)+sig(452,262,.8,0))
