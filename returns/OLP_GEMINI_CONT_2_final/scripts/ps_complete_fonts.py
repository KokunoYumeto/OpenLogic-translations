# SPDX-License-Identifier: MIT
"""Join the linked-PDF and source-font inventories after both new builds.
Only the two hash-verified standalone targets retain their CP09 rows.
"""
from collections import Counter
import csv,json,hashlib,re,sys
from pathlib import Path as P
import fitz
from inputs import digest
CP=P('cp')
RUN=P('run')
R=RUN/'records'
O=R/'toolchain'
PS=R/'ps'
SRC=P('runtime/work')
def read(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,header,lines):
 with p.open('w',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(header.split() if isinstance(header,str) else header)
  w.writerows(lines)
def sha(b):return hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_text())
def key(p):return (p['source'],p['path'])
old=read(CP/'records/toolchain/FONTS_ps.tsv')
installed={key(p):p for p in read(O/'FONT_RESTORE_ps.tsv')}
maps={p['path']:p for p in read(O/'MAP_REPLAY.tsv')}
def verify(t):
 d=RUN/'releases/ps/builds'/t
 g=load(d/'GATES.json')
 assert g['automatic_gate'] and g['olp_links'] and g['pdf_sha256']==digest(d/g['pdf'])
 inherited=t in ('basics','sets')
 if inherited:
  assert digest(d/g['pdf'])==digest(CP/'releases/ps/builds'/t/g['pdf'])
  rows=[p for p in old if p['target']==t]
  assert digest(d/'FONTS.tsv')==digest(CP/'releases/ps/builds'/t/'FONTS.tsv')
 else:
  pdf=P('psreaders')/t/'locale/ps'/g['pdf']
  assert digest(pdf)==g['pdf_sha256'] and digest(pdf.with_suffix('.xdv'))==g['xdv_sha256']
  rows=read(PS/t/'FONT_INPUTS.tsv')
 assert rows and all(x['target']==t for x in rows)
 assert len(rows)==len(set(map(key,rows)))
 table={int(x['object']):x for x in read(d/'FONTS.tsv')}
 seen=set()
 proof=[]
 for row in rows:
  prev=installed[key(row)]
  assert int(row['bytes'])==int(prev['installed_bytes'])
  assert row['source'] in ['generated TeX maps','supplied TeX distribution']
  if row['source']=='generated TeX maps':
   replay=maps[row['path']]
   assert replay['result']=='pass' and replay['active_commands_sha256']==replay['second_root_commands_sha256']
   assert row['sha256']==(prev['expected_sha256'] if inherited else replay['active_sha256'])
   if not inherited: assert digest(SRC/'texmf-var'/row['path'])==row['sha256']
   note='CP09 standalone map' if inherited else 'Current generated map verified by second-directory build'
  else:
   assert digest(SRC/'texroot/usr/share'/row['path'])==row['sha256']==prev['expected_sha256']==prev['installed_sha256']
   note='CP09 and restored file agree'
  ids=[int(n) for n in row['pdf_objects'].split(',') if n]
  names=[n for n in row['pdf_names'].split(',') if n]
  for n,name in zip(ids,names,strict=True):
   assert n not in seen and name==table[n]['name'];seen.add(n)
  proof.append((t,g['pdf_sha256'],row['path'],row['sha256'],prev['expected_sha256'],len(ids),note))
 with fitz.open(d/g['pdf']) as doc:
  actual={n[0]:n[3] for page in doc for n in page.get_fonts()}
  assert set(actual)==set(table)==seen
  for n,name in actual.items():
   b=doc.extract_font(n)[-1]
   assert table[n]['name']==name and table[n]['embedded']=='yes'
   assert b and sha(b)==table[n]['font_sha256']
 fam=read(PS/'toolchain'/f'FAMILIES_{t}.tsv')
 assert len(fam)==16
 for row in fam:
  assert row['sha256']==digest(SRC/'texroot/usr/share'/row['file'])
  assert all(int(n) in table for n in row['pdf_objects'].split(',') if n)
 no_map=[re.sub(r'^[A-Z]{6}\+','',p['name']) for p in table.values() if p['to_unicode']!='yes']
 print(t,'inputs',len(rows),'subsets',len(table),'no explicit Unicode map',no_map,flush=True)
 return rows,proof,[t,g['pdf_sha256'],len(rows),len(table),sum(bool(q['pdf_objects']) for q in fam),len(no_map),','.join(no_map),'CP09' if inherited else 'fresh build']
if __name__=='__main__':
 targets=sys.argv[1:] or ['basics','sets','complete','debug']
 records=[verify(t) for t in targets]
 if len(records)==4 and set(targets)=={'basics','sets','complete','debug'}:
  data=[list(q.values()) for group,_,_ in records for q in group]
  header=list(old[0])
  write(O/'FONTS_ps.tsv',header,data)
  write(O/'FONTS.tsv',['edition',*header],[['ps',*v] for v in data])
  write(PS/'toolchain/FONT_BINDINGS.tsv','target pdf_sha256 path input_sha256 cp09_sha256 embedded_objects basis',[p for _,group,_ in records for p in group])
  write(PS/'toolchain/FONT_SUMMARY.tsv','target pdf_sha256 inputs embedded_objects family_faces_embedded no_to_unicode fonts_without_explicit_unicode_map generation',[p for _,_,p in records])
