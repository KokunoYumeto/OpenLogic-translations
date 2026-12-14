# SPDX-License-Identifier: MIT
"""Check all proof endings, record close-up hashes, bind manual reviews, and locate proof-tree warnings."""
import csv,json,re,sys,subprocess,hashlib
from pathlib import Path as P
from inputs import digest
import fitz
D=P('run/records/ps')
B=P('run/releases/ps/builds/complete')
Q=D/'structure/qed/complete'
O=P('cp/records/ps/structure/qed/complete')
C=D/'complete'
C.mkdir(parents=True,exist_ok=True)
def load(p):return json.loads(p.read_text())
def read(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,header,lines):
 with p.open('w',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(header.split() if isinstance(header,str) else header)
  w.writerows(lines)
def report():
 g=load(B/'GATES.json')
 pdf=B/g['pdf']
 assert g['automatic_gate'] and g['pdf_sha256']==digest(pdf)
 assert g['pdf_sha256']!=load(P('cp/releases/ps/builds/complete/GATES.json'))['pdf_sha256']
 return pdf,g
def inspect():
 pdf,g=report()
 aux=P('psreaders/complete/locale/ps')/pdf.with_suffix('.aux').name
 info=load(Q/'QED.json')
 assert info['pdf_sha256']==g['pdf_sha256'] and info['aux_sha256']==digest(aux)
 assert info['equal_counts'] and not info['proof_page_flags']
 marks=read(Q/'QED.tsv')
 bindings=read(Q/'QED_BINDINGS.tsv')
 assert len(marks)==len(bindings)==info['located']==info['numbered_proofs']
 assert len({(q['page'],q['marker']) for q in marks})==len(marks)
 marks_by_end={(q['physical_end'],q['page_marker']):q for q in bindings}
 assert len(marks_by_end)==len(bindings)
 old={q['proof']:q for q in read(O/'QED_BINDINGS.tsv')}
 data=[]
 flags=[]
 for q in marks:
  assert q['sha256']==g['pdf_sha256']
  n,k=int(q['page']),int(q['marker'])
  b=marks_by_end[str(n),str(k)]
  assert b['start_end_order']=='within' and int(b['physical_start'])<=n<=int(b['next_proof_or_last_page'])
  if q['decision']=='left-clear':continue
  flags.append((str(n),str(k)))
  p=old.get(b['proof'])
  im=Q/'closeups'/f'page-{n:04d}-mark-{k:02d}.png'
  prior=O/'closeups'/f"page-{int(p['physical_end']):04d}-mark-{int(p['page_marker']):02d}.png" if p else None
  h=digest(prior) if prior and prior.exists() else ''
  data.append(['complete',n,k,h,digest(im),q['sha256'],b['proof'],p['physical_end'] if p else '',q['decision']])
 write(Q/'QED_DETAIL_MATCH.tsv','target page marker prior_sha256 sha256 pdf_sha256 proof prior_page flag',data)
 print('proof endings',len(marks),'flagged',flags,'equal crops',sum(x[3]==x[4] for x in data))
 print('largest horizontal fraction',max(float(q['fraction_from_left']) for q in marks))
 log=pdf.with_suffix('.log')
 assert digest(log)==g['saved_log_sha256']
 warnings=[(i,*m.groups()) for i,line in enumerate(log.read_text().splitlines(),1) if (m:=re.match(r'Package prooftrees Warning: Merging conflicting justifications for line (\d+)!.*?on input line (\d+)',line))]
 old_rows=read(P('cp/records/ps/PROOFTREES_complete.tsv'))
 prior=read(P('cp/releases/ps/builds/complete/PAGE_HEALTH.tsv'))
 health=read(B/'PAGE_HEALTH.tsv')
 found={q['image_sha256']:q['page'] for q in health}
 images=[]
 with fitz.open(pdf) as doc:
  for (i,proof,source),p in zip(warnings,old_rows,strict=True):
   assert (p['proof_line'],p['tex_input_line'])==(proof,source)
   n=int(p['physical_page'])
   assert prior[n-1]['image_sha256']==p['image_sha256']
   pg=int(found.get(p['image_sha256'],n))
   image=C/f'tableau-{pg:04d}.png'
   doc[pg-1].get_pixmap(dpi=155,alpha=False).save(image)
   images.append([i,proof,source,n,pg,health[pg-1]['image_sha256'],image.name,digest(image),g['pdf_sha256']])
 write(C/'TREE_DETAILS.tsv','log_line proof_line tex_input_line prior_page physical_page image_sha256 detail detail_sha256 pdf_sha256',images)
 print('Proof-tree details',[(r[0],r[4],r[6])for r in images])
def bind():
 pdf,g=report()
 flags=read(Q/'QED_DETAIL_MATCH.tsv')
 notes=read(Q/'QED_REVIEW.tsv')
 assert len(notes)==len(flags)==len({q['observations'] for q in notes})
 for v,q in zip(notes,flags,strict=True):
  assert v['verdict']=='pass' and (v['page'],v['marker'])==(q['page'],q['marker'])
  im=Q/'closeups'/f"page-{int(v['page']):04d}-mark-{int(v['marker']):02d}.png"
  assert digest(im)==q['sha256'] and q['pdf_sha256']==g['pdf_sha256']
 proof=read(D/'PROOFTREES_complete.tsv')
 for v,q in zip(proof,read(C/'TREE_DETAILS.tsv'),strict=True):
  assert v['verdict']=='pass' and all(v[k]==q[k] for k in ('pdf_sha256','physical_page','image_sha256','log_line','tex_input_line','proof_line'))
  assert digest(C/q['detail'])==q['detail_sha256']
  assert digest(B/'view'/f"{int(q['physical_page']):04d}.png")==q['image_sha256']
 print(len(notes),'endings and',len(proof),'tree annotations manually inspected and bound to',g['pdf_sha256'])
if __name__=='__main__':
 {'inspect':inspect,'bind':bind}[sys.argv[1]]()
