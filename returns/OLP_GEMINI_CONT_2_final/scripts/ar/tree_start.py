# SPDX-License-Identifier: MIT
"""Seed the rerun from the matching converged job only. The script never copies a PDF, log or engine recorder to the new job."""
from edits import *
import shutil
def start():
 p=root/'open-logic-page-layout.sty'
 v=read(D/'PRINTING.tsv')
 assert digest(p)==v[1]['after_sha256'] and p.stat().st_nlink==1
 fix=Path(__file__).parent/'scope0.tex'
 lines=p.read_bytes()
 assert lines.endswith(b'\n') and b'\\OLPArOldAxiom' not in lines
 a=lines+fix.read_bytes().replace(b'\n',b'\r\n'if b'\r\n'in lines else b'\n')
 old=D/'proof_tables'
 old.mkdir(exist_ok=True)
 (old/'PRINTING_PRIOR.tsv').write_bytes((D/'PRINTING.tsv').read_bytes())
 (old/p.name).write_bytes(lines)
 p.write_bytes(a)
 m=root/v[0]['file']
 assert digest(m)==v[0]['after_sha256'] and m.stat().st_nlink==1
 (old/m.name).write_bytes(m.read_bytes())
 m.write_bytes(m.read_bytes()+b'\n'+fix.with_name('hypothesis.lua').read_bytes())
 v[0]['after_sha256']=digest(m)
 v[0]['reason']+=' Use the mathematical bracket pair on the one assumption in the existential rule that mixes text delimiters with a mathematical superscript.'
 v[1]['after_sha256']=digest(p)
 v[1]['reason']+=' Keep each proof in left-to-right order from the first axiom through the printed tree in a right-to-left text box. Otherwise a separated succedent moves before the antecedent and a two-premise rule may exchange its premises.'
 dump(D/'PRINTING.tsv',list(v[0]),[list(i.values())for i in v])
 rows=[]
 for t in ('complete','complete_machrek','debug'):
  prior=Path('arfinal',t,'locale/ar')
  d=Path('ar_temp/passTrees',t);d.mkdir(parents=True,exist_ok=True)
  rec=json.loads((R/'releases/ar/builds'/t/'NATIVE.json').read_text())
  pdf=prior/rec['pdf']
  assert digest(pdf)==rec['sha256'] and digest(prior/p.name)==digest(old/p.name)
  for ext in ['aux','toc','bbl','out','pcr','thm']+(['prb']if t!='debug'else []):
   x=pdf.with_suffix('.'+ext);y=d/x.name
   shutil.copyfile(x,y)
   assert digest(y)==digest(x)
   arc=old/t;arc.mkdir(exist_ok=True)
   shutil.copyfile(x,arc/x.name)
   rows.append([t,digest(pdf),x.name,x.stat().st_size,digest(x)])
 dump(old/'INPUTS.tsv','target native_seed_pdf_sha256 auxiliary bytes sha256'.split(),rows)
 print('Style',digest(p),'seeds',len(rows))
if __name__=='__main__':start()
