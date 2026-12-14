# SPDX-License-Identifier: MIT
"""Modern Standard Arabic local lambda calculus repairs. Identifiers follow the paired content scan."""
from st_repair import *
from sync_rows import rows
def orig(i):return rows[i-1]['old']

frm(151,'The eta case is introduced with the beta-only reduction symbol in the source.','Restore the unformatted free-variable notation in the case of the fifth rule.')
sub(151,23,23,r'\olref[pbe]{defn:beredpar5} مع ','','The initial lemma cites reflexivity only.')
rp(151,(34,35),34,ar(151,35).replace('وإذا','إذا'),'The following proof identifies the last rule without a new cross-reference to the previous lemma.')
rp(153,(17,32),(16,20),r"""  إذا كان~$M \bredone M'$، كان~$M$ هو
  $(\lambd[x][N])Q$، و$M'$ هو~$\Subst{N}{Q}{x}$، لبعض
  $x$ و$N$ و~$Q$. وبما أن~$N\bredpar N$ و$Q\bredpar Q$
  بحسب \olref[pb]{thm:refl}، نحصل مباشرة على
  $(\lambd[x][N])Q \bredpar \Subst{N}{Q}{x}$ بحسب
  \olref[pb]{defn:bredpar}\olref[pb]{defn:bredpar4}.""",'The first proof treats the root contraction only. The compatibility cases in the numbered list and their references are additions.')
sub(153,55,43,"و$N'$ و$Q$","و$M'$ و$Q$",'Preserve the source choice of the primed letter in the list of witnesses.')
frm(155,'Use the beta arrow in the second premise as printed.','The fifth rule uses plain free-variable notation.')
rp(155,(50,51),50,el(155,50),'The second development equation has no side condition attached to it.')
for l,e,name in [(57,56,'last development equation'),(74,71,'substitution proof'),(91,87,'last proof')]:
 sub(155,l,e,r'\FV{N}','FV(N)','The '+name+' uses the source free-variable notation.')
for i,l,e,n in [(155,67,66,'combined'),(157,81,80,'parallel beta')]:
 rp(i,(l,l+2),e,ar(i,l).split(' وحيث')[0],'The '+n+' proof begins by induction without a separate renaming convention.')
sub(155,73,70,'و$N$ و', 'و','The source names the variable and the primed term only in this list.')
frm(157,'The second beta rule starts with a beta arrow, as in the combined case.')
sub(157,92,89,"{R'}","{R}",'The substitution inside the second abstraction uses an unprimed argument here.')
same(157,'The phrase اختزالًا متوازيًا refers to the parallel beta reduction named directly before the example.')
cut(159,(17,18),(16,17),'The proof begins with the component functions and does not refer to minimization or a totality condition.')
rp(159,(27,30),(26,27),ar(159,27).split(' حين')[0]+'.','The conclusion ends at the statement about composition without the partial-function counterexample.')
same(159,'The comma after the first component is local punctuation outside the Arabic formula.')
sub(163,56,63,r'\Subst{N}',r'\Subst{P}','The last line of the currying calculation switches to the source body letter.')
frm(165,'The first arity token in this definition is the letter printed before the natural numbers in the source.')
sub(166,33,33,'قابلة للتعريف بلامبدا','عودية بدائية','The proof assumes primitive recursiveness when introducing the representing term.')
for l,e,name in [(54,56,'displayed unfolding'),(58,60,'explanatory sentence')]:
 sub(166,l,e,r'\fn{Succ}','S','Use the bare successor symbol in the '+name+'.')
rp(166,(61,94),(63,66),orig(1125).split('[... edit ...]')[-1].strip(),'The proof ends with the representing term and the absence of a normal form when undefined. Remove the total search proof, citation and subsequent partial-function constructions.')
rp(168,(12,15),(12,15),orig(1126).split('[... edit ...]')[0].strip()+r""" وكما سبق، نفترض أن لدينا حدين~$G$ و$H$، وأن كلًا منهما
!!{lambda define} دالته، $g$ و$h$ على الترتيب، ونريد حدًا~$H$""",'Restore the original stage introduction and unprimed symbols without a restriction to total components or a minimization link.')
rp(168,19,19,el(168,19),'The recursion clause starts the step function with the source variable distinct from the predecessor.')
rp(168,(21,28),(21,30),orig(1126).split('[... edit ...]')[2].strip()+'\n'+el(168,(23,26))+'\n'+orig(1126).split('[... edit ...]')[3].strip(),'The source equations use unprimed functions. The following normalization claim uses a successor expression without a totality assumption.')
rp(168,36,38,el(168,38),'Restore the extra argument of the inner term in the definition absorbing parameters.')
rp(168,(74,77),(79,80),orig(1128).strip(),'The iterator construction is stated for any two terms, without a preceding warning about undefined values.')
rp(168,95,98,el(168,98),'The iterator uses the bare successor name.')
rp(170,(56,58),(63,65),ar(170,56).split(' وتكون')[0]+r""" وتسمى المتغيرات التي تقع
في مجال~$\lambd$ «مربوطة»، وتسمى سائر المتغيرات «حرة».""",'The summary speaks of variables in the scope of an abstraction, without spelling out nearest matching binders.')
cut(170,(65,65),(70,71),'The closing correction note has no English counterpart.')
sub(171,30,30,r'\red ',r'\redone ','The explanatory intertext asserts one step of reduction for the embedded term.')


rp(171,(71,74),(72,75),el(171,(72,75)),'The first addition expansion is marked by three single-step arrows.')
rp(171,78,80,el(171,80),'The second addition representation uses the single-step arrow before the iteration.')
rp(171,131,135,r'من التعريفات البسيطة على نحو مدهش لرفع العدد إلى قوة بحد~$\lambd$ التعريف الآتي:','The editorial paragraph starts with the simplicity of the definition. There is no initial restriction on the exponent.')
cut(171,(138,144),(141,142),'The editorial paragraph closes after the caveat about eta reduction. The additional zero-power convention and comparison of implementations are absent.')
frm(172,'The multiplication term uses the bare zero of the source.','Restore the outer factorial abstraction scope, including the line break after the numeral.')
same(172,'The comma before the final translated connective in the two reduction chains is Arabic punctuation within the text macro.')
rp(173,55,62,r'افترض أن~$f\colon \Nat^k \to \Nat$. نقول','The original type uses the ordinary arrow, without a separate arity or partiality qualification.')
sub(173,69,75,'c_k(n)','c(n)','The constant function is evaluated without its subscript.')
same(175,'The search combinator has the same argument order, with an additional thin space between the vector and successor application.')
frm(177,'The example starts with a pair of two plain zeros.','The next occurrence repeats that pair of plain zeros.')
sub(179,35,35,' بالحد~$H$','','The composition lemma itself stops before naming the witnessing term.')
rp(179,(74,75),(75,76),r"""  وللتبسيط نقدم التعريف والبرهان لوسيط إضافي واحد~$x$.
  وتكون الدالة~$h$ !!{lambda defined} بالحد:""",'The source explains simplicity with one extra argument and has no explicit numerical assignment to the arity.')
rp(179,(84,86),(85,87),r"""  والثانية القيمة الموافقة لـ$h$. وفي كل خطوة تكرار ننشئ زوجًا من
  قيمتين جديدتين لـ$y$ و$h$، وبعد انتهاء التكرار""",'The iterator paragraph identifies new values of the two variables directly, without a separate description of the step function.')
rp(183,(18,22),18,orig(1147).split('[... edit ...]')[0].strip(),'The conversion section ends with the introductory clause and no supplied explanation or cross-references.')
rp(185,46,49,r'  إلى موضع المتغير~$x$ في~$\Gamma$.','The list lookup names the position of the variable, without specifying the first occurrence or a separate search instruction.')
cut(185,(53,53),(55,56),'The example ends without the correction comment about shadowing.')
for l,e,t in [(22,23,'M'),(51,53,'MN'),(77,82,'M')]:
 sub(186,l,e,r'\FV{'+t+'}','FV('+t+')','Use the source free-variable notation for the '+{22:'contraction',51:'extension',77:'reverse direction'}[l]+'.')
rp(186,40,42,el(186,42),'The equality rule has no side condition in the printed definition.')
cut(186,(43,43),(44,45),'The annotated freshness correction is removed with its added condition.')
sub(186,76,82,r'\equal[\ext]',r'\equal[ext]','The reverse implication writes the extension identifier without the control sequence.')
frm(187,'In the scope sentence the source names the other term letter.')
rp(188,(38,40),(39,40),r'ينبغي أن تكون النتيجة~$\lambd[x][y]$ بل ببساطة~$\lambd[x][x]$.','The example names the original identity term as its result without postponing the computation to bound-variable renaming.')
sub(188,43,43,' وفق هذا التعريف الجزئي المتعمد','','The next impossibility claim has no further qualification of the definition.')
rp(188,(75,76),(75,76),r"""    $\Subst{P}{N}{x}$ معرّفًا؛ وكذلك~$x \neq y$ و$x \notin \FV{Q}$. وعندئذ:""",'The first abstraction case has two conditions, the second naming the variable and term printed in the source.')
sub(188,105,105,'{N}{x}','{N}{y}','The first product substitution uses the other variable in the source.')
rp(188,(112,113),(112,113),ar(188,(112,113)).replace(r'$x \in',r'$y \in').replace(r'\lambd[y]',r'\lambd[x]'),'The free-variable explanation in this induction case uses the printed binding and membership variables.')
rp(188,119,119,el(188,119),'Restore the two differences as printed, including the unmatched outer parenthesis in the English calculation.')
rp(188,122,122,el(188,122),'The justification to the right of the display uses the source nonmembership condition.')
rp(188,(164,168),(164,165),r'    $\Subst{\lambd[z][N]}{y}{x}$ أن يكون~$z\neq y$. ومن ثم:','The inverse-substitution induction case only infers one inequality before the display.')
cut(188,(175,175),(171,172),'There is no source note expanding the hypotheses after the induction calculation.')
frm(189,None,'The free-variable notation of a class uses ordinary letters.','The representative uses the same ordinary notation.','The equality comparing two representatives follows that notation.',None)
sub(189,73,76,r'\FV{R}','FV(R)','The final freshness condition also uses ordinary letters.')
cut(189,(50,50),(50,52),'The definition directly gives the representative substitution without an extra class constructor.')
same(189,'The two representatives share one list in math with the translation of etc. outside math.')


sub(180,74,78,'الانعكاس والتعدي','التعدي','The informal description of smallest mentions transitivity and the one-step relation, without listing reflexivity.')
frm(180,'The first membership case uses the literal source notation.','The corresponding nonmembership case also uses that notation.','The inverse case prints the target letter in the assertion that the variable is absent.')
cut(180,(161,164),(167,168),'The inversion proof stops after the displayed calculation. Leave the compatibility cases for the exercise.')
cut(180,(214,261),(218,220),'The extra left-substitution lemma and its proof have no counterpart between the exercise and the substitution discussion.')
rp(180,(269,271),(227,229),r"""  $\Subst{M'}{R}{y}$ معرّفًا. وفضلًا على ذلك، إذا وجد زوج آخر
  $M'' \aeq M$ و$R''$ حيث يكون~$\Subst{M''}{R''}{y}$ معرّفًا
  و$R'' \aeq R$، فإن~$\Subst{M'}{R}{y} \aeq \Subst{M''}{R''}{y}$.""",'The source first names the alternative pair and then states both definedness and the equivalence of the substituted terms.')
rp(180,275,233,r'  بالاستقراء على تكوين~$M$:','The theorem uses induction on formation.')
rp(180,(280,309),(238,263),r"""    وبفرض الاستقراء يوجد~$N'$ بحيث~$N' \aeq N$ ويكون
    $\Subst{N'}{z}{x}$ معرّفًا. وعندئذ يكون أيضًا
    $\lambd[x][N] \aeq \lambd[x][N']$ بموجب
    \olref{defn:aconvone}\olref{defn:aconvone1}. والآن
    $\lambd[x][N'] \aeq \lambd[z][\Subst{N'}{z}{x}]$ بموجب
    \olref{defn:aconvone}\olref{defn:aconvone4}. ويمكننا ذلك لأن
    $z \ne x$ و$z \notin FV(N')$ و$\Subst{N'}{z}{x}$ معرّف.
    وأخيرًا يكون~$\Subst{\lambd[z][\Subst{N'}{z}{x}]}{R}{y}$
    معرّفًا، لأن~$z \neq y$ و$z \notin FV(R)$.

    وفضلًا على ذلك، إذا وجد~$N''$ و$R''$ آخران يحققان الشرطين نفسيهما،
    \begin{multline*}
      \Subst{(\lambd[z][\Subst{N''}{z}{x}])}{R''}{y} =\\
    \begin{aligned}
      &= \lambd[z][\Subst{\Subst{N''}{z}{x}}{R''}{y}] \\
      &= \lambd[z][\Subst{\Subst{N''}{z}{x}}{R}{y}] && \text{بموجب
        \olref{lem:sub:R}}\\
      &=\lambd[z][\Subst{\Subst{N'}{z}{x}}{R}{y}]
      && \text{بفرض الاستقراء}\\
      &=\Subst{(\lambd[z][\Subst{N'}{z}{x}])}{R}{y}
    \end{aligned}
    \end{multline*}
    \item إذا كان~$M$ من الصورة~$(PQ)$: تمرين.
  \end{enumerate}""",'The source proof uses the primed witness, two references to the conversion definition, ordinary equalities in the calculation and an application exercise. Remove the alternative stronger argument.')
rp(180,319,(273,274),r"""  آخر يحقق~$M'' \aeq M$ و$R''$ وكان~$\Subst{M'}{R'}{y}$ معرّفًا،""",'The corollary checks the first pair again and leaves the second term unqualified in this clause.')
cut(180,(322,322),(276,278),'The corollary proceeds to its short proof without an added correction remark.')

same(180,'In the reflexivity item كل حد already supplies the subject of يمكن تغيير, removing one repeated term token while retaining the original and target.')
if __name__=='__main__':emit('_484','ST484-')
