# SPDX-License-Identifier: MIT
"""Replay the entire Arabic text ledger from the verified input. Fail closed on unaccounted differences."""
import sys,csv,collections,re,json,hashlib
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))
from ledger import read,dump,digest,R
D=R/'records/ar'
root=Path('work/locale/ar');original=Path('baseline/ar');EN=Path('trees/en')
def replay(update=False):
 rows=[];index=[];corpus={};errs=[];missing=[]
 src=Path(__file__).with_name('batches.txt')
 for batch in src.read_text().split():
  p=D/(batch+'.tsv')
  for x in read(p):
   f=x['file'];assert f.startswith('content/') and x['edition']=='ar'
   en,old,new=[json.loads(x[c]) for c in ('english','before','after')]
   t=corpus.setdefault(f,(original/f).read_text())
   if x.get('offset'):i=int(x['offset'])
   else:
    assert t.count(old)==1,(batch,f,x['hunk'],t.count(old),old[:100])
    i=t.index(old)
   assert t[i:i+len(old)]==old and old!=new and old,(f,x['hunk'],old[:60])
   a=t[:i].count('\n')+1
   corpus[f]=t[:i]+new+t[i+len(old):]
   s=(EN/f).read_text()
   if not en.strip() or en not in s:
    missing.append((f,x['hunk'],en[:70]));continue
   why=x['reason']
   if batch=='sync/REPAIR_A':
    # Keep the actual affected text, even for edits that are limited to one symbol.
    def brief(t):
     t=' '.join(t.split());return t if len(t)<=60 else t[:38]+' … '+t[-16:]
    left,right=brief(old),brief(new)
    if not right:topic='Omit the added wording “'+left+'”.'
    elif left!=right:topic='“'+left+'” gives way to “'+right+'”.'
    else:topic=f'The layout of “{left}” returns to its earlier line breaks.'
    why=topic+' '+why
   row=['ar-%04d'%(len(rows)+1),'ar',f,a,en,old,new,x['case'],why,str(p.relative_to(R)),x['hunk']]
   rows.append(row)
 print('Missing accepted passage',len(missing),missing[:8])
 assert not missing
 wrong=[];allpaths=[p for p in (original/'content').rglob('*') if p.is_file()]
 for p in allpaths:
  f=str(p.relative_to(original));b=p.read_bytes()
  if f in corpus:b=corpus[f].replace('\n','\r\n' if b'\r\n' in b else '\n').encode()
  if b!=(root/f).read_bytes():
   if update and f in corpus:
    assert (root/f).stat().st_nlink==1
    assert (root/f).read_bytes() in ((original/f).read_bytes(),(Path('sync_ar/restored')/f).read_bytes()) or any(r['file']==f and digest(root/f)==r['current_sha256'] for r in read(D/'REPLAY.tsv'))
    (root/f).write_bytes(b)
   if (root/f).read_bytes()!=b:wrong.append(f)
 print(len(rows),'repairs',len(corpus),'files',len(allpaths),'compared','untracked',len(wrong),wrong[:8]);assert not wrong
 prior=read(R/'REPAIR.tsv');other=[list(x.values()) for x in prior if x['edition']!='ar']
 used={r[8]for r in other}
 for r in rows:
  if r[8] in used:
   fromtext=' '.join(r[5].split())
   if len(fromtext)>72:fromtext=fromtext[:67]+' …'
   r[8]+=' The Arabic reading displaced at this point was “'+fromtext+'”.'
 repeats=[x for x,v in collections.Counter(r[8] for r in rows).items() if v>1]
 print('repeats',len(repeats),repeats[:3]);assert not repeats
 dump(R/'REPAIR.tsv',list(prior[0]),other+rows)
 dump(D/'REPLAY.tsv','file original_sha256 current_sha256 edits'.split(),[[f,digest(original/f),digest(root/f),sum(r[2]==f for r in rows)] for f in sorted(corpus)])
 (D/'REPLAY.log').write_text(f'{len(rows)} changes in {len(corpus)} files. Replaying in the order of scripts/ar/batches.txt reproduced all {len(allpaths)} files in the content directory byte for byte.\n')
if __name__=='__main__':replay('--install' in sys.argv)
