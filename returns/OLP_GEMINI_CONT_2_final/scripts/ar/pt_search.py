# SPDX-License-Identifier: MIT
from pt_core import *
sub(294,25,25,25,28,'منتهية أو لامتناهية ','','The definition uses a sequence. Its subsequent discussion of the two cases is separate.')
fix(294,30,33,30,34,r"""لها~!!a{proof}. ولا بد بوضوح من وجود مقدمة كهذه لكل~$n$، وإلا لكانت الخوارزمية قد وجدت~!!a{proof}. ونجعل~$C_n$
مجموعة~!!{constant}s المرتبطة بالمتتالية~$\Pi_n \Sequent \Delta_n$.""",'The accepted premise condition covers each n. The extra last-node convention and the replacement of Delta by Lambda at C_n belonged to the proposed repair.')
pair(294,1,2,'The membership test preceding the interpretation of a constant uses the domain of M, not the smaller generating set C.')
pair(294,4,4,'At the function output the accepted argument list ends at n even though the input list ends at m.')
pair(294,5,5,'The predicate interpretation uses the nth domain power and the occurrence with last argument t_n despite the preceding m-tuple.')
pair(294,6,6,'The satisfaction side of the atomic biconditional uses R through t_n.')
pair(294,7,7,'The Theta membership side uses the same n-ending atomic formula.')
fix(294,100,109,107,116,r"""لاحظ أولًا أنه إذا وقع~$!A^i$ في
$\Pi_n \Sequent \Lambda_n$، فإن~$!A^i$ يقع أيضًا في
$\Pi_{n+1} \Sequent \Lambda_{n+1}$ ما لم يكن~$i$ أصغر مؤشر في~$\Pi_n \Sequent \Lambda_n$. ولأن أصغر مؤشر يزداد في المتتاليات العليا التي تُضاف في كل مرحلة، نصل في النهاية إلى
$\Pi_n \Sequent \Lambda_n$ يقع فيها~$!A^i$ ويكون~$i$ أصغر مؤشر. وفي المرحلة~$n+1$ تختزل الخوارزمية~$!A^i$.
وبعبارة أخرى، إذا كان~$!A\in\Theta$، فلبعض~$n$ يكون
$\Pi_n=\Pi_n',!A^i$ ويكون~$i$ أصغر مؤشر. وإذا كان~$!A\in\Xi$،
فلبعض~$n$ يكون~$\Lambda_n=\Lambda_n',!A^i$ ويكون~$i$ أصغر مؤشر.""",'Restore the actual growth argument about the least index. The narrower ordering on non-atomic occurrences and the different claim about new indices only occur in the proposed account.')
sub(295,54,55,65,67,'المقدمة ذات النسخ\nالثلاث',r'المقدمة~$\Gamma \Sequent \Delta, !A \land !B, !A \land !B, !A \land !B$','The third step is a full sequent with three conjunctions. The short reference to three copies did not give that premise.')
sub(295,60,61,73,75,'سياقات\nمختلفة',r'$\Gamma_1$ و$\Gamma_2$ و$\Delta_1$ و$\Delta_2$ مختلفة','The backtracking instruction explicitly names all four choices to reconsider.')
sub(296,109,109,117,120,r'، بدل إدخال ثابت قد يقع خارج~$C$','','Only the first constant fallback is stated. An alternative involving a constant outside C has no accepted counterpart.')
sub(297,129,129,131,133,'فرع مفتوح','فرع','In the every-stage instruction every branch is included without a new open-branch restriction.')
fix(297,134,136,136,140,'قبل.','The extra suspension and restart policy for unavailable terms does not occur between the term test and the failed-search argument.')
fix(297,140,142,141,144,r"""$\sFmla{\True}{\lforall}$ و$\sFmla{\False}{\lexists}$، اللتين طُبّقتا على كل حد متاح؛ وإما أن ينتج شجرة لامتناهية متناهية التشعب،""",'Name both signed forms and their application to every available term. The substitution about generating terms from constants and functions displaced both signs.')
fix(297,162,164,164,167,r"""متتاليةً من الصورة~$!A,\Pi\Sequent\Lambda,!A$. وقد تُسند""",'The closure-to-sequent translation goes straight from a complementary pair to duplicate labels. The second closure by true falsum was an inserted case.')
save('SEARCH')
