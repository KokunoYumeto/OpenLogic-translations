# SPDX-License-Identifier: MIT
from review import gf
from edit_text import *
def put(i,key,a,b,c,d,value,reason,kind='unrecorded addition'):
 f=gf(i)
 if type(value)==tuple:
  value0='\n'.join((B/f).read_text().splitlines()[a-1:b]);value=value0.replace(*value)
 if value is None:value='\n'.join((E/f).read_text().splitlines()[c-1:d])
 replace(key,f[8:-4],a,b,c,d,value,reason,kind)
def head():
 put(4,'update-prime',103,103,105,106,('[w_1]',"[w'_1]"),'Before the second announcement example, the world in the restricted diagram has a prime. The English already uses that displayed world in the first update. The PR 480 comparison of two updates later is retained.','different formula')
 put(35,'subtree',46,52,48,54,r"""تابعی بازگشتی اولیه باشد که کد دنباله‌ها را بازمی‌گرداند، آنگاه
$g_f(s, k) = f((s)_0) \concat \dots \concat f((s)_k)$ نیز
بازگشتی اولیه است:
\begin{align*}
g(s, 0) & = f((s)_0)\\
g(s, k+1) & = g(s, k) \concat f((s)_{k+1})
\end{align*}""",'The replacement counted initial entries from zero instead of ending at the indexed entry. Restore both original indices and the helper equation. The upper bound on distance in PR 475 and the corresponding cumulative levels in E67 still stand.','different formula')
 put(48,'iff-proof',32,50,25,28,'','The next proposition begins directly after the characterization of provability. The extra proof in two directions has no counterpart in the accepted text or the finite-support change to the preceding unit in PR 474.')
 put(48,'contr-premise',96,97,65,65,r"""فرض کنید $\Gamma_0 \cup \{!A\} \Proves \lfalse$ برقرار باشد.""",'The first case states one hypothesis before its derivation. A separate construction of both finite supports and a second hypothesis were added there.')
 put(48,'disj-premise',147,148,106,106,r"""فرض کنید $\Gamma_0 \Proves !A$ برقرار باشد.""",'The disjunction case assumes derivability from the indexed premise set directly. It does not choose a finite witness here.')
 put(48,'conj-premise',161,163,119,119,r"""فرض کنید $\Gamma_0 \Proves !A \land !B$ برقرار باشد.""",'Conjunction elimination starts from the indexed antecedent. The local finite-witness introduction is absent from both the English and the proposal about the third line of the derivation.')
 put(48,'impl-premise',193,195,147,148,r"""نخست فرض کنید $\Gamma \Proves \lnot !A$ برقرار باشد.""",'Implication introduction assumes the full premise set in prose and uses its indexed form in the table. The explicit connecting assumption is absent from this case in the source.')
 put(51,'sqrt',64,67,72,72,r"""زیرا $3^{\log_3 x} = x$.""",'The numerical identity is followed by the interpretation of intuitionistic reasoning. A separate argument for irrationality by unique factorization was inserted here.')
 put(75,'formation',176,178,186,188,r"""بنا بر تعریف دنباله‌ی تشکیل، یا $!A \ident !A_n$ اتمی است یا باید $j,k < n$
وجود داشته باشند، به‌گونه‌ای که یکی از موارد زیر برقرار
باشد:""",'The case split uses the identity of the terminal formula. The added quantification over a variable is the local revision at historical finding 115. The recorded induction bound and language changes are separate.','different formula')
def tail():
 put(247,'mid-eigen',236,237,216,218,r"""می‌آید. این تضعیف فقط $!A(t)$ را به سمت راست هر سکوئنت در~$\pi_3$""",'The second permutation describes weakening immediately. The added renaming proviso here has no counterpart in the proposed corrections to the first permutation.')
 put(256,'pos-rank',31,32,31,32,r"""است. پس فرض می‌کنیم رتبه‌ی برش و طول برشِ~$\delta$ هر دو~$>0$
باشند. از میان برش‌های بیشینه، برشی را برمی‌گزینیم که نخستین""",'The premise about positivity of both measures was explicitly denied. PR 483 changes the selection order after this premise, which is retained as proposed.','unrecorded restriction')
 put(256,'postorder',40,46,35,37,r"""در نتیجه برهان تازه‌ای به دست می‌آید که یا رتبه‌ی برش آن همان است
و طول برش آن کمتر، یا رتبه‌ی برش آن کمتر است؛ پس فرض استقرا
اعمال می‌شود.""",'The accepted induction step gives the two measure outcomes directly. Prior explanations about copying and renamings here were local extensions beyond the retained traversal rule.')
 put(256,'order',51,58,42,46,r"""برهان نرمال تعیین می‌کند. شگفت آنکه در واقع ترتیب اهمیتی ندارد.
اعمال تبدیل‌های جایگشتی و کاهشی به هر ترتیبی سرانجام به برهانی
نرمال می‌انجامد.
""",'An independent caution about strong normalization replaced the assertion of termination in every order. That assertion follows the amended strategy in PR 483 too. The added discussion of lost assumptions was not part of this paragraph.','contrary claim')
 put(256,'n2i',64,67,52,54,r"""هر برهان~$\delta$ در~\Log{N2i} نرمال می‌شود؛ یعنی می‌توان آن را به
برهانی مانند~$\delta'$ بدون برش تبدیل کرد.""",'The normalization theorem says a cut-free proof can be obtained. It does not introduce a context inclusion condition.','unrecorded strengthening')
 put(258,'end-reductions',351,360,339,345,'','The English ends at the second diagram. The extra grafting commentary and a new existential reduction after the display were absent from the proposal about discharging two disjuncts.')
 put(260,'model-domain',58,58,58,58,(r'c \in C',r'c \in \Domain{M}'),'The interpretation of a constant is stated with membership in the constructed domain. The proposed arity change concerns functions and predicates.','different formula')
 put(264,'local-root',106,107,93,94,r"""اگر $M$ به $M'$ منقبض شود و برای هر زیرترم ردکس سره‌ی~$N$
از~$M$ رابطه‌ی""",'The local lemma assumes contraction. The earlier revision explicitly imposed a root condition and replaced it with a displayed reduction step. The rank of each proper redex subterm remains the comparison.','unrecorded condition')
 put(267,'term-binders',127,134,120,122,'','Between the definition and the example, the earlier version inserted a binding and vacuous-discharge convention. PR 483 changes the injection and the chapter scope in this file, with no intervening convention.')
 put(274,'eigen-scope',192,192,192,193,(r'\Gamma$، $\Delta$ و~$\lforall[x][!A(x)]',r'\Delta'),'The proof specifies freshness relative to the succedent context alone. Earlier local finding 196 strengthens it to both contexts and the principal formula, distinct from the later renaming in PR 482.','unrecorded strengthening')
 put(276,'subst-set',37,39,36,37,r"""$\Subst{\Gamma}{t}{c} =
\Setabs{!A(t)}{!A(c) \in \Gamma}$
برقرار است.""",'The accepted substitution equation is a set-builder formula. The previous multiset explanation was a different definition. PR 482 retains the restriction on the replacement term.','different formula')
def interpol():
 put(244,'lang-univ',373,377,359,365,r"""بنا بر فرض استقرا داریم
\[
\Lang L(!C_1) \subseteq \Lang L(\Gamma_1, \Delta_1, !A(c))
\cap \Lang L(\Gamma_2, \Delta_2).
\]
تنها نگرانی~$c$ است، اما $c$ نمی‌تواند در~$!C_1$ ظاهر شود. اگر ظاهر می‌شد، هم
$c \in \Lang L(\Gamma_1, \Delta_1, !A(c))$ (که درست است) و هم
$c \in \Lang L(\Gamma_2, \Delta_2)$ برقرار بود؛ پس $c$ در نتیجه‌ی استنتاج
\RightR{\lforall} در~$\pi$ ظاهر می‌شد و شرط متغیر ویژه را نقض می‌کرد.""",'A reference to an analogous inclusion suppressed the actual induction formula and the observation that its first membership is true. Restore that inclusion and both memberships.','shortened argument')
 put(244,'lang-ex',405,410,393,402,r"""در اینجا فرض استقرا به ما می‌دهد:
\[
\Lang L(!C_1) \subseteq \Lang L(\Gamma_1, \Delta_1, \lexists[x][!A(x)], !A(t))
\cap \Lang L(\Gamma_2, \Delta_2).
\]
اکنون به یاد آورید که فرض کردیم تابع نداریم. پس ترم~$t$ فقط می‌تواند
ثابت باشد، یعنی~$t \ident b$. اگر $b \notin \Lang L(!C_1)$ یا
$b \in \Lang L(\Gamma_1, \Delta_1, \lexists[x][!A(x)]) \cap
\Lang L(\Gamma_2, \Delta_2)$، جای نگرانی نیست و می‌توانیم $!C_1$ را
درون‌یاب بگیریم. اما اگر $b \in \Lang L(!C_1)$ و
$b \notin \Lang L(\Gamma_1, \Delta_1, \lexists[x][!A(x)]) \cap
\Lang L(\Gamma_2, \Delta_2)$ باشد چه؟""",'The existential step substituted a closed-instance assumption and a summary for the inclusion from induction and the two explicit language tests. E859 proposes a different variable case. The subsequent fresh-variable choice is retained.','shortened argument')
if __name__=='__main__':
 for fn in sys.argv[1:]:
  if not fn.startswith('-'):globals()[fn]()
 apply()
