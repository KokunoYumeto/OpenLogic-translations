# SPDX-License-Identifier: MIT
"""Look for untranslated word sequences among Pashto TeX lines."""
from st_review import P,read,write
import re
from collections import Counter
R=P('run/records/ps/structure/current')
known={
 'in rebus':('quotation','The phrase in emphasis is Latin in the English passage on infinitesimals.'),
 'Was sind und':('title','The German title of the Dedekind work is retained with the historical account.'),
 'modal,every':('drawing code','The node style describes placement of the text on the modal diagram.'),
 'rounded corners':('drawing code','The drawing options set the bounding box and its stroke.')}
rows=[]
for r in read(R/'INVENTORY.tsv'):
 f=r['file']
 for i,t in enumerate((P('work/locale/ps')/f).read_text().splitlines(),1):
  for m in re.finditer(r'(?:\b[A-Za-z]{2,}[ ,;.~]+){4,}[A-Za-z]{2,}',t.split('%')[0]):
   s=m[0]
   if s.startswith(('prob','def')):
    kind='tag list'
    why=f"{r['unit']} line {i} selects {len(s.split(','))} TeX cases from {s.split(',')[0]} to {s.split(',')[-1]}."
   elif s.startswith('je le vois'):
    kind='quotation'
    why={('mythology.tex',12):'The explanation of the letter quotes the French observation in its historical context.',('mythology.tex',21):'The separate reference to the original wording repeats the French for comparison.',('pathologies.tex',25):'The French remark accompanies the account of the 1877 example.'}[(P(f).name,i)]
   else:
    key=next(k for k in known if s.startswith(k))
    kind,why=known[key]
   rows.append([f,i,s,kind,why])
assert len(rows)==len(set(r[-1]for r in rows))
write(R/'LATIN_RUNS.tsv','file line matched_text kind reason',rows)
print(Counter(r[-2] for r in rows))
