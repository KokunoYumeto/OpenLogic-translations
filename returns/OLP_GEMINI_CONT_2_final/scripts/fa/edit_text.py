# SPDX-License-Identifier: MIT
"""Splice individually adjudicated passages against the submitted Persian version."""
import sys
sys.path.insert(0,'run/scripts')
from events import *
T=Path('work/locale/fa');B=Path('trees/fa');E=Path('trees/en')
edits=collections.defaultdict(list)
def replace(key,name,lo,hi,enfirst,enlast,new,why,kind='missing accepted passage'):
 edits['content/'+name+'.tex'].append((lo,hi,enfirst,enlast,new,why,kind,'fa-'+key))
def apply():
 tab=R/'REPAIR.tsv'
 known={r['id']:r for r in read(tab)}
 for name,data in edits.items():
  raw=(B/name).read_bytes()
  x=raw.splitlines(keepends=True)
  english=(E/name).read_text().splitlines()
  for lo,hi,enfirst,enlast,new,why,kind,key in sorted(data,reverse=True):
   excerpt='\n'.join(english[enfirst-1:enlast])
   oldtext=b''.join(x[lo-1:hi]).decode()
   eol='\r\n'if oldtext.endswith('\r\n')else'\n'
   before=oldtext.replace('\r\n','\n').rstrip('\n')
   assert before!=new and enlast<=len(english)
   desc='a699128f '+name+' '+str(enfirst)+'–'+str(enlast)+', initial Persian '+str(lo)+'–'+str(hi)
   row=[key,'fa',name,str(lo),excerpt,before,new,kind,why,desc,str(enfirst)+'–'+str(enlast)]
   if key not in known:
    with tab.open('a',newline='')as o:csv.writer(o,delimiter='\t').writerow(row)
   else:assert list(known[key].values())==row
   x[lo-1:hi]=[(new.replace('\n',eol)+eol).encode()]if new else []
   add(key,'fa','accepted text repair',name+' '+str(lo),'REPAIR.tsv '+key+' and '+desc,why,kind=review)
  final=b''.join(x)
  assert (T/name).read_bytes()in [raw,final] or '--extend' in sys.argv
  (T/name).write_bytes(final)
  print(name,len(data),sha(T/name))
def progress():
 replace('progress','proof-theory/propositions-as-types/type-preservation',112,131,98,112,r"""تناظر نزدیک میان برهان‌ها و ترم‌های~$\lambd$ پیامد دیگری نیز دارد.
اگر~$N$ ترم~$\lambd$ از نوع~$!A$ نسبت به بافت~$\Gamma$ باشد و
ردکسی مانند~$M$ داشته باشد (یعنی در صورت نرمال نباشد)، آنگاه
برهان متناظرِ~$\delta$ برای~$\Gamma \Sequent N : !A$ در~\Log{tN3ip}
شامل زیربرهانی است که به~$\Gamma' \Sequent M: !B$ پایان می‌یابد
و می‌توان تبدیلی را بر آن اعمال کرد. اگر با جایگزین‌کردن~$M$ با حاصل
کاهشش، $N \redone N'$، آنگاه حاصل اعمال کاهش متناظر بر~$\delta$،
برهانی برای~$\Gamma \Sequent N' : !A$ است. پس هر ترم~$\lambd$ که
در صورت نرمال نباشد با کاهش~$\beta$ به ترم دیگری می‌رسد. این خاصیت را
\emph{پیشرفت} می‌نامند.

پیشرفت همراه با حفظ نوع تضمین می‌کند که کاهش~$\beta$ی ترم‌های~$\lambd$
هرگز «گیر نمی‌کند»: اگر ترمی درست‌نوع‌دار باشد و در صورت نرمال
نباشد، به ترم درست‌نوع‌دار دیگری با همان نوع کاهش می‌یابد.""",
 'The closed-value argument omitted the correspondence between the redex and its subproof in an arbitrary context. Restore the two accepted paragraphs. PR 483 addresses the conversion relation, not a replacement theorem restricted to closed terms. The Persian system name follows its own rules table.')
def other():
 replace('partial-search','computability/recursive-functions/halting-problem',74,79,73,74,r'''اگر~$h$ بازگشتی جزئی بود، $d$ نیز بازگشتی جزئی می‌بود. پس بنا بر''',
 'The antecedent and conclusion in the English conditional were replaced by an independent minimization construction. ES-FORM-02-04 changes the treatment of indices only. Keep its branch readings and the ensuing invocation of the normal form theorem.','unrecorded proof substitution')
 replace('schemas','normal-modal-logic/syntax-and-semantics/schemas',90,91,94,95,r'''  $V'(p_i) = \Setabs{w}{\mSat{M}{!D_i}[w]}$ تعریف کنید.''',
 'Persian added an unrestricted choice for every remaining letter. BN-SRC-688 instead prescribes copying the previous valuation for those letters. Remove just the distinct unsupported clause and leave the displayed assignment as printed.','unrecorded strengthening')
def classical():
 f='proof-theory/cut-elimination/intuitionistic'
 en=(E/'content'/f).with_suffix('.tex').read_text().splitlines()
 fa=(B/'content'/f).with_suffix('.tex').read_text().splitlines()
 replace('c-context',f,1,3,1,1,'','The introductory restriction to a single succedent is the superseded Persian revision NEW-0660-01. The implication proof and PR 482 both use a classical sequent. No proposed derived-rule introduction was already present.','unrecorded restriction')
 for i,why in [(5,'The premise of right implication carries the original right context in addition to C.'),(7,'The right introduction concludes with the implication after the inherited succedent.'),(11,'The first premise of left implication keeps the right context of the second derivation before B.'),(19,'The conclusion of the original cut carries the two right contexts together.'),(26,'The lower-height cut reuses the left derivation starting from C in its right context.'),(28,'The copy of right introduction retains the other succedent formulas through implication formation.'),(32,'The second derivation in the lower cut supplies the inherited context before its B.'),(34,'The reduced cut carries both original contexts followed by B.'),(43,'The cut on C starts with the original succedent of the left subproof.'),(48,'The cut on C combines the two succedents without losing the first context.')]:
  replace('c-'+str(i),f,i+3,i+3,i,i,en[i-1],why,'different formula')
 replace('c-hyp',f,41,41,38,38,fa[40].replace(r'\fCenter !B',r'\fCenter \Delta, \Lambda, !B'),'The induction result in the prose must reproduce the two right contexts and B of the lower cut.','different formula')
 replace('c-ind',f,55,56,52,54,fa[54].replace('G3i','G3c')+'\n'+fa[55].replace(r'\fCenter \Lambda',r'\fCenter \Delta, \Lambda'),'Restore the classical system and its first succedent context while retaining the single occurrences of the other contexts carried under PR 482 hunk 29.','different formula')
 replace('c-final-a',f,61,61,59,59,en[58],'The first premise of the final cut is the result of the first induction with both right contexts.','different formula')
 replace('c-final-b',f,64,64,62,63,fa[63].replace(r'\fCenter \Lambda',r'\fCenter \Delta, \Lambda'),'The second premise needs the missing Delta. Its single Pi and Lambda already implement the recorded removal of duplicates in PR 482 hunk 30.','different formula')
 replace('c-final-c',f,66,67,65,65,fa[65]+r' \Delta, \Delta, \Lambda, \Lambda$','Keep the two surviving left context pairs from PR 482 hunk 30. The classical cut combines both right contexts of both restored premises.','different formula')
 replace('c-contraction',f,71,75,68,71,r"""$\Gamma, \Gamma, \Pi, \Pi \fCenter \Delta, \Delta, \Lambda, \Lambda$
به دست آید. با اعمال~\olref[seq][inv]{prop:G3c-cont-adm}،
برهان~$\pi'$ برای $\Gamma, \Pi \fCenter \Delta, \Lambda$ را
به دست می‌آوریم.""",'The single-succedent argument displaced the application of classical contraction. Its input follows the retained double contexts of the last cut and its result has one copy of each.','different formula')
def output():
 f='turing-machines/machines-computations/configuration'
 replace('marker',f,91,95,91,94,r"""برای ورودی~$I$ برابر~$O$ است، که در آن~$O$ رشته‌ای از نمادهاست
که به~$\TMblank$ پایان نمی‌یابد و برای عددی مانند~$j \in \Nat$،
$C = \TMendtape \concat O \concat \TMblank^j$.""",'The unrestricted first symbol changes the output equation. BN-SRC-168 would leave the output absent if the marker is missing. The separate universal simulation in ES-FORM-18-24 does not redefine ordinary machine output.','different formula')
 replace('marker-empty',f,101,104,99,101,r"""$\TMblank$ پایان می‌یابد؛ یا اگر در زمان~$k$ سراسر نوار
(جز~$\TMendtape$ در چپ‌ترین خانه) از~$\TMblank$ پر باشد،
$O$ رشته‌ی تهی است.""",'The empty-string explanation must retain the leftmost marker. The added claim of uniqueness after overwriting the marker asserts the opposite of ES-FORM-18-09.','unrecorded change to definition')
def legacy():
 replace('enum','computability/recursive-functions/partial-functions',15,20,17,22,r"""می‌توان توابع~$f_0,f_1,\dots$ را چنان شمرد که $f_x(y)$ به‌عنوان
تابعی از $x$ و~$y$ محاسبه‌پذیر باشد. پس استدلال درباره‌ی
\emph{هر رده از توابع که بتوان به این شیوه شمرد} کاربرد دارد. این
محدودیتی ایجاد می‌کند: می‌خواهیم توابع محاسبه‌پذیر را به‌صراحت
توصیف کنیم، اما هیچ توصیف صریحی از مجموعه‌ای از توابع محاسبه‌پذیر
نمی‌تواند جامع باشد!""",'NEW-0224-ENUMERATION-SCOPE replaced the claim about any explicit description by an assertion about a uniform total evaluator. The accepted transition to partial functions still follows.','unrecorded restriction')
 replace('splits','lambda-calculus/syntax/unique-readability',70,72,78,81,r"""$(P'Q')$ باشد. آنگاه~$P$ بخش ابتدایی سره‌ی~$P'$ است (یا برعکس)،
و این بنا بر~\olref{lem:initial} ناممکن است. پس~$P$ و~$Q$ به‌طور یکتا تعیین می‌شوند و""",'REV-C-0358-DISTINCT-SPLITS replaced the initial segment argument by an explicit case split. The accepted proof assumes a different construction and gives the contradiction directly.','unrecorded proof elaboration')
 f='proof-theory/propositions-as-types/types'
 replace('unique',f,16,18,16,17,r"""اطلاعات را در بافتی چون~$\Gamma$ تعیین کنیم، برهان به‌طور یکتا
تعیین \emph{می‌شود}.""",'NEW-0697-02 adds the removal of unused assumptions, existence and freshness to the uniqueness claim. The argument here fixes the context only.','unrecorded qualification')
 replace('ctx',f,21,23,20,21,r"""یک \emph{بافت} برای ترم برهان~$N$ مجموعه‌ای چون~$\Gamma$ است که برای هر
متغیر آزادِ~$N$ دقیقاً یک جفت~$x : !A$ در بر دارد.""",'NEW-0697-01 strengthens the condition on each free variable to uniqueness for every assignment. PR 483 changes the open assumptions of the earlier proof-terms passage, not this definition.','unrecorded strengthening')
 replace('fresh',f,32,34,29,30,r"""  به~$\Gamma$ با بندهای استقرایی زیر تعریف می‌شود:""",'The second part of NEW-0697-01 inserts a fresh-binder convention immediately before the list of typing clauses. The endpoint goes directly to the clauses.','unrecorded convention')
 replace('induction',f,63,66,57,57,r"""  با استقرا بر ساختمان~$N$.""",'The proof is a single induction instruction. The expanded argument from assignment compatibility and the type annotations does not occur here.','unrecorded proof elaboration')
 replace('environment',f,71,73,62,64,r"""برسند: آن‌ها دقیقاً قواعد~\Log{tN2ip} هستند، با این تفاوت که بافت
~$\Gamma$ در سراسر آن‌ها یکسان است. می‌توانیم تعریف را به‌صورت حساب""",'NEW-0697-03 substitutes a claim about a common ambient context with local extensions for the statement that the context is the same throughout. The full local system identifier remains.','unrecorded qualification')
 replace('closed',f,107,109,100,101,r"""پس هیچ ترم برهان بسته‌ای (ترمی بدون متغیر آزاد) از نوع~$\lfalse$
وجود ندارد.""",'NEW-0697-04 inserts a strengthening proof but drops the parenthetical definition of a closed term. The accepted consequence states the definition and follows consistency directly.','missing definition and unrecorded argument')
 for k,last,el,caption,why in [(2,71,68,r'\Log{tN2ip}.}', 'An added condition on discharge labels and the discussion of vacuous discharge belong to the proposed local revision of this caption only.'),(3,70,69,r'\Log{tN3ip}، به‌منزله‌ی دستگاه انتساب نوع.}', 'The type assignment table ends with its purpose. Fresh binders and renaming were extra caption conditions in the previous local review.')]:
  replace('caption-'+str(k),'proof-theory/propositions-as-types/rules-tN'+str(k),68,last,67,el,caption,why,'unrecorded caption addition')
 f='set-theory/ordinals/replacement'
 replace('domain',f,70,70,65,66,r"""باشد، مجموعه‌ی~$\funimage{f}{A} = \Setabs{f(x)}{x \in A}$ صرفاً زیرمجموعه‌ای""",'NEW-0554-01 places a domain restriction before the image. The accepted sentence introduces no such hypothesis.','unrecorded restriction')
 replace('intersection',f,74,75,68,69,r"""بگیرید.} اما جای‌گذاری، چنان‌که در~\olref[sth][replacement][]{chap}""",'The footnote terminates at the comprehension. The intersection convention added under NEW-0554-01 was never included in the recorded sources.','unrecorded extension')
def expo():
 f='set-theory/card-arithmetic/expotough'
 replace('power',f,60,61,59,60,r"""	&\leq \cardexpo{(2^\cardfont{a})}{\cardfont{b}}
	\text{، بنا بر \olref[opps]{lem:SizePowerset2Exp}}\\""",'The power-set lemma exists at its English destination in the edition. The reference to the Cantor corollary at this step has no recorded basis.','different reference')
 replace('power-end',f,65,75,64,65,r"""	\text{، بنا بر \olref[simp]{cardplustimesmax}}
\end{align*}""",'The endpoint cites the product maximum in the aligned final equality. An independent finite-base argument replaced that attribution. The positive finite exponent restriction later in this section remains under PR 479.','unrecorded proof substitution')
if __name__=='__main__':
 for name in sys.argv[1:]:
  if not name.startswith('-'):globals()[name]()
 apply()
