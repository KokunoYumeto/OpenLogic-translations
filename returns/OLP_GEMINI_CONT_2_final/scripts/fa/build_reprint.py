# SPDX-License-Identifier: MIT
"""Retain the first Persian job receipts and collect only intact auxiliary files for a reprint."""
from build_check import *
from datetime import datetime,timezone
from itertools import chain
BASE=Path('faproofs')
NEW=Path('fafinal')
ARCHIVE=Path('run/records/superseded/fa-endings')
LAYOUT='open-logic-figure-layout.lua'
def archive():
 assert not NEW.exists() and not ARCHIVE.exists()
 layout=manifest(BASE/'complete/build-input.tsv')[LAYOUT]
 assert sha(WORK/LAYOUT)!=layout
 for t in TARGETS:
  p,b,d=paths(t,BASE)
  assert sha(b/'locale/fa'/LAYOUT)==layout and (b/'passes'/'1'/p.name).exists()
  assert (not (d/'NATIVE.json').exists()) if t in BOOKS else (d/'GATES.json').exists()
  if t not in BOOKS:
   notes=b/'review'/'notes001.txt'
   assert len(notes.read_text().splitlines())==load(d/'GATES.json')['pages']
 ARCHIVE.mkdir(parents=True)
 NEW.mkdir();(NEW/'LAUNCHED').write_text(datetime.now(timezone.utc).isoformat()+'\n')
 rows=[]
 def keep(src,rel,move=True):
  dst=ARCHIVE/rel
  assert src.exists()and not dst.exists()
  dst.parent.mkdir(exist_ok=True,parents=True)
  if move:src.rename(dst)
  elif src.is_dir():shutil.copytree(src,dst)
  else:shutil.copyfile(src,dst)
  for path in sorted(dst.rglob('*')) if dst.is_dir()else [dst]:
   if path.is_file():rows.append([str(path.relative_to(ARCHIVE)),path.stat().st_size,sha(path)])
 keep(RECS,RECS.relative_to('run'),False)
 for item in list(RECS.iterdir()):
  if item.name not in ('TYPESETTING.tsv','LATIN_MODERN_MONO.tsv','BUILD_REPLAY.md'):
   assert item.is_file()and sha(item)==sha(ARCHIVE/item.relative_to('run'))
   item.unlink()
 for t in ('sets','basics'):
  p,b,d=paths(t,BASE)
  keep(b/'review',Path('review')/t,False)
  for item in chain([d,L/f'PAGE_RECORDS_{t}.tsv',R/'figures'/t,R/'structure'/'qed'/t],
   *(list((R/'structure'/n).glob(t+'*'))for n in ('proof_order','latin_order','math_tags'))):
   keep(item,item.relative_to('run'))
 keep(BASE/'complete'/'locale/fa'/LAYOUT,'old-layout.lua',False)
 dump(ARCHIVE/'FILES.tsv','path bytes sha256',sorted(rows))
 assert len(rows)==len({r[0]for r in rows})
 print(len(rows),'superseded files kept')
def seeds():
 records=[]
 for t in BOOKS:
  p,b,d=paths(t,BASE)
  prior=b/'passes'
  i=max(int(v.name)for v in prior.iterdir()if (v/p.name).exists())
  old=prior/str(i)/p.name
  with fitz.open(old)as pdf:assert not pdf.is_repaired and len(pdf)>700
  dest=Path('fawarm')/t/'locale/fa';dest.mkdir(parents=True,exist_ok=False)
  for ext in ('aux','bbl','toc','out','pcr','prb','thm'):
   f=old.with_suffix('.'+ext)
   if ext=='bbl'and not f.exists():
    f=p.with_suffix('.bbl');assert f.stat().st_size>0
   if f.exists() and f.stat().st_size:
    shutil.copyfile(f,dest/f.name)
    assert sha(f)==sha(dest/f.name)
    records.append([t,i,sha(old),f.name,sha(f),int(f.parent==p.parent)])
  print(t,i,'auxiliary files copied')
 dump(NEW/'seeds.tsv','target print pdf_sha256 file sha256 separate_bibtex',records)
if __name__=='__main__':
 assert __debug__
 archive()
 seeds()
