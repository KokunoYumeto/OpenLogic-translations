# SPDX-License-Identifier: MIT
"""Remaining readings in the accepted English that differ from inherited editorial corrections."""
from pr_legacy import *
p.AR=live
edits=[];data={}
def edit(k,old,new,reason,kind='missing or divergent passage',shift=0):
 f,a,b,i,j,typ=location(k)
 en='\n'.join(p.read(p.EN,f)[max(0,a-1-2):b+2]); text=data.setdefault(f,'\n'.join(p.read(live,f)))
 assert text.count(old)==1,(k,text.count(old),old)
 line=text[:text.index(old)].count('\n')+1
 data[f]=text.replace(old,new)
 edits.append(['ar',f,line+shift,*encode(en,old,new),kind,reason,k])
def line(k,n,old,new,reason):
 f=p.H[k]['path'];t=data.setdefault(f,'\n'.join(p.read(live,f)));ln=t.splitlines()
 assert old in ln[n-1],(k,n,ln[n-1])
 for j in range(1,30):
  before='\n'.join(ln[n-j:n])
  if t.count(before)==1:
   after='\n'.join(ln[n-j:n-1]+[ln[n-1].replace(old,new)])
   edit(k,before,after,reason,'formula differs',j-1)
   return
 raise ValueError(k)
def first():
 edit('472-02','لا يزيد في كل خطوة على نصف ما كان عليه','ينخفض إلى النصف في كل خطوة','The argument states exact halving of the difference at every step. The upper bound is the proposed qualification.')
 edit('472-10','نعيد الجذر التربيعي غير السالب، أي الجذر الرئيسي، وحده','نعيد الجذر التربيعي الموجب وحده','The text selects the positive root. Nonnegative and the added gloss about the principal root change that example.')
 edit('472-21','هي أصغر مجموعة تحتوي الصفر و','هي أصغر مجموعة','The third alternate clause describes the smallest successor-closed set. It omits the separate condition on zero.')
 edit('472-39','وكل~$0$\nإلى~$1$. وبصورة','وكل~$1$\nإلى~$0$. وبصورة','The description of the diagonal repeats the change from one to zero before the definition by cases.','formula differs')
 edit('473-09',r'''تصدق العبارتان الآتيتان لكل مجموعة من ال!!{sentence}s~$\Gamma$ ولكل
!!{sentence}~$!A$:''',r'''تصدق العبارتان الآتيتان لأي !!{sentence}s~$\Gamma$ و~$!A$:''','The compactness statement calls both arguments sentences. Restoring this wording preserves the source’s use of Gamma in the list.')
 edit('473-27','أنها تصدق في تلك البنى دون غيرها؟','أنها، وهي وحدها، تصدق في تلك البنى؟','Exclusivity in the printed question modifies the sentences that are true. The translated restriction had instead selected the structures.')
 edit('473-28','على مجموعة غير خالية~$A$ تكون انعكاسية ومتعدية معًا','على مجموعة ما~$A$ تكون انعكاسية ومتعدية معًا','The preorder example begins on an arbitrary set. Its stated hypotheses are reflexivity and transitivity.')
 edit('473-29','ال!!{predicate}s متعددة المحال','ال!!{constant}s متعددة المحال','The second mention in the source attributes several argument places to constants. Replacing that noun with predicates would import the pending change.')
 edit('473-45',r'$\Assign{+}{M}(2,3)=5$',r'$\Assign{+}{M}(2,3)$ يُرسَل إلى~$5$','The example uses the expression maps to, followed by the separate value five. The multiplication display still carries both equals signs.','formula differs')
 edit('473-52','دوال من القوى المنتهية\nالمناسبة لل!!{domain} إلى المجال','دوال من ال!!{domain} إلى نفسه','The introduction describes functions from the domain to itself. The reference to suitable powers was an added qualification.')
 edit('473-66','ومتى تحددت قيم الصدق لكل !!{propositional variable} وارد في\n!!a{formula}، تحددت أيضًا قيم الصدق في أيٍّ من','ومتى تحددت «قيمة الصدق» لل!!{propositional variable} الوارد في\n!!a{formula}، تحددت أيضًا قيمة الصدق لأيٍّ من','The source uses a singular truth value and variable before its reference to the formulas built from them.')
 edit('474-09','الآن ما يبرر~$!A_k = !A$','الآن نفسُ القاعدة التي تبرر~$!A_k = !A$','The justification names the same rule used at the end of the first derivation. The more general reference to a justification is the proposed reading.')
 edit('474-21','والقاعدة الوحيدة التي نحتاج إليها هنا\nهي إثبات المقدَّم','وقاعدتنا الوحيدة هي إثبات المقدَّم','The passage says modus ponens is the only rule. Restricting the claim to rules needed here would weaken the printed statement.')
 edit('474-33','لل!!{sentence} الواقعة في أسفل الاشتقاق','لل!!{sentence} الواقعة في التتابعية النهائية','The source explicitly places the sentence in the end-sequent, the term used in the adjacent sequent calculus chapter.')
 line('474-39',93,r'\iftag{FOL}{!!a{structure}~$\Struct{M}$}{!!a{valuation}~$\pAssign{v}$}',r'!!a{structure}~\iftag{FOL}{$\Struct{M}$}{$\pAssign{v}$}','The source uses one noun for both tag branches and varies only the symbol. The second branch had introduced a separate noun.')
 edit('474-43',r'''(وتكون كل ال!!{sentence}s التي
يسوغها البند~(2) أعلاه في ذلك ال!!{derivation} من~$\Gamma$).
\textbf{تنبيه تصحيحي على الأصل.} جُعلت جمل الفرض المستعملة في الاشتقاق
جزءًا من مجموعة المقدمات، لا مساوية لها؛ فقد تكون المجموعة أوسع منها أو غير
منتهية، ولا يستعمل الاشتقاق إلا عددًا منتهيًا من مقدماتها.''',r'''(وتُؤخذ~$\Gamma$ على أنها مجموعة ال!!{sentence}s التي
يسوغها البند~(2) أعلاه في ذلك ال!!{derivation}).''','The printed definition identifies Gamma with the premises used under clause two. The inclusion condition and corrective aside about larger sets are absent.')
 edit('474-47',r'''[\sFmla{\True}{\formula{A}}, just = {\TRule{\True}{\land}[2]}
          [\sFmla{\True}{\formula{B}}, just = {\TRule{\True}{\land}[2]}, close]''',r'''[\sFmla{\True}{\formula{A}}, just = {\TRule{\True}{\lif}[2]}
          [\sFmla{\True}{\formula{B}}, just = {\TRule{\True}{\lif}[2]}, close]''','Both tableau justifications in the example name the implication rule on line two. The conjunction labels are from the proposal.','formula differs')
 edit('474-50','والاتساق في حساب\n  التتابعيات.','والاتساق في\n  الاستنتاج الطبيعي.','The editorial description refers to natural deduction even in this sequent calculus section.')
 for n,at,why in [(55,80,'First diagram'),(56,98,'Second expansion'),(57,119,'Third expansion'),(58,141,'Final expansion')]:
  line('474-'+str(n),at,r'\RightLabel{\LeftR{\Exchange}}',r'\RightLabel{\RightR{\Exchange}}',why+' uses a right exchange label above the permutation, as in the source.')
 edit('474-89',r'''في \iftag{FOL}{بنية}{تقييم}، ثم نبين أنه إذا كان
!!{tableau} مغلقًا، فلا \iftag{FOL}{بنية}{تقييم} ترضي جميع افتراضاته.''',r'''في بنية، ثم نبين أنه إذا كان
!!{tableau} مغلقًا، فلا بنية ترضي جميع افتراضاته.''','Both explanations of satisfaction refer to structures unconditionally. A tag for a valuation would introduce the proposed alternative.')
 edit('474-94','المادة المتعلقة بالجداول الدلالية بوصفها نسقًا برهانيًا','المادة المتعلقة بالاستنتاج الطبيعي بوصفه نسقًا برهانيًا','The chapter description couples natural deduction with the tableau tag, despite the chapter topic.')
def finish(name):
 save('REPAIR_'+name+'.tsv','edition file line english before after case reason hunk',edits)
 print(name,len(edits),len(data))
if __name__=='__main__' and 'first' in sys.argv:first();finish('FIRST')
def middle():
 edit('475-06',r'''ويمكن اختزال $K_0$ إلى $K$ بطريقة شبيهة جدًا.
\end{proof}

\begin{prob}
أعط اختزالًا لـ$K_0$ إلى $K$.''',r'''ويمكن اختزال $K$ إلى $K_0$ بطريقة شبيهة جدًا.
\end{proof}

\begin{prob}
أعط اختزالًا لـ$K$ إلى $K_0$.''','The proof and exercise both specify K as the source of the reduction and K subscript zero as its target.','formula differs')
 edit('475-17','دالة جزئية قابلة للحساب شاملة للدوال الجزئية','دالة جزئية قابلة للحساب كلية للدوال الجزئية','The first clause uses total in the position where the proposal substitutes universal. The following negative claim still concerns universality.')
 edit('475-25','دالة عودية جزئية أحادية الحجة.','دالة عودية أحادية الحجة.','The last sentence describes the unary function as recursive without repeating the partiality adjective used for the three-place function.')
 edit('475-34','علاقة الأصغر من أو المساوي،','علاقة الأصغر من،','The item calls this the less-than relation, even though the following displayed inequality permits equality.')
 edit('475-57','بالمعنى الجديد أن تحاكي كل آلة تورنغ','بالمعنى الجديد أن تحسب كل آلة تورنغ','The exercise asks about computing every machine. Simulation is an unmerged terminological change.')
 edit('475-74','لكل $n$، إذا لم تكن $M$ قد توقفت قبل إتمام $n$ خطوة،','لكل $n$، إذا لم تكن $M$ قد توقفت بعد $n$ خطوة،','The lemma asks about the machine after n steps. The wording about the time before step n applies to the induction hypothesis only.')
 edit('476-20','أي نظرية حساب متسقة وقوية بما يكفي','أي نظرية حساب قوية بما يكفي','The rough statement of the second theorem gives only a strength requirement here. The consistency qualifier is confined to the earlier discussion of the first theorem.')
 edit('476-40','تكون الصيغة الممثلة الملائمة','تكون الدالة الممثلة الملائمة','The introductory statement calls the representing object a function, while the subsequent zero example does use the word formula.')
 edit('476-45','تكون الصيغة الممثلة المناسبة','تكون الدالة الممثلة المناسبة','The parallel account of representing zero, successor, and the remaining basic operations uses the noun function in its introductory claim.')
 edit('476-64','ولشبه تقرير ما','ولتقرير ما','The proof instructs the reader to determine membership by searching for a derivation. Describing the procedure as semidecision anticipates the proposal.')
 edit('476-67','لا يوجد امتداد متسق قابل للقرار لـ','لا يوجد امتداد قابل للقرار لـ','The stated corollary rules out a decidable extension without a separate condition of consistency.')
 edit('477-14',r'''مجموعة جزئية من
!!{domain}~$\Struct{M'}$ أخرى.''',r'''مجموعة جزئية من
بنية أخرى~$\Struct{M'}$.''','The introduction takes the first domain as a subset of another structure. An explicit second domain would supply the proposed clarification.')
 edit('477-15',r'''كل مجموعة جزئية غير
خالية $N \subseteq \Domain{M}$''',r'''كل مجموعة جزئية
$N \subseteq \Domain{M}$''','The induced structure remark covers every subset when the language lacks constants and function symbols. The restriction to nonempty subsets is added in the proposal.')
 line('477-16',62,r'تعرّف مجموعة~$\Sigma(P)$ من !!{sentence}s',r'تعرّف مجموعة~$\Sigma(P)$ من !!{formula}s','The equivalence speaks of a set of formulas in the expanded language. Requiring sentences is a stronger hypothesis.')
 edit('477-56','ليس في مدى~$s$','ليس في مجال~$s$','The last argument uses the term domain in describing the missing element, even though it is discussing surjectivity.')
if __name__=='__main__' and 'middle' in sys.argv:middle();finish('MIDDLE')
def final():
 edit('470-04',r'ذكرنا في~\olref[pathology]{sec}',r'ذكرنا في الفصل~\olref[pathology]{sec}','The opening calls the referenced location a chapter. The reference by itself omitted this detail.')
 edit('470-11',r'مسافة أقل من~$\delta$ (أي~$|x - c| < \delta$)',r'مسافة لا تزيد على~$\delta$ (أي~$|x - c| < \delta$)','The verbal condition says no more than delta, while the accompanying inequality is strict. The translation now preserves this distinction.')
 edit('470-13',r'\emph{تصويرًا متصلًا} على مستوى',r'\emph{تصويرًا أملس} على مستوى','The passage asks about mapping a line smoothly onto a plane. Substitution of continuity was proposed for this word.')
 edit('471-03',r'$\mathrm{a} \sqsubseteq \mathrm{b}$، أو',r'$\mathrm{a} \sqsubseteq b$، أو','The second alternative leaves the right letter in ordinary math italics, although both neighboring examples use roman letters.','formula differs')
 edit('482-60','هو اتحاد متعددتي\nالمجموعات','هو اتحاد المتتاليتين\nبوصفهما متعددتَي مجموعات','The original describes the multiset union of two sequences. The two operands are called sequences at this occurrence.')
 edit('482-83',r'المتغيرات المميَّزة لـ~$\pi$ و، لمّا كان من المفترض',r'المتغيرات المميَّزة لـ~$\pi$، لمّا كان من المفترض','Retain the interruption by the condition on the term and the conjunction before the second proof. A duplicated conjunction before the interruption was ungrammatical in Arabic.')
 edit('482-92','وهو أكبر عدد من خطوات الاستدلال، أو الحواف، في فرع من\nالمتتالية النهائية إلى متتالية ابتدائية','وهو أكبر عدد من المتتاليات بين\nالمتتالية النهائية ومتتالية ابتدائية','The printed height definition counts sequents between the two endpoints. The alternative measure in steps or edges changes that statement.')
 edit('483-24',r'''نحصل على~$\delta$ بإتباع
    $\delta_1$ بتطبيق~\Intro{\lif} (ويجوز أن يكون الفرض الموسوم غير
    مستعمل).''',r'''يمكننا أن نأخذ~$\delta_1$ لتكون~$\delta$
    متبوعة بتطبيق~\Intro{\lif}.''','The source takes the indexed derivation to be the unindexed one followed by implication introduction. The opposite order and comment on unused assumptions are absent.')
 edit('483-68','قاعدة التنميط لحدود التطبيق، أي','قاعدة التنميط لحدود التركيب، أي','The correspondence in the text names composition terms even though it displays the application rule below.')
if __name__=='__main__' and 'final' in sys.argv:final();finish('FINAL')
