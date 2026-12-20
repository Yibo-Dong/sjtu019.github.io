"""Draws the CitizenScience cover: a Raffles' banded langur seen through binoculars."""
OUT=__file__.rsplit('/_tools/',1)[0]+'/assets/trail/cover/CitizenScience.svg'
T=['M-4 0C-2-30-3-50-4-64H4C3-50 3-30 6 0Z','M-46-62C-56-84-34-104-20-100-12-124 24-122 28-100 50-102 58-74 42-60 24-50-30-50-46-62Z','M-30-82C-28-96-14-102-4-98 4-112 22-108 22-98 8-96-8-78-30-82Z']
MID=('#17463f','#1f6559','#358070');FAR=('#6f9c8e','#8db5a6','#a5c8b9')
G=lambda x,y,s,b,r=0:f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{b}</g>'
tree=lambda x,y,s,c=MID:G(x,y,s,''.join(f'<path d="{p}" fill="{f}"/>' for p,f in zip(T,c)))
P=lambda d,f:f'<path d="{d}" fill="{f}"/>'
L=lambda d,c,w:f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
E_=lambda x,y,a,b,f,r=0:f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}" transform="rotate({r} {x} {y})"/>'
K,K2,W,SK='#2c2624','#463d39','#f6ebdd','#6d6360'
leaf=lambda x,y,s,r,f='#358070':G(x,y,s,P('M0 0C-14-12-12-34 0-46 12-34 14-12 0 0Z',f)+L('M0-2V-38','#17463f',2),r)
tail=L('M10-6C20 22 2 44 6 74 9 100 22 118 36 112 46 107 43 94 34 95',K,8.5)
body=P('M-27 2C-38-34-27-82-16-92H20C32-82 42-34 31 2Z',K)+P('M-11 0C-17-34-10-64 2-68 14-64 21-34 15 0Z',W)
def leg(m): # long folded leg, white band on the inner thigh
    return G(2,0,1,L('M-16-12C-32-30-40-46-44-52',K,21)+L('M-44-52C-46-34-40-16-32-4',K2,13)+L('M-13-12C-23-24-29-34-33-41',W,6.5)+E_(-35,1,15,6,SK)).replace('scale(1)',f'scale({m} 1)')
legs=leg(1)+leg(-1)
arm1=L('M-20-80C-40-66-46-50-34-34',K,12)+E_(-33,-31,7.5,6.5,SK)
arm2=leaf(50,-98,1,36)+leaf(50,-98,.85,-6,'#4a9981')+L('M22-80C42-70 56-80 50-98',K,12)+E_(49,-101,7.5,7.5,SK)
head=P('M-26-118C-38-113-41-102-33-93-25-85-12-83 2-83S29-85 37-93C45-102 42-113 30-118Z',K2)
head+=P('M-26-116C-30-136-20-148-10-152C-12-158-14-162-18-166-8-165-3-162 0-157 1-163 3-169 8-174 10-167 10-161 9-156 14-160 19-161 24-160 20-156 18-153 17-150 28-144 34-132 30-116 28-98 16-88 2-88S-24-98-26-116Z',K)
head+=P('M-20-120C-20-132-8-135 2-129 12-135 24-132 24-120 24-104 14-92 2-92S-20-104-20-120Z',SK)
for X,r in((-8,-12),(12,12)): head+=E_(X,-117,8.4,8.8,'#e6dace',r)+E_(X,-116.5,5.8,6.2,'#1b1615')+E_(X+1.8,-119,1.7,1.7,'#fff')
head+=E_(2,-101,10,7.2,'#b7aba4')+L('M-.4-104.6V-103.8M4.4-104.6V-103.8','#1b1615',2)+L('M-2.5-98.8C0-96.8 4-96.8 6.5-98.8','#1b1615',1.8)
branch=L('M262 182C340 166 420 180 560 152','#5f3722',13)+L('M472 172C494 156 506 142 512 122','#5f3722',7)
leaves=leaf(512,126,.62,-20)+leaf(512,126,.6,34,'#4a9981')+leaf(492,155,.55,70)+leaf(300,176,.55,-30,'#4a9981')+leaf(318,173,.5,24)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 300" role="img"><title>A Raffles' banded langur eating leaves on a branch, seen through binoculars</title><defs><linearGradient id="s" x2="0" y2="1"><stop stop-color="#bfe0d2"/><stop offset="1" stop-color="#f3faf0"/></linearGradient><linearGradient id="h" x2="0" y2="1"><stop stop-color="#2f7a6d"/><stop offset="1" stop-color="#4d9a82"/></linearGradient><mask id="m"><rect width="640" height="300" fill="#fff"/><circle cx="222" cy="150" r="122"/><circle cx="418" cy="150" r="122"/></mask></defs><rect width="640" height="300" fill="url(#s)"/><circle cx="216" cy="90" r="34" fill="#fff6e6"/>{tree(300,236,.95,FAR)}{tree(520,232,.9,FAR)}<path d="M0 214C160 186 400 222 640 192V300H0Z" fill="url(#h)"/>{tree(140,246,1.05)}{tree(226,268,1.3)}{G(412,171,.78,tail)}{branch}{G(412,171,.78,body+arm1+legs+head+arm2)}{leaves}<rect width="640" height="300" fill="#0f4a4b" mask="url(#m)"/></svg>'''
open(OUT,'w').write(svg)
