# SPDX-License-Identifier: MIT
from pt_core import *
pair(280,0,1,'The unary conclusion in the opening graft uses the third schematic letter in the consequent.')
pair(280,1,2,'The one-line proof invokes the height of the unindexed derivation.')
fix(281,110,111,111,115,r'''    $\lexists[x][!A(x,c)]$، والثاني لـ$!C$ من الفرض
    المفتوح~$!A(a,t)$. ولأن~$a$ متغير مميز في~$\delta$، فلا تظهر''','The two induction results retain the source witness parameter, conclusion and unlabelled open assumption.')
fix(281,114,127,117,125,en(281,117,124)+r'''
    صحيحًا: $\Subst{!A(x,t)}{a}{x} \ident \Subst{!A(a,c)}{t}{c}$، ولا تحتوي النتيجة~$!C$ ولا أي فرض مفتوح على~$a$.''','Restore the printed single-premise universal introduction and following substitution identity in the existential case, despite the mismatch with its context.')
pair(283,0,13,'The immediate-subproof picture repeats the second subscript at the position corrected in the proposal.')
sub(283,175,175,190,194,r' و(في~\Log{N1c}) \FalseCl{}','','Only implication and negation introduction are listed at this point in the definition of discharge.')
pair(283,1,20,'The two immediate subproofs are identified by their conjunction.')
pair(283,2,21,'The printed height equality uses the first two indices.')
fix(284,41,43,40,47,ar(284,41),'End the convention after the relevant premise. There is no further classical-falsity case before the proposition.')
sub(284,130,130,137,139,r"~$\delta_1'$",'','Leave the proof unnamed until the case distinction.')
pair(284,0,8,'The open assumption belongs to the primed proof without a numeral.')
pair(284,1,9,'The source gives unprimed labels in both discharged-assumption diagrams.')
sub(285,24,24,23,26,r'و$!C \ident !A$ إذا كانت $\Delta = \{!A\}$',r'و$\Delta = \{!A\}$ بخلاف ذلك','The proposition gives the singleton alternative without identifying the conclusion with its member.')
sub(285,30,30,29,33,r'$\Log{G2i}+\Cut$',r'\Log{G2ci}','The proof opening prints the longer calculus name, without adding cut.')
pair(285,0,2,'The antecedent-weakening illustration actually prints the right side on its label.')
fix(285,73,73,73,76,r'    يزيد أيضًا على عدد نسخ~$!A$ في~$\Gamma \cup \{!A\}$.','Give the source union in the last multiplicity comparison.')
fix(285,84,90,86,93,ar(285,84,90).replace(r'هو~$\delta_1$ للمتتالية',r'للمتتالية').replace(r'$\delta_1$',r'$\pi_1$'),'Remove the inserted name for the result of induction. The substitution and the discharge argument both refer to the same original proof.')
fix(285,121,123,122,125,r'''    نعيد تسمية جميع الصيغ ووسوم التفريغ في~$\pi_1$ بحيث
    لا يظهر أي وسم في كل من~$\delta_1$ و$\delta_2$. عندئذ يقابل السياق
    $\Gamma_1' \cup \Gamma_2'$ السياق~$\Gamma_1 \cup \Gamma_2$. ولأن~$x:!B$ يظهر في''','Restore the named proof in the relabelling instruction and both context unions after the case split.')
pair(285,10,11,'The implication-elimination diagram omits the additional primed context in the source.')
fix(285,153,156,153,158,r'''    $\Gamma_2' \Sequent !A$. وبإعادة تسمية جميع الصيغ ووسوم التفريغ
    في~$\pi_2$، يمكننا ضمان ألا يظهر أي وسم في كل من
    $\delta_1$ و$\delta_2$. وعندئذ يقابل السياق~$\Gamma_1' \cup \Gamma_2'$
    السياق~$\Gamma_1 \cup \Gamma_2$. ونحصل على~!!a{proof}~$\delta$ بتطبيق''','The conjunction case gives the same succedent twice and names the second sequent proof before forming both unions.')
pair(285,16,15,'Keep the projection rule as printed without an explicit numerical selector.')
fix(285,198,199,198,201,r'    في الحالة الثانية نتخذ~$\delta$ ليكون~$\delta_2$. وإلا استبدل بكل مسلّمة','The last cut case does not instruct a prior relabelling of both copies.')
fix(285,203,204,200,204,ar(285,204),'The source proof stops after the substitution case without a blanket conclusion about the remaining rules.')
pair(286,0,0,'The proposition names the natural-deduction calculus again in its second parenthesis.')
fix(286,42,44,39,43,r'''  كان $!C \ident \lfalse$، ومنها نحصل على~$\pi$ بتطبيق~\RightR{\lif}
  (بعد تطبيق~\RightR{\Weakening} في حالة~$!C \ident \lfalse$).''','Give the exact conditional weakening within the first implication-introduction case.')
fix(286,56,60,54,57,r'''  $\Gamma' \Sequent !C$، ومنها نحصل على~$\pi$ بتطبيق
  \LeftR{\Weakening} بالصيغة~$!B$، ثم~\RightR{\lif}.''','The absent-assumption branch gives just one antecedent weakening before implication introduction.')
fix(286,73,81,69,72,r'''  حيث~$\Gamma = \Gamma_1 \cup \Gamma_2$. يعطي فرض
  الاستقراء !!{proof}s: برهانًا~$\pi_1$ للمتتالية
  $\Gamma_1' \Sequent !B \lif !A$، وبرهانًا~$\pi_2$ للمتتالية
  $\Gamma_2' \Sequent !B$. ونحصل على~!!{proof}~$\pi$ بالصورة:''','Restore the union that describes the context and the unconditional two premises of implication elimination.')
fix(286,96,104,86,95,r'''  قد لا تساوي المجموعة المتعددة~$\Gamma_1' \cup \Gamma_2'$ المجموعة~$\Gamma' =
  (\Gamma_1 \cup \Gamma_2)'$. فمثلًا، إذا كان كل من~$\Gamma_1$ و$\Gamma_2$
  يحتوي~$x:!C$، احتوت~$\Gamma_1' \cup \Gamma_2'$ نسختين من
  $!C$، بينما لا تحتوي~$(\Gamma_1 \cup \Gamma_2)'$ إلا نسخة واحدة. نصحح ذلك
  بإضافة استدلالات مناسبة من~\LeftR{\Contraction}.

  وإذا كان~$!A \ident \lfalse$، فإن تطبيق فرض الاستقراء على~$\delta_2$
  يعطي~!!a{proof} للمتتالية~$\Gamma_2' \Sequent \ $، ومنها نحصل على
  !!{proof}~$\pi$ بإضافة استدلالات مناسبة من~\LeftR{\Weakening}
  وتطبيق~\RightR{\Weakening} بالصيغة~$!A$.''','Restore the order and multiplicities of the contraction explanation followed by the specific falsity exception and its two weakenings.')
pair(286,8,15,'The classical-falsity diagram retains the printed label in the premise.')
fix(286,128,139,118,122,r'''\end{enumerate}
لاحظ أن ترجمة~\FalseCl{} وحدها تنتج~!!a{proof}~$\pi$ فيه أكثر من~!!{formula}
واحدة في اليمين. أي إن ترجمة~!!{proof} في~\Log{N2i} هي~!!{proof} في~\Log{G2i}.''','Conclude directly after the tree. Remove the additional empty-succedent cases, the further item and the strengthened calculus claim.')
save('NAT')
