# SPDX-License-Identifier: MIT
"""Reproduce both health traversals on the archived 810-page control without TeX or transient files."""
from reader_common import *
import gzip,tempfile,shutil
import pages
CONTROL=Path('run/records/superseded/fa-table/releases/fa/builds/complete')
FILES=('PAGE_HEALTH.tsv','ASCII_UDF.tsv','POSITION_FLAGS.tsv','OUTLINE_FLAGS.tsv','SOURCE_URLS.tsv','GATES.json')
def replay():
 report=R/'toolchain'/'HEALTH_DISPATCH.tsv'
 initial=read(report)
 g=load(CONTROL/'GATES.json')
 pdf=CONTROL/g['pdf']
 audit=pdf.with_suffix('.olp-links.json.gz')
 n=load(CONTROL/'NATIVE.json')
 assert sha(CONTROL/'NATIVE.json')==g['native_record_sha256']
 assert sha(CONTROL/pdf.with_suffix('.log').name)==n['saved_log_sha256']
 assert sha(pdf)==g['pdf_sha256'] and sha(audit)==g['audit_sha256']
 assert [(r['file'],r['serial_sha256'],r['parallel_sha256'],r['comparison']) for r in initial]==[(f,sha(CONTROL/f),sha(CONTROL/f),'match') for f in FILES]
 with gzip.open(audit,'rt')as h:cert=json.load(h)
 assert cert['source_bytes']==n['bytes'] and cert['source_pdf_sha256']==n['sha256']
 traversal=pages.health_groups
 def serial(pdf,v,h,proofs):
  yield pages.health_block((pdf,v,h,0,proofs))
 counts=0
 with tempfile.TemporaryDirectory(dir='.') as temp:
  b=Path(temp)
  p=b/pdf.name
  p.write_bytes(pdf.read_bytes()[:n['bytes']])
  assert sha(p)==n['sha256']
  for mode,fn in [('serial',serial),('parallel',traversal)]:
   d=b/mode
   d.mkdir()
   for q in [pdf,audit,CONTROL/'NATIVE.json']:
    shutil.copyfile(q,d/q.name)
   # Historical replay verifies the published log, manifest and native prefix above.
   # The original unredacted engine log was verified during production.
   def archived(t):
    assert t==n['target']=='complete'
    return p,b,d,load(d/'NATIVE.json')
   pages.native=archived
   pages.health_groups=fn
   pages.health('complete')
   for f in FILES:assert sha(CONTROL/f)==sha(d/f),(mode,f)
   for i,r in enumerate(read(d/'PAGE_HEALTH.tsv'),1):
    name=f'{i:04d}.png'
    assert r['page']==str(i) and sha(CONTROL/'view'/name)==sha(d/'view'/name)==r['image_sha256']
   assert i==g['pages']==810
   counts+=i
   print(mode,i,'views and six reports identical')
 assert counts==1620
 print('Verified',sha(report))
if __name__=='__main__':
 assert __debug__
 replay()
