# SPDX-License-Identifier: MIT
"""Keep the proof rows and the mixed-direction implication signs in their original mathematical order."""
from edits import *
from pages import redact
def apply():
 z=D/'proof_tables'
 a=read(z/'PRINTING_PRIOR.tsv')
 scripts=Path(__file__).parent
 trial=Path('ar_temp/artrees0')
 (z/'FIRST.tsv').write_bytes((D/'PRINTING.tsv').read_bytes())
 for t in ['debug','complete','complete_machrek']:
  notes=trial/t/'console'
  assert b'Output written on ' not in notes.read_bytes()
  (z/t/'HALTED.log').write_text(redact(notes.read_text(errors='replace')))
 for i,r in enumerate(a):
  f=r['file'];p=root/f
  assert digest(z/f)==r['after_sha256']
  b=(z/f).read_bytes()
  add=(scripts/['arrows.lua','scope.tex'][i]).read_bytes()
  p.write_bytes(b+(b'\n'if i==0 else b'')+add.replace(b'\n',b'\r\n'if b'\r\n'in b else b'\n'))
  r['after_sha256']=digest(p)
  r['reason']+=[' In ordinal addition and the Hartogs equivalence, enclose the seven paired cross-references with their implication arrows to keep the cited steps in proof order.',' Join the split sequent boxes, premises and rule labels in mathematical order through the end of each tree in right-to-left text. Set the language direction in the same scope so a mixed pair of assumption brackets retains an opening and a closing glyph.'][i]
 dump(D/'PRINTING.tsv',list(a[0]),[list(r.values())for r in a])
if __name__=='__main__':apply()
