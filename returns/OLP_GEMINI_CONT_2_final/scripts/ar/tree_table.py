# SPDX-License-Identifier: MIT
"""Keep the three conversion arrows after the source proof in the single normalization longtable."""
from edits import *
from pages import redact
def apply():
 z=D/'proof_tables'
 (z/'BEFORE_TABLE.tsv').write_bytes((D/'PRINTING.tsv').read_bytes())
 v=read(D/'PRINTING.tsv');r=v[1];p=root/r['file']
 assert digest(p)==r['after_sha256']
 original=p.read_bytes()
 add=Path(__file__).with_name('conversion.tex').read_bytes()
 assert b'OLPArCellAxiom' not in original
 p.write_bytes(original+b'\n'+add)
 r['after_sha256']=digest(p)
 r['reason']+=' In the single-column permutation conversion table, put all three continuation arrows after the proof on their row.'
 dump(D/'PRINTING.tsv',list(v[0]),[list(r.values())for r in v])
def cancelled():
 # Pause input dispatch in obsolete disposable trial directories only.
 for series in ['artrees','aritems']:
  for t in ['complete','complete_machrek','debug']:
   folder=Path(series,t,'locale/ar')
   p=folder/'content'
   assert not p.is_symlink() and p.is_dir() and not (folder/'held-content').exists()
   p.rename(folder/'held-content')
def receipts():
 for series in ['artrees','aritems']:
  for t in ['complete','complete_machrek','debug']:
   folder=Path(series,t)
   p=folder/'console'
   text=p.read_text(errors='replace')
   assert 'Fatal error occurred' in text or 'Errors, so I did not complete' in text
   dest=D/'proof_tables'/t
   f=dest/(series+'-withdrawn.log')
   f.write_text(redact(text))
   style=folder/'locale/ar/open-logic-page-layout.sty'
   assert read(D/'proof_tables'/('BEFORE_ITEM.tsv' if series=='artrees'else 'BEFORE_TABLE.tsv'))[1]['after_sha256']==digest(style)
   print(series,t,digest(f),len(re.findall('Output written on ',text)))
if __name__=='__main__':globals()[sys.argv[1]]()
