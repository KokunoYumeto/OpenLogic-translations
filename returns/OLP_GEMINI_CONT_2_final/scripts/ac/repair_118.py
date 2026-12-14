# SPDX-License-Identifier: MIT
"""Selected differences left after joining the classical texts to open proposals."""
from repair_follow import *
def lines(f):
 return ['']+(B/('content/'+f+'.tex')).read_text().splitlines()
def adj(i,f,a,b,x,y,new,why,tag='unregistered explanatory addition'):
 splice('gap-'+str(i),f,a,b,x,y,new,why,tag)
f='incompleteness/representability-in-q/minimization-representable'
s=lines(f)
adj(125,f,232,237,215,216,s[232].split(' فضع')[0]+' ومن ثم}',"The accepted intertext passes directly from the earlier nonzero values to nonprovability of their being zero. The new variable, uniqueness argument and inequality reference are outside both changes to this file.")
f='intuitionistic-logic/soundness-completeness/decidability'
adj(142,f,129,131,45,46,r'$\Entails !A$.','The filtration argument and exercise are covered by 481-23 and the subformula erratum. The subsequent algorithm sentence has no search bound or restriction of its own.')
for i,f,a,x in [(155,'parallel-beta-eta-reduction',68,66),(157,'parallel-beta-reduction',78,80)]:
 adj(i,'lambda-calculus/church-rosser/'+f,a,a+1,x,x+2,'','In the substitution lemma for '+('parallel beta-eta'if i==155 else 'parallel beta')+' the induction starts directly with the cases. A freshening directive from a separate complete-development argument is outside the recorded changes here.')
f='lambda-calculus/introduction/primitive-recursion'
s=lines(f)
adj(168,f,26,26,28,30,s[26].replace(r'\num{{\OLId{latin-ordinary}{n}}}',r'\num{{\OLId{latin-ordinary}{n}}+{\OLMathNumeral{1}}}'),"E492 justifies naming the multivariate representative separately. The normalization claim is about the successor input, as shown by the English subexpression n+1.",'different index')
f='lambda-calculus/lambda-definability/fixpoints'
s=lines(f)
adj(172,f,36,40,37,40,'\n'.join([s[36][:-2]+r'] \\',r'    & \qquad '+s[37].strip(),*s[38:40],s[40][:-1]]),"The first displayed unfolding in the accepted text closes the outer lambda before the multiplication branch. Despite the inconsistency with the defining equation, no PR or erratum moves this closing bracket.",'different lambda scope')
f='many-valued-logic/sequent-calculus/rules-and-proofs'
adj(196,f,63,63,60,61,lines(f)[63].replace(r'[\Log{L}]',''),"The notation in the negative derivability clause is unindexed. The registered changes to the earlier derivation rules leave this symbol alone.",'different formula')
f='methods/induction/strong-induction'
s=lines(f)
adj(206,f,15,15,16,17,s[15].split('، لكل')[0]+'~'+s[15].split('،~')[1],"The opening restatement uses the previous natural number implicitly. Only the vacuous case later in the chapter has a recorded change.")
f='model-theory/basics/nonstandard-arithmetic'
s=lines(f)
adj(210,f,169,169,172,174,r'ويمكن تعريف تماثل~${\OLId{latin-ordinary}{h}}$ على الوجه الآتي. '+s[169],"The construction of the isomorphism starts without its name or introduction. Restore the reference to h that precedes the comparison of the standard parts.",'missing isomorphism identifier')
f='model-theory/interpolation/interpolation-proof'
s=lines(f)
adj(214,f,189,191,184,187,'\n'.join([s[189].replace('{L_1}',"{L'_1}"),s[190].replace('{L_2}',"{L'_2}"),r"$\Struct{M} \Entails {\OLId{greek-variable}{Gamma}}^* \cup {\OLId{greek-variable}{Delta}}^*$، فيلزم أن $\Struct{M} \Entails !A$ و$\Struct{M} \Entails \lnot!B$، ومن ثم"]),"The revised expanded language still requires agreement in each primed language. The step through satisfaction of the union is absent between that agreement and the two consequences.",'missing proof step and language primes')
f='model-theory/lindstrom/lindstrom-proof'
s=lines(f)
adj(217,f,114,119,107,109,'\n\n\n\n'+s[118].replace(' وللنمط بأسره','')+'\n'+s[119].replace('يعلو كل عنصر قياسي','غير قياسي'),"The new constant, type and finite realizability argument expand the compactness invocation. Keep the registered names of the structures and the following reducts from 477-34.")
f='model-theory/models-of-arithmetic/introduction'
s=lines(f)
adj(220,f,16,17,15,17,s[16].split('، وتأويل $<$')[0]+'.\nوتفصيل ذلك:',"The summary sentence after the initial list of symbols spells out zero, successor, addition and multiplication. The extra gloss on order has no corresponding clause here.")
f='sets-functions-relations/arithmetization/checking-details'
s=lines(f)
x=next(t for t in s if 'وتبقى حال العدد النسبي' in t)
adj(365,f,137,138,185,189,x.split('؛ فإذا كان')[0]+'. ويكفي لذلك أن نأخذ العدد النسبي الموجب'+x.split('وتبقى حال العدد النسبي الموجب')[1],"The accepted proof begins with the sufficient positive-rational case. The intervening argument with a nonpositive p and the witness one has no proposal in this file or in the cuts errata.")
f='incompleteness/representability-in-q/sigma1-completeness'
adj(129,f,280,280,272,273,'فيعطي فرض الاستقراء لذلك',"The equivalent formula and its truth already appear immediately above. The final English inference cites induction without a further description of removing and restoring the negation.")
