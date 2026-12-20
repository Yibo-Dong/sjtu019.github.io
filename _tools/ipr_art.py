"""Draws the IPR illustration (project page) and its cover. Usage: python3 ipr_art.py Gabarito.ttf"""
import sys,math
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
OUT=__file__.rsplit('/_tools/',1)[0]+'/assets/trail/'
F={w:instantiateVariableFont(TTFont(sys.argv[1]),{'wght':w}) for w in(500,700)}
def text(s,x,y,size,fill,w=700,anchor='start'):
    f=F[w];gs=f.getGlyphSet();cm=f.getBestCmap();k=size/f['head'].unitsPerEm;adv=sum(gs[cm[ord(c)]].width for c in s)*k
    x-={'start':0,'middle':adv/2,'end':adv}[anchor];d=''
    for c in s:
        p=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'));g=gs[cm[ord(c)]];g.draw(TransformPen(p,(k,0,0,-k,x,y)));d+=p.getCommands();x+=g.width*k
    return f'<path d="{d}" fill="{fill}"/>',adv
T=['M-4 0C-2-30-3-50-4-64H4C3-50 3-30 6 0Z','M-46-62C-56-84-34-104-20-100-12-124 24-122 28-100 50-102 58-74 42-60 24-50-30-50-46-62Z','M-30-82C-28-96-14-102-4-98 4-112 22-108 22-98 8-96-8-78-30-82Z']
MID=('#17463f','#1f6559','#358070');FAR=('#4d7a6e','#5f9284','#78a894')
G=lambda x,y,s,b,r=0:f'<g transform="translate({x:.1f} {y:.1f}) rotate({r:.1f}) scale({s})">{b}</g>'
tree=lambda x,y,s,c=MID:G(x,y,s,''.join(f'<path d="{p}" fill="{f}"/>' for p,f in zip(T,c)))
R=lambda x,y,w,h,f,r=0:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
P=lambda d,f:f'<path d="{d}" fill="{f}"/>'
L=lambda d,c,w:f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
C=lambda x,y,r,f:f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"/>'
class Track:
    def __init__(s,pts,w):
        s.w=w;q=[]
        for i in range(0,len(pts)-1,3):
            a,b,c,d=pts[i:i+4]
            for j in range(81):
                t=j/80;q.append(tuple((1-t)**3*a[n]+3*(1-t)**2*t*b[n]+3*(1-t)*t*t*c[n]+t**3*d[n] for n in(0,1)))
        s.q=q;s.l=[0]
        for a,b in zip(q,q[1:]): s.l.append(s.l[-1]+math.dist(a,b))
    def at(s,u):
        z=u*s.l[-1];i=max(1,next((i for i,v in enumerate(s.l) if v>=z),len(s.l)-1));a,b=s.q[i-1],s.q[i];k=(z-s.l[i-1])/((s.l[i]-s.l[i-1])or 1)
        while a==b:i+=1;a,b=s.q[i-1],s.q[i]
        return a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
    def svg(s):
        n=int(s.l[-1]/(s.w*.95));o='';r=[[],[]]
        for i in range(n+1):
            x,y,a=s.at(i/n);c,d=math.cos(math.radians(a+90)),math.sin(math.radians(a+90));h=s.w*.8;o+=f'M{x-c*h:.1f} {y-d*h:.1f}L{x+c*h:.1f} {y+d*h:.1f}'
        for i in range(n*2+1):
            x,y,a=s.at(i/n/2);c,d=math.cos(math.radians(a+90)),math.sin(math.radians(a+90));h=s.w*.48
            for m,e in((0,-1),(1,1)): r[m].append(f'{x+e*c*h:.1f} {y+e*d*h:.1f}')
        return L(o,'#6b3f27',s.w*.3)+''.join(L('M'+'L'.join(v),'#fff0dc',s.w*.2) for v in r)
def station(x,y,s,name):
    b=P('M-112 2H112L102 18H-102Z','#d9b08c')+R(-112,-6,224,10,'#fff0dc',3)+R(34,-166,20,40,'#f0dcc4')+R(30,-172,28,9,'#8f3413',2)+R(-76,-88,152,84,'#fff6e6')+P('M30-88H76V-4H30Z','#f0dcc4')
    b+=P('M-96-82-66-146H66L96-82Z','#b8431c')+P('M-96-82-66-146H-20L-34-82Z','#d2572a')+R(-98,-86,196,9,'#8f3413',4)
    b+=P('M-14-4V-44C-14-62 14-62 14-44V-4Z','#5f3722')+C(8,-26,2.6,'#ffcf6b')
    for X in(-48,48): b+=P(f'M{X-15}-22V-46C{X-15}-62 {X+15}-62 {X+15}-46V-22Z','#ffcf6b')+L(f'M{X}-57V-22M{X-15}-40H{X+15}','#8f3413',3)
    t,_=text(name,0,-104,27,'#fff6e6',700,'middle')
    return G(x,y,s,b+R(-62,-133,124,42,'#0f4a4b',7)+t)
wheel=lambda x,r=10:C(x,-r,r,'#0e3034')+C(x,-r,r*.42,'#ffc7a0')
paper=lambda x,y,n,w=74:''.join(R(x-w/2+(3 if i%2 else -1),y-7*(i+1),w,6,'#fff6e6' if i%2 else '#f4dfc6',2) for i in range(n))
def wagon(c1,c2,load): return load+P('M-54-48H54L48-14H-48Z',c1)+R(-57,-52,114,9,c2,3)+L('M-24-42V-18M0-42V-18M24-42V-18',c2,3)+wheel(-30)+wheel(30)
def loco():
    b=P('M-92-12V-66C-92-76-86-80-78-80H22C58-80 90-50 96-12Z','#ff8548')+P('M-92-30H91C94-24 95-18 96-12H-92Z','#e8643a')+R(-92,-37,182,7,'#fff6e6')
    b+=P('M26-72C54-70 74-54 84-40H38C30-40 26-46 26-52Z','#0e3034')+P('M34-65C50-62 62-54 69-47H44Z','#2f7a6d')+''.join(R(X,-68,22,20,'#0e3034',4) for X in(-80,-52,-24))+R(-60,-87,56,8,'#8f3413',3)+C(88,-24,5,'#ffe08a')
    return b+''.join(wheel(X) for X in(-70,-42,32,60))
def shed():
    b=R(-128,-6,256,14,'#d9b08c',4)+P('M-104-4V-92L0-148 104-92V-4Z','#d2572a')+P('M0-148 104-92V-4H82V-80L0-124Z','#b8431c')+L('M-116-88 0-150 116-88','#8f3413',13)+R(-80,-84,160,80,'#3a2219',3)
    b+=R(50,-70,24,66,'#7a4a2e')+''.join(R(53,Y,18,12,'#ffc7a0',2) for Y in(-64,-44,-24))+L('M-64-6V-70H28M-40-6V-70','#ffcf6b',7)+L('M2-68V-56','#fff6e6',3)
    b+=G(2,-4,.62,wagon('#8fa39c','#5f7871',paper(0,-50,4)))
    w='M-5-22C-18-18-20-2-8 5V30C-8 39 8 39 8 30V5C20-2 18-18 5-22V-8H-5Z'
    return b+G(0,-108,.62,P(w,'#fff6e6'),38)
crate=lambda x,y,s=24:R(x,y-s,s,s,'#e0b183',2)+L(f'M{x+s/2} {y-s}V{y}','#b98556',3)
ball=G(0,-60,1,P('M-28 10-34-10-18-30 4-34 28-22 34 0 24 14Z','#e9dcc8')+P('M-18-30 4-34-4-12Z','#fff6e6')+P('M4-34 28-22 12-6-4-12Z','#d8c6ad')+P('M-34-10-18-30-4-12-14 4Z','#f7ecdb')+P('M-4-12 12-6 4 12-14 4Z','#fff6e6')+P('M12-6 34 0 24 14 4 12Z','#c9b597'))
def barrier(): return L('M-30 0-20-34M-10 0-20-34M30 0 20-34M10 0 20-34','#8f3413',6)+R(-44,-52,88,24,'#fff6e6',4)+''.join(P(f'M{X}-52H{X+13}L{X+1}-28H{X-12}Z','#e0372a') for X in(-30,-4,22))
def signal(c): 
    on={'g':('#5b3434','#5fe0a0'),'r':('#ff5a45','#31534b')}[c]
    return R(-4,-70,8,70,'#0e3034')+R(-14,-118,28,56,'#0e3034',7)+C(0,-103,8.5,on[0])+C(0,-78,8.5,on[1])+R(-13,-5,26,7,'#0e3034',3)
def label(x,y,a,b,s=1):
    t1,w1=text(a,20,36,32,'#b0431d');t2,w2=text(b,20,62,20,'#0e3034',500);w=max(w1,w2)+54
    return G(x,y,s,R(22,70,8,36,'#7a4a2e')+R(w-58,70,8,36,'#7a4a2e')+f'<path d="M0 0H{w-18:.0f}L{w:.0f} 39 {w-18:.0f} 78H0Z" fill="#e6c3a3"/><path d="M0 0H{w-18:.0f}L{w-1:.0f} 37 {w-18:.0f} 73H0Z" fill="#fff6e6"/>'+t1+t2)
def on(t,u,s,b): x,y,a=t.at(u);return G(x,y+t.w*.18,s,b,a)
def save(name,w,h,title,body):
    open(OUT+name,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img"><title>{title}</title><defs><linearGradient id="s" x2="0" y2="1"><stop stop-color="#ffc7a0"/><stop offset=".5" stop-color="#fff0dc"/></linearGradient><linearGradient id="h" x2="0" y2="1"><stop stop-color="#2f7a6d"/><stop offset="1" stop-color="#4d9a82"/></linearGradient></defs><rect width="{w}" height="{h}" fill="url(#s)"/>{body}</svg>')
ALT='Proof A sends a train of reachability knowledge straight to Proof B, repairable lemmas through a workshop, and unusable lemmas to a dead end'
# ---- figure
a=Track([(232,372),(420,268),(720,250),(985,322)],22);b=Track([(236,402),(350,452),(430,520),(590,520),(800,520),(900,470),(1012,366)],22);c=Track([(168,416),(176,560),(330,668),(640,668)],22)
save('fig/IPR.svg',1200,760,ALT,C(930,104,58,'#fff6e6')+P('M0 196C200 120 420 200 640 150S1000 110 1200 176V760H0Z','#e9a890')+''.join(tree(x,y,s,FAR) for x,y,s in[(40,262,.8),(330,236,.6),(420,232,.75),(560,224,.6),(820,214,.65),(1150,224,.8)])+P('M0 258C240 214 460 246 700 222S1040 206 1200 232V760H0Z','url(#h)')
 +''.join(tree(x,y,s) for x,y,s in[(44,330,.8),(292,290,.62),(1166,300,.75),(960,268,.6)])+b.svg()+c.svg()+a.svg()+station(140,396,1.12,'Proof A')+station(1068,344,1.12,'Proof B')
 +L('M{:.0f} {:.0f}L{:.0f} {:.0f}'.format(a.at(.45)[0],a.at(.45)[1]-16,a.at(.5)[0],a.at(.5)[1]-16),'#0e3034',6)+on(a,.395,.92,wagon('#0f4a4b','#ffc7a0',paper(0,-50,9)))+on(a,.585,.92,loco())+G(935,296,.8,signal('g'))+G(590,534,1.16,shed()+crate(-160,2)+crate(-134,2)+crate(-147,-22))
 +G(158,612,.8,signal('r'))+on(c,.8,1,wagon('#8fa39c','#5f7871',ball))+G(672,684,1.05,barrier())+label(470,62,'Reuse','Reachability knowledge')+label(846,500,'Adapt','Repairable lemmas')+label(770,618,'Discard','Unusable lemmas')
 +''.join(tree(x,y,s) for x,y,s in[(52,560,.9),(420,628,.6),(300,742,.72),(1136,520,.95),(1150,716,1.1),(96,736,.9)]))
# ---- cover, no small labels
a=Track([(142,196),(240,132),(380,124),(500,152)],12);b=Track([(146,212),(220,232),(250,246),(330,246),(420,246),(470,222),(508,176)],12);c=Track([(96,222),(104,262),(150,284),(238,284)],12)
save('cover/IPR.svg',640,300,ALT,C(470,50,30,'#fff6e6')+P('M0 106C120 70 240 108 350 84S540 62 640 92V300H0Z','#e9a890')+''.join(tree(x,y,s,FAR) for x,y,s in[(190,128,.4),(250,122,.5),(430,112,.42),(620,118,.5)])+P('M0 136C130 112 250 128 380 116S560 108 640 122V300H0Z','url(#h)')+tree(28,168,.45)+tree(618,158,.42)
 +b.svg()+c.svg()+a.svg()+station(88,212,.74,'Proof A')+station(556,172,.74,'Proof B')+on(a,.375,.6,wagon('#0f4a4b','#ffc7a0',paper(0,-50,8)))+on(a,.645,.6,loco())+G(330,254,.66,shed())+on(c,.74,.5,wagon('#8fa39c','#5f7871',ball))+G(256,292,.5,barrier())+tree(30,284,.6)+tree(470,284,.55)+tree(600,276,.8))
