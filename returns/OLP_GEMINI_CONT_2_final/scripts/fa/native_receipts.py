# SPDX-License-Identifier: MIT
"""Preserve intermediate PDFs once and the underlying current source PDFs with their linked edition."""
from checks import *
import os,shutil,fitz
before=D/'superseded'
early=before/'fa-endings/records/fa/toolchain'
middle=before/'fa-table/records/fa/toolchain'
native=before/'fa-passes'
tc=d/'toolchain'
def retain(src,out):
 out.parent.mkdir(parents=True,exist_ok=True)
 if not out.exists():shutil.copyfile(src,out)
 assert sha(out)==sha(src)
def record(done=False):
 records=[]
 for stage,root,metadata in [('calibration','faproofs',[early/'BUILD_PASSES.tsv',middle/'SUPERSEDED_CONTINUATION.tsv']),('square','fafinal',[middle/'BUILD_PASSES.tsv']),('table','fatables',[tc/'BUILD_PASSES.tsv'])]:
  rows=[x for meta in metadata for x in read(meta)]
  jobs={k:max(int(x['pass'])for x in rows if x['target']==k) for k in ('complete','debug','sets','basics')}
  assert len(rows)==sum(jobs.values())
  for r in rows:
   t=r['target'];j=r['pass'];job=Path(root)/t
   pdf,=list((job/'passes'/j).glob('*.pdf'))
   assert sha(pdf)==r['native_sha256'] and sha(pdf.with_suffix('.log'))==r['log_sha256'] and sha(pdf.with_suffix('.fls'))==r['recorder_sha256']
   with fitz.open(pdf)as p:assert len(p)==int(r['pages'])
   if root=='fatables' and int(j)==jobs[t]:
    if not done:continue
    checked=l/'builds'/t
    assert obj(checked/'GATES.json')['source_pdf_sha256']==r['native_sha256']
    target=checked/'native'/pdf.name
    state='current source PDF'
   else:
    target=native/stage/t/j/pdf.name;state='earlier pass'
   retain(pdf,target)
   records.append([stage,t,j,r['utc'],r['pages'],r['bytes'],r['native_sha256'],str(target.relative_to(R)),r['log_sha256'],state])
 if done:
  for t,prog,n in [('complete','complete',470),('debug','debug',443)]:
   job=obj(l/'builds'/t/'GATES.json')
   assert job['passes']>1
   comp=obj(d/f'table_trials/proof/{t}/TEST.json')
   assert any(x[0]=='table' and x[1]==t and x[6]==comp['pdf_sha256']for x in records)
 write(tc/'NATIVE_PASSES.tsv','revision target pass utc pages bytes native_sha256 file original_log_sha256 role',records)
 print('PDFs',len(records),collections.Counter(x[0]for x in records))
if __name__=='__main__':record('final'in sys.argv)
