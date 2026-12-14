# SPDX-License-Identifier: MIT
from pt_core import *
pair(306,0,2,'The first biconditional inference ends with the connective in the succedent despite its left-rule name.')
sub(306,135,135,139,142,r'وبعد إضافة~!!{formula}~$!A$ تكون المتتالية النهائية',r'والـ!!{formula} النهائية','The ending is called an end formula in the source. The added comment about putting A in obscured that wording.')
fix(306,174,176,185,188,r"""كان يلزم، كلما كان~$\Proves[h_i] S_i$ لكل~$i = 1$، \dots،~$n$، أن
$\Proves_m S$ حيث~$m = \max(h_1, \dots, h_n)$.""",'The definition is in terms of indexed provability with m equal to the maximum. The alternative bound on individual proofs belongs to the following paragraph.')
fix(306,197,199,210,213,r"""  بالاستقراء في~$n$. إذا كان~$n=0$، كانت~$\pi$ هي البديهية
  $\Gamma \Sequent \Delta$ فحسب (أي تقع صيغة ذرية~$!C$ في~$\Gamma$ و$\Delta$ معًا)،
  وكانت~$\Gamma\Sequent\Delta,!A$ بديهية أيضًا.""",'The base case only gives the shared atomic formula. Restore the premise sequent and omit the inserted falsum alternative.')
fix(306,237,241,249,252,en(306,249,251).split('We have ')[1],'The calculation ends with two equalities of maxima. The added argument for the other rules and left weakening is absent after the final equality.')
pair(309,0,0,'The first definition of invertibility includes an index h_i on provability of each premise.')
fix(309,71,72,73,75,r"""إذا كان~$n=0$، فإن~$\pi$ يتكون من بديهية واحدة هي~$!A \land !B, \Gamma
\Sequent \Delta$. وبديهيات~\Log{G3c} من الصورة~$!C,\Gamma""",'The inversion proof starts from the displayed conjunction axiom alone. The nullary left rule displaced its exact sequent.')
fix(309,77,79,78,82,ar(309,77).split(' وإذا')[0],'The zero-height conjunction argument ends at the axiom. No second case tracks a left occurrence of falsum.')
pair(309,7,9,'Retain the conjunction in the antecedent of the first implication premise in the prose before the diagram.')
pair(309,8,10,'The prose giving the second premise of left implication likewise keeps the conjunction before Gamma prime.')
sub(309,185,185,192,194,r'$\Gamma$ ولا~$\Delta$ ولا~$\lforall[x][!A(x)]$',r'$\Delta$','The chosen constant in the universal inversion example is required to avoid Delta only.')
sub(309,222,222,231,232,r' أو تطبيق بلا مقدمات لـ$\LeftR{\lfalse}$',' فحسب','At the start of the contraction proof the height-zero case is an axiom alone.')
fix(309,227,229,234,238,ar(309,227).split(' وإذا')[0],'The zero-height contraction treatment stops at the corresponding left sequent. Delete the extra nullary inference argument.')
save('ADMISSION')
