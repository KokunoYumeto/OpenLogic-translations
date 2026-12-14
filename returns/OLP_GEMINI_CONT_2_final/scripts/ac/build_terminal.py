# SPDX-License-Identifier: MIT
"""Identify earlier ntheorem writes without a position and verify their final printed squares."""
from reader_common import *
from build_marks_record import OUT
def roman(n):
 text=''
 for k,c in [(1000,'m'),(900,'cm'),(500,'d'),(400,'cd'),(100,'c'),(90,'xc'),(50,'l'),(40,'xl'),(10,'x'),(9,'ix'),(5,'v'),(4,'iv'),(1,'i')]:
  a,n=divmod(n,k)
  text+=a*c
 return text
def blank_positions(p):
 entries=[]
 pattern=re.compile(r'^\\global\\def\\mark([ivxlcdm]+)proof\{\\kern 0\.6em\\openbox \}$')
 for i,line in enumerate(p.read_text().splitlines(),1):
  m=pattern.match(line)
  if m:entries.append((i,m[1],line))
 return entries
def previous(t):
 p,b,d=paths(t)
 earlier=Path('run/records/superseded/ar-classical-mark')/t
 m=load(earlier/'reader/marks/QED.json')
 assert m['pdf_sha256']==sha(earlier/p.name)
 aux=b/'passes/1'/p.with_suffix('.aux').name
 prior=Path('acmarkwarm')/t/'locale/ar-classical'/aux.name
 assert sha(prior)==m['aux_sha256']==next(r['sha256'] for r in read(earlier/'SEEDS.tsv') if r['file']==aux.name)
 ids={roman(i):i for i in range(1,m['numbered_proofs']+1)}
 rows=[[t,m['pdf_sha256'],m['aux_sha256'],i,k,ids[n],line] for i,n,line in blank_positions(prior)for k in [p.name]]
 assert len(rows)==m['numbered_proofs']-m['located'] and len(rows)==len(set(x[5]for x in rows))
 return rows,m
def audit(t):
 p,b,d=paths(t)
 old,m=previous(t)
 target=R/'structure/qed'/t
 now=load(target/'QED.json')
 log=d/p.with_suffix('.log').name
 g=load(d/'GATES.json')
 assert g['pdf_sha256']==now['pdf_sha256']==sha(d/p.name)
 assert g['saved_log_sha256']==sha(log) and now['aux_sha256']==sha(p.with_suffix('.aux'))
 assert m['numbered_proofs']==now['numbered_proofs']==now['located'] and now['equal_counts'] and not now['proof_page_flags']
 assert not blank_positions(p.with_suffix('.aux'))
 positions=[(i,int(line.split('=')[1]))for i,line in enumerate(log.read_text().splitlines(),1)if line.startswith('OLP-AC-PROOF-END=')]
 assert [j for i,j in positions]==[x[5]for x in old]
 lookup={int(x['proof']):x for x in read(target/'QED_BINDINGS.tsv')}
 boxes={(x['page'],x['marker']):x for x in read(target/'QED.tsv')}
 clearance={(x['page'],x['marker']):x for x in read(target/'CLEARANCE.tsv')}
 for orig,(i,j) in zip(old,positions,strict=True):
  b=lookup[j]
  key=b['physical_end'],b['page_marker']
  box=boxes[key];c=clearance[key]
  assert b['start_end_order']=='within' and c['result']=='pass' and c['in_first_fifth']=='True'
  assert box['sha256']==now['pdf_sha256'] and int(box['inner_ink'])==0 and abs(float(box['x0_pt'])-74.306)<.01
  yield orig+[now['pdf_sha256'],g['saved_log_sha256'],i,b['anchor'],*key,box['x0_pt'],box['y0_pt'],c['outer_gap_capped_2.5pt'],c['result']]
if __name__=='__main__':
 early='target previous_pdf_sha256 previous_aux_sha256 previous_aux_line pdf proof unresolved_write'
 if '--before'in sys.argv:
  for t in BOOKS:
   rows,m=previous(t)
   dump(OUT/f'BEFORE_{t}.tsv',early,rows)
   print(t,len(rows),'unused zero-position writes')
 else:dump(OUT/'TERMINALS.tsv',early+' pdf_sha256 saved_log_sha256 event_line anchor page marker x0_pt y0_pt outer_gap_capped_2.5pt result',[r for t in BOOKS for r in audit(t)])
