# SPDX-License-Identifier: MIT
from pt_core import *
sub(287,15,15,15,17,' الذي لديك',r'~$\delta_1$ الذي لديك','The conditional proof is given the same subscript as the antecedent in the introductory paragraph.')
pair(287,1,0,'The displayed branch retains the numeral printed in the second proof label.')
pair(289,1,1,'The opening example identifies the cut formula with the disjunction even though the next tree shows conjunction.')
fix(289,239,239,246,279,en(289,247,278),'Replace the single row break by both missing conversion diagrams for implication elimination, including their arrow and discharge labels.')
fix(289,303,305,343,346,'إذا استبدلنا بهذا ما يأتي،','The replacement is presented directly. There is no preceding two-copy freshness instruction.')
pair(289,3,6,'Restore the same fifth proof and the same discharge names in the two branches, without a distinct fresh pair in each.')
fix(289,337,338,378,383,ar(289,337).split('؛')[0]+'.','The regularity argument ends at the two subproofs. Remove the appeal to the added renaming.')
fix(289,341,342,383,387,r'''ولهذا، إذا احتوى~$\delta_5$ على قطع أقصى، فإننا \emph{لم} ننقص طول القطع!
فعلينا أن نطبّق تحويل التبديل فقط حين نعلم أنه لا يوجد''','The example asserts failure to reduce cut length, without an additional statement that the length might grow.')
fix(290,59,59,59,63,r'قد تظهر منه نسخ متعددة تفرّغ الوقائع المقابلة في~$\Subst{\delta_2}{\delta_3}{!B^x}$.','Restore the formula that identifies the location of the matching discharges.')
fix(290,61,66,65,72,r'''كل قطع يقع كله داخل~$\delta_2$ أو~$\delta_3$ أو~$\delta_4$، أو كله
خارج~$\delta_1$ في~$\delta$ لا يتغير: فهو يشتمل على~!!{formula}s نفسها
ويمر بالاستدلالات نفسها، فتظل رتبته وطوله، على وجه الخصوص، كما هما
للقطع المقابل في~$\delta$. وقد حذفنا قطعًا أقصى طوله~$1$، فإما أننا قللنا طول
القطع، وإما أننا قللنا رتبة القطع (إذا كان طول القطع في~$\delta$ يساوي~$1$
وكان هذا هو القطع الأقصى الوحيد).''','Restore the initial assertion about all three subproofs, the two alternatives and the parenthetical uniqueness condition before the qualifications.')
fix(290,73,77,80,87,r'''  على قطوع قصوى \emph{في أقصى اليمين}؛ أي لا يوجد قطع أقصى على فرع
  في~$\delta$ إلى يمين القطع المختزل. فلو وُجد قطع في~$\delta_3$ لكان
  إلى يمين القطع المختزل هنا، ولما كنا نعمل على قطع في أقصى اليمين.
  ويضمن اختيار القطوع الواقعة في أقصى اليمين دائمًا أننا إما نقلل طول
  القطع في~!!{proof} أو نقلل رتبته.''','The first qualification requires the rightmost choice here. The additional uppermost criterion comes from a proposed revision.')
fix(290,80,83,88,95,ar(290,80,83).replace(r' أو~\FalseInt','').replace(r' أو'+'\n'+r'  \FalseInt{}',''),'Restore the three alternatives for the last inference in the second qualification, without two added falsity cases.')
pair(290,4,1,'Remove the two inserted intuitionistic falsity captions from the reduction pattern.')
pair(290,5,2,'Restore the assumption marker and rule label in the final disjunction reduction without the proposed joint discharge.')
fix(291,95,96,100,103,ar(291,95).rstrip('،')+'. ويكون القطع'+ar(291,96).split('ويكون القطع')[1],'The rank definition passes directly from the maximum to maximality, without specifying the empty maximum.')
fix(291,98,99,103,105,ar(291,98).split('،')[0]+'.','The definition of cut length stops at the sum without a separate zero convention.')
sub(292,14,14,13,15,r'\Log{G2i}',r'\Log{2i}','The first cut-free calculus name omits the initial letter in the accepted source.')
fix(292,25,27,26,29,ar(292,25).replace(r'\Log{N2i}',r'\Log{N2c}')+' تقابل مجموعة'+ar(292,27).split('تقابل مجموعة')[1],'The corollary names the classical target. Its correspondence condition begins immediately, with no added definition of the conclusion.')
fix(292,35,39,36,40,r'''!!{introduction} إلى نهايات البراهين، وقواعد~!!{elimination} في أعلاها فقط،
فلا ندخل أبدًا قاعدة~!!a{introduction} فوق قاعدة~!!a{elimination}.''','The short proof contrasts the tops and ends of proofs without the extended analysis of minor premises.')
sub(292,44,44,42,46,r'$\Log{G2i}+\Cut$',r'\Log{G2i}','Retain the calculus as named in the example of a proof ending in cut.')
fix(292,55,56,54,59,r'''!!{proof}~\Log{G2i} الناتج. ولكن إذا كان~!!{proof}
\Log{N2i} الذي نبدأ منه، أمكن اجتناب ذلك.''','The accepted conditional lacks its predicate. Remove the proposed normality hypothesis and show the break in the sentence.')
fix(292,58,61,61,66,r'''نسمي قائمة~$S_1$، \dots، $S_n$ من وقائع المتتاليات في
!!{proof} $\delta$ من~\Log{N2i} \emph{فرعًا} إذا كانت~$S_1$ مسلّمة،
وكلما كانت~$S_i$ مقدمة كبرى لاستدلال كانت~$S_{i+1}$ نتيجته.
أي إن الفرع يتتبع المتتاليات نزولًا في''','The definition uses a conditional step from a major premise. Remove the strengthening to a maximal list and the extra terminal condition.')
fix(292,69,71,72,76,r'''إذا كان~$\delta$ !!{proof} سويًا في~$\Log{N2c}$ أو~$\Log{N2i}$ للمتتالية
$\Gamma \Sequent !A$، فثمة~!!{proof}~$\pi$ خالٍ من القطع، وهو
!!{proof} في~$\Log{G2c}$ (أو~$\Log{G2i}$)''','Recover both classical systems as well as their intuitionistic counterparts in the proposition.')
sub(292,110,110,115,117,r'سياق حديث~$\Gamma_2 \supseteq \Gamma_1$',r'$\Gamma_1^\prime \supseteq \Gamma_1$'.replace(r'^\prime',"'"),'Restore the primed context name in the main branch inclusion.')
fix(292,114,116,121,123,r'''  والآن نميّز الحالات بحسب صورة~$!C$. وبما أن كل~$S_i$ في الفرع الرئيس
  مقدمة كبرى لقاعدة~!!a{elimination}، ينطبق ذلك أيضًا
  على~$x:!C \Sequent !C$.''','EN-007. Remove the exception excluding the last sequent from the quantified assertion.')
fix(292,126,127,133,136,r'''  يشتمل الفرع الرئيس على~$x:!D \land !E \Sequent !D$. ولا يحتوي مقدمة
  كبرى لـ~\Intro{\lif} أو~\Intro{\lnot}، ولا مقدمة صغرى لـ~\Elim{\lor} أو''','EN-008. Retain both clauses of the run-on English. It identifies a major premise here, rather than a rule conclusion.')
sub(292,148,148,156,158,r'$\delta_1$',r"$\delta'$",'The numerical comparison on the second line uses the prime.')
fix(292,151,161,160,182,r'''  $x:!D, \Gamma_1 \Sequent !A$. ونحصل على~!!{proof}~$\pi$ بتطبيق
  \LeftR{\land}:
'''+en(292,163,170)+r'''
  وإذا كان~$!A \ident \lfalse$ نُدرج تطبيقًا لـ~\RightR{\Weakening}، مثلًا:
'''+en(292,173,182),'The conjunction argument includes a labelled premise, a full succedent and a second diagram that inserts right weakening.')
fix(292,180,192,200,212,ar(292,180,181).replace(r'\Delta','!A')+'\n'+en(292,202,212),'Use the printed common conclusion in both sequents and each branch of the disjunction inference.')
fix(292,194,222,213,235,r'''  موجودًا في سياق المقدمة الصغرى)، أو اتفق أن كان~$!A$ هو~$\lfalse$،
  وجب أن نضيف بعض تطبيقات~\LeftR{\Weakening} و\RightR{\Weakening}. مثلًا:
'''+en(292,217,233),'Restore the falsity alternative and the final right weakening. Omit the additional multiset-contraction explanation before the implication case.')
fix(292,262,262,274,276,r'  آخر استدلال~$R$ في~$\delta$، احتوى~$\delta_1$ على~$0$ من الاستدلالات.','The zero-inference observation is made about the first derivation.')
fix(292,265,304,278,310,r'''  للمتتالية~$\Gamma_1 \Sequent !D$، والثانية للمتتالية
  $!E,\Gamma_1' \Sequent !A$. ونحصل على~!!{proof}~$\pi$ بتطبيق
  \LeftR{\lif}:
'''+en(292,281,291)+r'''
  وإذا كان~$!D$ أو~$!A \ident \lfalse$ أو كلاهما كذلك، أدرجنا تطبيقًا أو
  تطبيقين لـ~\RightR{\Weakening}، مثلًا:
'''+en(292,294,308),'The implication case uses its printed contexts before the two trees. Restore both right weakenings and stop at the second tree.')
fix(292,307,309,310,312,ar(292,307),'The close leaves the remaining cases as exercises without excluding the classical case.')
fix(292,313,315,314,318,r'''كل~!!{formula} يقع في~!!{proof} سوي من~\Log{N1i} أو~\Log{N2i}
هو~!!{formula} فرعية للـ!!{formula} النهائية أو للمتتالية النهائية.''','Give the single subformula claim about both calculi with its original alternatives.')
fix(292,323,325,324,326,'  !!{formula} الفرعية.','The proof ends at the subformula property. Omit the additional transfer through the labelled calculus.')
save('NORM')
