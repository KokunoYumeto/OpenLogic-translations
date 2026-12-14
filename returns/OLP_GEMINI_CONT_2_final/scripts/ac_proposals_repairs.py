# SPDX-License-Identifier: MIT
"""Splice the unlisted clauses flagged by review of the November evidence at the four Classical Arabic loci."""
from ac.repair_follow import splice,B
def original(f):
 return ['']+(B/('content/'+f+'.tex')).read_text().splitlines()
if __name__=='__main__':
 f='first-order-logic/axiomatic-deduction/deduction-theorem-quantifiers'
 x=original(f)
 splice('ddq-task',f,111,112,55,55,'  أتمم برهان '+x[112].strip(),'The exercise asks for completion of the deduction theorem. The separate request to verify two eigenconstant conditions is not in the supplied exercise.','different exercise','تحقّق تفصيلًا')
 splice('ddq-existential',f,86,107,50,51,r'''ونترك تمرينًا الحالة التي يكون فيها~$!B$ مبرَّرًا بقاعدة~QR{}،
ولكنه على الصورة~'''+x[87].split('،')[0].replace('$!B \\ident ','$')+'.','The existential alternative is left as an exercise. Neither the added finite support nor the recorded matrix restriction licenses the inserted derivation.','unlisted proof in place of exercise','وأما صورة')
 splice('ddq-converse',f,19,23,18,20,'','The induction on derivation length is preceded by the recorded support argument only. A discussion of the reverse direction has no counterpart in the one-way theorem.','unlisted additional direction','0120-I1')
 splice('ddq-statement',f,14,15,14,15,x[14].replace('تكون~','إذا كان~')+'،\n'+x[15].replace('إذا وفقط إذا كان~','كان~'),'The deduction theorem with quantifiers gives the implication from a derivation with the extra assumption. The reverse direction was added locally.','logical connective','إذا وفقط إذا')
 f='proof-theory/propositions-as-types/types'
 x=original(f)
 splice('typing-context',f,50,51,51,53,x[50].replace('نوع واحد على الأكثر','نوع واحد بعينه').replace('؛ أي إن','،')+'\n'+r'إذا كان له نوع أصلًا (أي إذا كان حدَّ برهان صحيحًا).','The existence qualification belongs to the type statement, which explicitly equates having a type with being a correct proof term. The previous wording left out the parenthesis.','missing accepted qualification','على الأكثر')
 splice('typing-opening',f,15,16,16,17,x[15].replace('البرهان، متى','البرهان')+'\n'+x[16].replace('وُجد، ',''),'The assertion about uniquely fixing the proof from the context is unconditional at this point. A local existence qualification was transposed from the later type proposition.','unregistered qualification','متى')
 f='sets-functions-relations/arithmetization/cauchy'
 x=original(f)
 splice('cauchy-classes',f,50,50,109,112,x[50].replace('، لا مع العلاقات نفسها',''),'The English identifies real numbers with equivalence classes. The extra aside about the relations themselves belongs to an older wording and is absent here.','unregistered gloss','، لا مع العلاقات نفسها')
 f='first-order-logic/beyond/many-sorted-logic'
 x=original(f)
 splice('sort-converse',f,58,60,61,64,x[58]+'\nمن الثانية إلى الأولى.','The converse follows under the conventions already specified. The separate additional proviso about a partition of the entire domain is absent. The sort existence and typing axioms inserted earlier by the open proposal remain.','unregistered restriction','إذا قسمت')
 f='first-order-logic/axiomatic-deduction/deduction-theorem-quantifiers'
 splice('ddq-rule-command',f,81,81,50,50,r'ونترك تمرينًا الحالة التي يكون فيها~$!B$ مبرَّرًا بقاعدة~\QR{}،','The restored exercise needs the quantifier rule command used by the English and the preceding Arabic discussion. Reinstate its command delimiter.','correction to restored markup','~QR{}')
