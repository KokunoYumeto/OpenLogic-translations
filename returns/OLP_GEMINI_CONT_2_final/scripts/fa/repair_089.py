# SPDX-License-Identifier: MIT
"""Repairs for readings 89 to 179, measured against initial Persian lines."""
from edit_text import *
replace('gap-92','incompleteness/arithmetization-syntax/coding-terms',76,80,76,79,r'''نمایه‌های~$j$ و~$n$ و اعداد گودل~$z_l$ برای ترم‌های~$t_l$
و رمز~$z$ برای دنباله‌ی~$\tuple{z_1,\dots,z_n}$ در بند (3)
همگی از~$y$ کوچک‌ترند. در بالا می‌توانیم
$k$ را با~$\len{y}$
جایگزین کنیم. پس''','The accepted assertion puts the sequence code itself among the values less than the formation code. The proposal about a short formation sequence concerns the next paragraph.','different bound')
replace('gap-103','incompleteness/introduction/undecidability',28,30,29,31,r'''که یک متغیر آزاد دارند. فرض کنید $!A_0(x)$، $!A_1(x)$،~\dots{}
شمارشی محاسبه‌پذیر از همه‌ی چنین فرمول‌هایی باشد. اکنون مجموعه‌ی
$D \subseteq \Nat$ زیر را در نظر بگیرید:''','The enumeration is of formulas with one free variable. Restore the domain of the diagonal set before its displayed definition.','different condition and omitted domain')
replace('gap-106','incompleteness/representability-in-q/c-representable',33,34,34,36,r'''عددی مانند $k$ وجود دارد که $m = k+1$ باشد. حالت نخست را مانند بالا
بررسی می‌کنیم. در حالت دوم، فرض کنید''','The first case refers to the earlier argument. A separate assertion attributing the reversed inequality directly to an axiom was added locally.','unrecorded proof elaboration')
f='intuitionistic-logic/soundness-completeness/truth-lemma'
replace('gap-126a',f,27,27,27,29,r'''    \item \indcase{!A}{p}{بنا بر تعریف~$\mSat{{}}{}$،''','The atomic case invokes the definition of satisfaction. The additional appeal to deductive closure was absent. The recorded correction to the introductory description of prime sets is separate.','unrecorded proof elaboration')
replace('gap-126b',f,30,42,30,30,r'''    \item \indcase!{!A}{\lnot !B}{}''','The English has the starred case command with an empty argument. The elaborated argument via the conditional and a new world is absent from both the source and E440.','unrecorded negation proof')
for case,topic,lo,en,cmd in [(134,'parallel-beta-eta-reduction',68,66,r'\beredpar'),(136,'parallel-beta-reduction',81,80,r'\bredpar')]:
 replace('gap-'+str(case),'lambda-calculus/church-rosser/'+topic,lo,lo+3,en,en,r'''  با استقرا بر~اشتقاقِ $M '''+cmd+r""" M'$.""",'The composition lemma starts with induction on the derivation. The extra restriction on fresh bound variables is separate from the recorded changes to development and to the reduced replacement.','unrecorded proof elaboration')
replace('gap-167','many-valued-logic/sequent-calculus/proof-theoretic-notions',14,15,13,17,'','The opening explanation starts with the correspondence of semantic and proof-theoretic notions. No sentence introduces it as a review of classical sequent calculus.','unrecorded introductory sentence')
replace('gap-169','many-valued-logic/sequent-calculus/rules-and-proofs',32,32,31,33,r'''ارزش صدق~$\tf{\star} \in V$ قرار دارد و همه‌ی جایگاه‌های دیگرش''','The accepted position of a propositional constant uses the truth function without an explicit logic subscript.','different formula')
replace('gap-179a','methods/induction/strong-induction',16,16,16,17,r'''هم‌ارز می‌توانیم $P(k-1)$ را فرض کنیم و آن را برای''','The opening restatement goes directly from the predecessor hypothesis to the claim. The explicit positive-index qualification has no recorded counterpart here.','unrecorded qualification')
replace('gap-179b','methods/induction/strong-induction',19,19,18,20,r'''هر عدد با فرض برقرار بودنش برای پیشین آن اثبات کنیم.''','The gloss repeats the transition for any number without a positivity qualifier. The later correction concerning the empty predecessor range stays.','unrecorded qualification')
apply()
