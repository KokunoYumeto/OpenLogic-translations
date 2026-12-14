# SPDX-License-Identifier: MIT
from st_repair import *
rp(24,(45,46),(47,48),r"""لاحظ أن $h(e,x)=0$ إذا كانت $\cfind{e}(x)\fundefined$، وكذلك
إذا لم يكن~$e$ فهرسًا لدالة عودية جزئية أصلًا.""",'Restore the alternative where the number need not index a partial recursive function.')
rp(24,(66,69),(69,71),r"""\item $d(y)\fdefined$ إذا وفقط إذا كانت $\cfind{y}(y)\fundefined$ أو لم يكن $y$
  فهرسًا لدالة عودية جزئية.
\item $d(y)\fundefined$ إذا وفقط إذا كانت $\cfind{y}(y)\fdefined$.""",'The first clause includes a nonindex, while the second specifies definedness directly.')
rp(24,(72,79),(74,89),r"""مبرهنة كليني للصورة السوية، يكون لها فهرس~$e_d$.
لننظر في قيمة $h(e_d, e_d)$. ثمة حالتان ممكنتان هما $0$
و~$1$.
\begin{enumerate}
\item إذا كان $h(e_d, e_d) = 1$ فإن $\cfind{e_d}(e_d) \fdefined$. لكن
  $\cfind{e_d} \simeq d$، و$d(e_d)$ معرّفة إذا وفقط إذا كان $h(e_d, e_d) = 0$.
  إذن $h(e_d, e_d) \neq 1$.
\item إذا كان $h(e_d, e_d) = 0$ فإما ألا يكون $e_d$ فهرسًا لدالة عودية
  جزئية، وإما أن يكون كذلك وتكون $\cfind{e_d}(e_d)
  \fundefined$. لكن، مرة أخرى، $\cfind{e_d} \simeq d$، و$d(e_d)$ غير معرّفة
  إذا وفقط إذا كانت $\cfind{e_d}(e_d) \fdefined$.
\end{enumerate}
والحاصل أن $e_d$ لا يمكنه، في نهاية الأمر، أن يكون فهرسًا لدالة عودية
جزئية. لكن لو كانت $h$ عودية جزئية لكانت $d$ كذلك أيضًا، ومن ثم لجاز
تعريفنا لـ$e_d$ بوصفه فهرسًا لها. وعلينا أن نستنتج أن $h$ لا يمكن أن
تكون عودية جزئية.""",'The diagonal shortcut replaced both numbered cases and the closing admissibility argument. Restore each case and the resulting contradiction.')
sub(363,95,92,r'\cup 0_\Real',r'\cup 0^\mathbb{R}','The zero cut following the union is marked with a superscript in the accepted display.')
cut(363,(101,106),(98,102),'The negative cut is followed immediately by the product sign cases. Subtraction and the zero-product convention are absent.')
cut(363,(116,137),(106,112),'The multiplication cases lead to the promised check of cuts. Remove extra reciprocal and division rules and the editorial correction notice.')
rp(7,(58,59),(62,63),'لكن لاحظ الآن أنه إذا كانت','The final dichotomy opens with the result at zero, without a third preliminary case for an undefined index function.')
sub(7,62,(64,65),r'$f(e)$ معرّفة، لكن ','','The second branch tests just the indexed program at zero.')
sub(7,63,(65,66),'وفي الحالتين الأخيرتين','وفي الحالتين','The conclusion applies to the two cases actually enumerated.')
frm(8,'The decision criterion uses the second index in the first test.','Its explanation repeats the second program.','The computability argument refers back to that same predicate.')
sub(8,45,(46,47),r'$\cfind{d}$ و$\cfind{e}$',r'$\cfind{e}$ و$\cfind{f}$','Restore the two indices as named in the informal search.')
sub(8,46,47,r'$\cfind{d}$',r'$\cfind{e}$','The informal search accepts when the first named program halts.')
frm(10,'The self-reference example prints ordinary equality for the resulting function.')
frm(11,'The accepted range-to-domain proof applies the program to the argument itself.')
frm(12,'The introductory diagonal index has no optional arity parameter.','The displayed defining identity repeats the unqualified program index.','The second row of the fixed-point calculation uses that same unqualified index.')
sub(13,(71,72),(74,75),'(إذ لا يمكن أن تكون~$g$ معرفة\nإلا إذا كان $h(e,e)=0$)','(إذ لا يمكن أن تأخذ~$h$ إلا القيمة~$0$\nإذا كانت معرفة)','The printed parenthesis names the halting function, and assigns it the sole value zero when defined.')
rp(14,(70,78),(76,79),r'$s(e,x,y)\in K_1$. ومن ثم تكون الدالة $g$ المعرفة بـ'+'\n'+el(14,(77,79)),'The reduction directly applies the parameter function to projections. No fallback index or extra test on pair codes occurs.')
rp(16,69,69,r'بين أنه إذا كانت $f\colon A \to B$ اختزالًا متعددًا إلى واحد، فإن','The accepted exercise specifies the domain and codomain of the reduction as part of its hypothesis.')
frm(17,'Inside the halting pair the element precedes the program index.')
sub(18,93,98,r'\cfind{e}[2]',r'\cfind{e}','Rice’s theorem uses an unqualified index when identifying the partial function.')
sub(18,95,100,r'(y)\simeq h_x(y)',r'(y) = h_x(y)','The parameter theorem gives ordinary equality in the following line.')
same(18,'The two already named indices are subsequently called both, and the projection is described as binary in Arabic. The four range, constancy, totality and order predicates have identical nested mathematics inside translated text.')
frm(19,None,'In the returned program the argument uses the different index appearing in the English example.','The next description of a machine repeats this changed letter before reverting to the original index.')
same(19,'The sum of arities is a single unambiguous expression with the Arabic noun for arguments outside it.')
sub(20,43,44,r'\simeq','=','The case-defined indexed function is introduced with ordinary equality.')
sub(21,45,48,r'\vec{x}',r'\vec{z}','The last case changes the vector letter before assigning the successor bound.')
sub(21,47,50,'$m_R$',r'$m_R(\vec x, 0)$','Primitive recursion is introduced by naming the zero input in the source sentence.')
same(21,'The display has sentence-final punctuation and the strict bound of the second case is expressed by أدنى من between the same two variables.')
frm(22,'The composition has the final input subscript determined by the displayed outer arity.','The projection family in the example uses the first arity in its introductory notation.')
same(22,'Unary, ternary and binary arities occur in the Arabic adjectives rather than as separate formula tokens. Both examples retain their explicit projections.')
frm(23,'The opening constant-function example names the general index before specializing it to two.')
same(23,'The brace over the power tower retains the same two numeral expressions. A space before the English text argument affects only the shared scanner.')
same(26,'The binary truth values in the source prose appear as inline numerals. A terminal full stop is placed outside the second display row.')
rp(27,16,18,r'تصدق، أي إذا كان باقي قسمة $x$ على $y$ هو $> 0$، كتبنا','The source parenthesis reverses the dividend and divisor of the preceding sentence.')
rp(27,(61,64),(64,65),ar(27,62).split(' إذا كان')[0]+' افترض أن '+ar(27,64).split('فافترض أن ')[1],'The Euclid argument begins with the largest bounded prime, without a preliminary pair of small cases.')
same(27,'Equality is named المساواة and the final lower and upper bounds use Arabic comparatives. The remainder in the parenthetical divisibility argument stays explicitly zero in meaning.')
rp(28,21,24,'النهاية الخطوة التي نعرّف فيها $h(x)$ من~$h(x+1)$، فتكون $h(x)$ معرفة','Restore the printed order of the recursive arguments and the function application in the conclusion.')
same(28,'The addition and multiplication examples identify binary and ternary functions with Arabic arity adjectives.')
rp(29,(139,140),149,r'الأولي لـ~$s$. وبعبارة أخرى، إذا عرّفنا','The sequence bound is not split into positive and empty lengths in the printed definition.')
rp(29,(155,159),(166,170),el(29,(166,168)),'Restore the nested bounded quantifiers of concatenation and remove the comment about the discarded separation.')
sub(30,37,42,'التي لا يزيد بعدها عن الجذر على $n$ عقد','التي تبعد عن الجذر $n$ عقد','The helper is described at exactly the indicated distance.')
rp(30,(40,48),(45,54),r"""  الجزئية في المستوى~$n+1$ للشجرة $t$، نصل الأشجار الجزئية في المستوى
  $n$ بمتتالية تتألف من جميع الأشجار الجزئية المباشرة لأشجار المستوى
  $n$. وللحصول على قائمة بها كلها، لاحظ أنه إذا كانت $f(x)$ دالة عودية
  بدائية تعيد رموز متتاليات، فإن الدالة $g_f(s, k) = f((s)_0) \concat
  \dots \concat f((s)_k)$ عودية بدائية أيضًا:
"""+el(30,(51,54)),'The level construction concatenates through the printed index, starts at the first entry and appends the successor entry.')
rp(38,(22,30),(22,24),ar(38,29),'The rule definition begins immediately after the axioms. The extended language and fresh stock are additions.')
for i,e,c in [(33,26,'universal'),(36,29,'existential')]:
 sub(38,i,e,r'في دعم ال!!{derivation} ولا في~$!B$ ولا في~$!A(x)$',r'في~$\Gamma$ ولا في~$!B$','The '+c+' rule excludes the constant in the context and consequent as named, with no additional freshness condition.')
rp(38,(41,86),(34,36),ar(38,41),'The completed rule definition is followed by the end of the file. Remove the added renaming lemma and proof.')

same(38,'A final comma in the second displayed implication links the closed-term qualification. The two rule conditions and their order match after the added material is removed.')
cut(40,(19,28),(18,23),'The proof starts with induction. There is no preliminary converse, choice of a finite support or renaming argument.')
rp(40,(59,80),(50,51),r"""نترك حالة تبرير $!B$ بالقاعدة \QR، حين تكون من الصورة
$\lexists[x][!D(x)] \lif !C$، تمرينًا.""",'The existential inference remains an exercise and is not proved here.')
rp(40,84,55,'  أكمل برهان','The task is to complete the preceding theorem, without restricting attention to the variable condition.')
rp(42,(49,54),(50,51),r"""تكون~$\Gamma \cup \{!A\} \Proves !B$ إذا وفقط
إذا كان~$\Gamma \Proves !A \lif !B$.""",'The theorem states an unconditional equivalence in both presentations.')
same(42,'The membership comparison and the formula naming its subject share one Arabic math span. The English splits it into two.')
sub(44,43,43,'لكل حدين مغلقين $t_1$ و$t_2$، ','','The identity proposition carries no closed-term qualifier.')
cut(45,(30,33),(28,30),'The definition ends with the conclusion of the derivation, without the additional finite-witness convention.')
rp(45,(77,101),(70,83),r"""  افترض أن $\{!A\} \cup \Delta \Proves !B$. إذن توجد
  !!a{derivation} $!B_1$، \dots، $!B_l = !B$ من~$\{!A\} \cup
  \Delta$. وتصح بعض خطوات هذا ال!!{derivation} لقاعدة تشير إلى
  سطر سابق~$!B_i = !A$. وبالفرض يوجد !!a{derivation} لـ~$!A$ من~$\Gamma$، أي
  !!a{derivation}~$!A_1$، \dots، $!A_k = !A$ حيث تكون كل $!A_i$
  بديهية، أو !!a{element} من~$\Gamma$، أو صحيحة بقاعدة استدلال.
  انظر الآن في المتتالية
  \[
  !A_1, \dots, !A_k = !A, !B_1, \dots, !B_l = !B.
  \]
  هذا !!{derivation} صحيح لـ~$!B$ من $\Gamma \cup \Delta$ إذ يبرر
  كلَّ ورود لـ$B_i = !A$ الآن ما يبرر~$!A_k = !A$.""",'The source combines two derivations in one proof. Restore the common proof, its final unmarked index and the explicit justifications in place of the freshening construction.')
rp(47,(28,45),(28,31),r"""بحسب مبرهنة الاستنباط، $\Gamma \Proves \ltrue \lif !A(c)$. ولأن
$c$ لا يرد في $\Gamma$ ولا في~$\top$، نحصل على $\Gamma \Proves
\ltrue \lif \lforall[x][!A(x)]$. وبمبرهنة الاستنباط مرة أخرى، $\Gamma \Proves
\lforall[x][!A(x)]$.""",'The proof uses deduction twice around the direct quantifier step. Remove the alternative renaming and tautology proof.')
cut(51,(16,18),(14,17),'No fresh constant is chosen between the example and its first axiom instance.')
rp(51,(32,33),29,r'    \intertext{قابلة للاشتقاق بحسب \olref[pro]{prop:chain}. وباستعمال الحالة المناسبة من \olref[prp]{ax:land3} وتطبيق~\MP{} مرتين، نرى أن}','The explanation cites one conjunction instance and two applications of modus ponens. The extra common-premise formulation and distribution reference are absent.')
cut(53,(37,42),(35,37),'The finite-support definition and its explanatory paragraph are additions before the description of inference rules.')
cut(53,(88,91),(84,87),'Derivability is stated directly. Remove the extra finite language and premises convention.')
same(53,'The two alternatives spell out the earlier formula once for a one-premise rule and again for a two-premise rule.')
rp(54,(53,54),56,r'إذا كان $\Gamma \Proves !A$، فإن $\Gamma \Entails !A$.','No sentence restriction occurs in this statement of soundness.')
rp(54,(58,66),60,'نستعمل الاستقراء في طول !!{derivation}','The printed proof inducts on derivation length and begins without closing all intermediate formulas by renaming.')
sub(54,68,62,'!!{sentence}s','!!{formula}s','The base case speaks of formulas and is not restricted to sentences.')
cut(54,(74,75),(66,68),'The modus ponens step follows immediately without an added last-line observation.')
for a,e in ((77,69),(79,71)):
 sub(54,a,e,'!!{sentence}s','!!{formula}s','The modus ponens argument refers to formulas in the '+('derivation.'if a==77 else 'induction hypothesis.'))
frm(55,'The higher-order argument uses the Greek type letter printed in the accepted sentence.')
rp(56,(62,64),72,r'لأن $3^{\log_3 x} = x$.','The example closes with the logarithm identity. The prime factorization argument is added material.')


rp(45,(63,67),(59,60),r"""كل !!{derivation} لــ$!A$ من $\Gamma$ هو أيضًا
!!a{derivation} لــ$!A$ من~$\Delta$.""",'Monotonicity follows from the same derivation. There is no separate quantifier-rule support argument.')
cut(47,(50,50),(35,36),'The two tagged quantifier claims are given without a closed-term preamble.')
frm(57,'In the abbreviation the dots remain inside the first variable argument.','The arithmetic example uses the successor function symbol on both sides.')
cut(58,(145,153),(141,143),'The truth lemma argument closes after the two substitutions of references. The identity quotient paragraph with three extra links is absent.')
rp(58,118,116,r'\ollabel{thm:compactness-direct}','The theorem itself imposes no separate preliminary restriction to a set of sentences.')
same(58,'The two alternatives for the witness of finite satisfiability occur in a single tagged inline expression. Both the structure and the valuation are present.')
rp(60,(92,109),(92,111),ar(60,(92,109)).replace(' مغلقة','').replace(' مغلق','').replace(r'\Trm[L]_0',r'\Trm[L]'),'The example refers to terms throughout and uses the plain term set. Restore that wording in the opening question, definition and finite-subset proof.')
rp(60,(116,119),(117,120),r"""$\Gamma \cup \Delta$ نفسها قابلة للإرضاء، فتوجد نماذج~$\Sat{M}{\Gamma \cup \Delta}$.
وكل بنية كهذه~$\Struct{M}$ نموذج لـ~$\Gamma$ غير مغطى، لأن
$\Value{c}{M} \neq \Value{t}{M}$ لكل حد~$t$ من~$\Lang{L}$.""",'The source states the satisfaction and value comparison for the model directly. The explanation by reduct is extra.')
rp(60,(184,185),(189,190),r"""مع $\Delta' \subseteq \Delta$ و $\Lambda' \subseteq \Lambda$. وليكن $n$ أكبر عدد بحيث""",'The largest number is chosen immediately. No empty-subset convention appears in this example.')
same(60,'The finite cardinality lower bound is expressed by لا يقل عن and the same integer.')
rp(61,(77,78),80,r'في \olref{defn:termmodel}؛ عندئذ $\Value{t}{M(\Gamma^*)} = t$.','The value lemma states the identity and leaves the closed-term scope to the proof.')
cut(61,(236,248),(236,239),'No biconditional case occurs between implication and the quantified cases. Remove the additional tagged proof and four references.')
rp(61,(254,266),(243,255),ar(61,(254,266)).replace(' مغلق','').replace('!B(x)] '+r'\in','!A(x)] '+r'\in'),'The universal case concludes with the outer formula letter. Both cases describe terms without a closure qualifier.')
rp(63,(26,30),(27,30),r"""إذا كانت $\Gamma$ متسقة، فإن لل!!{structure}~$\Struct M$ التي يعطيها
برهان مبرهنة الاكتمال مجالًا $\Domain{M}$ لا يزيد على مجموعة حدود
اللغة~$\Lang L$. ومن ثم تكون $\Struct M$ !!{denumerable} على الأكثر.""",'Restore the direct bound on the domain by the terms of the stated language. The Henkin extension and reduct are additions.')
rp(63,(42,45),(42,45),r"""فإن لل!!{structure}~$\Struct M$ التي يعطيها برهان مبرهنة
الاكتمال مجالًا~$\Domain{M}$ مطابقًا لمجموعة حدود اللغة~$\Lang L'$.
ومن ثم تكون $\Struct{M}$ !!{denumerable}، لأن $\Trm[L']$ !!{denumerable}.""",'The identity-free proof uses the terms in the primed language directly, with no reduct argument or zero subscript.')
frm(64,'The universally quantified negation prints the indexed formula without an argument.')
rp(65,(86,87),(88,89),r'$t$ حد مغلق، وأن $\approx$ كما في التعريف السابق. عندئذ:','The additional notation for closed terms precedes the actual definition in Arabic only.')
for l,e,c in [(89,91,'equivalence representative'),(91,93,'quotient set'),(100,102,'domain'),(114,116,'representative choice')]:
 rp(65,l,e,ar(65,l).replace(r'\Trm[L]_0',r'\Trm[L]'),'Restore the plain term set in the '+c+'.')
sub(65,136,138,r' لكل $i$ يحقق $1 \le i \le n$','','The proposition leaves the index range implicit.')
sub(65,162,165,' لكل حد مغلق~$t$','','The value lemma for the quotient ends with the equivalence class itself.')
rp(66,(73,74),(77,78),r"""$\Gamma' \subseteq \Gamma^*$ منتهية. فإن كل $!B \in \Gamma'$ تنتمي أيضًا""",'Lindenbaum’s proof immediately selects indices with no separate empty-subset discussion.')
same(66,'An explicitly repeated subject for membership in the final finite stage is the same formula as in the preceding clause.')
same(67,'The suffix in اتساقها refers unambiguously to the set just declared inconsistent. The separate closing disjunction paragraph is handled by the synchronization repair.')
rp(70,60,63,ar(70,60).replace('$0$ أو $1$ أو~$2$','$1$ أو $2$ أو~$3$'),'The example lists one, two and three as possible values of an assignment.')
rp(71,91,95,r'\item المعكوس $R^{-1}$ للعلاقة $R$؛','The problem names both the inverse and the original relation explicitly.')
same(72,'The dual pronoun in تكونا names both previously identified sets. The feminine verb أرسلت refers to the function given directly before the injectivity test.')
sub(73,72,75,r'\lforall[z][(z \in x \liff z \in y)]',r'\lforall[z](z \in x \liff z \in y)','Preserve the printed argument grouping after the extensionality quantifier, including the bare parentheses.')
frm(76,'The excluded occurrence in the eigenvariable condition is the unnegated existential in the source.')


cut(78,(47,47),(44,45),'The identity proof ends with satisfaction of the substituted formula. A separate rule with the term roles reversed is not discussed.')
rp(79,(205,209),(212,213),ar(79,(205,206)).replace(r'\Elim{\lnot} و',''),'Preserve the introductory multi-premise rule list and remove its correction note, leaving the later cases intact.')
frm(81,'The displayed specimen sequent uses the same last index on both sides.')
cut(81,(22,24),(22,23),'The sentence on either sequence being empty leads straight to the tree definition. Remove the index correction notice.')
frm(82,'The rule name includes its two conjuncts in the quoted tableau example.')
rp(84,(53,82),(51,68),r"""افترض أولًا أن~$\Gamma \Proves !A$، أي إن هناك
!!a{derivation}~$\pi_0$ للتتابعية $\Gamma \Sequent !A$. وبإضافة قاعدة~$\LeftR{\lnot}$ نحصل على
!!a{derivation} للتتابعية~$\lnot !A, \Gamma \Sequent \quad$،
أي إن~$\Gamma \cup \{\lnot !A\}$ غير متسقة.

إذا كانت~$\Gamma \cup \{\lnot !A\}$ غير متسقة، فهناك
!!a{derivation}~$\pi_1$ للتتابعية
$\lnot !A, \Gamma \Sequent \quad$. وفيما يأتي !!a{derivation}
للتتابعية~$\Gamma \Sequent !A$:
"""+el(84,(59,68)),'The proof uses the same context throughout both directions and the cut tree. The two finite subsets, final monotonicity step and note are absent.')
rp(85,(48,62),(49,54),el(85,(49,54)),'The final conjunction tree has two axioms and one binary inference. Remove the added structural inferences and note.')
rp(87,(170,174),(177,179),ar(87,(170,171)).replace(r'\lor \lnot !B',r'\lor !B'),'Both prose options print an unnegated second disjunct while the subsequent tree retains its negation. Remove the correction notice.')
cut(88,(15,18),(13,16),'The sequent definition follows the sequence notation. No prefatory biconditional expansion is given.')
cut(89,(44,44),(41,42),'The second identity rule and reversed terms are not an additional conclusion in the source.')
rp(90,(96,97),98,r'  $\Theta = !A, \Gamma$، ومن ثم يكون','The proof uses only this one equality for the antecedent of the weakened sequent.')
rp(90,(100,101),(100,101),r'  $!C \in \Delta$، فإن~$!C \in \Xi$ أيضًا، ومن ثم يكون','The consequent argument states membership without distinguishing the two weakening rules explicitly.')
cut(90,(104,106),(102,103),'The source proceeds directly from validity to negation left without a weakening correction notice.')
frm(91,'The second assignment tuple starts with an indexed term rather than a literal first subscript.','The first modified assignment uses the unsubscripted assignment of the source.','The second modified assignment also starts from that unsubscripted assignment.')
sub(92,58,56,r'& \Assign',r'& =\Assign','The first aligned continuation repeats the equals sign after the preceding line ends with it.')
same(92,'The value of addition at two and three and the resulting five are joined into a single equality in the Arabic sentence.')
sub(93,90,90,r'& \Value',r'& = \Value','The source starts the aligned calculation with another equality sign.')


rp(93,(39,40),40,r'  أثبت أولًا، بالاستقراء على~$t$، أنه لكل حد','The proof asks first for all terms, without a restriction to symbols occurring in the formula.')
frm(94,'The term sequence indices begin with zero in the source.','The first argument of the function repeats that zero start.')
rp(94,(181,183),(185,188),r"""تكوين طولها $m < n$ تنتمي إلى~$\Frm[L]$. وبحسب تعريف
متوالية التكوين، إما أن تكون $!A \ident !A_n$ ذرية، وإما أن يوجد $j,k < n$
بحيث تصدق إحدى الحالات الآتية:""",'The hypothesis uses length, the atomic alternative names both formulas and only two lower indices are quantified.')
sub(94,194,199,r'\Frm[L]',r'\Frm[L_0]','The atomic conclusion uses the zero-subscript language.')
sub(94,195,200,r'\ident',r'\equiv','The conjunction case uses equivalence as printed.')
rp(94,(199,201),(204,206),ar(94,(199,201)).replace('كان الفهرس\nالأخير لكل منهما','كان طول\nكل منهما').replace(r'\Frm[L]',r'\Frm[L_0]'),'Proper initial sequences are shorter in length, with members assigned to the zero-subscript language.')
rp(95,(34,35),(38,40),r"""المجال، وتُسند إلى~!!{function}s دوال من~!!{domain} إلى نفسه،
وتُسند إلى~!!{predicate}s علاقات""",'The introduction describes functions on the domain without the additional power of the domain and arity variable.')
same(96,'The three closing parentheses printed immediately after English math spans remain inside the corresponding Arabic spans to preserve their direction. The expressions are identical.')
frm(97,'The first entailment uses the literal bottom sign.','The inconsistent extension is expressed with that same bottom sign.')
frm(98,'The indicated term uses a plain function letter, without the object-language prefix.')
sub(99,52,51,r'$\sFmla{S}{!A}$',r'$!A$','The rule is applied to an occurrence of the underlying formula, with no sign in this sentence.')
frm(100,'The cited signed formula in this identity step takes the second substitution term.','The later equality refers to the pair named with the other term letter.')
cut(101,(15,18),(13,15),'The chapter opens with negation rules, with no introductory instruction on recursively expanding biconditionals.')
frm(102,'The finite subset ends at the index printed in the source.','The new line of justification is one beyond the premise count as printed.')
sub(102,94,92,r'\sFmla{\True}{\lnot !A}',r'\sFmla{\False}{!A}','The source describes applying the rule to the original false formula, even though the preceding line replaces it.')
frm(103,'The branch-closing instructions cite the third line in addition to the first.')
frm(105,'The cited result of the substitution rule uses a general sign in the soundness proof.')
frm(106,'The true universal premise names the source matrix letter.','The false universal premise also uses the changed matrix letter.','This failed satisfaction claim repeats the quantified matrix as printed.','The later universal satisfaction failure again prints the different matrix.','The final failed satisfaction claim uses the same letter with its free variable.')


sub(320,124,129,'رقم حدّها الأخير','طولها','The induction hypothesis is expressed in terms of length.')
sub(320,140,146,'فرقم الحد الأخير في كل منهما','فطول كل منهما','The conclusion compares the lengths of the two proper initial sequences.')
frm(320,'The propositional conjunction case prints equivalence as its comparison.')
sub(321,20,20,'اشتقاق $!A$','المبرهنات','The introductory sentence describes induction on theorems.')
rp(321,(23,24),(23,24),r"""\emph{الفصل} من $!C$ و$!C\lif!A$؛ وافترض أيضًا، بموجب فرض الاستقراء، أن
المبرهنة تصح لـ$!C\lif !A$ و$!C$. ويعطي البند الثالث""",'The induction hypothesis is that the theorem holds for both source formulas in the stated order.')
same(321,'The pronoun فهي in the corollary refers to the immediately preceding satisfiable set.')
cut(361,(146,148),(153,155),'The source already compares the class to real zero. The separate historical note is out of place.')
sub(361,176,182,'، مع فهم المتتاليات من جهة فئات تكافئها','','The least-upper-bound argument names sequences without this additional reading instruction.')
sub(361,178,184,r'\equivrep{r}{}','r','The rational lower bound is compared directly with the named sequence.')
cut(361,(181,184),(185,187),'Remove the class-notation correction notice between the bounds and the continuation of the proof.')
rp(362,(131,132),132,r'\emph{الحقل المرتب} هو حلقة مرتبة تحقق أيضًا:','The definition proceeds from an ordered ring directly to multiplicative inverses.')
cut(362,(138,141),(136,138),'The caution about the trivial ring has no counterpart after the source definition.')
rp(362,(162,167),(159,160),ar(362,163)+'\n'+ar(362,164).split(' غير خالية')[0]+' مجموعة جزئية حقيقية غير خالية من','No separate upper-bound witnesses are introduced when asserting that sums form a nonempty proper subset.')
rp(362,(192,196),(185,187),ar(362,193)+'\n'+ar(362,194).split(' فإذا كان')[0]+' وبوجه خاص، يكفي أن نفرض أن\n'+r'$p$ عدد نسبي موجب يحقق $p^2 < 2$. ضع','The proof moves from absence of a maximum directly to positive rationals, without treating nonpositive elements separately.')
same(362,'The two displayed lists differ only in their Arabic captions for the ring axioms and multiplicative inverse. Compared the quantifiers and every aligned equation.')
rp(364,(28,31),(30,33),ar(364,29)+'\n'+r"""\nicefrac{m}{n}$ لعددين طبيعيين $m$ و$n$. بل يمكننا اختيار
$m$ و$n$ بحيث لا يمكن اختزال الكسر أكثر. وبإعادة الترتيب، نحصل على""",'The contradiction assumes an irreducible fraction and does not minimize a sum of positive numbers.')
rp(364,(64,65),(67,69),r"""ومن ثم يكون $n$ زوجيًا أيضًا. إذن كل من $m$ و$n$ زوجي، ومن ثم
\emph{يمكن} اختزال الكسر $\nicefrac{m}{n}$ أكثر. وهذا تناقض!""",'The formal conclusion invokes evenness and reducibility, without introducing a smaller fraction and its sum.')
frm(365,'The natural number introduced as input has a different letter from the following expression in the source example.')
rp(366,(61,62),(61,62),ar(366,61).split(' بين ')[0]+' على\n'+ar(366,62).split('في~')[1],'The graph is called a relation on the product directly.')
rp(366,(96,97),(97,98),'الدوال بالعلاقات. لكن عمليتين أخريين---هما المعكوسات والضروب','No extra codomain qualification is made between the identification and the two later operations.')
rp(368,(27,29),(28,29),r"""تكون المجموعة $S$ \emph{مغلقة} تحت دالة $f$
إذا وفقط إذا كان $f(x) \in S$ كلما كان $x \in S$.""",'Closure is defined for a unary function, with no extra definedness hypothesis.')
rp(368,(40,42),(41,43),r"""يقال إن الخاصية $P$ \emph{محفوظة تحت} دالة $f(x)$ إذا كان،
لكل شيء $a$ في مجال $f$، $P(a)$ يستلزم $P(f(a))$
(إذا كان $a$ يتصف بالخاصية $P$ فإن $f(a)$ يتصف بها أيضًا).""",'Preservation uses one argument with an explanatory parenthesis in the source.')
sub(368,60,63,'الأعداد الطبيعية من $0$ إلى $n$','أول $n$ عدد طبيعي','The example states a sum of the first natural numbers, without specifying a starting value.')
sub(368,62,65,'الأعداد الطبيعية من $0$ إلى $0$','أول $0$ عدد طبيعي','The base case names the first zero natural numbers.')
rp(369,(25,31),(25,31),r"""\olref[sfr][infinite][dedekind]{Closure}، لتكن
\[
\Closureofunder{f}{B} = \bigcap \Setabs{X}{B \subseteq X
\text{ و$X$ منغلقة تحت $f$}}
\]
لكل مجموعة $B$ ودالة~$f$. وبحسب هذا التعريف، تكون""",'The intersection is introduced for a set and a function, with no ambient set or endofunction declaration.')
rp(369,36,36,r'    لكل دالة $f$، ولكل $B$:','The closure properties lemma quantifies the function and the set alone.')
cut(369,(45,48),(43,45),'The proof follows the closure lemma without an ambient set correction.')
sub(369,56,52,r'\cardeq{B}{C}',r'\cardeq{}{C}','The final equinumerosity comparison in the source has a blank first argument.')
rp(369,(60,61),56,r'إذا أعطيت !!a{bijection} $f \colon C \to A$، فلتكن $F =','The proof immediately defines the closure after naming the bijection.')
rp(370,(40,43),(42,44),r"""    لكل دالة $f$، تكون المجموعة $X$ \emph{منغلقة} تحت $f$
    {إذا وفقط إذا} كان $(\forall x \in X)f(x) \in X$. ولكل $o$ نعرّف:
    $$\closureofunder{f}{o} = \bigcap\Setabs{X}{o \in X\text{ و}X""",'The definition of closure uses the single element and all closed sets containing it, with no additional ambient set declaration.')
cut(370,(47,51),(46,48),'The correction notice about endofunctions is absent from the source explanation.')
rp(370,57,54,r'    لكل دالة $f$، ولكل $o \in A$:','The lemma preamble keeps the membership condition but drops the added type restriction on the function.')
sub(370,68,(64,65),'$A$ نفسها',r'$\ran{f}\cup\{o\}$','The range united with the singleton is the witness that a closed set exists.')
same(371,'The Arabic preposition في joins the integer and the positive-integer domain in separate math spans.')
frm(372,'The diagonal argument quantifies over the barred set at this point in the source.')
frm(373,'The source array ends the sample integer values at positive three, followed directly by dots.')
frm(374,'The first equality in the surjectivity argument uses the function letter printed there.','The repeated surjectivity statement uses the same letter.')


rp(368,(87,92),(92,98),ar(368,(87,92)).replace('بتطبيق الرابط على مدخلاتها','تضم هاتين الصيغتين بالرابط المعني').replace('!A','!!^a'),'Restore the two inputs and the exact first formula token throughout the constructor example and closure test.')
same(368,'The three zeros are mathematical numerals in Arabic and plain digits in English. The assumption caption in the summation is translated.')
sub(377,32,34,r'\leq k','< k','Restore the strict triangular number bound.')
cut(377,(37,38),(39,40),'Remove the commentary about the triangular sum immediately after the pairing formula.')
rp(377,(88,90),(92,94),r"""يقال إن مجموعة جزئية من $\Nat$ \emph{متممتها منتهية} إذا وفقط إذا
كانت متممة مجموعة منتهية $\Nat$، أي إن $A \subseteq \Nat$
متممتها منتهية إذا وفقط إذا كانت $\Nat\setminus A$ منتهية.""",'The cofinite definition names the natural numbers at this point and has no separately introduced finite witness.')
rp(377,(106,111),(107,108),r"""لتكن $f \colon A \times B \to \Nat$ دالة مزاوجة اعتباطية.
أثبت أن معكوس $f$ تعداد لـ$A \times B$.""",'Restore the problem about the inverse as an enumeration without extra sorting steps or edge cases.')
cut(377,(114,117),(109,111),'Remove the warning about reindexing the range before the encoding problem.')
same(377,'The triangular number ordinal is supplied by ذي الرتبة, leaving only its argument in math.')
rp(378,(36,37),38,ar(378,36).split('، بعد حذف')[0]+' تعدّد~$B$.','The alternate enumeration gives the image list directly, without deleting repetitions and reindexing.')
cut(378,(41,44),(40,42),'No correction notice intervenes between the surjection sought and the following problem.')
for i,typ in ((378,'natural-number'),(380,'positive-integer')):
 frm(i,'The '+typ+' sequence name carries a subscript.','The membership branch of the '+typ+' function retains the indexed letter.','The nonmembership branch of the '+typ+' function repeats the same index.')
same(379,'The alternate reduction uses its distinct red-alt namespace to avoid duplicate labels when both versions are included. The problem on functions of natural numbers is unchanged.')
rp(380,(92,94),(97,98),r"""h(n) = \underbrace{000\dots0}_{\text{$n$ أصفار}}
\]""",'The printed display stops at the underbraced zeros. There is no tail of ones or subsequent explanation.')
frm(381,'The first combination diagram prints the loop with destination B.','The second combination diagram retains that edge destination.','The final combined diagram uses B for the same edge.')
sub(382,49,54,r' \frown \TMblank','','The initial configuration has no explicit trailing blank after the input.')
sub(382,79,85,' منتهية أو غير منتهية','','The run definition states a sequence without distinguishing finite and infinite runs.')
rp(382,(81,83),87,ar(382,81).split(' متى')[0]+'.','The defining successor condition has no existence qualifier or extra terminal configuration clause.')
rp(382,(85,86),(89,90),ar(382,85).split(' التشغيل')[0]+' '+ar(382,86).split('عند ')[1],'The halting condition is expressed directly using the indexed configuration.')
same(382,'The strict inequality on the tape position uses أصغر من followed by the same length expression.')
frm(383,'The terminal transition is printed with the single direction letter.','The edge of the disciplined-machine loop has destination B in the original diagram.')
sub(384,80,88,'الحالة~$q_0$','الحالة الأولى','The introductory sentence below the configuration describes state one in words.')
same(384,'The expression العددان refers to the two symbol counts just stated. The ordering criterion still compares the same two letters.')
sub(385,25,26,r'، لكل $n_1,\dots,n_k\in\Nat$،','','The computation definition describes halting directly without a separate tuple quantifier.')
frm(385,None,'The unary addition diagram prints the loop ending at state B.')
sub(385,181,189,'المضاعفة الأصلية','المضاعفة','The problem refers simply to the doubler machine.')
cut(385,(186,186),(195,196),'Remove the superseded source correction comment from the exercise.')
same(385,'The repeated strokes in the addition input and the doubling result are identified by كتلتي الدخل and تلك العلامات, respectively.')
same(387,'The five components of a transition are explicitly called الخماسيات before the unchanged tuple.')
sub(389,134,145,"!A(x', y)","!A(x, y)",'The left movement conjunct uses the unchanged argument in the source.')
same(389,'The arity of the successor function is given by أحادية المحل.')
sub(390,35,37,'$k+1$','$k$','The model domain uses the larger of the step count and input length.')
sub(390,66,70,r'\tuple{q_0,',r'\tuple{q,','The example prints a target state without the initial state subscript.')
sub(390,68,72,"{M''}(1)","{M'}(1)",'The second successor value is assigned in the singly primed structure as printed.')
rp(390,112,118,el(390,118),'The left transition has a plain argument in its conjunction, with no extra bound conjunct.')
sub(390,175,182,'k+1','k','The least halting time is itself an argument of the maximum.')
rp(390,182,189,el(390,189),'The problem restates the model claim using the unprimed theory and unmarked second formula.')
sub(390,193,200,"!T'(M,w)","!T(M,w)",'The assumed model is introduced using the unprimed theory.')
rp(390,(196,202),(203,207),ar(390,(197,198))+'\n'+r"""  $!T'(M,w)\Entails !C(M,w,n)\land !B(\num{n})$. ولما كانت $M$ لا
  تتوقف حين تبدأ عند~$w$، كان
  $!T'(M,w)\Entails !C(M,w,n)\land !B(\num{n})$ لكل~$n\in\Nat$.""",'The configuration and bound conjuncts are asserted together for every natural number. Remove the restriction to positive numbers.')
sub(390,216,219,'$n>0$ خطوة','$n$ خطوات','The exercise likewise leaves the step count unrestricted.')
rp(390,(238,241),(240,241),r"""  لا يمكن وجود نظام !!{derivation} سليم وتام للصدق المنطقي
  \emph{المنتهي}، أي نظام !!{derivation} يحقق $\Proves !B$ إذا وفقط""",'The finite-validity corollary omits any explicit effectiveness or decidable proof checking requirement.')
rp(391,(108,123),(126,133),r"""  الحال تمحو $U$ الجزء الواقع إلى يسار «الشريط». وفي مقابل كل كتلة من
  ثلاث علامات~$\TMstroke$ (تمثل علامة~$\TMstroke$ على شريط~$M_e$)،
  تكتب علامة~$\TMstroke$ عند الطرف الأيسر من شريطها، وتمحو «الشريط»
  تباعًا. وحين تنتهي يحتوي شريط~$U$ كتلة واحدة من علامات~$\TMstroke$
  طولها~$m$.

  أما إذا واجهت $U$ شيئًا غير كتلة من ثلاث علامات~$\TMstroke$ على «الشريط»، فإنها""",'The universal machine simply decodes triples and stops on another kind of block. There is no check for the end marker, remaining blank tape or noncanonical output.')
same(391,'The initial code assignments one and two are spelled out in Arabic.')
rp(392,(24,25),(25,26),r"""  المقابلة $!T(M_e,w)\lif !E(M_e,w)$، ثم تتوقف وهي تمسح الخانة
  الواقعة في أقصى يسار الشريط. وعندئذ تبدأ الآلة $E\concat D$، إذا أعطيت""",'The handoff scans the leftmost tape square without numbering it after the end marker.')
cut(392,(36,36),(36,37),'Remove the source correction comment on the initial head position.')
sub(394,56,58,'النتائج','المقدمات','The general eigenvariable condition refers to premises.')
rp(394,58,(60,61),r'أو~\Elim{\lexists} \emph{شرط المتغير المميَّز}.','The final summary gives the general condition without repeating the exception for temporary assumptions or an editorial footnote.')


sub(381,35,39,r' وكانت $\delta(q,\sigma)$ معرّفة','','The top case tests state membership alone, leaving the undefined-transition test to the third line.')
interpret[file(380),'nested']='The plural أصفار denotes the zeros counted under the brace, with the count explicitly in math.'
sub(393,48,52,'كانت $M$','كانت $T$','The informal interpretation of the state predicate uses the alternative machine letter in the source.')
rp(393,(91,95),(95,98),'لأن '+Y[393]['en'][4][2]+'، إذ\n'+Y[393]['en'][5][2]+'.','The final entailment and its membership reason use primed state and symbol indices in the source.')
sub(393,119,122,'افترض أن $M$','افترض أن $n>0$ وأن $M$','The source inductive step assumes a positive step count.')
rp(393,(154,162),(161,168),el(393,161)+'\n'+ar(393,155)+'\n'+el(393,(163,168)),'The right move displays all retained symbols by their endpoints with intervening dots. Its explanatory exception remains in the subsequent prose.')
rp(393,(201,205),(207,211),el(393,(207,211)),'In the left transition use the original first argument and indexed states in the boundary case.')
rp(393,211,218,el(393,218),'The instantiated left move prints the predecessor in the preservation formula.')
rp(393,(214,216),(221,223),el(393,(221,223)),'The left boundary instance again uses the indexed states.')
rp(393,(220,225),(227,231),el(393,(227,231)),'The result of either left case prints the symbols with endpoints and dots and has no editorial correction.')
sub(393,232,238,' لا يجاوز تهيئة التوقف الأولى','','The conclusion says any step number, with no added stopping-time qualification.')
same(393,'The opening بعده refers back to the stated number of steps. Single-token subscripts are optionally braced. Both final natural-number variables share one math span.')

interpret[file(393),'nested']='The tape predicate repeats its machine name once in the clause identifying the run and once in the clause identifying its tape. Both occurrences denote the same machine.'
