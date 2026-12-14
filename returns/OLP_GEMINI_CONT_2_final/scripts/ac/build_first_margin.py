# SPDX-License-Identifier: MIT
"""Keep every first-print diagnostic displacement and follow its numbered note into the final margin."""
from reader_common import *
import build_margin as m
base=Path('run/records/superseded/ar-classical-terminal/debug')
f=base/'margins'
p,b,d=paths('debug')
pdf=base/p.name
first=b/'passes/1'/p.with_suffix('.aux').name
def second():
 from collections import Counter
 import shutil
 q=b/'passes/2'/p.name
 dest=base/'pass2'
 aux=q.with_suffix('.aux')
 scratch=Path('ac_temp/margin/follow')
 if not (scratch/'MARGINS.json').exists():
  stats=m.check(q,aux,scratch)
  m.pairing(aux,scratch,stats)
 a=load(scratch/'MARGINS.json')
 assert sha(q)==a['sha256'] and sha(aux)==a['aux_sha256'] and not a['flags']
 dest.mkdir(exist_ok=True)
 copy=dest/q.name
 if not copy.is_file():shutil.copyfile(q,copy)
 assert sha(copy)==a['sha256']
 for path in ('MARGINS.json','MARGINS.tsv','MARGIN_BOXES.tsv','MARGIN_METRICS.tsv'):
  shutil.copyfile(scratch/path,dest/path)
 assert sha(dest/'MARGINS.tsv')==a['margins_sha256'] and sha(dest/'MARGIN_BOXES.tsv')==a['boxes_sha256']
 changes=[];previous=sha(first)
 for i,(u,v)in enumerate(zip(first.read_text().splitlines(),aux.read_text().splitlines(),strict=True),1):
  if u==v:continue
  kind=u.split('{',1)[0]
  assert kind==v.split('{',1)[0] and kind in (r'\OLPMarginMetricVTwo',r'\zref@newlabel')
  changes.append([i,kind,u,v,previous,a['aux_sha256']])
 assert Counter(x[1]for x in changes)=={r'\OLPMarginMetricVTwo':11,r'\zref@newlabel':34}
 dump(dest/'ADJUSTED.tsv','line field previous final previous_aux_sha256 second_aux_sha256',changes)
 print(len(changes),'lines changed in the auxiliary, all related to note positions')
def archive():
 a=m.check(pdf,first,f)
 assert a['sha256']==load(base/'reader/marks/QED.json')['pdf_sha256']
 assert a['aux_sha256']==load(base/'reader/marks/QED.json')['aux_sha256']
 bad=[int(r['page'])for r in read(f/'MARGINS.tsv') if any(int(r[k]) for k in m.FLAGS)]
 assert bad==[113,114,118,119,210,211]
 print('First-print displacements on',bad)
def compare():
 h=load(f/'MARGINS.json')
 k=load(d/'MARGINS.json')
 j=load(base/'pass2/MARGINS.json')
 assert j['sha256']==sha(base/'pass2'/p.name) and not j['flags']
 assert j['aux_sha256']==k['aux_sha256']
 for path in ('MARGINS.tsv','MARGIN_BOXES.tsv'):
  assert sha(base/'pass2'/path)==sha(d/path)
 assert h['sha256']==sha(pdf) and h['aux_sha256']==sha(first)
 assert k['sha256']==sha(d/p.name) and k['aux_sha256']==sha(p.with_suffix('.aux')) and not k['flags']
 raw,moved=m.position_data(first)
 final,placed=m.position_data(p.with_suffix('.aux'))
 lookup={x['id']:x for x in placed}
 assert {x['id'] for x in moved}==set(lookup)
 rows=[]
 for x in moved:
  if abs(x['x']-x['expected'])<=1:continue
  j=x['id'];y=lookup[j]
  assert raw[j][:3]==final[j][:3] and abs(y['x']-y['expected'])<=1
  rows.append([j,x['page'],x['key'],x['x'],x['expected'],y['page'],y['key'],y['x'],y['expected'],h['sha256'],k['sha256']])
 assert len(rows)==25
 dump(R/'toolchain/MARGIN_RECOVERY.tsv','id previous_page previous_anchor previous_x_sp expected_x_sp final_page final_anchor final_x_sp final_expected_x_sp previous_pdf_sha256 final_pdf_sha256',rows)
 print(len(rows),'initial displacements corrected by subsequent prints')
if __name__=='__main__':
 if '--first' in sys.argv:archive()
 elif '--second' in sys.argv:second()
 else:compare()
