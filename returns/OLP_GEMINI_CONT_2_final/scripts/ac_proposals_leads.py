# SPDX-License-Identifier: MIT
"""Locate changed formulas shared by refreshed PRs and Classical Arabic. These are search aids only."""
from ac_proposals_audit import *
def indexed(s):
 return Counter(re.sub(r'[\s~]','',m[0]) for m in re.finditer(r'\$[^$]+\$|\\olref(?:\[[^]]*\])*\{[^}]+\}',undo(s)))
def compare():
 rows=[]
 for k,r in H.items():
  f=r['file']; e=r['en']; a=r['ac']
  prev,now,eng,ars=map(indexed,[r['old'],r['new'],loc(E,f,e),loc(P,f,a)])
  for side,counts in [('addition',(now-prev)&(ars-eng)),('removal',(prev-now)&(eng-ars))]:
   for token,num in counts.items():
    p,x=(P,a)if side=='addition'else (E,e)
    aa,bb=bound(x)
    hits=','.join(str(i)for i in range(aa,bb+1) if token in indexed(doc(p,f)[i-1]))
    rows.append((k,f,e,a,side,num,hits,h(token),token))
 return rows
if __name__=='__main__':
 rows=compare()
 write('FORMULA_LEADS.tsv','hunk file en_lines ac_search_window side count lines_on_changed_side token_sha256 token',rows)
 print(len(rows),len(set(x[0]for x in rows)))
