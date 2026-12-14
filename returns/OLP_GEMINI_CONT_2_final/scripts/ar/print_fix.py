# SPDX-License-Identifier: MIT
"""Layer the label clearance and manual tag changes onto the measured name, table and diagram adjustments."""
from edits import *
from st_tag_fix import repair
loc=Path(__file__).parent
fn='open-logic-latin-name-direction.lua'
style='open-logic-page-layout.sty'
def adjust():
 a=read(D/'progress/arprint/PRINTING.tsv')[0]
 ext=b'\n'.join((loc/x).read_bytes() for x in ('loop.lua','node.lua','olref_scope.lua'))
 p=root/fn
 if not p.read_bytes().endswith(ext):
  prev=p.read_bytes().removesuffix(b'\n'+(loc/'loop.lua').read_bytes())
  assert hashlib.sha256(prev).hexdigest()==a['after_sha256']
  y=p.with_suffix('.new')
  y.write_bytes(prev+b'\n'+ext)
  y.replace(p)
 assert hashlib.sha256(p.read_bytes()[:-len(ext)-1]).hexdigest()==a['after_sha256']
 s=root/style
 repair(s)
 if b'\r\n' in (original/style).read_bytes() and not b'\r\n' in s.read_bytes():s.write_bytes(s.read_bytes().replace(b'\n',b'\r\n'))
 out=[[fn,a['before_sha256'],digest(p),a['reason'].replace('the diagram coordinates','the two-model diagram coordinates')+' In the separate filtration drawing shift the two adjacent nodes 10 pt right so the lower self-loop clears the equality label. Widen the Machrek branch spacing to 0.95 cm to clear both negated labels. Give the 29 references in aligned proofs their own left-to-right box.'],
      [style,digest(original/style),digest(s),'Group mathematical and named modal tags with both delimiters using the automatic numbering direction. Preserve the prose tag renderer.']]
 dump(D/'PRINTING.tsv','file before_sha256 after_sha256 reason'.split(),out)
if __name__=='__main__':adjust()
