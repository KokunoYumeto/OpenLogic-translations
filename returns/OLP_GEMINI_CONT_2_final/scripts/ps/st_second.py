# SPDX-License-Identifier: MIT
"""Repair formulas nested in explanatory clauses that the main scanner skips."""
from pathlib import Path
from st_quote import write,extract
from sync_apply import apply
import json,sys
rows=[]
def add(file,enstart,enend,n,old,new,reason):
 f='content/'+file+'.tex'
 en=extract((Path('trees/en')/f).read_text(),enstart,enend)
 ps=(Path('work/locale/ps')/f).read_text()
 c=d=n
 while True:
  s=extract(ps,c,d)
  if s.count(old)==1 and ps.count(s)==1:break
  c-=1;d+=1;assert c>0,(f,n,old)
 rows.append(['ps',f,c,*[json.dumps(v,ensure_ascii=False) for v in [en,s,s.replace(old,new)]],'formula nested in explanatory text differs from accepted English',reason,'nested-%02d EN %d-%d'%(len(rows)+1,enstart,enend)])
add('first-order-logic/tableaux/proof-theoretic-notions',104,105,105,r'!D_m \in',r'!D_m \subseteq','In the second closed tableau premise the source uses the subset sign after the last listed assumption.')
add('model-theory/models-of-arithmetic/models-of-q',103,105,106,'$y=a$','$y = b$','The last alternative in the displayed case split names the element printed before the two successor calculations.')
add('normal-modal-logic/syntax-and-semantics/tautological-instances',71,73,72,r'$\mSat{M}{}[w]$',r'$\pSat{v}{}$','The closing definition citation in the negation case repeats propositional satisfaction. The subsequent binary-connective cases still cite modal satisfaction.')
dst=Path('run/records/ps/structure/REPAIR_NESTED.tsv')
write(dst,'edition file line english before after case reason hunk',rows)
if len(sys.argv)>1:apply(Path(sys.argv[1]),dst)
