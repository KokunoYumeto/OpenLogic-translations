# SPDX-License-Identifier: MIT
from pt_core import *
pair(299,7,0,'The first typing example uses the implication sign before moving to arrow notation.')
pair(302,2,1,'Preserve lowercase m in the binary constructor even though the second premise has uppercase M.')
pair(302,3,2,'The disjunction constructor in the first unary conclusion does not carry an explicit N argument.')
pair(302,4,3,'The formation clause starts by assuming N but the printed injection contains !M.')
pair(303,0,3,'The list of redex forms prints three mandatory arguments at the injection.')
fix(303,57,65,62,65,r"""$\dcase{N}{x_1}{M_1}{x_2}{M_2}$ و$\abort{!A}{N}$، مع الردكسات المقابلة.""",'Restore the closing clause about corresponding redexes. The distinction between two relations and the capture convention are absent.')
sub(303,96,96,93,95,'!A_{3-i}','!A_i','In the case reduction display the injection is indexed by i itself.')
fix(303,100,102,97,99,r"""بيتا للأنماط الجمعية. ويعني~$\Subst{M}{N_i}{x}$ إحلال~$N_i$ محل كل وقوع حر للمتغير
$x$ في~$M$.""",'The sum rule explanation has the opposite substitution to the display and names x. It has no gloss about an omitted disjunct.')
sub(303,191,191,188,190,'M_3','M_2','Reproduce the repeated second member of the accepted reduction chain.')
same(304,'The initial conjunction sequent has two copies of A. Only the later restatement uses B.','The end formula of that derivation repeats A as the right conjunct as well.')
fix(304,115,119,119,123,en(304,119,123),'Retain the dangling implication and four unmatched opening parentheses in the final derivation as printed.')
sub(305,19,19,18,22,'كل خطوة واحدة من اختزال بيتا','تحويل بيتا','The introductory property concerns beta conversion without an additional one-step qualifier.')
sub(305,22,23,25,26,' في خطوة\nاختزال واحدة','','The proposition uses the reduction symbol directly without wording about the step count.')
sub(305,56,56,61,63,'خطوة اختزال بيتا','تحويل بيتا','The product example applies beta conversion to the projection.')
sub(305,84,84,88,90,' خطوةً واحدة','','Beta reduction in the implication example has no extra step bound here.')
fix(305,93,94,99,103,r"""لامبدا من النوع~$!A$ بالنسبة إلى سياق~$\Gamma$ وكان له ردكس~$M$ (أي لم يكن في صيغة عادية)، احتوى البرهان
$\delta$ المقابل في~\Log{tN3i} للمتتالية~$\Gamma \Sequent N : !A$~!!{proof} جزئيًا""",'The premise allows arbitrary Gamma. Restore the non-normal parenthesis and the proof context.')
fix(305,97,104,104,112,r"""على~$\delta$~!!a{proof} لـ~$\Gamma \Sequent N' : !A$. ومن ثم فإن كل حد لامبدا ليس في صيغة عادية يختزل ببيتا إلى حد آخر. وتسمى هذه الخاصية \emph{التقدم}.

ويضمن التقدم مع حفظ النوع ألا ``تعلق'' عملية اختزال بيتا لحدود لامبدا أبدًا. فإذا كان الحد صحيح النوع ولم يكن في صيغة عادية، اختزل إلى حد آخر صحيح النوع (وله النوع نفسه).""",'Restore the conclusion in context and the full progress claim. A different canonical-forms argument limited it to closed terms and introduced neutral open terms.')
save('TYPE')
