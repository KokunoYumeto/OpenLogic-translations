# SPDX-License-Identifier: MIT
"""Look for untranslated Latin-script word sequences among the 722 Arabic content units."""
from st_review import P,read,write
import re
from collections import Counter
R=P('run/records/ar/structure/current')
known={
 'in rebus':('quotation','The source quotes the Latin phrase and then supplies a gloss. The surrounding Berkeley passage and the bracketed gloss are now Arabic.'),
 'How to Read':('title','The first English title identifies the cited book on reading and doing proofs.'),
 'The Math You':('title','The second English title identifies the resource on mathematics for philosophers.'),
 'modal,every':('drawing code','The node style sets the text placement in the filtration diagram.'),
 'rounded corners':('drawing code','The drawing options specify the bounding box and its stroke in the equivalence diagram.')}
rows=[]
for r in read(R/'INVENTORY.tsv'):
 f=r['file']
 for i,t in enumerate((P('work/locale/ar')/f).read_text().splitlines(),1):
  for m in re.finditer(r'(?:\b[A-Za-z]{2,}[ ,;.~]+){4,}[A-Za-z]{2,}',t.split('%')[0]):
   s=m[0]
   if s.startswith(('prob','def')):
    kind='tag list'
    why=f"{r['unit']} line {i} selects {len(s.split(','))} TeX cases from {s.split(',')[0]} to {s.split(',')[-1]}."
   elif s.startswith('je le vois'):
    kind='quotation'
    why={('mythology.tex',15):'The historical account quotes the French observation from the letter.',('mythology.tex',23):'The second mention of the same letter repeats its original French for discussion.',('pathologies.tex',37):'The French remark accompanies the account of the example of 1877.'}[(P(f).name,i)]
   else:
    key=next(k for k in known if s.startswith(k))
    kind,why=known[key]
   rows.append([f,i,s,kind,why])
assert len(rows)==len(set(r[-1]for r in rows))
write(R/'LATIN_RUNS.tsv','file line matched_text kind reason',rows)
print(Counter(r[-2] for r in rows))
