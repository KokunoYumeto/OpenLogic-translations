# SPDX-License-Identifier: MIT
"""Register the new scope of Arabic trial evidence and second inspections."""
from edits import *
from readerstat import rel,load
sup=R/'records/superseded'
def impact(add,manual):
 z=sup/'ar-fcenter/impact'
 for r in read(z.parent/'perm-final/INSPECTIONS.tsv'):
  pic=z.parent/'perm-final'/r['image']
  assert digest(pic)==r['image_sha256']
  add('perm-image-'+pic.stem,'conversion table detail',pic.stem,r['verdict'],rel(pic)+' '+digest(pic),r['observation']+' Inspected '+pic.name+' from the corrected isolated table.',manual)
 for r in read(z/'RASTERS.tsv'):
  p=z/r['image']
  assert digest(p)==r['image_sha256']
  result=r['status']if r['status'] in ['fail','pass']else 'finding'
  add('impact-'+p.stem,'earlier proof trial inspection',p.stem,result,rel(p)+' '+r['pdf_sha256'],r['observation']+' Image '+p.name+' in this trial.',manual)
 for t in ['complete','complete_machrek','debug']:
  before=sup/'ar-tables'
  trial=sup/'ar-before-item1'/t
  r=load(z/(t+'.json'));v=r['prior'];n=r['native']
  assert n['sha256']==digest(next(trial.glob('*.pdf'))) and n['misplaced_numbers']==2
  assert r['prior_sha256']==load(before/'builds'/t/'GATES.json')['pdf_sha256']
  assert sorted(int(row['page'])for row in read(before/('PAGE_RECORDS_'+t+'.tsv'))if row['verdict']!='pass')==sorted(v['flagged_pages']+([639,640] if t=='debug' else [672]))
  assert n['reversed_rules']==n['reversed_pairs']==n['sequent_reversals']==0
  add('second-issues-'+t,'sequent and item proof order',t,'fail',rel(z/(t+'.json'))+' '+r['prior_sha256'],f"On {len(v['flagged_pages'])} of {v['pages']} pages of the second {t} printing, the positional check found {v['sequent_reversals']} reversed sequents, {v['reversed_rules']} swapped premise groups and seven reversed item pairs. The separate table arrow check adds the permutation conversions.")
  m=read(z/(t+'_ITEMS.tsv'));assert len(m)==2 and all(x['verdict']=='finding' for x in m)
  add('stopped-label-'+t,'item number on inference',t+' '+m[0]['page'],'fail',rel(z/(t+'_ITEMS.tsv'))+' '+n['sha256'],f"Both proof numbers now appear at {m[0]['numeral_x_pt']} pt in {t}. The first label starts at {m[0]['rule_letter_x_pt']} pt on physical page {m[0]['page']}. These numerals were pulled left into the proof.")
  m=read(z/(t+'_CONVERSIONS.tsv'));bad=[r for r in m if r['verdict']!='pass']
  assert len(bad)==3 and len(m)==16
  add('stopped-rows-'+t,'conversion arrow order',t,'fail',rel(z/(t+'_CONVERSIONS.tsv'))+' '+n['sha256'],f"Of 16 arrows in the first full {t} trial, three precede their source proofs. The first such shaft starts at {bad[0]['shaft_x_pt']} pt on page {bad[0]['page']}. Thirteen reduction arrows follow the correct proof.")
  for group in ['perm-pilot','perm-final']:
   folder=sup/'ar-fcenter'/group
   f=folder/(t+'.tsv')
   if not f.exists():continue
   tests=[i for i in read(folder/'TRIALS.tsv')if i['target']==t]
   a=read(f);assert len(a)==3 and all(float(i['source_right_origin_pt'])<float(i['shaft_x_pt'])<float(i['point_x_pt'])and i['verdict']=='pass'for i in a)
   assert digest(folder/(t+'.pdf'))==tests[-1]['pdf_sha256']
   if group=='perm-final':assert digest(root/'open-logic-page-layout.sty')==tests[-1]['style_sha256']
   add(group+'-'+t,'isolated permutation conversions',t,'pass',rel(f)+' '+tests[-1]['pdf_sha256'],f"The {group} rendering for {t} places all three continuation arrows to the right of the respective source proof. The first shaft starts at {a[0]['shaft_x_pt']} pt with its point at {a[0]['point_x_pt']} pt.")
  for job in ['artrees','aritems']:
   f=D/'proof_tables'/t/(job+'-withdrawn.log')
   s=f.read_text()
   assert 'Fatal error occurred' in s or 'Errors, so I did not complete' in s
   add('withdrew-'+job+'-'+t,'intentional trial withdrawal',job+' '+t,'finding',rel(f)+' '+digest(f),f"Withdrew the {job} run of {t} after {s.count('Output written on ')} complete passes by suspending input dispatch in its disposable checkout. The final missing-input message records that stop.")
