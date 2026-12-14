# SPDX-License-Identifier: MIT
"""Arabic proposals for the remaining representability and incompleteness differences."""
from eh_repair import *
def change(i,e,b,s,t,why):
 r=ar(i,b);assert s in r,(i,e,b,s)
 ch(i,e,b,r.replace(s,t),why)
change(116,18,18,r' إذا كانت~$\Th{T}$ متسقة','','The opening asserts underivability directly. The inserted consistency proviso is missing from the accepted version.')
change(116,117,119,'L-8','L-9','The final line of Löb’s argument uses the ninth and twelfth numbered lines in English.')
change(117,35,32,r'\OPrf',r'\Prf','The quantified definition of provability refers to the relation name, even though the preceding sentence names its representing formula separately.')
change(118,67,67,r'من~$\Th{T}$','من~$T$','The hypothetical derivation in Rosser’s proof uses the plain theory letter after the preposition.')
change(119,(42,43),40,r'\OProv',r'\Prov','The Peano arithmetic supposition switches to the bare provability command after the displayed conditional.')
ch(119,83,(79,80),r"""  & \qquad\text{بعكس نقيض \olref{G2-8} و$\OCon \ident \lnot \OProv(\gn{\lfalse})$}\notag \\""",'The ninth step cites a defining identity, where the Arabic annotation substituted a provable equivalence and an extra aligned row.')
change(119,102,100,r'\OCon[\Th{T}]',r'\OCon[T]','The general incompleteness statement uses an unstyled theory parameter inside the consistency command.')
change(121,282,260,r' في~$\Gamma$','','The relation definition in the original omits the ambient theory at this point. Its two clauses still include the theory.')
ch(122,(44,49),(40,46),r"""وينتج هذا البناء المثير للاهتمام !!a{sentence}~$!G_\Gamma$ تسمى
\emph{جملة غودل} لـ~$\Gamma$، وهي غير قابلة للبرهنة لأن
$!G_\Gamma$ تكافئ في~$\Gamma$ الدعوى القائلة إن $!G_\Gamma$ غير
قابلة للبرهنة في~$\Gamma$. وينجز البناء ذلك""",'The overview gives the sentence’s self-referential explanation of unprovability. The additional comparison with Rosser and the stronger consistency requirement replaced it.')
change(123,(37,40),(37,39),r'!A_n(\num{n})',r'!A(\num{n})','The mechanical prefixing explanation and membership test both use the unindexed formula, unlike the preceding enumeration.')
change(124,(130,131),130,r'!A_{\Char{=}}','!A_=','The unequal-input case has equality itself as subscript rather than the characteristic function symbol.')
change(126,(18,19),19,r'\Th{Q}','Q','The opening inequality lemma uses the plain theory letter in the first displayed consequence.')
change(126,24,24,r'\Th{Q}','Q','The induction target repeats that same unstyled theory argument in the formal disequality.')
ch(126,(88,92),(84,89),(88,92),'Restore the nested existential syntax and the original scope of the conjunction in the formula representing composition.')
change(127,(178,180),182,'على~$c$',"على~$c'$",'The proof explicitly generalizes on the primed expression in this direction of the induction.')
ch(127,215,(220,225),r"""  \intertext{وإذا كان $f(n)=m$، فإن $g(k,n)\neq0$ لكل $k<m$. ولذلك}""",'The source proceeds directly from nonvanishing to the negated instance. Remove the added uniqueness derivation and its cross-reference.')
ch(127,(241,242),(254,256),ar(127,254)+'\n'+ar(127,256),'The closing correction comment described a uniqueness argument that is absent from the accepted proof.')
change(129,(14,15),14,r'h(\vec x,y)',r'h(x,\vec z)','The function’s argument names in the opening prose differ from the later recursion equations. Preserve that distinction.')
change(130,19,17,'!A_f(','!A(','The initial existence claim names an unsubscripted formula before the subscripted version in the lemma display.')
ch(130,(35,36),(33,34),'$'+ar(130,34),'The universal uniqueness statement follows the second reference directly in English, with no additional provability prefix.')
change(130,(99,100),97,r'!A_f(\num{n_0},\dots,\num{n_k},\num{(s)_1})',r'A_f(\num{n_0},\dots,\num{n_k},(s)_1)','The informal restatement uses an ordinary formula letter and the raw pair projection as final argument.')
ch(130,(108,111),(108,110),ar(130,108)+'\n'+ar(130,110),'The correction note after the minimization display no longer describes the notation in the lemma or example.')
ch(131,(59,60),(58,59),r"""$\Th{Q}\Proves\eq[t_1][\num n_1]$، و
$\Th{Q}\Proves\eq[t_2][\num n_2]$.""",'In both induction hypotheses the indices follow the numeral command as separate subscripts.')
change(131,116,117,r'\num m',r'\num n','The equality case repeats the first numeral for the second term in the accepted lemma.')
change(131,131,131,r"{\num k}'+\num n",r"\num n+{\num k}'",'The left addend in this equality is the base numeral, with the successor in second position.')
ch(131,(146,148),(147,149),ar(131,(147,149)).replace(r"\eq[z']",r"\eq/[z']").replace('!Q_2','!Q_3'),'Restore the disequality sign in the first case and the cited third axiom in both contradictions.')
change(132,(33,35),34,'!!a{sentence}','!!a{formula}','The complement characterization in the accepted proof is stated about a formula, not restricted to the term sentence.')
for i,e,b,n in [(134,60,55,'the affirmative reduction for extensions of Robinson arithmetic'),(134,65,60,'the negative reduction before consistency is used'),(135,36,35,'the positive separating-set calculation'),(135,41,40,'the negated condition for membership in the complementary set')]:
 change(i,e,b,'S(n)',r'S(\num n)','The English uses a numeral argument in '+n+'.')
change(135,45,44,'!D_S(u)',r'!D_S(\num u)','The final equivalence retains the numeral wrapper within the code of the representing formula.')
ch(136,(48,51),(48,53),r"""$\Th{Q}$ الصيغة $\lexists[s][T(\num x,\num x,s)]$. ومن ثم تكون
الدالة $f$ التي ترسل $x$ إلى (شفرة) الجملة
$\lexists[s][T(\num x,\num x,s)]$ اختزالًا لـ$K$ إلى""",'The closing reduction names the relation itself twice inside the existential sentence, without the additional formula marker or display break.')
if __name__=='__main__':output('REPAIR_INC.tsv')
