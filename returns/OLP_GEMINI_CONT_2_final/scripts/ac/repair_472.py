# SPDX-License-Identifier: MIT
"""Remove the submitted off-source auxiliary system, keeping the recorded local conditions."""
from edit_text import *
import re
prefix='first-order-logic/axiomatic-deduction/'
def ident(s):
 t=re.sub(r'(?<![A-Za-z\\])([xcijn])(?![A-Za-z])',lambda m:r'{\OLId{latin-ordinary}{'+m[1]+'}}',s)
 t=t.replace(r'\Gamma',r'{\OLId{greek-variable}{Gamma}}').replace('_1',r'_{\OLMathNumeral{1}}')
 return t
def repair(key,f,a,b,en,ee,txt,note,reason='unrecorded change to the proof system'):
 replace('axd-'+key,prefix+f,a,b,en,ee,txt,note,reason)
def orig(f,n):
 return (B/'content'/(prefix+f+'.tex')).read_text().splitlines()[n-1]
def fixes():
 f='axioms-rules-quantifiers'
 repair('pool',f,22,28,21,24,'','The extra infinite reserve of constants is absent from the English. Proposal 474 instead permits fresh constants in a finite extension.')
 for n,ln,label in [(33,25,'universal'),(36,28,'existential')]:
  repair('constant-'+label,f,n,n,ln,ln+1,orig(f,n).replace('غير وارد','ثابت غير وارد'),'After removal of the auxiliary pool, keep the explicit constant requirement of proposal 474 in the '+label+' rule and its three freshness checks.','missing constant qualification')
 repair('lemma',f,44,87,34,36,'','After the abbreviation the English section ends. A separate strengthening lemma and tree induction were appended, beyond the renaming argument of proposal 474 at transitivity.')
 f='proof-theoretic-notions'
 repair('joint',f,82,87,70,78,orig(f,82).split(' وشجرتا')[0]+r'''
وقبل وصلهما نجدّد كل ثابت مميّز لقاعدة مكمّمات بالنسبة إلى اتحاد الدّعمين،
فننسخ الاشتقاق الجزئي المنتهي بمقدمة القاعدة ونبدّل ثابته المميّز في النسخة
كلّها بثابت جديد. ولا يقع ذلك الثابت في نتيجة القاعدة ولا في المقدمات
الأصلية، فتبقى على حالها. وبتكرار ذلك للتطبيقات المتناهية تصحّ
ال!!{derivation}ان معًا على الدعم المشترك. ولتكن الأولى'''.replace('ال!!{derivation}ان','الاشتقاقان'),'A reference to the added lemma displaced the actual finite renaming procedure. Retain the two finite supports and spell out copying and uniform renaming as required by proposal 474 and E95.')
 f='proving-things-quant'
 repair('example',f,18,18,15,17,orig(f,18).replace(r'\in\mathcal E',''),'The example retains the fresh constant and both matrices under proposal 474. Its restriction to the added pool has no corresponding condition.')
 f='provability-quantifiers'
 repair('deduction',f,28,45,28,31,ident(r'''بمبرهنة الاستنباط يكون~$\Gamma \Proves \ltrue \lif !A(c)$. ولما كان~$c$
لا يقع في~$\Gamma$ ولا في~$\ltrue$، حصل لنا~$\Gamma \Proves
\ltrue \lif \lforall[x][!A(x)]$. ولأن~$\Proves \ltrue$ بمقتضى
\olref[prp]{ax:ltrue}، نستنتج بإثبات المقدَّم (\olref[ded]{prop:mp})
$\Gamma \Proves \lforall[x][!A(x)]$.'''),'The proof used an auxiliary permutation in place of the deduction theorem. Restore the opening steps, preserving the truth symbol of E99 and the truth axiom and modus ponens of proposal 474.','missing accepted proof steps')
 f='provability'
 repair('generalization',f,221,244,176,185,ident(r'''نستقرئ على~$\mathsf{Thm}_\Gamma$. فإن كانت~$!A$ مسلّمة، كانت
$\lforall[x][!A]$ مسلّمة أيضًا. وإن كان~$!A\in \Gamma$، فليس~$x$ حرًا
في~$!A$، فتكون~$!A \lif \lforall[x][!A]$ مسلّمة (\textbf{Ax3})، ومنه
$\Gamma \Proves \lforall[x][!A]$ بإثبات المقدَّم. ولتكن~$!A$ الآن لازمة
بإثبات المقدَّم من~$\Gamma \Proves !B$ و$\Gamma \Proves !B \lif !A$.
فبفرض الاستقراء~$\Gamma \Proves \lforall[x][!B]$ و$\Gamma \Proves
\lforall[x][( !B \lif !A)]$. وبمقتضى \textbf{Ax2} أيضًا
\[
\Gamma \Proves \lforall[x][( !B \lif !A)] \lif (\lforall[x][ !B] \lif \lforall[x][!A]),
\]
فبإجراء إثبات المقدَّم مرتين نحصل على~$\Gamma \Proves \lforall[x][!A]$، وهو المطلوب.'''),'The submitted six-line quantifier-rule argument replaced induction on the theorem set. Restore the axiom, premise and modus ponens cases including the displayed Ax2 instance.','missing accepted proof')
 repair('weak',f,255,288,193,209,ident(r'''ليكن~$!A_1,\ldots,!A_n$ برهانًا لـ~$!A$ من~$\Gamma$، فيكون~$!A=!A_n$.
اختر متغيرًا~$x$ لا يرد في~$!A_1,\ldots,!A_n$، وانظر في المتتالية الجديدة
$\Subst{!A_1}{x}{c},\ldots,\Subst{!A_n}{x}{c}.$ وهذه المتتالية برهان
لـ~$\Subst{!A}{x}{c}$ من~$\Gamma$. فإنّه لكل~$i=1,\ldots,n$:
\begin{itemize}
\item إن كانت~$!A$ مسلّمة، كانت~$\Subst{!A_i}{x}{c}$ مسلّمة أيضًا.
\item وإن كان~$!A_i \in \Gamma$، فإذ لا يقع~$c$ في~$\Gamma$ يكون
$\Subst{!A_i}{x}{c} = !A_i \in \Gamma$.
\item وإن استُخرجت~$!A_i$ من~$!A_j$ و$!A_j \lif !A_i$، لزمت~$\Subst{!A_i}{x}{c}$
بإثبات المقدَّم من~$\Subst{!A_j}{x}{c}$ و$\Subst{(!A_j \lif !A_i)}{x}{c}
= \Subst{!A_j}{x}{c} \lif \Subst{!A_i}{x}{c}$.
\end{itemize}
وواضح أن ال!!{constant}~$c$ لا يرد في المتتالية الجديدة. ولتكن~$\Gamma'$
مجموعة ال!!{formula}s من~$\Gamma$ الواردة في !!{derivation}~$\Subst{!A}{x}{c}$؛
فلا يكون~$x$ حرًا في شيء من !!{formula}s~$\Gamma'$، ويكون~$\Gamma' \Proves \Subst{!A}{x}{c}$.
وبالتعميم (\olref{thm:Generalization}) يكون~$\Gamma' \Proves \lforall[x][\Subst{!A}{x}{c}]$،
ومنه بالرتابة~$\Gamma \Proves \lforall[x][\Subst{!A}{x}{c}]$، وهو المطلوب.''').replace('=1,',r'={\OLMathNumeral{1}},'),'The alternative permutation proof omitted the substituted sequence, all three justifications and the final generalization from used premises. Restore the accepted argument including the unindexed axiom in the first case, as recorded in ENGLISH_FINDINGS. The submitted proof did not have the replacement from proposal 474.','missing accepted proof')
 repair('change1',f,333,334,252,254,orig(f,333).split('، مع اختيار')[0],'The first direction uses generalization directly. The extra choice from the special pool has no English counterpart.')
 repair('change2',f,340,342,257,259,orig(f,340).split('، مع اختيار')[0]+'، فتنتج القضية بـTaut.','The converse appeals to symmetry and tautological consequence. Remove further pool choices and the added explanation claiming preservation through the deduction theorem.')
if __name__=='__main__':
 fixes()
 apply()
