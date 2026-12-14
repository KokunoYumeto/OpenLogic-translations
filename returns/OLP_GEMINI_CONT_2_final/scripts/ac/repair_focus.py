# SPDX-License-Identifier: MIT
"""Local content findings outside the proof and calculation changes that are registered."""
from edit_text import *
import re
def base(f,i,j=None):
 return '\n'.join((B/('content/'+f+'.tex')).read_text().splitlines()[i-1:j or i])
def typed(text):
 def convert(m):
  x=m[0]
  if x.isdigit():return r'{\OLMathNumeral{'+x+'}}'
  if x.startswith('\\'):return x
  if len(x)==1:return r'{\OLId{latin-'+('looped' if x.isupper() else 'ordinary')+'}{'+x+'}}'
  return x
 return re.sub(r'\\[A-Za-z]+|[A-Za-z]+|[0-9]',convert,text)
f='computability/recursive-functions/halting-problem'
replace('halting-cases',f,74,81,74,89,typed(r"""مبرهنة كليني للصورة السوية فهرسًا~$e_d$.
ولننظر في قيمة~$h(e_d,e_d)$؛ فلها حالتان، هما~$0$ و~$1$.
\begin{enumerate}
\item إذا كان~$h(e_d,e_d)=1$، كانت~$\cfind{e_d}(e_d)\fdefined$.
  ولكن~$\cfind{e_d}\simeq d$، و$d(e_d)$ معرّفة إذا وفقط إذا كان
  $h(e_d,e_d)=0$. فإذن~$h(e_d,e_d)\neq 1$.
\item وإذا كان~$h(e_d,e_d)=0$، كانت~$\cfind{e_d}(e_d)\fundefined$.
  ولكن~$\cfind{e_d}\simeq d$ أيضًا، و$d(e_d)$ غير معرّفة إذا وفقط إذا
  كانت~$\cfind{e_d}(e_d)\fdefined$.
\end{enumerate}
فحاصل الأمر أن~$e_d$ لا يمكن، بعدُ، أن يكون فهرسًا لدالة عودية جزئية.
ولو كانت~$h$ عودية جزئية لكانت~$d$ كذلك، ولجاز لنا حينئذ تعريف~$e_d$
بأنه فهرس لها. فلا بد من الحكم بأن~$h$ لا تكون عودية جزئية."""),
 'A single displayed contradiction replaced both tests of the diagonal value and the conclusion about the index. The non-index alternative is omitted under the corresponding recorded erratum.','abridged proof')
f='computability/recursive-functions/primes'
x=base(f,16)
replace('dividend',f,16,16,17,18,x.replace('، كتبنا',typed(r'، أي إذا كان باقي قسمة~$x$ على~$y$ هو~$>0$، كتبنا')),
 'The multiple criterion and positive divisor hypothesis are the recorded reading of PR 475. The next parenthesis lacked the remainder comparison entirely. Restore the accepted dividend and divisor in that gap because the proposal reversing them was absent.','missing clause')
f='sets-functions-relations/arithmetization/reals'
replace('reduced-choice',f,21,24,30,32,base(f,22)+'\n'+base(f,23).replace('طبيعيين موجبين','طبيعيين')+'\n'+'لا يقبل الكسر مزيدًا من الاختزال. ومن المساواة ينتج',
 'The chosen representation in the English proof is irreducible. The added least-sum argument and the note introducing it do not correspond to the proposals on the sign of the root, the commented algebra or the historical date.','unrecorded proof alteration')
replace('reduced-conclusion',f,49,50,67,69,typed(r"""فيكون~$n$ زوجيًّا أيضًا. فكلا العددين~$m$ و$n$ زوجي، فالكسر
$\nicefrac{m}{n}$ \emph{يقبل} مزيدًا من الاختزال. وهذا خلف."""),
 'The second proof derives reducibility from the two even numbers. The local proof instead introduced a second half and compared sums. Restore the stated contradiction to the initial choice.','different conclusion')
f='proof-theory/natural-deduction/translation-G2i'
replace('scope-of-discharge',f,55,56,42,45,base(f,55).replace('، وألا يظهر','، وأنّ')+'\n'+typed(r'  الوسم~$x$، إن فُرِّغ، لا يظهر إلا فوق الاستدلال الذي يفرّغه.'),
 'The condition restricts all occurrences of a discharged label to the subproof above its discharge. The earlier clause merely repeated the fact of discharge. Keep the adjoining convention on fresh copies.','incorrect logical scope')
f='second-order-logic/sol-and-set-theory/power-of-continuum'
x=base(f,138)
replace('continuum-scope',f,138,138,104,108,x.replace('][{','][({',1).replace(')]) \\lif','))]) \\lif'),
 'The expanded continuum predicate retained under BN-SRC-265 must quantify over the whole equivalence, as in the defining display at English line 108. The ungrouped body let the scope end at the first atomic formula.','scope of equivalence')
f='proof-theory/propositions-as-types/type-preservation'
g=r'{\OLId{greek-variable}{Gamma}}'
replace('progress-hyp',f,93,94,99,102,base(f,93,94).replace(r'\emph{مغلقًا} من النوع~$!A$ وكان له ردكس~',r'من النوع~$!A$ بالنسبة إلى سياق~$'+g+r'$، وكان له ردكس~').replace('، احتوى البرهان',' (أي لم يكن في صورة عادية)، احتوى البرهان').replace(r'$\Sequent',r'$'+g+r'\Sequent'),
 'The premise applies to a term typed in a context. The restriction to closed terms removed that context, its role in the displayed sequent and the normal-form gloss.','missing hypothesis')
replace('progress-context',f,97,97,105,106,base(f,97).replace(r'$\Sequent',r'$'+g+r'\Sequent'),
 'The reduced term has the same type in the original context. Its conclusion had an empty antecedent.','missing formula context')
replace('progress-values',f,102,108,106,112,'',
 'The preceding paragraph already states progress and type preservation for the full conversions under PR 483. The independent closed-value and canonical-forms assertion has no counterpart in that proposal or the English conclusion.','unrecorded additional claim')
f='proof-theory/propositions-as-types/normalization'
replace('two-positions',f,186,187,206,215,typed(r"""  يحصل الحدان~$N_1$ و$N_2$ من~$N$ بإبدال الردكس~$M_1$ أو~$M_2$
  بمختزَله، على الترتيب. والردكسان~$M_1$ و$M_2$ حدان جزئيان من~$N$،
  فلا يتداخلان؛ أي إن أحدهما حد جزئي من الآخر، أو يقعان في موضعين
  مختلفين غير متداخلين من~$N$.
  إذا تطابق موضعا الردكس المقلَّصان، كان~$N_1=N_2$. وإذا كانا منفصلين،
  تبادل التقليصان موضعيهما. ولننظر في هذه الحالة الأخيرة؛ يكون~$N$ على
  الصورة~$N(M_1,M_2)$. فإن أبدلنا~$M_1$ بمختزَله~$M_1'$ حصل~$N_1$،
  وهو~$N(M_1',M_2)$، وإن أبدلنا~$M_2$ بمختزَله~$M_2'$ حصل~$N_2$،
  وهو~$N(M_1,M_2')$. وكلاهما يختزل إلى~$N(M_1',M_2')$.
  وأما الحالة الأخرى فلنفرض أن~$M_2$ حد جزئي من~$M_1$، وعكسها نظيرها.
  وإذا كان أحدهما داخل الآخر، نفحص قاعدة الاختزال"""),
 'The explanation of the two positions and the explicit disjoint reduction paths were absent. Preserve the recorded coinciding-position and residual cases.','abridged proof')
replace('projection',f,191,191,216,221,base(f,191)+'\n'+typed(r"""  ومثاله أن يكون~$M_1\ident\proj{1}{\pair{O_1}{O_2}}$، فيختزل إلى~$O_1$.
  فإن كان~$M_2$ حدًّا جزئيًا من~$O_1$، أفضى تحويل~$M_2$ إلى~$O_1'$.
  فتحويل~$M_1$ أولًا ثم~$M_2$ يفضي إلى~$O_1'$. وأما تحويل~$M_2$ أولًا
  فيعطي~$\proj{1}{\pair{O_1'}{O_2}}$، وهذا يختزل أيضًا إلى~$O_2$.""").replace(r'\proj{{\OLMathNumeral{1}}}',r'\proj{1}'),
 'The concrete projection example was wholly missing. Restore the two orders and the last target as printed in English. The proposed change to that target had no prior classical witness. See the English finding for lines 218–223.','missing example')
if __name__=='__main__':apply()
