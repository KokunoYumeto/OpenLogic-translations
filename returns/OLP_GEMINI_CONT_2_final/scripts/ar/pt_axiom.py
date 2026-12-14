# SPDX-License-Identifier: MIT
from pt_core import *
fix(49,17,31,16,19,'','The accepted section moves directly to monotonicity. Neither the substituted Ax0–Ax3 presentation nor the preceding local note on support is part of it.')
fix(49,47,60,25,29,'','The equivalence before the numbered properties has no separate proof in this section. Remove the inserted finite-subset proof.')
fix(49,105,107,65,70,r"""\item افترض أن~$\Gamma_0 \cup \{!A\} \Proves \lfalse$.""",'The opening item assumes only the first premise in prose. It leaves the other premise to the derivation.')
fix(49,119,126,76,82,r"""\item نفترض أن~$\Gamma_0 \cup\{\lnot !A\} \Proves \lfalse$.

\begin{derivation}
1. & $\Gamma_0 \cup\{\lnot !A\} \Proves \lfalse$ & \foreignlanguage{arabic}{فرض} \\
2. & $\Gamma_0 \Proves \lnot !A \lif \lfalse$ & \foreignlanguage{arabic}{مبرهنة الاستنباط} \\
3. & $\Gamma_0 \Proves (\lnot !A \lif \lfalse) \lif !A$ & Ax0 \\
4. & $\Gamma_0 \Proves !A$ & MP 2, 3 \\""",'The accepted second argument starts with a negated assumption, reverses the polarity of the conditional and ends with the unnegated conclusion.')
fix(49,129,130,85,86,r"""\item نفترض أن~$\Gamma \cup \{ !A \} \Proves \lfalse$ وأن""",'The third case starts with Gamma itself. The first finite witness had been introduced by an unaccepted change.')
sub(49,170,170,121,125,r'$\Gamma_0 \Proves !A$',r'$\Gamma_0 \Proves !A \lor !B$','The third derivation line has the printed disjunction despite the statement just below it.')
sub(49,189,189,143,144,r'$\Gamma_0 \subseteq \Gamma$',r'$\Gamma_0 \cup \Gamma_1 \subseteq \Gamma$','The modus ponens closing sentence refers to a union of both indexed sets.')
fix(49,222,245,176,185,r"""بالاستقراء على~$\mathsf{Thm}_\Gamma$. إذا كانت~$!A$ مسلّمة، فكذلك
$\lforall[x][!A]$. وإذا كان~$!A\in \Gamma$، لم يكن~$x$ حرًا في~$!A$، فتكون
$!A \lif \lforall[x][!A]$ مسلّمة (\textbf{Ax3})، ويكون
$\Gamma \Proves \lforall[x][!A]$ بـMP. افترض الآن أن~$!A$ تنتج بـMP لأن
$\Gamma \Proves !B$ و$\Gamma \Proves !B \lif !A$. بفرض الاستقراء يكون
$\Gamma \Proves \lforall[x][!B]$ و$\Gamma \Proves \lforall[x][( !B \lif !A)]$.
لكننا نحصل أيضًا بـ\textbf{Ax2} على
\[ \Gamma \Proves
\lforall[x][( !B \lif !A)] \lif (\lforall[x][ !B] \lif \lforall[x][!A]), \]
وبتطبيق MP مرتين نحصل على~$\Gamma \Proves \lforall[x][!A]$ كما أردنا.""",'Restore induction over the theorems, the axiom and hypothesis cases, Ax2 and both modus ponens applications. The replacement was a fresh-constant proof by another calculus.')
fix(49,256,290,193,209,r"""ليكن~$!A_1,\ldots,!A_n$ برهانًا لـ~$!A$ من~$\Gamma$، بحيث~$!A=!A_n$.
اختر متغيرًا~$x$ لا يظهر في~$!A_1,\ldots,!A_n$، وانظر في المتتالية الجديدة
$\Subst{!A_1}{x}{c},\ldots,\Subst{!A_n}{x}{c}.$ وهذه المتتالية برهان
لـ~$\Subst{!A}{x}{c}$ من~$\Gamma$. ففي الواقع، لكل~$i=1,\ldots,n$،
\begin{itemize}
\item إذا كانت~$!A$ مسلّمة، فكذلك~$\Subst{!A_i}{x}{c}$؛
\item إذا كان~$!A_i \in \Gamma$، فلأن~$c$ لا يظهر في~$\Gamma$ يكون
$\Subst{!A_i}{x}{c} = !A_i \in \Gamma$؛
\item إذا حُصّل~$!A_i$ من~$!A_j$ و$!A_j \lif !A_i$، فإن
$\Subst{!A_i}{x}{c}$ ينتج بـMP من~$\Subst{!A_j}{x}{c}$ و
$\Subst{(!A_j \lif !A_i)}{x}{c} = \Subst{!A_j}{x}{c} \lif \Subst{!A_i}{x}{c}$.
\end{itemize}
ومن الواضح أن~!!{constant}~$c$ لم يعد يظهر في المتتالية الجديدة. ولتكن
$\Gamma'$ الآن مؤلفة من تلك ال!!{formula}s من~$\Gamma$ التي تظهر في
الـ!!{derivation} لـ~$\Subst{!A}{x}{c}$؛ فلا يكون~$x$ حرًا في أي
!!{formula} في~$\Gamma'$، ويكون~$\Gamma' \Proves \Subst{!A}{x}{c}$.
وبالتعميم (\olref{thm:Generalization}) يكون
$\Gamma' \Proves \lforall[x][\Subst{!A}{x}{c}]$، ومن ثم بالرتابة
$\Gamma \Proves \lforall[x][\Subst{!A}{x}{c}]$ كما أردنا.""",'Give the full substituted sequence, three cases for each line, the smaller context and the reference to generalization. The other proof introduced a permutation and two new eigenconstants.')
sub(49,307,307,226,228,r'\Subst{!A}{y}{c}',r'\Subst{!A}{y}{x}','The proof of the free-for lemma begins with substitution for x, only switching to c at the next occurrence.')
sub(49,336,337,251,254,'، مع اختيار\nثابته المميز الجديد من~'+r'$\mathcal E\setminus\{c\}$،','','Generalization here has no separate instruction selecting a fresh constant from an auxiliary set.')
fix(49,343,345,257,260,r"""\lforall[x][\Subst{!A}{x}{c}]$ متناظر تمامًا، فتتبع النتيجة بـTaut.""",'The converse is symmetric and Taut finishes the argument directly. The fresh-constant prescription and the additional justification about c are absent.')
save('AXIOM')
