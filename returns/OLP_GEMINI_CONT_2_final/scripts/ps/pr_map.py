# SPDX-License-Identifier: MIT
"""Map each open change to the accepted and Pashto passages via ordered TeX landmarks."""
from pathlib import Path
from functools import cache
import re, difflib, collections, csv, hashlib, bisect, sys, json
Q=Path('inputs/open_pr_diffs')
OUT=Path('run/records/ps/proposals')
MR=Path("trees/ps")
EN=Path("trees/en")
def clean(s): return re.sub(r'\s+',' ',s.strip())
def norm(s): return re.sub(r'[\s~]','',s).replace('{}','')
def hunks():
    for p in sorted(Q.glob("pr_*.diff")):
        n=0
        for f in p.read_text().split("diff --git ")[1:]:
            fn = f.splitlines()[0].split(' b/',1)[1]
            for h in re.split(r'^@@ ',f,flags=re.M)[1:]:
                n+=1
                lines=h.splitlines()
                a=int(re.match(r'-(\d+)',lines[0])[1])
                r=[]; add=[]; orig=[]; loc=[]; i=a
                for line in lines[1:]:
                    t=line[:1]
                    if t=='-': r.append(line[1:]);loc.append(i)
                    if t=='+': add.append(line[1:]);loc.append(i)
                    if t in ('-',' '): orig.append(line[1:]); i+=1
                yield {'id':p.stem[3:]+'-'+str(n).zfill(2),'path':fn,'start':a,'loc':(min(loc),max(loc)),'orig':orig,'old':clean(' '.join(r)),'new':clean(' '.join(add))}
H={h['id']:h for h in hunks()}
assert len(H)==921
def source(root,fn):
    return root/fn
@cache
def read(root,fn):
    p=source(root,fn)
    return p.read_text(encoding='utf-8-sig').splitlines() if p.is_file() else []
def tokenize(l):
    s='\n'.join(t.split('%')[0] for t in l)
    idx=[-1]+[m.start() for m in re.finditer('\n',s)]
    tok=r'(?<!\\)\$(?:\\.|[^$]){1,300}?\$|\\(?:begin|end|ollabel|label|cite[a-z]*|olimport|olref)(?:\[[^\]]*\])*\{[^}]+\}|!![a-z]*\{[^}]+\}|\\[a-zA-Z]+|\\\[|\\\]|[0-9]{2,}'
    return [(norm(m[0]),bisect.bisect(idx,m.start())) for m in re.finditer(tok,s)]
@cache
def pairs(fn):
    en, mr=read(EN,fn),read(MR,fn)
    a,b=tokenize(en),tokenize(mr)
    coords=[(1,1)]
    for i,j,k in difflib.SequenceMatcher(None,[x for x,_ in a],[x for x,_ in b],autojunk=False).get_matching_blocks():
        for x in range(k):coords.append((a[i+x][1],b[j+x][1]))
    coords.append((len(en),len(mr)))
    return coords
def pos(h):
    fn=h['path']; en=read(EN,fn); mr=read(MR,fn)
    if not en: return (0,0,0,0,'new' if not h['orig'] else 'absent')
    loc=h['loc']; a=h['start']
    orig=list(map(norm,h['orig']))
    es=list(map(norm,en))
    if es[a-1:a-1+len(orig)]==orig:shift=0; mark='match'
    else:
        hits=[k for k in range(len(es)) if es[k:k+len(orig)]==orig]
        if hits:shift=hits[0]+1-a;mark='shift'
        else:
            z=max(difflib.SequenceMatcher(None,orig,es,autojunk=False).get_matching_blocks(),key=lambda t:t.size)
            shift=z.b-z.a+1-a if z.size else 0; mark='drift'
    start=max(1,loc[0]+shift);end=min(len(en),loc[1]+shift)
    if not mr:return (start,end,0,0,mark)
    c=pairs(fn);i=bisect.bisect_left(c,(start,0));j=bisect.bisect_right(c,(end,100000))
    left=c[max(i-1,0)][1];right=c[min(j,len(c)-1)][1]
    return (start,end,left,right,mark)
def focus(old,new):
    a,b=old.split(),new.split()
    i=0;j=0
    while i<min(len(a),len(b)) and a[i]==b[i]:i+=1
    while j<min(len(a),len(b))-i and a[-j-1]==b[-j-1]:j+=1
    return (' '.join(a[i:len(a)-j]),' '.join(b[i:len(b)-j]))
def evidence(h):
    e1,e2,m1,m2,mark=pos(h);fn=h['path']
    el=read(EN,fn)[e1-1:e2];ml=read(MR,fn)[m1-1:m2]
    pre,post=focus(h['old'],h['new'])
    return [h['id'],fn,e1,e2,m1,m2,mark,pre,post,' '.join(el),' '.join(ml)]
if __name__=='__main__':
    data=[evidence(h) for h in H.values()]
    print(collections.Counter(d[6] for d in data))
    Path('ps_local.json').write_text(json.dumps(data,ensure_ascii=False))
    for k,f,e1,e2,a,b,typ,x,y,_,mr in data:
        if not sys.argv[1:] or k.startswith(tuple(sys.argv[1:])):print(k,Path(f).stem[:18],e1,a,b,typ,x[:50],'>',y[:55])
