# SPDX-License-Identifier: MIT
from pt_core import *
same(272,'The last inference in the inductive step still bears the original rule letter.','The second use names that same last rule again.','The printed identity in the principal case repeats the unprimed context.','The positive-height case names the last rule directly.','Active formulas are assigned to the same named rule.','The hypothesis applies separately to each premise of that rule.','Reapplication in the final sentence retains the rule letter of the premise step.')
same(274,'The right-axiom alternative again names the second proof before contraction.','Restore the comma at the right of the topmost-cut diagram.','The second premise is printed without the extra existential formula.','The first double-prime derivation has an unprimed succedent.','The fifth derivation likewise uses the source context.',None,'Restore the occurrence of the cut formula before the final context.')
sub(275,31,32,30,35,ar(275,31,32),r'!!a{proof} على أن~$!A \Entails !B$، مثل~!!a{proof} في~\Log{G3c} لـ$!A \Sequent !B$.','Restore the semantic entailment as the general input, followed by the particular sequent proof.')
pair(275,3,0,'The first implication tree is printed without a separate left rule caption.')
sub(275,395,396,400,403,r'لا نحتاج إلى التجريد إلا إذا كان~$b \in'+'\n'+r'    \Lang L(!C_1)$ ولم يكن~$b$ مشتركًا بين لغتي الجزأين. عندئذ نستبدل',r'''ولكن ماذا لو كان~$b \in
    \Lang L(!C_1)$ و$b \notin \Lang L(\Gamma_1, \Delta_1,
    \lexists[x][!A(x)]) \cap \Lang L(\Gamma_2, \Delta_2)$؟ أولًا، نستبدل''','Restore the full language-intersection condition in the question about the witness.')
fix(275,517,543,526,538,r'''  \intertext{طبّق لمّة ماهارا على}
'''+ar(275,521,522).rstrip('.')+r'''
  \intertext{فنجد~$!A \ident !A(x_1, \dots, x_n)$ بحيث يكون للمتتاليتين}
'''+en(275,530,531)+r'''
  \intertext{!!{proof}s. وبما أن~$\Lang L(!A) = \Lang L_1 \cap
  \Lang L_2 = \Lang L(\Gamma) \setminus \{R\}$، فلا تحتوي~$!A$ الرمز~$R$.
  واستبدل~$R'$ في كل موضع بـ$R$ في~!!{proof} المتتالية
  الثانية لتحصل على~!!a{proof} لـ}
'''+en(275,536,537)+r'''
  طبّق~\RightR{\lif} و\RightR{\lforall} لتحصل على~!!a{proof} لـ''','The Beth argument takes the interpolant directly from Maehara, gives a language equality and invokes both right rules. Retire the added language definitions, new interpolant name, constant replacement and extra biconditional step.')
pair(275,11,13,'EN-003. The final non-entailment has the unsubscripted context even though the preceding entailment uses the second theory.')
same(276,'The caption of the displayed inference is ordinary cut in the accepted introduction, even though the paragraph discusses context sharing.')
same(277,'The proof obtained by induction has repeated side contexts as printed.','The next tree repeats these contexts in its right premise and keeps the displayed cut conclusion.',None,'The sequent after that tree has the two different printed repetition counts before contraction.')
sub(278,73,73,74,77,r'$\pi_1$',r"$\pi_1'$",'The sentence excluding further quantifier inferences refers to the primed proof.')
fix(278,101,104,105,108,r'''  سُوَري استدلال قضوي، فنكون قد انتهينا. فلأن الاستدلالات السُّوَرية
  أحادية المقدمة، يوجد استدلال سُوَري واحد في أقصى الأعلى.
  ومقدمته هي المتتالية الوسطى.''','Restore the source assertion of a single uppermost quantifier inference. No separate case for a proof lacking such inferences intervenes.')
fix(278,217,230,231,244,ar(278,217,230).replace('!B','!A'),'The Herbrand theorem proof switches schematic formula names after the earlier example. The switch holds throughout the deletion argument.')
save('CUT')
