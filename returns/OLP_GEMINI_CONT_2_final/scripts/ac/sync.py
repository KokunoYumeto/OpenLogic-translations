# SPDX-License-Identifier: MIT
from repair_follow import *
f='intuitionistic-logic/soundness-completeness/truth-lemma'
splice('negative-case',f,31,52,30,30,r'    \item \indcase!{!A}{\lnot !B}{}','The earlier sync supplied a two-direction argument via prime extensions. The accepted case is an empty starred induction branch. E440 concerns the introductory prime sets and does not license this proof.','unregistered induction argument','وجه هذه الحالة')
f='lambda-calculus/syntax/unique-readability'
x=(B/('content/'+f+'.tex')).read_text().splitlines()
t=x[63].split(' إذا كان')[0]+' فلزم أن يكون\n      أحد~'+x[64].split('أحد~')[1]+'\n'+x[65]+'\n      وبذلك'+x[66].split('وبذلك')[1]
splice('initial',f,64,67,78,81,t,'The distinct application already supplies the assumption. Neither the extra inequality nor the two equalities are in the accepted derivation, and the earlier attribution to 473 has no hunk here. Keep the prefix argument and the uniqueness conclusion.','unregistered formulas','neq')
