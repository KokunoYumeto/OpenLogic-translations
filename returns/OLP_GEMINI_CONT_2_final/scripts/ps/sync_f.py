# SPDX-License-Identifier: MIT
"""Pashto restorations for the modal proposal. Generated against the same inputs as batch E."""
from sync_e import *
def entries():
 edit('480-02',73,77,at('480-02',73,74).replace(' يوه متناهي ډله',''),'The definition ranges over subsets without an explicit restriction to finite groups or separate empty and infinite cases.')
 edit('480-03',70,74,'5 اکسيوم سيال دے۔ داسې ښکاري چې د دواړو دپاره نسبتاً عادي ضدبېلګې\nشته، چې پکښې زه ډاډه نۀ يم چې په هغه څه پوهېږم که نۀ چې په\nرښتيا پرې پوهېږم۔','The paragraph gives one shared example of uncertainty, without two separate challenges to introspection.')
 edit('480-05',120,125,r"""يو شان مدل دے۔ خو لکه چې مخکې مو يادونه کړې ده،
$\mSat{M \mid p}{\Knows_b""",'The example asserts that the two restricted models coincide. The analysis of their different worlds contradicts the supplied text.')
 edit('480-06',56,58,r'چې دا د $\Knows_a$ د اړيکې له مطلوب تفسير سره تړاو لري۔','The last sentence names a relation and ends there. The additional explanation of reflexivity is absent.')
 edit('480-07',47,52,r"""$t$ پکښې يو حالت وي۔ خو د !!{propositional variable}s يا د
رښتياوالي تابع نښلوونکو په معناپوهنه کښې بدلون ته اړتيا نۀ لرو۔
دا ټول کټ مټ لکه په \olref[sem]{defn:tmodels} کښې دي، ځکه له
دغو څخه هېڅ يوې ته د~$\sigma$ يادونه نۀ ده پکار۔
خو اوس د راتلونکي عامل~$\Ftemp$""",'The source says that neither variables nor truth-functional connectives refer to a history. The replacement describes evaluating operands under a history.')
 rep('480-08',73,73,'خو په بله ممکنه تاريخچه کښې ښايي واقع شي','خو کېدے شول چې واقع شوے وے','Retain the past modal wording of the quoted example before the subsequent explanation about alternative histories.')
 edit('480-09',15,20,r"""وي؛ او که داسې نۀ وي، سازګار وي۔ که يو سټ ناسازګار وي، نو
ټول !!{formula}s ئې د يوه مدل په يوه نړۍ کښې يوځاے رښتيا کېدے نۀ شي۔
د بشپړتيا د قضيې دپاره سرچپه لور ثابتوو: هر سازګار سټ د يوه مدل،
يعنې د «کانوني مدل»، په يوه نړۍ کښې رښتيا وي۔""",'The opening validity claims do not yet specify a system or impose truth of axiom instances at every world.')
 edit('480-11',90,91,at('480-11',90,91).replace('$!B$ د $!A$','$!A$ د $!B$'),'The two abbreviated rule descriptions name the arguments in the same order even though the example replaces the first by the second.')
 for k,j in [('480-12',39),('480-13',96)]:
  rep(k,j,j,'د هر بديهي اصل د ځايناستۍ هره بېلګه','ټول بديهي اصلونه','The '+('introductory guarantee' if j==39 else 'concluding characterization')+' refers to truth of the axioms without the added substitution-instance requirement.')
 rep('480-14',109,109,'عادي ','','The least-logic statement omits the normality qualifier used in its proof.')
 edit('480-14',117,123,r"""  تقاطع تشه نۀ ده، ځکه چې
  $\Frm[L]$، يعنې د ټولو !!{formula}s سټ، يو داسې
  مودالي منطق دے۔""",'The paragraph asserts nonemptiness of the intersection and stops after giving the set of all formulas. The extra closure argument is absent.')
 edit('480-15',18,18,'پکې رښتيا وي۔','The soundness introduction requires the listed formulas themselves to hold.')
 edit('480-16',47,48,r"""    \dots، $!A_n$ له ډلې د يوه بېلګه وي، د تېر ګام په شان
    استدلال کوو۔ که وروستۍ""",'The inductive case lists two alternatives without a separate modal-axiom alternative.')
 edit('480-18',21,23,r'  $\Sigma$ دې يو عادي مودالي منطق وي۔ د $\Sigma$ دپاره','The definition starts with normality alone. The added empty-set requirement and nonemptiness justification are absent.')
 edit('480-20',25,26,at('480-20',26),'The determination theorem goes straight to its biconditional without an assumption about consistency of the empty set.')
 for k,j in [('480-21',17),('480-22',131)]:
  rep(k,j,j,'سازګار عادي','عادي','Normality alone qualifies the logic in the '+('frame correspondence theorem.' if j==17 else 'following proposition about the fifth axiom.'))
 edit('480-23',54,60,r"""\emph{بشپړ} د~$\Sigma$ په نسبت سازګار سټونه دي۔ د~$!A$ د
رښتيا کولو دپاره يوازې د يوې نړۍ لرونکے مدل جوړول بس نۀ دي؛
هغه به څو نړۍ او د لاسرسي اړيکه ولري۔ هغه بشپړ د~$\Sigma$
په نسبت سازګار سټ چې~$!A$ پکې دے، د $\Box !B$ او~$\Diamond !C$
په بڼه نور !!{formula}s هم لري۔ په ټولو لاسرسي وړ نړۍو کښې
بايد $!B$ رښتيا وي؛ لږ تر لږه په يوه کښې بايد $!C$ رښتيا وي۔
د دې دپاره به""",'The passage categorically requires several worlds and both modal forms. The weakened conditional explanation changes that claim.')
 edit('480-25',30,33,at('480-25',30,31).replace('تر~$n$ زيات نۀ وي','$n$ وي').split('۔ د هر')[0]+'۔','The enumeration uses exact length at each stage. The proposed argument for including shorter formulas goes beyond the source.')
 rep('480-26',55,55,'هله او يوازې هله','هر کله','The stipulation uses a sufficient condition even though the next line describes an equivalence.')
 edit('480-28',12,13,at('480-28',12,13).replace('اغېزمنو ','').replace('ځينې ',''),'The opening assertion covers systems given by schemas without restricting their effectivity or selecting a subclass.')
 edit('480-29',28,32,at('480-29',28,29).replace('ټول عمومي مدلونه','ټول مدلونه'),'The parallel search lists all models by size, without an added fixed naming and valuation procedure.')
 edit('480-31',19,21,r"""$\mModel{M}$ څخه راغلے غشے ولري، لکه په
\olref{fig:ser-eucl2} کښې چې ښودل شوے۔ دغه مدل اقليدسي نۀ دے۔""",'The paragraph describes an inherited arrow and the pictured model, without identifying that model as the finest filtration.')
 rep('480-31',24,24,'د ټولګيو ترمنځ','ترمنځ','The second pair is described as worlds, without a new reference to equivalence classes.')
 edit('480-32',73,74,at('480-32',73),'The original drawing has no added self-loop on the second quotient world.')
 edit('480-33',97,99,r"""\olref[pre]{defn:modallyclosed})۔ د جملو دا ډول سټونه نامتناهي دي۔
له همدې امله دا لار د اړوند نظام د متناهي مدل خاصيت يا د پرېکړې وړتيا
سمدستي نۀ ثابتوي۔""",'The source calls these sets infinite without a nonemptiness proviso or an iteration argument.')
 edit('480-34',15,20,r"""ډېر فلټريشنونه شته۔ په ځانګړې توګه دوه پېژنو: تر ټولو نرے
او تر ټولو غټ فلټريشن۔ د يوه مدل فلټريشنونه به د لاسرسي په
اړيکه کښې توپير ولري (ځکه
\olref[fil]{defn:filtration} نېغ په نېغه ټاکي چې
$W^*$ او~$V^*$ بايد څه وي)۔ تر ټولو نرے فلټريشن به د امکان
تر حده لږې او تر ټولو غټ به د امکان تر حده ډېرې سره تړلې نړۍ
ولري۔""",'The source promises many filtrations and describes extremal numbers of related worlds. Replace the weaker existence and inclusion claims.')
 edit('480-38',186,189,at('480-38',186).split(' په دې حساب')[0]+' '+at('480-38',189).strip(),'The given valuations are immediately followed by the picture. The extra generalization to every sequence ending in one is absent.')
 edit('480-43',26,29,r"""يو بل فلټريشن راځي۔ دا د تر ټولو غټ فلټريشن په پرتله «نرے»
دے، ځکه د نړۍو لږې جوړې $C_1(u,v)$ او $C_2(u,v)$ دواړه
پوره کوي، د هغو په پرتله چې يوازې $C_1(u,v)$ پوره کوي۔""",'The comparison is strict in the printed paragraph. Restore its claim that fewer pairs satisfy the conjunction.')
 edit('480-46',73,77,r"""شاخص ونيسئ چې $!A_k$ په فرعي سټ کښې وي، $\Domain{M_k} = \{1, \dots, k\}$،
$\Assign{a_i}{M_k} = i$ او
$\Assign{Q}{M_k} = <$ وټاکئ۔ ځکه چې پر $\{1,""",'The construction does not discuss absent indices or give a separate assignment to higher constants.')
 edit('480-48',93,95,r"""داسې مدل په اسانۍ موندل کېږي چې پخپله \Ax{T} پکښې
نارښتيا وي: $W = \{w\}$ او $V(p) = \emptyset$ وټاکئ۔ بيا
$R$ انعکاسي نۀ ده، خو""",'The first sentence names the axiom itself and the model description omits the additional empty relation instruction.')
 rep('480-49',105,105,'، او له دې پرته بله اړيکه نۀ وي','','The two displayed directions are stated without excluding other arrows.')
 rep('480-50',30,30,r'\indcase{!A}{\ltrue}',r'\indcase{!A}{\lfalse}','The primitive truth branch has a falsity input in its case heading and a truth output in the translation.')
 edit('480-51',99,100,r"  !!{structure}~$\mModel{M'}$ دپاره چې",'The argument proceeds directly to the predicate interpretations. The domain and accessibility relation proviso was added locally.')
 edit('480-54',42,49,r"""هر مودالي منطق دغسې سېکوېنټ حساب نۀ لري۔ حتی د~$\Log{S5}$
په اړه، چې له معنايي پلوه ساده دے (د لاسرسي د اړيکو له هېڅ کارولو
پرته تعريفېدے شي)، نۀ ده معلومه چې داسې سېکوېنټ حساب لري که نۀ چې
له~$\Log{LK}$ څخه راوتلے وي او د~\Cut قاعدې پرته بشپړ وي۔
خو د پرېکون له قاعدې پرته بشپړ \emph{هايپر سېکوېنټ} حساب لري۔""",
 'Restore the stated uncertainty about the cut-free calculus. The later results and bibliography footnote do not occur in the paragraph.')
 edit('480-62',84,85,at('480-62',84).split(' په وروستي')[0],'The tree immediately follows the short title. The explanation of the biconditional convention is absent.')
 for k,j in [('480-62',88),('480-63',105)]:
  rep(k,j-1,j,r'\LeftR{\lnot}',r'\RightR{\lnot}','Restore the right negation label in the '+('first branch starting at the identity axiom.' if j==88 else 'second branch after exchange.'))
 edit('480-65',51,59,r"""په مودالي معناپوهنه کښې لوے پرمختګ د ساول کرېپکي له مقالې «په
مودالي منطق کښې د بشپړتيا يوه قضيه» (د سمبوليک منطق ژورنال، ۱۹۵۹)
سره راغے۔ کرېپکي خپل کار د لايبنېڅ پر دې نظر ولاړ کړ چې يو بيان
هله لازم رښتيا دے چې «په ټولو ممکنه نړۍو کښې» رښتيا وي۔ خو دغه
نظر د کارناپ د نظر په شان نيمګړتياوې لري، ځکه چې په يوه نړۍ $w$
(يا د حالت په توصيف $s$) کښې د بيان رښتياوالے په $w$ هېڅ تکيه
نۀ لري۔ نو کرېپکي فرض کړه چې نړۍې د يوې \emph{لاسرسي اړيکې}
$R$ په وسيله سره تړلې دي، او د دې بڼې بيان""",
 'Return the historical introduction to its single 1959 article and the stated comparison with Carnap. The separate 1963 attribution and page references are later additions.')
 edit('480-67',28,29,r"اټومي برخو پر ځاے پکښې `$!A$'، `$!B$'،~\dots، اېښودل شوي وي۔",'The explanation says atomic components and gives examples directly, without a separate convention on repeated variables or constants.')
 rep('480-73',72,72,'پرانيستې ','','The completeness proposition quantifies over every branch.')
 edit('480-74',85,95,at('480-74',85).split(' په هره')[0]+' په هره يوه کښې دغه کړنلاره\n  تکراروو۔ خو د جوړښت له مخې هره څانګه تړلې ده۔','Restore the printed claim of closure after repetition. The added termination argument instead concludes completeness of the remaining open branches.')
 rep('480-74',100,100,'متناهي سټ','','The theorem states the implication without restricting the set to finite premises.')
 edit('480-74',104,107,r"""د پورته قضيې له مخې~$\Gamma$ داسې !!a{tableau} لري چې هره څانګه
ئې بشپړه ده۔ ځکه تړلے !!{tableau} نۀ لري، نو داسې
!!a{tableau} لري چې لږ تر لږه يوه څانګه ئې پرانيستې او بشپړه ده۔""",'The accepted proof cites the proposition for all branches and gives no separate empty-set case.')
 edit('480-78',234,235,at('480-78',234).split(' دلته')[0],'The final satisfaction statement ends this proof without a description of the identity map on prefixes.')
 rep('480-80',45,45,' چې پرانيستې څانګه ولري','','The source says complete tableau without specifying an open branch in the countermodel claim.')
 for k,a,b in [('480-81',79,82),('480-82',213,216)]:
  edit(k,a,b if a==79 else 218,at(k,a,b).replace('بشپړې تابلو','تړلې تابلو').split('، څو پرانيستې')[0]+':'+('' if a==79 else '\n'+at(k,217)+'\n'+local(path(k),209,209)),('' if a==79 else 'Restore the printed implication at the tableau root. ')+'The instructions for the '+('box' if a==79 else 'diamond')+' example refer to construction of the closed tableau, without the added open-branch objective.')
 edit('480-86',19,20,r"""وي، نو $!A$ او $!B$ هم په~$\sigma$ کښې رښتيني دي (او په بله هېڅ
نړۍ کښې نۀ دي)۔ قضيېيزې قاعدې په \olref{tab:prop-rules} کښې""",'The source denies truth at other worlds. The proposed observation of neutrality materially changes that claim.')
 edit('480-89',123,123,'\\tagfalse{prvDiamond}\n'+at('480-89',123),'The accepted proof explicitly disables the primitive diamond branch before its one-premise cases.')
 edit('480-93',240,240,'اوس هغه ممکن استنتاجونه ګورو چې دوه مقدمې لري۔','The second heading classifies inferences by two premises, without reinterpreting the count as two branches.')
if __name__=='__main__':
 entries()
 write(OUT/'REPAIR_F.tsv',S)
 print(len(S),len(edited))
