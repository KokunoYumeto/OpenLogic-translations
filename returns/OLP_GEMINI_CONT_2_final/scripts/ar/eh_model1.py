# SPDX-License-Identifier: MIT
"""Restore the accepted scope of the methods and model theory passages, from the post-A edition."""
from eh_repair import *
def change(i,e,b,s,t,why):
 r=ar(i,b)
 if isinstance(s,list):
  for a,x in s:
   assert a in r,(i,e,b,a);r=r.replace(a,x)
 else:
  assert s in r,(i,e,b,s);r=r.replace(s,t)
 ch(i,e,b,r,why)
def rep(i,e,b,why,*pairs):change(i,e,b,list(pairs),None,why)
for rng,why in [((133,136),'Each of the two examples for bracketed terms has the original trailing equals sign before its second row.'),((166,170),'The two competing readings of the bracketless term restore equals signs both before and after the breaks.')]:
 change(203,((126,133) if rng[0]==133 else (158,166)),rng,r'+ 1 \\',r'+ 1 = \\',why)
change(204,16,15,'لكل $k>0$، ','','The induction-step reformulation is printed without a positivity qualification.')
change(204,43,39,'$P(l)$','$P(0)$','The quoted vacuous case uses the value at zero in the source.')
change(206,(310,311),276,'$A ','$x ','The accepted existential gloss ends with an inequality on the variable, despite the earlier reference to the set.')
change(207,134,118,'$x \\notin A \\cup B$','$x \\notin C$','The negated condition refers to a third set in the original proof by contradiction.')
change(208,49,47,'{L_N}','{L}','The signature at the start of the proof has no arithmetic subscript.')
change(208,50,49,r'\Domain{M}^2','M^2','The relation is declared on the square of the plain structure letter in this line.')
change(208,(120,121),118,'$x^*','$x','The inference after excluding equality uses the element itself in English.')
change(208,124,122,' غير قياسية','','The doubly infinite chain claim in the source applies to each block without a restriction.')
change(208,(131,132),(128,129),' و\n  $x \\not\\approx y$','','The block lifting clause has just the element comparison, without a second premise.')
change(208,(139,140),136,r'\lexists[x]',r'\lforall[x]','The printed formalization of division by two has two universal quantifiers.')
change(208,(142,143),140,r'، كما أن~$x \prec y$','','The additional comparison at the end of the nonstandardness argument is absent from the accepted text.')
change(208,(170,173),(167,169),[('$\\Struct{M}_2$','$\\Struct{M_2}$'),('فالجزآن','وبالفعل، يمكن تعريف تماثل~$h$ كما يأتي: الجزآن')],None,'The construction explicitly introduces the isomorphism and the second structure name includes the index in the argument.')
change(208,(220,221),210,r'لاختزال~$\Struct{M}$ إلى لغة الترتيب',r'لـ$\Domain{M}$','The hint asks for an automorphism of the domain without specifying an order reduct.')
change(209,68,63,'$n=2r+1$','$n+1=2r$','Restore the original indexing for the even back step in the construction.')
ch(209,(94,99),(87,97),r"""  نبيّن بالاستقراء على الـ!!{formula}s أنه إذا كانت $a_1$، \dots، $a_n$
  و$b_1$، \dots، $b_n$ بحيث يوجد تشاكل جزئي $p$ يرسل كل $a_i$
  إلى $b_i$، وكان $s_1(x_i)=a_i$ و$s_2(x_i)=b_i$ لكل $i=1$، \dots،~$n$،
  فإن $\Sat{M}{!A}[s_1]$ إذا وفقط إذا كان $\Sat{N}{!A}[s_2]$.
  وتعطينا حالة $n=0$ أن $\Struct{M} \elemequiv \Struct{N}$.""",'The induction argument starts from two tuples and a partial isomorphism. The choice of a family and the additional case analysis were inserted locally.')
ch(209,(125,128),(123,125),r"""  !!{function}s. لكل $n \in \Nat$ لا يوجد، حتى التكافؤ المنطقي، إلا
  عدد منتهٍ من !!{sentence}s الرتبة الأولى في الـ!!{language}~$\Lang{L}$ التي لا تزيد
  رتبة كمها على~$n$.""",'The finite-rank proposition is about sentences alone. A local strengthening gave formulas on fixed lists of free variables.')
change(209,132,129,'، مع إثبات الدعوى في آن واحد لكل $k$','','The proof is just induction on the rank in English.')
rep(209,(150,152),(148,150),'The atomic clause refers to the first variables through the rank index without a separate length parameter.',('طول المتتاليتين~$k$، وكان\n','\n'),('$x_k$','$x_n$'))
ch(209,(168,170),(167,168),r'  $I_n(\mathbf{a},\mathbf{b})$، فإن لكل $!A$ تحقق','The back-and-forth theorem uses only a rank bound. The added length and free-variable restrictions belong to a proposed revision.')
ch(209,(179,183),(178,183),r"""  تحققان الـ!!{formula}s نفسها التي لا تزيد رتبة كمها على~$n$.
  ولإثبات العكس نستقرئ على $n$، مستعملين
  \olref{prop:qr-finite}، التي تضمن أنه، لكل $n$، لا يوجد إلا عدد منتهٍ
  على الأكثر من الـ!!{formula}s غير المتكافئة ذات رتبة الكم تلك.""",'The induction cites finiteness of inequivalent formulas at the stated rank, without a fixed list of free variables or equivalence classes.')
ch(209,(199,203),(198,203),r"""  خذ $a \in \Domain M$. ولتكن $!T^a_n$ مجموعة الـ!!{formula}s
  $!B(x,\mathbf{y})$ التي لا تزيد رتبة كمها على~$n$ وتحققها
  $\mathbf{a}a$ في $\Struct{M}$. وبما أن $!T^a_n$ منتهية، جاز أن
  نفترض أنها !!{formula} واحدة من الرتبة الأولى. يترتب أن $\mathbf{a}$ تحقق""",'The argument takes the whole set of satisfied formulas and asserts its finiteness, without passing to representatives.')
change(209,(208,209),(208,209),'؛ إذ تشمل الممثلين\n  المختارين ممثل فئة كل صيغة صادقة أو نفي صيغة كاذبة','','The sentence about chosen representatives was added as a justification for the alternate argument.')
change(211,(95,96),93,r"\Atom{P'}{c_1,\dots,c_n}",r"P'c_1\dots c_n",'The primed consequent of the defining entailment uses the bare predicate and constants.')
change(211,(111,112),108,r'\models',r'\Entails','The final condition on an expansion uses the entailment sign in the accepted definition.')
change(212,(41,43),(40,41),"{L}'_","{L}_",'The two enumerations refer to the original languages before expansion.')
for b,e,l,g in [(49,(49,53),'A','Gamma'),(57,(54,58),'B','Delta')]:
 change(212,e,b,r'$\%s_{n+1}=\%s_n \cup \{!%s_n\}$'%(g,g,l),r'$!%s_n$ في $\%s_{n+1}$'%(l,g),f'The construction tells the reader to add the enumerated sentence on the $!{l}_n$ side, without defining the successor by an equality.')
 ch(212,e,(b+3,b+5),ar(212,b+3).split('. وإذا')[0]+'.',f'The witness addition closes the $!{l}_n$ case. There is no further instruction for the separable alternative.')
rep(212,(131,133),(135,136),'The primes and subscripts in both maximality assertions are part of the language command argument.',*[("{L}'_"+d,"{L'_"+d+'}') for d in '012'])
change(212,173,176,r"h[\Assign{P}{M'_1}]",r"h(\Assign{P}{M'_2})",'The image formula refers to the second expanded structure and round parentheses before explaining the tuple condition.')
ch(212,(184,187),(188,190),r"""$\Struct{M'_1}$ في جميع !!{formula}s~$\Lang{L'_1}$، وتوافق
$\Struct{M'_2}$ في جميع !!{formula}s~$\Lang{L'_2}$. وبوجه خاص،
$\Struct{M}\Entails\Gamma^*\cup\Delta^*$، ومن ثم
$\Struct{M}\Entails!A$ و$\Struct{M}\Entails\lnot!B$، ومن ثم""",'The end of the proof uses both expanded languages, a claim about the whole union, and two subsequent entailments.')
change(214,(74,75),72,'!H',r'\delta','The second entailment after contraposition names the lower-case Greek letter in this step only.')
if __name__=='__main__':output('REPAIR_MODEL1.tsv')
