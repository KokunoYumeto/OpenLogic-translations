# fullq.py: his paragraphs with the four translations under them, for every paragraph that in some language no reader has compared with his English -> full/Q1..Q4/NNN.md and full/entries.json.
# HIS: long formulas as «n». Under it bn, gu, jv, mr: «n» = his n-th formula, unchanged; a formula written out differs from his; "=" : compared already. KNOWN: what our list says about his English there.
# Fork 2, Claude Opus 5.6 at effort max, 22 Dec 2026
import re,sys,json,collections,glob,os
sys.stdout.reconfigure(encoding='utf-8'); LA=('bn','gu','jv','mr'); SZ=int(sys.argv[1]) if len(sys.argv)>1 else 46000
MA=re.compile(r'\\\[.*?\\\]|(?<!\\)\$(?:[^$\\]|\\.)*?\$|\\begin\{(align\*?|equation\*?|multline\*?|gather\*?|prooftree|tikzpicture|oltableau)\}.*?\\end\{\1\}',re.S)
F=collections.defaultdict(list)
for i,loc,f,k,p,ln in json.load(open('errata_map.json',encoding='utf-8')): F[(p,ln)].append(re.sub(r'\s+',' ',f)[:200])
Q={}; seen={}
for l in LA:
    P=json.load(open('read_%s/para.json'%l,encoding='utf-8'))['pairs']; Q[l]={(q['path'],q['len']):q for q in P}; ix=collections.defaultdict(list); S=seen[l]=set()
    for q in P: ix[q['path']].append(q)
    def add(p,n):
        for q in ix.get(p.replace('content/',''),[]):
            if q['len']-1<=n<=q['len2']+1: S.add((q['path'],q['len']))
    for x in json.load(open('read_%s/items.json'%l,encoding='utf-8')):
        if x.get('line_en'): add(x['path'],x['line_en'])
    for f in glob.glob('read_%s/list_*.md'%l)+glob.glob('read_%s/part_*.md'%l)+glob.glob('read_%s/length.md'%l)+glob.glob('read_%s/MARKUP.md'%l)+glob.glob('cross_%s/cross_*.md'%({'bn':'bngu','gu':'bngu'}.get(l,l))):
        for m in re.finditer(r'((?:[\w\-]+/)+[\w\-]+\.tex)[^\n\d]{0,14}(\d+)',open(f,encoding='utf-8',errors='replace').read()): add(m.group(1),int(m.group(2)))
K=sorted(set().union(*[Q[l].keys() for l in LA])); E={}; T=[]; n=0; ct=collections.Counter()
for k in K:
    base=next(Q[l][k] for l in LA if k in Q[l])
    if base['we']<4: ct['short']+=1; continue
    if not re.search(r'[A-Za-z]{2,}',re.sub(r'\\(?:olfileid|ollabel|label|olimport\*?|begin|end|input|tagprob|tagendprob|olphoto|usepackage|documentclass|olsetchapter)\*?(?:\[[^\]]*\])*(?:\{[^{}]*\})*|\\[A-Za-z]+',' ',MA.sub(' ',base['en']))): ct['commands']+=1; continue
    if all(k in seen[l] or k not in Q[l] for l in LA): ct['done']+=1; continue
    n+=1; fm=[]
    def e(m):
        fm.append(re.sub(r'\s+','',m.group(0))); s=re.sub(r'\s+',' ',m.group(0)); return s if len(s)<=44 else '«%d»'%len(fm)
    his=re.sub(r'\s+',' ',MA.sub(e,base['en'])).strip()
    def r(m):
        f=re.sub(r'\s+','',m.group(0)); return '«%d»'%(fm.index(f)+1) if f in fm else re.sub(r'\s+',' ',m.group(0))
    s='[%d]\n'%n+''.join('KNOWN: %s\n'%x for x in F.get(k,[])[:2])+'HIS: '+his+'\n'
    for l in LA:
        if k not in Q[l]: s+=l+': (no paragraph of its own; see the file)\n'
        elif k in seen[l]: s+=l+': =\n'; ct['= '+l]+=1
        else: s+=l+': '+re.sub(r'\s+',' ',MA.sub(r,Q[l][k]['tr'])).strip()+'\n'; ct[l]+=1
    E[n]={'path':k[0],'en':k[1],'f':fm,**{l:Q[l][k]['ltr'] for l in LA if k in Q[l]}}; T.append((k[0],n,s))
tot=sum(len(t[2]) for t in T); lim=tot/4; os.makedirs('full',exist_ok=True)
for f in glob.glob('full/Q*/*.md'): os.remove(f)
q=1; acc=0; part=0; buf=''; cur=None; I=collections.Counter()
def out():
    global buf,part
    if buf.strip(): part+=1; os.makedirs('full/Q%d'%q,exist_ok=True); open('full/Q%d/%03d.md'%(q,part),'w',encoding='utf-8',newline='\n').write(buf); I[q]+=1
    buf=''
for p,m,s in T:
    if acc>=lim*q and cur!=p and q<4: out(); q+=1; cur=None
    if len(buf)+len(s)>SZ: out(); cur=None
    if cur!=p: buf+='\n## %s\n'%p; cur=p
    buf+=s; acc+=len(s); E[m]['q']=q; E[m]['part']=part+1
out(); json.dump(E,open('full/entries.json','w',encoding='utf-8'),ensure_ascii=False); print('entries',n,'characters',tot,dict(I),dict(ct))
for a in range(1,5):
    z=[E[m] for m in E if E[m]['q']==a]; print('Q%d'%a,len(z),'entries, parts',min(x['part'] for x in z),'-',max(x['part'] for x in z),'|',z[0]['path'],'…',z[-1]['path'])
