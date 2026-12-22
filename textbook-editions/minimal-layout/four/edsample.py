# edsample.py <seed> <n> [language] : random corrections of the side-by-side reading with his English and the paragraph as it stands. Fork 2, Claude Opus 5.6 at effort max, 22 Dec 2026
import re,sys,glob,random,json,collections
sys.stdout.reconfigure(encoding='utf-8'); seed,n=int(sys.argv[1]),int(sys.argv[2]); lg=sys.argv[3] if len(sys.argv)>3 else ''
L={}
for f in glob.glob('full/Q*/*.md'):
    for b in re.split(r'(?m)^\[(?=\d+\]$)',open(f,encoding='utf-8').read())[1:]:
        k,_,t=b.partition(']\n'); L[k]=t
X=[]
for f in sorted(glob.glob('full/EDITS/*.txt')):
    for b in re.split(r'(?m)^@@ ',open(f,encoding='utf-8').read())[1:]:
        h,_,t=b.partition('\n'); m=re.match(r'\s*(\d+)\s+(bn|gu|jv|mr)\s*\|\s*(\w+)\s*\|\s*(.*)',h)
        if m and (not lg or m.group(2)==lg): X.append((m.groups(),re.findall(r'<<<<\n(.*?)\n====\n(.*?)\n?>>>>',t,re.S)))
random.Random(seed).shuffle(X); print('corrections',len(X))
for (k,l,kind,why),P in X[:n]:
    t=L[k]; his=re.search(r'^HIS: (.*)$',t,re.M).group(1); cur=re.search(r'^%s: (.*)$'%l,t,re.M); cur=cur.group(1) if cur else ''
    i=cur.find(P[0][0].strip()[:25]); print('[%s %s] %s: %s'%(k,l,kind,why)); print('  HIS',his if len(his)<520 else his[:520]+'…'); print('  NOW',cur[max(0,i-60):i+220] if i>=0 else cur[:260]); 
    for a,b in P: print('   -',re.sub(r'\s+',' ',a)[:300]); print('   +',re.sub(r'\s+',' ',b)[:300])
