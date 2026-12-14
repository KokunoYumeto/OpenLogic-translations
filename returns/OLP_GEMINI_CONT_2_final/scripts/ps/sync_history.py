# SPDX-License-Identifier: MIT
"""Restore history passages and two carried errata against the accepted tree."""
from sync_extra import *
def batch_C():
 f=loc(904)
 b=next(json.loads(v['after']) for v in read(OUT/'REPAIR_B.tsv') if v['hunk']=='PROPAGATION 904 475-26')
 a=b.replace('اړيکه~$P$','اړيکه~$P$ پوره کوي۔ که~$P$')
 S.append(change(f,13,local(f,13,16),b,a,'Separate the final syllable of the word for relation from the following conditional. This restores the predicate occurrence in the first sentence and the explicit if in the second.','PROPAGATION 904 / 475-26'))
 fix(1545,15,15,16,20,ps(350,15).replace(r'$|\beta|$',r'$\beta$').replace(r'$\frac{f(c+\beta)-f(c)}{\beta}$',"$f'(c)$").replace(r'$\beta \ne 0$ وي او',r'$\beta$'),'Both references name the derivative, and the approach to zero uses the increment itself.','470-08')
 fix(350,28,28,36,38,local(loc(350),37,37),'The displayed limit condition has no positive lower bound on distance.','470-09')
 fix(1547,45,45,56,59,ps(350,45).split('له~$c$')[0]+r'له~$\delta$ څخه زيات واټن له~$c$ سره ونۀ لري (يعنې $|x - c| < \delta$)۔','Preserve the difference between the informal upper bound and the strict inequality in the parenthesis.','470-11')
 fix(1538,11,11,16,18,ps(1539,11).split('کانتور ډېډېکنډ')[0]+'هغه ډېډېکنډ ته يوه ليکنه ولېږله چې په اصل کښې لاندې دليل پکښې و۔','The introductory note attributes the following argument directly to Cantor, without explaining conversion from decimal to binary.','470-01')
 fix(1539,18,18,25,27,ps(1539,18).split('ولرو۔')[0]+'ولرو، داسې چې:','The source proceeds from the infinite binary sequences to their display, without choosing canonical expansions.','470-02')
 fix(1539,25,25,34,36,'اوس $f$'+ps(1539,25).split('اوس $f$')[1],'The source goes directly from interleaving to the asserted injection, without a separate endpoint argument.','470-02')
 fix(1539,30,37,39,57,r"""له بده مرغه، لکه چې ډېډېکنډ کانتور ته څرګنده کړه، دا اصلي پوښتنه نۀ ځوابوي۔
$0.\dot{1}\dot{0} = 0.1010101010\ldots$ په پام کښې ونيسئ۔
پکار ده چې $f(a,b) = 0.\dot{1}\dot{0}$ وي، چېرته چې:
\begin{align*}
a&= 0.\dot{1}\dot{1} = 0.111111\ldots\\
b&= 0
\end{align*}
خو $a = 0.\dot{1}\dot{1} = 1$۔ نو چې وايو «$a$ او $b$ په دوه‌ييزه
نښه‌ليکنه وليکئ»، بايد وټاکو چې \emph{کومه} نښه‌ليکنه وکاروو؛ او ځکه چې
$f$ بايد يوه \emph{تابع} وي، له دواړو ممکنو نښه‌ليکنو څخه يوازې
\emph{يوه} کارولے شو۔ خو که، د بېلګې په توګه، ساده نښه‌ليکنه وکاروو او
$a$ د «$1.000\ldots$» په بڼه وليکو، نو داسې جوړه $\tuple{a, b}$ نۀ لرو
چې $f(a, b) = 0.\dot{1}\dot{0}$ وي۔

په لنډه توګه، ډېډېکنډ څرګنده کړه چې د ځينو تکرارېدونکو اعشاري
پراختياوو د امکان له امله، د کانتور تابع $f$ !!a{injection} دے، خو !!a{surjection} \emph{نۀ} دے۔ نو کانتور يوازې $\cardle{\unitsquare}{\unitline}$ ښودلې ده، \emph{نۀ} دا چې $\cardeq{\unitsquare}{\unitline}$۔""",
 'Restore the alternating expansion, the two representations of one and the original summary about recurring decimals. The replacement example instead considered one half.','470-02')
 fix(1542,11,11,20,20,ps(349,11).split('بيا به')[0]+'بيا به وښيو چې ځای ډکوي۔ بيا به وښيو چې منحني خط دے۔','The roadmap gives construction, space filling and the curve property in that order. It includes no separate existence claim.','470-05')
 fix(349,74,88,83,106,r"""اوس له $h_n$ څخه د $h_{n+1}$ د تعريف عمومي بڼه وينو۔
په پای کښې منحني خط $h$ \emph{پخپله} د دغو پرله‌پسې تابعو
\OLPLatinPhrase{$h_1$, $h_2$, \dots}\@ د ټکي په ټکي حد په پام کښې
نيولو سره تعريفوو۔ يعنې د هر $x \in \unitsquare$ لپاره:
\begin{align*}
 h(x) &= \lim_{n \rightarrow \infty} h_n(x)
\end{align*}
اوس ښيو چې دا منحني خط ځای ډکوي۔ کله چې منحني خط $h_n$ رسموو،
پر $\unitsquare$ باندې د $2^n \times 2^n$ خانه‌جال ږدو۔ د فيثاغورس
د قضيې له مخې د جال د هرې خانې د قطر اوږدوالے دا دے:
\[
\sqrt{\left(\nicefrac{1}{2^{n}}\right)^2+\left(\nicefrac{1}{2^{n}}\right)^2} = 2^{(\frac{1}{2}-n)}
\]
او ښکاره ده چې $h_n$ د جال له هرې خانې تېرېږي۔ نو په $\unitsquare$
کښې د هر ټکي واټن د $h_n$ پر مخ له کوم ټکي څخه \emph{تر ډېره}
$2^{(\frac{1}{2}-n)}$ دے۔ اوس $h$ د تابعو
\OLPLatinPhrase{$h_1$, $h_2$, $h_3$, \dots}\@ د حد په توګه تعريف شوے دے۔
نو له $h$ څخه د هر ټکي تر ټولو زيات واټن دا دے:
\[
\lim_{n \rightarrow \infty} 2^{(\frac{1}{2}-n)} = 0.
\]
يعنې په $\unitsquare$ کښې د هر ټکي واټن له~$h$ څخه $0$ دے۔ په نورو
ټکو، د $\unitsquare$ هر ټکے د منحني خط \emph{پر مخ} دے۔ نو $h$ ځای ډکوي!{}""",
 'Restore the pointwise limit over the printed domain and the diagonal estimate. The independent parameterization, uniform convergence and nested-interval proof replace the accepted argument.','470-05 / PROPAGATION 1542,1558')
 fix(1543,96,100,117,148,r"""دا خبره تر ډېره په بداهت پوهېدلے شو: په بديهي توګه منحني خط يو «هموار»
تصوير دے چې يو معياري خط د $\Real^2$ پر مستوي باندې وړي۔ زموږ تابع
$h$ په رښتيا له $\unitline$ څخه $\Real^2$ ته تصوير دے۔ نو يوازې دا
ښودل پکار دي چې $h$ پيوسته دے۔ په \olref[limits]{sec} کښې مو پيوستون
د \OLPLatinPhrase{$\epsilon$/$\delta$} په نښه‌ليکنه تعريف کړ۔ په عامه
ژبه غواړو دا ثابته کړو: \emph{که په $\unitsquare$ کښې يو ټکے $p$ د
دقت له هرې غوښتل شوې کچې $\epsilon$ سره وټاکئ، نو د $\unitline$ داسې
يوه پرانيستې برخه موندلے شو چې په هغې پرانيستې برخه کښې د هر $x$
لپاره د $h(x)$ واټن له $p$ څخه تر $\epsilon$ کم وي۔}

نو فرض کړئ چې $p$ او $\epsilon$ مو ټاکلي دي۔ دا په اصل کښې پر
$\unitsquare$ د داسې دايرې رسمول دي چې مرکز ئې $p$ او شعاع ئې
$\epsilon$ وي۔ (کېدے شي دايره د $\unitsquare$ له څنډې ووځي، خو دا
پروا نۀ لري۔) اوس په ياد کړئ چې د تابع $h_n$ د بيانولو پر وخت مو
پر $\unitsquare$ د $2^n \times 2^n$ خانه‌جال رسم کړ۔ څرګنده ده چې
$\epsilon$ هر څومره کوچنے وي، داسې يو $n$ شته چې پر $\unitsquare$
د $2^n \times 2^n$ خانه‌جال کومه يوه خانه ټوله په هغه دايره کښې وي
چې مرکز ئې $p$ او شعاع ئې $\epsilon$ وي۔

نو هماغه $n$ واخلئ، او $I$ دې د $\unitline$ تر ټولو لويه پرانيستې
برخه وي چې $h_n$ ئې ټوله د جال اړوندې خانې ته وړي۔ (ښکاره ده چې
$(a,b)$ شته، ځکه مخکې مو وليدل چې $h_n$ د $2^n\times 2^n$ خانه‌جال
له هرې خانې تېرېږي۔) اوس دومره ښودل بس دي چې هر کله $x \in I$ وي،
ټکے $h(x)$ د جال په هماغه خانه کښې وي۔ او د \emph{دې} لپاره دومره
ښودل بس دي چې د هر $m > n$ لپاره $h_m(x)$ د جال په هماغه خانه کښې
وي۔ خو دا خو ښکاره ده۔ که وګورو چې د $m > n$ لپاره له $h_m$ سره څه
کېږي، وينو چې د واحدې وقفې کټ مټ «هماغه برخه» د جال هماغې خانې ته
وړل کېږي؛ يوازې دومره ده چې هغې سيمې ته ئې په لا پسې غځېدلې، کږه
وږه بڼه وړو۔""",
 'The continuity discussion uses the circle, the largest open interval and persistence in a grid square. Remove the substituted uniform-limit proof.','470-06')
 swap(53,123,123,122,124,r'\liff',r'\lif','The converse starts with an implication even though its next formula contains a biconditional.','480-19 / EN-009')
 fix(1281,129,131,127,129,'      وي۔ نو نۀ','The accepted text states both exclusion claims immediately. It contains no extra derivation through disjunction.','480-19 / EN-009')
 swap(61,34,34,36,38,'په يوه ټاکلي متناهي لړ د مودالي !!{formula}s','په مودالي !!{formula}s','The frame condition does not specify a fixed finite list.','480-39')
 swap(1306,54,54,61,63,'که داسې محاسبه‌کېدونکے','که داسې','The claim asks for a maximum depending on the formula without separately requiring computability.','480-40')
 fix(1307,65,66,73,78,r"""هر ټولګے په خپله متناهي يا نامتناهي کېدے شي۔ په نورو ټکو، هڅه کولے شو
چې د نړۍو سټ په سمه توګه ووېشو، يعنې داسې چې په هره وېش‌برخه کښې
نامتناهي ډېرې نړۍ وي، خو وېش‌برخې يوازې متناهي ډېرې وي۔ بيا يو نوے مدل~$\mModel{M^*}$ تعريفوو چې نړۍې""",
 'Retain the accepted tentative construction. Its second formulation specifically says each part is infinite. The disjoint and exhaustive paraphrase omits that condition.','480-41 / PROPAGATION 61')
 fix(1308,74,80,87,93,r"""د دې د څرنګوالي د ليدو لپاره، لومړے فرض کړو چې د لاسرسي اړيکه نۀ لرو۔
$\mSat{M}{\Box !B}[w]$ هله او يوازې هله چې د کوم $v \in W$ لپاره
$\mSat{M}{\Box !B}[v]$ وي؛ په~$\mModel{M^*}$ کښې هم همداسې ده،
خو له $[w]$ او $[v]$ سره۔ د لومړي نظر په توګه، وايو چې دوه نړۍې
$u$ او $v$ هله همارزې دي (په يوه وېش‌برخه کښې دي) چې
په~$\mModel{M}$ کښې پر ټولو !!{propositional variable}s سره سلا وي، يعنې""",
 'Restore the absent accessibility relation, existential quantifier, second boxed formula and equivalence on all variables. The supplied correction changes the example.','480-41 / EN-010')
 swap(1308,85,85,96,98,r'V^*(p)',r'V^*','Only the first membership expression lacks a propositional-variable argument.','480-41 / EN-010')
 swap(1308,88,88,99,101,'اړوندو','ټولو','The quoted explanation also speaks of all variables.','480-41')
 fix(1308,97,100,105,110,ps(61,97).split(' په سرچپه')[0],'Remove the additional reverse argument about universal accessibility. The accepted inductive step ends with the forward inference.','480-41 / EN-010')
 swap(1309,109,109,118,121,'اړوندو','ټولو','The general case first names all variables before requiring agreement on subformulas.','480-42')
 write(OUT/'REPAIR_C.tsv',S)
 print(len(S))
if __name__=='__main__':batch_C()
