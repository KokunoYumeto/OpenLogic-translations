# SPDX-License-Identifier: MIT
"""Specific Pashto prose repairs at proposed changes in PRs 478 through 481.
The working stage contains batches A to D and the primary structural repairs.
"""
import sync_extra as z
from sync_extra import *
from sync_pr import p
z.psfile=WORK/'beforeE'
def path(id):return p.H[id]['path']
def at(id,a,b=None):return ps(path(id),a,b)
def edit(id,a,b,txt,why,off=0):
 h=p.H[id];x,y=h['loc']; x+=off;y+=off
 fix(path(id),a,b,max(1,x-2),y+2,txt,why,id)
def rep(id,a,b,before,after,why,off=0):
 t=at(id,a,b);assert t.count(before)==1,(id,a,b,t.count(before))
 edit(id,a,b,t.replace(before,after),why,off)
def edits():
 rep('478-02',37,37,'په بشپړه معنٰی پوهنه کښې په عمومي ډول ','','The source reports that both results fail for second-order logic without qualifying the semantics or adding a generality clause.')
 edit('478-03',109,109,r'ښکاره ده چې د~$Y \subseteq \Nat$ سټ $!B(\num n, Y)$ هله او يوازې هله د صدق وړ کوي چې $\Setabs{m}{n \le m} \subseteq Y$ وي۔ نو','Restore the printed biconditional and direct definition of order in place of the one-directional implication and separate successor argument.')
 rep('478-05',34,34,'د هر مدل په اړه ','','The gloss gives satisfaction in a model without the extra universal phrase.')
 edit('478-10',105,106,at('478-10',105).split(' او بېلابېل')[0]+'۔','The prose mentions coding the power set but does not append an injectivity condition here.')
 edit('478-12',70,71,at('478-12',70).replace('د تکرارونو په لرې کولو ','').replace('يوه شمېرنه ورکوي','يوه شمېرنه ده')+'\nد $z$'+at('478-12',71).split('۔ د $z$')[1],'The converse directly calls the orbit an enumeration without removing repetitions or adding a domain convention.')
 edit('478-13',88,89,at('478-13',88).replace('له وروستي غړي پرته ','')+'\n'+at('478-13',89).split(' که شمېرنه')[0]+' ښيو چې','The second construction does not repeat the last-element exception given earlier.')
 edit('479-06',86,89,r"""که $\cardfont{a}$ نامتناهي وي او $n \in \omega$ وي، نو
$\cardexpo{\cardfont{a}}{n} = \cardfont{a}$۔""",'Return the power law to its unrestricted natural exponent and remove the added zero case.')
 edit('479-16',57,57,'تابعې د ارزښتونو سټ دے۔ نو د ټاکنې','The statement identifies the choice set with a range without the union proviso or the two extra constructions.')
 edit('479-17',32,38,r"""نو $\Setabs{x}{\cardeq{A}{x}}$ شتون نۀ لري، ځکه چې رتبه
نۀ شي لرلے۔""",'The argument stops at the impossibility of assigning a rank. It gives no Cartesian-product extension or exception for the empty set.')
 edit('479-18',27,30,r"""\emph{د شمېر وړ نامتناهي} وېش۔ لکه چې \citet{Weston2003}
وايي، د ويتالي پاراډوکس «بې‌شکه د باناخ--تارسکي د پاراډوکس
هومره حيرانوونکے نۀ دے، خو دا څرګندوي چې هندسي پاراډوکسونه
حتی په ‹ساده› حالتونو کښې هم پېښېدے شي۔»""",
 'Reinstate the direct Weston quotation about the contrast in impact and the occurrence of paradoxes in simple settings. The local account only compared the underlying figures.')
 edit('479-18',36,37,r"""زاويې يې په $[0,2\pi)$ کښې \emph{ناطقي ارزښتونه} لري۔""",'The first rotation group uses rational radian values, without translating the condition into fractions of a full turn.')
 edit('479-19',81,81,'ګرځونونه وي چې د راډيان زاويې يې ناطقي دي؛ او','The half-open interval in the proof uses the same radian convention as the definition.')
 edit('479-21',205,206,r"""د باناخ--تارسکي د ثبوت دپاره لومړے د \olref{disjointgroup}
په څېر يوه پايله ثابتوو: هر \emph{ازاد ګروپ} په""",
 'Keep the unrestricted free-group assertion, without inserting a count of generators.')
 edit('479-22',217,222,at('479-22',217).split(' لومړے هغه')[0],'The choice of representatives follows similarity directly. The countable exceptional set and the argument about stabilizers are absent.')
 edit('479-22',226,230,r"""پر سطحه کاروو او هغه په څلورو ټوټو وېشو چې په «خوځولو»
سره يې د کرې د سطحې دوه نقلونه ترلاسه کولے شو۔ او دا
لاندې پايله ثابتوي \citep{Hausdorff1914}:""",'The decomposition applies to the whole surface, with the original general citation.')
 edit('479-22',233,236,r"""د هرې کرې سطحه په متناهي شمېر ټوټو وېشل کېدے شي، چې بيا
يې په يوځاے کولو (په ګرځولو او لېږدولو) د هماغې کرې
دوه بېل نقلونه جوړېدے شي۔""",'Restore the theorem about every sphere and both named motions. It has no restriction on radius or deletion of exceptional points.')
 edit('479-23',263,267,r"""چې د کرې ترلاسه شوې «ټوټې» \emph{د اندازې وړ}
نه شي کېدے؛ دا بايد ناليدل کېدونکې «نامتناهي خورې ورې
ټولګې» وي۔ د \olref{pseudobanachtarski} په ترلاسه کولو کښې
د ټاکنې د کارولو په اړه هم همدا خبره ده۔ دا ټوله خبره تشريح
ارزي۔""",'The introductory comparison asserts nonmeasurability without limiting it to selected pieces or a rotation-invariant domain.')
 edit('479-23',281,282,r"""اندازېدونکے» بلل دا دي چې په مناسبه توګه هېڅ اندازه ورته
نۀ شي ټاکل کېدے۔ اوس خپل مخکينے $\rotationsgroup$ کاروو:""",'The informal definition speaks of assigning any suitable measure, not the domain of one predetermined measure.')
 edit('479-23',286,287,'او که $X$ او $Y$ هم‌نهشت وي، نو','Remove the extra closure requirement on the domain of the measure and retain the congruence condition.')
 edit('479-26',149,152,r"""ځکه \olref[ordinals][ordtype]{thmOrdinalRepresentation}
دا تضمينوي چې د بازګښت دغه معادلې \emph{يوازيني} ترتيبي
عددونه ټاکي۔""",'Preserve the attribution of uniqueness to the cited ordinal representation result without adding the recursion theorem.')
 rep('479-31',146,146,'د قيمتونو سټ','ډومېن','The final line calls the initial segment the domain of the map. Retain the printed direction.')
 rep('479-35',11,11,'د سازګارۍ په فرض، ','','The theorem opens with an unconditional finite axiomatizability claim.')
 edit('479-35',34,37,r"""	دننه او له دې امله د $\Th{T}$ دننه د رتبو په اړه د بنسټيزو
	حقيقتونو له مخې لرو:""",'The source appeals to basic rank facts. The choice of a minimal model using Separation is an extra argument.')
 edit('479-35',53,58,r"""	نو $\Th{T}$ ناسازګاره دے۔\footnote{په دې «بنسټيز استدلال»
	کښې د متعديو سټونو دپاره د ځينو «مطلق‌والي د حقيقتونو»
	ثبوت شامل دے۔}""",'The footnote mentions absoluteness facts without giving their proof or adding a separate minimality argument.')
 edit('479-36',69,76,r"""	$\theta$ دې د $\Th{T}$ د ټولو اصلونو عطف وي، خو د بېلونې
	د (نامتناهي ډېرو) بېلګو \emph{پرته}۔ که $\psi$ له $\theta$ څخه د
	\olref{zfnotfinitely} په شان تعريف کړو، نو ښودلے شو چې
	$\Th{T} \Proves \exists M \psi(M)$۔""",'The definition of the model predicate is reused unchanged. Remove the added potency condition and reflection argument.')
 edit('479-36',85,95,r"""	خو دا خنډ په دې لرې کولے شو چې د بېلونې د هرې بېلګې
	$\sigma$ دپاره دا ثابته کړو:
	$\Th{T} \Proves \forall X(X\text{ متعدي دے} \lif \sigma^X)$۔
	دا لوستونکي ته پرېږدو۔""",'The schema states transitivity alone and the proof is left to the reader. The proof concerning a potent model is extra.')
 rep('479-36',100,100,'متعدي او توانمن','متعدي','The exercise repeats the transitivity hypothesis by itself.')
 edit('479-39',8,8,'د تعويض د قوت په اړه له يوې ساده مشاهدې پيل کوو: تر څو له $\\Z$ نه وړاندې لاړ نۀ شو، د','Restore the opening unconditional observation about what can be proved in Zermelo theory.')
 edit('479-40',31,31,r'\emph{غړے نۀ دے}۔ نو','The closing consistency claim has no added hypothesis about the stronger theory.')
 edit('479-43',38,45,r"""$\setrank{x} \leq \alpha$ دے۔ اوس يوه ساده د نامتناهيت هاخوا
استقرا ښيي چې $x \notin V_\alpha$ دے۔""",'The converse cites a simple induction and ends in the printed nonmembership claim. The additional argument for a strict rank inequality replaces that conclusion.')
 edit('479-46',31,39,r"""نو که څه هم د بنسټ اصل او منظموالی د $\ZFminus$ په شتون کښې
همارزښته دي، د $\Zminus$ په شتون کښې همارزښته نۀ دي۔

په حقيقت کښې موضوع تر دې ساده څرګندونې هم جدي ده۔ که څه هم دا بحث
د دې کتاب له حدودو ډېر بهر دے، معلومېږي چې $\Zminus$ او $\Z$ دواړه
د $V_\alpha$ ګانو د تعريف دپاره ډېر کمزوري دي۔ نو که يوازې په
$\Z$ کښې کار کوئ، منظموالی (په هغه بڼه چې موږ بيان کړے دے)
هېڅ \emph{معنا} هم نۀ لري۔ له همدې امله زموږ رسمي بديهي اصل د
بنسټ اصل دے، نۀ منظموالی۔""",'Restore the explicit inequivalence, the statement about definability of stages and the stated reason for choosing Foundation.')
 rep('479-49',36,36,'ومنو','رد کړو','The line after the quotation says rejecting the vicious-circle principle. The Pashto had the opposite direction.')
 edit('479-51',28,30,r"""وګورئ او ځان ډاډه کړئ چې هر څه مو چې په ساده توګه کړي وو،
په لا رسمي ډول په~$\Zminus$ کښې کېدے شول۔ (يو څه د دې کار تر""",'Retain the unrestricted claim about all earlier arguments. The added example about right inverses introduces the proposed caveat.')
if __name__=='__main__':
 edits()
 write(OUT/'REPAIR_E.tsv',S)
 for f,t in edited.items():
  q=WORK/'afterE'/f;q.parent.mkdir(parents=True,exist_ok=True);q.write_text(t)
 print(len(S),len(edited))
