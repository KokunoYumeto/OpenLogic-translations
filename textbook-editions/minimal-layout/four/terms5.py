r"""terms5.py <lang> <rules.tsv> [--go] [--skip keys.txt] [--own]: one translation for one meaning, place by place.
rules.tsv: id <tab> English condition (regex, on Richard's paragraph; "." = any) <tab> old wording (regex) <tab> new wording <tab> files (regex on
the path; "!" before it: all files but these; may be empty) <tab> note.
Every place where the paragraph's English meets the condition and the translation has the old wording is listed with its surroundings and a key
<id>.<n>; with --go the places are changed, except the keys in keys.txt. A blank in the old wording also matches a line break, which stays.
Without --own: the chapters (fork2/work/<l>/content, paired by ratio5.py's read_<l>/para.json: run ratio5.py <l> first, and again after --go).
With --own: the textbooks' own texts (tb7/<l>/run/T/en, tb7/<l>/readme, STRINGS.tsv, fork2/slc/<l>), no English condition.
Lists: fork2/terms_<l>.txt; what was changed is added to fork2/terms_<l>_done.tsv. Fork 2, Claude Opus 5.6 at effort max, 21 Dec 2026"""
import re,sys,os,json,glob,collections
l,rf=sys.argv[1:3]; go='--go' in sys.argv; own='--own' in sys.argv; R='F:/olp_lang_20261220/'; W=R+'fork2/work/%s/content/'%l
skip=set(open(sys.argv[sys.argv.index('--skip')+1],encoding='utf-8').read().split()) if '--skip' in sys.argv else set()
def ws(x):      # a blank in the old wording: also a line break; captured, except in a class or a look-around
    o='';i=0;st=[]
    while i<len(x):
        c=x[i]
        if c=='\\': o+=x[i:i+2]; i+=2; continue
        if c=='[':
            j=x.index(']',i+2); o+=x[i:j+1].replace(' ','\\s'); i=j+1; continue
        if c=='(':
            st.append('b' if x.startswith('(?<=',i) or x.startswith('(?<!',i) else 'a' if x.startswith('(?=',i) or x.startswith('(?!',i) else ''); o+=c
        elif c==')': st.pop(); o+=c
        elif c==' ': o+='\\s' if 'b' in st else '\\s+' if 'a' in st else '(\\s+)'
        else: o+=c
        i+=1
    return o
rules=[]
for x in open(rf,encoding='utf-8').read().split('\n'):
    if not x.strip() or x.startswith('#'): continue
    a=x.split('\t'); pf=a[4] if len(a)>4 and a[4] else None; ec=re.compile(a[1],re.I) if a[1]!='.' else None
    rules.append((a[0],ec,re.compile(ws(a[2])),a[3],pf))
    if a[2][0].isalpha() and a[2][0].upper()!=a[2][0]: rules.append((a[0]+'^',ec,re.compile(ws(a[2][0].upper()+a[2][1:])),a[3][0].upper()+a[3][1:],pf))   # at the beginning of a sentence
n=collections.Counter(); out=[]; done=[]
def new(m,s):
    ws=[g for g in m.groups() if g is not None and g.strip()=='' and g!='']; y=s.split(' '); r=y[0]
    for i,z in enumerate(y[1:]): r+=(ws[i] if i<len(ws) else ' ')+z
    return m.expand(r) if '\\' in r else r
def work(t,en,q,ln):
    for i,ec,old,nw,pf in rules:
        if ec is not None and en is not None and not ec.search(en): continue
        if pf and (bool(re.search(pf.lstrip('!'),q))==pf.startswith('!')): continue
        def f(m):
            b=t.rfind('\n',0,m.start())+1
            if re.search(r'(?<!\\)%',t[b:m.start()]): return m.group(0)
            n[i]+=1; k='%s.%d'%(i,n[i]); r=new(m,nw); s=k in skip
            c=lambda z:' '.join(z.split()); out.append('%s%s\t%s:%d\t%s[[%s>%s]]%s'%('-' if s else '',k,q,ln+t.count('\n',0,m.start()),c(t[max(0,m.start()-60):m.start()])+' ',c(m.group(0)),r.replace('\n',' '),' '+c(t[m.end():m.end()+45])))
            if s: return m.group(0)
            done.append('\t'.join((q,str(ln+t.count('\n',0,m.start())),i,c(m.group(0)),c(r)))); return r
        t=old.sub(f,t)
    return t
if own:
    for p in sorted(glob.glob(R+'tb7/%s/run/T/en/*.tex'%l)+glob.glob(R+'tb7/%s/readme/*.md'%l)+glob.glob(R+'tb7/%s/STRINGS.tsv'%l)+glob.glob(R+'fork2/slc/%s/*.*'%l)):
        t=open(p,encoding='utf-8',newline='').read(); s=work(t,None,os.path.relpath(p,R).replace('\\','/'),1)
        if go and s!=t: open(p,'w',encoding='utf-8',newline='').write(s)
else:
    F=collections.defaultdict(list)
    for r in json.load(open(R+'fork2/read_%s/para.json'%l,encoding='utf-8'))['pairs']: F[r['path']].append(r)
    for q in sorted(F):
        t=open(W+q,encoding='utf-8',newline='').read(); L=t.split('\n'); ch=False; seen=set()
        for r in sorted(F[q],key=lambda r:-r['ltr']):      # from the end: a line may go when a word with a line break in it goes
            a=r['ltr']-1; b=a
            while b<len(L) and L[b].strip(): b+=1
            if a in seen: continue
            seen.add(a); x='\n'.join(L[a:b]); y=work(x,r['en'],q,a+1)
            if y!=x:
                L[a:b]=y.split('\n'); ch=True
        if go and ch: open(W+q,'w',encoding='utf-8',newline='').write('\n'.join(L))
open(R+'fork2/terms_%s%s.txt'%(l,'_own' if own else ''),'w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n')
if go:
    with open(R+'fork2/terms_%s_done.tsv'%l,'a',encoding='utf-8',newline='\n') as h: h.write(''.join(x+'\n' for x in done))
print(l,'own texts' if own else 'chapters','places',dict(n),'| skipped',sum(x.startswith('-') for x in out),'| changed' if go else '| listed only')
