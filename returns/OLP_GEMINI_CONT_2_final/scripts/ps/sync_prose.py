# SPDX-License-Identifier: MIT
"""Manual Pashto comparison of focused prose spans, with exact native excerpts."""
from sync_ledger import *
from sync_stage import passage
def original(f):return passage('prose/REPAIR_PR',f)
from collections import defaultdict
D=OUT.parent/'prose'
F={i:r for i,r in enumerate(csv.reader(open(D/'ST_FOCUSED.tsv'),delimiter='\t'),1) if r[2].split('/')[1] in 'applied-modal-logic counterfactuals lambda-calculus many-valued-logic normal-modal-logic turing-machines'.split()}
R=[];remarks=defaultdict(list);texts={}
def note(i,reason):remarks[i].append(reason)
def line(i,n,m=None):
 return '\n'.join(original(F[i][2]).splitlines()[n-1:m or n])
def first(i,n,stop=1):
 return '۔'.join(line(i,n).split('۔')[:stop])+'۔'
def change_span(i,j,k,new,why,x=None,y=None,case=None):
 f=F[i][2];x=x or max(1,int(F[i][3])-2);y=y or min(int(F[i][4])+2,len(readfile(EN/f).splitlines()))
 t=texts.setdefault(f,original(f));s=line(i,j,k)
 while not s or t.count(s)>1:
  j-=1;assert j>0
  s=line(i,j)+'\n'+s;new=line(i,j)+'\n'+new
 assert t.count(s)==1,(i,f,s[:55])
 assert s!=new
 en=local(f,x,y)
 R.append(change(f,t[:t.index(s)].count('\n')+1,en,s,new,why,f'Prose span {i}, English lines {x}–{y}',case))
 texts[f]=t.replace(s,new);note(i,why)
def trim(i,j,k,why,x=None,y=None,n=1):change_span(i,j,k,first(i,j,n),why,x,y)
def keep(i,j,k,why,x=None,y=None):change_span(i,j,k,line(i,j),why,x,y)
def edits():
 change_span(9,247,249,'\\begin{proof}\nتمرين۔\n\\end{proof}','The proof of the finite-model corollary is assigned as an exercise. The alternating searches and contradiction supply an extra solution.')
 trim(10,55,62,'The empty sequent observation leads straight to the restriction on modal introduction. No semantic argument about counterexamples to the premises intervenes.')
 trim(10,98,100,'The first pair of invalid consequences is followed by the proposed side-formula variation. The two-successor countermodel is extra.',89,96)
 keep(15,234,239,'Two consecutive corollaries have no intervening argument from finitary Hilbert derivations to closed tableaux.')
 keep(21,188,192,'The final filtration corollary closes the file. The further explanation transferring truth between classes and representatives is absent.')
 keep(24,67,73,'After the two similar cases, the proof ends. It does not add a common-language hypothesis for constants and other connectives.')
 keep(30,228,232,'The calculation ends just before the item list closes. The ensuing commentary on conjunction and consistency is additional.')
 trim(34,14,17,'The reference to the additional tableau rules introduces the table directly, without an explanation of how the shorter prefix is available.')
 keep(38,29,32,'The path definition specifies membership of the states. The extra restrictions on length, repeated states and distinct times are absent.')
 trim(39,69,72,'The fifth-axiom instance introduces the tableau without a discussion of fresh prefixes and closing the branch.')
 change_span(44,13,18,first(44,13)+' زموږ له اشنا اکسيومونو څخه\nيوازې~$K$ په ټولو مدلونو کښې سم دے؛ د راتلونکي او تېر لوري بڼې ئې $K_{\\Gtemp}$ او\n'+first(44,16),'The printed claim singles out K and the temporal analogues. It gives no direction restriction or extra schemas about returning to the present.',13,17)
 change_span(45,188,192,line(45,188).split(' که د')[0]+' '+line(45,192).lstrip(),'The printed argument proceeds from falsity to the diamond conjunction without splitting off a case with no diamond assumptions.',183,191)
 change_span(48,23,24,line(48,23).replace('د~$M$ اړوند','د~$N$ اړوند')+'\n'+line(48,24).replace('د اړوند مورد ',''),'The scope definition names the occurrence of N. The following lambda abstract is given directly without an additional occurrence qualification.',22,25)
 change_span(48,31,31,line(48,31).replace('په~$N$','په~$M$'),'The free occurrence in the test for binding is in M, distinct from the N printed in the earlier scope definition.',28,33,'formula differs')
 keep(49,27,32,'The branch valuation ends with occurrence of the signed variable. No conversion of biconditionals or constants is appended.')
 keep(51,21,22,'The theorem definition follows the explanation without a comparison of classical and many-valued calculi.')
 trim(56,14,18,'The sequent-rule table is introduced without an additional condition on fifth-axiom frames or an argument for equality of successor sets.')
 trim(58,112,114,'The group knowledge clause ends with satisfaction in each related world. The path-length restriction and reflexive-agent example are absent.')
 trim(59,84,84,'The induction on the derivation goes directly into its cases. The instruction to choose all bound names fresh is extra.')
 change_span(69,59,62,first(69,59)+' خو که څۀ هم پر~'+line(69,62).split('پر~')[1],'The source moves from the table to the limits of temporal expressibility. The comparability qualification and two-point counterexample are absent.',55,60)
 change_span(69,65,72,line(69,65).split('، په همدې')[0]+'، په زماني منطق کښې ورته فورمول نۀ لري۔','The last sentence says irreflexivity has no corresponding temporal formula. It does not qualify the language or supply a comparison proof using the integers.',59,64)
 trim(75,17,19,'The boxed conjunction example gives its tableau immediately, without explaining reuse of the new prefix.')
 change_span(76,231,231,r'  \item د~\olref{stay} حالت د تمرين په توګه پرېښودل شوے دے۔','The stay case is left as an exercise. The instructions for recovering the tape contents and the right boundary answer part of it.')
 keep(78,83,85,'The failed instance at the second world ends the proof. There is no further appeal to uniform substitution.')
 change_span(82,101,103,first(82,101)+' که '+line(82,103).split(' که ',1)[1],'The satisfiability conclusion follows the closed-tableau construction without an inserted invariant about initial segments.',94,101)
 trim(83,55,57,'The diamond disjunction statement opens the displayed tableau without a preliminary account of its two closures.')
 trim(84,103,105,'After naming the greatest filtration, the proof enters the list. It does not preface the list with a note on joint modal conditions.')
 for i,a,case in [(100,220,'positive diamond'),(101,191,'negative box')]:
  change_span(i,a,a+2,first(i,a)+' ځکه '+line(i,a+2).split(' ځکه ')[1],'The '+case+' argument concludes directly that the extended map is an interpretation. It does not give an extra reason about absence of prior descendants.')
 keep(104,45,47,'The translation definition closes immediately after the list. No separate instruction about fresh world variables follows.')
 keep(107,85,86,'The calculation continues with the successor function. Multiargument notation and beta-step counts are not explained here.')
 change_span(108,87,90,r"""\emph{وت}~$O$ دے، چې~$O$ د نښو داسې رشته ده چې
په~$\TMblank$ نۀ ختمېږي، او د کوم~$j \in \Nat$ دپاره $C =
\TMendtape \concat O \concat \TMblank^j$ وي۔ ($\TMblank^j$ د~$j$""",'The source defines output by a string without trailing blank and the displayed tape decomposition. The empty-string alternative, partiality condition and uniqueness argument are additions.',89,95)
 keep(109,56,57,'The definition ends after the aligned rules. It gives no priority instruction for eta contraction versus ordinary abstraction.')
 trim(113,42,42,'The induction hypothesis closes the proof without extra cases for the variable, abstraction, application or head redex.')
 keep(114,94,96,'The editorial ends with defining functions on terms. It adds no criterion of representative independence.')
 trim(117,69,69,'One inclusion ends with the reduction assertion. The zero-step justification is absent before the converse.')
 change_span(122,96,98,first(122,96)+' بيا، د هر','The definition of the new valuation is followed immediately by satisfaction at an arbitrary world. No separate convention is stated for other variables.')
 change_span(124,108,110,first(124,108)+' په بله وينا، د~$p$ له اعلان','The common-knowledge statement is paraphrased directly. Neither relabelling points by primes nor a second accessibility argument appears there.')
 trim(125,63,64,'The explanation ends at the accessible world and does not introduce alternate names for one world.')
 change_span(141,68,68,'لومړي څلور'+line(141,68).split('لومړي څلور')[1],'The induction refers to the four previous cases directly. The extra freshness instruction and free-name argument are absent.')
 change_span(149,44,45,first(149,44)+' خو','The sphere is followed by failure at the second world without an extra uniqueness argument for an admitting sphere.')
 keep(150,33,35,'The truth-value definition closes after the otherwise case. There is no note on shared notation for a relation and its term.')
 trim(151,69,70,'The inconsistency proof passes directly to the union and the chosen indices. No preliminary argument treats the empty sequence.')
 keep(165,136,138,'The last invalidity assertion closes the section. The additional first-world and successor valuation is a supplied counterexample.')
 note(170,'Both definitions quantify over the same set. The three properties and the biconditional continue through English lines 24–26, beyond the formula boundary.')
 note(171,'The exercise moves computing the increment by two from English line 167 to the end of the Pashto sentence after concatenating the machine.')
 keep(173,64,67,'The next set of formulas follows the display without a convention for temporary symbols or an empty initial conjunction.')
 note(179,'English lines 45–47 put comparing the Łukasiewicz tables first. The Pashto predicate for comparison comes after both citations.')
 note(180,'The comparison verb in the Gödel proof follows the local equations reference. The same comparison starts English line 48.')
 note(182,'Some other schemas but not all are explicitly named on English lines 116–118. The qualifier follows the theorem reference in Pashto.')
 note(193,'The even machine runs indefinitely under the modification described at English lines 145–147. The Pashto verb follows the blank symbol and initial state.')
 change_span(199,99,101,line(199,99).split(' او د فرضيو')[0]+'، نو داسې '+line(199,101).split('داسې ')[1],'Provability is followed directly by finitely many witnesses. The empty-list necessitation step is additional.')
 change_span(201,48,50,first(201,48)+' خو','The announced failure follows the two references without a separate account of accessibility and truth at the two worlds.')
 note(202,'The Pashto definition puts the subterm before the beta contraction. English continues the same description of a single step on the next line.')
 change_span(204,233,233,'نو د هر~$n$ دپاره مو وښودله چې $!T(M, w) \\Entails !C(M, w, n)$۔','The assertion covers every step number. The qualification about actually reaching a configuration and the added stopping condition are absent.')
 change_span(205,31,31,'    اړيکه ده، او','The mathematical relation clause is followed by the valuation item. It has no qualification about equality of two agents’ relations.')
 trim(206,91,91,'After denying accessibility, the argument introduces the model without assigning arbitrary values to the other variables.')
 keep(208,33,34,'The successor calculation is identified with its numeral immediately. The observation about two successive beta steps is additional.')
 note(211,'The induction introduction concludes on English line 27 with existence of the derivation and its implication. The Pashto construction finishes on the same line.')
 change_span(213,87,89,'  که د~$\\Gamma$ تړلے !!{tableau} وي، نو $\\Gamma$ نۀ شي پوره کېدے۔','The theorem assumes a closed tableau. It imposes no prior closure of the prefix set under nonempty initial segments.')
 change_span(223,32,33,line(223,32).split('، د عمومي')[0]+'، يا '+line(223,33).split('، يا ',1)[1],'The source cites two results for the dichotomy without adding a third premise equating validities on universal and reflexive Euclidean frames.')
 change_span(224,101,103,first(224,101)+'}}{}','The inconsistency argument ends with the contradiction and the feature selectors close there. The reverse direction via deductive closure was added.')
 note(226,'English lines 29–32 repeat the machine, input and step count at the start of the inductive plan. The ordered readout split the previous occurrence at line 26.')
 change_span(227,56,57,first(227,56)+' يوه $p$-منونکې'+line(227,57).split(' يوه $p$-منونکې')[1],'The valuation leads immediately to the admitting sphere. No separate systems of singleton spheres are prescribed for the two remaining worlds.')
 keep(235,112,116,'After identifying the two frame classes the text states the general theorem. No consistency proof from a one-world frame precedes it.')
 change_span(236,39,40,first(236,39)+' يوه $p$-منونکې'+line(236,40).split(' يوه $p$-منونکې')[1],'The antecedent strengthening example specifies the valuations and the admitting sphere. It does not set the sphere systems at the other two worlds.')
 keep(237,203,205,'The first direction ends with the negative box membership conclusion without a second conclusion about closure and duality.')
 change_span(238,38,42,r"""په~$N$ بدل نۀ کړو۔ مثلاً، که د
$\Subst{\lambd[x][x]}{y}{x}$ تعويض محاسبه کړو، پايله بايد
$\lambd[x][y]$ نۀ وي، بلکې يوازې $\lambd[x][x]$ وي۔""",'The worked substitution asks directly for the unchanged abstraction. Its local description of an undefined substitution under the formal rule contradicts this wording.',36,42)
 change_span(239,36,37,first(239,36)[:-1]+'، او','The explanation considers all valuations and gives the nonentailment. The extra witness assigning opposite truth values is absent.')
 trim(244,80,81,'The smallest logic observation opens the numbered verification, without a separate one-line proof for each extra axiom instance.')
 change_span(250,81,84,line(250,81).split(' لارښوونه')[0],'The Hoover exercise ends with the question about remoteness. No hint comparing witnessing spheres or intersecting them follows.')
 change_span(251,117,119,first(251,117)+' بيا '+line(251,119).split(' بيا ')[1],'Agreement of the relations on the subclass leads directly to induction. The intervening transitivity argument was supplied locally.')
 note(254,'Pashto mentions the Church conversion function before saying that the codes are obtained. English lines 34–37 express that operation before the function name.')
 note(256,'English lines 100–103 put the quantified sentence before the vocabulary restriction. The Pashto languages clause reverses those constituents.')
 trim(258,97,98,'The blank-tape explanation closes with the empty string. It gives no exception for a halted run with a different end-marker pattern.')
 change_span(264,300,300,'په بله وينا، '+line(264,300).split('په بله وينا، ')[1],'The construction is followed by its stepwise interpretation without a new convention for predicates and tape symbols after halting.')
 keep(266,38,39,'The comparison of distances passes from the singleton to properly nested spheres, without ruling on the effect of an empty sphere.')
 trim(269,105,107,'The relation is introduced as transitive closure without spelling out positive path length or separate agent choices at each step.')
 trim(272,30,31,'The term with two adjacent indices is followed by a definition. No contrast with decimal notation is inserted.')
 change_span(275,78,84,line(275,78)+'\n'+line(275,80,82)+'\n  د~'+line(275,84).split('د~')[1],'The corollary uses the proposition and designated-value conditions. It adds no shared-language restriction on the entailment, its premises or the tautologies.',70,76)
 keep(283,94,95,'The definition of the transition is followed directly by the verification. The dangling reference to an earlier basic-functions section has no English counterpart.')
 trim(286,57,58,'The abbreviated name for the prefixed formula is followed by the intuitive account of prefixes. No closure rule is inserted.')
 note(287,'Covered with span 69. The two moments with empty relation do not occur between the table reference and the expressibility observation.')
 keep(290,152,153,'The offset is explained by the absence of subtraction and predecessor. There is no intervening restatement of the unchanged-symbol test.')
 change_span(292,75,78,first(292,75)+' د\n  '+r'\olref{prop:univ-fin} له مخې دا په يوه متناهي عمومي مدل کښې هم','The finite universal model follows by citation. The two sentences passing through invalidity of the negation are extra.',70,75)
 change_span(297,20,27,line(297,20).split(' که ')[0]+r"""

باي‌سيميولېشن هغه اړيکه ده چې د اړيکيزو مدلونو تر منځ ئې
تعريفولے شو څو ووايو چې په عمل کښې يو شان جوړښت لري۔ او لکه
چې وبه وينو، دا د مدلونو تر منځ د هم‌ارزۍ هغه مفهوم رانغاړي
چې زموږ په معرفتي ژبه کښې بيانېدے شي۔""",'The opening question has no conditional answer about matching valuations. The following paragraph describes shared structure and expressible equivalence between models.',19,29)
 trim(298,31,33,'The deduction theorem statement leads into the display without a separate argument distinguishing true and false antecedents.')
 trim(299,16,17,'The rule-soundness definition requires a model from the class. It does not insist on reusing an interpretation or its prefixes.',13,18)
 change_span(300,84,87,first(300,84)+' په بله وينا، لرو:','The English restates the claims by entailments. The intervening explanation by equivalence classes of worlds is additional.')
def emit():
 edits()
 assert set(F)==set(remarks),(set(F)-set(remarks))
 write(D/'REPAIR_PR.tsv',R)
 retained={170,171,179,180,182,193,202,211,226,254,256}
 audit=[]
 for i,r in F.items():
  audit.append(dict(span=i,file=r[2],en_start=r[3],en_end=r[4],ps_start=r[5],ps_end=r[6],decision='retained' if i in retained else 'restored',reason=' '.join(remarks[i])))
 write(D/'PR_REVIEW.tsv',audit)
 print(len(F),len(R),len(texts))
if __name__=='__main__':emit()
