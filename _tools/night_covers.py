"""Night versions of every cover and of the IPR figure. Run again after changing a day picture."""
import re,glob,os,random
A=__file__.rsplit('/_tools/',1)[0]+'/assets/trail/'
SKY={'#ffc7a0':('#18244a','#50688f'),'#bfe0d2':('#274a70','#8fb3bf'),'#f3a98c':('#2a2450','#78699a')}
M={'#e9a890':'#3d4470','#2f7a6d':'#123f4a','#4d9a82':'#1d5a60','#4d7a6e':'#233f5c','#5f9284':'#2c4d6b','#78a894':'#375c7a','#6f9c8e':'#4d7690','#8db5a6':'#5b869e','#a5c8b9':'#6b97ac',
'#17463f':'#0b2733','#1f6559':'#123a47','#358070':'#1d5260','#4a9981':'#2a6a74','#0f4a4b':'#0a2430','#0a3536':'#061a22','#0e3034':'#081a22','#fff6e6':'#f3e4ca','#fff0dc':'#ead8bb','#f4dfc6':'#dcc6a6','#e6c3a3':'#b99878','#e9dcc8':'#cdbfa8','#f0dcc4':'#d3bfa4','#e0cdb4':'#c2ae92','#d9b08c':'#a5826a',
'#8fd0d0':'#3a6a92','#6bb9bd':'#2b557c','#3d8a90':'#1b3d5e','#8aa8a4':'#5a7590','#3b4a4d':'#1f2938','#f2cfa6':'#d9b78e','#e0b183':'#bf9468','#b8431c':'#a33c1c','#d2572a':'#bd4e28','#6b3f27':'#4a3030'}
def night(src,dst):
    n=os.path.basename(src)[:-4]; t=open(src).read(); w,h=map(int,re.search(r'viewBox="0 0 (\d+) (\d+)"',t).groups())
    g=re.search(r'<linearGradient id="s".*?</linearGradient>',t,re.S)[0]; c=re.findall(r'#[0-9a-f]{6}',g); a,b=SKY[c[0]]; g2=g.replace(c[0],'@A').replace(c[1],'@B')
    m=dict(M)
    if n=='HybridCAR': m['#8f3413']='#ff9a63'
    if n=='CitizenScience': m.update({'#2f7a6d':'#2d6a78','#4d9a82':'#3d8490'})
    t=t.replace(g,'@SKY'); t=re.sub(r'#[0-9a-f]{6}',lambda x:m.get(x[0],x[0]),t); r=random.Random(n)
    stars=''.join(f'<circle cx="{r.uniform(8,w-8):.0f}" cy="{r.uniform(6,h*.42):.0f}" r="{r.choice([.9,1.2,1.2,1.8])*w/640:.1f}" fill="#fff" opacity="{r.uniform(.45,.95):.2f}"/>' for _ in range(34))
    t=t.replace('@SKY',g2.replace('@A',a).replace('@B',b)); k='fill="url(#s)"/>'; i=t.index(k)+len(k)
    os.makedirs(os.path.dirname(dst),exist_ok=True); open(dst,'w').write(t[:i]+stars+t[i:])
for f in glob.glob(A+'cover/*.svg'): night(f,A+'cover/night/'+os.path.basename(f))
night(A+'fig/IPR.svg',A+'fig/night/IPR.svg')
