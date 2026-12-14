# SPDX-License-Identifier: MIT
"""Collect unchanged reference data for the next builds and apply three tested printing interventions."""
from table_space import *
import shutil
def fix():
 fn='open-logic-latin-name-direction.lua'
 b=(original/fn).read_bytes()
 loc=Path(__file__).parent
 parts=[(loc/'name_scope.lua').read_bytes(),(loc/'diagram.lua').read_bytes(),block().encode()]
 after=b+b'\n'+b'\n'.join(parts)
 p=root/fn
 assert p.read_bytes() in [b,after]
 if p.read_bytes()!=after:
  temp=p.with_suffix('.patched')
  temp.write_bytes(after);temp.replace(p)
 assert (original/fn).read_bytes()==b
 dump(D/'PRINTING.tsv','file before_sha256 after_sha256 reason'.split(),[[fn,hashlib.sha256(b).hexdigest(),digest(p),'Group all 25 Polish surname occurrences in the many-valued logic source and the two Latin names in the Péter biography in the correct visual direction. Allow two points above the two-model diagram. Provide a 5.5 pt strut for ten table rows with descending dots. The translated input tokens and the diagram coordinates remain unchanged.']])
 a=[]
 for t in ['complete','complete_machrek','debug']:
  base=Path('arbuilds' if t=='debug' else 'arfixed',t,'locale/ar')
  q=base/('open-logic-'+t.replace('_','-')+'-ar.pdf')
  g=json.loads((R/'releases/ar/builds'/t/'NATIVE.json').read_text())
  assert digest(q)==g['sha256']
  out=Path('ar_temp/passArchived',t);out.mkdir(exist_ok=True,parents=True)
  for ext in ['.aux','.toc','.bbl']:
   src=q.with_suffix(ext)
   shutil.copyfile(src,out/src.name)
   assert digest(out/src.name)==digest(src)
   a.append([t,g['sha256'],src.name,digest(src)])
 dump(D/'PRINTING_INPUTS.tsv','target previous_pdf_sha256 seed sha256'.split(),a)
if __name__=='__main__':fix()
