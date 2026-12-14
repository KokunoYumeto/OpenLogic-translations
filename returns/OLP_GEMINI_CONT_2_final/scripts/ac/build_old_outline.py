# SPDX-License-Identifier: MIT
"""Bind the first complete table and font checks to the PDF before the bookmark-title correction."""
from reader_common import *
import shutil
archive=Path('run/records/superseded/ar-classical-outline/complete')
old=archive/'builds'
dest=archive/'records'
before=load(old/'GATES.json')
now=load(L/'builds/complete/GATES.json')
assert sha(old/before['pdf'])==before['pdf_sha256'] and before['pdf_sha256']!=now['pdf_sha256']
assert before['source_pdf_sha256']==now['source_pdf_sha256']
receipts=[]
for src in sorted([*(R/'toolchain').glob('*_complete.*'),*(R/'table_trials/release/complete').iterdir()]):
 q=dest/src.relative_to(R)
 q.parent.mkdir(parents=True,exist_ok=True)
 if not q.is_file():shutil.copyfile(src,q)
 receipts.append([str(q.relative_to(dest)),sha(q)])
assert len(receipts)==11
for n in ['toolchain/FONT_FAMILIES_complete.json','table_trials/release/complete/TEST.json']:
 assert load(dest/n)['pdf_sha256']==before['pdf_sha256']
dump(dest/'BUILD_ORIGINALS.tsv','path sha256',receipts)
print(len(receipts),'pre-bookmark receipts',before['pdf_sha256'])
if '--compare'in sys.argv:
 checked=[]
 for key,h in receipts:
  a=dest/key;z=R/key
  if a.suffix=='.json':
   u,v=load(a),load(z)
   assert u.pop('pdf_sha256')==before['pdf_sha256'] and v.pop('pdf_sha256')==now['pdf_sha256']
   assert u==v
   scope='PDF hash rebound, all measurements identical'
  else:
   assert sha(z)==h
   scope='identical'
  checked.append([key,before['pdf_sha256'],now['pdf_sha256'],h,sha(z),scope])
 assert sha(old/'FONTS.tsv')==sha(L/'builds/complete/FONTS.tsv')
 dump(R/'toolchain/OUTLINE_BINDING.tsv','path previous_pdf_sha256 final_pdf_sha256 previous_receipt_sha256 final_receipt_sha256 comparison',checked)
 print(len(checked),'stable font and table checks')
