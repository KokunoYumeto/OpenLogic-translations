# pairs.py OLD.json NEW.json OLDDIR NEWDIR OUT.json : pairs every page of the new build with the page of the old one that holds the same text, and lists the differences of wording
# Words are compared as letters and figures only (NFKC, no hyphens, broken words joined), so that another encoding of a symbol is no difference of wording. Claude Opus 5.6 at effort max, 27 December 2026
import json,sys,fitz,difflib,re,collections,unicodedata,bisect
from concurrent.futures import ProcessPoolExecutor
MAP=str.maketrans({'ϕ':'φ','ϵ':'ε','ϑ':'θ','ϱ':'ρ','ς':'σ'})
def words(p,top=.075):
    h=p.rect.height; W=[w[4] for w in p.get_text('words') if h*top<w[1]<h*.955]; out=[]; carry=''
    for w in W:
        w=unicodedata.normalize('NFKC',w).translate(MAP); hy=w.endswith(('-','\u2010','\u00ad')) and len(w)>2; t=re.sub(r"[^0-9A-Za-z\u00c0-\u024f\u0370-\u03ff]",'',w)
        if carry: t=carry+t; carry=''
        if hy and t: carry=t; continue
        if t: out.append(t)
    if carry: out.append(carry)
    return out
def book(a):
    f,OD,ND=a; o,n=fitz.open(OD+'/'+f),fitz.open(ND+'/'+f); top=.142 if 'complete' in f else .075; O=[words(p,top) for p in o]; N=[words(p,top) for p in n]
    ow=[(w,i) for i,x in enumerate(O) for w in x]; nw=[(w,i) for i,x in enumerate(N) for w in x]
    def grams(L,k=6):
        c=collections.Counter(); pos={}
        for i in range(len(L)-k+1):
            g=tuple(x[0] for x in L[i:i+k]); c[g]+=1; pos[g]=i
        return {g:i for g,i in pos.items() if c[g]==1}
    A,B=grams(ow),grams(nw); an=sorted((B[g],A[g]) for g in B if g in A); tails=[]; idx=[]; prev=[-1]*len(an)
    for k,(b,a_) in enumerate(an):
        j=bisect.bisect_left(tails,a_)
        if j==len(tails): tails.append(a_); idx.append(k)
        else: tails[j]=a_; idx[j]=k
        prev[k]=idx[j-1] if j else -1
    ch=[]; k=idx[-1] if idx else -1
    while k>=0: ch.append(an[k]); k=prev[k]
    ch.reverse(); share=collections.defaultdict(collections.Counter)
    for b,a_ in ch: share[nw[b][1]][ow[a_][1]]+=1
    P={}; last=0
    for i in range(len(N)):
        if share[i]: last=share[i].most_common(1)[0][0]
        elif N[i]:
            s=set(N[i]); c=[(len(s&set(O[j])),-abs(j-last),j) for j in range(max(0,last-3),min(len(O),last+5))]; b=max(c); last=b[2] if b[0]>len(s)*.4 else last
        P[i+1]=(last+1,sum(share[i].values()))
    so,sn=[w for w,_ in ow],[w for w,_ in nw]; D=[]; pa=pb=0
    for b,a_ in ch+[(len(sn),len(so))]:
        if b>pb or a_>pa:
            x,y=so[pa:a_],sn[pb:b]
            if x!=y:
                for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes():
                    if tag!='equal' and ''.join(x[i1:i2])!=''.join(y[j1:j2]): D.append((nw[min(pb+j1,len(nw)-1)][1]+1,' '.join(x[max(0,i1-2):i2+2])[:220],' '.join(y[max(0,j1-2):j2+2])[:220]))
        pa,pb=max(pa,a_+1),max(pb,b+1)
    return f,len(so),len(sn),P,D
if __name__=='__main__':
    jo,jn,OD,ND,out=sys.argv[1:6]; O=json.load(open(jo,encoding='utf-8')); N=json.load(open(jn,encoding='utf-8')); R={}
    with ProcessPoolExecutor(6) as ex:
        for f,a,b,P,D in ex.map(book,[(f,OD,ND) for f in N if f in O]):
            eq=sum(1 for i,e in enumerate(N[f]) if e['pic']==O[f][P[i+1][0]-1]['pic']); R[f]={'words':[a,b],'pairs':P,'diff':D,'equal':eq}
            print('%-28s words %7d %7d | differences of wording %4d | pages %4d %4d, picture equal %4d'%(f,a,b,len(D),len(O[f]),len(N[f]),eq))
    json.dump(R,open(out,'w',encoding='utf-8'),ensure_ascii=False)
