# SPDX-License-Identifier: MIT
"""Save the first reader proof as evidence and take its TeX auxiliary files as warm inputs."""
from build_check import *
import time
from datetime import datetime,timezone
OLD=Path('acrepair')
NEW=Path('acresolved')
OUT=Path('run/records/superseded/ar-classical-mark')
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
 fresh=p.with_suffix('.bbl')
 while not (fresh.is_file() and fresh.stat().st_size and p.with_suffix('.blg').exists() and p.with_suffix('.blg').stat().st_size):
  assert time.time()-start<1800
  time.sleep(1)
 time.sleep(1)
 assert 'end{thebibliography}'in fresh.read_text()
 source=b/'locale/ar-classical'
 h=manifest(b/'build-input.tsv')
 delta={k for k,a in h.items() if sha(WORK/k)!=a}
 assert delta=={'open-logic-remaining-layout.sty','open-logic-relation-ink.lua'},delta
 added=set()
 assert all((WORK/k).is_file()and k not in h for k in added)
 dest=OUT/t;dest.mkdir(parents=True,exist_ok=True)
 for nm in ('build-input.tsv','coverage-input.sha256','preflight'):
  shutil.copy2(b/nm,dest/nm)
 for rel in sorted(delta):
  target=dest/rel
  target.parent.mkdir(exist_ok=True,parents=True)
  assert sha(source/rel)==h[rel]
  if not (Path('trees/ar-classical')/rel).is_file()or sha(Path('trees/ar-classical')/rel)!=h[rel]:
   shutil.copy2(source/rel,target)
  # Original support inputs remain available by trial digest in CHANGE.tsv.
 for ext in ('pdf','log'):
  f=q.with_suffix('.'+ext)
  if ext=='pdf':shutil.copyfile(f,dest/f.name)
  else:(dest/f.name).write_text(redact(s))
 rows=[]
 cache=Path('acmarkwarm')/t/'locale/ar-classical'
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
 dump(dest/'CHANGE.tsv','path trial_sha256 candidate_sha256',[[r,h.get(r,""),sha(WORK/r)]for r in sorted(delta|added)])
 save(dest/'PROOF.json',dict(target=t,utc=datetime.now(timezone.utc).isoformat(),trial='Warm proof before the vertical proof endings and boxed negation adjustment. The bibliography seed comes from the BibTeX run after this printing. Superseded, excluded from release.',pages=n,pdf_sha256=sha(q),log_sha256=sha(q.with_suffix('.log')),saved_log_sha256=sha(dest/q.with_suffix('.log').name),recorder_sha256=sha(q.with_suffix('.fls')),change_sha256=sha(dest/'CHANGE.tsv'),seed_sha256=sha(dest/'SEEDS.tsv')))
 print(t,n,'pages and',len(rows),'warm inputs')
if __name__=='__main__':prepare(sys.argv[1])
