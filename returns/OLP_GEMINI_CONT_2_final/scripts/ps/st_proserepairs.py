# SPDX-License-Identifier: MIT
"""Manual Pashto changes to passages flagged by asymmetric prose spans."""
from pathlib import Path
import sys,csv,json
from sync_apply import apply
from st_quote import extract,write
D=Path('run/records/ps/prose')
F={i:r for i,r in enumerate(csv.reader(open('run/records/ps/prose/ST_FOCUSED.tsv'),delimiter='\t'),1)}
rows=[];notes=[]
def passrow(i,why):
 r=F[i];notes.append([i,r[2],*r[3:7],'retained',why])
def add(ii,n,m,j,k,a,why):
 if not isinstance(ii,list):ii=[ii]
 i=ii[0];r=F[i];f=r[2]
 en=extract(Path('trees/en',f).read_text(),n,m)
 ps=Path('work/locale/ps',f).read_text()
 old=extract(ps,j,k)
 assert old and ps.count(old)==1,(i,ps.count(old))
 after=old
 if isinstance(a,str):after=a
 else:
  for x,y in a:
   assert after.count(x)==1,(ii,x,old)
   after=after.replace(x,y)
 assert old!=after
 for ix in ii:
  rr=F[ix];assert rr[2]==f
  notes.append([ix,f,*rr[3:7],'restored',why if i==ix else 'Same contiguous restoration with span '+str(i)+', checked through the end of source line '+rr[4]+'.'])
 rows.append(['ps',f,j,*[json.dumps(s,ensure_ascii=False)for s in (en,old,after)],'missing or divergent passage',why,'Prose spans '+','.join(map(str,ii))+f' English lines {n}-{m}'])
def clip(i,n,m,j,k,keep,why):
 r=F[i];old=extract(Path('work/locale/ps',r[2]).read_text(),j,k)
 add(i,n,m,j,k,old[:old.index('۔',old.index(keep))+1],why)
clip(1,141,143,147,156,'استقرا','The sole induction sentence is followed by six worked valuation cases absent from the accepted proof.')
clip(2,56,58,63,73,'استقرا','The uniqueness proof ends after the induction instruction, before the added analysis of variable, pair and application types.')
add(3,171,175,175,199,r'وروستي حالت کښې هغه حالت نۀ شمېرو چې $\beta$ صفر پرېکون وي)۔ خو دا بيا هم تاسو ته پرېږدو۔','The text leaves the other cut operations to the reader. Restore this instruction where the edition supplied arguments for negatives, products, inverses and field laws.')
clip(4,38,40,39,51,'لپاره','The first item infers arbitrary entailment directly from axiom validity, with no separate verification of each connective schema.')
add(7,165,167,174,183,'تمرين۔','The ordered field proof consists solely of the exercise instruction. Its worked reciprocal construction was supplied by the edition.')
add(8,150,152,149,157,'بيا ووايئ','The order definition follows positivity immediately. A further characterization by eventual uniform bounds and its proof intervened.')
clip(14,175,177,184,184,'subseteq','The displayed inclusions close the parenthetical reminder before the invalidity conclusion, without a reduct and assignment argument.')
clip(17,75,78,50,50,'څرګنده','The first cut-tree argument ends once the two properties are asserted. The instructions for fresh constants and renaming add several further cases.')
add(18,64,66,67,73,'  تمرين۔','Persistence in the relational model section is assigned as an exercise. The structural induction and connective cases supplied a solution.')
clip(22,14,16,15,19,'ښيي','The first example introduces a closed tableau and immediately shows it. Its line-by-line explanation of the three branches was added.')
passrow(26,'The definition places the context before the term in Pashto. Type preservation and the following proposition line up after that reordering.')
add(40,131,131,142,146,r'  \item !!{derivation} په $\Intro\lnot$ پاے ته رسېږي۔ تمرين۔','The last negation introduction case is an exercise and does not furnish a possible-worlds argument.')
passrow(41,'Reversing the premise and the proved absurdity reflects the Pashto word order. The following minimal logic paragraph and the systems discussed all have English counterparts.')
add(43,132,132,147,151,r'  \item !!{derivation} په $\Elim\lnot$ پاے ته رسېږي۔ تمرين۔','The elimination item labels the task as an exercise in place of a proof using reflexivity.')
def drop(i,n,m,j,k,why):
 f=F[i][2];s=Path('work/locale/ps',f).read_text()
 for first,last in [(j-1,k),(j,k+1)]:
  if s.count(extract(s,first,last))==1:
   add(i,n,m,first,last,extract(s,first,first) if first<j else extract(s,last,last),why);return
 raise ValueError(i)
drop(47,115,116,74,74,'The second cut tree goes straight to the case split. Its expanded discussion of weakening, substitution and contraction is absent.')
clip(50,45,49,51,53,'الګوريتم','The chapter closes on existence of the decision algorithm. The bounded enumeration instructions went beyond that claim.')
add(67,27,29,30,34,r'''        $\sigma \in V(p)$ وي، يعنې $\Delta(\sigma) \Proves
        \indfrm$۔}''','The atomic case gives the equivalent derivability claim directly. An intervening argument about membership and closure was additional.')
drop(71,49,51,53,55,'The restricted valuation display ends the definition before any proof that the restrictions preserve accessible worlds.')
drop(72,84,87,88,91,'A separate empty-succedent variant had been inserted between the proof tree and the warning about the translated multiset.')
add(77,64,66,64,67,r'''ئې يو !!a{element} دے، يعنې $\ran{f}\cup \{o\}$۔ نو $\closureofunder{f}{o}$، چې د دې \emph{ټولو}''','The example of a closed set leads directly to existence of the intersection, without an extra Separation construction.')
def exercise(i,n,m,j,k,why):
 old=extract(Path('work/locale/ps',F[i][2]).read_text(),j,k)
 add(i,n,m,j,k,old.split('۔')[0]+'۔ تمرين۔',why)
exercise(79,181,182,201,204,'The true conditional tableau case calls for an exercise. Its separate prefix accessibility argument supplied the answer.')
clip(86,139,141,160,162,'تعريف','The problem ends with its instruction about the primitive negation clause and adds no reporting requirement about open assumptions.')
add(87,84,85,69,69,r'\item $\Gamma^*$ اعظمي دے۔','The maximality item simply states the property. It had included both the enumeration argument and the contradiction from proper extension.')
clip(89,75,77,81,82,'نقلونو','The multiplicity estimate ends before the next contraction case. The edition supplied a convention about adding copy counts.')
exercise(96,129,130,139,142,'The false negation item assigns an exercise. An extension of the interpretation to a fresh prefix gave a solution.')
add(98,160,162,158,161,r'د $\Rat$ يو ناتش خاص فرعي سټ دے۔ اوس فرض کړئ د ځينو','The proof passes from the nonempty proper subset claim to the strict inequality. Witnesses for nonemptiness and the upper bound were added.')
clip(99,36,38,27,27,'Setabs','The substitution lemma concludes with its set-builder expression. The treatment of repeated context members was additional.')
add(103,176,185,194,206,r'''د کوشي د لړيو هر ناتش سټ چې پاسنی حد لري،
تر ټولو لږ پاسنی حد هم لري۔
\end{thm}

\begin{proof}[د ثبوت خاکه] فرض کړئ $S$ د کوشي د لړيو هر داسې ناتش سټ دے چې پاسنی حد لري۔ نو داسې $p \in \Rat$ شته چې $p_{\Real}$ د
$S$ پاسنی حد دے۔ يو $r \in S$ واخلئ؛ بيا داسې $q \in \Rat$ شته''','Both the theorem and sketch quantify over sequences. The edition substituted equivalence classes and introduced an argument with rational endpoints before choosing the bounds.')
clip(110,57,59,63,66,'ثابت','The restriction problem asks only for the referenced proof. The added structural induction and persistence hints disclosed its method.')
add(111,50,52,58,60,r'        \{!B\} \Proves/ !C$ هم وي۔ څرنګه چې','The passage continues from nonderivability to the indexed pair without an intervening conditional introduction argument.')
add(119,92,95,99,102,r'\subset \Prop{X}{!B}$ پوره کړي۔ له همدې څخه زموږ تعريف راځي۔','The conclusion invokes the definition after the inclusion. An extra pointwise reformulation and interior construction lengthened it.')
add(126,148,151,141,145,'نور حالتونه په ورته استدلال ثابتېږي۔','The formation sequence proof dispatches the other cases by parallel reasoning. An added worked negation and binary case had replaced that statement.')
add(130,111,116,89,89,[('، ځکه اشتقاق يوازې متناهي فرضونه کاروي','')],'The compactness proof presents the equivalences directly. A separate justification using the number of assumptions was interpolated.')
passrow(136,'The same sentence begins the compactness equivalences in both texts. The later inserted justification in this sentence is handled under span 130.')
add(132,73,77,64,73,r'''ځکه چې $3^{\log_3 x} = x$۔

شهودي منطق د داسې استدلال د بيانولو دپاره جوړ شوے دے چې د لومړي ثبوت غوندې ګامونه پکې روا نۀ وي۔ د داسې $x$ شتون ثابتول چې~$!A(x)$ پوره''','After the logarithm equality, the source describes what intuitionistic reasoning excludes. Two additional irrationality proofs and a replacement discussion of excluded middle displaced that sentence.')
add(133,163,165,168,168,r'  \olref{lem:G3c-invert} ثبوت ته ورته دے۔ د استقرا په ګام کښې','Induction follows the analogy with invertibility immediately. The preliminary regularity assumption and eigenvariable renaming justification were extraneous.')
add(148,83,84,68,68,r'\item $\Gamma^*$ سازګار دے؛','The consistency entry is a bare claim in the list, before the maximality item. A finite-assumption argument had supplied its proof.')
clip(134,141,144,138,140,'جوړونه','The conclusion states that the result is a construction. There is no further composition with an empty function before negation.')
drop(138,139,141,154,154,'The translated conditional case ends with the resulting proof. The sentence counting the context of the inserted branch was additional.')
drop(146,65,68,67,67,'The prefix accessibility equivalence closes this introduction without a separate observation about further worlds in a model.')
passrow(153,'The argument and restriction set precede the name in the Pashto definition. The displayed graph, application and alternative image terminology all match lines 81–89.')
drop(156,93,96,102,102,'The assignment of constants is followed by the next cases. A requirement about larger indices for every premise was inserted here.')
exercise(157,179,180,197,199,'The true disjunction exercise had been replaced by a solution choosing the true member in the same world.')
passrow(159,'The subproof appears before its labelled assumption in the Pashto conditional. The ensuing major premise and last inference still give the same cut criterion.')
add(161,122,124,115,119,r'بايد وارزوو چې $\Realequiv$ د هم ارزښتۍ اړيکه ده؛ او همداسې ده۔','The source calls for checking the equivalence relation and asserts the result. The extra proof by symmetry and a triangle inequality displaced that request.')
passrow(167,'The shifted axiom and subproof order spans the next paragraph in the alignment. Both texts retain the incomplete conditional before the branch definition.')
clip(175,152,155,159,159,'راکمولو','The quotation identifying the unused term goes directly to the conclusion for every term. An added fairness argument intervened.')
drop(183,137,140,137,137,'The two injections are already given by their ordered pairs. The source proceeds to composition without a summation about the tags.')
passrow(190,'The editorial comparison of the two diagonal arguments places the cross-reference before the two comparatives in Pashto and after them in English.')
passrow(195,'The two active occurrences of the universal left rule are named together immediately before the marking instruction. Both are present in clause three.')
passrow(196,'The stage number comes before the indexed tree in Pashto. The constants and the next-stage instruction are unchanged in substance.')
add(197,76,78,78,79,r'وي چې $\Prop{X}{!A} \subset \Prop{X}{!B}$ وي؟ د هر $!A$','The topological question has neither the added all-models qualifier nor the ensuing explanation about self-entailment and equality.')
passrow(203,'The discharge label follows the subproof name in the Pashto context. The restriction on active assumptions and the axiom replacement both correspond.')
passrow(207,'The domain of the order appears before its three defining properties in Pashto. The parenthetical explanation belongs to the accepted definition.')
passrow(209,'The binary-string example places the set expression last and thereby moves the anchor into the footnote. Both the example and its qualification are present in the source.')
add(210,138,141,135,136,r'''له دې امله $f$ دا خاصيت هم لري چې \emph{که} $M_1$، \dots، $M_n$ په ترتيب''','The accepted proof ascribes another property to the same function. The translation had introduced a different function on an empty domain.')
add(243,186,188,209,211,r'د \olref[int][tab][sou]{thm:tableau-soundness} ثبوت بشپړ کړئ۔','The exercise asks for completion of the soundness proof in general. Its replacement specified four cases and a detailed reporting task.')
drop(253,26,30,31,32,'The normalization hypothesis leads directly into the zero-length case. A second explanation of the length measure had been inserted.')
add(255,59,60,65,68,r'''په اسانۍ سره ارزولے شو چې $R$ په رښتيا جزئي ترتيب دے۔ د~$V$ د يورخيزې زياتېدنې شرط هم پوره دے۔ ځکه چې $\Delta(\sigma)''','Restore the easy verification statement. The prefix argument about equal lengths and terms had replaced this short observation.')
add(259,110,111,116,117,r'  دے۔ نو \olref{defn:prime1} پوره کېږي۔','Consistency leads immediately to the first prime condition, without a proof by explosion.')
add(261,61,64,59,60,r'''د دواړو غړو جوړونې هم لرو: $N_1$ د~$!A_1$ او $N_2$ د~$!A_2$
جوړونه ده۔''','The two constructions conclude the explanation before the conditional subsection. An extra description of the projection rules followed them.')
add(263,209,211,218,218,[('لومړے د ثبوت ځانګړي متغيرونه داسې تازه کوو چې په ورزياتېدونکي فورمول کښې نۀ راځي۔ ','')],'The weakening claim is proved directly by induction. An added instruction to freshen eigenvariables intervened before that proof.')
add(277,65,69,67,71,r'''  هر شهودي بديهي اصل يو کلاسيک بديهي اصل هم دے، نو په شهودي
  منطق کښې هر !!{derivation} په کلاسيک منطق کښې هم !!a{derivation} دے۔''','The proof claims direct inclusion of axioms and derivations. It had been replaced by validity, completeness and line-by-line simulation.')
add(280,71,74,75,77,r'''نو څانګه يوازې هغه وخت تړلې وي چې $*$ تشه
لړۍ وي۔''','The empty sequence condition is about closure of the branch. There is no qualification to these two lines alone or extra example with successive worlds.')
add(284,114,119,111,116,r'''دا ځکه چې شهودي فصل د يوه غړي جوړونه غواړي، خو داسې بيانونه شته
چې دا وخت نه ثابتېدے شي او نه ردېدے شي (لکه د ګولډباخ حدسيه)۔
خو د منځني حالت د ايستلو اصل ردولے هم نۀ شئ،''','The source explains disjunction by the construction of a disjunct and an unsettled conjecture. A two-world countermodel replaced its explanation and transition to nonrefutability.')
drop(289,55,59,64,64,'After the equivalence between conclusions and premises the problem begins. A statement about left and right principal formulas was extra.')
passrow(294,'The condition for choosing a topmost maximal cut is restated after a full stop in Pashto. The definition and the referenced subproof extend over the same inference.')
clip(301,99,107,107,112,'تړلې','The reason for unsatisfiability of closed tableaux leads to the satisfiable tableau case. A new invariant about all intermediate prefixes was inserted.')
assert len({r[0]for r in notes})==len(notes)
write(D/'REPAIR_ST.tsv','edition file line english before after case reason hunk',rows)
write(D/'REVIEW_ST.tsv','span file en_start en_end ps_start ps_end disposition reason',sorted(notes))
print(len(rows),'edits',len(notes),'reviews')
if len(sys.argv)>1:apply(Path(sys.argv[1]),D/'REPAIR_ST.tsv')
