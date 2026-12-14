# SPDX-License-Identifier: MIT
"""Compare the six sync errata and nineteen unnumbered prior proposals against both integrated passages."""
from sync_map import *
W=Path('work/locale/ps')
extra=read(PS/'PROPOSED_CORRECTIONS_CARRIED.tsv')
def section(f,x,y):
 e=readfile(EN/f).splitlines();t=readfile(W/f).splitlines()
 assert 1<=x<=y<=len(e),(f,x,y,len(e))
 a=max(1,en2ps(f,x,W)-2);b=min(len(t),en2ps(f,y,W)+2)
 assert a<=b and any(z.strip() for z in t[a-1:b])
 en='\n'.join(e[x-1:y]);ps='\n'.join(t[a-1:b])
 return dict(file=f,english_lines=f'{x}-{y}',pashto_lines=f'{a}-{b}',english=json.dumps(en,ensure_ascii=False),pashto=json.dumps(ps,ensure_ascii=False))
nonpr={
31:(72,78,'The diagonal argument uses the source letter h in the zero parenthesis even though the surrounding definition motivates g.'),
137:(137,158,'The two quantifier branches keep the printed witness instance and the double negation in the existential expansion.'),
154:(38,47,'The substitution discussion makes truth depend on the value of the term and introduces the corresponding domain element.'),
163:(21,55,'The size bounds and inequalities stand without a new singleton convention. The exact-size proposition ends after its equivalence.'),
249:(63,84,'The tableau exercise states both quantified derivabilities and retains the signed instance before the following item.'),
254:(39,48,'A checkmark is permitted after application in every open branch. The qualification applies to the signed formula.'),
381:(18,25,'The displayed extension from formulas to sets of worlds goes directly into the inductive clauses.'),
394:(12,17,'The canonical world is described as a prime set and uses the source letter Delta.'),
589:(83,90,'The proof records membership of the ordinary letter K in the system, distinct from the axiom macro in the preceding formula.'),
590:(81,87,'The seventh line puts the diamond of the second disjunct before the diamond of the first disjunct.'),
592:(13,25,'The definition gives the nested conditional from the finite list. No new empty-list convention follows.'),
596:(23,31,'The proof retains the logic macro on the right of provability from KT.'),
597:(65,69,'The theorem keeps both negative provability signs and the two named logics in the printed order.'),
609:(131,142,'The accessibility clause introduces the second world. Satisfaction follows from the semantic definition without an inserted extra induction step.'),
610:(134,147,'The witness mentioned by the semantic clause is retained. The next case uses the source feature selectors.'),
890:(119,125,'The LK caption describes all three contexts as sequences of formulas following the eigenconstant condition.'),
942:(72,96,'The segment estimate uses the infinite maximum and then passes directly to the order-type comparison. The independent finite calculation is absent.'),
1002:(47,58,'The infinity axiom supplies the set, empty element and successor map before the reference to the Dedekind algebra.'),
1062:(104,111,'The exercise uses the same statement. Its internal key includes red-alt to keep the alternate exercise distinct from the parallel chapter.')}
errata={
'EN-002':(124,131,'The axiom description again requires an atomic formula. The Pashto no longer inserts a second sufficient condition for falsity.'),
'EN-003':(559,565,'The contradiction uses the second theory for the positive entailment and the unsubscripted context for the subsequent negative one.'),
'EN-007':(119,125,'The claim quantifies over every sequent on the main branch. No end-sequent exception has been retained.'),
'EN-008':(132,138,'The inclusion of the conjunction sequent and the absence of the named premises both survive. A Pashto sentence break separates the two predicates of the run-on English sentence.'),
'EN-009':(121,131,'The printed implications exclude joint membership. The Pashto proof no longer adds a disjunction argument to exclude joint absence.'),
'EN-010':(86,94,'The illustration again says there is no accessibility relation, quantifies over some world and retains the box at that world.')}
def emit_extra():
 nc=[];ec=[]
 for n,r in enumerate(extra,1):
  if r['proposal'].startswith('#'):continue
  f=r['file_and_line'].split(':')[0];x,y,why=nonpr[n]
  nc.append(dict(row=n,proposal=r['proposal'],**section(f,x,y),decision='accepted text with local identifier' if n==1062 else 'accepted text',reason=why))
 for r in carried:
  k=r['erratum'];f=r['english_file'];x,y,why=errata[k]
  ec.append(dict(erratum=k,**section(f,x,y),decision='accepted meaning with Pashto sentence break' if k=='EN-008' else 'accepted text',reason=why))
 assert len(nc)==len(nonpr)==19 and len(ec)==len(errata)==6
 write(OUT/'CARRIED_NON_PR.tsv',nc)
 write(OUT/'ENGLISH_ERRATA.tsv',ec)
if __name__=='__main__':emit_extra()
