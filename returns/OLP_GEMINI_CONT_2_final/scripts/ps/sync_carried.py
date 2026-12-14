# SPDX-License-Identifier: MIT
"""Disambiguate previous corrections against the submitted English edition."""
from sync_extra import *
def batch_D():
 fix(966,186,186,185,190,local(loc(966),187,188),'The outer program has two physical lines while the quoted string contains a space. Whitespace inside this verbatim example is significant.','475-14')
 fix(9,36,38,33,37,ps(9,36),'The first size proposition ends immediately after the upper bound. The extra commentary handles the singleton separately.','Carried 163 / ES-FORM-04-06')
 fix(9,56,59,52,54,ps(9,56),'The exact-size proposition stops at the equivalence. The explanations of the two quantifier scopes and matching parentheses go beyond it.','Carried 163 / ES-FORM-04-06')
 fix(353,16,17,19,21,ps(353,16)+'\n'+ps(353,17).split(' چې هر')[0]+':','The definition gives the typed map and immediately lists its inductive clauses. Omit the interpolated description of the set assigned to each formula.','Carried 381 / BN-SRC-505')
 fix(1274,23,25,20,23,ps(1274,23),'The definition ends with the nested conditional. The explanatory convention for an empty list is absent from the English.','Carried 592 / BN-SRC-699')
 fix(1291,137,138,135,139,ps(1291,137).split(' د استقرا')[0]+' د','The source invokes the semantic definition directly. It omits the intermediate induction step about the inner formula.','Carried 609–610 / unmarked-truth-lemma-1')
 fix(1474,84,86,72,75,ps(1474,84).split('، او د')[0]+'، نو د فرضيې له مخې','The induction hypothesis follows the smaller-cardinal observation without a separate justification that this cardinal is infinite.','Carried 942 / BN-SRC-455')
 fix(1474,99,102,84,85,'نو کله چې'+ps(1474,102).split('نو کله چې')[1],'The accepted segment estimate addresses the infinite maximum directly, omitting the separate finite-maximum calculation.','Carried 942 / BN-SRC-455')
 fix(1474,112,115,92,95,'نو '+ps(1474,115).split('نو ')[1],'The displayed comparison leads straight to the order-type bound. The additional contradiction through a proper initial segment is absent.','Carried 942 / BN-SRC-455')
 fix(1441,46,57,48,54,r"""دا ليدل اسانه دي چې د نامتناهيت د بديهي اصل له خوا راکړل شوے سټ
$I$ د ډېډېکېنډ په معنا نامتناهي دے۔ د دې ځانګړے غړے
$\emptyset$ دے، او پر $I$ باندې يو په يو تابع
$s(x) = x\cup \{x\}$ ده۔ اوس،
\olref[sfr][infinite][dedekind]{thm:DedekindInfiniteAlgebra}
وښودله چې د ډېډېکېنډ په معنا له نامتناهي سټ څخه د ډېډېکېنډ
الجبر څنګه راوباسو؛ او همدا به د طبيعي عددونو خپل سټ وګڼو۔
په لا کره توګه:""",'Restore the direct Dedekind-infinity claim, the distinguished element and injection and the cited extraction of the algebra. The alternate intersection construction replaces this paragraph.','Carried 1002 / BN-SRC-781')
 write(OUT/'REPAIR_D.tsv',S)
 print(len(S))
def slips():
 out=[]
 def slip(i,x,y,what,which,pr):
  f=loc(i)
  out.append(dict(file=f,lines=f'{x}-{y}',english=local(f,x,y),problem=what,correction=which,pull_request=pr))
 no='No proposal for this file in the supplied open diffs.'
 slip(966,185,190,'The newline after the outer input instruction differs from the space in the embedded copy. The two character strings are different.','Use one space in both places to make the displayed program reproduce its own text exactly.','#475 hunk 14')
 slip(9,21,35,r'The pairwise inequalities displayed for a lower size bound require a convention at \(n=1\), where there are no pairs.',r'State that the empty conjunction is true, or give the singleton bound separately.',no)
 slip(1474,84,94,'The estimate considers only an infinite maximum of the coordinates, although pairs with finite maximum also occur.','For finite maximum the segment lies in a finite square, hence has cardinality below the infinite cardinal in question.',no)
 slip(1441,48,54,'Closure of an inductive set under successor alone does not immediately prove that the successor operation is injective on the entire set.','Justify injectivity using the available foundation principle, or first restrict to the least inductive subset and prove injectivity there.',no)
 slip(61,87,90,'The illustration uses an existentially quantified boxed formula at a second world. The ensuing induction uses truth of the operand at every world.',r'With universal accessibility, use \(\Box B\) at the first world iff \(B\) holds at every world. Use the corresponding condition in the quotient.','#480 hunk 41, also carried as EN-010')
 slip(61,96,99,'The first valuation membership test omits the propositional variable, unlike the definition and the converse.',r'Use \([w]\in V^*(p)\) at the first membership test as well.','#480 hunk 41')
 write(OUT/'ENGLISH_FINDINGS_SYNC.tsv',out)
if __name__=='__main__':batch_D();slips()
