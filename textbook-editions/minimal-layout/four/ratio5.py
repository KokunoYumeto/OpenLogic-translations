r"""ratio5.py <l>: paragraphs of the translation (fork2/work/<l>/content) that hold more, or less, than Richard's paragraph (0c87d6b9).
Aligns the paragraphs of each file by their formulas, tokens and commands; for each pair: extra or missing formulas, tokens, references, emphases;
length against a fit on the whole edition (his letters, number of "iff", formulas); number of sentences. Writes read_<l>/para.json.
Fork 2, Claude Opus 5.6 at effort max, 21 Dec 2026"""
import re,sys,os,json,collections,difflib,math
l=sys.argv[1]; R='F:/olp_lang_20261220/'; E=R+'src0c87/OpenLogicProject-OpenLogic-0c87d6b/content/'; T=R+(sys.argv[2] if len(sys.argv)>2 else 'fork2/work/%s/content/'%l)
rd=lambda p:open(p,encoding='utf-8-sig').read().replace('\r\n','\n')
def paras(t):
    i=t.find('\\begin{document}'); off=t.count('\n',0,i+16)+1 if i>=0 else 1; t=t[i+16:] if i>=0 else t
    L=t.split('\n'); o=[]; cur=[]; st=0
    for k,x in enumerate(L):
        if not x.strip():
            if cur: o.append((off+st,'\n'.join(cur),off+k-1)); cur=[]
            continue
        y=re.sub(r'(?<!\\)%.*','',x)
        if not y.strip(): continue
        if not cur: st=k
        cur.append(y)
    if cur: o.append((off+st,'\n'.join(cur),off+len(L)-1))
    return o
MATH=re.compile(r'\\\[.*?\\\]|(?<!\\)\$(?:[^$\\]|\\.)*?\$|\\begin\{(align\*?|equation\*?|multline\*?|gather\*?|eqnarray\*?)\}.*?\\end\{\1\}',re.S)
BIG=re.compile(r'\\begin\{(prooftree|oltableau|tikzpicture|array|tabular|figure|forest)\}.*?\\end\{\1\}',re.S)
TOK=re.compile(r'(?:!!\^?a?|\\(?:printtoken|usetoken)\{[^}]*\})\{([^}]*)\}'); REF=re.compile(r'\\(?:olref|Olref|zcref|cite\w*|ollabel|label)(?:\[[^\]]*\])*\{[^}]*\}')
def nm(s): s=re.sub(r'\\(?:text|intertext|textrm|mbox)\s*\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}','',s); return re.sub(r'\\[,;:!]|\\quad|\\qquad|[\s~]+','',s).strip('$').rstrip('.,;:')
def an(p):
    c=collections.Counter()
    for m in MATH.finditer(p): c['$'+nm(m.group(0))]+=1
    q=MATH.sub(' ',p); 
    for x in TOK.findall(q): c['T:'+x]+=1
    for x in REF.findall(q): c[re.sub(r'\s+','',x)]+=1
    c['emph']=len(re.findall(r'\\emph\b',q)); return +c
NB=r'\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}'
CODE=re.compile(r'(?m)^[ \t]*\\(?:node|draw|path|end\{tikz|begin\{tikz|coordinate|clip|fill)\b[^\n]*(?:\n(?![ \t]*\\)[^\n]*)*|\\tag(?:refs|endorsed)'+NB)
def words(p):
    p=CODE.sub(' ',p); p=BIG.sub(' ',p); p=MATH.sub(' ',p); p=TOK.sub('xxxxxx',p); p=REF.sub(' ',p); p=re.sub(r'\\(?:begin|end|olfileid|href|url|includegraphics|input|olimport\*?|iftag|item\[)\*?(?:\[[^\]]*\])*(?:\{[^{}]*\})?',' ',p); p=re.sub(r'\\[A-Za-z@]+\*?',' ',p); return len(re.sub(r'[^\w]+','',p))
def sents(p):
    p=CODE.sub(' ',p); p=BIG.sub(' ',p); p=MATH.sub(' m9m ',p); p=REF.sub(' r9r ',p); p=re.sub(r'\\[A-Za-z]+\*?','',p); p=re.sub(r'\b(?:e\.g|i\.e|cf|etc|resp|vs|St|Dr|viz|no|p|pp|ch|c\.e|w\.r\.t|Fig|इ|उदा)\.','x',p); p=re.sub(r'\b[A-Z]\.','x',p); p=re.sub(r'(\d)\.(\d)',r'\1\2',p); p=re.sub(r"[’'\"”)\]}~]+",'',p); p=re.sub(r'\s+([।.?!])',r'\1',p)
    return len(re.findall(r'[।.?!](?=\s|$)',p))
prs=[]; ex=[]
for d,_,fs in os.walk(E):
    for f in fs:
        if not f.endswith('.tex'): continue
        p=os.path.relpath(os.path.join(d,f),E).replace('\\','/'); a,b=paras(rd(E+p)),paras(rd(T+p)); n,m=len(a),len(b); A=[an(x[1]) for x in a]; B=[an(x[1]) for x in b]
        if n==m: pairs=[(i,i) for i in range(n)]
        else:
            def s(i,j):
                k=sum((A[i]&B[j]).values()); u=sum((A[i]|B[j]).values()); return (k/u if u else .5)+.2*min(len(a[i][1]),len(b[j][1]))/max(len(a[i][1]),len(b[j][1]))
            S=[[0]*(m+1) for _ in range(n+1)]
            for i in range(n-1,-1,-1):
                for j in range(m-1,-1,-1): S[i][j]=max(S[i+1][j+1]+s(i,j),S[i+1][j],S[i][j+1])
            i=j=0; pairs=[]
            while i<n or j<m:
                if i<n and j<m and S[i][j]==S[i+1][j+1]+s(i,j): pairs.append((i,j)); i+=1; j+=1
                elif j<m and (i==n or S[i][j]==S[i][j+1]): pairs.append((None,j)); j+=1
                else: pairs.append((i,None)); i+=1
        for i,j in pairs:
            if i is None or j is None: ex.append({'path':p,'en':a[i] if i is not None else None,'tr':b[j] if j is not None else None}); continue
            x,y=a[i][1],b[j][1]; prs.append({'path':p,'len':a[i][0],'len2':a[i][2],'ltr':b[j][0],'en':x,'tr':y,'we':words(x),'wt':words(y),'iff':len(re.findall(r'\biff\b',x)),'nm':len(MATH.findall(x)),'se':sents(x),'st':sents(y),'plus':dict(B[j]-A[i]),'minus':dict(A[i]-B[j])})
# least squares: wt = a*we + b*iff + c*nm
def fit(D):
    M=[[0.0]*4 for _ in range(3)]
    for r in D:
        v=(r['we'],r['iff'],r['nm']); w=1/(r['we']+20)
        for i in range(3):
            for j in range(3): M[i][j]+=w*v[i]*v[j]
            M[i][3]+=w*v[i]*r['wt']
    for i in range(3):
        k=max(range(i,3),key=lambda q:abs(M[q][i])); M[i],M[k]=M[k],M[i]
        for q in range(3):
            if q!=i: h=M[q][i]/M[i][i]; M[q]=[x-h*y for x,y in zip(M[q],M[i])]
    return [M[i][3]/M[i][i] for i in range(3)]
D=[r for r in prs if r['we']>=40]
for _ in range(3):
    c=fit(D); 
    for r in prs: r['fit']=c[0]*r['we']+c[1]*r['iff']+c[2]*r['nm']; r['res']=r['wt']-r['fit']; r['z']=r['res']/math.sqrt(r['fit']+15)
    z=sorted(r['z'] for r in prs if r['we']>=40); md=z[len(z)//2]; mad=sorted(abs(x-md) for x in z)[len(z)//2]*1.48; D=[r for r in prs if r['we']>=40 and abs(r['z']-md)<2.5*mad]
for r in prs: r['z']=(r['z']-md)/mad
print(l,'pairs',len(prs),'unpaired',len(ex),'coef',[round(x,2) for x in c],'sd %.2f'%mad)
cs=collections.Counter()
for r in prs:
    k=[]
    if r['z']>2.6 and r['we']>=25: k.append('long')
    if r['z']<-2.6 and r['we']>=25: k.append('short')
    if r['st']-r['se']>=1 and r['z']>1.0: k.append('sent+')
    if r['se']-r['st']>=1 and r['z']<-1.0: k.append('sent-')
    if r['plus']: k.append('plus')
    if r['minus']: k.append('minus')
    r['flags']=k
    for x in k: cs[x]+=1
print('  ',dict(cs))
json.dump({'pairs':prs,'unpaired':ex},open(R+'fork2/read_%s/para.json'%l,'w',encoding='utf-8'),ensure_ascii=False)
