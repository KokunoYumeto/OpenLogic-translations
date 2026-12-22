r"""cross5.py <out folder> <lang> [lang ...] : one list for one reader. For every English paragraph where another language's reader found our own words or a lost
piece (decisions_99.txt), or where markup4.py counts a difference: Richard's paragraph once, then the paragraph of every language that has not been looked at there.
Notes that concern only one language's spelling, or only quotation marks or emphasis (markup4.py finds those in every language), are left out.
Fork 2, Claude Opus 5.6 at effort max, 22 Dec 2026"""
import re,json,sys,collections,os
sys.stdout.reconfigure(encoding='utf-8')
R='F:/olp_lang_20261220/fork2/'; OUT=sys.argv[1]; T=sys.argv[2:]; SRC=[l for l in ('bn','gu','jv','mr') if os.path.exists(R+'read_%s/decisions_99.txt'%l)]
P={l:json.load(open(R+'read_%s/para.json'%l,encoding='utf-8'))['pairs'] for l in set(SRC)|set(T)}
byp={l:collections.defaultdict(list) for l in P}
for l in P:
    for r in P[l]: byp[l][r['path']].append(r)
def toks(s): return collections.Counter(re.findall(r'\\[A-Za-z]+|[^\s\\{}$.,;:()\[\]]{2,}',s))
SKIP=re.compile(r'emph|italic|roman|quotation mark|misspel|krama|vowel sign|comment head|label|token|heading|dots|textsc|\\em\b|\{\\em|ngoko|wrong|document class|compound word|reference key|bracket|footnote mark|without \\|paragraph break|runs on|table of main|on two lines',re.I)
ABB=re.compile(r'(?:\b(?:e\.g|i\.e|cf|etc|vs|resp|Prop|Def|Thm|Lem|Fig|Sect?|Ch|p|pp|no|ed|eds|[A-Z])|\d)\.$')
def sents(t):
    out=[]; cur=''
    for x in re.split(r'((?<=[.?!।:])(?:\'\'|\)|\})*\s+)',t):
        if re.fullmatch(r'(?:\'\'|\)|\})*\s+',x) :
            cur+=x
            if not ABB.search(cur.rstrip().rstrip("')}")) : out.append(cur); cur=''
        else: cur+=x
    if cur.strip(): out.append(cur)
    elif cur and out: out[-1]+=cur
    return out
W=collections.defaultdict(set)   # paragraph -> English sentence numbers concerned; None = whole paragraph
K=collections.defaultdict(lambda:collections.defaultdict(list)); drop=collections.Counter()
for l in SRC:
    t=open(R+'read_%s/decisions_99.txt'%l,encoding='utf-8').read()
    for it in re.split(r'(?m)^@@ ',t)[1:]:
        m=re.match(r'(\S+)\s+(\S+)\s+(\S+)\s*\|\s*(.*)',it.split('\n',1)[0])
        if not m or m.group(2)!='changed': continue
        p,note=m.group(3),m.group(4)
        parts=[x.strip() for x in note.split(';') if x.strip() and not SKIP.search(x)]
        if not parts: drop[l]+=1; continue
        if not p.endswith('.tex'): p+='.tex'
        for b in re.findall(r'<<<<\n(.*?)\n?====\n(.*?)\n?>>>>',it,re.S):
            if b[0].count('``')!=b[1].count('``') and len(parts)<len(note.split(';')) and toks(b[0])==toks(b[1]): continue
            x=toks(b[1] if b[1].strip() else b[0]); n=sum(x.values()) or 1; best=None
            for r in byp[l][p]:
                s=sum((x&toks(r['tr'])).values())/n
                if best is None or s>best[0]+1e-9: best=(s,r['len'])
            if best and best[0]>=0.45:
                r=next(r for r in byp[l][p] if r['len']==best[1]); a,c=sents(r['en']),sents(r['tr'])
                if len(a)==len(c) and len(a)>3:
                    z=max(range(len(c)),key=lambda i:sum((x&toks(c[i])).values())); hit=[i for i in range(len(c)) if sum((x&toks(c[i])).values())>=0.6*sum(toks(c[i]).values()) and sum(toks(c[i]).values())>2] or [z]
                    W[p,best[1]].update(hit if len(hit)<=4 else [None])
                else: W[p,best[1]].add(None)
                K[p,best[1]][l]+=[y for y in parts if y not in K[p,best[1]][l]]
M=collections.defaultdict(dict)
for l in T:
    f=R+'read_%s/MARKUP.md'%l
    if os.path.exists(f):
        for m in re.finditer(r'(?m)^### (\S+):(\d+) \(here line \d+\) \| (.*)$',open(f,encoding='utf-8').read()): M[m.group(1),int(m.group(2))][l]=m.group(3)
PIC=re.compile(r'\\begin\{(tikzpicture|prooftree|oltableau|tableau|tabular|array|align\*?|derivation|fitch|center|lstlisting|gather\*?|multline\*?)\}.*?\\end\{\1\}|\\\[.*?\\\]|\\(?:Axiom|AxiomC|UnaryInf|UnaryInfC|BinaryInf|BinaryInfC|TrinaryInfC?|RightLabel|LeftLabel|DisplayProof|draw|path|node|spheresystem|propositionintersect|proposition|tikzset|ollabel)[^\n]*',re.S)
norm=lambda x:re.sub(r'\s+','',re.sub(r'\\text(?:rm|it)?\{[^}]*\}','',x))
def short(ts):
    """displays, pictures and derivations that are the same in every text of the entry become [same]"""
    have=[set(norm(m.group(0)) for m in PIC.finditer(t)) for t in ts]; com=set.intersection(*have) if have else set()
    return [re.sub(r'(?:\s*\[same\]\s*){2,}',' [same]\n',PIC.sub(lambda m:'[same]' if norm(m.group(0)) in com and len(m.group(0))>25 else m.group(0),t)) for t in ts]
_m=open(R+'markup4.py',encoding='utf-8').read(); exec(_m[_m.index('def nocom'):_m.index('o=[]; K=')])
def where(p,q,l):
    r=[r for r in byp[l][p] if r['len']==q]
    if not r: return {None}
    a,c=sents(r[0]['en']),sents(r[0]['tr'])
    if len(a)!=len(c) or len(a)<4: return {None}
    d={i for i in range(len(a)) if any(sig(a[i])[k]!=sig(c[i])[k] for k in set(sig(a[i]))|set(sig(c[i])))}
    return d if d and len(d)<=4 else {None}
o=[]; per=collections.Counter()
for k in sorted(set(K)|set(M)):
    p,q=k; who=[l for l in T if (l not in K.get(k,{}) and k in K) or l in M.get(k,{})]
    if not who: continue
    en=next(r['en'] for l in P for r in byp[l][p] if r['len']==q); s='### %d. %s:%d\n'%(len(o)+1,p,q)
    for l,n in K.get(k,{}).items(): s+='FOUND IN %s: %s\n'%(l,' / '.join(n))
    for l,n in M.get(k,{}).items():
        if l in T: s+='COUNTS IN %s: %s\n'%(l,n)
    a=sents(en); w=W.get(k,set())
    for l in M.get(k,{}):
        if l in who: w=w|where(p,q,l)
    cut=None if (None in w or not w) else (max(0,min(w)-1),max(w)+2)
    if cut and cut[1]-cut[0]>=len(a): cut=None
    s+='HIS%s:\n'%(' (sentences %d-%d of %d)'%(cut[0]+1,min(cut[1],len(a)),len(a)) if cut else ''); E1=(''.join(a[cut[0]:cut[1]]) if cut else en); L=[]
    for l in who:
        r=[r for r in byp[l][p] if r['len']==q]; per[l]+=1
        t=r[0]['tr'] if r else '(not paired: look in the file)'; c=sents(t); d=len(c)-len(a)
        if cut and r: t=''.join(c[max(0,cut[0]+min(d,0)):cut[1]+max(d,0)])
        L.append(('%s (paragraph at line %s):\n'%(l.upper(),r[0]['ltr'] if r else '?'),t))
    Z=short([E1]+[t for _,t in L]); s+=Z[0].strip('\n')+'\n'+''.join(h+z.strip('\n')+'\n' for (h,_),z in zip(L,Z[1:]))
    o.append(s)
os.makedirs(OUT,exist_ok=True); s='\n'.join(o); parts=[]; cur=''
for x in o:
    if len(cur)+len(x)>42000: parts.append(cur); cur=''
    cur+=x+'\n'
parts.append(cur)
for i,x in enumerate(parts,1): open('%s/cross_%02d.md'%(OUT,i),'w',encoding='utf-8',newline='\n').write(x)
print('entries',len(o),'characters',len(s),'files',len(parts),'per language',dict(per),'notes left out',dict(drop))
