# SPDX-License-Identifier: MIT
"""Reprint following discovery of the split formula at physical page 470."""
from build_check import *
from datetime import datetime,timezone
PRE=Path('fafinal')
NEW=Path('fatables')
ARCHIVE=Path('run/records/superseded/fa-table')
VIS=R/'structure'/'justifications'
LAYOUT='open-logic-page-layout.sty'
def seed():
 assert not (NEW/'seeds.tsv').exists()
 records=[]
 for t in BOOKS:
  p,b,d=paths(t,PRE)
  n=load(d/'NATIVE.json')
  i=n['passes']
  old=b/'passes'/str(i)/p.name
  assert n['sha256']==sha(p)==sha(old)
  for ext in ('aux','bbl','toc','out','pcr','prb','thm'):
   f=old.with_suffix('.'+ext);origin=p.with_suffix('.'+ext)
   if origin.exists() and origin.stat().st_size:
    assert sha(f)==sha(origin)
    records.append([t,i,sha(old),f.name,sha(f),0])
 assert len(records)==13
 dump(NEW/'seeds.tsv','target print pdf_sha256 file sha256 separate_bibtex',records)
 print('Signed 13 prior-layout auxiliary files')
def ready():
 earlier=manifest(PRE/'complete'/'build-input.tsv')
 diffs=[k for k,h in earlier.items() if sha(WORK/k)!=h]
 assert diffs==[LAYOUT],diffs
 assert len(read(NEW/'seeds.tsv'))==13
 (NEW/'LAUNCHED').write_text(datetime.now(timezone.utc).isoformat()+'\n')
def keep():
 assert (NEW/'LAUNCHED').is_file()
 for t in TARGETS:
  p,b,d=paths(t,PRE)
  g=load(d/'GATES.json')
  assert sha(d/p.name)==g['pdf_sha256'] and g['automatic_gate']
  assert (d/'FONTS.tsv').is_file()
  if t in BOOKS:assert (d/'MARGINS.json').is_file()
 assert (VIS/'WARNINGS.tsv').is_file()
 keepers=[RECS,L/'builds',VIS,Path('run/records/toolchain/FONTS_fa.tsv')]
 rows=[]
 for src in keepers:
  dst=ARCHIVE/src.relative_to('run')
  assert src.exists() and not dst.exists()
  dst.parent.mkdir(parents=True,exist_ok=True)
  src.rename(dst)
  if src==RECS:
   src.mkdir()
   for name in ('TYPESETTING.tsv','LATIN_MODERN_MONO.tsv','BUILD_REPLAY.md'):
    shutil.copyfile(dst/name,src/name)
  if src==VIS:
   src.mkdir()
   for name in ('VIEWS.tsv','REVIEW.md'):shutil.copyfile(dst/name,src/name)
  for f in sorted(dst.rglob('*'))if dst.is_dir()else[dst]:
   if f.is_file():rows.append([str(f.relative_to(ARCHIVE)),f.stat().st_size,sha(f)])
 src=PRE/'complete'/'locale/fa'/LAYOUT
 dst=ARCHIVE/'prior-layout.sty'
 assert sha(src)==manifest(PRE/'complete/build-input.tsv')[LAYOUT]
 shutil.copyfile(src,dst)
 rows.append([dst.name,dst.stat().st_size,sha(dst)])
 dump(ARCHIVE/'BUILD_FILES.tsv','path bytes sha256',sorted(rows))
 print(len(rows),'archived build files')
if __name__=='__main__':
 assert __debug__
 for step in sys.argv[1:]:{'seed':seed,'ready':ready,'archive':keep}[step]()
