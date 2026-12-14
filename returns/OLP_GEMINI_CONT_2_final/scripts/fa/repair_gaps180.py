# SPDX-License-Identifier: MIT
"""Persian structural comparison of unmatched local mathematics."""
from edit_text import *
f='model-theory/basics/nonstandard-arithmetic'
replace('vaught',f,195,195,186,187,r'''شمارای یک نظریه‌ی کامل، تا حد ایزومرفیسم، نمی‌تواند''','The text counts isomorphism types of countable models. The additional restriction to a countable signature in the quoted theorem has no counterpart in the passage or in the earlier proposal on predecessors.','unrecorded qualification')
f='proof-theory/sequent-calculus/rules-proofs'
replace('height-bound',f,184,184,192,193,r'''$\Log{G3c} \Proves[4] !D \land !E \fCenter !D \land !E$ برقرار است.''','The computed height is two, but the concluding assertion has the weaker upper bound four. The proposal on the informal definition of height leaves this bound intact.','different formula')
f='set-theory/ordinals/iso'
replace('initial-image',f,113,113,106,106,r'''	&= \funimage{f}{\Setabs{f^{-1}(y) \in A}{f^{-1}(y) < a}} \\''','The second equality takes the image of a set of inverse values. The local replacement skipped the image operator and gave the resulting set of points directly. The subsequent comparison uses the same order relation.','different intermediate formula')
f='set-theory/replacement/absinf'
replace('potency',f,92,94,85,86,r'''$(\forall x\in A)\tau(x)\in V$ برقرار است. اکنون چون
برای هر~$x\in A$، $\tau(x)\in V$ و~$\sigma(x)\subseteq\tau(x)$
برقرار است، با تصریح می‌توانیم مجموعه‌ی''','In the argument from cofinality the English goes from the two hypotheses straight to Separation. The intervening appeal to potency and the separately stated membership consequence were added locally.','unrecorded proof elaboration')
f='set-theory/spine/stagesbasics'
replace('successor',f,34,36,31,33,r'''$\gamma\in\alpha$،
آنگاه بنا بر فرض استقرا
$V_\gamma\subseteq V_\beta$؛ پس''','The successor argument attributes inclusion to the induction hypothesis. The local split into membership and equality cases added a proof by reflexivity. The later contrapositives covered by PR 479 remain in place.','unrecorded proof elaboration')
f='sets-functions-relations/inductive-defs-proofs/introduction'
replace('unary-closed',f,26,29,28,29,r'''مجموعه‌ی~$S$ نسبت به تابع~$f$ \emph{بسته} است
اگر و تنها اگر
هرگاه~$x\in S$، آنگاه
$f(x)\in S$ برقرار باشد.''','The definition of closure uses one input. A generalization to tuples and a separate condition of definition on every tuple go beyond the later proposal about the arities of formula-building operations.','different definition')
replace('unary-preserved',f,40,44,41,43,r'''می‌گوییم خاصیت~$P$ با اعمال تابع~$f(x)$ \emph{حفظ می‌شود}
هرگاه برای هر شیء~$a$ در دامنه‌ی~$f$،
از~$P(a)$ نتیجه شود~$P(f(a))$
(یعنی اگر~$a$ خاصیت~$P$ را داشته باشد،
$f(a)$ نیز آن را داشته باشد).''','The preservation clause and its gloss both apply the predicate to one argument and its image. The recorded correction concerning conjunction applies only in the later example.','different definition')
apply()
