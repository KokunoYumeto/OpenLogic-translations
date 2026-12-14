# SPDX-License-Identifier: MIT
"""Bind the observed rule clearances, excluded-middle arguments and missing proof endings."""
from checks import *
def margins(first=False):
 import build_first_margin as f
 before=obj(f.f/'MARGINS.json')
 assert before['sha256']==sha(f.pdf) and before['aux_sha256']==sha(f.first)
 assert before['boxes_sha256']==sha(f.f/'MARGIN_BOXES.tsv')
 oldnotes={int(r['id']):r for r in read(f.f/'MARGIN_BOXES.tsv')}
 displaced={x['id']:x for x in f.m.position_data(f.first)[1]if abs(x['x']-x['expected'])>1}
 assert len(displaced)==before['wrong_side_position']==25
 if first:
  for i,x in displaced.items():
   m=oldnotes[i]
   assert x['x']==int(m['x_sp']) and x['page']==int(m['page'])
   root='records/superseded/ar-classical-terminal/debug/margins/'
   evidence=root+'MARGIN_BOXES.tsv and MARGINS.json, PDF '+before['sha256']
   why=f"First print page {x['page']} used a stale position for note {i}, anchor {m['anchor_id']}. The horizontal origin was {x['x']} scaled points and the intended margin required {x['expected']}."
   log('anchor-before-'+str(i),'first diagnostic note position',f.p.name,evidence,why,'finding',auto)
  return
 final=obj(f.d/'MARGINS.json')
 assert final['flags']==0 and final['sha256']==sha(f.d/f.p.name)
 assert final['boxes_sha256']==sha(f.d/'MARGIN_BOXES.tsv')
 path=d/'toolchain/MARGIN_RECOVERY.tsv'
 rows=read(path)
 assert len(rows)==len(displaced)
 notes={int(r['id']):r for r in read(f.d/'MARGIN_BOXES.tsv')}
 for k,r in enumerate(rows,1):
  i=int(r['id'])
  prev=displaced.pop(i)
  assert r['previous_pdf_sha256']==before['sha256'] and r['final_pdf_sha256']==final['sha256']
  assert int(r['previous_x_sp'])==prev['x'] and abs(int(r['final_x_sp'])-int(r['final_expected_x_sp']))<=1
  n=notes[i]
  assert n['x_sp']==r['final_x_sp'] and n['page']==r['final_page'] and int(n['glyphs'])>0
  evidence=f"records/ar-classical/toolchain/MARGIN_RECOVERY.tsv entry {k}, builds/debug/MARGIN_BOXES.tsv and MARGINS.json, PDF "+final['sha256']
  why=f"Note {i} now lies on page {n['page']} at {n['x_sp']} scaled points, within one scaled point of its intended origin. Its {n['glyphs']} glyphs lie in the margin, clear of the text and other notes."
  log('anchor-final-'+str(i),'recalibrated diagnostic position',f.p.name,evidence,why,kind=auto)
 assert not displaced
def legibility(area,name,pagefield,n):
 folder=d/area
 records=read(folder/name)
 views={x['crop']:x for x in read(folder/'OBSERVATIONS.tsv')}
 assert len(views)==len(records)==n
 for r in records:
  t=r['target'];pg=r[pagefield];crop=r['crop']
  v=views.pop(crop)
  assert v['verdict']=='clear' and len(v['observation'])>=30
  assert v['crop_sha256']==sha(folder/crop)==r['crop_sha256']
  g=obj(l/'builds'/t/'GATES.json')
  assert g['pdf_sha256']==r['pdf_sha256'] and g['automatic_gate']
  evidence=f"records/ar-classical/{area}/{name}, OBSERVATIONS.tsv and {crop} "+r['crop_sha256']
  if 'discharge_numbers' in r:
   assert r['discharge_numbers']=='2,3,1'and r['source_lines']=='222-249'
   assert sha(Path('work/locale/ar-classical')/r['file'])==r['file_sha256']
   assert float(r['first_contradiction_y'])<float(r['second_contradiction_y'])<float(r['joint_contradiction_y'])
   why=v['observation']+" Lines 222–249 of the native proof use discharge numbers 2, 3 and 1 in that order."
   subject='nested proof layout'
  else:
   gap=r['word_box_to_rule_center_bp']
   subject='table header and rule' if gap else 'state name and head' if r['subject']=='tape' else 'resolved margin label'
   if gap:assert float(gap)>0
   why=v['observation']+(f" The word box ends {gap} PDF points above the centre of the rule." if gap else '')
  log('clearance-'+crop[:-4],subject,g['pdf']+' p. '+pg,evidence,why)
 assert not views
def terminals():
 b=d/'toolchain/ending_trials'
 compared=read(b/'TERMINALS.tsv')
 assert len(compared)==27
 for t in ('complete','debug'):
  folder=l/'builds'/t
  g=obj(folder/'GATES.json')
  before=read(b/('BEFORE_'+t+'.tsv'))
  entries=[r for r in compared if r['target']==t]
  assert len(entries)==len(before)==(14 if t=='complete'else 13)
  assert [{k:r[k]for k in x} for x,r in zip(before,entries,strict=True)]==before
  ids=[r['proof']for r in entries]
  assert len(set(ids))==len(entries)
  text=(folder/Path(g['pdf']).with_suffix('.log').name).read_text().splitlines()
  assert ['OLP-AC-PROOF-END='+n for n in ids]==[x for x in text if x.startswith('OLP-AC-PROOF-END=')]
  for r in entries:
   assert r['saved_log_sha256']==g['saved_log_sha256'] and r['pdf_sha256']==g['pdf_sha256']
   assert r['result']=='pass' and text[int(r['event_line'])-1]=='OLP-AC-PROOF-END='+r['proof']
  basis='records/ar-classical/toolchain/ending_trials/BEFORE_'+t+'.tsv and TERMINALS.tsv '+sha(b/'TERMINALS.tsv')+', prior auxiliary file '+before[0]['previous_aux_sha256']
  why=f"The prior auxiliary file has {len(ids)} proof writes without an insertion point. The new engine trace activates the vertical ending exactly at proofs "+', '.join(ids)+f". The new auxiliary file has no such writes. The signs all fall in their numbered proof intervals at {entries[0]['x0_pt']} PDF points from the left."
  log('vertical-terminal-'+t,'auxiliary proof closure trace',g['pdf'],basis,why,kind=auto)
if __name__=='__main__':
 if '--first' in sys.argv:
  margins(True)
  sys.exit()
 margins()
 legibility('toolchain/rims','FINAL.tsv','physical',9)
 legibility('structure/justifications/joint','LOCATIONS.tsv','page',4)
 terminals()
