# SPDX-License-Identifier: MIT
"""Record the additional faults confirmed in the boxed left-to-right proofs."""
from edits import *
from collect_views import collect
pairs=[
(88,78,'A sequent in the display separates the arrow from the formulas on its right.'),
(89,79,'In the boxed structural rules, the arrow trails the succedent.'),
(100,91,'The conjunction introduction places its second premise before its first.'),
(101,92,'Implication elimination exchanges the positions of the two premises.'),
(177,165,'The split logical sequent puts its arrow after the right side.'),
(178,166,'The formula meant to follow the sequent arrow instead precedes it in the boxed display.'),
(190,180,'The sequent rule in the proof box needs the right-hand formula moved after its arrow.'),
(193,181,'The two premises above the inference bar run in reverse order.'),
(194,182,'The rule in the text box exchanges the printed premises.'),
(195,183,'The branch carrying the discharge label appears on the wrong side in existential elimination.'),
(454,433,'The two sides joined by the sequent arrow print out of mathematical order.'),
(518,497,'In the modal box the separated sides of the inference read in reverse order.'),
(537,513,'The first and second premise of a boxed inference exchange positions.'),
(538,514,'A multi-premise rule inside the text box has the opposite branch order to its source.')]
for t in ('complete','complete_machrek','debug'):
 notes={z[t=='debug']:z[2]for z in pairs}
 if t=='debug':notes[434]='The continuation of the implication rules exchanges the two parts of the sequent.' 
 for p in sorted((D/'views'/t).glob('*.tsv')):
  a=read(p)
  for r in a:
   i=int(r['page'])
   if i in notes:
    r['verdict']='fail'
    r['observations']=notes.pop(i)+' Recheck the entire proof after isolating its direction. Earlier observation — '+r['observations']
  dump(p,list(a[0]),[list(x.values())for x in a])
 assert not notes,notes
 collect(t)
