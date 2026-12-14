# SPDX-License-Identifier: MIT
from pt_core import *
pair(300,0,0,'There is no independent falsum clause in the four equations defining formula length.')
pair(300,1,1,'The disjunction redex ends with lengths of A and B, despite its numbered branch types.')
fix(300,40,41,42,45,r"""  \maxrank{M} = \max \{\cutrank{N} | N \text{ حد جزئي من } M
    \text{ وهو ردكس}\}""",'Zero is mentioned in the preceding sentence but is not adjoined to the set inside the maximum.')
sub(300,51,51,54,55,r'\ore{x}',r'\ore{i}','The third substitution case uses i in the scrutinee position.')
sub(300,84,84,85,86,r'تساوي~$\len{!A}$',r'تساوي~$\cutrank{x}$، وهي~$\len{!A}$','Supply the intervening equality to the cut rank of x that precedes the length in this case.')
sub(300,91,91,93,95,'اختُزل الردكس الجذري','انقبض','The hypothesis uses contraction of M without introducing an extra root-redex condition.')
fix(300,103,106,106,110,r"""    $M'=\Subst{N}{\typeof{Q}{!A}}{\typeof{x}{!A}}$. انظر في ردكس في
    $M'$. فإما أن يوجد ردكس مقابل في~$N$ له رتبة القطع نفسها، وهي أصغر من
    $\cutrank{M}$ بالفرض، وإما أن تساوي رتبة القطع~$\len{!A}$، وهي
    بالتعريف أصغر من~$\cutrank{(\lambd[x^{!A}][N])Q}$.""",'The application proof considers a redex in N alone before the other case. Restore the abstraction inside the final bound.')
fix(300,113,116,117,123,r"""    فإن~$M'\ident\Subst{N_i}{N}{\typeof{x_i}{!A_i}}$. انظر في ردكس
    في~$M'$. فإما أن يوجد ردكس مقابل في~$N_i$ له رتبة القطع نفسها، وهي
    أصغر من~$\cutrank{M}$ بالفرض، وإما أن تساوي رتبة القطع~$\len{!A_i}$،
    وهي بالتعريف أصغر من
    $\cutrank{\ore{\ori{i}{}{\typeof{N}{!A_i}}}
      {\typeof{x_1}{!A_1}}{\typeof{N_1}{!C}}
      {\typeof{x_2}{!A_2}}{\typeof{N_2}{!C}}}$.""",'The sum case tests the selected branch alone and writes out the entire case expression in the comparison.')
fix(300,121,123,128,129,r"""  تختزل جميع حدود البرهان إلى صيغة عادية، وتختزل جميع~!!{derivation}s إلى
  !!{derivation}s عادية.""",'The theorem makes both universal assertions directly with no interpolated well-typed condition.')
fix(300,127,156,132,157,r"""  تنتج الدعوى الثانية من الأولى. ونثبت الأولى بالاستقراء التام في
  $m=\maxrank{M}$، حيث~$M$ حد برهان.
  \begin{enumerate}
  \item إذا كان~$m=0$، كان~$M$ عاديًا بالفعل.
  \item وإلا فنستعمل الاستقراء في~$n$، وهو عدد الردكسات في~$M$ التي تساوي
    رتبة قطعها~$m$.
    \begin{enumerate}
    \item إذا كان~$n=1$، فاختر أي ردكس~$N$ بحيث
      $m = \cutrank{N} > \cutrank{P}$ لكل حد جزئي أصلي~$P$ يكون هو أيضًا
      ردكسًا بالطبع. ولا بد من وجود ردكس كهذا، إذ ليس لأي حد إلا عدد
      متناهٍ من الحدود الجزئية.

      ليكن~$N'$ مختزَل~$N$. وبحسب اللمّة، فإن~$\maxrank{N'} < \maxrank{N}$،
      ومن ثم نرى أن~$n$، أي عدد الردكسات التي لها~$\cutrank=m$، ينقص.
      فتنقص~$m$ (بمقدار~$1$ أو أكثر)، ويمكننا تطبيق فرض الاستقراء
      الخاص بـ~$m$.
    \item في خطوة الاستقراء، افترض أن~$n>1$. العملية مماثلة، إلا أن~$n$
      لا ينقص إلا إلى عدد موجب، ومن ثم لا تتغير~$m$. وما علينا إلا تطبيق
      فرض الاستقراء الخاص بـ~$n$.
    \end{enumerate}
  \end{enumerate}
\end{proof}""",'Restore both nested inductions and the maximal-cut calculation. The alternative transfer between typed systems, its two cross-references and an editorial defense displaced the accepted proof.')

fix(300,158,162,159,169,r"""كون حدود~$\lambd$ المنمّطة تتطبّع يعني أن لكل حد منها \emph{صيغة عادية}.
فإذا عددنا اختزال حدود~$\lambd$ ببيتا إلى صيغتها العادية تنفيذًا لحساب،
وعددنا الصيغة العادية قيمة الحساب، كان معنى ذلك أن كل حساب في حساب
$\lambd$ المنمّط يتوقف في نهاية المطاف وينتج قيمة. وفضلًا عن ذلك، يضمن
حفظ النوع أن القيمة من النوع الصحيح. فمثلًا، إذا كان~$N$ من النوع
$!A \lif !B$ (أي كان دالة يُفترض أن تعمل على معطيات من النوع~$!A$ وتنتج
قيمًا من النوع~$!B$) وطبّقناه على حد~$M$ من النوع~$!A$ (الدخل)، فإن
$(NM)$ يختزل إلى حد~$N'$ (الخرج)، ويُضمن أن يكون ذلك الخرج من النوع~$!B$.""",'The computational reading says every computation halts and explains both input and output types. The weaker account about selected strategies had lost the function example’s parenthesis.')
fix(300,164,167,171,178,r"""والواقع أن حدود حساب~$\lambd$ المنمّط لا تختزل إلى صيغ عادية بطريقة واحدة
فقط لتطبيق اختزالات~$\beta$ على الحدود الجزئية، بل إن \emph{أي} طريقة
لتطبيق اختزالات~$\beta$ على الحدود الجزئية تنتهي في آخر الأمر بصيغة عادية.
وتسمى هذه الخاصية \emph{التطبيع القوي}. ومعناها أنه ليست هناك فحسب طريقة
لضمان أن يتوقف الحساب في نهاية المطاف وينتج قيمة، بل إن \emph{أي} طريقة
لتنفيذ الحساب تنتج في نهاية المطاف قيمة.""",'The stronger result explicitly concerns applying beta reductions to subterms in any order. Restore its computational interpretation and omit the added reducibility-candidate suggestion.')
fix(300,169,170,180,184,r"""كيف نعرف أن طرائق تنفيذ الحساب المختلفة تنتج القيمة \emph{نفسها}؟ كل ما
نعرفه حتى الآن (من حفظ النوع) هو أن جميع القيم التي ينتجها من النوع نفسه.
ولحساب~$\lambd$ المنمّط خاصية مهمة أخرى، هي أنه \emph{متلاقٍ}، أي إنه يحقق
\emph{خاصية تشيرش--روسر}. إذا كان~$N\red N_1$ و""",'Reinstate the opening question, the limit of type preservation and the separate assertion of confluence for the typed calculus.')
sub(300,174,174,187,189,'صفر من الخطوات',r'صفر من خطوات الاختزال~$\redone$','The zero-step parenthesis names the one-step relation explicitly.')
fix(300,175,178,189,195,r"""كان~$N_1$ و$N_2$ عاديين، كان~$N_1=N'=N_2$. وبعبارة أخرى، لما كانت
$\red$ مطبِّعة بقوة، انتهت كل طريقة لاختزال حد إلى صيغة عادية. ولما كانت
$\red$ تحقق خاصية تشيرش--روسر، كانت أي صيغتين عاديتين متساويتين. ومن ثم
ينتهي الحساب في حساب~$\lambd$ المنمّط دائمًا وتظل القيمة (الصيغة العادية)
هي نفسها أيًا كانت طريقة إجراء الحساب.""",'Both premises are asserted for the multi-step arrow, and the conclusion identifies the value with the normal form. The conditional paraphrase had changed the relation.')
fix(300,188,193,206,221,r"""  ينتج الحدان~$N_1$ و$N_2$ من~$N$ بإحلال مختزَل الردكس~$M_1$ أو~$M_2$
  محله، على الترتيب. والردكسان~$M_1$ و$M_2$ حدان جزئيان من~$N$، فلا
  يمكن أن يتداخلا. ومعنى هذا أن أحدهما إما أن يكون حدًا جزئيًا من الآخر،
  وإما أن يقعا في موضعين مختلفين غير متداخلين في~$N$. انظر في الحالة
  الأخيرة. يكون~$N$ من الصورة~$N(M_1,M_2)$. وإحلال مختزَل~$M_1$، وهو
  $M_1'$، محله ينتج~$N_1$ الذي هو~$N(M_1',M_2)$، وإحلال مختزَل~$M_2$،
  وهو~$M_2'$، محله ينتج~$N_2$ الذي هو~$N(M_1,M_2')$. وكلاهما يختزل إلى
  $N(M_1',M_2')$. أما في الحالة الأخرى، فافترض أن~$M_2$ حد جزئي من~$M_1$
  (والحالة الأخرى متناظرة معها)، وميّز الحالات بحسب نوع الردكس~$M_1$.
  فمثلًا، إذا كان~$M_1 \ident \proj{1}{\pair{O_1}{O_2}}$ فإنه يختزل إلى
  $O_1$. وإذا كان~$M_2$ حدًا جزئيًا من~$O_1$، فإن تحويل~$M_2$ ينتج~$O_1'$.
  إذن تحويل~$M_1$ أولًا ثم~$M_2$ ينتج~$O_1'$. لكن تحويل~$M_2$ أولًا ينتج
  $\proj{1}{\pair{O_1'}{O_2}}$، وهذا يختزل أيضًا إلى~$O_2$.""",'Restore the disjoint placements and the full nested projection example, including its surprising terminal O_2. A short general argument about residuals had replaced both calculations.')
sub(300,197,197,225,226,r'$\redone$',r'$\red$','The accepted hypothesis of Newman’s lemma names the multi-step relation.')
fix(300,202,214,230,250,r"""  لما كانت~$\red$ مطبِّعة بقوة، أفضت كل متتالية اختزال إلى صيغة عادية.
  والصيغ العادية وحيدة إذا وفقط إذا كانت~$\red$ متلاقية. فافترض أن لحد
  ما~$N$ صيغتين عاديتين مختلفتين~$N'$ و$N''$ نتجتا من متتاليتي الاختزال
  \begin{align*}
    N & = N_1' \redone N_2' \redone \dots \redone N_k' = N' \text{ و}\\
    N & = N_1'' \redone N_2'' \redone \dots \redone N_l'' = N''
  \end{align*}
  (لا بد أن يكون طول متتالية الاختزال~$>0$، وإلا لكان~$N$ في صيغة عادية
  بالفعل.)

  إذا كان~$N_1' = N_1''$ كانت له صيغتان عاديتان مختلفتان ($N'$ و$N''$).
  وإذا كان~$N_1' \neq N_1''$ فبخاصية تشيرش--روسر الضعيفة يوجد~$N'''$
  بحيث~$N_1' \red N'''$ و$N_1'' \red N'''$. ولأن~$N' \neq N''$، فإما
  $N''' \neq N'$ وإما~$N''' \neq N''$. ومن ثم فلأحد الحدين~$N_1'$ أو
  $N_1''$ صيغتان عاديتان مختلفتان. لقد بيّنّا أنه إذا كان لـ~$N$ صيغتان
  عاديتان مختلفتان، وُجد~$N_1$ بحيث~$N \redone N_1$ ويكون لـ~$N_1$ صيغتان
  عاديتان مختلفتان. ومن الواضح أن بوسعنا الاستمرار فننتج
  $N \redone N_1 \redone N_2 \redone \dots$، لكن ذلك مستحيل لأن~$\redone$
  مطبِّعة بقوة.""",'The original contradiction uses two indexed chains, the positive-length parenthesis, a fork at the two first indices and the repeated construction of an infinite chain. Remove the replacement argument using U, V, P and W.')
save('STRONG')
