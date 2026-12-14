# SPDX-License-Identifier: MIT
"""Retain every receipt used before the navigation revision, with page images shared by hash."""
from reader_common import *
import shutil
ROOT=Path('run/records/superseded/ar-classical-outline')
def preserve(t):
 p,b,d=paths(t)
 hold=ROOT/t
 orig=hold/'builds'
 previous=hold/'records'
 prior=load(d/'READER_CHECKS.json')
 assert t=='complete'and sha(d/p.name)==prior['pdf_sha256']
 assert all(sha(Path('run')/a)==z for a,z in prior['reports'].items())
 copied=[]
 def keep(x,y):
  if x.is_dir():
   for z in sorted(x.iterdir()):keep(z,y/z.name)
  else:
   y.parent.mkdir(parents=True,exist_ok=True)
   if not y.exists():
    if x.parent.name in ('view','sheets')and x.suffix=='.png':os.link(x,y)
    else:shutil.copyfile(x,y)
   assert sha(x)==sha(y)
   copied.append([str(x.relative_to('run')),str(y.relative_to('run')),sha(y)])
 keep(d,orig)
 keep(L/f'PAGE_RECORDS_{t}.tsv',hold/f'PAGE_RECORDS_{t}.tsv')
 for folder in ['figures','structure/qed','structure/proof_order','structure/math_tags','structure/latin_order','structure/bars','structure/relations','structure/arrow_neighbors']:
  for candidate in sorted((R/folder).glob(t+'*')):
   keep(candidate,previous/folder/candidate.name)
 assert len(list((orig/'view').glob('*.png')))==prior['pages'] and sha(orig/'READER_CHECKS.json')==sha(d/'READER_CHECKS.json')
 dump(hold/'ORIGINALS.tsv','previous_path preserved_path sha256',copied)
 print(t,len(copied),'pre-navigation receipts',prior['pdf_sha256'])
if __name__=='__main__':preserve(sys.argv[1])
