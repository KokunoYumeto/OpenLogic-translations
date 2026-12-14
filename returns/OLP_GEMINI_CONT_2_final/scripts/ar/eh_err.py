# SPDX-License-Identifier: MIT
"""Read back the six Arabic carried errata against the accepted English and the current text."""
from eh_notes import *
reasons={
'EN-002':r'The paragraph still describes only atomic identity axioms in $\Log{G3c}$ and applies the three atomicity conditions to the fragment. No added left falsity case remains.',
'EN-003':r'The last non-entailment has $\Gamma$ as its subject. The subscripted $\Gamma_2$ occurs in the preceding entailment and the following inconsistency alternative.',
'EN-007':r'كل retains the claim about every $S_i$ in the main branch. The passage does not exempt the final sequent.',
'EN-008':r'يشتمل and ولا يحتوي express both English predicates in Arabic grammar and the context remains unchanged. The proposed amendment concerns an English run-on. It introduces no separate mathematical claim to translate.',
'EN-009':r'The converse starts with a missing conditional. The two symmetric implications are followed directly by the two exclusions, with no extra proof using the negated components.',
'EN-010':r'لا توجد علاقة نفاذ retains the source’s assumption. لبعض and the second boxed judgment preserve its existential illustration, including the analogous quotient statement.'}
checks={
'EN-002':(r'$!A,\Gamma\Sequent',r'!!{formula}s ذرية'),
'EN-003':(r'$\Gamma \Entails/ \lnot !A$',r'$\Gamma_2$ غير متسقة'),
'EN-007':(r'كل~$S_i$',r'$x:!C \Sequent !C$'),
'EN-008':('يشتمل الفرع الرئيس','ولا يحتوي','بلا تغيير'),
'EN-009':(r'$!A \lif !B \notin \Gamma$',r'$!B \notin \Gamma$ معًا'),
'EN-010':('لا توجد علاقة نفاذ','لبعض',r'$\mSat{M}{\Box !B}[v]$')}
def run():
 records=[]
 for k,f,(x,y) in olderr():
  left=max(1,en2ar(f,x,W)-1);right=min(len(readfile(W/f).splitlines()),en2ar(f,y,W)+1)
  ep=span(readfile(EN/f),x,y);ap=span(readfile(W/f),left,right)
  for q in checks[k]:
   assert norm(q) in norm(ap),(k,q,ap)
  records.append(dict(erratum=k,file=f,english_lines=f'{x}-{y}',arabic_lines=f'{left}-{right}',english=quote(ep),arabic=quote(ap),decision='accepted English',reason=reasons[k]))
 assert len(records)==len(reasons)==6
 write(OUT/'ENGLISH_ERRATA.tsv',records)
 print(len(records),'carried errata rechecked')
if __name__=='__main__':run()
