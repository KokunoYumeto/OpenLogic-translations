# SPDX-License-Identifier: MIT
"""Register individual supporting inspections and position tests after validating the reader's design evidence."""
import sys,csv
from pathlib import Path
sys.path.insert(0,'run/scripts')
from events import *
import stage_ar as stage
def record(t):
 d=D/'ar';l=R/'releases/ar';b=l/'builds'/t
 g=obj(b/'GATES.json')
 q=stage.verify_proofs(t,g); design=stage.verify_design(t,g)
 assert design['pass'] and q['pass']
 parent=d/'structure'
 data=parent/'qed'/t
 code=t+'-'
 rel=lambda p:str(p.relative_to(R))
 manual={(r['page'],r['marker']):r for r in read(data/'QED_REVIEW.tsv')}
 for k,(r,z) in enumerate(zip(read(data/'QED.tsv'),read(data/'QED_BINDINGS.tsv'),strict=True),1):
  key=(r['page'],r['marker'])
  assert r['sha256']==g['pdf_sha256'] and key==(z['physical_end'],z['page_marker']) and float(r['fraction_from_left'])<0.5
  ev=rel(data)+f"/QED_BINDINGS.tsv proof {k}, {z['anchor']}"
  where=f"{t} page {r['page']}, square {r['marker']}"
  if key in manual:
   why=manual[key]['observations']
   ev+=' and QED_REVIEW.tsv'
  else:
   assert r['decision']=='left-clear'
   why=f"The proof at {z['anchor']} starts on page {z['physical_start']} and ends on page {z['physical_end']}. The closing square at horizontal position {r['x0_pt']} pt and height coordinate {r['y0_pt']} pt is on the left and passes both ink checks."
  add(code+'endmark-'+str(k),'ar','proof completion and clearance',where,ev,why,kind=review if key in manual else auto)
 for name,cid,key in [('PROOFTREES','manual tableau-line review','verdict'),('WIDTH','visible box clearance','result')]:
  p=d/(name+'_'+t+'.tsv')
  if not p.exists() and not g['overfull'] and name=='WIDTH':continue
  for k,x in enumerate(read(p),1):
   assert x[key]=='pass' and x['pdf_sha256']==g['pdf_sha256']
   add(code+name.lower()+'-'+str(k),'ar',cid,t+' page '+x['physical_page'],rel(p)+' at log line '+x['log_line'],x['observations'],kind=review)
 p=parent/'math_tags/after'/(t+'-VIEWS.tsv')
 for k,r in enumerate(read(p),1):
  add(code+'tag-'+str(k),'ar','enlarged equation or table inspection',t+' '+r['pages'],rel(p)+' '+r['image_sha256'],r['observations'],kind=review)
 order=parent/'proof_order'
 for kind in ('PREMISES','LINKED','ITEMS','CONVERSIONS'):
  path=order/(t+'_after_'+kind+'.tsv') if kind!='CONVERSIONS' else order/'conversions'/(t+'.tsv')
  for i,r in enumerate(read(path),1):
   assert r['verdict']=='pass'
   if kind=='PREMISES':
    xs=list(map(float,r['premise_origins_x_pt'].split(',')))
    assert all(a<b for a,b in zip(xs,xs[1:]))
    note=f"The {r['rule']} premises begin at {r['premise_origins_x_pt']} pt on baselines {r['premise_baselines_y_pt']} pt. Their horizontal positions follow the original list."
   elif kind=='LINKED':
    note=f"At baseline {r['y_pt']} pt the first numbered reference leads to {r['first_destination']} and the second to {r['second_destination']}. The arrow points from the first to the second."
   elif kind=='ITEMS':
    note=f"Rule {r['rule']} has number {r['item']} at {r['numeral_x_pt']} pt, offset {r['origin_delta_pt']} pt from the rule letter. It stays with the inference at {r['baseline_pt']} pt."
   else:
    note=f"The {r['case']} at baseline {r['baseline_pt']} pt ends its source group at {r['source_right_origin_pt']} pt before the shaft at {r['shaft_x_pt']} pt. The head at {r['point_x_pt']} pt points right."
   add(code+kind.lower()+'-'+str(i),'ar','direction and order of '+kind.lower(),t+' page '+r['page'],rel(path)+f' entry {i}',note)
 tot=design['arrows']
 add(code+'sequent-order','ar','whole-reader alignment',t,rel(order/(t+'.json'))+' '+g['pdf_sha256'],f"Examined {tot:,} double arrows across {g['pages']} pages of {t}. All sequents retain their source order. All {design['rule_groups']} grouped rules, {design['linked_pairs']} implication pairs and {design['conversion_arrows']} conversions pass the positional checks.")
if __name__=='__main__':
 for t in sys.argv[1:]:record(t)
