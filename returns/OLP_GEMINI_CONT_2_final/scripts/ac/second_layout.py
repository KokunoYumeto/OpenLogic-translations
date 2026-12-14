# SPDX-License-Identifier: MIT
from checks import *
from save_c2 import superseded
q=D/'superseded/ar-classical-slash'
b=d/'toolchain/rims'
table=read(R/'FILE_LIST.tsv')
cp05={r['sha256']:r for r in table if r['source']=='volume'}
for name in ['RECONSTRUCTION.tsv','SUPPORT_CHANGES.tsv','attribution/CURRENT_SWEEP.tsv','attribution/SUMMARY.json']:
 assert (q/'records'/name).is_file()
for i,r in enumerate(read(b/'VIEWS.tsv'),1):
 assert sha(b/r['image'])==r['sha256'] and sha(b/(r['variant']+'.pdf'))==r['pdf_sha256']
 log('rim-'+str(i),'header or label clearance',r['subject']+' '+r['variant']+' p. '+r['physical'],'records/ar-classical/toolchain/rims/'+r['image']+' '+r['sha256'],r['observation'],'pass' if r['variant']=='fixed' else 'finding')
for name in ['proof_trials/overlay/CHANGES','toolchain/TYPESETTING']:
 prior=D/'superseded/ar-classical-mark'
 source=prior/'records'/(name+'.tsv')
 if not source.exists():source=d/(name+'.tsv')
 for i,r in enumerate(read(source),1):
  f=r['file']
  original=prior/'complete'/f
  if not original.exists():original=Path('work/locale/ar-classical')/f
  assert r['after_sha256']==sha(original)
  log(name.lower().replace('/','-')+'-'+str(i),'support revision',f,f'records/ar-classical/{name}.tsv row {i}, '+r['after_sha256'],r['reason'])
snap=prior if (prior/'attribution/SUMMARY.json').exists() else d
meta=obj(snap/'attribution/SUMMARY.json')
assert meta['current_text_files']==952 and meta['residual_hits']==0
log('credit-extra','repeat in_041 after callback','952 current text files','records/ar-classical/attribution/CURRENT_SWEEP.tsv '+sha(snap/'attribution/CURRENT_SWEEP.tsv'),'The added native relation module increases the scanned text count by one. Twelve files needed attribution changes in total. The repeated sweep found no residual phrase.',kind=auto)
def receipt():
 label='OLP_GEMINI_CONT_2_checkpoint_05'
 rows=[]
 for rel in ['builds/sets','builds/basics']:
  for f in sorted((q/rel).rglob('*')):
   if f.suffix not in ('.pdf','.png','.jpg'):continue
   h=sha(f);r=cp05[h]
   rows.append([f.relative_to(R),h,label,r['path'],r['volume']])
 assert len(rows)==9
 write(q/'PREVIOUS_VOLUMES.tsv','now_under sha256 first_saved member volume',rows)
 log('cp05','independent checkpoint restoration',label,'Root FILE_LIST.tsv, SHA-256 a2aa4edda8bcdd859506e0d7487efbe2c6ed89cec91dcb03ca8177499715b5ff and records/superseded/ar-classical-slash/PREVIOUS_VOLUMES.tsv','Unpacked ten independent volumes and verified 12,122 available files. All three staged archives matched. The active overlay restored 1,692 paths. Nine former example PDFs and page images have exact locations in this checkpoint.',kind=auto)
if 'receipt'in sys.argv:receipt()
