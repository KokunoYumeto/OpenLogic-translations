# SPDX-License-Identifier: MIT
"""Bind each Pashto XeTeX recorder input to the actual edition or pinned parent tree.
When passed both complete and debug, reconcile the two reader content sets.
"""
from pathlib import Path
import csv,collections,sys,json
from pages import pdfpaths
from inputs import digest
D=Path('run/records/ps/toolchain')
L=Path('run/releases/ps')
def read(path,sep='\t'):
 with path.open(encoding='utf8',newline='') as f:return list(csv.DictReader(f,delimiter=sep))
def dump(path,keys,rows):
 path.parent.mkdir(exist_ok=True,parents=True)
 with path.open('w',encoding='utf8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(keys.split());w.writerows(rows)
def bind(t):
 p,base,d=pdfpaths(t)
 gates=json.loads((d/'GATES.json').read_text())
 assert gates['xdv_sha256']==digest(p.with_suffix('.xdv')) and gates['pdf_sha256']==digest(d/p.name)==digest(p)
 keys=set();seen=set()
 locale=(base/'locale/ps').resolve()
 current=Path('work/locale/ps').resolve()
 en=Path('trees/en').resolve()
 manifest=p.with_suffix('.fls')
 problems=[]
 with manifest.open(errors='replace') as f:
  for row in f:
   if not row.startswith('INPUT '):continue
   s=row.rstrip('\r\n')[6:];q=(p.parent/s).resolve()
   if q in seen or not q.is_file():continue
   seen.add(q)
   if q.is_relative_to(locale):
    rel=q.relative_to(locale)
    if (current/rel).is_file():src=current/rel;kind='locale'
    elif rel.name=='gitHeadInfo.gin':src=q;kind='revision'
    else:
     assert q.name.startswith(p.stem+'.'),rel
     continue
   elif q.is_relative_to(en):
    rel=q.relative_to(en);src=q;kind='accepted'
   elif q.suffix.lower() in {'.otf','.ttf','.pfb','.ttc'}:
    rel=q.name;src=q;kind='font'
   else:continue
   h=digest(q)
   if src!=q and h!=digest(src):problems.append(str(rel))
   keys.add((kind,str(rel),h))
 assert not problems,problems
 dump(D/('INPUT_BINDING_'+t+'.tsv'),'scope project_path_or_font sha256',sorted(keys))
 print(t,len(keys),'actual unique inputs',sum(k[0]=='locale' and k[1].startswith('content/') and k[1].endswith('.tex') for k in keys),'locale content files')
def pair():
 actual={}
 for t in ['complete','debug']:
  path=D/('INPUT_BINDING_'+t+'.tsv')
  actual[t]={r['project_path_or_font']:r['sha256'] for r in read(path) if r['scope']=='locale' and r['project_path_or_font'].startswith('content/') and r['project_path_or_font'].endswith('.tex')}
 assert set(actual['debug'])<=set(actual['complete'])
 p=L/'builds/complete/INCLUSION.csv'
 insert=collections.defaultdict(list)
 for r in read(p,','):
  if r['event']=='include':insert[r['unit']].append((r['page'],r['context'],r['path']))
 out=[];missing=collections.Counter()
 for r in read(D.parent/'structure/current/INVENTORY.tsv'):
  n=r['file'];key=r['unit'];h=r['ps_sha256']
  assert actual['complete'][n]==h and insert[key] and insert[key][0][2]==n,(n,insert[key])
  if n in actual['debug']:assert actual['debug'][n]==h
  else:missing.update([insert[key][0][1]])
  out.append([key,n,h,'yes','yes' if n in actual['debug'] else 'no',insert[key][0][0],insert[key][0][1]])
 assert len(actual['complete'])==len(out)==len(insert)==722
 dump(L/'READER_INPUTS.tsv','unit file sha256 complete_recorder debug_recorder first_complete_printed_page complete_context',out)
 print('Complete and debug',len(actual['complete']),len(actual['debug']),'complete-only by context',missing)
if __name__=='__main__':
 for t in sys.argv[1:]:bind(t)
 if {'complete','debug'}<=set(sys.argv[1:]):pair()
