# SPDX-License-Identifier: MIT
"""Pashto post-sync corrections. Stage on a disposable copy. Use the supplied English as the authority."""
import re,sys,collections,difflib,shutil,json
from pathlib import Path as P
from st_quote import read,write,extract,edits as quotes,R,a as aligned
import st_audit as A
B=P('st_work_ps')
if not (B/'after/gaps.json').exists():
 shutil.copytree('sync_ps/restored/content',B/'content',dirs_exist_ok=True)
 shutil.copy('trees/ps/COVERAGE.json',B/'COVERAGE.json')
 A.audit(P('trees/en'),B,B/'after',B/'after')
D=json.loads((B/'gaps.json').read_text())
idx={(q['file'],q['kind']):i for i,q in enumerate(D)}
Y={idx[q['file'],q['kind']]:q for q in json.loads((B/'after/gaps.json').read_text())}
edits=[];remarks={}
def pick(i):
 f=D[i]['file'] if type(i) is int else i
 return f,P('trees/en',f).read_text(),(B/f).read_text()
def en(i,b,e=None):return extract(pick(i)[1],b,e or b)
def ps(i,b,e=None):return extract(pick(i)[2],b,e or b)
def offset(t,n):return sum(len(x)+1 for x in t.splitlines()[:n-1])
def edit(i,a,b,e,f,z,reason,case='passage differs from accepted English'):
 file,s,t=pick(i)
 old=t[a:b]; assert old and old!=z and z.strip() and en(i,e,f),(i,old,z)
 edits.append(dict(file=file,start=a,end=b,en_start=e,en_end=f,english=en(i,e,f),before=old,after=z,reason=reason,ps_start=1+t[:a].count('\n'),ps_end=1+t[:b-1].count('\n'),case=case))
def lines(i,a,b,e,f,z,why):
 t=pick(i)[2]
 edit(i,offset(t,a),offset(t,b+1)-1,e,f,z,why)
def drop(i,a,b,e,f,why):
 assert ps(i,b+1).strip() or ps(i,a-1).strip(),i
 if ps(i,a-1).strip():lines(i,a-1,b,e,f,ps(i,a-1),why)
 else:lines(i,a,b+1,e,f,ps(i,b+1),why)
def sub(i,l,e,x,z,why):
 if type(l) is int:l=l,l
 if type(e) is int:e=e,e
 t=ps(i,*l);assert t.count(x)==1,(i,l,x,t)
 p=offset(pick(i)[2],l[0])+t.index(x)
 edit(i,p,p+len(x),*e,z,why)
def frm(i,*why):
 q=Y[i]
 assert len(why)<=min(len(q['en']),len(q['ps'])),i
 for x,z,r in zip(q['en'],q['ps'],why):
  if not r:continue
  assert not re.search(r'\\(text|intertext|emph)\{',x[2]),(i,x[2])
  edit(i,z[3],z[4],x[1],x[1]+x[2].count('\n'),x[2],r,'formula differs from accepted English')
def same(i,r):
 q=D[i]; remarks[q['file'],q['kind']]=r
def original(i,k):
 return aligned[pick(i)[0]][k-1]['target'].replace('\r','')
for r in quotes:
 f=r['file'];s=pick(f)[2];a=s.index(r['before'])
 edit(f,a,a+len(r['before']),r['en_start'],r['en_end'],r['after'],r['reason'],'quotation replaced by a summary')
frm(0,'The forth clause uses the agent set printed beside the world of the first model.','The back clause uses the same printed agent set in the second model.')
drop(1,33,33,32,34,'The list of propositional connectives stops at the conditional before introducing the knowledge operator.')
same(2,'The public announcement truth test was centered to fit the line. Its restriction, negated conjunction and evaluation world agree.')
lines(3,100,102,101,103,en(3,101)+'\n'+ps(3,101)+'\n'+ps(3,102).replace('R^1','R^0'),'Restore the unrestricted natural-number union and the zeroth stage in the recursion for the transitive closure.')
frm(4,'The decision predicate uses the second program index for the membership test.','The accompanying definedness claim names the second indexed program.','The computability inference invokes the same second-index predicate.')
sub(4,(47,48),(46,48),r'$\cfind{d}$ او~$\cfind{e}$ محاسبې په'+'\n'+r'نوبت، يوه يوه ګام، پر مخ بوځئ۔',r'$\cfind{e}$ او~$\cfind{f}$ د درېدو محاسبې ولټوئ۔','The informal search lists the two indices printed after the formal proof and does not specify an alternating schedule.')
sub(4,48,47,r'$\cfind{d}$',r'$\cfind{e}$','The positive outcome of the informal search is attached to the first of the programs it actually lists.')
frm(5,'The illustrative fixed-point equation is printed as ordinary equality.')
frm(6,'For the converse from range to domain, the definedness condition uses the argument directly, without taking a projection.')
frm(7,'Both equalities in the universal-function computation have the ordinary sign.','The fixed-point application and the binary function are joined by the two ordinary equalities in the converse.')
frm(8,'The parenthesis about the only possible value names the deciding function in the accepted paragraph.')
frm(11,'The many-one reduction exercise states its domain and codomain as the two sets themselves.')
frm(12,'The characterization by a domain places the element before the index of its set in the pair.')
frm(13,'The indexed program in the application of the parameter theorem to Rice’s result is equated to the auxiliary function.')
same(13,'The range, constant, total and conditional exercise predicates use translated prose interleaved with nested inline variables. Their inner expressions and the order of the four tests agree.')
frm(14,'The parameterized program returned in the informal description has the first variable printed in the English.','The next sentence describes that same variable as a machine description before the index changes.')
frm(17,'The result of the composition has its final input subscript written with the outer arity.','The name introducing the projection family uses the printed first arity before switching to the example.')
same(18,'The brace on the power tower carries the two original numerals with ځله for the multiplicity. A space before the opening text field prevents its normalization in English.')
lines(19,32,33,51,52,en(19,51,52),'The first two coded symbols are the literal zero and successor letter. The remaining three constructors and their codes already agree.')
sub(20,12,(17,18),'کله چې د~$y$ پر~$x$ وېش د پاتې شوني په ژبه بيانېدے شي او پاتې شونی','د~$x$ پر~$y$ د وېش پاتې شونی','The parenthesis reverses the order of the operands in the first definition and introduces no proviso about a defined remainder.')
sub(20,12,(19,21),ps(20,12).split('وي۔ کله چې~$x>0$')[1].split(r' نو~$x \mid')[0].join(['کله چې~$x>0$','']),r'څرګنده ده چې داسې هر~$z$، که وي، بايد~$\leq y$ وي۔','The stated bound is universal over witnesses. The zero case and its separately chosen witness were a proposed repair.')
sub(20,19,(32,33),'ځکه د~$x$ د مثبت‌والي په فرض که','ځکه که','The exclusion of larger divisors is stated without a further positivity assumption.')
sub(20,27,47,r'\fn{nextPrime}(x)',r'\fn{nextPrime(x)}','The first introduction of the next-prime function encloses its argument in the function-name macro.')
sub(20,34,58,r'\fn{nextPrime}(x)',r'\fn{nextPrime(x)}','The bounded search repeats the same bracketing of the next-prime function on its left.')
sub(21,106,147,'که لړۍ ناتشه وي، نو','نو','The prime-factor estimate applies to the sequence under discussion with no extra nonempty hypothesis.')
frm(21,'The numerical bound is the power of the last prime, without a predecessor conditional.')
drop(21,112,112,153,157,'After giving the bound the source passes directly to bounded search without fixing an alternative empty code.')
lines(21,115,121,162,171,en(21,162,168),'In the concatenation search the bound is strict and the second component test is inside the first quantifier. The next exercise follows the concatenation display immediately. The separate-scope explanation relies on a changed formula.')
sub(22,(22,24),(40,50),ps(22,22).split('ريښې ئې')[1].join(['ريښې ئې',''])+'\n'+ps(22,23,24),r"""له ريښې څخه~$n$ غوټې لرې وي۔ د~$t$ د هغو فرعي ونو لړۍ چې له ريښې څخه~$0$ غوټې لرې دي---يعنې پخپله د~$t$ په ريښه پيلېږي---يوازې له~$t$ څخه جوړه لړۍ ده۔ د~$t$ د~$n+1$ کچې د ټولو فرعي ونو د لړۍ د ترلاسه کولو دپاره، د~$n$ کچې فرعي ونې د هغو ټولو سمدستي فرعي ونو له لړۍ سره نښلوو چې د~$n$ کچې له فرعي ونو راځي۔
  د ټولو د لست د ترلاسه کولو دپاره پام وکړئ: که~$f(x)$ يوه بنسټيزه بازګشتي تابع وي چې د لړيو کوډونه راګرځوي، نو تابع~$g_f(s,k)=f((s)_0) \concat \dots \concat f((s)_k)$ هم بنسټيزه بازګشتي ده:""",'The helper describes subtrees at exactly the indicated distance. It concatenates through the displayed index, without an empty-list convention or a remark on repeated codes.')
frm(22,None,'The initial step returns the transformed first entry. The successor appends the entry at the incremented index.')
lines(24,25,33,23,26,'هم‌ارزښته نۀ دے۔ نو د صدق تابع نۀ دے۔\n\nمونږ دا لرو:','The paragraph ends at failure of truth functionality. Equivalence frames and a reflexivity argument are additions before the list of entailments.')
sub(24,40,33,r'\strictif',r'\lif','The negated antecedent on the non-entailment line has a material conditional, while the next converse line still has the strict one.')
frm(25,'The countermodel specifies a collection of spheres without a world index on the collection letter.','The positive conditional is evaluated using the unindexed model in the last paragraph.','The final failed material conditional uses that same unindexed model at the outer world.')
sub(25,(34,36),(31,32),'په نورو\n  دوو نړۍو کښې د سيمو نظام يوازې د هماغې نړۍ له يوغړې سيمې\n  جوړېږي۔ نو','نو','After the valuations the text identifies the actual world. It supplies no singleton systems for the two remaining worlds.')
sub(25,(65,66),59,'خو يوازې بهرنۍ سيمه د پايلې نفي مني۔\nدغه','خو دغه','The transition names the admitting sphere directly. It does not state a prior uniqueness claim.')
lines(25,70,72,61,62,r'\end{ex}','The counterexample ends with failure at the indicated world. The extra inference about a unique sphere and the contrapositive follows only in the expansion.')
frm(26,'The second premise explicitly carries the negative satisfaction marker, although the sentence describes truth in every world.')
sub(26,(66,67),61,'خو يوازې\n  بهرنۍ کروي سيمه د لومړي مقدم د رښتياوالي نړۍ لري۔ دغه','خو دغه','The final contrast identifies an admitting sphere without a uniqueness assertion about the outer layer.')
sub(26,(71,72),(62,64),'دے۔ نو له لومړي مقدم څخه تر\n  وروستۍ پايلې د واقعيت خلاف شرطي نارښتينې ده۔','دے۔','The text closes with the specified world where material implication fails. It does not draw the extra conclusion in words.')
lines(28,19,25,18,20,ps(28,19),'The quantified deduction argument begins with induction. A new preliminary appeal to transitivity and renaming does not occur there.')
same(30,'The English splits the subject letter from its membership symbol. Pashto keeps them together and states the same subject separately for the axiom alternative.')
drop(32,30,34,27,30,'The definition of derivability ends with the formula concluding the derivation. The finite-witness convention is an extra tagged paragraph.')
sub(32,95,82,'$!B_i = !A$','$B_i = !A$','The transitivity argument uses an unmarked indexed letter for occurrences receiving a new justification.')
drop(39,86,90,84,87,'The introduction to axiomatic rules gives the concluding-formula criterion directly, without additional freshness conditions on a finite subset.')
drop(40,58,58,55,57,'The soundness theorem states the implication without a separate restriction to sentences.')
drop(40,63,70,59,61,'The induction on derivation length is the opening proof step. A separate reduction to closed intermediate formulas changes the proof.')
sub(41,86,87,r'$\tau$',r'$\sigma$','The type variable at this occurrence matches the letter attached to the English argument.')
frm(43,'The injectivity axiom explicitly uses the named successor function in both antecedent terms.')
lines(47,242,256,235,238,ps(47,242),'The conditional induction case is followed directly by the quantified case. The separate tagged biconditional argument and its four references were extra.')

sub(47,267,247,r'\lforall[x][!B(x)]',r'\lforall[x][!A(x)]','The last universal membership statement carries the matrix letter printed in the saturated-instances inference.')
sub(53,(63,64),(62,63),r'له~$0$، $1$'+'\n'+r'يا~$2$ څخه',r'له~$1$، $2$'+'\n'+r'يا~$3$ څخه','The three domain elements in the parenthesis start at one and end at three, in that order.')
frm(55,'The alignment in the function condition closes its outer quantifier parameters before the column breaks.','The injectivity formula closes the outer quantifier parameters on the first line of the multiline display.')
same(60,'In the existential elimination tree the source places assumption brackets outside math and its superscript in a new inline group. The Pashto tree keeps both in one directionally stable group.')
drop(62,49,49,43,45,'The natural deduction proof ends at the satisfaction conclusion for the second term. A reversed version of the rule is not discussed.')
frm(64,'The introductory sequent uses matching terminal indices on the left and right lists.')
frm(65,'The displayed false rule names the full conjunction in the argument of the rule macro.')
lines(68,53,58,50,51,en(68,50,51),'The conjunction proof begins with two bare identity axioms. The two explicit weakening steps were separate added inferences.')
frm(70,'The first empty-succedent exercise premise uses an unnegated right disjunct.','The second exercise premise repeats that same unnegated right disjunct.')
lines(71,13,17,13,17,ps(71,13),'The sequent chapter does not introduce a recursive abbreviation convention at this point.')
drop(72,47,48,40,42,'The identity argument in the sequent system ends after deriving satisfaction. The symmetric rule explanation was appended locally.')
frm(74,'In the second assignment tuple the first displayed term has a generic index.','The first updated assignment is formed from the unindexed assignment in the printed proof.','The second update also has the unindexed assignment as its substitution base.')
sub(75,56,54,r'{M} \\',r'{M} =\\','The line giving the initial compound value terminates in an equality before the aligned expansion.')
sub(76,91,88,r'[s]  \\',r'[s]  = \\','The value of the substituted compound term ends with an equality sign before the next line.')
frm(77,'The indices for the function clause start at zero.','The application in that clause starts with the zeroth selected term.','The induction hypothesis names the language with the zero subscript.','The conjunction case uses the equivalence sign in the printed induction.','The conclusion again names the zero-indexed language.')
same(78,'The closing parentheses after conjunction, disjunction and conditional move inside inline math for directional stability. Their printed grouping is identical.')
frm(80,'The final successor abbreviation in the list omits the object-language prefix used on the preceding symbols.')
frm(81,'The explanation of applying a tableau rule names both the sign and the formula. The second occurrence in the branch condition uses the formula alone.')
frm(82,'The identity inference refers to the assumption at the second term.','The equality following the example uses the pair of term letters in the printed text.')
lines(83,13,17,13,17,ps(83,13),'The tableau rule introduction has no paragraph requiring prior expansion of biconditionals.')
frm(84,'The last element of the finite assumption set has the original index.')
lines(84,100,106,91,95,r"""  \sFmla{\True}{\lnot !A} بدل کړئ، او د فرضونو وروسته پر
  \sFmla{\False}{!A} د~\TRule{\True}{\lnot} د کارونې پايله
  ورننباسئ۔ په زوړ !!{tableau} کښې هره !!{sentence} چې د~$1$ کرښې په
  حواله توجيه شوې وه، اوس د~$n+1$ کرښې په حواله توجيه کېږي۔ که""",'Restore the stated operand of the negation rule and the cited new line number. The added explanation of shifting all later references is absent.')
frm(85,'Branch closure refers to the first and third lines of the preceding signed tableau.')
frm(87,'The added signed formula uses the general sign parameter even though the two earlier assumptions have true signs.')
frm(88,'For the true universal branch the antecedent membership names the second matrix letter.','The false universal branch tests the same second letter at its start.','The contradiction argument denies satisfaction of the printed second matrix under the quantifier.','The repeated denial at the close of the argument uses that same quantified formula.','The final failed instance under the assignment has the second matrix letter as well.')
drop(93,47,47,46,47,'Remove the two additional codes between the array and the variable case.')
sub(95,115,117,'$c$ په','چې په','The relative clause refers back to the constant once, with no additional name.')
sub(95,119,121,'$c$','$a$','Use the letter printed in the comparison of Gödel numbers.')
sub(95,122,124,r'\bexists{j<i}{}\bexists',r'\bexists','The first quantifier rule as printed starts with the bound for the sentence.')
lines(95,144,146,145,147,en(95,145,147),'The accepted derivation test has no positive-length guard.')
sub(95,200,201,r'\fn{hCond}',r'\fn{Cond}','The recursive line calls the printed conditional function.')
lines(95,203,203,204,204,en(95,204),'Reproduce the bound on proof sequences without an added successor or sentence test.')
same(97,'The scanner reads a linebreak spacing option in the introduction and elimination rule table as a display opener. The cells agree.')
lines(97,214,220,218,224,en(97,218,224),'Use the exact grouping of side conditions in the natural deduction derivation test.')
lines(97,280,282,289,292,r"""  فرعي-!!{derivation}s د ګوډل شمېرو لړۍ راکوي۔ د~$\delta$ د فرعي-!!{derivation}s د ګوډل شمېرو هره لړۍ د دې يوه فرعي لړۍ ده۔ د فرعي لړۍ کېدل يوه بنسټيزه بازګشتي اړيکه ده:
  $\fn{Subseq}(s,s')$ هله صدق کوي چې
  $\bforall{i<\len{s}}{\lexists[j<\len{s'}][(s)_i = (s')_j]}$۔ د""",'Restore the subsequence assertion and its stated test, omitting the alternative path interpretation.')
lines(97,285,292,294,302,r"""  $\bexists{j<(d')_0}{d = (d')_j}$۔ نو $\fn{OpenAssum}(z,d)$ داسې تعريفولے شو:
"""+en(97,296,302),'Restore the immediate subtree index, subsequence bound and discharge condition in the definition of open assumption.')
lines(97,315,318,326,329,en(97,326,329),'The proof test in the natural deduction conclusion starts with the derivation conjunct.')
frm(99,'Use the proof predicate printed in the provability condition.')
lines(99,36,36,35,37,'له~'+ps(99,36).split('له~',1)[1],'Remove the additional distinction between the two proof-predicate macros after the quotation.')
same(101,'Pashto guillemets replace English single quotes around the same nested truth assertion. The scanner splits the inner math.')
same(102,'The closing prose parenthesis following the context is outside the inline delimiters in Pashto.')
frm(103,'The diagonal argument applies the unindexed formula to the numeral.','The negated membership test uses that same unindexed formula.')
frm(107,'Restore the displayed order and grouping of the arguments of the step function.')
frm(108,'The representing formula in the opening characterization is unindexed.','The final application is to the second projection itself and uses the printed formula symbol.')
frm(109,'Use the numeral named for the second term.','Restore the printed order of the summands of the successor identity.','The accepted contradiction cites the negated zero identity.','The cited arithmetic axiom at the contradiction is the third.','Use the same third axiom in the following inference.','The negated bounded quantifier has the source argument grouping.','The unbounded existential in the last case takes the exact source arguments.')
lines(109,151,151,149,151,ps(109,151).split(' په دغه بهرنۍ')[0],'The paragraph ends with the negated inequality without a new account of successor cancellation.')
frm(111,'Use the printed metavariable in both positions of the set comprehension.')
same(112,'The split item is prose nested in the provability set display. Pashto translates the clause about provability in first-order logic.')
frm(113,'The positive separability chain starts with the numeral and uses the printed code term.')
sub(113,64,65,'S(n)',r'S(\num n)','The negative separability chain starts with the negated numeral instance.')
frm(114,'The first inseparability implication chain starts with the numeral as printed.','The second chain negates the numeral instance as printed.','Use the hash notation and numeral in the separating relation.')
lines(115,27,27,28,30,r'د ثبوت دپاره د وروستۍ قضيې په ثبوت کښې يو لږ بدلون بس دے؛ د يوې ضدبېلګې په وسيله د~$\Th{Q}$ او~$\Th{\bar Q}$ بېلوالے ترلاسه کولے شو۔','Replace the expanded independent interpretability argument with the source reference to modifying the preceding proof.')
lines(116,21,21,21,22,r'جملو~$y$ د (کوډونو) سټ دے چې په~$\Th{Q}$ کښې د~$y$ يو ثبوت~$x$ شته:','State explicitly which sentence is proved and in which theory.')
lines(116,23,23,24,24,en(116,24),'The proof-set display uses the plain initial on the left.')
sub(116,30,29,r'\leq_m \Th{Q}',r'\leq_m Q','The destination of the reduction is printed as the plain letter.')
lines(116,51,56,49,51,ps(116,51,56).split(' د فورمول جوړول')[0].replace('!A_T','T'),'Restore both occurrences of the relation in the final reduction and remove the appended construction commentary.')
frm(117,'The repeated first conjunct follows the accepted example.','The function named in the proof interpretation is the one printed there.','Use that same function in its application to the list of terms.')
frm(119,'The implication condition has the source inclusion sign.','Use the corresponding inclusion in the displayed semantic consequence.')
frm(120,'The second listed pair carries the second index.')
lines(121,24,75,23,43,original(121,7)+'\n\n'+original(121,8).replace('منجمده سرچينه وايي چې پر','پر').split('  دا ئې لوستونکي')[0]+r"""  دا لوستونکي ته د تمرين په توګه پرېږدو۔
\end{proof}

"""+original(121,9),'Restore the finite model constructed from propositional variables, the induction claim and the assigned exercise. Remove the substitute filtration proof.')
frm(122,'The condition on the index is strict in the accepted construction.','The displayed entailment names the next stage before the union.')
frm(124,'Use the two conjunction letters printed in the semantic inference.','The context extension is printed without singleton braces.')
frm(125,'The truth lemma names the prime set without an explicit argument.')
frm(126,'The first conditional tableau rule uses the printed order of the arguments.',None,None,'The used prefix carries the first signed formula as printed.','The second used-prefix branch carries the other printed sign.','The false conditional rule also has the printed argument order.')
lines(126,98,101,92,93,r"""څانګو کښې په ترتيب $\sFmla{\True}{!A}[\sigma.{*}]$ او
$\sFmla{\False}{!B}[\sigma.{*}]$ ورزياتولو غځوي۔""",'The two extensions use the signs and conjunction printed in the rule description, with no added semantic justification.')
frm(127,'The first accessibility condition names the new numeric extension.','The associated edge uses the numeric extension at its endpoint.','Falsity in the contradiction lacks an explicit prefix.','Use the printed target of the accessibility relation.','Evaluate the premise at the original prefix.','The antecedent of the disjunction case is unprefixed.','The induction step extends the context with the stated single signed conditional.','The repeated extension in the following argument uses the same signed conditional.','The closing assertion uses the syntactic consequence symbol.')
frm(128,'Use the printed reduction relation in the definition of the combined step.')
frm(130,'The conclusion names the reduct of the first term.')
frm(132,'The premise of the parallel reduction clause uses the source single-step arrow.')
lines(132,84,89,83,85,r"""  د $M \beredpar M'$ د !!{derivation} پر بنسټ استقرا کوو۔

  لومړي څلور حالتونه د \olref[pb]{lem:cont} د حالتونو په شان دي۔""",'Restore the short induction and reference to the first four cases, removing the independent treatment of overlapping reductions.')
frm(134,'Use the accepted single-step arrow for the argument of the application.','The abstracted substitution keeps its second argument unchanged on both sides.')
drop(136,28,28,26,28,'The composition proof ends with the sentence about representing composition and has no further cross-references.')
lines(137,17,29,17,28,original(137,6),'Recover the supplied argument by closure under composition, primitive recursion and search. Remove the additional fixed-point demonstration and external citation.')
frm(139,'The last line of the curried reduction substitutes into the printed body letter.')
frm(141,'The source uses the numeral index stated in its definition of representability.')
frm(144,'The function named as the result in the introductory sentence follows the accepted text.','Use the printed first variable in the recursive step.','Restore the source names of the terms representing the base and step.')
sub(144,36,38,r'v(\vec z)',r'v(u,\vec z)','The auxiliary abstraction applies its second argument to the first argument and the parameter vector.')
drop(145,138,138,138,141,'Remove the appended discussion of ignored partial values and the two references after the pairing proof.')
r=Y[146]['ps'][0]
edit(146,r[3],r[4],63,83,r[2].replace(r'\red',r'\redone',4),'Use the four single-step reductions printed in the addition calculation.')
frm(146,None,'Exponentiation in the separate definition is just the application of the exponent to the base.')
lines(147,40,46,36,41,en(147,36,41),'Use the accepted scope of the outer factorial abstraction without the inserted explanation of grouping.')
sub(147,173,164,'د دې فرق د کتلو لپاره $g$ يو متغير واخلئ۔ $V$','$V$','The paragraph moves directly to the auxiliary term without a new restriction on its argument.')
sub(153,32,28,Y[153]['ps'][0][2],Y[153]['en'][0][2],'Use the nested abstraction printed in the sample partial function.')
sub(153,33,29,Y[153]['ps'][1][2],Y[153]['en'][1][2],'The result of reducing that abstraction is the printed identity term.')
frm(154,'The final recursive-function argument names the source function.')
sub(155,18,19,r'، $x\neq y$ وي،','،','Omit the added inequality from the opening definition of a change of variable.')
lines(155,125,125,125,125,ps(155,125).replace(r'\FV{N}','FV(N)'),'The first case writes the free variable set as a plain function application.')
lines(155,134,134,134,134,ps(155,134).replace(r'\FV{N}','FV(N)'),'Use the same literal notation in the complementary case.')
lines(155,135,143,135,141,en(155,135,141).replace(r'by \olref[sub]{thm:notinfv}',r'د \olref[sub]{thm:notinfv} له مخې'),'Restore the three equalities and keep the Pashto reference to the substitution theorem.')
sub(155,165,(161,162),r'$x \notin',r'$y \notin','Use the letter printed in the first claim of the inverse-conversion lemma.')
lines(155,238,241,233,235,r"""  د~$M$ د جوړښت پر بنسټ استقرا کوو۔
  \begin{enumerate}
  \item $M$ متغير~$z$ دے: تمرين۔""",'Restore induction on the construction and leave the variable case for the reader.')
lines(155,251,292,244,249,ps(155,251).replace(r"\FV{N'}","FV(N')")+'\n'+r"""    په پاى کښې، $\Subst{\lambd[z][\Subst{N'}{z}{x}]}{R}{y}$
    ټاکلے دے، ځکه چې $z \neq y$ او $z \notin FV(R)$ دي۔

    سربېره پر دې، که بل~$N''$ او~$R''$ هماغه شرطونه پوره کړي،""",'Restore the short definedness argument and the second-pair hypothesis. Remove the replacement proof by trees with recorded binders.')
lines(155,293,306,250,262,en(155,250,262).replace('by\n        '+r'\olref{lem:sub:R}',r'د \olref{lem:sub:R} له مخې').replace('by inductive\n        hypothesis','د استقرا د فرضيې له مخې').replace('is of the form $(PQ)$: Exercise.','د $(PQ)$ په بڼه دے: تمرين۔'),'Restore ordinary equalities and the induction citation and leave the application case as an exercise.')
lines(155,311,312,267,267,r'  د \olref[lam][syn][alp]{thm:sub} ثبوت بشپړ کړئ۔','Assign completion of the entire substitution proof.')
lines(155,319,319,274,274,r"  وي چې $\Subst{M'}{R'}{y}$ ټاکلے وي، نو",'Preserve the repeated first-pair definedness condition in the corollary.')
lines(156,14,16,16,18,ps(156,14).split(' دا د تړلي')[0]+' دا مفکوره داسې صوري کوو:','Restore the accepted ending to the conversion introduction without references to later sections.')
frm(159,'Use the term named in the source free-variable clause.')
frm(160,'The first substitution proof gives the free-variable test on the second term.','The application case uses the printed substitution variable.','Restore the displayed membership hypothesis about the abstraction.','Its consequence uses the same letter.')
lines(160,122,125,118,121,en(160,118,121).replace('by inductive hypothesis','د استقرا د فرضيې له مخې'),'The intermediate set differences, parentheses and side condition follow the free-variable calculation as printed.')
lines(160,168,172,164,165,r"""    $\Subst{\lambd[z][N]}{y}{x}$ ټاکلے دے، نو پوهېږو چې
    $z \neq y$ دے۔ نو:""",'The inversion proof cites just the stated inequality before its calculation.')
same(161,'The two indexed representation terms agree. The continuation word was translated after the math delimiters.')
lines(162,99,116,99,99,original(162,13),'The Gödel logic paragraph simply asserts the converse. Remove the finite-variable qualification and counterexample.')
same(162,'The row-break spacing in the Gödel tables is interpreted as an opener. The disjunction and implication tables and the proposition that follows are present on both sides.')
sub(163,17,18,r'0<m \text{ او } n',r'n','Use the source condition on fractions in the infinite set of truth values.')
sub(163,20,21,'n<m',r'n\le m','Use the printed non-strict bound on the finite set numerator.')
lines(164,95,114,96,96,original(164,13),'Restore the unqualified converse in the Łukasiewicz section in place of the finite-variable discussion and added example.')
same(164,'The row spacing between the Łukasiewicz truth tables begins a spurious display. Both tables and the two entailments in the proposition were checked.')
lines(165,21,21,22,22,en(165,22),'The antecedent and consequent in the sequent use the same last index.')
frm(165,None,'The value function in the falsity test has the source subscript syntax.')
frm(166,'The first component is the one cited in the rule description.')
same(167,'The scanner absorbs the translated sentence between the two rule diagrams at the linebreak option. The contraction and exchange expressions agree.')
frm(168,'The premise-set relation uses the printed assignment and consequence symbol.','The failure at the conclusion uses the corresponding crossed consequence symbol.')
same(169,'Two equally spaced table rows absorb the Weak Kleene description in the scanner. The valuation entries are preserved.')
frm(170,'The displayed false conjunction repeats the same ordered inputs.',None,'The negated possibility in the final example takes the value printed in English.')
lines(170,237,237,237,237,'که څه هم','Omit the added computation of the opposite truth value before the conclusion about three values.')
same(170,'The row-spacing command captures following prose in the translated truth-table example. The cells themselves agree.')
lines(171,89,93,87,89,r"""    له مخې~$\pValue v(!A)[\LogKs] = \pAssign v(p) = \pValue {v'}(!A)[\LogCL]$
    دے، چې له دې څخه (الف) او (ب) دواړه راځي۔""",'Restore the complete chain of equalities in the assignment base case instead of a split into input values.')
frm(171,None,'The false conjunction case repeats the first input in the Kleene alternative.','The true conjunction case likewise repeats the first input.')
lines(171,167,167,162,162,r'  \emph{درې ارزښته آر-مينګل}~$\LogRM[3]$ په دې ماتريس تعريفېږي:','Retain the name given to the two-designated-value matrix in the definition.')
lines(171,173,176,168,170,r"""    \item صدق تابعې د لوکاشېوېچ د منطق~$\LogLuk[3]$ له تابعو سره يو شان دي۔
  \end{enumerate}
\end{defn}""",'The definition ends after identifying the truth functions. Remove the added constant specification and external comparison.')
sub(171,179,173,r'\LogLuk[3]^{+}',r'\LogRM[3]','Use the name from the definition in the question about consequence relations.')
frm(174,'The nonemptiness condition in the inference-pattern example uses the printed variable.')
frm(175,'The proof by contradiction states exclusion from the third set.')
sub(176,67,(119,123),r'نو $x^* \prec y$۔',r'نو $x \prec y$۔','The consequence of excluding equality compares the original element.')
sub(176,67,(121,124),'د دغه مخکيني غړي سره مساوات به دواړه په يوه بلاک کښې واچوي۔ په دواړو لوريو دغه ګام هر متناهي شمېر تکرارولے شو۔ نو','نو','After the predecessor comparison the accepted text proceeds directly to the two blocks.')
sub(176,67,124,r'هر \emph{نامعياري} بلاک','هر بلاک','The sentence about doubly infinite chains qualifies every block as printed.')
frm(176,None,'Use the printed universal inner quantifier in the sentence about halving.')
lines(176,84,84,164,166,ps(176,84).split(' که $u')[0]+r' ورته دليل $u \not\approx y$ هم راکوي۔','State the analogous negative conclusion about the second endpoint in place of the added proof.')
frm(179,'The primed predicate in the definability implication uses the source juxtaposition.')
lines(179,124,125,119,120,r"""$!D(P) \Entails \Atom{P}{c_1,\dots, c_n}
\liff !C(c_1, \dots, c_n)$، او د يکنواختۍ او تعميم له مخې هم""",'Restore the exact biconditional and the appeal to monotonicity and generalization.')
def pair(i,a,b,reason):
 e=Y[i]['en'][a];p=Y[i]['ps'][b];edit(i,p[3],p[4],e[1],e[1]+e[2].count('\n'),e[2],reason,'formula differs from accepted English')
frm(180,'The first enumeration uses the first unprimed language.','The parallel enumeration uses the second unprimed language.')
lines(180,90,94,86,98,original(180,10).split(r'\end{enumerate}')[-1].strip(),'Restore both explicit stages of the induction on inseparability, including the two existential qualifications.')
for j,r in enumerate(['first inclusion of languages','second inclusion of languages','first difference of expanded languages','union for the combined model','second-only predicate language','first-only predicate language','transport of the predicate interpretation','common predicate language','languages of the function symbols','first language of agreement','second language of agreement']):
 pair(180,j+14,j+2+(j>=9),'Follow the printed '+r+' in the interpolation proof.')
lines(180,181,181,180,180,ps(180,181).split(' د دويم مدل')[0],'The function clause notes only that constants are handled similarly.')
lines(182,62,62,60,64,'\n'.join(original(182,10).splitlines()[2:7]),'Retain the formula in the common language and the parenthetical comment on several new constants.')
lines(182,72,72,72,76,r"""له لومړۍ څخه د تعميم په قاعده $!G \Entails
\lforall[x][!C]$ لرو؛ او له دويمې څخه د نقيض عکس په قاعده
$\Subst{!C}{c}{x} \Entails \lnot !H$، او له دې څخه هم
$\lforall[x][!C] \Entails \lnot \delta$ ترلاسه کېږي۔
د نقيض عکس بيا کارول $!H \Entails
\lnot \lforall[x][!C]$ راکوي۔ د يکنواختۍ له مخې""",'Restore the two applications of contraposition and the printed lower-case consequent in the intervening entailment.')
lines(182,99,100,100,101,r"""  $\Delta$ بېل کړي وو)۔ که $\Subst{!S}{c}{x}$ ورزياته شي، بيا هم
  د صدق وړ پاتې کېږي، نو~$!C$""",'Restore the precise instance added to the satisfiable set.')
lines(182,103,104,104,105,r"""\item $c$ په~$!C$ کښې راځي، نو~$!C$ د~$\Subst{!C}{c}{x}$ په بڼه
  دے۔ بيا لرو چې""",'The second separation case uses the same letter for the separating sentence and its matrix.')
sub(183,54,(55,57),r"چې~$!E \in L(\Lang{L'})$ او",'چې','The expansion condition requires dependence on a finite reduct without a separate membership requirement.')
lines(183,68,70,69,71,r"""  $\Struct{M}' \models_L !E'$ وي؛ دلته~$\Struct{M}'$ د~$\Lang{L}$
  اړوند~$\Lang{L}'$-!!{structure} دے او~$!E' \in L(\Lang{L}')$ دے۔""",'Use the stated correspondence to the language in the renaming condition.')
sub(183,80,81,r"\Lang{L'}",r"\Lang{L}",'The quantifier property locates the resulting sentence in the original language.')
sub(183,90,(90,91),r'يو نوے~$(n+1)$-ځاييز محمول~$R$','$R$','The relativization property lists new symbols without a separate arity expression.')
pair(183,2,4,'Define the subdomain using the printed interpretation of the predicate.')
pair(183,3,5,'The last relation bound uses the structure letter itself.')
lines(185,79,80,78,80,r"""$\mathbf{a}$ او~$\mathbf{b}$ آيزومورف وي او د
\olref[bas][pis]{defn:partialisom} د مخ او شا شرط پوره کړي۔ اوس""",'The tuples are stated to be isomorphic and to satisfy the back-and-forth condition.')
for k,r in enumerate(['union structure','star on the second domain','outer structure in the figure','language of the structure','first sentence in that structure','second sentence in that structure','countable joint model in the argument','index on the countable model']):
 pair(185,k,k+1,'Restore the name of the '+r+' as printed in the Löwenheim–Skolem argument.')
lines(186,64,64,66,66,en(186,66),'Use the printed membership variable in the second component of the order relation.')
frm(186,None,'Use the positive shift in the stated example of a bijection.')
frm(187,'The standard interpretation table stops after multiplication.','Use the printed empty-set notation for the first word.','Restore the arguments of the word structure operations and the endpoint of their list.','The arithmetic consistency sentence prints one argument inside the proof predicate.')
frm(188,'The provable sentence about increasing a number binds a single variable.')
lines(188,232,234,225,227,r"""$x \oplus y = z \oplus z$ يا
$x \oplus y = (z \oplus z)^\nssucc$۔ عنصر~$z$ د~$x$ او~$y$
«اوسط» دے، او $x\nsless z$ او $z\nsless y$۔""",'The density proof gives the average and the two inequalities, leaving the existence and distinctness arguments to the exercise.')
lines(189,168,168,166,166,en(189,166),'The third addition equation in the non-standard case ends with the printed variable.')
sub(192,55,54,'ناسازګارۍ له تعريفه',r'\olref{prop:consistencyfacts-b} له مخې','Restore the explicit reference to the preceding consistency fact.')
frm(194,'The membership premise in the proof names the bare letter.')
frm(195,'The indicated modal distribution theorem reverses the disjuncts on the right.')
frm(196,'The statement for the serial system uses the logic macro.','The fourth non-derivability statement also names a logic.','The adjacent fifth non-derivability statement follows the same notation.')
same(197,'The condition in the set of canonical worlds renders complete and consistent in Pashto. The nested math marking the system is unchanged.')
frm(199,'Retain the left context and subscript in the non-derivability test.')
frm(200,'The unboxed conditional chain ends at the source index.','The boxed chain ends at that same index.','The final sequent omits an explicit system subscript.')
frm(202,'The finite model property argument evaluates the formula at the printed world.')
frm(204,'The even-world valuation uses the natural numbers.','The valuation at zero-terminated words is the stated comprehension.','Restore the parallel comprehension for words ending in one.')
frm(208,'The defining condition for the boxed formula is given at model level.')
frm(209,'Use the arbitrary formula in the example of the reflexivity condition.')
frm(210,'The second-order definability discussion names the second model using the modal macro.','The formula in the satisfaction predicate is printed without an assignment suffix.')
frm(212,'The entailment argument prints the new model using braces.')
for b,e in [(88,89),(94,94)]:
 lines(213,b,b+1,e,e,en(213,e).replace(' i.e.,',' يعنې،'),'Retain the source scope of substitution in the '+('first' if b==88 else 'reverse')+' order of iteration.')
lines(214,123,123,124,124,en(214,124),'The first line of the biconditional calculation has the conditional sign as printed.')
frm(215,'The boxed negation is denied at model level in this passage.')
frm(216,'The conjunction has no explicit prefix in the branch condition.','Use the printed sign of the consequent branch option.','The false box premise is written as an operator.','The adjacent true diamond premise also omits the operand.','The generated prefix carries a false box.','Its dual carries a true diamond.','The universal branch clause starts with a true box.','Its alternative is a false diamond.','The consequent on each used prefix retains the box.','The dual consequent on each such prefix retains the diamond.','The first negative satisfaction step repeats the first formula letter.','The second negative satisfaction step repeats the first formula letter.','The third negative satisfaction step repeats the first formula letter.','The concluding satisfaction statement has no identity assignment.')
drop(217,246,249,223,225,'The two completeness corollaries are consecutive, without an added Hilbert argument.')
drop(218,17,18,16,17,'The countermodel introduction goes directly from the method to the decision procedure.')
for j,r in enumerate(['sign of the possibility formula','sign of the quoted possibility rule','prefix on the positive atomic formula']):
 pair(218,j,j+3,'Restore the '+r+' in the countermodel example.')
lines(219,165,168,161,162,r"""  $\Log{S5} \Proves \Ax{5}$ ښيي، يعنې
  $\Box!A \lif \Box\Diamond!A$۔""",'Restore the axiom name and displayed implication immediately before the closed tableau.')
frm(220,'The world expression applies the suffix outside the function.','The cited premise of the rule is the printed true box.')
frm(221,'The induction premise uses an unprefixed signed disjunction.','The negative extension at the new world uses the original formula letter.','The positive extension at the new world uses that same letter.','The final assertion in modal soundness uses the printed derivability sign.')
same(116,'The first occurrence of the final existential sentence is centered for line fit. The relation and both numeral arguments agree.')
lines(160,126,126,122,122,en(160,122),'Use the variable named in the side condition after the union calculation.')
sub(183,55,58,r"يوازې د~$\Lang{L'}$ پر",r"يوازې د~$\Struct{M}$ د~$\Lang{L'}$ پر",'Name the structure whose reduct determines the expansion condition.')
frm(265,'Use the equivalence sign printed in the formation-sequence conclusion.')
same(266,'The longer path specifies propositional logic, syntax and semantics. Both branches resolve to the same proposition on semantic facts.')
lines(267,56,57,56,58,r"""\subseteq \Gamma$ دپاره داسې $k$ شته چې $!A^{\ge k} \in \Gamma$ وي
خو د~$n>k$ دپاره هېڅ $!A^{\ge n} \in \Gamma$ نۀ وي۔""",'The finite satisfiability argument gives two explicit membership conditions in the full set.')
same(268,'Compactness and undecidability use the same English theorem key. The Pashto compactness theorem uses its own key, preserving a unique destination.')
frm(269,'Use the terms printed on the two sides of the successor condition defining addition.')
frm(271,'Restore the source injectivity condition and exclusion of a value in the infinity formula.','Restore the starting element and equality in the enumeration formula.')
lines(271,29,29,27,28,r'چې $s(X)$ نامتناهي وي۔','The first cardinality proposition ends with infinitude, with no extra choice argument.')
lines(271,41,41,38,39,r'چې $s(X)$ !!{enumerable} وي۔','The second cardinality proposition ends with enumerability, with no extra orbit argument.')
lines(271,54,62,52,57,r"""$X$ د~$\aleph_1$ اندازه هله لري چې ټول فرعي سټونه ئې متناهي يا
د~$\aleph_0$ اندازه ولري، خو پخپله د~$\aleph_0$ اندازه ونۀ لري۔
نو دا په لاندې فورمول څرګندولے شو:
"""+Y[271]['en'][2][2]+r"""۔ د~$\aleph_2$
اندازه هم په ورته ډول تعريفېږي۔""",'Restore quantification over all subsets and the exclusion of the first infinite cardinal itself.')
frm(272,'Restore the grouping of the second universal clause of the coding definition.','Use the unguarded injectivity test in the second-order Cantor assertion.','Use the subset variable printed in the comparison of codes.','Restore the power-set and countability witnesses in the last proposition.')
lines(272,132,132,119,121,ps(272,132).split(' برعکس')[0],'The continuum proof ends with injectivity without the additional converse construction.')
for k,h in enumerate(['element','relation','function']):
 l=70+k*7
 lines(273,l,l,l-1,l-1,en(273,l-1),f'Use the printed left-hand side of the {h} assignment case distinction.')
lines(273,206,206,202,202,'    '+r'\item '+ps(273,206).split('وي۔ ')[1],'Return the conjunction exercise to its unqualified statement without an added freshness instruction.')
sub(274,35,36,'د دغو لړيو پاتې تعريفونه',r'د $\cardfont{a}$ پاتې تعريف','The last sentence mentions the named cardinal and a singular definition.')
lines(274,72,93,70,80,r"""پر اصلي عددونو د نامتناهيت هاخوا استقرا کوو۔ د استقرا دپاره فرض
کړئ چې که $\cardfont{b} < \cardfont{a}$ وي، نو
$\cardfont{b} = \aleph_{\gamma_\cardfont{b}}$۔ که
$\cardfont{a} = \cardsucc{\cardfont{b}}$ د کوم
$\cardfont{b}$ دپاره وي، نو $\cardfont{a} =
\cardsucc{(\aleph_{\gamma_\cardfont{b}})}=
\aleph_{\gamma_\cardfont{b}+1}$۔ که $\cardfont{a}$ د هېڅ اصلي عدد
تالي نۀ وي، نو څرنګه چې اصلي عددونه ترتيبي عددونه دي،
$\cardfont{a} = \bigcup_{\cardfont{b} < \cardfont{a}} \cardfont{b} =
\bigcup_{\cardfont{b} < \cardfont{a}}{\aleph_{\gamma_\cardfont{b}}}$،
نو $\cardfont{a} = \aleph_\gamma$، چېرته چې $\gamma =
\bigcup_{\cardfont{b} < \cardfont{a}}\gamma_\cardfont{b}$۔""",'Restore the printed cardinal induction including the general hypothesis and both unrestricted unions.')
pair(274,5,4,'The later smaller-cardinal condition has no lower bound in English.')
frm(275,'Use the printed product expression in the correspondence with restrictions.','Restore the printed argument order in the exponentiation law map.')
lines(276,177,177,148,148,en(276,148),'Start iteration at the cardinality itself.')
lines(276,181,188,152,154,r"""$\beth$ ثابت ټکی دے، د هر $A$ دپاره، او په څرګنده $\card{A} < \tau(A)$۔
نو اوس دا بازګښتي تعريف وګورئ:}
"""+en(276,154),'Restore the short fixed-point assertion and start the second sequence at zero.')
lines(276,194,199,159,160,r'نو په وجداني توګه $W$ د ترتيبي عددونو څخه د $\beth$ ثابتو ټکو ته','Remove the new explanation that assumes a fixed point at the first index.')
frm(277,'Restore the family index printed under the finite union.')
frm(278,'Use the stated containing set in the bound on the domain.','Restore the original ordinal variable names and range in the transported relation.')
lines(280,85,88,77,78,r'\rotationsgroup$۔ د $\rotationsgroup_2$ دپاره هم ورته پايله ترلاسه کېدے شي۔','The doubling proof ends with the named second group and an analogous result.')
same(280,'The rotation equivalence test contains an emphasized Pashto equivalent of the English biconditional word. Its mathematical symbols match.')
for j,r in enumerate(['real-valued range in the measure sketch','first indexing set in the rotation argument','second indexing set in the rotation argument']):
 pair(280,2+j,1+j,'Restore the '+r+'.')
lines(281,57,98,48,76,'\n\n'.join(original(281,k).split(r'\textbf')[0].strip() for k in range(13,17)).replace('انتخاب','ټاکنې').replace('د ټاکنې تابعه','د ټاکنې تابعه'),'Restore transfinite recursion, the stopping convention, injectivity argument and the later Hartogs reference instead of the bounded construction.')
same(281,'The description of the least member is translated within a text command containing a nested inline order. The underlying choice term agrees.')
frm(283,'Use the ordered-pair domain restriction in the printed reverse lexicographic definition.','Restore the exact order-type expression for the zero addend.')
sub(284,19,18,r'که $\alpha\neq0$ وي، بيا','بيا','The explicit exponentiation definition follows the comparison without a nonzero condition.')
sub(284,20,19,r'(\beta, \alpha)',r'(\alpha, \beta)','The order type in the initial definition has the arguments in the printed order.')
lines(284,29,35,28,28,'بالکل۔ '+ps(284,35),'The comparison with addition begins immediately after the quotation. Remove the inserted zero-base example.')
sub(284,38,31,r'(\gamma, \alpha)',r'(\alpha, \gamma)','The comparison with multiplication uses the source order of the finite-function arguments.')
lines(284,61,62,53,54,r"""د نامتناهيت هاخوا استقرا په کارولو ثابته کړئ چې که
$\ordexpo{\alpha}{\beta} = \ordtype{\text{finfun}(\alpha, \beta),""",'Restore the unqualified induction exercise with its printed finite-function order.')
lines(285,45,45,45,45,en(285,45).rstrip(),'Use the strict supremum at the limit stage of ordinal multiplication.')
lines(286,85,100,67,76,'\n'.join(original(286,13).splitlines()[3:-1]).replace('وټاکو.','وټاکو۔').replace('دي.','دي۔'),'Restore the isomorphism target and the displayed chain of three equivalences with its three references.')
sub(287,49,30,r'دے})^M',r'دے})^N','The transitivity predicate has the inner relativization exponent printed in English.')
same(287,'The quantified transitivity assertion is set separately for width. Its condition and relativized conclusion agree with the inline English.')
frm(288,'Use the printed stage index in the recursion on witness sets.')
frm(289,'The rank-bound display names the source set in lower case.')
same(289,'Both directions of the equivalence have the Pashto names of Foundation and Regularity in emphasis. Their order is preserved.')
frm(290,'The asserted exclusion uses the ordinal index named in the definition.')
same(290,'The two emphasized axiom names in the implication are localized. Regularity remains its antecedent.')
lines(294,226,274,195,227,'\n\n'.join([original(294,21).split(r'\end{align*}',1)[1].strip(),original(294,22),original(294,23)]),'Restore the recursive definition footnote and both upper-bound arguments with the printed sequence classes and non-strict lower approximation condition.')
drop(296,16,37,16,18,'The technical appendix begins with the ring discussion. Remove the separate calculations proving independence of representatives.')
lines(296,128,130,107,109,r"""	د ترتيبي اړيکو په بحث کښې وصل‌والي ته کله کله \emph{درېګونې}
	وايي، ځکه د هر $a$ او $b$ دپاره $a \leq b \lor a = b \lor a \geq b$ لرو۔}""",'State the printed three-way non-strict disjunction in the connectedness footnote.')
lines(296,153,154,132,132,'يو '+r'\emph{مرتب ميدان} هغه مرتبه حلقه ده چې دا شرط هم پوره کوي:','The field definition proceeds to the inverse condition without an additional distinctness premise.')
same(296,'The alignments name associativity, commutativity, identities, additive and multiplicative inverses in Pashto. The associated equations agree.')
sub(297,99,92,r'\cup 0_\Real',r'\cup 0^\mathbb{R}','Retain the superscripted real zero in the definition of the product of cuts.')
lines(297,103,105,96,96,'د ضرب د نورو حالاتو دپاره لومړے وټاکئ:','The next clause introduces negation. The zero-product comment is inactive in English.')
drop(297,118,122,108,109,'The multiplication cases are followed immediately by the promised checks, with no definitions of division or subtraction here.')
lines(298,58,58,81,81,en(298,81),'The intermediate expansion in the induction example has the coefficient printed in the numerator.')
same(298,'The equation tags contain Pashto instructions. The malformed English article shorthand consumes the next delimiter. Pashto keeps an explicit first schematic formula in the five affected formula segments.')
lines(300,40,43,42,44,r"""	د هرې تابعې $f$ دپاره سټ
	$X$ د $f$ له مخې \emph{بند} هله او يوازې هله دے چې
	$(\forall x \in X)f(x) \in X$ وي۔ اوس د هر $o$ دپاره تعريف کړئ:
	$$\closureofunder{f}{o} = \bigcap\Setabs{X}{o \in X\text{ او }X""",'Restore the unrestricted closure definition and the stated family of sets in its intersection.')
pair(300,3,4,'The closure lemma quantifies over an arbitrary function.')
same(302,'The duplicate English exercise key is disambiguated in the alternative reduction section. The primary reduction exercise retains the short key.')
same(303,'The same two-element set is typeset as math in the Pashto exercise. English has bare braces in prose.')
sub(305,29,30,'$m <','$<','The bound follows the description of the position without repeating its letter.')
sub(305,48,52,'د ناتش ننوت','د ننوت','The initial configuration condition in the definition permits any input.')
drop(305,52,55,54,56,'Remove the additional initial configuration case for an empty input.')
sub(305,73,74,'او که $m=0$ وي نو','ګنې','The left-motion condition ends with an otherwise clause.')
frm(308,'The printed left-moving transition uses the previous position in the unchanged-square condition.')
lines(309,37,37,36,37,r'  \dots, n\}$ واخلئ۔ $n$ دې د~$k$ او د~$w$ د اوږدوالي له دواړو څخه لويه شمېره وي، او داسې وټاکئ:','Use the larger of the two stated values as the finite-domain bound.')
frm(309,None,'Use the state symbol printed in the single-instruction example.','The second successor term has the single prime on its model.','Restore the finite left-move condition and the printed occurrence of the additional constraint.')
lines(309,182,183,182,184,r"""  چې~$n = \max(k,\len{w})$ او~$k$ تر ټولو کوچنی داسې عدد دے چې~$M$
  پر ننوت~$w$ له پيلېدو وروسته له~$k$ ګامونو وروسته درېدلے وي۔
  دا تاييد چې $\Sat{M'}{!T'(M,w) \land !E(M,w)}$ دے، د تمرين په توګه پرېږدو۔""",'Restore the exact bound and leave verification of satisfaction to the reader as directed.')
pair(309,5,5,'Preserve the unprimed problem statement and unmarked second conjunct in the first finite-model exercise.')
pair(309,6,6,'The contrapositive proof assumes a model of the unprimed first conjunct.')
lines(309,202,203,203,207,r"""  بالکل د~\olref[ver]{lem:config} په شان ثابتولے شو چې که~$M$ پر ننوت~$w$
  له~$n$ ګامونو وروسته نۀ وي درېدلے، نو~$!T'(M,w)
  \Entails !C(M, w, n) \land !B(\num{n})$۔ څرنګه چې~$M$ پر ننوت~$w$
  نۀ درېږي، د هر~$n \in \Nat$ دپاره
  $!T'(M,w) \Entails !C(M, w, n) \land !B(\num{n})$۔ پام وکړئ چې""",'The argument states the implication first for a run and then for all natural times, without a new positivity hypothesis.')
lines(309,216,216,219,220,r"  چې که~$M$ پر ننوت~$w$ له~$n$ ګامونو وروسته نۀ وي درېدلے، نو~$!T'(M,w) \Entails !B(\num{n})$۔",'Retain the same time condition in the final verification exercise.')
sub(312,51,52,'~$M$','~$T$','The example of the state predicate calls the running machine by the printed letter.')
lines(312,68,69,69,71,ps(312,68).replace('په پيل کښې','په وخت~$0$ کښې')+'\n'+ps(312,69).split(' د سر د پيل')[0],'The finite configuration description compares the last nonblank position at time zero and the last visited square.')
pair(312,2,0,'The disjunction argument uses the primed state and symbol with the printed tape predicate.')
pair(312,3,1,'The membership premise names the same primed pair.')
pair(312,4,2,'Restore the positive time condition at the induction step.')
pair(312,8,7,'The successor inequality before transitivity is given as a derivability judgment.')
lines(312,199,203,207,211,en(312,207,211),'The left transition uses the printed position and indexed states in the boundary clause.')
lines(312,210,210,218,218,en(312,218),'The first instantiation tests the unprimed predecessor position.')
lines(312,213,216,221,224,en(312,221,223).rstrip()+'\n'+r'\intertext{له دواړو جملو څخه هره يوه دا راايجابوي:}','Restore the indexed states at zero and the source lead-in to the common result.')
lines(312,259,259,268,270,r'د~\olref{lem:config} له مخې، په هر وخت~$n$ کښې، په وخت~$n$ کښې د~$M$ د تشکيل بيان~$!C(M, w, n)$ د~$!T(M, w)$ له خوا ايجابېږي۔ فرض کړئ~$M$ له~$k$ ګامونو وروسته درېږي۔ په هغه وخت کښې به','Restore the unrestricted time statement in the last proof and the repeated configuration time.')
