# SPDX-License-Identifier: MIT
from pt_core import *
fix(311,34,36,35,37,r"""$\Subst{\Gamma}{t}{c} \Sequent \Subst{\Delta}{t}{c}$، حيث
$\Subst{\Gamma}{t}{c} = \Setabs{!A(t)}{!A(c) \in \Gamma}$.""",'The accepted regular substitution lemma defines the new antecedent by a set comprehension. A prose multiset convention had taken its place.')
pair(311,4,3,'The example in the left universal case actually bears the right universal annotation on its first tree.')
pair(311,5,4,'The second tree after term replacement retains the same printed right universal annotation.')
fix(311,99,103,100,107,r"""  !!{proof}ين منتظمين في حالة القواعد ثنائية المقدمة). ولا تختلف المتتالية
  الجديدة عن المتتالية النهائية لـ~$\pi$ إلا في إحلال الحد~$t$ محل~$c$.
  وفضلًا عن ذلك فإن المتغيرات المميَّزة لـ~$\pi$ و، لمّا كان من المفترض
  ألا يحتوي~$t$ متغيرًا مميَّزًا لـ~$\pi$، و$\Subst{\pi}{t}{c}$ هي نفسها،
  فلا تحتوي المتتالية النهائية الجديدة متغيرًا مميَّزًا لـ~$\Subst{\pi}{t}{c}$.
  ومن ثم يكون~$\Subst{\pi}{t}{c}$ منتظمًا.""",'Restore the end-sequent comparison and the printed interrupted eigenvariable sentence, including both proofs. The replacement reason about placements below an inference is not the accepted argument.')
sub(311,120,120,126,127,'أعلى استدلال متسخ','أعلى استدلال','The source chooses a highest eigenvariable inference without restricting the choice to dirty ones.')
sub(311,122,122,127,128,r'$\pi_1$ المنتهي',r'$\pi_1$ من~$\pi$ المنتهي','Specify the parent proof of the chosen subproof as in the accepted construction.')
sub(311,132,133,138,139,'لأن كل استدلال\nلمتغير مميَّز يقع فوق الاستدلال المختار نظيف','لأنه لا يحتوي أي استدلال لمتغير مميَّز على الإطلاق','The reason for regularity is the absence of such inferences, stronger than their cleanliness.')
fix(311,146,149,151,154,r"""نكون قد استبدلنا استدلالًا نظيفًا لمتغير مميَّز باستدلال متسخ، والفرق
الوحيد هو إحلال~$a$ محل المتغير المميَّز~$c$. وللبرهان الناتج~$n-1$
من استدلالات المتغير المميَّز المتسخة، فتتبع النتيجة من فرض الاستقراء.""",'State the exact n minus one claim and the one replacement. The possible larger decrease and the further rule cases were supplied by the edit.')
fix(313,42,49,42,49,en(313,42,49),'Restore the succedent context Delta in both disjunction premises and conclusions, even in this single-conclusion table.')
fix(313,88,89,88,90,ar(313,88,89).replace('G3m','G1m').replace('G3i','G1i'),'The caption of G3i ends by naming G1m and G1i.')
sub(314,123,123,123,124,r' و$\Lambda$','','The LK caption enumerates exactly Gamma, Delta and Pi as sequences.')
pair(315,0,0,'The universal right conclusion has a solitary quantified formula in the accepted multi-conclusion table.')
sub(315,81,81,81,82,r'\Log{mG3m} هو~\Log{mG3i}',r'\Log{mG1m} هو~\Log{mG1i}','The concluding comparison of minimal and intuitionistic versions names the mG1 family.')
sub(317,53,53,57,59,r'أن~!!{formula} الفعالة في المقدمة يجب أن تكون',r'أنه بدلًا من أي حد~$t$ يجب أن تكون~!!{formula} الفعالة في المقدمة','The right quantifier rule contrasts the constant with an arbitrary term t, a clause missing in the Arabic text.')
pair(317,2,0,'The parenthetical example repeats D in the succedent of the second sequent. The first ends in E.')
pair(317,6,1,'The stated bound of four follows the computation of actual height two. Restore that looser bound.')
fix(318,31,33,33,36,r"""  وفي~\Log{G3c} يُسمح ببديهيات~$!A\Sequent !A$ لأي~$!A$، سواء أكانت ذرية
  أم لا. لكننا أثبتنا في~\olref[ex]{prop:G3c-axioms} أن جميع هذه المتتاليات""",'Preserve the attribution of the arbitrary identity axioms to G3c and the contrasting appeal to its axiom proposition.')
fix(318,40,47,43,48,r"""  أما القواعد التي ليست أيضًا قواعد في~\Log{G3c} فقد بيّنا من قبل أنها
  مقبولة على الأقل. فإذا كانت القاعدة~$R$ هي~$\LeftR{\land}$ أو
  $\RightR{\lor}$، فطبّق~\olref[adm]{prop:lor-G3-adm}. وإذا كانت قاعدة
  إضعاف فطبّق~\olref[adm]{prop:weak-G3c-adm}. وإذا كانت قاعدة تقلص فطبّق""",'Restore the rule-by-rule appeal to admissibility and its missing disjunction cross-reference. The four-rule simulation with weakening was added.')
fix(318,77,80,77,79,r"""  ويُستثنى من ذلك قاعدتا~\LeftR{\land} و\RightR{\lor}، فهما تختلفان بين
  \Log{G1c} و\Log{G3c}. وتُشتق نسختا~\Log{G3c} في~\Log{G1c} هكذا:""",'The reverse translation lists only two exceptional rules and identifies both systems explicitly.')
fix(318,99,115,93,99,ar(318,99),'The proof ends immediately after disjunction contraction, before the two extra quantifier trees.')
save('RULES')
