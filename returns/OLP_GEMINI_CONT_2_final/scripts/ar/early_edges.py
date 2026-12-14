# SPDX-License-Identifier: MIT
"""Direct inspection of the enlarged first-pass diagrams. Run after print_geometry.sh for each profile."""
from edits import *
e=R/'records/superseded/ar-reprint1/edges'
notes={
'complete':('The vertical of the final bracket after \\(w_3\\) is at left of the entire upper arc. The lower arrowhead points back toward \\(w_4\\) and clears the endpoint of the other arrow.','The small \\(q\\) descenders below \\(000\\) and \\(010\\) occupy white space above the next two nodes. The six solid arrows and the dotted extensions are distinct.'),
'complete_machrek':('The bracket after the eastern \\(٣\\) has a clear white strip to the upper left of the arc. Both fork arrows point to the separate circles at right.','All four three-digit circles are separated. The two formerly masked \\(q\\) tails are intact below their minus signs and above \\(٠٠١\\) and \\(٠١١\\).'),
'debug':('The thin right stem of the closing bracket is separate from the loop at the lower node. The arrow approaching \\(w_4\\) from \\(w_1\\) stops outside the circle.','Both rows of negated \\(q\\) labels are intact. The fork at \\(01\\) falls between the \\(010\\) and \\(011\\) circles. Both dotted continuations remain visible at each terminal node.')}
rows=[]
for t,pair in notes.items():
 d=e/t;info=json.loads((d/'EDGES.json').read_text())
 assert digest(e.parent/t/info['pdf'])==info['sha256']
 gaps=read(d/'MEASURE.tsv')
 assert len(gaps)==4 and all(float(x['signed_gap'])>3 for x in gaps)
 for i,(name,note) in enumerate(zip(['column','tree'],pair,strict=True)):
  pic=d/(name+'.png')
  rows.append([info['pdf'],info['sha256'],gaps[i]['page'],pic.relative_to(e),digest(pic),note,'pass'])
dump(e/'REVIEW.tsv','pdf pdf_sha256 page image image_sha256 observations verdict'.split(),rows)
