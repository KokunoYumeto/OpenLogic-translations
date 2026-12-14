# SPDX-License-Identifier: MIT
"""Targeted Pashto restorations for PR 481."""
from sync_e import *
def entries():
 edit('481-01',33,37,r"""مخ ته تلے وے چې بله د وژنې هڅه به بريالۍ شوې وے۔ د دې د
رښتيا کېدو دپاره بايد ځواکمنو قوتونو د کېنېډي د مرګ د يقيني
کولو سازش کړے وے (لکه د کېنېډي د سازش د نظريو ډېر پلويان
چې باور لري)۔""",'The Kennedy example makes the conspiracy a necessary condition. The added disclaimer expressly denies it.')
 edit('481-02',47,49,'باور لرئ او د کېنېډي د وژنې سازش نۀ و، نو د اېډمز د واقعيت خلاف شرطي يې يوه بېلګه ده۔','The Warren Report illustration supposes absence of a conspiracy. It says nothing here about nearby alternatives to the failed attempt.')
 edit('481-03',65,72,r"""وړاندې کړه۔ د دوى په اند د واقعيت خلاف شرطي «که داسې
وے چې~$S$ نو داسې به وے چې~$T$» هله او يوازې هله رښتينې
ده چې $T$ په هغه د واقعيت خلاف حالت («ممکنه نړۍ») کښې
رښتينے وي چې د واقعي نړۍ حالت ته تر ټولو نژدې دے او~$S$
پکښې رښتينے دے۔""",'The accepted text jointly attributes a single closest-world biconditional to both authors. The separate analyses and the case without a closest world were introduced locally.')
 edit('481-05',19,22,'رښتينې نۀ ده چې که زه دا لرګے په بهرنۍ خلا کښې بل کړم، نو بل\nبه شي۔ نو دا','The second outer-space antecedent uses light. The explanation of striking conditions has no source here.')
 edit('481-06',31,33,at('481-06',31,33).replace('لرګے وهم','لرګے بلوم'),'Restore light in both world descriptions, including the one without the location restriction.')
 edit('481-08',19,21,'تر ټولو لږې بېلې دي۔ که په دغو ممکنو نړۍو کښې پايله رښتينې وي، نو د واقعيت خلاف شرطي رښتينې ده۔ د بېلګې په توګه، فرض کړئ','The introductory sufficiency claim does not add a closest-world existence premise.')
 edit('481-09',68,69,at('481-09',68,69).replace('مقدم‌منونکې ','').replace('په دې حالت کښې','په وجداني توګه'),'The gray region is the smallest sphere in this gloss. Antecedent admission is not specified here.')
 rep('481-10',36,36,' ناتشه','','The center is described as the innermost sphere, with no nonemptiness qualification.')
 edit('481-12',108,111,r'پوره دے چې د~$S$ دننه وي، او له دې کبله په ځانګړې توګه د تر ټولو دننۍ کروي سيمې دپاره هم۔','The printed inference passes to every contained sphere and in particular the innermost one, without retesting admission.')
 edit('481-12',117,127,r"""\{w\}$ ولرو۔ نو تر ټولو دننۍ $!B$-منونکې کروي سيمه نشته۔
په دې حالت کښې، $\mSat{M}{!B \cif !C}[w]$ هله او يوازې هله
چې $!B \lif !C$ د يوه~$i$ لپاره په ټولو کروي سيمو
\OLPLatinPhrase{$S_i$, $S_{i+1}$, \dots{}} کښې برقرار وي۔""",'The chain itself is used to infer absence of an innermost sphere. Remove the added cofinality requirement and outside-witness argument.')
 edit('481-14',13,14,r'د واقعيت خلاف شرطي $!A \cif !B$ (په ناتشه توګه) هله رښتينې','The nonvacuous truth gloss starts with the conditional and no proviso about the smallest sphere.')
 edit('481-15',92,94,'د کلک شرطي په خلاف د واقعيت خلاف شرطونه امکاني کېدے شي۔','The source directly contrasts contingency with the strict conditional. There is no equivalence-frame restriction.')
 edit('481-16',97,98,r'د~$!C$ په جوړونو اړوي۔','The short subscript is followed directly by the definition with the longer subscript. Remove the added convention explaining the discrepancy.')
 edit('481-18',37,39,r'خو ځکه چې پوهه په يو رخ زياتېږي او $R$ انعکاسي دے، نو دا معنا لري','The move to knowledge of the conjunction cites monotonicity and reflexivity in one clause without the added derivation for each member.')
 edit('481-19',35,40,r"""  \item فرض کړئ $\mSat{M}{\Gamma}$۔ ځکه $\Gamma \Entails !A$
    دے، پوهېږو چې که $\mSat{M}{\Gamma}[w]$ وي، نو $\mSat{M}{!A}[w]$ وي۔
    ځکه د هر $u \in W$ لپاره $\mSat{M}{\Gamma}[u]$ وي، نو
    $\mSat{M}{\Gamma}[w]$ وي۔ نو $\mSat{M}{!A}[w]$ وي۔
  \item د \olref{prop:sat-entails1} له مخې سمدستي راځي۔""",'Restore the model-wide premise and specialization to a world in the first item. The second item only cites the first result.')
 edit('481-20',33,36,r"""که د پرانيستو سټونو ټولګه له سياق څخه معلومېدے شي، توپولوژي
په لنډ ډول په $X$ هم نومولے شو۔ خو پام وکړئ چې $X$ يوازې
هغه وخت توپولوژي بلل کېږي چې د پرانيستو سټونو ټولګه ورته
ټاکل شوې وي۔""",'Both names in the source are topology. The additional observation on different topologies was attached locally.')
 edit('481-21',26,26,r'\OLPLatinPhrase{$\tuple{!B_1, !C_1}$, $\tuple{!B_2, !C_2}$, \dots}، دې د','The framed Latin sequence begins with the first pair, followed by the second pair. The wrapper already sets left-to-right order.')
 edit('481-22',69,75,r"""\subseteq \Delta(\sigma.n)$ وي، نو پر~$\sigma$ په استقرا ښيو
چې هر کله $R\sigma\sigma'$ وي، $\Delta(\sigma)
\subseteq \Delta(\sigma')$ راځي۔""",'Induction is explicitly on the prefix itself. Remove the replacement proof by extension length.')
 edit('481-24',53,54,r"""  چې هر $\Gamma_{n+1}$ د
  $\Gamma_n$ او يو نوي !!{formula} په يوځاے کولو تعريفېږي۔ $\Gamma^*$ د ټولو~$\Gamma_n$""",'The sequence overview adds one formula at each step. The availability proviso occurs only in the later construction.')
 rep('481-25',82,82,'د لمې','د قضيې','The basis refers to the hypothesis of the theorem in this passage.')
 edit('481-26',130,137,r"""  دي۔ په هر پړاو کښې لږ تر لږه يو فصل $!B_i \lor !C_i$ کم د شرطونو
  پوره کوونکے وي (ځکه په هر پړاو کښې يا $!B_i$ يا $!C_i$ زياتوو)،
  نو په کوم پړاو~$m$ کښې به $j = i(m)$ شي۔""",'The selection claim counts one fewer eligible disjunction at each stage. The finite lower-index argument is an alternative proof.')
 rep('481-27',33,33,'اوس فرض کوو چې ادعا','نو ادعا','The proof asserts the claim for shorter derivations after the vacuous basis, without setting up a new assumption.')
 rep('481-30',40,40,'په شهودي','په مودالي','The printed introductory comparison calls these tableaux modal.')
 edit('481-31',36,38,at('481-31',36,38).replace('[7]','[4]'),'Both false-conjunction branches cite line four in the source diagram.')
 edit('481-32',20,21,'دي (او په بله هېڅ نړۍ کښې نۀ دي)۔','Restore the parenthetical denial about other worlds. Persistence elsewhere was substituted for it.')
 edit('481-34',30,32,'  په مودالي حالت کښې د دې تګلارې د پلې کولو لپاره بايد د\n  «د صدق وړ» تعريف اړيکيزو مدلونو او مخکښونو ته وغځوو۔\n  له دې وروسته بيا ثبوت ساده دے۔','The transition explicitly names the modal case and ends by describing the proof as straightforward.')
 edit('481-35',41,42,r'  $Rf(\sigma)f(\sigma.n)$ هم وي۔','The interpretation definition stops after the adjacent prefix condition. No intermediate-prefix comment follows.')
 edit('481-36',55,56,r'نو $Rf(\sigma)f(\sigma.{*})$ هم لرو۔','The reflexivity and transitivity remark makes the extension assertion without an extra domain premise.')
 edit('481-38',156,158,r'  $\TRule{\False}{\lor}$ په پلې کولو څانګه غځېږي: تمرين۔','The false-disjunction branch is an exercise. Do not supply the local proof.')
 edit('481-40',178,184,r"""  $f'$ د $P(\Gamma) \cup \{\sigma.n\}$ تفسير دے۔ په ښکاره""",'The interpretation of the extended prefix set is followed immediately by the satisfaction formulas. Omit the inserted argument on ancestors.')
 edit('481-40',192,192,'اوس هغه ممکن استنتاجونه ګورو چې دوه مقدمې لري۔','The next group is classified by two premises, not by the number of branches.')
 edit('481-43',23,25,at('481-43',23),'The five-value example ends the display without a new lower bound or endpoint qualification for the finite sets.')
 edit('481-49',40,41,r"""ولاړ وي، نو بايد د~$\Log{L}$ د نښلوونکو د يوې استنتاجي
قاعدې له مخې په سمه توګه ترې راوځي۔""",'The stated rules are for connectives. Structural rules were additionally admitted here.')
 edit('481-49',46,47,r"""د هر ټاکل شوي رښتياوالي قيمت په اړوند ځاے کښې~$!A$ لري۔
که~$!A$""",'The theorem definition requires occurrence at designated positions. No exclusivity or empty-position clause appears.')
 edit('481-50',14,14,r'کار کوي، خو د هر ځاے~$i$ په استثنا۔','The sentence ends with an exception for each position. The separate-version clarification is absent from the accepted wording.')
 edit('481-56',14,14,'څخه يو د پولنډي فيلسوف يان لوکاشېوېچ و، چې په ۱۹۲۱ کال کښې ئې','The accepted history paragraph prints 1921. The alternative year and the local link attached to it travel together.')
if __name__=='__main__':
 entries()
 write(OUT/'REPAIR_G.tsv',S)
 print(len(S),len(edited))
