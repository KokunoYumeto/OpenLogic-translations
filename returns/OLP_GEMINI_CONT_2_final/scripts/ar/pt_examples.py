# SPDX-License-Identifier: MIT
from pt_core import *
for i,r in enumerate([
'The first assignment to Gamma names the curried implication, even though the tree below uses a conjunction.',
'The binary implication step has the right-rule label in the printed tree.',
'The changed antecedent in the weakening example needs the printed C in place of E.',
'Restore G1c and its displayed fCenter sign in the passage just after the G3c axiom explanation.',
'The universal depth clause has an unmarked letter A without an argument in its scope.',
'The corresponding existential depth clause has the same literal A.',
'The definition lists the disjunction alone as the second alternative, continuing the identification on the first.',
'The implication is the third listed form under the same identification.',
'The substitution observation compares the depths of unmarked A at a variable and at a term.',
'The inductive step for atomic axioms uses the unmarked A(x) in its universal example.',
'Restore both original conclusions bracketing contraction. The printed first step has a single conjunction on the left and the last ends with B alone.',
'The universal case begins with the unmarked B predicate.',
'The condition on the new constant repeats that unmarked quantified B.',
'In the depth inequality only the later occurrence uses the schematic B token.',
'The target sequent repeats the unmarked universal formula on both sides.',
'The exercise completing the G1c proof names the existential formula with literal B(x).',
'The second invocation of induction assigns the context with Lambda, as printed.',
'The G3c continuation exercise also ends in the unmarked existential scope.']):
 pair(310,i,i+(i>=3)+(i==17),r)
fix(310,122,124,125,127,r"""أما البديهيات في~\Log{G3c} فهي متتاليات من الصورة~$!A,\Gamma\Sequent
\Delta,!A$، حيث يجب أن تكون~$!A$ ذرية. ولذلك، مع أن""",'EN-002 is still unmerged. The accepted account speaks of axioms without restricting the term to identity and has no second form for falsum.')
sub(310,316,316,323,325,r'!!a{constant}~$c$',r'!!a{constant}','The instruction for the G3c universal case leaves the constant unnamed until the substitution that follows.')
save('EXAMPLES')
