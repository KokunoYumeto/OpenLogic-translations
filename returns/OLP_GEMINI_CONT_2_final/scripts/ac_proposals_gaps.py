# SPDX-License-Identifier: MIT
"""Restore passages outside the surviving proposals in structural checks 225–303."""
from ac.repair_follow import splice,B
def original(f):
 return ['']+(B/('content/'+f+'.tex')).read_text().splitlines()
if __name__=='__main__':
 f='normal-modal-logic/completeness/introduction'
 x=original(f)
 splice('gap-239',f,41,41,44,45,x[41].replace(r'$\Proves/',r'$\Sigma \Proves/'),'The recalled equivalent condition explicitly has a premise before the barred turnstile. Preserve this wording even though the subscript repeats the same letter.','missing premise',r'$\Proves/')
 f='normal-modal-logic/completeness/truth-lemma'
 x=original(f)
 splice('gap-242',f,24,24,24,25,'  لكل !!{formula}'+x[24].split('!!{formula}')[1],'The statement quantifies over formulas. The additional explicit universal condition on worlds is absent here. The recorded addition to the inductive proof is preserved.','unlisted condition','ولكل')
 f='normal-modal-logic/filtrations/euclidean-filtrations'
 x=original(f)
 z=x[130:132]+x[111:127]+x[128:130]
 z[5]=r'    \iftag{prvBox}{افترض'
 z[10]=z[10].replace('لتكن','افترض')
 z[11]='      '+z[11].split('وافترض ')[1]
 splice('gap-245-proof',f,111,131,109,126,'\n'.join(z),'The proof proceeds directly from the respective truth assumptions. Remove the two extra membership premises from the older correction, keeping the closure steps. Align the exercises to the corresponding numbered assertions.','unregistered change of hypotheses and order','0459-I1')
 splice('gap-245-list',f,100,105,98,103,'\n'.join([x[100]+'.',x[102],x[105],x[103],x[104]]),'The theorem lists symmetry first and euclideanness last. The set has already been specified in the hypothesis and is not repeated as a qualification of the filtration.','order of items and added qualification','عبر~')
 f='normal-modal-logic/tableaux/completeness'
 x=original(f)
 splice('gap-268',f,233,233,222,222,'إذا كان '+x[233].split('وكان ')[1],'The unrestricted corollary follows the arbitrary-premise proof. The additional finiteness restriction on the corollary was not proposed.','unregistered restriction','منتهية')
 f='proof-theory/cut-elimination/interpolation'
 x=original(f)
 splice('gap-278',f,30,32,33,35,x[30].replace(' صوري','')+'\n'+r'على أن~$!A \Entails !B$، مثل~!!a{proof} في~\Log{G3c}'+'\n'+r'للمتتالية~$!A \Sequent !B$.','The description of the algorithm distinguishes a proof of entailment from the example of a sequent proof. The original rendering stated only the latter.','lost entailment','صوري')
 f='proof-theory/natural-deduction/translation-G2i'
 splice('gap-288',f,193,193,178,178,r'    \RightLabel{\Elim{\land}}','The displayed rule is conjunction elimination without a numbered option. The left conjunct is already given as the conclusion.','unregistered rule annotation','OLMathNumeral')
 f='proof-theory/normalization/reductions'
 x=original(f)
 for j,e in ((275,288),(262,276)):
  splice('gap-293-'+str(j),f,j-1,j,e,e+1,x[j-1].replace(r'\DeduceC{','\\DeduceC\n{'),'The inference from falsity to '+('the final formula' if j==275 else 'the conditional')+' is present in the accepted diagram without an added right label. Keep the identical premise and conclusion.','unregistered rule annotation',r'\RightLabel{\FalseInt}')
 f='proof-theory/normalization/translations'
 x=original(f)
 splice('gap-295',f,121,121,115,117,x[121].replace('سياق حديث~','السياق~').replace(r'\OLMathNumeral{2}}',r"\OLMathNumeral{1}}'"),'Use the primed first context from the immediately preceding statement in the English. The former local second subscript obscured the notation for the context extension.','notation mismatch','سياق حديث')
 f='proof-theory/proof-search/completeness'
 x=original(f)
 splice('gap-297',f,53,53,58,58,x[53].replace(r'{\OLId{latin-looped}{C}}',r'\Domain{{\OLId{latin-looped}{M}}}'),'The constant clause assumes membership in the domain of the term model. The arity corrections do not replace the stated domain with the set of constants.','unlisted change to domain',r'{C}}')
 f='proof-theory/proof-search/search-algorithm'
 x=original(f)
 splice('gap-299',f,107,107,117,120,x[107].split('، بدل')[0]+'. ومجموعة'+x[107].split('ومجموعة')[1],'The first constant from the existing set is used after exhaustion. There is no additional warning against introducing a constant outside the set.','unregistered gloss','، بدل')
 f='proof-theory/propositions-as-types/normalization'
 splice('gap-303',f,163,166,171,178,r'''والحق أن حدود حساب~$\lambd$ المنمَّط لا تبلغ صيغًا سوية بطريقة واحدة
لاختزال بيتا للحدود الجزئية فحسب، بل تنتهي \emph{كل} طريقة لاختزالها إلى صيغة سوية.
وتسمى هذه الخاصية \emph{التطبيع القوي}. فليس الأمر أن ثمة طريقة تضمن توقف الحساب
وإعطاءه قيمة فحسب، بل إن \emph{كل} طريقة لتنفيذه تؤدي في النهاية إلى قيمة.''','The accepted explanation contrasts termination for one strategy with termination and production of a value for every strategy. Restore the full explanation in place of the separate suggestion about reducibility candidates, preserving the neighbouring proposals on weak normalization and confluence.','unregistered proof suggestion and missing computation clause','مرشحات')
