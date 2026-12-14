# SPDX-License-Identifier: MIT
"""Narrow Persian splices identified by dated leads, after checking recorded exceptions."""
from edit_text import *
def put(n,f,i,j,u,v,s,r,t='unrecorded qualification'):
 replace('hist-'+str(n),f,i,j,u,v,s,r,t)
put(3,'sets-functions-relations/sets/basics',72,75,75,78,r'''عددی را \emph{کامل} می‌نامیم اگر و تنها اگر با مجموع مقسوم‌علیه‌های
سره‌ی خود برابر باشد (یعنی عددهایی که آن را بدون باقی‌مانده تقسیم می‌کنند
اما با خود آن عدد برابر نیستند). برای نمونه، $6$ کامل است زیرا
مقسوم‌علیه‌های سره‌ی آن $1$، $2$ و~$3$ هستند و $6 = 1 + 2 + 3$.''','The independent positive-integer and positive-divisor restrictions in REV-A-0005-PERFECT-DOMAIN have no basis in the opening definition. Keep the subsequent explicit restriction to positive integers below ten.')
put(9,'sets-functions-relations/size-of-sets/enumerability',94,94,93,94,r'''بیایید نشان دهیم که تعریف صوری و تعریف غیرصوریِ''','The English comparison of the formal definition with a list has no nonempty premise. The separate surjection proposal is in the non-enumerability section.')
put(547,'second-order-logic/metatheory/loewenheim-skolem',14,14,14,15,r'''قضیه‌ی (نزولیِ) لوونهایم--اسکولم می‌گوید هر مجموعه از جمله‌ها که''','The presentation here requires an infinite model but says nothing about vocabulary size. PR 478 qualifies a different statement in another section.')
put(738,'intuitionistic-logic/semantics/topological-semantics',52,53,53,55,r'''  در اینجا~$\Interior{V}$ تابعی است که مجموعه‌ی $V \subseteq X$ را به \emph{درون} آن،
  یعنی اجتماع همه‌ی مجموعه‌های بازی که در آن قرار دارند، می‌نگارد. به بیان دیگر،''','The earlier revision replaced the function by its value. Restore the English description of the mapping and leave the display intact.','different mathematical description')
put(772,'counterfactuals/minimal-change-semantics/introduction',45,45,49,50,r'''می‌کشیم. جهان‌های میان دو کره به یک اندازه به جهان مرکزی نزدیک‌اند؛''','The stated comparison uses two spheres and has no adjacency condition. The proposal on existence of a smallest sphere occurs later.')
put(783,'set-theory/story/cumulative-approach',62,65,64,66,r'''اما این روایت \emph{فقط} خوش‌ساخت نیست. دلیل خوبی داریم که
باور کنیم هر نظریه‌ی مجموعه‌هایی که بر پایه‌ی این روایت بنا شود
\emph{سازگار} خواهد بود.
توضیح چنین است.''','The English suggests consistency for any theory based on this conception. Limiting the claim to the Russell paradox and adding a qualification about formal proofs changed that claim.','different claim')
f='set-theory/spine/recursion'
put(792,f,77,79,65,65,r'''$f_{\ordsucc{\alpha}}(\alpha)$
تعریف کنید.
اکنون:''','The recursion proof proceeds immediately from the ordinal approximation to the calculation. No default value on nonordinals is given here.','unrecorded extension')
put('792b',f,95,96,79,81,r'''مجموعه‌ی همه‌ی اردینال‌ها می‌بود و این با پارادوکس
بورالی--فورتی''','The domain itself would be the set of ordinals. The extra use of Separation came from the removed nonordinal default.','substituted proof')
put(429,'computability/computability-theory/normal-form',27,27,30,31,r'''با خاصیت زیر وجود دارند: اگر~$f$ هر تابع محاسبه‌پذیر جزئی باشد، آنگاه''','The earlier review imposes a unary restriction in the theorem. The separate tuple-coding suggestion concerns the later definition of the computation predicate.')
put(435,'computability/computability-theory/ce-closed-cup-cap',27,30,25,28,'','An independent argument for empty operands and an assumption on both enumerations had been inserted before the first proof. The separate observation about an empty intersection later in this section stays.','inserted proof case')
f='incompleteness/introduction/definitions'
put('h210',f,110,110,116,117,r'''جمله‌های~$!Q_1, \dots, !Q_8$ اصول موضوعه‌ی~$\Th{Q}$ هستند؛''','The revised English identifies the sentences individually as axioms. The braces belong to the premise set of the following entailment only.','different formula')
put(479,f,297,300,308,310,r'''نتایج محاسبات ابتدایی را بازنمایی کند. پس هر نظریه‌ای که نامزد نظریه‌ای
برای «تمام ریاضیات» باشد، مشمول قضایای ناتمامیت خواهد بود.''','The conclusion covers the incompleteness theorems together. The added consistency and axiomatization hypotheses followed by a separate reservation for the second theorem have no recorded counterpart here.','different scope')
f='lambda-calculus/lambda-definability/fixpoints'
put(603,f,37,40,37,40,'\n'.join((E/'content'/f).with_suffix('.tex').read_text().splitlines()[36:40]),'The earlier local correction extended the outer abstraction over the second line. Match the closing bracket after the numeral on the first line, leaving the nested abstraction untouched.','different formula')
put(802,'set-theory/choice/hartogs',87,88,80,81,r'''نامتناهی باشند، آن‌گاه $\cardeq{\cardeq{A \disjointsum B}{A \times
B}}{M}$، که در آن $M$ بزرگ‌ترِ $A$ و $B$ است''','The English display nests two equinumerosity commands as a chain. The replacement by two separate equalities with the maximum changes the formula.','different formula')
f='normal-modal-logic/completeness/introduction'
put(660,f,39,40,42,43,r'''بنا بر صحت هیچ مدلی برای~$!A$ وجود ندارد که
$\Sigma$ در آن صادق باشد. اکنون توجه کنید''','The parenthetical clause names truth of the axiom set. Separate quantification over every instance and every world was introduced by a local revision.','unrecorded strengthening')
put(661,f,50,51,52,54,r'''تک‌جهانی برای صادق‌کردن~$!A$ کافی نیست؛ مدل باید چندین جهان
و یک رابطه‌ی دسترسی داشته باشد. مجموعه‌ی~$\Sigma$-سازگار کاملِ شامل~$!A$ همچنین''','The paragraph requires several worlds. The proposed change to which modal formulas the set may contain does not make this earlier requirement optional.','different scope')
put(732,'intuitionistic-logic/introduction/bhk-interpretation',111,113,118,119,r'''برای آن‌ها در دست داریم (مثلاً حدس گلدباخ \OLPLatinParen{Goldbach}). بااین‌حال، خود قانون طرد شق ثالث را نیز نمی‌توان رد''','The Goldbach example is followed by double negation. The intervening evaluation of the argument and promise of a semantic proof were additional commentary.','inserted explanation')
put(455,'turing-machines/machines-computations/variants',75,82,69,73,'','Between equivalence and the statement that details are omitted, the earlier revision imposed a new agreement convention on halting branches and supplied a breadth-first simulation. The recorded end-marker edit earlier in this section is unrelated.','inserted proof and convention')
put('163','proof-theory/sequent-calculus/rules-mG3i',82,83,82,83,r'''$\lfalse,\Gamma\Sequent\Delta$
است.}''','The restriction to an empty succedent for left negation in the multiple-conclusion system conflicts with the PR treatment that omits this rule. BN-SRC-660 concerns a different table. Keep the independently proposed system names and table label.','unrecorded restriction')
f='incompleteness/arithmetization-syntax/proofs-in-lk'
put(488,f,79,79,79,80,r'''  عدد گودلِ سکوئنت آغازین برابر''','The English names the initial sequent. The historical revision deliberately substituted its one-node derivation as the object being encoded.','different mathematical object')
put('488b',f,83,83,82,84,r'''  (مؤلفه‌ی $1$ نشان می‌دهد که~$\LeftR{\land}$ یک مقدمه دارد،''','The annotation on the encoded subderivation after the number of premises is absent in the explanation of the tuple. The tuple itself remains intact.','added explanation')
def extra():
 f='normal-modal-logic/completeness/introduction'
 put('modal-premise',f,42,42,44,45,r'''(به یاد آورید~$\Sigma \Proves/[\Sigma] \lnot !A$ و''','The parenthetical equivalence starts from the explicit premise set as well as the subscript on the turnstile. The local version silently dropped the former.','different formula')
 f='lambda-calculus/lambda-definability/fixpoints'
 put('combinator',f,166,168,164,165,r'''$Y_C g \bred g(Y_C g)$ برقرار نیست. فرض کنید~$V$
ترم
$\lambd[x][g(xx)]$ باشد؛ پس~$Y_C \ident \lambd[g][VV]$. آنگاه''','Keep the proposed historical attribution. The accepted text defines the combinator without application to g here and makes no separate assertion about a single step.','different formula and added conclusion')
 f='incompleteness/arithmetization-syntax/proofs-in-lk'
 old=(B/'content'/f).with_suffix('.tex').read_text().splitlines()
 for i,j,u,v,r in [(182,182,165,165,'The conclusion of the right conjunction inference reads the end sequent of p.'),(185,186,168,169,'Both premise tests apply the same end-sequent map to the two subsidiary proofs.'),(207,207,192,192,'The existential conclusion uses the unabbreviated function name.'),(212,212,197,197,'The unique immediate premise also uses the full function name.'),(225,225,210,210,'The initial case passes the named end sequent to the initial-sequent test.'),(283,285,268,271,'The computability argument introduces the left and right components with the full end-sequent command.'),(287,288,273,274,'Both the singleton test and its projection use the long name on the right component.'),(295,296,281,282,'The final definition uses the long name inside its bound and in the concluding right-component tests.')]:
  put('end-'+str(i),f,i,j,u,v,'\n'.join(old[i-1:j]).replace(r'\fn{EndSeq}',r'\fn{EndSequent}'),r+' E318 only proposes the reverse substitution in the earlier introductory line.','different formula identifier')
extra()
if __name__=='__main__':
 if '--extra' in sys.argv:
  for f in list(edits):
   if not any(f.endswith(z+'.tex')for z in ['completeness/introduction','fixpoints','proofs-in-lk']):del edits[f]
 if '--tail' in sys.argv:
  for f in list(edits)[:-2]:del edits[f]
 for f in edits:
  assert (B/f).read_bytes()==(T/f).read_bytes() or any(r['file']==f and r['id'].startswith('fa-hist-') for r in read(R/'REPAIR.tsv'))
 apply()
