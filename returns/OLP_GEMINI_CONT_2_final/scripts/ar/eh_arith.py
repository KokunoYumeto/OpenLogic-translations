# SPDX-License-Identifier: MIT
"""Restore the MSA arithmetization arguments at their accepted English scope."""
from eh_repair import *
def replace(i,e,b,s,t,why):
 r=ar(i,b);assert s in r,(i,e,b,s)
 ch(i,e,b,r.replace(s,t),why)
ch(110,25,'بحيث $\\len{z}=n$، ولكل $i<n$ تكون','بحيث لكل $i<n$ تكون','The first condition quantifies over the entries without an additional equality restricting sequence length.')
ch(110,(47,52),(48,54),r"""$s_0$، \dots، $s_{k-1} = s$ من !!{formula}s تسجل كيفية تكوين~$s$ من
!!{formula}s ذرية وفق قواعد التكوين. وشفرة كل $s_i$ (بل وشفرة
المتتالية $\tuple{s_0, \dots, s_{k-1}}$ نفسها) أصغر من الشفرة~$x$
لـ~$s$.""",'The accepted statement bounds every entry and the whole sequence strictly by the formula code. The local version supplied a distinct argument about repetitions, subformulas and prime powers.','in031 110 / E188')
ch(110,(84,89),(86,92),ar(110,87)+'\n'+eng(110,(86,89)),'The condition for the sentence predicate gives only the bounded free occurrence test in English. Restore its display and remove the additional formula test and annotation.')
ch(111,(44,47),(43,45),ar(111,43)+'\n'+ar(111,45),'The symbol list proceeds from the comma code to variables without two extra tagged assignments to truth and the biconditional.')
replace(113,(119,122),115,'$c$','$a$','The accepted explanatory sentence uses the letter for the formula code in the final comparison with the earlier line.')
ch(113,(123,134),(116,128),(123,134),'Remove the added outer quantification over earlier lines in the first quantified inference test. The unbound index is printed this way in the source.')
replace(113,(135,137),129,'للثابت والمتغير','للمتغير والثابت','The source lists variable and constant in that order when explaining the use of term codes.')
ch(113,(143,148),(135,144),r"""\item يكون $d$ عدد غودل لـ!!{derivation} صحيح إذا وفقط إذا كان كل
  سطر فيه بديهية أو مبررًا بإثبات المقدّم أو بـ\QR. ومن ثم:
"""+eng(113,(145,148)),'The axiomatic derivation test ranges over all lines. The local guard imposing a nonempty valid sequence changed both the definition and its display.')
ch(113,(163,166),(160,162),r"""العلاقة $\Prf[\Gamma](x, y)$ التي تعبّر عن أن «$x$ شفرة
!!a{derivation}~$\delta$ لـ$!A$ من~$\Gamma$ و$y$ عدد غودل
لـ~$!A$» عودية بدائية.""",'Restore the stated relation for a derivation from the premise set. The reformulation in terms of an empty-premise nested conditional belongs later in the proof.')
ch(113,(171,174),(167,169),r"""«$y\in\Gamma$». علينا أن نثبت أن العلاقة $\Prf[\Gamma](x,y)$ عودية
بدائية، حيث تصدق $\Prf[\Gamma](x,y)$ إذا وفقط إذا كان $y$ عدد غودل
لـ!!a{sentence}~$!A$ وكان~$x$ شفرة !!a{derivation} لـ~$!A$ من~$\Gamma$.""",'The opening proof restates the iff for a sentence and its derivation directly, before the deduction theorem is introduced.')
replace(113,(190,193),184,'نعدّه عدد غودل','نعدّ $x$ عدد غودل','The second reading of the number as a proof of a nested conditional names the code explicitly.')
ch(113,(198,202),193,201,'The inner operation of the recursive clause uses the shorter conditional name with three arguments in the accepted display.')
ch(113,(207,210),(200,202),ar(113,200)+'\n'+ar(113,202),'Remove the orphaned annotation claiming the proposition was revised to describe a closed derivation.')
ch(114,(79,83),'ثم $p_0$ رمز ال!!{derivation}\n    الجزئي المباشر، ثم عدد غودل للنتيجة','وعدد غودل للنتيجة','The English commentary on the tuple moves from the number of premises to the conclusion code. The inserted explanation of the intermediate proof code is absent.')
ch(114,(88,91),(89,91),ar(114,89)+'\n'+ar(114,91),'The former annotation about listing all four fields no longer applies to the restored example.')
ch(114,(99,103),(99,108),r"""  قاعدته الأخيرة. والخاصية $\fn{Sequent}(s)$ المعرّفة بـ
"""+eng(114,(101,103)),'Only length and the condition on the concatenated sentences occur in the accepted sequent test. The sequence-code predicates and their introduction were additions.')
ch(114,(163,171),(165,173),(163,171),'Restore the fully spelled out end-sequent operation in all three equations of the right conjunction test.')
replace(114,184,185,'وحد مغلق','وحد','The right existential example requires a term in the text, without the added restriction to closed terms.')
ch(114,(190,203),(189,203),(190,203),'The original right existential equations specify the two end-sequents, arity and rule number. The variable and closed-term predicates appeared only in the proposed addition.')
ch(114,(205,211),(205,211),(205,211),'Use the source form of the end-sequent operation in the sentence check and in the final initial-sequent alternative.')
replace(114,212,212,'لـ$p$','لـ$d$','The explanatory sentence switches the name of the derivation code in English. Preserve that switch.')
ch(114,(243,247),(242,249),r"""  صحيح. ومن ثم تصدق $\fn{Deriv}(d)$ إذا وفقط إذا
"""+eng(114,(245,247)),'The proof introduces the derivation predicate with its original argument and quantifies over its subtree sequence without an additional tree-code check.')
ch(114,(268,274),(268,272),ar(114,(268,272)).replace('EndSeq','EndSequent').replace('_0=y$','_0=x$'),'The prose leading to the proof predicate uses the long operation name and equates the sole succedent code to the first argument, unlike the following display.')
ch(114,(277,283),(276,282),(277,283),'The final proof-predicate display uses the full end-sequent name while retaining the second argument for the conclusion code.')
ch(115,(218,224),(207,213),(218,224),'Remove the added square brackets that changed the scope of the sentence test in the last-rule disjunction.')
ch(115,(258,262),(244,251),r"""  صحيح. ومن ثم تصدق $\fn{Deriv}(d)$ إذا وفقط إذا
"""+eng(115,(260,262)),'The proof checks every immediate inference through the subtree sequence. No separate tree-code condition occurs in the natural deduction argument.')
ch(115,(282,285),(270,272),r"""  $\delta_{i+1}$ !!{derivation} جزئيًا مباشرًا من~$\delta_i$. فإذا وُجدت
  متتالية كهذه لا ينتهي فيها أي~$\delta_i$ باستدلال وسم تفريغه~$n$،
  كانت~$!A$ فرضًا في حالة !!a{undischarged} في~$\delta$.""",'The condition is existence of a sequence without a matching discharge label. A separate convention for the zero label altered the test.')
ch(115,(287,302),(274,296),r"""  تزوّدنا الدالة العودية البدائية $\fn{SubtreeSeq}(d)$ بمتتالية من
  أعداد غودل لجميع الـ!!{derivation}s الجزئية من~$\delta$. وكل متتالية
  من أعداد غودل لـ!!{derivation}s جزئية من~$\delta$ متتالية جزئية منها.
  وكون متتالية جزئية من أخرى علاقة عودية بدائية: تصدق
  $\fn{Subseq}(s, s')$ إذا وفقط إذا كان
  $\bforall{i<\len{s}}{\lexists[j<\len{s'}][(s)_i = (s')_j]}$.
  وكذلك كون !!{derivation} ما جزئيًا مباشرًا من آخر: تصدق
  $\fn{Subderiv}(d, d')$ إذا وفقط إذا كان
  $\bexists{j<(d')_0}{d = (d')_j}$. ولذلك يمكننا تعريف
  $\fn{OpenAssum}(z, d)$ بالصيغة
"""+eng(115,(296,302)),'The English derives the open-assumption predicate via a subsequence criterion. The replacement used a path coding, a new bound and a shifted child index.')
if __name__=='__main__':output('REPAIR_ARITH.tsv')
