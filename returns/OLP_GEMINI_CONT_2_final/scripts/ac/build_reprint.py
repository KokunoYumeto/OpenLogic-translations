# SPDX-License-Identifier: MIT
"""Save the first reader proof as evidence and take its TeX auxiliary files as warm inputs."""
from build_check import *
import time
from datetime import datetime,timezone
OLD=Path('acproofs')
NEW=Path('acfinal')
OUT=Path('run/records/superseded/ar-classical-discharge')
FIX='content/proof-theory/normalization/permutations.tex'
def prepare(t):
 assert t in BOOKS
 p,b,d=paths(t,OLD)
 start=time.time()
 q=b/'passes/1'/p.name
 while not ((b/'passes/1'/p.with_suffix('.aux').name).is_file() and re.search(r'^.*Z '+t+r' 1 \d+ pages$',(OLD/(t+'.log')).read_text(),re.M)):
  assert time.time()-start<1800
  log=(b/'console').read_text(errors='ignore')
  assert 'Fatal error occurred'not in log
  time.sleep(1)
 with fitz.open(q) as doc:
  n=len(doc)
  assert not doc.is_repaired and n>600
 s=q.with_suffix('.log').read_text(errors='replace')
 assert 'OL-LAYOUT-RUNTIME-GUARDS=PASS;'in s
 while not(p.with_suffix('.bbl').exists() and p.with_suffix('.blg').exists() and p.with_suffix('.blg').stat().st_size>0):
  assert time.time()-start<1900
  time.sleep(.25)
 time.sleep(.7)
 source=b/'locale/ar-classical'
 h=manifest(b/'build-input.tsv')
 delta={k for k,a in h.items() if sha(WORK/k)!=a}
 assert delta=={FIX,'COVERAGE.json','open-logic-fixed-stems-20261130.tex','open-logic-build-layout-20261130.tex'},delta
 old=(source/FIX).read_text().splitlines(keepends=True)
 updated=(WORK/FIX).read_text().splitlines(keepends=True)
 assert [i for i,(x,y)in enumerate(zip(old,updated,strict=True),1)if x!=y]==[266,277]
 for row in (266,277):
  assert old[row-1].replace(r'{x\,y}',r'{{\OLId{latin-ordinary}{x}}\,{\OLId{latin-ordinary}{y}}}')==updated[row-1]
 dest=OUT/t;dest.mkdir(parents=True,exist_ok=True)
 for nm in ('pre-generation.tsv','build-input.tsv','coverage-input.sha256','preflight'):
  shutil.copy2(b/nm,dest/nm)
 for rel in sorted(delta):
  target=dest/rel
  target.parent.mkdir(exist_ok=True,parents=True)
  assert sha(source/rel)==h[rel]
  if sha(Path('trees/ar-classical')/rel)!=h[rel]:
   shutil.copy2(source/rel,target)
  # Original support inputs remain available by trial digest in CHANGE.tsv.
 for ext in ('pdf','log'):
  f=q.with_suffix('.'+ext)
  if ext=='pdf':shutil.copyfile(f,dest/f.name)
  else:(dest/f.name).write_text(redact(s))
 rows=[]
 cache=Path('acwarm')/t/'locale/ar-classical'
 cache.mkdir(parents=True,exist_ok=False)
 for ext in ('aux','bbl','toc','out','pcr','prb','thm'):
  f=(p if ext=='bbl' else q).with_suffix('.'+ext)
  if not f.exists() or not f.stat().st_size:continue
  target=cache/f.name
  shutil.copy2(f,target)
  assert sha(f)==sha(target)
  rows.append([t,1,sha(q),n,f.name,target.stat().st_size,sha(target)])
 assert any(x[4].endswith('.aux') for x in rows)and any(x[4].endswith('.bbl') for x in rows)
 dump(dest/'SEEDS.tsv','target trial_pass trial_pdf_sha256 trial_pages file bytes sha256',rows)
 dump(dest/'CHANGE.tsv','path trial_sha256 candidate_sha256',[[r,h[r],sha(WORK/r)]for r in sorted(delta)])
 save(dest/'PROOF.json',dict(target=t,utc=datetime.now(timezone.utc).isoformat(),trial='First print before restoring the two discharge markers. Superseded, excluded from release.',pages=n,pdf_sha256=sha(q),log_sha256=sha(q.with_suffix('.log')),saved_log_sha256=sha(dest/q.with_suffix('.log').name),recorder_sha256=sha(q.with_suffix('.fls')),change_sha256=sha(dest/'CHANGE.tsv'),seed_sha256=sha(dest/'SEEDS.tsv')))
 print(t,n,'pages and',len(rows),'warm inputs')
if __name__=='__main__':prepare(sys.argv[1])
