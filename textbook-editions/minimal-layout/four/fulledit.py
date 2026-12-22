r"""fulledit.py <edits file>... [--go <languages, e.g. mr or bn,jv>]: the corrections of the side-by-side reading (full/Q*/NNN.md). Without --go it only checks. An edits file holds blocks
@@ <entry number> <bn|gu|jv|mr> | <more|less|meaning|grammar> | <in a few words what differed from his English>
<<<<
old text as shown in the list («n» for a formula is understood; blanks and line breaks may differ)
====
new text («n» as well)
>>>>
with one or more <<<< ==== >>>> pairs under one @@ line. The old text must be found exactly once in the paragraph of that entry (looked for near its line, in the file as it stands now).
With --go the pairs of the named languages are written, each into read_<l>/FULL_LOG.tsv; a pair made already (old gone, new there) is said to be so. Fork 2, Claude Opus 5.6 at effort max, 22 Dec 2026"""
import re,sys,json,collections
sys.stdout.reconfigure(encoding='utf-8'); A=sys.argv[1:]; go=set(); 
if '--go' in A: i=A.index('--go'); go=set(A[i+1].split(',')); A=A[:i]+A[i+2:]
E=json.load(open('F:/olp_lang_20261220/fork2/full/entries.json',encoding='utf-8')); R='F:/olp_lang_20261220/fork2/work/%s/content/'
MA=re.compile(r'\\\[.*?\\\]|(?<!\\)\$(?:[^$\\]|\\.)*?\$|\\begin\{(align\*?|equation\*?|multline\*?|gather\*?|prooftree|tikzpicture|oltableau)\}.*?\\end\{\1\}',re.S)
c=collections.Counter(); kinds=collections.Counter()
def rx(t,fm):      # displayed text -> regular expression over the file
    o=''; 
    for x in re.split(r'(«\d+»|\s+)',t):
        if not x: continue
        if re.fullmatch(r'\s+',x): o+=r'\s+'
        elif re.fullmatch(r'«\d+»',x): o+=r'\s*'.join(re.escape(ch) for ch in fm[int(x[1:-1])-1])
        else: o+=re.escape(x)
    return re.compile(o)
for f in A:
    s=open(f,encoding='utf-8').read(); B=re.split(r'(?m)^@@ ',s)[1:]
    for b in B:
        h,_,t=b.partition('\n'); m=re.match(r'\s*(\d+)\s+(bn|gu|jv|mr)\s*\|\s*(\w+)\s*\|\s*(.*)',h)
        if not m: print('HEAD NOT READ',f.split('/')[-1],h[:90]); c['bad head']+=1; continue
        n,l,k,why=m.groups(); e=E.get(n)
        if k not in ('more','less','meaning','grammar'): print('KIND',n,l,k); c['bad kind']+=1; continue
        if not e or l not in e: print('NO ENTRY',n,l); c['no entry']+=1; continue
        P=re.findall(r'<<<<\n(.*?)\n====\n(.*?)\n?>>>>',t,re.S)
        if not P: print('NO PAIR',n,l); c['no pair']+=1; continue
        p=R%l+e['path']; T=open(p,encoding='utf-8',newline='').read(); T0=T
        for old,new in P:
            old,new=old.strip('\n'),new.strip('\n'); fm=e['f']
            try: q=rx(old.strip(),fm)
            except IndexError: print('FORMULA NUMBER',n,l,old[:60]); c['formula number']+=1; continue
            starts=[i for i in [0]+[z.end() for z in re.finditer('\n',T)]]; at=lambda i:T.count('\n',0,i)+1
            H=[z for z in q.finditer(T)]; N=[z for z in H if e[l]-30<=at(z.start())<=e[l]+60]
            if new.strip() and old.strip() in new and any(e[l]-30<=at(z.start())<=e[l]+60 for z in rx(new.strip(),fm).finditer(T)): c['made already']+=1; continue   # else it would be made twice
            if len(N)>1: N2=[z for z in N if e[l]-1<=at(z.start())<=e[l]+len(T0[z.start():].split('\n\n')[0].split('\n'))+40]; N=sorted(N2,key=lambda z:abs(at(z.start())-e[l]))[:1] if len({z.group(0) for z in N2})==1 and len(old)>25 else N
            if len(N)!=1:
                if new.strip() and not N and rx(new.strip(),fm).search(T): c['made already']+=1; continue
                print('FOUND %d times: %s [%s] %s:%d | %s'%(len(N),l,n,e['path'],e[l],old[:110].replace('\n',' '))); c['not found' if not N else 'more than once']+=1; continue
            z=N[0]; raw=z.group(0); RAW={re.sub(r'\s+','',x.group(0)):x.group(0) for x in MA.finditer(raw)}
            def back(x):
                g=fm[int(x.group(1))-1]
                if g in RAW: return RAW[g]
                y=[w.group(0) for w in MA.finditer(T) if re.sub(r'\s+','',w.group(0))==g]; return y[0] if y else g
            try: N_=re.sub(r'«(\d+)»',back,new.strip())
            except IndexError: print('FORMULA NUMBER in new',n,l); c['formula number']+=1; continue
            if len(N_)>70 or '\n' in raw:      # lines of about 100 characters, breaking only at blanks
                pass
            T=T[:z.start()]+N_+T[z.end():]; c['ok '+l]+=1; kinds[k]+=1
            if l in go: open('F:/olp_lang_20261220/fork2/read_%s/FULL_LOG.tsv'%l,'a',encoding='utf-8',newline='\n').write('\t'.join([n,e['path'],str(e[l]),k,re.sub(r'\s+',' ',why),re.sub(r'\s+',' ',raw),re.sub(r'\s+',' ',N_)])+'\n')
        if l in go and T!=T0: open(p,'w',encoding='utf-8',newline='').write(T)
print(dict(c),dict(kinds),'written for '+','.join(sorted(go)) if go else 'checked only')
