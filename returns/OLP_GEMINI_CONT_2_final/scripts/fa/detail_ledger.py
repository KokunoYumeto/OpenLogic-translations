# SPDX-License-Identifier: MIT
"""Cross-check every recorded proof end against its source anchor, page, left position and visual evidence."""
from checks import *
import re
def proofs(t):
 b=l/'builds'/t;v=d/'structure';q=v/'qed'/t
 g=obj(b/'GATES.json')
 h=g['pdf_sha256'];src=g['source_pdf_sha256']
 r=obj(b/'READER_CHECKS.json')
 assert src==r['source_pdf_sha256'] and h==r['pdf_sha256']
 close={(x['page'],x['marker']):x for x in read(q/'QED_REVIEW.tsv')}
 count=0
 for binding,ink,measure in zip(read(q/'QED_BINDINGS.tsv'),read(q/'QED.tsv'),read(q/'CLEARANCE.tsv'),strict=True):
  j=binding['proof'];page=ink['page'];marker=ink['marker']
  assert page==measure['page']==binding['physical_end']and marker==measure['marker']==binding['page_marker']
  assert h==ink['sha256'] and measure['result']=='pass' and measure['inner_pixels']=='0'and measure['in_first_fifth']=='True'
  assert int(binding['physical_start'])<=int(page)<=int(binding['next_proof_or_last_page']) and binding['start_end_order']=='within'
  direct=close.pop((page,marker),None)
  assert bool(direct)==(ink['decision']!='left-clear')
  pos=measure['outer_gap_capped_2.5pt']
  why=f"Proof {j}, anchor {binding['anchor']}, begins at physical page {binding['physical_start']}. Its end is marker {marker} at {ink['x0_pt']} pt from the left on {page}. Rim clearance {pos} pt"+(' or greater' if float(pos)==2.5 else '')+'.'
  basis=f"records/fa/structure/qed/{t}/QED_BINDINGS.tsv, QED.tsv and CLEARANCE.tsv, entry {j}"
  if direct:
   assert direct['verdict']=='pass'
   why+=' '+direct['observations'];basis+=', QED_REVIEW.tsv'
  log('end-'+t+'-'+j,'end mark and proof binding',g['pdf']+' physical '+page,basis,why,kind=review if direct else auto)
  count+=1
 assert not close and count==r['left_endings']
 for i,row in enumerate(read(v/'proof_order'/f'{t}_VISUAL.tsv'),1):
  assert row['verdict']=='pass'
  pagelist=', '.join(dict.fromkeys(row['physical_pages'].split(',')))
  log('detail-'+t+'-'+str(i),row['group']+' detail sheet',g['pdf']+' pages '+pagelist,'records/fa/structure/proof_order/'+t+'_VISUAL.tsv, '+row['sheet']+' '+row['image_sha256'],row['observations'])
 if t not in ['complete','debug']:return
 pairs=read(b/'ITEM_ARROWS.tsv')
 assert len(pairs)==7
 for j,x in enumerate(pairs,1):
  assert x['pdf_sha256']==h and x['source_pdf_sha256']==src and x['verdict']=='pass'
  assert float(x['left_numeral_x_pt'])<float(x['arrow_x_pt'])<float(x['right_numeral_x_pt'])
  a=x['left_anchor'];c=x['right_anchor']
  why=f"At baseline {x['baseline_pt']} pt the left numeral at {x['left_numeral_x_pt']} pt links to {a} on {x['left_page']}, the right numeral at {x['right_numeral_x_pt']} pt to {c} on {x['right_page']}. The intervening arrow starts at {x['arrow_x_pt']} pt."
  log('linked-'+t+'-'+str(j),'numbered implication order',g['pdf']+' p. '+x['page'],f'builds/{t}/ITEM_ARROWS.tsv, entry {j}, PDF '+h,why,kind=auto)
 if t=='debug':
  m=obj(b/'MARGINS.json');stats=read(b/'MARGINS.tsv')
  assert m['sha256']==h and m['source_pdf_sha256']==src and not m['flags'] and m['pages']==len(stats)==g['pages']
  assert sum(int(x['placements'])for x in stats)==m['placements']
  log('margin-ledger','final diagnostic margins',g['pdf'],'builds/debug/MARGINS.tsv '+sha(b/'MARGINS.tsv')+' and MARGIN_BOXES.tsv',f"All {m['placements']:,} placed notes are accounted for over {len(stats)} pages. No boxed note falls outside the sheet or in the body. All {m['metrics']-m['placements']} preliminary measurements are paired with placed notes.",kind=auto)
def warnings():
 folder=d/'structure/justifications'
 views={x['crop']:x for x in read(folder/'VIEWS.tsv')}
 assert len(views)==10
 for x in read(folder/'WARNINGS.tsv'):
  t=x['target'];g=obj(l/'builds'/t/'GATES.json')
  assert g['pdf_sha256']==x['pdf_sha256'] and g['saved_log_sha256']==x['saved_log_sha256']
  n=x['crop'];v=views.pop(n)
  assert v['verdict']=='clear' and sha(folder/n)==x['crop_sha256']==v['crop_sha256']
  assert float(x['left_reference_x'])<float(x['right_reference_x'])
  log('fork-'+n[:-4],'tableau branch reasons',g['pdf']+' p. '+x['page']+' row '+x['proof_row'],'records/fa/structure/justifications/WARNINGS.tsv, log line '+x['engine_log_line']+', '+n+' '+x['crop_sha256'],v['observation'])
 assert not views
if __name__=='__main__':
 for t in sys.argv[1:]:
  if t=='warnings':warnings()
  else:proofs(t)
