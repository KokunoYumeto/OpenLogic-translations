# SPDX-License-Identifier: MIT
"""Short classical Arabic notation trial only. Not for diagnostics of book-level references."""
from reader_common import *
import shutil
def record(name,v,comments):
 root=Path('ac_temp/reader')/name/v
 src=root/'locale/ar-classical'
 out=R/'proof_trials'/name/v
 out.mkdir(parents=True,exist_ok=True)
 for item in ('proofs.pdf','proofs.tex','proofs.coverage.csv'):
  shutil.copyfile(src/item,out/item)
 binding=[]
 for f in sorted(src.glob('open-logic-*')):
  if f.suffix in ('.sty','.lua','.tex'):binding.append([f.name,sha(f)])
 dump(out/'SUPPORT.tsv','file sha256',binding)
 logs=[]
 for i in range(1,3):
  f=root/f'pass-{i}.log';u=f.read_text()
  assert 'OL-LAYOUT-RUNTIME-GUARDS=PASS' in u and 'OL-CLASSICAL-RTL-MATH=native-mathdirection-TRT' in u
  logs.append([i,sha(f),u.count('Missing character:'),u.count('Overfull '),int('multiply-defined labels' in u),'pass'])
 dump(out/'PASSES.tsv','pass log_sha256 missing_character overfull repeated_labels layout_runtime_guards',logs)
 pdf=out/'proofs.pdf';h=sha(pdf)
 rows=[]
 with fitz.open(pdf)as doc:
  assert not doc.is_repaired
  for line in comments:
   n,note=line.rstrip().split(' ',1)
   f=out/f'page-{int(n):03d}.png'
   doc[int(n)-1].get_pixmap(dpi=95).save(f)
   q=Path('ac_temp/reader')/f'p{n}.png'
   if name=='probe1':assert sha(q)==sha(f)
   rows.append([n,h,sha(f),note])
  print(name,v,len(doc),len(rows),h)
 dump(out/'READINGS.tsv','page pdf_sha256 image_sha256 observation',rows)
if __name__=='__main__':record(sys.argv[1],sys.argv[2],sys.stdin)
