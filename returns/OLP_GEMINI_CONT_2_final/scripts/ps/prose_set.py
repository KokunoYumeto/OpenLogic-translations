# SPDX-License-Identifier: MIT
"""Manual readings of flagged Pashto set theory and second-order logic spans after batch K."""
from edits import *
from sync_ledger import change
flags=[z for z in csv.reader(open('st_work_ps/focused.tsv'),delimiter='\t') if z[2].split('/')[1] in ('set-theory','second-order-logic')]
results={};ops=[];seen={}
def line(k,i):
 return (root/flags[k-1][2]).read_text().splitlines()[i-1]
def start(k,i):
 t=line(k,i);assert '۔' in t
 return t[:t.index('۔')+1]
def retain(k,why,action='retain'):
 z=flags[k-1];assert k not in results
 results[k]=[k,z[2],z[3]+'-'+z[4],z[5]+'-'+z[6],action,why]
def edit(k,a,b,t,why,span=None):
 z=flags[k-1];f=z[2];s=seen.setdefault(f,(root/f).read_text())
 p='\n'.join((root/f).read_text().splitlines()[a-1:b])
 if not t:p+='\n'
 assert s.count(p)==1 and p!=t,(k,a,p[:55],s.count(p))
 x,y=span or (max(1,int(z[3])-2),int(z[4])+2)
 en='\n'.join((EN/f).read_text().splitlines()[x-1:y])
 ops.append(change(f,s[:s.index(p)].count('\n')+1,en,p,t,why,'Set theory and second-order logic '+str(k)+', English '+str(x)+'–'+str(y)))
 seen[f]=s.replace(p,t)
 retain(k,why,'repair')
def emit():
 dump(D/'prose/REPAIR_SET.tsv',list(ops[0]),[list(x.values()) for x in ops])
 dump(D/'prose/REVIEW_SET.tsv','index file english_lines original_pashto_lines action reason'.split(),[results[i] for i in sorted(results)])
 print(len(ops),'edits,',len(results),'decisions. Outstanding',sorted(set(range(1,len(flags)+1))-results.keys()))
edit(1,45,52,start(1,45),'The product-rank answer stops at the reference to the tuple exercise. It does not expand into separate limit, successor and empty-factor cases.')
edit(2,62,80,'','The natural-number definition leads straight to the earlier notation for the sets. An induction on transitivity and an injection missing the empty set had intervened.')
edit(3,107,114,'کوي۔ اوس:','After choosing the ordinal remainder, English goes straight to the calculation without a backward descent or a shift of the first infinite block.')
edit(4,178,184,start(4,178),'The two injections are left for the reader. The constructions by rational cuts and ternary expansions solved that task instead.')
edit(5,110,119,'','The dashed injection ends this proof. The range argument, inverse comparison and discussion of strict inequality extended it beyond the source.')
edit(6,23,29,start(6,23)+r' خو د \olref[spine][rank]{ordsetrankalpha}','The statement of relativized provability leads to the rank citation. Remove the added argument through transitivity, Foundation, Power Set and Separation.')
edit(7,131,135,r'د \olref[wo]{wo:strictorder} په شان۔','The ordinal-order proof is solely a reference to the strict-order proof. The least-witness and transitivity details had been supplied locally.')
edit(8,92,92,start(8,92),'The proposition asserts validity and ends there. The diagonal subset construction had been added after the conclusion.')
edit(9,55,59,start(9,55),'The natural-cardinal reference closes the argument. Conjugating an injection and moving the omitted element are not stated in the source.')
edit(10,131,135,'دپاره دے۔ نو','The strict supremum follows immediately after identifying the smaller summand. The classification of initial cuts and smaller indices is additional.')
edit(11,190,194,start(11,190)+' اوس:','The associativity display follows the word now. No argument about cofinal summands precedes it.')
edit(12,71,74,'','The power calculation ends at the aligned display. The extra discussion of finite bases by inclusion in a square has no English counterpart.')
edit(13,61,65,start(13,61),'The union-rank equality concludes the proof. Moving two successors higher is a further justification not printed there.')
edit(14,51,56,'د تمرين په توګه پرېښودل شوے دے۔','The multiplication proof is left as an exercise. A hint treating empty, successor and limit grids had supplied its proof.')
edit(15,119,129,'لومړۍ ادعا د نامتناهيت هاخوا په ساده استقرا ثابتېږي۔','The simple transfinite induction is mentioned in one sentence. Its detailed finite, successor and limit cases are absent before the second claim.')
edit(16,91,93,'','The map on the last ordinal element completes the proof. The verification of its bijectivity and order preservation was appended.')
edit(17,63,66,r'$\gamma$ د ټاکنې له مخې دے۔ ځکه چې هم‌شمېري د هم‌ارزۍ اړيکه ده','The cited equivalence-relation property is the stated reason. The localized version instead used inclusions and composition in both directions.')
edit(18,43,49,r'= B$ دے۔ د \olref[iso]{lemordsegments} له مخې، $f$ ترتيب ساتي،'+'\n'+r'يعنې $\gamma \in \beta$ هله او يوازې هله','The lemma itself is cited for order preservation, immediately followed by its equivalence. A comparison of two initial segments displaced that transition.')
edit(19,58,60,start(19,58),'The proof ends at membership in the domain. An explicit final contradiction with nonrepresentability was added after that assertion.')
edit(20,164,166,'','The isomorphism assertion directly follows the two pairs. The interposed proof of single-valuedness and surjectivity is additional.')
edit(21,45,49,r'$<$ له مخې تر ټولو کوچنے !!{element} لري، نو $a < c$ دي۔','The transitivity sentence infers the inequality from a least element. The two paragraphs of exclusions and the equality case were not in that sentence.')
edit(22,18,20,'','The displayed extensionality axiom is unqualified. The separate discussion of nonsets narrows its scope.')
edit(23,45,47,'','The function-space bijection closes the exponent law proof. The additional coordinate and cardinal-product observations followed it.')
edit(24,44,50,'خو که $\\omega+\\omega$ موجود نۀ وي، نو دا ښه ترتيب له هېڅ ترتيبي عدد سره\nآيزومورف نۀ دے۔ نو','The accepted conditional uses nonexistence of the sum and nonisomorphism to any ordinal. An external model argument and an added consistency assumption gave a different reading.',(30,36))
retain(53,'The missing nonisomorphism conclusion and the unsupported consistency qualifier are both covered by the single contiguous edit at comparison 24.','repair with 24')
edit(25,53,56,line(25,56).split('ځکه ')[-1],'The stage claim follows the recursive display. The general union rule and the explanation of the preceding stage were interpolated.')
edit(26,178,183,start(26,178)+' په عمومي کولو سره\n'+line(26,183).split('؛')[0]+'۔','English generalizes the displayed inequicardinality directly. Neither the inverse-injection contradiction nor the empty-family remark occurs there.')
edit(27,99,102,start(27,99)+' نو '+line(27,102).split('، ')[-1],'The witness is followed by the least strict upper bound. The separate subset comparison for arbitrary bounds was inserted.')
edit(28,71,74,'','The proof assumes that the displayed set is empty next. The extra Separation and Replacement construction is not present.')
edit(29,153,159,start(29,153)+r' څرګنده ده چې $\omega \ordtimes','The text calls the comparison with the ordinal square clear. The argument via uncountability of a beth value and countability of the square is an addition.')
edit(30,58,63,start(30,58),'The question ends at the recursion equations. Splitting the functions by last coordinate and using finite support would provide a solution hint.')
edit(31,63,64,'','The third induction alternative is the last printed line before the square. The summary contradiction was attached to the translated proof.')
edit(32,28,30,start(32,28),'The ordinal definition stops at well-ordering by membership. A second explanation of transitivity and the underlying relation was supplied.')
edit(33,34,38,'د تناقض د بشپړولو دپاره به وښيو','The reductio resumes after the display. An explanation of functional uniqueness by nonisomorphism to a proper initial segment intervened.')
edit(86,51,52,'','The strict-order proof finishes with asymmetry. The counterfactual about two different least elements was an added argument.')
edit(34,68,69,'','The counterexample is described by the final pair of formulas. The explicit contradiction with the induction hypothesis was appended.')
edit(35,34,38,r'څرګنده ده چې $\canonord$ پر $\alpha \times \alpha$ متصل دے۔ فرض کړئ نه $\tuple{\alpha_1,','The source asserts connectedness before supposing neither pair is smaller. An expanded claim about a three-part lexicographic key replaced it.')
edit(36,80,82,start(36,80)+' اوس:','The display follows the definition of the value at an ordinal. Assigning the empty set to nonordinal inputs added a convention.')
edit(37,164,166,start(37,164),'The fourth claim follows from the inequality. The request to substitute each of the two values in turn was not printed.')
edit(38,78,80,r'دے او د \olref[spine][Valphabasic]{Valphabasicprops} له مخې $x \in V_\alpha$ دے۔ له دې امله','The cited stage lemma directly gives membership. The intermediate stage and potency reasoning expanded this implication.')
edit(39,34,36,start(39,34)+' د فون نويمان','The contrast between the two successor maps is stated without a proof that the first is injective and omits the empty set.')
edit(40,64,68,r'څرګنده ده چې $\rlexless$ پر $\alpha \disjointsum \beta$ متصل دے۔ د دې د ښه‌بنسټه والي د ښودلو دپاره ناتش','English claims connectedness on the disjoint sum. The inserted full strict-order argument with priority of the second coordinate is a different claim.')
edit(41,170,171,r'\olref{wellordinitialsegment} له مخې','The initial-segment lemma is the entire justification of domain membership. Restricting an isomorphism is extra explanation.')
edit(42,20,22,'\tد تمرين په توګه پرېښودل شوے دے۔','The existence of the least stage is an exercise. The two hints on regularity and well-ordering supply reasoning absent in the English.')
edit(43,51,53,r'څرګنده ده چې $\alpha = \ordtype{B, R}$ او','The author immediately identifies the order type. The two preceding sentences explaining the transported relation and the isomorphism were supplied locally.')
edit(44,121,122,'','The limit case starts right after the addition display. The explanations of the empty and successor summands have no counterpart in this passage.')
edit(45,49,52,start(45,49),'The parenthetic reference to elementary second-order logic is the end of the proof. The choices of predicate witnesses in both directions went beyond it.')
edit(46,57,60,line(46,60).split('۔ ')[-1],'Composition is declared associative next. The separate argument reducing the sum of the angles modulo one revolution is absent.')
edit(47,37,40,'په اسانۍ تصديق کولے شو چې','The existence of the least stage is said to be easily confirmed. The selection of witnesses and use of the well-order of indices supplied additional steps.')
edit(48,76,92,r'''کښې تعريف شوي دي۔ مثلاً، که
\olref[cardinals][cardsasords]{lem:CardinalsBehaveRight} او
\olref[card-arithmetic][opps]{lem:SizePowerset2Exp}
د \textsc{ts}-اصلي عددونو په ژبه بيا بيان کړو، نو ثبوتونه يې په $\ZF$ کښې
د ښه ترتيب له فرض پرته هم سم چلېږي۔''','Both references are examples of proofs that still work without Well-Ordering. A development of representative comparison had replaced that text and omitted the final qualification.',(58,66))
edit(49,103,107,line(49,107).split('۔ ')[-1],'The aligned equivalences complete the induction. The two new sentences about the bound variable and the unrestricted witness were inserted.')
edit(50,105,107,r'د \olref{rotationsgroupabelian} په کارولو سره بديهي ده۔','English calls this trivial using the cited result. The proof had been replaced by separate derivations of reflexivity, symmetry and transitivity.')
edit(51,55,57,'لري۔ او که '+line(51,57).split('او که ')[-1],'Agreement on shared values is followed by evaluating the union. The extra assertion about successors below the limit and totality of the domain was removed.')
edit(52,68,69,'','The map on pairs is the proof’s last expression. The two-coordinate instruction for finding its inverse was additional.')
edit(54,73,74,'','The proof finishes by choosing the least first coordinate. The further comparison with every other pair is not in the answer.')
retain(55,'In the equinumerous case the two references precede the cardinal equality in Pashto. Both correspond to the justifications after it in English.')
retain(56,'The empty-set item puts its two cited results before the zero equation. Its hypothesis and conclusion retain their source roles.')
edit(57,35,38,start(57,35)+' خو اوس:','After applying the union lemma, the calculation starts. The explanation through strict growth and cofinality of the aleph sequence is absent.')
retain(58,'The right-to-left implication inverts the position of the two cited lemmas relative to the formula. The prose following the implication is resolved separately at 95.')
edit(59,24,26,r'او $Y$ دپاره شته؛ دا د تمرين په توګه پرېږدو۔)','The existence of the function set is left to the reader. Its construction by Separation on a power set had been partially given away.')
edit(60,43,45,r'''نو که د دويمې درجې منطق دپاره سم او بشپړ ثبوتي نظام واے، د هغه په
وسيله به مو په~$\Struct{N}$ کښې د رښتينو !!{sentence}s يوه محاسبه
کېدونکې شمېرنه~$f\colon \Nat \to \Sent[L_A]$ تعريف کړې واے۔ دا تابع''','The supposition is soundness and completeness. The stronger effectiveness condition, interleaved search procedure and note about predetermined codes were added.')
edit(61,27,30,start(61,27)+' دا تناقض دے۔','The final biconditional is described as a contradiction. No further derivation or discussion of excluded middle is in this proof.')
edit(62,50,50,'','The set of sentences follows the display without an explanation of the ellipsis or the singleton case.')
edit(63,34,36,line(63,34).replace('نو $','نو د فرض له مخې $'),'The inclusion of stages is justified by hypothesis. The added equality and strict inequality cases alter that justification.')
edit(64,119,121,line(64,119)[:-3]+r'، نو $n \notin','The source appeals just to injectivity. It does not claim the altered function is injective because of a fresh value.')
edit(65,51,52,line(65,51).split(' تعويض')[0],'At the limit the union is defined directly, without a separate use of Replacement to collect the approximations.')
edit(66,105,109,start(66,105),'The discussion moves from the second choice to its indispensability. No construction of the two graphs by Separation was given.')
edit(67,53,55,r'په $2\pi - r$ راډيانو ګرځوي، نو $\rho \circ \rho^{-1} = 0_\rotationsgroup$۔','The composition with the inverse follows directly from its angle. The conventions for a complete turn and its rational fractions added a digression.')
edit(68,60,63,start(68,60)+' نو غوښتل شوے\n'+line(68,63),'The definition follows closure of the union. The repeated domain restriction and initial-element condition are an additional premise.')
edit(69,23,26,r'''د محدودولو پايله ده۔ نو په شهودي ډول انعکاس دا وايي چې
که $\phi$ په ټوله سلسله کښې رښتيا وي، نو $\phi$ د سلسلې په هر څومره ډېرو
\emph{پيلنيو برخو} کښې هم رښتيا دے۔''','The informal gloss says that truth persists in arbitrarily many initial segments. A biconditional for every assignment of parameters had displaced it.',(19,22))
edit(70,97,98,start(70,97),'The choice of the least moved element immediately determines the inverse image. An extra explanation of its existence had intervened.')
edit(71,48,49,start(71,48)[:-1]+r' او $R_A \notin A$۔','The two nonmembership statements are conjoined in the source. A proof by hypothetical membership in the given set was inserted.')
edit(72,137,137,start(72,137),'The choice of the rank-minimal member is the last justification. The translated proof had restated disjointness afterward.')
edit(73,300,301,line(73,301).split('۔ ')[-1],'The zero-measure case starts directly after the sum. Bounds by zero and the measure of the whole circle were added separately.')
edit(74,42,44,start(74,42)+' اوس د تعويض','The existence statement continues straight to Replacement and recursion. The prior discussion of the set of tuples and corresponding least stages was inserted.')
edit(75,16,17,start(75,16),'Context determines the tuple length. A new convention for membership of a tuple in a stage followed that clarification.')
edit(76,35,39,start(76,35)+' نو زموږ تقريبونه (که موجود وي) يوازيني دي او په ټولو قيمتونو سره سمون لري۔','The conclusion explicitly conditions uniqueness on existence. The added discussion of identical restrictions had displaced this qualification.')
edit(77,136,139,'بې له دې چې عموميت له لاسه ورکړو، فرض کړئ چې '+line(77,139),'Nonemptiness of each term is assumed without loss of generality. Replacing empty terms by a singleton was an unprinted construction.')
edit(78,69,76,start(78,69)+' او داسې چې ولوستل شي، ډېر قوي دے۔','Hume’s Principle is described as quite powerful under the impredicative reading. A specific model on the natural numbers had replaced that observation.')
edit(79,27,30,start(79,27)+' نو د تعويض له مخې لاندې سټ شته او يوه تابع ده:','Replacement gives the existence of a set which is a function. The construction by ordered pairs had omitted the assertion that it is a function.')
edit(80,90,90,'','The proof starts by setting the strict upper bound. The appeal to Replacement for the set of ranks was an addition.')
edit(81,44,44,start(81,44),'The sentence ends with the absence of nonstandard numbers. The explanation of the range of second-order quantifiers was appended.')
edit(82,60,63,start(82,60)+r' او د \olref{ordmemberord} له مخې دا ترتيبي عدد دے۔','The cited lemma ends the argument. A Separation construction and a new statement about all members of the chosen ordinal extended it.')
edit(83,56,58,start(83,56)+' د نامتناهيت هاخوا د استقرا له مخې داسې يو يوازينے','The source invokes Transfinite Induction for the unique least ordinal. Separation and Well-Ordering had replaced the named method.')
edit(84,87,87,start(84,87),'The subsequent choice of a set follows the stage formula without a second collection of least indices by Replacement.')
edit(85,58,60,start(85,58),'The set abstraction ends the justification of the trick. Its explanation by two further rank conditions was added.')
edit(87,142,143,'','The combined formula is followed by the abbreviation note. English does not impose a new freshness condition at this point.')
edit(88,135,137,start(88,135),'The base-case equality begins just after the induction reference. The intervening summary of the three clauses is not stated.')
edit(89,52,55,'چې د متعدي (په ترتيب سره، توانمنو) سټونو اتحاد متعدي (په ترتيب سره، توانمن) وي۔','The source simply observes closure under unions for both properties. The witness-set proof replaced the actual paired assertion.')
edit(90,101,102,r'\olref[z][infinity-again]{defnomega} له مخې $\beta$ هم نامتناهي دے؛ له دې امله د','The definition is cited for infinitude of the predecessor. The finiteness of a finite ordinal’s successor was added as a separate step.')
edit(91,84,86,line(91,84)+' بېلونې په اصل سره','Separation follows directly from the two conditions. The inserted potency of a last stage is not cited here.')
edit(92,61,63,line(92,61).split('. ')[0]+'.','The double sequence ends the example. The explanation about the first odd element and the comparison of all three examples are extra.')
edit(93,34,35,'نو د','The ordinal corollary follows from transitivity of the successor. The new and old member cases were added to justify it.')
edit(94,75,76,'','The chapter reference closes the section. The following observation that the global graph is unnecessary is not printed.')
edit(95,129,132,start(95,129)+' له','The converse comes just after the cardinal comparison. A proof through three kinds of ranges separated the two directions.')
edit(96,41,41,'','The initial-segment reference directly yields membership of the smaller ordinal. The extra sentence about a well-order on a subset was inserted.')
edit(97,22,24,start(97,22)+r' نو په ورته استدلال، د $A$ د هر غړي هر غړے له $S$','A similar argument suffices for members of members. The account of their own earlier stages and transitivity went further.')
edit(98,45,48,start(98,45),'The English verification of the two directions is commented out. Remove the active gloss on both directions and keep the existing source comment.')
edit(99,45,48,r'تر څو چې سټونه$^{\prime}$ سټونه نۀ وي، هېڅ تناقض نۀ رامنځته کېږي۔','The claim is absence of contradiction. Restricting that claim to one argument by Russell and explaining the variable domain altered its scope.')
edit(100,80,80,'لکه څنګه چې غوښتل شوي وو، د ټاکنې دغسې يو سټ شته۔','The English choice-set conclusion carries no new assumption about simultaneous selection or separate stage principle.')
edit(101,76,79,start(101,76)+' او دا تناقض نۀ دے۔ سربېره پر دې، '+line(101,79).split('سربېره پر دې، ')[-1],'The unavailability of the Russell set at the earlier stage is simply said not to be a contradiction. A self-membership argument had replaced that sentence.',(75,79))
edit(102,58,61,'دا د لومړۍ درجې منطق يوازې يوه قضيه (شېما) ده۔ نو','The theorem is identified parenthetically as a scheme. The explanation by instantiating a binary relation and a hypothetical witness was added.')
flags.append(flags[68])
edit(103,35,38,r'''ټاکلو دپاره بس نۀ وي۔ او دا داسې سمجھ کولے شو چې
که هره جمله~$\phi$ په ټوله سلسله کښې رښتيا وي، نو د سلسلې په هر څومره ډېرو
پيلنيو برخو کښې هم رښتيا وي۔ او دا هماغه انعکاس دے۔''','The later explanation likewise identifies this intuition with Reflection itself. The localized text called it a special parameter-free case of a more general scheme.',(30,33))
results[103][2:4]=['30-33','35-38']
def further(n,a,b,x,y,t,why):
 k=len(flags)+1;z=flags[n-1].copy();z[3:7]=map(str,[x,y,a,b]);flags.append(z)
 edit(k,a,b,t,why,(x,y))
further(48,49,51,43,46,r'يو داسې شاهد ولرو چې $\phi$ پوره کوي، نو $\alpha$ هغه تر ټولو لږه رتبه بللے شو چې','English chooses the least witness rank. Building a bounded set of ranks by Separation was extra.')
further(66,86,86,68,71,'','There is no added computation at index zero before asserting that the sets are nonempty.')
further(66,15,18,15,17,r'''$a = \{b_1, \ldots, b_n\}$ ونیسئ۔ د اسانۍ دپاره فرض کړئ چې هر $b_i
\neq \emptyset$ دے۔ نو داسې څيزونه''','The finite argument assumes nonempty terms for simplicity. The local instruction to remove terms and handle an empty list by a separate function is not part of it.')
further(12,91,91,76,84,'','The printed power proposition does not exclude zero even in its proof. The guard on the exponent corrected an English slip recorded separately.')
further(90,106,108,94,96,line(90,106).split('؛')[0]+'؛ نو','The reference and the cardinal equalities are followed by the inequality. The added comparison of the predecessor with its own cardinal is not there.')
further(8,79,80,72,74,r'''چې د هرې هغې اړيکې له ساحې څخه چې د~$X$ د
ټولو فرعي سټونو سټ کوډوي، پخپله~$X$ ته هېڅ''','The domain of any coding relation is the source of the injection, more specific than a bare set of codes.')
emit()
