# SPDX-License-Identifier: MIT
"""Generate precise translation repairs without touching either tree. Coordinates refer to post-batch A."""
from pr_tools import *
from functools import cache
@cache
def prior(f):
 text=(ORIG/f).read_text()
 for r in rows(OUT.parent/'sync/REPAIR_A.tsv'):
  if f!=r['file']:continue
  b,a=map(json.loads,[r['before'],r['after']]);assert text.count(b)==1
  text=text.replace(b,a)
 return text
def cut(s,x):
 a,b=(x,x) if isinstance(x,int) else x
 return '\n'.join(s.splitlines()[a-1:b])
def clean(s):
 return re.sub(r'\s+',' ',s.strip())
def quote(s):
 return json.dumps(s,ensure_ascii=False)
batches=collections.defaultdict(list);state={}
def change(k,sel,new,why,en=None,kind='missing or divergent passage',batch=None):
 f=p.H[k]['path'] if k in p.H else extra[k] if k in extra else rows(ORIG/'PROPOSED_CORRECTIONS_CARRIED.tsv')[int(k[1:])-1]['file_and_line'].split(':')[0]
 en0=(p.EN/f).read_text()
 if en is None:
  a,b,*_=p.pos(p.H[k]);en=(max(1,a-1),min(len(en0.splitlines()),b+1))
 ev=cut(en0,en)
 old=cut(prior(f),sel) if not isinstance(sel,str) else sel
 after=cut(en0,new) if not isinstance(new,str) else new
 t=state.setdefault(f,prior(f));assert t.count(old)==1 and old!=after and old and ev,(k,f,t.count(old),old)
 i=t[:t.index(old)].count('\n')+1
 state[f]=t.replace(old,after)
 batches[batch or k[:3]].append(['ar',f,i,quote(ev),quote(old),quote(after),kind,why,k])
C=change
C('478-03',(109,111),r'''من الواضح أن مجموعة~$Y \subseteq \Nat$ تحقق~$!B(\num n,Y)$ إذا وفقط إذا
كانت~$\Setabs{m}{n \le m} \subseteq Y$.''','The arithmetic passage asserts a biconditional with tail inclusion. The necessary-condition argument and separate counterexample for smaller numbers were added later.')
C('478-08',(54,55),r'''من الحجم~$\aleph_1$ إذا وفقط إذا كانت جميع مجموعاتها الجزئية
منتهية أو من الحجم~$\aleph_0$، ولم تكن هي نفسها''','The accepted size test offers two subset alternatives and excludes size aleph-null for the set itself. Neither a third alternative nor an explicit infinitude test occurs.')
C('478-08',(57,59),r'''$\fn{Aleph_1}(X) \ident
\lforall[Y][(Y \subseteq X \lif
  (\lnot\fn{Inf}(Y) \lor \fn{Aleph}_0(Y)))] \land \lnot''','Match the displayed Aleph-one test to the two alternatives in the printed definition.',kind='formula differs')
C('478-10',(98,102),r'''  مجموعة ما من حجم المتصل بالقول إنها مكافئة عدديًا لأي مجموعة~$Y$ ترمز
  مجموعة قوى مجموعة~$X$ من الحجم~$\aleph_0$. (وإذا لم يكن المجال كبيرًا''','The size comparison quantifies over any coding set. The uniqueness requirement and separate lower-bound explanation anticipate the proposal.')
C('478-11',126,r'''$s(R)$، بين عناصر~$s(Y)$ والمجموعات الجزئية من~$s(Z)$~!!{injective}.''','Use the printed Z in the final-conjunct gloss even though X is the variable used immediately above.',kind='formula differs')
C('478-11',(132,137),(126,127),'Restore the injection followed directly by the preimage condition. Neither an independent code-uniqueness conjunct nor a total image restriction appears in this second statement.',kind='formula differs')
C('478-12',(62,63),r'''لـ!!{element}s فيها (من دون تكرار، لكنه قد يكون منتهيًا). يوجد مثل هذا التعداد إذا وفقط إذا وجد''','The equivalence is unqualified in the source. Remove the local nonemptiness proviso.')
C('478-12',(68,73),r'''  الـ!!{element} والدالة المطلوبين. ومن جهة أخرى، إذا وجد~$z$ و$f$
  من هذا القبيل، كان~$z$، و$f(z)$، و$f(f(z))$، و\dots{} تعدادًا لـ~$M$،
  وكانت~$M$ !!{enumerable}. ويمكننا التعبير في منطق الرتبة الثانية عن''','The source calls the orbit an enumeration immediately. It omits both the repeated-endpoint explanation and the instruction to keep only first occurrences.')
C('478-13',(90,91),r'''يظهر أي~$m_k$ مرتين. عرّف~$f(m_k) = m_{k+1}$، ولتكن''','The proof specifies only the next-element rule, unlike the earlier explanation which does discuss a finite final index.')
C('478-15',128,r'''  تحت تأويل~$P$ لا يقع تحت تأويل~$R$ والعكس بالعكس. وفي~!!a{structure} يعطى''','The gloss about predicates says that neither applies to what the other applies to. The text does not explicitly claim that they exhaust the domain here.')
C('478-16',(137,138),r'''    \Atom{Y}{z})]}[s]$ متى كانت~!!{element}s~$s(X)$ ليست من
  !!{element}s~$s(Y)$، والعكس بالعكس؛ أي إذا وفقط إذا''','Keep the weaker verbal disjointness condition followed by the explicit complement equation, retaining the discrepancy between them.')

def M(k,sel,new,why,en=None,batch=None):C(k,sel,new,why,en,kind='formula differs',batch=batch)
def F(k,sel,old,new,why,en=None):
 s=cut(prior(p.H[k]['path']),sel)
 assert old in s
 M(k,sel,s.replace(old,new),why,en)
def emit(*keys):
 for n,rs in batches.items():
  if keys and n not in keys:continue
  name='REPAIR_'+str(n)+'.tsv'
  save(name,'edition file line english before after case reason hunk',rs)
  print(name,len(rs))
M('478-01',r'$!A^{\ge n} \in \Gamma_0$',r'$!A^{\ge n} \in \Gamma$','Both memberships in the finite-subset argument use unsubscripted Gamma. The initial restoration reached only the first one.')
M('478-04',(121,122),(121,122),'The successor equation retains x in both positions under the quantifier over w.')
M('478-06',(22,27),(22,26),'The infinitude display begins with injectivity and makes no separate closure assertion.')
M('478-07',(34,39),(33,37),'The counting display begins with the existential quantifiers and concludes with equality of X and Y, even for the empty case.')
M('478-09',66,63,'The accepted last line leaves a parenthesis unmatched. Preserve the literal source brackets.')
C('478-09',77,r'مجال أي علاقة ترمز مجموعة القوى لـ$X$ إلى~$X$ نفسها.','The domain of the coding relation is the source of the injection in the explanation.',en=(73,74))
M('478-09',(82,88),(79,84),'The condition on equal images is global. The Y guard appears only in the following mapping condition.',en=(79,84))
M('478-12',20,21,'The first display uses the arrow token even though the subsequent second-order display uses the connective macro.',en=(19,22))
C('478-12',55,r'$\ran{f} \neq \Domain{M}$، كان~$s(u) = f$ تعيين متغيرات من هذا القبيل.','The source describes the equation itself as such an assignment. Do not supply the separate choice of s.',en=(54,56))
F('478-14',32,r'\Domain{M}^n',r'\Domain{M}','In the prose only, the printed source specifies a map from the domain. Its displayed type on the next line does have the exponent.',en=(30,32))
for i,l,old,new,n in [(69,70,'m}{x}(y)','m}{y}','individual'),(76,77,'R}{X}(y)','R}{y}','relation'),(83,84,'f}{u}(y)','f}{y}','function')]:
 F('478-14',l,old,new,'The '+n+' assignment cases use y as the substitution argument. The extra evaluation at y belongs to the proposal.',en=(i,i+3))
M('478-17',(208,209),(203,204),'Remove the added grouping of the left conditional in the conjunction exercise.')
if __name__=='__main__':emit('478')

extra={'479-simp':'content/set-theory/card-arithmetic/simp.tex'}
C('479-01',(36,37),r'$\cardfont{a}$. أما بقية تعريف $\cardfont{a}$ فتوفرها العودية المتناهية التجاوز.','The recursion sentence names the cardinal a, despite having just defined two sequences.')
C('479-02',(82,84),r'\gamma_\cardfont{b}$.','The induction closes with the definition of gamma. It does not add a uniqueness argument from strict monotonicity.',en=(79,81))
C('479-03',(98,99),r'وبوجه خاص، لأمكننا أن نبين أنه عندما يكون $\cardfont{b} < \cardfont{a}$، تنحصر قيمة','Retain the single strict bound on b in the GCH discussion, without assuming that b is nonzero or a infinite.')
M('479-04',29,r'$f \mapsto (f_{\cardfont{b}} \times f_\cardfont{c})$','The split map is printed as a product rather than the ordered pair suggested by the proposal.')
F('479-05',44,r'\times',r'\cardtimes','Use the cardinal product macro in the final arrow of the currying proof.')
F('479-05',63,'{cantorcor}','{lem:SizePowerset2Exp}','The inequality in the next display cites the size-of-powerset lemma. It is the later paragraph which cites the corollary.',en=(59,60))
F('479-06',79,r'0<n<\omega',r'n \in \omega','Finite exponents include zero as printed. Keep the missing positivity restriction.')
M('479-07',133,148,'Initialize the fixed-point sequence at cardinality itself, without successor.')
C('479-07',137,r'لكل $A$، ويكون','The source asserts the strict inequality immediately, with no appeal to the altered definition of the initial step.',en=(151,153))
C('479-08',(144,148),r'هذا البناء معرّف لجميع الأعداد الترتيبية. إذن يكون~$W$، على نحو حدسي،','Restore the intuitive injection W itself. The monotonicity argument and shift by one index depend on the proposed change.',en=(159,161))
C('479-simp',(89,91),r'وعليه، عندما يكون $\gamma$ غير متناهٍ، لاحظ ما يأتي:','The segment comparison deals immediately with infinite gamma. The separate finite case is absent.',en=(84,85))
F('479-10',44,r'\card{A}','A','The gloss says A is not a natural number, even though the formula immediately before it concerns its cardinality.')
C('479-10',(92,94),r'''$\alpha = \beta \ordplus 1$ لبعض $\beta$. وبحسب
\olref[z][infinity-again]{defnomega}، فإن~$\beta$ غير متناهٍ أيضًا، ومن ثم''','The corollary cites the definition of omega directly. The explicit contradiction by closure under successor was supplied locally.',en=(90,93))
M('479-12',63,64,'The union indexed by i nevertheless uses subscript n inside the size estimate.')
F('479-14',34,r'B \subseteq A',r'B \subseteq R','In the Hartogs transitivity argument the printed subset is of R.')
M('479-15',(43,44),41,'Keep the printed alpha and beta pair and its one membership condition in the definition of R.')
C('479-17',(25,26),r'''ألمحنا إليها هناك. فكل مجموعة أحادية العنصر متساوية القدرة مع
$\{\emptyset\}$، غير أن مجموعات أحادية جديدة تتكون عند كل''','The text gives the exemplar singleton without first stipulating an identity for A.',en=(27,30))
C('479-17',(44,45),r'$(\exists x\subseteq V_\alpha)\phi(x)$؛ أي إن','Move directly from the exhibited rank condition to its quantified gloss, without a second gloss inserted between them.',en=(43,46))

C('479-18',(32,33),r'''اتجاه عقارب الساعة) حول الأصل بقيم \emph{نسبية} بالراديان في المجال
$[0,2\pi)$. وفيما يأتي بعض الحقائق الجبرية عن''','The original angle is rational when measured in radians. A rational fraction of a full turn describes a different collection.')
C('479-18',37,r'تكوّن~$\rotationsgroup$ {زمرة} أبيلية تحت تركيب الدوال.','Translate the isolated English word for the algebraic group consistently with the recap.',en=42)
C('479-18',41,r'بكتابة~$0_{\rotationsgroup}$ للدوران بزاوية~$0$ راديان، يكون هذا عنصرًا محايدًا','The identity rotation explicitly includes the radian unit.',en=46)
C('479-18',(46,54),r'''ولكل عنصر معكوس. فإذا كان~$\rho \in \rotationsgroup$ يدور بمقدار
$r$ راديان، كان~$\rho^{-1} \in \rotationsgroup$ يدور بمقدار
$2\pi - r$ راديان، بحيث~$\rho \circ \rho^{-1} = 0_\rotationsgroup$.''','Follow the direct inverse argument with two-pi minus r. The separate closure calculation and piecewise inverse depended on the altered units.',en=(51,53))
C('479-19',(75,85),r'''لتتألف~$\rotationsgroup_{1}$ من الدورانات بقيم نسبية بالراديان في
$[0, \pi)$، ولتكن~$\rotationsgroup_{2} = \rotationsgroup \setminus
\rotationsgroup_1$. وبالجبر الأولي،
$\Setabs{\comp{\rho}{\rho}}{\rho \in \rotationsgroup_1} =
\rotationsgroup$. ويمكن الحصول على نتيجة مماثلة لـ$\rotationsgroup_2$.''','The partition is defined by the interval ending at pi. The printed squaring equation concerns only the first half and treats the second by analogy.',en=(73,78))
C('479-19',97,r'من إحداها إلى الأخرى بدوران ذي قيمة نسبية حول الأصل. وكما هو متوقع:','The relation is described by a rational-valued rotation without introducing a separate coefficient.',en=90)
F('479-20',168,r'\rotationsgroup_1','R_1','The indexing set in the sentence uses the plain letter R with subscript one.')
C('479-22',(200,229),r'''نعدّ الآن نقطتين على سطح الكرة «متشابهتين» إذا وفقط إذا أمكن الحصول
على إحداهما من الأخرى بدوران في~$F$. ثم \emph{نستخدم الاختيار}
لانتقاء نقطة واحدة بالضبط من كل صنف تكافؤ للنقاط «المتشابهة».
وبتطبيق تقسيمنا لـ$F$ على سطح الكرة، كما في~\olref{pseudobanachtarski}،
نقسم ذلك السطح إلى أربع قطع يمكننا «تحريكها» للحصول على نسختين من
سطح الكرة. وهذا يثبت~\citep{Hausdorff1914}:''','Restore the short argument on the entire sphere via similarity classes and four pieces. The exceptional point removal, choice of axis and countable absorption proof have no counterpart at the accepted commit.',en=(191,198))
F('479-24',(282,284),r'\rho \in \rotationsgroup',r'\rho \in C','Both quantifications in the congruence argument use C. The later sum still ranges over the rotation group.')
C('479-24',294,r'لكن إذا كان~$r = 0$، كان','The proof ends with the zero and positive cases without a preliminary nonnegativity justification.',en=(267,268))
C('479-25',(46,50),r'''\emph{من اليمين إلى اليسار.} ثبّت~$A$. بموجب الاختيار، توجد دالة
اختيار~$f$ لـ$\Pow{A} \setminus \{\emptyset\}$. وباستخدام العودية
المتناهية التجاوز، عرّف دالة:''','The reverse proof takes any A and immediately defines a function. A separate empty-set case and the change to a term occur only in the proposed version.',en=(48,50))
F('479-25',61,r'\geq',r'\leq','Use the printed less-than-or-equal relation in the stopping convention.',en=(60,62))
C('479-25',66,r'لأن~$f$ دالة اختيار، فلكل~$\alpha$ (حيثما عُرّفت الدالة) يكون','The source qualifies the application by definedness alone.',en=64)
C('479-25',69,r'ومن ثم، إذا كان','The injectivity argument compares arbitrary equal values, without a restriction to indices preceding the stop.',en=(67,68))
C('479-25',73,r'تكون~$g$ !!{injective}.','The original claims injectivity of g itself.',en=(69,70))
C('479-25',(76,84),r'''$A = g[\alpha]$. فافترض خلاف ذلك. عندئذ، بما أن~$g$ !!{injective}،
يكون لدينا~$\cardless{\alpha}{\Pow{A} \setminus \{\emptyset\}}$ لكل
عدد ترتيبي~$\alpha$، وهذا يناقض~\olref[hartogs]{HartogsLemma}. ومن ثم
أيضًا~$\ran{g} = A$.

وبجمع هذه الحقائق، تكون~$g$ !!a{bijection} من عدد ترتيبي ما إلى~$A$.
والآن يمكن استخدام~$g$ لترتيب~$A$ ترتيبًا جيدًا.''','Hartogs is invoked with the nonempty subsets. The original then identifies the range and calls g a bijection, without introducing any restricted map.',en=(72,75))

M('479-26',(103,104),(98,100),'Restore the omitted first equality in the zero case, exhibiting the empty second summand.',en=(98,100))
C('479-26',133,r'النتيجة واحدة. إذ تضمن~\olref[ordinals][ordtype]{thmOrdinalRepresentation} أن معادلات','The uniqueness explanation cites the ordinal representation theorem by label, even though recursion would be a better justification.')
for k,l,v,u,en in [('479-27',20,'beta','definition',19),('479-27',30,'gamma','informal comparison',31),('479-29',54,'beta','exercise',54)]:
 F(k,l,'(\\'+v+r', \alpha)',r'(\alpha, '+chr(92)+v+')','In the '+u+' the order of the finite-support function parameters begins with alpha.',en=en)
extra['479-using']='content/set-theory/ord-arithmetic/using-addition.tex'
C('479-using',49,r'\olref{exranktuple}.','The rank-of-product calculation invokes the tuple item, without either the two powerset invocations or the union item.',en=(43,44))
M('479-31',111,106,'Use the image of the inverse-value comprehension as the middle step of the isomorphism chain.',en=(105,107))
C('479-31','لأن مدى~$f$','لأن مجال~$f$','The source calls the initial segment the domain of f.')
C('479-32',(71,72),r'''$\ordtype{B, \lessdot} = \beta$، وليكن~$f \colon \beta \to \tuple {B, \lessdot}$
تماثلنا. عندئذ:''','The codomain in the original is an ordered pair. No distinction is made here between the isomorphism and its underlying map.',en=(66,68))
C('479-34',(77,79),r'$\tau(x) \in V$ وكانت~$\sigma(x) \subseteq \tau(x)$، نستطيع باستعمال الفصل الحصول على','Move from the two premises to Separation as printed. The intermediate potency and membership claims were supplied locally.',en=(85,87))
F('479-35',29,'مرحلة','متعدية','Both predicates in the definition of psi express transitivity, without stagehood.',en=(16,20))
C('479-35','نموذج مرحلي','نموذج متعدٍ','The accompanying gloss calls X a transitive model.',en=20)
C('479-35',(46,48),r'''		\Th{T} &\Proves \exists M(\psi(M) \land (\exists N \in M)((N\text{ متعدية})^N \land (\theta^N)^M))
	\intertext{وباستدلال أولي بشأن التعدي:}
		\Th{T} &\Proves \exists M(\psi(M) \land (\exists N \in M)(N\text{ متعدية} \land \theta^N))''','Restore the superscript N on the transitivity clause and both statements about transitivity instead of stagehood and ranks.',en=(30,32))
C('479-35','بمراحل الهرم ورتبه','بالمجموعات المتعدية','The footnote concerns absoluteness facts for transitive sets.',en=34)
C('479-36','، وعلى أساس المراحل،','،','No stage-based premise accompanies the reuse of psi in the finite extension argument.',en=43)
for l,e,desc in [(75,47,'proof'),(81,50,'exercise')]:
 F('479-36',l,'مرحلة','متعدية','Use transitivity as the antecedent of the relativized Separation claim in the '+desc+'.',en=e)
M('479-37',43,42,'The index of the union is m but the term under it is printed with n.')
C('479-38','صيغة تبدو أضعف للانعكاس','صيغة تبدو أضعف للاستبدال','The transition names a weaker formulation of Replacement, even though it is introducing reflection.')
C('479-38',173,r'والآن~$(\forall x \in A)(\lexists![y \in S])\phi(x, y)$، لأن','Parentheses in the final proof close immediately after the unique-existence quantifier.',en=(172,173))
M('479-42',84,82,'The quantified set in the display is lowercase b.')
M('479-43',(39,40),r'$x \notin V_\alpha$.','The induction statement uses alpha, with no intervening deduction about the rank of x.')
C('479-44',r'إذا كان $x = \emptyset$، أو لم يكن','إذا لم يكن','The first recursive branch has no explicit empty-set disjunct.')
C('479-45',(34,36),r'$\gamma \in \alpha$، فإن~$V_\gamma \subseteq V_\beta$ بالفرض، ومن ثم','The successor proof attributes the inclusion to the hypothesis alone. No separate equality case occurs.',en=(31,33))
C('479-45',r'''وبأخذ
المقابل بالنقيض:''','وبالعكس:','The successor step is introduced by the word conversely, without the proposed logical clarification.',en=(60,61))
C('479-45','وبأخذ المقابل بالنقيض،','وبالعكس،','The limit step also uses conversely.',en=(66,67))
C('479-48',(10,11),r'''القول، كانت~$R$ المجموعة التي تحتوي جميع المجموعات التي لا يصدق عليها
أنها ليست أعضاء في نفسها، ولا تحتوي سواها. ولذلك فإننا، في تعريف~$R$، نكمّم على المجال''','Preserve the two successive negations in the Russell-set description, even though they cancel.')
C('479-49','في قبول','في رفض','The vicious-circle sentence uses rejection, contrary to its context.')
if __name__=='__main__':emit('479')

def U(k,sel,en,why,*args):
 if type(k)==int:k=f'480-{k:02d}'
 elif k[0] in 'il':k={'i':'481','l':'484'}[k[0]]+'-'+k[1:].zfill(2)
 f=p.H[k]['path'] if k in p.H else extra[k]
 old=cut(prior(f),sel)
 if len(args)==0:new=en
 elif len(args)==1:new=args[0]
 else:
  new=old
  for a,b in zip(args[::2],args[1::2]):
   assert a in new,(k,a,new)
   new=new.replace(a,b)
 M(k,sel,new,why,en) if new==en or ('$' in old) else C(k,sel,new,why,en)
def other(pr,n,f):
 k=str(pr)+'-'+str(n);extra[k]='content/'+f+'.tex';return k
U(1,(25,26),30,'Use the two model triples with R1 and R2 in the definition.',r'(R_{1,a})_{a \in G}','R_1',r'(R_{2,a})_{a \in G}','R_2')
U(1,(34,40),(39,45),'Restore agent set A and nested accessibility subscripts in both directions.',r'a \in G',r'a \in A','R_{1,a}','R_{1_a}','R_{2,a}','R_{2_a}')
U(2,(66,67),(67,68),'The modal-free convention is stated with a one-way conditional and no explicit bound on agents.',r'إذا لم تحتوِ !!a{formula}~$!A$ على~$\Knows_a$، قلنا إنها \emph{خالية من الجهة}.')
U(4,(33,34),(33,34),'The announced list proceeds from conditional directly to knowledge, without the later biconditional entry.',cut(prior(p.H['480-04']['path']),34))
U(5,17,18,'The unreduced model is written as a triple with R.',r'(R_a)_{a \in G}','R')
U(5,42,43,'The announced model uses the same triple convention with primed entries.',r"(R'_a)_{a \in G}","R'")
U(5,103,(105,106),'The first post-announcement example primes the world symbol.',"[w_1]","[w'_1]")
U(5,(114,124),(118,123),'The source identifies the two restricted models, then reuses the earlier knowledge statement and concludes with the nested negation at a primed world.',r'''\olref{fig:announcement-example}. في الواقع،
$\mModel M \mid p$ و$\mModel M \mid (p \land \lnot \Knows_b p)$ هما النموذج نفسه.
لكن، كما لاحظنا من قبل،~$\mSat{M \mid p}{\Knows_b p}[w'_1]$. ولذلك
$\mSat{M \mid (p \land \lnot \Knows_b p)}{\lnot (p \land \lnot \Knows_b p)}[w'_1]$،
فهذه !!a{formula} تصبح كاذبة بعد إعلانها.''')
U(other(480,'rel','applied-modal-logic/epistemic-logic/relational-models'),26,29,'The basic epistemic model definition also prints R in the tuple.',r'(R_a)_{a \in G}','R')
U(6,(98,100),(101,103),'The source takes the union over all naturals and writes R itself as power zero.',r',\ n \ge 1','','R^1','R^0')
U(8,(62,63),(68,70),'The quotation expresses the possibility in the past. Alternative histories enter the following explanation.',r'''دعاوى تجمع بين الزمن والجهة. فمثلًا، يمكن أن نرمز إلى «لن يقع~$p$،
لكن كان من الممكن أن يقع» بالصيغة~$\lnot \Ftemp p \land \Diamond \Ftemp p$. وتصدق''')
U(10,54,56,'The first consequence of deduction carries an arrow.',r'\lif',r'\to')
U(11,(89,91),(91,93),'Both verbal labels give A for B despite the direction of rewriting in the middle sentence.','$!B$ بدلا من $!A$','$!A$ بدلا من $!B$')
U(12,37,(42,43),'Restore the math boundaries around the axiom token in the axiom list.',r'~\Ax{K}',r'~$\Ax{K}$')
U(14,101,(102,104),'The claim concerns the smallest modal logic. Only the ensuing intersection ranges over normal logics.','جهوي نظامي','جهوي')
U(14,(108,110),(110,112),'The proof asserts nonemptiness of the intersection itself and ends with the all-formulas example.',r'''  $!A_n$. وهذا التقاطع غير خالٍ، لأن~$\Frm[L]$،
  وهي مجموعة جميع !!{formula}s، منطق جهوي من هذا القبيل.''')
def ax(n,f):return other(480,n,'normal-modal-logic/axioms-systems/'+f)
U(ax('logics','logics-proofs'),83,87,'Use the unadorned K in the membership conclusion.',r'\Ax{K}','K')
U(ax('proof','more-proofs-in-K'),85,85,'The final disjunction has B before A.')
U(ax('prov','provability-from-set'),(20,26),(20,23),'The definition simply quantifies over the list of premises. Omit the extra zero-premise interpretation.',r'''  وفقط إذا وجدت~$!B_1$، \dots،~$!B_n \in \Gamma$ بحيث
  $\Sigma \Proves !B_1 \lif (!B_2 \lif \cdots (!B_n \lif !A)
  \cdots)$.''')
U(16,(43,44),(45,46),'The induction step lists tautological and given instances only.',r'    $!B$ مثالا لقضية صادقة صدقا تحليليا أو مثالا لواحدة من')
syst=ax('distinct','systems-distinct')
U(syst,25,(26,27),'The KT argument writes D as a logic.',r'\Ax{D}',r'\Log{D}')
U(syst,64,66,'The two KTB nonderivability claims name logics 4 and 5.',r'\Ax',r'\Log')
U(syst,74,(76,77),'The exhibited failure uses the arrow token.',r'\lif',r'\to')
U(17,14,13,'The opening refers to a modal system without added normality or consistency qualifications.','جهوي نظامي متسق','جهوي')
for k,l,e,old in [(18,21,21,' متسقًا'),(21,18,18,' متسق'),(22,129,130,' متسقًا')]:
 U(k,l,e,'The '+{18:'definition of the canonical model',21:'frame correspondence theorem',22:'proposition on axiom five'}[k]+' presupposes normality alone.',old,'')
U(19,(105,107),(101,102),'The disjunction case stops after obtaining a contradiction. There is no separate converse.',r'      $\Sigma$-غير متسقة، وهو تناقض.}}{}')
U(19,130,122,'The negative supposition in this biconditional paragraph uses the conditional macro.',r'\liff',r'\lif')
U(19,(137,139),(127,128),'The proof goes directly from the symmetric case to its conclusion, omitting any proof that both formulas cannot be absent.',r'      $!A \notin \Gamma$.')
U(20,(25,27),(24,26),'The determination theorem states the equivalence without adding any assumption on the system.',cut(prior(p.H['480-20']['path']),27))
U(22,(181,185),(183,185),'No padding of empty lists is specified in the contradiction argument.',r'    افترض، طلبًا للتناقض، أن~$\Gamma$ غير متسقة. وعندئذ توجد')
U(22,191,(187,188),'The implication distributing possibility uses an arrow here.',r'\lif',r'\to')
U(23,42,(44,45),'Retain the repeated Sigma before the subscripted nonderivability symbol.',r'$\Proves/',r'$\Sigma \Proves/')
U(25,28,30,'At stage n the enumeration specifies length n exactly.','التي لا يتجاوز طولها','التي طولها')
U(26,51,50,'The defining clause uses whenever, although the next sentence describes a biconditional.','إذا وفقط إذا كان','متى كان')
U(27,(95,98),(94,97),'Both nested implications end with subscript n. The surrounding list still ends at k.','!B_k','!B_n')
U(27,111,109,'The displayed consequence of the box lemma here has a bare turnstile.',r'\Proves[\Sigma]',r'\Proves')
U(other(480,'truth','normal-modal-logic/completeness/truth-lemma'),25,24,'The truth lemma quantifies over formulas without a separate domain clause for Delta.',r'لكل~$\Delta \in W^\Sigma$ ولكل','لكل')
U(28,(12,16),(12,15),'The general claim about systems given by schemas has no effectiveness qualifications.',r'''تمنحنا خاصية النموذج المنتهي طريقة سهلة لإثبات أن نظم المنطق الجهوي
المعطاة بمخططات \emph{قابلة للقرار}؛ أي إن ثمة إجراء قابلًا للحساب يحدد هل
!!a{formula} ما !!{derivable} في النظام أم لا.''')
U(29,27,(26,28),'The proof enumerates models by world count without a universality restriction.','النماذج الكلية المنتهية','النماذج')
U(30,26,27,'The truth claim for the filtration is indexed by the world itself.','[{[w]}]','[w]')


def part(k,a,b=None):
 return cut(prior(p.H[f'480-{k:02d}']['path']),(a,b or a))
U(31,20,22,'The latter two worlds are named directly, without class brackets.',r'ثم بين~$[w_2]$ و$[w_5]$',r'ثم بين~$w_2$ و$w_5$')
U(32,(68,70),(70,71),'The second figure lacks a self-loop on w2 in the accepted source.',part(32,68)+'\n'+part(32,70))
U(33,(96,97),(98,99),'The coarsest filtration is introduced without an extra through-Gamma clause.',part(33,96)+'.')
U(33,(99,101),(101,103),'The theorem lists symmetry first, then transitivity and Euclideanness.',part(33,101)+'\n'+part(33,99,100))
U(33,(106,107),(108,111),'Move the exercise on symmetry to the beginning of the proof to match the order of the statements.',part(33,106)+'\n'+part(33,126,127)+'\n'+part(33,107))
U(33,(124,127),(125,126),'The exercise on Euclidean models now concludes the proof.',part(33,124,125))
U(33,110,114,'No extra membership assumption precedes the box argument.',r'لتكن~$\Box !A \in \Gamma$، وافترض','افترض')
U(33,(115,116),(118,119),'No extra membership assumption precedes the diamond argument.',r'''لتكن
      $\Diamond !A \in \Gamma$، وافترض''','افترض')
U(33,121,123,'The diamond modifier belongs outside the numbered axiom in this expression.',r'\Ax{4_\Diamond}',r'$\Ax{4}_\Diamond$')
U(35,99,103,'The valuation ranges over naturals including zero.',r'\PosInt',r'\Nat')
U(38,(170,172),(173,175),'The two binary-string valuations do not carry intersections with W.',r'\cap W','')
U(39,(33,36),(35,38),'Only definability by modal formulas is stated here. Finiteness and explicit availability of the defining family were added.',r'''النفاذ من النوع المطلوب. ويمكننا ذلك متى كانت الأطر التي تعنينا
قابلة للتعريف بال!!{formula}s الجهوية (كأن نختبر صلاحية~\Ax{T}
و\Ax{4} على الإطار).''')
U(40,(56,57),(61,63),'The size bound is said to depend only on the formula. Effective computability is a stronger condition.',r'''قابلًا للحساب فعليًا
من''',r'''متوقفًا فقط
على''')
U(41,69,(75,77),'The restatement describes every part as infinite.',r'الأقسام التي يضم كل واحد منها عددًا لا نهائيًا من')
U(41,(79,82),(87,90),'Start without accessibility. Reproduce the existential world and the second boxed expression in the equivalence.',r'''ولنر كيف تجري الفكرة، تخيّل أولًا أنه لا توجد علاقة نفاذ.
يتحقق~$\mSat{M}{\Box !B}[w]$ إذا وفقط إذا تحقق، لبعض
$v \in W$، الشرط~$\mSat{M}{\Box !B}[v]$، وكذلك الحال في~$\mModel{M^*}$ مع
استعمال~$[w]$ و$[v]$. وكفكرة أولى، لنقل إن عالمين~$u$''')
U(41,89,97,'The valuation in this membership clause lacks the argument p.',r'V^*(p)','V^*')
U(45,41,42,'The first boxed satisfaction claim omits its world argument.',r'[w]','')
U(46,(52,53),(53,54),'The chain formulas have no lower bound on n at introduction.',r'''إذا كانت~$R = \Assign{Q}{M}$ متعدية ومعكوسة حسنة التأسيس. ولتكن
$!A_n$ ال!!{formula}''')
U(46,60,61,'The compactness set starts with the subscript-one chain formula.')
U(46,(62,68),(63,65),'Pick the largest occurring subscript and assign i to each constant as in the source. The source omits both a fallback k and defaults for unused constants.',r'''كل مجموعة جزئية منتهية من~$\Gamma$ قابلة للتحقيق: ليكن~$k$ أكبر عدد
تكون معه~$!A_k$ في المجموعة الجزئية، ولتكن
$\Domain{M_k} = \{1, \dots, k\}$، و$\Assign{a_i}{M_k} = i$،
و$\Assign{Q}{M_k} = <$. ولما كانت~$<$ على~$\{1, \dots, k\}$''')
U(46,70,67,'The construction explicitly quantifies over indices up to k.',r'$!A_i \in \Delta$',r'$i \le k$')
U(47,28,30,'The reflexivity example switches to a formula variable.',r'\Box p \lif p',r'\Box !A \lif !A')
U(48,92,95,'The singleton counterexample gives no explicit accessibility relation.',r'، و$R = \emptyset$،','')
U(49,102,(106,107),'Restore only the two directional accessibility assertions, which need not exhaust the relation.',r'  ويرتبط العالمان~$u$ و$v$ بالعلاقة~$R$، أي إن~$Ruv$ و$Rvu$ معًا. وافترض أنه لكل~$p$:')
U(50,(25,29),(27,28),'No freshness convention appears between the introduction and the clauses.',part(50,29))
U(50,31,30,'The truth clause for standard translation has falsity on the input side.')
U(51,(93,94),(91,92),'The proof quantifies over structures M prime without explicit expansion, domain and relation data.',r"  $\mModel{M'}$ بحيث~$\Assign{P_i}{M'} \subseteq W$ لكل")
U(52,106,102,'The definition names the sole binary predicate P, although the preceding translation used Q.','$Q$','$P$')
U(52,109,105,'Use the same P in the stipulated interpretation.',r'\Assign{Q}',r'\Assign{P}')
U(53,137,(133,134),'The satisfaction expression ends before any assignment argument.',r'}[s]$',r'}$')
U(58,(269,271),(269,270),'There is no exchange between the box-five inference and left negation.',part(58,269))
U(59,(299,300),297,'Neither a restriction to variables nor an explicit generality claim accompanies the cut example.',r'من دون~\Cut. وإليك !!a{derivation} تستعمل~\Cut:')
U(62,(86,87),(85,86),'The first negation step in the Dual proof has a right label.')
U(63,(103,104),(102,103),'The second corresponding negation step is also labeled right.')
U(64,71,(68,69),'The countermodel components are set-braced.',r"\tuple{W', R', V'}",r"\{W', R', V'\}")
U(65,(52,56),(60,65),'Remove the new S5 qualification, the restriction to necessity statements and the additional date linking accessibility to a later generalization.',r'، عن توسيع للمنطق~$\Log{S5}$','','عبارة الضرورة','عبارة','وفي تعميمه سنة~1963 افترض','لذلك افترض')
U(66,24,(25,26),'The two premises share the membership predicate. Do not supply a separate membership for the first.',r'!A \in \Log L','!A')
U(69,(88,90),89,'The first iterated substitution places the antecedent outside the substitution.',r'    \Diamond(p_2 \lif p_3) & \Subst{\lif \Box(\Diamond(p_2 \lif p_3) \land p_2)}{\lnot\Box p_1}{p_2}, \text{ أي}\\')
U(69,(95,96),94,'The reverse iteration starts substitution at the boxed consequent.',r'    p_1 & \lif \Subst{\Box(p_1 \land \lnot\Box p_1)}{\Diamond(p_2 \lif p_3)}{p_1}, \text{ أي}\\')
U(70,(72,74),(72,73),'The negation calculation ends by citing propositional satisfaction.',r'\mSat{M}{}[w]',r'\pSat{v}{}')
U(71,125,124,'The biconditional case opens its display with a conditional.')
U(72,98,92,'The negated satisfaction of the box expression is written without a world.',r'[w]','')

U(73,48,(50,51),'The introductory true conjunction lacks its prefix.',r'[\sigma]','')
U(73,50,52,'The printed first alternative after a true disjunction has a false sign.',r'{\True}{!B}',r'{\False}{!B}')
U(73,(51,58),(53,61),'Keep the bare signed modal symbols both on the parent and on the child prefixes. This passage does not give scopes for those symbols.',r''' \iftag{prvBox} {$\sFmla{\False}{\Box}[\sigma]$}
{$\sFmla{\True}{\Diamond}[\sigma]$}، فإنه يحتوي أيضًا
\iftag{prvBox} {$\sFmla{\False}{\Box}[\sigma.n]$}
{$\sFmla{\True}{\Diamond}[\sigma.n]$} لعدد~$n$ واحد على الأقل. وكلما احتوى
\iftag{prvBox} {$\sFmla{\True}{\Box}[\sigma]$}
{$\sFmla{\False}{\Diamond}[\sigma]$}، فإنه يحتوي أيضًا
\iftag{prvBox} {$\sFmla{\True}{\Box}[\sigma.n]$}
{$\sFmla{\False}{\Diamond}[\sigma.n]$} لكل~$n$ تكون فيه $\sigma.n$''')
U(73,63,65,'All branches are described as complete. No alternative of a closed branch is stated.','إما مغلقًا وإما تامًا','تامًا')
U(74,(76,84),(79,80),'Repeat the procedure and conclude that every branch is closed, as printed. The termination argument via modal depth was added in translation.','  كل واحد منها وكررها. لكن بحكم البناء، كل فرع مغلق.')
U(74,90,85,'The completeness theorem gives no finiteness restriction on the initial set.',r'إذا كانت $\Gamma$ منتهية ولم يكن لها',r'إذا لم يكن لـ$\Gamma$')
U(74,(95,96),(89,90),'Use the proposition immediately and take every branch to be complete, with no preliminary empty-set case.',r'بحسب القضية، لـ$\Gamma$ !!a{tableau} كل فرع فيه تام. ولأنه لا')
U(74,(99,102),(92,95),'No extra justification of nonempty prefix sets occurs before the model definition.',part(74,99))
for k,l,e,w in [(75,150,146,'false conjunction'),(76,164,162,'false disjunction'),(77,178,178,'false conditional')]:
 U(k,(l-1,l),(e-1,e),'The second satisfaction assertion in the '+w+' case repeats B.',r'{!C}',r'{!B}')
U(78,(210,213),213,'The argument ends with inclusion and satisfaction. It does not specify a prefix interpretation by the identity.',r'ولأن~$\Gamma \subseteq \Delta$، فإن $\mSat{M(\Delta)}{\Gamma}$.')
U(81,78,76,'The box construction explicitly calls the tableau closed.','الجدول الدلالي التام','الجدول الدلالي المغلق')
U(82,(206,207),(205,206),'The later diamond construction calls the tableau closed, describes a true signed formula and names the true rule. The proof diagram remains as printed.',r'\False',r'\True','الجدول الدلالي التام','الجدول الدلالي المغلق')
U(83,286,285,'The accompanying prose gives q the prefix 1.1.',r'[1.2]',r'[1.1]')
U(84,(161,162),(161,162),'The statement equates derivability of axiom five with the following conditional.',r'''  نعطي جدولًا دلاليًا مغلقًا يبيّن أن $\Log{S5} \Proves \Ax{5}$، أي
  $\Box!A \lif \Box\Diamond!A$.''')
U(85,(15,18),(14,18),'Remove the additional global assumption of prefix closure in the extended-rules proof.',part(85,15))
U(85,201,198,'The child digit is appended after application of f.',r'f(\sigma.n)]',r'f(\sigma).n]')
U(85,207,204,'The resulting formula in this passage carries a true box.',r'\False}{\Diamond',r'\True}{\Box')
U(86,(18,19),19,'The literal parenthesis denies truth at other worlds. The added rule-scope explanation softens that claim.',r'كان~$!A$ و$!B$ صادقين عند~$\sigma$ (وليس عند أي عالم آخر). ونجمع القواعد')
U(87,(197,199),(201,203),'Use the printed true-negation rule label in the diamond-only branch.')
U(88,228,231,'The box-only example labels this step with the true box rule.')
U(89,(48,50),(49,50),'The interpretation condition ends with the relation between images. No closure property is defined.',part(89,48))
U(89,(85,86),86,'Soundness is stated without a prefix closure antecedent.',r'  إذا كان لـ$\Gamma$ !!{tableau} مغلق، فإن $\Gamma$ غير قابلة للإرضاء.')
U(89,(95,98),(92,95),'The proof moves directly to the preservation claim. The argument excluding previously used descendants is absent.','')
U(89,122,(119,120),'Retain the source tag preceding the first group of single-premise rules.',r'\tagfalse{prvDiamond}'+'\n'+part(89,122))
U(90,143,141,'The false disjunction exercise is unprefixed.',r'[\sigma]','')
for k,l,e in [(91,170,168),(92,193,192)]:
 U(k,l,e,'The new formula at the fresh prefix in the '+('false-box' if k==91 else 'true-diamond')+' rule is designated A.',r'{!B}',r'{!A}')
U(94,261,261,'The closing line prints the derivability symbol even in the soundness corollary.',r'\Entails',r'\Proves')
if __name__=='__main__':emit('480')

U('i4',31,33,'The failed entailment uses the material conditional in its negated premise.')
U('i5',17,(18,19),'The explanatory prose says light the match here. The later quotation still says strike.','لو حككته','لو أشعلته')
U('i6',(25,27),(27,30),'Both nearest-world descriptions repeat light the match.','أحك','أشعل')
U('i7',30,30,'The system in the model description is an unindexed O.','O_w','O')
U('i7',(58,61),(58,61),'The two subsequent satisfaction expressions use M, although the example initially calls the model M1.','{M_1}','{M}')
U('i11',75,(76,78),'Explicitly identify the formulas whose definition is extended as modal.','تعريف الإرضاء','تعريف إرضاء ال!!{formula}s الموجّهية')
U('i12',(98,99),(101,103),'The printed universal claim covers every sphere contained in S and singles out the innermost without an existence condition.',r'يتحقق أيضًا لكل كرة تحتويها~$S$، ومن ثم لأعمق كرة على وجه الخصوص.')
U('i13',(54,55),(59,61),'Keep the slashed satisfaction symbol and the wording that it is true at all the worlds.',r'''  $S' = \{w, w_1\}$، وتصدق~$\mSat/{M}{q \lif r}$ عند جميع العوالم
  فيها، ولذلك~$\mSat{M}{q \cif r}[w]$.''')
U('i17',55,59,'The BHK explanation repeats the first conjunct.','!A_2','!A_1')
U(other(481,'prop','intuitionistic-logic/semantics/propositions'),19,(19,20),'The printed typing statement names the proposition itself as the function.',r'(!A \mapsto \Prop{M}{!A})',r'\Prop{M}{!A}')
U('i19',(34,39),(33,37),'The first item starts with satisfaction of the whole set and infers satisfaction at w. The second item merely invokes the first.',r'''  \item افترض~$\mSat{M}{\Gamma}$. ولما كان~$\Gamma \Entails !A$، نعلم
    أنه إذا كان~$\mSat{M}{\Gamma}[w]$، كان~$\mSat{M}{!A}[w]$.
    ولما كان~$\mSat{M}{\Gamma}[u]$ لكل~$u \in W$،
    كان~$\mSat{M}{\Gamma}[w]$. ومن ثم~$\mSat{M}{!A}[w]$.
  \item ينتج مباشرةً من~\olref{prop:sat-entails1}.''')
U('i20',(32,35),(33,35),'The source calls X a topology once it carries open sets. Do not substitute the standard correction to topological space.',r'''قد نكتب~$X$ للدلالة على طوبولوجيا إذا أمكن استنتاج مجموعة المجموعات
المفتوحة من السياق. ولاحظ مع ذلك أن~$X$ لا يمكن أن تُسمّى طوبولوجيا
إلا بعد تزويدها بمجموعات مفتوحة.''')
U('i20',75,77,'The relation between the extensions in the question uses the subset symbol without a bar.',r'\subseteq',r'\subset')
U('i20',90,(92,93),'The intersection condition also uses the subset symbol without a bar.',r'\subseteq',r'\subset')
U('i22',64,(62,63),'The induction is explicitly said to be on sigma.',r"$R\sigma\sigma'$ بالاستقراء في~$\sigma$.")
U('i22',62,(61,62),'The induction parameter now follows the relation, so the first clause introduces only the resulting inclusion.','نحصل بالاستقراء على','نحصل على')
U('i23',(20,21),20,'The abbreviated theorem identifies a finite countermodel through its satisfaction clause.',r"  إذا كان~$\Entails/ !A$، وُجد نموذج منته~$\mSat/{M'}{!A}$.")
U('i23',(25,118),(24,36),'Restore the short construction with P and sets of true variables ordered by inclusion. The proof by filtration through all subformulas, its size estimate and the worked conditional and negation cases are absent.',r'''  افترض أن~$\mModel{M}=\tuple{W,R,V}$ يحقق~$\mSat/{M}{!A}$، وأن~$P$
  مجموعة ال!!{propositional variable}s الواردة في~$!A$.
  عرّف~$\mModel{M'}=\tuple{W',R',V'}$ بجعل~$W' = \Setabs{[w]}{w \in W}$،
  حيث~$[w] = \Setabs{p \in P}{w \in V(p)}$، ولتكن~$R'$ علاقة الاحتواء،
  و$V'(p)=\Setabs{[w]}{p \in [w]}$. ومن الواضح أن~$W'$ مجموعة منتهية
  وأن~$\mModel{M'}$ هو !!a{relational model}.

  يمكن أن نبيّن، بالاستقراء في~$!A$، أن
  \[
    \mSat{M}{!A}[w] \text{ إذا وفقط إذا } \mSat{M'}{!A}[{[w]}]
  \]
  لكل ال!!{formula}s~$!A$ التي لا تشتمل إلا على !!{propositional variable}s
  من~$P$. ونترك ذلك تمرينًا للقارئ.''')
U('i23',(122,125),(40,42),'Restore the exercise asking readers to prove the equivalence for all formulas over P, with the original world notation.',r'''أكمل برهان~\olref[int][sc][dec]{thm:decidability} بإثبات أن
$\mSat{M,w}{!A}$ إذا وفقط إذا كان~$\mSat{M',[w]}{!A}$، لكل ال!!{formula}s~$!A$
التي لا تشتمل إلا على متغيرات قضوية من~$P$.''')
U('i23',(129,131),(45,46),'End with the decidability consequence. No explicit size bound is claimed.',r'$\Entails !A$.')
U('i25',(85,86),(82,83),'The induction step is introduced only for positive n.',r'''  $\Gamma \Proves/ !A$. إذا كان~$n>0$، فعلينا أن نثبت أنه إذا كان
  $\Gamma_n \Proves/ !A$، كان~$\Gamma_{n+1} \Proves/ !A$. وإذا لم تكن''')
U('i25',100,(95,96),'Reinstate the equality with the next indexed set in the second deduction.',r'$\Gamma_n',r'$\Gamma_{n+1}=\Gamma_n')
U('i26',(128,135),(122,125),'Restore the informal decrease in the number of eligible disjunctions. The proof by finitely many lesser indices is a later replacement.',r'''  $!B_j\notin\Gamma_n$ و$!C_j\notin\Gamma_n$. وفي كل مرحلة ينقص عدد
  الفصول~$!B_i\lor !C_i$ التي تحقق الشرطين بمقدار واحد على الأقل (إذ
  نضيف في كل مرحلة إما~$!B_i$ وإما~$!C_i$)، ولذلك سنجد في مرحلة
  ما~$m$ أن~$j=i(m)$. ولكن عندئذ إما''')
U('i27',32,(32,34),'The base case is followed by the assertion for shorter derivations, without an explicit instruction to assume it.','فافترض أن الدعوى تصح','فتصح الدعوى')
U('i28',37,39,'The stated goal uses A and B although the final conjunction uses B and C.',r'!B \land !C',r'!A \land !B')
U('i29',87,85,'The second set is joined directly to C without singleton braces.',r'\{!C\}','!C')
U('i30',39,(40,41),'Retain the original comparison to modal tableaux.','الحدسية','الموجّهية')
U('i31',(31,34),(31,34),'The two closing justifications cite step four.')
U('i33',88,90,'The rule label puts the connective first.',r'{\True}{\lif}',r'{\lif}{\True}')
for l,e,kind in [(90,92,'extension'),(95,97,'current prefix')]:
 U('i33',l,(e,e+1),'In the '+kind+' description the two branches are printed with true A and false B.',r'{\False}{!A}',r'{\True}{!A}',r'{\True}{!B}',r'{\False}{!B}')
U('i33',98,100,'The other conditional rule label also puts its connective first.',r'{\False}{\lif}',r'{\lif}{\False}')
U('i34',30,31,'The strategy is described as applying to the modal case.','الحالة الحدسية','الحالة الموجّهية')
U('i35',(40,41),(40,41),'The prefix interpretation imposes the relational condition on immediate successors only.',r'  $Rf(\sigma)f(\sigma.n)$ كلما كانت~$\sigma$ و$\sigma.n$ كلتاهما في~$P$.')
U('i36',(52,54),(52,54),'The text infers accessibility for the listed longer prefixes via reflexivity and transitivity.',r'''لاحظ أنه لما كانت~$R$ انعكاسية ومتعدية، وكانت~$\sigma.{*}$ تدل على
$\sigma$ و$\sigma.n_1$ و$\sigma.n_1.n_2$، \dots، كان لدينا أيضًا
$Rf(\sigma)f(\sigma.{*})$.''')
U('i37',75,75,'The signed false-constant expression has no explicit prefix.',r'[\sigma]','')
U('i37',(77,83),(77,82),'Keep the broken transition into the conditional, the missing second f in the accessibility claim and the repeated parent world. No new signed pair is supplied.',r'''  كذلك لا يمكن أن يوجد نموذج~$\mModel{M}$ وتفسير~$f$ لـ$P(\Gamma)$ بحيث
  يجتمع كلا الأمرين: إذا كان~$\mSat{M}{!A}[f(\sigma)]$، فبموجب
  \olref[sem][rel]{prop:true-monotonic}، ولأن~$Rf(\sigma)(\sigma.{*})$،
  يكون~$\mSat{M}{!A}[f(\sigma)]$. فلا يمكن أن يجتمع
  $\mSat{M}{!A}[f(\sigma)]$ و$\mSat/{M}{!A}[f(\sigma.{*})]$.''')
U('i37',88,87,'The soundness theorem has no premise imposing closure on prefixes.',r'  إذا كان لـ$\Gamma$')
U('i37',(98,104),(93,95),'The proof moves straight to the preservation claim without a prefix-closure invariant.','')
U('i38',147,141,'The false disjunction exercise omits the prefix.',r'[\sigma]','')
U('i39',(158,159),(151,152),'The target here is a single false conditional at the fresh prefix.',r'  $\Gamma \cup \{\sFmla{\False}{!B \lif !C}[\sigma.n]\}$ قابلة للإرضاء. ولأجل ذلك نعرّف')
U('i40',(166,171),(159,160),'The proof infers interpretation from the one new edge immediately. It adds no ancestor, freshness or reflexivity cases.',r"  $Rf'(\sigma)f'(\sigma.n)$. ومن ثم تكون~$f'$ تفسيرًا لـ")
U('i40',(177,178),164,'The conclusion repeats the single false conditional.',r'  $\Gamma \cup \{\sFmla{\False}{!B \lif !C}[\sigma.n]\}$.')
U('i40',180,166,'The next section concerns two premises in the wording of the source.','الشعبتين','المقدمتين')
U('i41',217,203,'The single-prefix closure justification has no original counterpart.',r'  بالنسبة إلى~$f$.')
U('i41',220,205,'Restore the syntactic turnstile in the closing soundness claim.',r'\Entails',r'\Proves')

U('i42',100,99,'The converse in the infinite-valued Gödel discussion is unqualified.','والواقع أن العكس يصح أيضًا.')
U('i43',(17,20),(18,21),'Neither denominator has a positive lower bound in the definitions. The finite list uses an inclusive upper bound for n.',r'm>0 \text{ و } ','',r'، لكل عدد طبيعي~$m\ge2$،','','n<m',r'n\le m')
def item(k,a,e):
 s=cut(prior(p.H['481-'+str(k)]['path']),a)
 desc={44:'infinite-valued Łukasiewicz',54:'strong Kleene',55:'weak Kleene',58:'three-valued Łukasiewicz',60:'logic of paradox'}[k]
 U('i'+str(k),a,(e,e+1),'The '+desc+' matrix names the standard propositional language, without introducing a constant-free fragment.',r'الجزء الخالي من الثوابت~$\Lang L_0^{-}$ من لغة القضايا القياسية، بروابطه',r'لغة القضايا القياسية~$\Lang L_0$ بروابطها')
item(44,20,21)
U('i45',98,96,'The converse for infinite-valued Łukasiewicz logic also has no finiteness restriction.','والواقع أن العكس يصح أيضًا.')
U('i46',20,22,'Use subscript n on both sides of the initial sequent.')
U('i47',30,(31,32),'The second valuation term lacks v.',r'v(!A) = \False',r'(!A) = \False')
U('i48',21,21,'The definition uses subscript one even when speaking of each sequence.',r'\Gamma_i',r'\Gamma_1')
U('i49',(46,47),(47,48),'The theorem definition does not require that A occur alone or that remaining positions be empty.',r'  تحتوي~$!A$ في كل موضع يقابل قيمة صدق مميّزة في~$\Log{L}$. ونكتب')
U('i49',63,61,'The printed nonderivability sign omits the logic subscript.',r'[\Log{L}]','')
U('i51',(61,63),(62,64),'The general inventory contains no definition of a constant-free sublanguage.','')
U('i52',(36,38),(36,38),'The valuation condition is written for p without specifying the fragment or quantifying over all variables in the formula.',r'  $\pAssign v(p) \in \{\True,\False\}$، يكون')
U('i52',(73,77),(72,75),'Reinstate unrestricted inclusion of consequence relations and the corollary about every tautology.',r'''  $\True \in V^+$ و$\False \notin V^+$، كان
  $ {\Entails[\Log L]} \subseteq {\Entails[\LogCL]}$، أي إذا كان
  $\Gamma \Entails[\Log L] !B$، كان~$\Gamma \Entails[\LogCL] !B$.
  وبخاصة، كل تحصيل في~$\Log L$ تحصيل كلاسيكي أيضًا.''')
U('i53',(89,90),(86,87),'The proof combines valuation and entailment symbols, even though semantic satisfaction would be expected.',r'''  $\False \notin V^+$، فهذا يعني أن~$\pAssign v \Entails[\Log L] \Gamma$
  و$\pAssign v \Entails/[\Log L] !B$؛ أي''')
item(54,(41,43),48)
item(55,(86,87),92)
U('i57',52,55,'The indeterminate argument is printed second on both occurrences.')
item(58,75,80)
U('i59',233,(236,237),'The source gives the modal example the indeterminate value. The correction to falsity is unmerged.',r'\False',r'\Undef')
item(60,(20,22),22)
U('i61',(33,34),(33,34),'The second matrix explicitly lists the four usual connectives in addition to unary plus.',r'''  \item لغة القضايا القياسية~$\Lang L_0$ بروابطها
  $\lnot$ و$\land$ و$\lor$ و$\lif$ والرابط ذي الموضع الواحد~$+$.''')
def val(k,a,e,why,rep=False):
 s=cut(prior(p.H['481-'+str(k)]['path']),a)
 if rep:s=s.replace(r'v[\LogKs](!C)',r'v[\LogKs](!B)')
 t=re.sub(r"(\\pValue\s*(?:v|\{v'\}))(\[\\Log(?:CL|Ks)\])(\([^\n$]*?\)(?= =))",r'\1\3\2',s)
 U('i'+str(k),a,e,why,t)
val(62,(62,64),(62,64),'The two evaluation expressions in the initial claim have trailing logic qualifiers.')
val(62,(82,85),(81,84),'Match all four trailing logic qualifiers in the induction statement.')
U('i62',(88,95),(87,89),'The induction basis asserts equality for a propositional variable directly. The separate false and true proofs are absent.',r'''    \olref[syn][val]{defn:pValue}،
    $\pValue v(!A)[\LogKs] = \pAssign v(p) = \pValue {v'}(!A)[\LogCL]$،
    وهذا يستلزم (أ) و(ب) معًا.''')
val(62,(100,109),(94,101),'Place the logic qualifier after the evaluated formula throughout the negation case.')
val(63,(114,120),(106,111),'In the false conjunction case the strong Kleene premise repeats B, and logic qualifiers follow the evaluated formulas.',True)
val(63,(121,127),(112,117),'In the true conjunction case the strong Kleene premise likewise repeats B, while the classical conclusion keeps both variables.',True)
U('i65',(174,175),(164,165),'The R-Mingle matrix explicitly includes the falsity constant in the standard language.',r'''    \item لغة القضايا القياسية~$\Lang L_0$ بروابطها
    $\lfalse$ و$\lnot$ و$\land$ و$\lor$ و$\lif$.''')
if __name__=='__main__':emit('481')
