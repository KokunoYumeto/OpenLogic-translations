# SPDX-License-Identifier: MIT
"""Pashto proof theory after the first round of November inversions. Line ranges refer to that intermediate tree."""
import csv,sys,json,re,collections,hashlib
from pathlib import Path
from st_audit import extract,formulas,nmath
dst=Path('run/records/ps/proposals')
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('sync_ps/restored')
edits=collections.defaultdict(list)
pr={r['id']:r['reason'] for p in Path('run/records/proposals').glob('PR48[23].tsv') for r in csv.DictReader(p.open(),delimiter='\t')}
def file(x):
 global f,e,p,em,pm
 f='content/proof-theory/'+x+'.tex'
 e=(Path('trees/en')/f).read_text()
 p=(root/f).read_text()
 em=extract(e,formulas.MATH_SEG,nmath);pm=extract(p,formulas.MATH_SEG,nmath)
def key(n):
 if isinstance(n,str):return n
 return ('482-' if n<100 else '483-')+('%02d'%(n%100))
def take(s,k):
 a,b=k if isinstance(k,tuple) else (k,k)
 return '\n'.join(s.splitlines()[a-1:b])
def put(n,en,i,j,z,why=None):
 k=key(n);old=p[i:j]
 assert old and old!=z,(k,old[:65])
 reason=why or pr[k]
 assert 'Marathi' not in reason
 edits[f].append((i,j,z,en,k,reason))
def change(n,where,eng,new,why=None):
 a,b=where if isinstance(where,tuple) else (where,where)
 i=sum(map(len,p.splitlines(True)[:a-1]));old=take(p,where)
 if isinstance(new,tuple):
  x,y=new
  assert old.count(x)==1,(f,n,where,x,old[:85])
  new=old.replace(x,y)
 if callable(new):new=new(old)
 if new=='' and p[i+len(old):].startswith('\n'):old+='\n'
 put(n,take(e,eng),i,i+len(old),new,why)
def m(n,a,b,why=None,idx=0):
 xx=[v for v in em if v[1]==a]
 yy=[v for v in pm if v[1]==b]
 if isinstance(idx,tuple):i,j=idx
 else:i=j=idx
 x,y=xx[i],yy[j]
 assert x[0]!=y[0] and not re.search('[\u0600-\u06ff]',y[2]),(n,a,b,xx[i][0][:50],yy[j][0][:50])
 put(n,x[2],y[3],y[4],x[2],why)
def done():
 out=[]
 for f,rows in edits.items():
  source=root/f
  baseline=source.read_text()
  t=baseline;last=len(t)
  for i,j,z,en,k,reason in sorted(rows,reverse=True):
   assert j<=last,(f,k,i,j,last)
   old=baseline[i:j]
   assert old==t[i:j]
   line=t.count('\n',0,i)+1
   out.append(['ps',f,line,*[json.dumps(s,ensure_ascii=False) for s in (en,old,z)],'divergent or incomplete passage',reason,k,i])
   t=t[:i]+z+t[j:];last=i
  if len(sys.argv)>2:
   target=Path(sys.argv[2])/f;target.parent.mkdir(exist_ok=True,parents=True)
   target.write_bytes(t.replace('\n','\r\n' if b'\r\n' in source.read_bytes() else '\n').encode())
 with (dst/'REPAIR_PT.tsv').open('w') as ff:
  w=csv.writer(ff,delimiter='\t');w.writerow('edition file line english before after case reason hunk offset'.split());w.writerows(out)
 print(len(out),'Pashto proof theory restorations in',len(edits),'files')
file('sequent-calculus/admissible-derivable')
m(50,115,119)
change(53,225,(209,213),('، يا $\\lfalse$ په $\\Gamma$ کښې راځي',''))
file('sequent-calculus/invertibility')
change(63,83,(75,80),'')
change(64,122,(118,119),lambda s:s.replace('!A,!B,',r'!A \land !B,').replace('!A, !B,',r'!A \land !B,'))
change(66,246,(231,236),'')
file('sequent-calculus/proof-examples')
m(69,26,20,'The proposed conjunction in the antecedent anticipates the next line. The accepted context instead contains two successive implications.')
change(69,26,(32,34),('اصلي فورمول','فعال فورمول'),'The second selection names the active formula just as the opening discussion of backward search does.')
m(70,59,50)
m(71,93,77)
change(72,(105,109),(125,130),lambda s:'\n'.join(s.splitlines()[:4]).replace('د پېژندنې بديهي','بديهي').replace('د پېژندنې دا بڼه هغه وخت','دا هغه وخت').replace('بشپړ ثبوت دے چې','يوازې هغه وخت بشپړ ثبوت دے چې'),'The accepted paragraph gives the atomic condition as necessary. It does not present identification as only one class of axiom or supply a second sufficient condition. This also reverses EN-002.')
m(72,133,112,'The displayed provability judgment immediately below the axiom paragraph uses the first classical calculus in the accepted source.')
change(73,120,(143,144),lambda s:s.replace('[x][!B]','[x][A]'))
change(74,140,(171,172),(r'\lforall[x][!B(x)]',r'\lforall[x][A(x)]'))
m(75,198,156)
change(76,215,(264,270),'')
change(77,229,(282,285),'')
change(78,243,(302,304),(r'\Pi = !B, \Gamma',r'\Pi = !B, \Lambda'))
file('sequent-calculus/quantifiers')
m(81,76,55)
m(82,88,65)
change(84,(84,85),(123,128),lambda s:s.replace('په قوي استقرا','په استقرا').replace(r'داسې ناپاک استنتاج وټاکئ چې د پاسه ئې بل ناپاک استنتاج نۀ وي۔ د بېلګې په توګه د \RightR{\lforall} حالت ليکو؛ د کيڼ وجودي کميت صورت هم په همدې ډول دے۔',r'د ځانګړي متغير يو تر ټولو پورته استنتاج غوره کړئ، مثلاً \RightR{\lforall}۔'))
change(85,94,(137,141),lambda s:s[:s.index('ځکه')]+'ځکه پکې د ځانګړي متغير هېڅ استنتاج نشته۔ '+s[s.index('داسې !!a{constant}'):])
change(86,104,(151,154),lambda s:s[:s.index('؛')]+r'۔ په نوي ثبوت کښې د ځانګړي متغير $n-1$ ناپاک استنتاجونه دي۔ پايله د استقرا له فرضيې څخه ترلاسه کېږي۔')
file('sequent-calculus/rules-G3i')
change(88,(42,49),(42,49),lambda s:s.replace(r'\fCenter !',r'\fCenter \Delta, !'))
change(89,84,(88,90),lambda s:s[:s.index(r'\Log{G1m}')].replace('د پېژندنې په بديهي','په بديهي')+r'\Log{G1m} هماغه \Log{G1i} دے چې د $\lfalse, \Gamma \Sequent \Delta$ بديهي اصول نۀ لري۔}')
file('sequent-calculus/rules-mG3i')
change(91,(77,78),(80,84),lambda s:s[:s.index('د اصلي عبارت')].replace('د پېژندنې په بديهي','په بديهي')+r'\Log{mG1m} هماغه \Log{mG1i} دے چې د $\lfalse, \Gamma \Sequent \Delta$ بديهي اصول نۀ لري۔}')
file('sequent-calculus/rules-proofs')
change(92,80,(130,132),('په تر ټولو اوږده څانګه کښې د استنتاجونو شمېر','د سېکوېنټونو تر ټولو زيات شمېر'))
change(93,95,(155,157),(r'!E, !D \Sequent !E',r'!E, !D \Sequent !D'))
file('cut-elimination/ce-largest')
def atomic(s):
 s=s[:s.index('که بديهي اصل')]+s[s.index('که $!A$ اصلي فارمول نۀ وي'):]
 s=s.replace(r"\Delta = \Delta', !A",r'\Delta = \Delta, !A')
 s=s[:s.index('ځانګړي متغيرونه تازه نوموو')]+'د دې قاعدې يوه مقدمه واخلو۔ '+s[s.index('د مقدمې بڼه'):]
 return s.replace(r'$\rho$',r'$\pi_2$')
change(3,78,(121,140),atomic)
change('PT-conj',112,191,r'  \item $!A \ident (!B \land !C)$۔ تمرين۔','The accepted list leaves the conjunctive case to the reader. The solution by two cuts preempts this exercise.')
change(4,130,(219,224),lambda s:s.split('۔ $c$')[0]+'۔')
change(6,146,259,'هر داسې تر ټولو پورته «استنتاج» په دې بدل کړئ:','The replacement starts at the topmost occurrence. The paragraph on simultaneous freshening and substitution is absent from the instruction.')
change(6,158,(271,281),lambda s:r'او له دې لاندې د هر سېکوېنټ کيڼې خوا ته $\Gamma$ او ښي خوا ته $\Delta$ ورزيات کړئ۔ تر هغې ئې تکرار کړئ چې د \LeftR{\lforall} ټول هغه «استنتاجونه» چې په مقدمه کښې په نښه شوے $!B(t)$ لري، پر يوه~$!B(t)$ په \CutCS{} استنتاج بدل شوي وي۔ د حاصل شوي !!{proof} (چې اوس سم !!{proof} دے) پاييز سېکوېنټ د $\Gamma, \dots, \Gamma \Sequent \Delta, \dots, \Delta$ په بڼه دے۔ '+s[s.index('د انقباض د منلو'):])
change('PT-exist',(159,160),(278,283),'','The enumeration ends with the universal case. The worked existential transformation has no counterpart before the proof closes.')
file('cut-elimination/ce-topmost')
change(8,65,(107,108),(r'په دويم صورت کښې $\pi_1$',r'په دويم صورت کښې $\pi_2$'))
for id,a,b in [(10,249,155),(11,320,219),(12,344,234),(17,599,452)]:m(id,a,b)
file('cut-elimination/interpolation')
change(24,543,(542,543),('$!R$','$R$'),'The explicit definability conclusion prints an ordinary predicate letter after the formula.')
change(25,(549,552),(548,550),r"""سازګارې تيورۍ~$\Gamma_1$ او $\Gamma_2$ د
$\Lang L(\Gamma) \subseteq \Lang L(\Gamma_1)
\cap \Lang L(\Gamma_2)$ په ژبه کښې يوه بشپړه تيوري $\Gamma$
ولري، نو $\Gamma_1 \cup \Gamma_2$ سازګاره ده۔""")
change(26,570,(562,564),(r'\Gamma_2',r'\Gamma'))
file('cut-elimination/introduction')
m(27,95,92)
file('cut-elimination/intuitionistic')
m(29,56,57,'The last binary inference starts with the active formula and a single pair of contexts, exactly as in the English diagram.')
change(29,(69,70),(65,68),'','There is no intervening description of merged contexts between the tree and the parenthetic rank calculation.')
m(29,68,71,'The stated result following the rank comparison repeats the first left context twice and the second right context three times.',1)
file('cut-elimination/midsequent')
change(32,75,(75,76),(r'$\pi_1$',r"$\pi_1'$"))
file('cut-elimination/ce-largest')
change(1,20,(29,31),lambda s:s.split('شمېر')[0]+r'شمېر او رتبې ئې هماغه دي کوم چې په~$\pi$ کښې دي۔')
change(2,24,(39,46),lambda s:(s[:s.index('که وروستۍ قاعده')] + s[s.index('په نورو ټولو حالاتو'):]).replace('د وروستي استنتاج مقدمې',r'د وروستي استنتاج~$R$ مقدمې').replace('هماغه وروستۍ قاعده پر',r'هماغه قاعده $R$ پر'))
file('proof-search/completeness')
change(37,23,(20,24),'','The failure model is introduced immediately after soundness, without replacing free variables by fresh constants and then reversing that operation.')
change(38,(30,37),(26,34),lambda s:s.replace('متناهي يا نامتناهي لړۍ','لړۍ').replace('هر چې راتلونکے\nمورد موجود وي، ','').replace('په داسې\nناتمام پړاو کښې','').replace(r'له~$\Pi_n \Sequent \Lambda_n$',r'له~$\Pi_n \Sequent \Delta_n$'))
change(39,60,58,('د هر ثابت $c \\in C$ دپاره،','که $c \\in \\Domain{M}$ وي، نو'),'The constant clause tests membership in the entire domain of the structure.')
change(39,63,(59,61),(r'= f(t_1, \dots, t_m)',r'= f(t_1, \dots, t_n)'),'The displayed value of the function ends with the index given in the accepted final argument.')
change(39,66,(62,64),lambda s:s.replace('^m','^n').replace('t_m','t_n'))
change(39,(72,73),(69,71),lambda s:s.replace('t_m','t_n'),'Both occurrences of the atomic predicate in the explanatory equivalence have final index \\(n\\).')
change(41,(112,125),(107,116),r"""لومړے پام وکړئ چې کله $!A^i$ په $\Pi_n \Sequent \Lambda_n$ کښې موجود وي،
نو $!A^i$ په $\Pi_{n+1} \Sequent \Lambda_{n+1}$ کښې هم موجود وي، مګر که $i$
په $\Pi_n \Sequent \Lambda_n$ کښې تر ټولو کوچنے شاخص وي۔ څرنګه چې په هر پړاو کښې
د ورزياتو شوو تر ټولو پاسنيو سيکوېنټونو تر ټولو کوچنے شاخص زياتېږي، بالاخره داسې
$\Pi_n \Sequent \Lambda_n$ ته رسېږو چې $!A^i$ پکښې موجود وي او $i$ تر ټولو
کوچنے شاخص وي۔ په پړاو $n+1$ کښې الګوريتم~$!A^i$ راکموي۔ په بله وينا، که
$!A \in \Theta$ وي، د يو $n$ دپاره $\Pi_n = \Pi_n', !A^i$ وي او $i$ تر ټولو
کوچنے شاخص وي۔ او که $!A \in \Xi$ وي، د يو $n$ دپاره
$\Lambda_n = \Lambda_n', !A^i$ وي او $i$~تر ټولو کوچنے شاخص وي۔""")
change(41,131,(121,122),('!B^{k+1}, !C^{k+2}','!B^k, !C^{k+1}'),'The left conjunction expansion uses the index of the original term for the first conjunct, incrementing only the second.')
change(42,(137,142),(126,131),lambda s:s.replace(r'(!B \land !C)^i',r'!B \land !C').replace('^{k+1}','^k'))
change(43,155,(140,141),('^{k+1}','^k'))
file('proof-search/search-algorithm')
change(46,143,129,('ګډ فارمول ئې','$!A$ ئې'),'In the description of topmost sequents the atomicity requirement names the repeated formula explicitly.')
file('proof-search/tableaux')
change(47,(127,132),(120,124),r"""پړاو $n+1$ کښې د هرې پاڼې غوټې دپاره داسې وکړئ:
لومړے، يعنې تر ټولو پاسنے، ناعټومي نښه لرونکے فارمول ومومئ
چې لا ئې د کتنې نښه نۀ وي اخيستې او د $\sFmla{\True}{\lforall}$ يا
$\sFmla{\False}{\lexists}$ په بڼه نۀ وي۔ په دغه فارمول د څانګې د غځولو قاعده وکاروئ۔
کله چې قاعده په هره څانګه کښې وکارول شي چې همدغه نښه
لرونکے فارمول لري، د کتنې نښه پرې کېږدئ۔ (پورته بېلګه په""")
change(48,150,(136,141),'')
change(48,(153,155),(141,144),r"""متناهي پرانيستې څانګه لري چې ټول ناعټومي !!{formula}s ئې د کتنې نښې لري،
پرته له هغو چې د $\sFmla{\True}{\lforall}$ او $\sFmla{\False}{\lexists}$
په بڼه دي او پر ټولو د کارونې وړ ترمونو کارول شوي دي؛ يا لټون يوه""",'The finite open branch must identify both signed quantifier forms excluded from the checking condition.')
change(49,(188,189),(164,168),'سيکوېنټ واخلي؛ تکرارونه لرې کړئ۔')
file('natural-deduction/grafting')
m(101,21,23)
change(102,86,81,(r'\delta_1',r'\delta'),'The proof has a single induction on the height of the unindexed derivation.')
file('natural-deduction/quantifiers')
change(104,(102,103),(111,114),lambda s:s.replace('!A(x,t)','!A(x,c)').replace(r'\Subst{!C}{t}{c}','!C'))
m(104,117,107,'The tree for the last substitution in the existential case shows universal introduction in the accepted source.')
change(104,118,125,(r'\Subst{!C}{t}{c}','!C'),'The eigenvariable condition in the line below the tree is expressed for the original conclusion.')
change(105,138,(141,143),('قوي استقرا','استقرا'),'The proof invokes induction on the number of dirty inferences without specifying strong induction.')
change(105,142,(144,146),('يو ناپاک','يو'),'The selected inference is highest among the eigenvariable inferences, with no extra qualification.')
change(106,(155,157),(157,159),r"""ځانګړي متغير هېڅ استنتاج پکې نشته۔ $a$ دې داسې !!a{constant} وي چې په~$\delta$""")
change('PT-eigen',(176,177),(174,178),'','The conclusion draws the result directly from the induction hypothesis. The extra observation about a second inference becoming clean is absent.')
file('natural-deduction/rules-proofs')
change(109,(127,128),(131,133),lambda s:s.replace('د فارمولونو','د سېکوېنټونو').replace('له نښه لرونکو فرضونو','له بديهي اصولو'))
m(110,152,149)
change(111,(187,188),(191,192),r'  وي، نو د \Intro{\lif} او~\Intro{\lnot} دپاره دا په')
change(112,(200,201),(201,203),lambda s:s.replace('N1c','N2c').replace('N1i','N2i'))
m(114,247,249)
file('natural-deduction/sequents')
change(115,13,13,lambda s:s.replace('N1c','G1c').replace('N1i','G1i'))
change(116,(48,49),(45,47),'')
change(117,(146,147),(137,139),lambda s:s.replace(r"!!a{proof}~$\delta_1'$",'!!a{proof}').replace(r"\delta_1'",r"\delta'"))
change(118,(152,160),(144,152),lambda s:s.replace("_1'","_1"))
file('natural-deduction/translation-G2i')
change(120,26,(24,26),('!C','!A'),'The stated singleton has the first formula variable although the derived formula has the third.')
change(120,31,(30,32),(r'\Log{G2i} کښې، د پرېکون قاعدې سره،',r'\Log{G2ci} کښې'),'The first sentence of the proof names the combined system exactly as printed in the English source.')
change(121,45,42,('N2i','N2c'))
m(122,63,67)
change(123,(93,100),(86,93),lambda s:s.replace(r"!!a{proof}~$\delta_1$",'!!a{proof}').replace(r'\delta_1',r'\pi_1').replace('د ايستلو له قاعدې سره تړلے','فعال'))
change(124,(114,115),(104,106),lambda s:s.replace(r'$\delta$ د',r'$\delta_1$ د').replace(r'$\delta_1$ په پاے',r'$\delta$ په پاے'))
change(125,133,(122,124),(r'\delta_1',r'\pi_1'))
m(126,129,142)
change(126,(152,153),(138,140),'','The formula replacement is followed directly by the result. No context-propagation step intervenes.')
change(127,(170,171),(153,156),lambda s:s.replace(r'\Sequent !B',r'\Sequent !A').replace(r'په~$\delta_2$',r'په~$\pi_2$'))
change(128,(224,253),(199,204),'')
file('natural-deduction/translation-N2i')
change(129,15,(13,15),('G2i','N2i'))
change(130,(57,60),(54,56),r'  !!a{proof}~$\pi_1$ راکوي، چې له هغې څخه $\pi$ د~$!B$ سره د')
change(131,(76,79),(69,72),r"  د $\Gamma_2' \Sequent !B$ ثبوت $\pi_2$ راکوي۔ !!{proof}~$\pi$ داسې اخلو:")
change(132,(105,111),(92,95),r"""  که $!A \ident \lfalse$ وي، پر $\delta_2$ د استقرا
  فرضيه د $\Gamma_2' \Sequent \ $ !!a{proof} راکوي۔ له دې
  څخه !!{proof}~$\pi$ د \LeftR{\Weakening} د مناسبو استنتاجونو
  او له~$!A$ سره د \RightR{\Weakening} په زياتولو ترلاسه کولے شو۔""")
m(133,107,125,'The right-hand derivation explicitly carries the assumption label on the negated formula.')
change(133,(136,141),(115,119),'','The accepted paragraph closes the enumeration at the displayed cut, with no further falsity cut or empty-discharge case.')
change(133,(143,181),(119,122),r"""پام وکړئ چې يوازې د \FalseCl{} ژباړه داسې !!a{proof}~$\pi$ راکوي چې ښي
اړخ ته تر يوه زيات !!{formula} لري۔ يعنې د~\Log{N2i} د !!{proof}
ژباړه يو \Log{G2i}-!!{proof} دے۔""")
file('sequent-calculus/rules-mG3i')
change('PT-key',79,84,('tab:G3c','tab:mG3i'),'The local key distinguishes this table from the existing classical table with the same English identifier. Only the label changes.')
file('natural-deduction/sequents')
change(118,(166,167),(157,159),'','The word meaning respectively already precedes the paired display. The added discharge explanation after it has no counterpart.')
file('natural-deduction/grafting')
change(102,(54,59),(53,56),r"""$\Subst{\delta_1}{\delta_2}{!B^x}$ يو کره !!{proof} دے، او
پرانيستي فرضونه ئې د $\delta_1$ او~$\delta_2$ پرانيستي فرضونه دي۔
د !!{proof}s د پېوندولو په وخت دا شرطونه""")
file('normalization/introduction')
change(134,17,(15,17),('delta_3','delta_1'))
m(135,20,21)
file('normalization/permutations')
change(139,23,22,(r'\land',r'\lor'))
file('normalization/reductions')
change(145,16,(15,16),(' يا~\\FalseInt{}',''))
change(146,(56,70),(55,63),r"""د~$!B$ په بڼه د~$x$ نښې لرونکي پرانيستي فرضونه نۀ دي پاتې۔
د~$x$ نښه لرونکے بل فرض نۀ شته، ځکه د معمول په شان فرض کوو
چې دوه !!{formula}s د يوې نښې لرونکي فرضونه نۀ وي۔ نو د نوي
!!{proof} پرانيستي فرضونه د~$\delta_1$ هماغه دي؛ په~$\delta_2$ کښې د فرضونو
ايستونکے هر استنتاج په $\Subst{\delta_2}{\delta_3}{!B^x}$ کښې
هماغه فرضونه باسي۔ په~$\delta_3$ کښې د فرضونو هر ايستونکے استنتاج ښايي
څو نقلونه ولري، چې په $\Subst{\delta_2}{\delta_3}{!B^x}$ کښې
اړوند فرضونه باسي۔""")
change(146,72,(65,66),(r'$\delta_2$ يا $\delta_3$',r'$\delta_2$، $\delta_3$ يا $\delta_4$'),'The unaffected subproof list names a fourth derivation in addition to the second and third.')
def before_sync(i):
 r=list(csv.DictReader(open('trees/ps/evidence/sync-20261130/PROPAGATION.tsv'),delimiter='\t'))[i-1]
 assert f==r['path']
 return [s.strip('\r\n') for s in r['old'].split('[... edit ...]')]
change(147,(87,97),(80,87),before_sync(790)[0])
change(147,100,(88,91),before_sync(790)[1],'The list of last inferences ends with introduction after the two eliminations.')
change(147,104,(92,94),before_sync(790)[2],'The length-one description here also refers solely to the conclusion of an introduction.')
change('PT-right',(284,297),(276,289),lambda s:s.replace('\\RightLabel{\\FalseInt}\n','').removesuffix(r'\RightLabel{\FalseInt}').rstrip(),'Neither of the two unary nodes in the displayed replacement is labelled in the English tree. The separate Pashto connective between the trees stays in place.')
change(149,314,304,('{y}','{x}'))
file('normalization/translations')
change(153,15,15,('G2i','2i'))
change(154,(26,30),(26,29),lambda s:s[:s.index('چې دلته')].replace('بې‌پرېکونه ','').replace('N2i','N2c')+r"چې د نښه لرونکو !!{formula}s سېټ~$\Gamma'$")
change(155,(39,44),(36,39),r"""!!{proof}s په پاے کښې !!{introduction} قواعد ورزياتوو او
!!{elimination} قواعد يوازې د !!{proof}s په سر کښې، نو هېڅکله د
!!a{elimination} قاعدې د پاسه د !!a{introduction} قاعده نۀ ورزياتوو۔""")
change(155,49,(43,45),(r'$\Log{G2i}+\Cut$',r'\Log{G2i}'),'The proof ending in cut is named by the plain calculus identifier in the accepted conditional.')
change(156,(63,65),(57,59),lambda s:s.replace(r'$\Log{G2i}+\Cut$',r'\Log{G2i}').replace('عادي وي،','،'),'The incomplete condition does not supply normality as an extra premise. The named target system has no added cut suffix.')
change(156,(68,71),(61,65),r"""موردونو لړۍ \OLPLatinPhrase{$S_1$, \dots,~$S_n$} \emph{څانګه} بولو که
$S_1$ بديهيت وي، او هر وخت چې $S_i$ د استنتاج لويه مقدمه
وي، $S_{i+1}$ ئې پايله وي۔ په بله وينا، څانګه په~$\delta$""")
change(157,(79,85),(68,72),'','The statement after the main-branch definition follows directly. No classical detour through structural simulation precedes it.')
change(157,(87,89),(72,76),before_sync(802)[1]+r" دلته $\Gamma'$ هغه")
change(158,108,(92,94),('  که',r'  \item که'),'The elimination case starts a distinct outer list item after the introduction case.')
change(159,(127,129),(111,114),lambda s:s.replace('کموي','بدلوي'))
change(160,138,(121,123),('له وروستي سېکوېنټ پرته ','')) 
change(161,(153,156),(136,141),r"""  اوږدو کښې پر خپل ځاے پاتې کېږي۔ له همدې امله پاييز سياق~$x:!D \land !E$
  لري۔ سربېره پر دې، !!{proof} $\delta$ په
  !!{proof}~$\delta_1$ داسې بدلولے شو: په \Elim{\land}""",'The context is said to stay fixed and the construction is asserted directly. The comment about additions from minor branches is extraneous.')
change(162,(173,182),(156,158),r"""  د استقرا فرضيه پر $\delta_1$ تطبيقېږي، ځکه په $\delta$
  کښې د استنتاجونو شمېر په $\delta'$ کښې له شمېر څخه
  په~$1$ زيات دے۔""")
change(162,184,(160,161),(r"!D, \Gamma_1'",r'x:!D, \Gamma_1'),'The induction sentence has a labelled formula and an unprimed context. The next diagram retains its distinct primed context.')
change(164,(278,281),(249,257),r"""  څانګې په اوږدو کښې پر خپل ځاے پاتې کېږي۔
  له دې امله پاييز سياق~$x:!D \lif !E, \Gamma_1$ لري۔
  د !!{proof} ټوټه $\delta_2$ په
  صحيح !!{proof}~$\delta_2'$ داسې بدلولے شو: په""",'The implication construction is stated affirmatively without attributing it to a suggestion or adding new contextual assumptions.')
change(164,299,271,'  د استقرا','The induction hypothesis is invoked unconditionally in the implication case.')
change(164,(305,309),(274,276),r"""  وروستے استنتاج~$R$ هم وي، نو $\delta_1$ د $0$
  استنتاجونو لرونکے دے۔""",'The source assigns zero inferences to the first proof. The two remarks on minor branches were additions.')
change(164,(311,328),(278,308),r"""  د استقرا د فرضيې له مخې، د $\Gamma_1 \Sequent !D$
  او $!E, \Gamma_1' \Sequent !A$ دپاره په ترتيب سره
  \Log{G2i}-!!{proof}s $\pi_1$ او $\pi_2$ شته۔
  د \LeftR{\lif} په تطبيق !!{proof}~$\pi$ اخلو:
"""+take(e,(281,291))+r"""
  که $!D$ د دروغو فارمول وي، او/يا $!A \ident \lfalse$
  وي، يو يا دوه \RightR{\Weakening} ورزياتوو، مثلاً:
"""+take(e,(294,308)))
change(164,(336,340),(315,317),r"""په عادي~\Log{N1i} يا \Log{N2i}-!!{proof} کښې هر راغلے !!{formula} د پاييز
!!{formula} يا پاييز سيکوېنټ فرعي‌!!{formula} دے۔""",'The corollary states the unqualified subformula property for both calculi. It gives no exception for logical constants or substituted instances.')
change(164,(344,349),(321,325),r"""د~\olref{prop:normal-N2i-to-G2i} له مخې، هر عادي~\Log{N2i}-!!{proof}
په \Log{G2i}-!!{proof} اړولے شو۔ د ثبوت کتنه ښيي چې په
\Log{N2i}-!!{proof} کښې هر راغلے !!{formula} په
\Log{G2i}-!!{proof} کښې هم راځي۔ څرنګه چې \Log{G2i} د \Cut{}
قاعده نۀ لري، د فرعي‌!!{formula} خاصيت لري۔""",'The argument transfers every formula and attributes the property to absence of cut. No separate treatment of the empty right side follows.')
file('propositions-as-types/normalization')
change(169,(14,19),(13,18),lambda s:s.split(' دلته')[0].replace('صحيح ټايپ‌لرونکے ',''))
change(170,25,(22,27),'','The printed length cases move directly from the letter to conjunction. No independent falsity clause intervenes.')
change(170,40,38,take(e,38),'The disjunction length line adds the two unindexed lengths despite the indexed type annotations above it.')
change(170,(45,49),(40,45),lambda s:'\n'.join(s.splitlines()[:3]).replace(r'(\{0\} \cup ','').replace('})','}'),'The prose already supplies zero for a normal term. The display itself takes only the redex set and has no additional explanation of the empty case.')
m(171,54,58,idx=1)
change(172,(92,93),(85,86),r"""        رتبه ئې له $\cutrank{x}$ سره برابره ده، چې
        $\len{!A}$ ده۔""")
change(173,(118,120),(106,110),'    کمه ده۔')
change(174,(135,137),(117,124),'')
change(175,(142,143),(128,129),lambda s:s.replace('صحيح ټايپ‌لرونکي ','').replace('د دې باب په اړوند محاسبوي معنا ',''),'The theorem quantifies over all proof terms and deductions without limiting either to the intended computational interpretation.')
change(175,150,133,('صحيح ټايپ‌لرونکے ',''),'The induction fixes a proof term without repeating a typing condition.')
change(175,164,147,('د دې تګلارې مطلوب ګام دا دے چې','نو وينو چې'),'The lemma is cited as establishing the decrease, not as an unproved goal.')
change(175,(173,181),(151,157),'','The induction closes after the positive-count case. The subsequent counterexample using a function returned by disjunction was added locally.')
change(176,187,(162,164),('د ټاکلي مناسب ترتيب په وسيله محاسبه درېږي','هره محاسبه بالاخره درېږي'),'Every computation eventually halts in this claim. The sentence gives no suitable-order proviso.')
change(176,195,(171,172),'په حقيقت کښې په ټايپ‌لرونکي','Strong normalization is asserted directly. The local lead-in attributes a stronger claim to a separate source.')
change(176,(202,219),(177,178),'اجرا بالاخره ارزښت ورکوي۔','The paragraph ends when every execution produces a value. The citation and translation into a different calculus were added in the proposal.')
change(176,(237,239),(192,195),'ئې د اجرا له ترتيب څخه خپلواک دے۔','The confluence discussion ends with independence of execution order. The editorial disclaimer about an incomplete proof is absent.')
change(177,(267,270),(220,221),lambda s:s.split('۔')[0].replace("$O_1'$","$O_2$")+'۔','After reducing the inner redex first, the projection is said to yield the second component. There is no added instruction to inspect the other overlaps.')
change(177,(279,281),(230,231),lambda s:s.replace('تر پايه\n  وړل شوې ','').replace('د دې\n  فرض لاندې ',''),'The accepted proof opens with any reduction sequence and states the equivalence with confluence immediately.')
change(177,(292,300),(241,246),lambda s:(s.split(' دغه ګډه')[0]+' څرنګه چې\n  '+s.split('څرنګه چې\n  ')[1]).replace('N_2','N_1').replace('همدغه سمدستي پايله','دا').replace('$K',"$N'''"),'The two sequences begin with subscript one throughout the argument. The common reduct is compared directly with the two normal forms without a further reduction to a term K.')
file('propositions-as-types/proof-terms')
change(179,45,41,take(e,41))
change(180,82,78,take(e,78))
m(181,113,118)
file('propositions-as-types/reduction')
m(185,62,64,idx=(1,2))
change(185,(66,77),(62,65),'پکې وي، له اړوندو رېډکسونو سره۔','The extension ends by including the corresponding redexes. No separate relation for beta steps, renaming convention or injection convention is defined before disjunction.')
change(186,108,94,take(e,94))
change(186,(115,117),(98,102),'','The free-occurrence explanation is followed by the function-type reduction without a remark about the opposite branch.')
change(188,(195,197),(175,177),r"""که $M$ د~$\delta$ ثبوت ترم وي، او $N_1$ او $N_2$ په ترتيب د $\delta_1$ او""")
m(189,188,214,idx=(1,0))
file('propositions-as-types/sequent-natural-deduction')
m(190,20,22)
m(190,22,25,'The end formula still names the repeated conjunct even though the later restatement uses two letters.')
change(191,(127,131),(119,123),take(e,(119,123)))
done()
