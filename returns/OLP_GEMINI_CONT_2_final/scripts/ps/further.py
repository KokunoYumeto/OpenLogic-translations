# SPDX-License-Identifier: MIT
from addenda import c,done
c('482-07',51,(68,70),r'0$ حالتونه درېم او څلورم حالت، \LR{C} تر~\LR{D}، رانغاړي۔')
c('482-16',439,(577,579),(r'درېم حالت \LR{C}',r'څلورم حالت \LR{D}'))
c('482-23',403,(403,404),('په يوه تازه','په يوه'))
c('482-24',535,(532,535),lambda s:s.split(' د مايېهارا')[0]+r' څرنګه چې $\Lang L(!A) = \Lang L_1 \cap \Lang L_2 = \Lang L(\Gamma) \setminus \{R\}$ دے، نو'+s.split('دے، نو')[1],'Inside the alignment the accepted calculation uses an equality with the intersection of two languages. The extra argument using fresh constants and containment is missing upstream.')
c('482-25',(553,554),(548,553),'','The completeness hypothesis refers to the language of the theory itself. No second sentence assumes completeness in the entire common language.')
c('482-30',(22,23),(21,23),(' او وروستنے\nمتن له کميت اچوونکو خالي وي',''))
c('482-33',(107,108),(105,108),lambda s:'ختم دے: ځکه چې '+s.split('که وي، ')[1])
c('482-49',165,(148,152),'','The tableau branch construction ends with two sets of signed formulas. The treatment of free variables by new constants has no parallel at this point.')
c('482-52',(141,145),(138,140),'کښې موجود دے۔')
c('482-52',149,(141,142),('وروستنے سېکوېنټ، چې اصل ئې وروستۍ !!{formula} بولي،','وروستۍ !!{formula}'),'The source calls the result an end formula here, with no aside describing a sequent.')
c('482-55',31,(28,29),'رښتينې ده۔ دا بشپړتيا هم ډاډمنوي۔','Completeness is asserted directly alongside soundness, rather than the use of local equivalence in a separate proof.')
c('482-56',77,(68,69),('بنسټيز ناثابت ',''))
c('482-57',(90,91),(79,80),lambda s:s.split('،')[0]+'۔','The first intuitionistic calculus is described by the succedent bound alone. The left conditional rule is not separately qualified.')
c('482-57',(95,97),(83,85),'','The contrast with the second intuitionistic calculus ends at the pair of right disjunction rules. A paragraph distinguishing the conditional premises is absent.')
c('482-57',(100,101),(86,88),lambda s:s.replace('کيڼه','TEMP').replace('ښۍ','کيڼه').replace('TEMP','ښۍ'),'The soundness example actually puts the false formula on the right and the true one on the left. Preserve that direction in the translated explanation.')
c('482-58',(134,138),(113,116),'','There is no case split on the last inference of a proof without right contraction after the excluded-middle diagram.')
c('482-58',(140,146),(115,120),r'''له کمزوري کولو يا انقباض پرته ئې !!{prove} کولے نۀ شو۔ د بېلګې په توګه،
د سېکوېنټ $!A \Sequent !B \lif !A$ !!a{proof} په~\Log{G1c} کښې بايد په
\RightR{\lif} پاے ته ورسېږي، ځکه يوازې $!B \lif !A$ اصلي
کېدے شي۔ مقدمه ئې $!B, !A \Sequent !A$ ده۔ د دې دپاره
\LeftR{\Weakening} پکار دے چې له بديهي اصل $!A \Sequent !A$ څخه ئې واخلو:''')
c('482-67',352,(338,339),lambda s:s.split('منظم دے')[0]+'منظم دے۔ نو '+s.split('۔ نو ')[-1])
c('482-80',24,(31,34),lambda s:s.split(' تړلے بدل')[0].replace('داسې تړلے ترم','داسې ترم'))
c('482-83',76,(103,107),(' تعويض د څانګو ځانګړي متغيرونه هم نۀ يو شان کوي۔',''),'The new end-sequent condition leads directly to regularity. The extra observation about identifying variables in different branches is absent.')
c('482-95',27,(40,49),lambda s:s.split(' د هغو قواعدو')[0]+r' د هغو قواعدو دپاره چې د~\Log{G3c} قاعدې نۀ دي، له مخه مو ښودلي دي چې لږ تر لږه مجاز دي۔ که قاعده~$R$ '+s.split('که قاعده~$R$ ')[-1].split(' د عمومي کميت')[0])
c('482-96',51,(75,79),lambda s:s.split('؛ چېرته')[0]+r'، او هماغه قاعده~$R$ پر دغو !!{proof}s تطبيقولے شو۔ استثناوې د \LeftR{\land} او \RightR{\lor} قواعد دي، چې د '+s.split('قواعد هم د ')[1])
c('483-04',(117,118),(125,127),'','The case closes after checking the substitution identity and the eigenvariable condition. The added description of a two-premise existential inference contradicts the diagram.')
c('483-36',(59,68),(55,58),r'''!!{proof} کښې !!{prove} کولے شو چې يوازې د پايلې فرعي !!{formula}s ولري،
په فطري استنتاج کښې له عادي کولو راځي، لکه په
سېکوېنټي حساب کښې چې له پرېکون لرې کولو راځي۔''','The summary restricts formulas to subformulas of the result. The qualifications about open assumptions and instances, the conditional example and the extra restriction to intuitionistic logic are absent.')
c('483-50',(67,68),(66,68),r'''$\Elim{\lor}$ يا $\Elim{\lexists}$ له پايلې وروسته
د هماغه استنتاج کوچنۍ مقدمه راځي۔ په دې بېلګه کښې دوه داسې برخې''')
c('483-51',100,(96,97),(' يا د دروغو ايستلو',''))
c('483-65',17,(16,18),('اړوند آزاد','اړوند'),'The description refers to the corresponding occurrences generally. Only the later substitution sentence specifies free occurrences.')
c('483-65',(21,22),(20,22),lambda s:'پايله)۔ ترم $N$ په يوه ګام'+s.split('ترم $N$ په يوه ګام')[1])
c('483-68',82,(75,76),('د تطبيق','د ترکيب'))
c('483-83',(15,18),(14,16),r'''  پراخول غواړي۔ د ضرب ټايپ دپاره هېڅ بېلګې نشته۔
  د ترتيب بدلولو او د ساده کولو بدلونونه نۀ دي رانغښتل شوي۔ کله چې د ټايپ‌لرونکي''')
done('PROSE')
