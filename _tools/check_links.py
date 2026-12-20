"""Checks local links, case-sensitively. Usage: python3 _tools/check_links.py _site"""
import os,re,sys
r=sys.argv[1]; have=set()
for d,_,fs in os.walk(r,followlinks=True):
    for f in fs: have.add(os.path.relpath(os.path.join(d,f),r))
bad=set()
for f in [h for h in have if h.endswith('.html')]:
    for u in re.findall(r'(?:href|src|poster)="/([^"#?]*)',open(os.path.join(r,f)).read()):
        if u not in have and (u.rstrip('/')+'/index.html').lstrip('/') not in have: bad.add(u)
print(sorted(h for h in have if h.startswith('proj/'))); print('broken (case-sensitive):',bad or 'none')
sys.exit(1 if bad else 0)
