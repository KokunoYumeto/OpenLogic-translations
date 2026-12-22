r"""crossedit.py <lang> <edits file> [--go] : exact replacements in fork2/work/<lang>/content. The edits file holds blocks
@@ <entry number> <path of the file under content> | <what was wrong, in a few words>
<<<<
old text (as in the file; line breaks and runs of blanks may differ)
====
new text
>>>>
with one or more <<<< ==== >>>> pairs under one @@ line. The old text must be found exactly once; otherwise nothing is done for that pair and it is reported.
With --go the files are written and every change is added to read_<lang>/CROSS_LOG.tsv. A pair that was already made (old text gone, new text there) is reported as such.
Fork 2, Claude Opus 5.6 at effort max, 22 Dec 2026"""
import re,sys,os,collections
sys.stdout.reconfigure(encoding='utf-8')
l,f=sys.argv[1:3]; go='--go' in sys.argv; R='F:/olp_lang_20261220/fork2/'; W=R+'work/%s/content/'%l
C=collections.Counter(); T={}; log=[]
s=open(f,encoding='utf-8').read().replace('\r\n','\n')
def rx(a): return re.compile(r'\s+'.join(re.escape(x) for x in a.split()))
for it in re.split(r'(?m)^@@ ',s)[1:]:
    h=it.split('\n',1)[0]; m=re.match(r'(\S+)\s+(\S+)\s*\|?\s*(.*)',h)
    if not m: print('HEAD NOT READ:',h); C['head']+=1; continue
    n,p,note=m.groups(); p=p if p.endswith('.tex') else p+'.tex'; p=re.sub(r':\d+$','',p.replace('.tex:','.tex:'))
    if not os.path.exists(W+p): print('NO FILE',n,p); C['no file']+=1; continue
    if p not in T: T[p]=[open(W+p,encoding='utf-8',newline='').read()]*2
    bl=re.findall(r'<<<<\n(.*?)\n?====\n(.*?)\n?>>>>',it,re.S)
    if not bl: print('NO PAIR',n,p); C['no pair']+=1
    for a,b in bl:
        t=T[p][1]; crlf='\r\n' in t; k=[m for m in rx(a).finditer(t)] if a.strip() else []
        if len(k)!=1:
            if b.strip() and not k and len(rx(b).findall(t))>=1: C['already made']+=1; continue
            print('FOUND %d TIMES'%len(k),n,p,'|',re.sub(r'\s+',' ',a)[:110]); C['not placed']+=1; continue
        k=k[0]; u=b.strip('\n') if a==a.strip() else b.strip(); u=u.replace('\n','\r\n') if crlf else u
        x,y=t[:k.start()],t[k.end():]
        if not b.strip():   # a deletion: no empty line may appear in a paragraph
            if x.endswith('\n') and y.startswith('\n') and not (x.endswith('\n\n') or y.startswith('\n\n')): y=y[1:]
            elif x.endswith(' ') and y.startswith(' '): y=y[1:]
        T[p][1]=x+u+y; C['changed']+=1; log.append('\t'.join((n,p,note.replace('\t',' '),re.sub(r'\s+',' ',a),re.sub(r'\s+',' ',b))))
if go:
    for p,(a,b) in T.items():
        if a!=b: open(W+p,'w',encoding='utf-8',newline='').write(b)
    open(R+'read_%s/CROSS_LOG.tsv'%l,'a',encoding='utf-8',newline='\n').write(''.join(x+'\n' for x in log))
print(l,'written' if go else 'dry run',dict(C),'files',sum(a!=b for a,b in T.values()))
