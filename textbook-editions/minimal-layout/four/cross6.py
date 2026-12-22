r"""cross6.py <list.tsv> <out file> <first number> <lang> [lang ...] : list.tsv has path, English line, note (the finds of one reader); for each place his paragraph and
the present paragraph of the other languages, in the form of cross5.py; places that are already in an earlier list of the same folder are left out.
Run ratio5.py for the languages first. Fork 2, Claude Opus 5.6 at effort max, 22 Dec 2026"""
import re,json,sys,os,glob
sys.stdout.reconfigure(encoding='utf-8'); R='F:/olp_lang_20261220/fork2/'
lst,out,n0,T=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4:]
P={l:json.load(open(R+'read_%s/para.json'%l,encoding='utf-8'))['pairs'] for l in T}
old=set()
for f in glob.glob(os.path.join(os.path.dirname(out),'cross_*.md')):
    if os.path.abspath(f)!=os.path.abspath(out): old|=set((a,int(b)) for a,b in re.findall(r'(?m)^### \d+\. (\S+?):(\d+)',open(f,encoding='utf-8').read()))
items={}; skipped=[]
for x in open(lst,encoding='utf-8'):
    x=x.rstrip('\n').split('\t')
    if len(x)<3 or x[0]=='path': continue
    p=x[0] if x[0].endswith('.tex') else x[0]+'.tex'; ln=int(x[1]); c=sorted((r['len'] for r in P[T[0]] if r['path']==p and r['len']<=ln),reverse=True)
    if not c: skipped.append((p,ln,'no paragraph')); continue
    k=(p,c[0])
    if k in old: skipped.append((p,ln,'in an earlier list')); continue
    items.setdefault(k,[]).append(x[2])
o=[]; n=n0
for (p,ln),notes in items.items():
    en=next(r for r in P[T[0]] if r['path']==p and r['len']==ln); s='### %d. %s:%d\nFOUND IN mr: %s\nHIS:\n%s\n'%(n,p,ln,' / '.join(notes),en['en'].strip())
    for l in T:
        r=[r for r in P[l] if r['path']==p and r['len']==ln]; s+='%s:\n%s\n'%(l.upper(),r[0]['tr'].strip() if r else '(no paragraph found: look in the file)')
    o.append(s); n+=1
open(out,'w',encoding='utf-8',newline='\n').write('\n'.join(o)); print(out,len(o),'entries',n0,'to',n-1,sum(map(len,o)),'characters | left out:',len(skipped),skipped[:60])
