# SPDX-License-Identifier: MIT
"""Manual restoration of local variants that cannot be inverted mechanically.
Line numbers in this file refer to the copy immediately after batch A.
"""
from sync_ledger import *
S=[];edited={}
def loc(i):return rows[i-1]['path'] if isinstance(i,int) else i
def ps(i,a,b=None):
 return '\n'.join(readfile(psfile/loc(i)).splitlines()[a-1:b or a])
def fix(i,a,b,x,y,after,why,key=''):
 f=loc(i); t=edited.setdefault(f,readfile(psfile/f)); source=readfile(psfile/f)
 p=ps(i,a,b); out=after
 # Extend a source fragment to unambiguous context if needed.
 while t.count(p)>1 or not p:
  a-=1;assert a>0
  p=ps(i,a)+'\n'+p;out=ps(i,a)+'\n'+out
 assert t.count(p)==1,(i,a,b,t.count(p),p[:70])
 en=local(f,x,y); k=key or nearest(P,f,x)[2]
 if isinstance(i,int):k=f'PROPAGATION {i} '+k
 S.append(change(f,t.count('\n',0,t.index(p))+1,en,p,out,why+' English lines '+str(x)+'–'+str(y)+'.',k))
 edited[f]=t.replace(p,out)
def swap(i,a,b,x,y,old,new,why,key=''):
 before=ps(i,a,b)
 assert old in before,(i,a,b,old)
 fix(i,a,b,x,y,before.replace(old,new),why,key)
def batch_B():
 fix(391,95,98,94,99,r"""  \OLPLatinPhrase{$b_1$, \dots,~$b_n$} داسې وي چې يو جزوي آيزومورفيزم~$p$ هر~$a_i$
  پر~$b_i$ وړي، او $s_1(x_i) =a_i$ او $s_2(x_i) =b_i$ وي (د
  \OLPLatinPhrase{$i =1$, \dots,~$n$} دپاره)، نو $\Sat{M}{!A}[s_1]$ هله او يوازې هله""",
 'The induction hypothesis names a partial isomorphism. Remove the extra family restriction, cross-reference and condition on all free variables.','477-08 / PROPAGATION 859')
 fix(859,148,148,144,147,ps(859,148).split(':')[0]+':','The definition introduces recursion directly, without the explanatory rank convention.','477-11')
 fix(859,152,155,148,153,ps(859,152).split('که د دواړو')[0]+'که\n     $s_1'+ps(859,153,155).split('$s_1',1)[1].replace('x_k','x_n'),
 'Restore the source subscript in the list of variables and remove the separate length symbol.','477-11')
 fix(432,63,65,61,67,local(loc(432),63,65),'Restore the variable used in all three lines of the commented calculation.')
 swap(432,71,71,72,72,'1927--2005','1927--2006','The accepted biographical aside prints 2006. Preserve the direction and typeface wrapper.')
 swap(436,50,50,51,53,r'$\cardeq{B}{C}$',r'$\cardeq{}{C}$','Only the helper proposition has an empty first argument. The other occurrence remains intact.')
 fix(537,16,30,16,19,ps(537,16),'The accepted section moves directly from its heading to monotonicity. Neither version of the explanatory preface is present.','474-12')
 fix(537,85,94,76,86,ps(537,85,94).replace(r'\cup\{!A\}',r'\cup\{\lnot !A\}').replace(r'\Proves !A \lif',r'\Proves \lnot !A \lif').replace(r'(!A \lif \lfalse) \lif \lnot !A',r'(\lnot !A \lif \lfalse) \lif !A').replace(r'\Proves \lnot !A$',r'\Proves !A$').replace(r'\Gamma_0 \cup \{ !A \}',r'\Gamma \cup \{ !A \}'),
 'Restore the polarity throughout the numbered deduction and remove the added support index in the following assumption.','474-13 / PROPAGATION 163,539')
 swap(537,130,130,119,127,r'!A$',r'!A \lor !B$','The printed third step is a disjunction even though the subsequent prose cites its first disjunct.','474-14 / PROPAGATION 164')
 swap(537,187,187,196,199,'$!A_i$','$!A$','The first axiom test uses an unindexed formula, followed by an indexed substitution.','474-17 / PROPAGATION 543')
 fix(537,206,206,226,228,ps(537,206).replace(r'\Subst{!A}{y}{c}',r'\Subst{!A}{y}{x}',1),'Preserve the first substitution target and the different second target in the contrapositive.','474-18 / PROPAGATION 165')
 fix(575,86,87,122,129,ps(575,86).split('همدارنګه~')[0]+'د\n'+local(loc(575),127,127).rstrip(','),'The forward direction invokes the original left rule directly, without an added negation argument. The distinct reverse reference already agrees.')
 fix(894,31,32,29,32,r"""$!D_{\Struct{M}}$ د لومړۍ درجې د ټولو هغو !!{sentence}s~$!E$
تړون ونيسئ چې په~$\Struct{M}$ کښې""",'The conjunction ranges over all true sentences satisfying the rank bound, without an explicit choice of representatives.','477-32 / PROPAGATION 272')
 fix(894,37,39,34,36,ps(894,37).split('له هر')[0]+'دا بېلتون هم (تر منطقي هم‌ارزۍ پورې)\nمتناهي دے۔','Keep the qualification up to logical equivalence for the disjunction.','477-32')
 fix(894,41,48,38,44,ps(894,41,48).replace(r'\Mod(F){!D}',r'\Mod(L){!D}').replace(r'\models !D$',r'\models_L !D$'),'The conclusion and both directions use the subscripted satisfaction relation for the first-order sentence.','477-32')
 fix(894,52,53,48,50,ps(894,52).split('يو نورمال')[0]+'د متناهي شاهد\n  او لوېنهايم--سکولم خاصيتونه لري۔','The theorem lists compactness and Löwenheim–Skolem only.','477-32 / PROPAGATION 273')
 fix(894,75,75,69,75,r"""د آيزومورفيزم د خاصيت له مخې فرض کولے شو چې ټول~$\Struct{M}_n$ګان
د ژبې ثابتونه په هماغو څيزونو تفسيروي۔ سربېره پر دې، ځکه چې په ژبه
کښې يوازې متناهي ډېرې اټومي !!{sentence}s شته، دا هم فرض کولے شو
چې هماغه اټومي !!{sentence}s پوره کوي (که داسې نۀ وي، د~$\Struct{M}_n$ګانو
يوه فرعي لړۍ اخيستلے شو)۔ $\Struct{M}$ د ټولو~$\Struct{M}_n$ګانو اتحاد""",
 'The source takes a subsequence on one side under the isomorphism property, without the extra reindexing and copy construction.','477-33 / PROPAGATION 52')
 fix(894,83,86,82,87,r"""کړئ۔ اوس~$\Struct{M}$ هغه !!{structure} ونيسئ چې !!{domain} ئې د
$\Struct{M}^*$ او~$\Struct{N}^*$ د !!{domain}s تر څنګ طبيعي
عددونه~$\Nat$ د خپل طبيعي ترتيب~$\le$ سره رانغاړي۔ !!{language} ئې داسې
اضافي محمولونه لري چې د اړوندو !!{domain}s~$\Domain{M}$،~$\Domain{N}$،""",
 'The source reuses the earlier structure symbol and does not add the convention about disjoint right-side names.','477-33')
 fix(894,96,115,96,109,r"""!!{structure}~$\Struct{M}$ يوه درې‌ځاييزه اړيکه~$J$ هم لري، داسې چې
$J(n, \mathbf{a}, \mathbf{b})$ هله او يوازې هله صدق کوي چې
$I_n(\mathbf{a}, \mathbf{b})$ صدق وکړي۔

اوس په هغه !!{language}~$\Lang{L}$ کښې چې په~$R$،~$S$،~$J$ او
نورو نښو پراخه شوې ده، داسې !!a{sentence}~$!D$ شته چې وايي:~$\le$
يو منفصل خطي ترتيب دے چې لومړے خو وروستی غړے نۀ لري، او داسې دے چې
$\Struct{M}_n \models !E$، $\Struct{N}_n \not\models !E$، او په ترتيب
کښې د هر~$n$ دپاره~$J(n, \mathbf{a}, \mathbf{b})$ هله او يوازې هله
صدق کوي چې~$I_n(\mathbf{a}, \mathbf{b})$ صدق وکړي۔

د متناهي شاهد د خاصيت له مخې د~$!D$ داسې يو مدل~$\Struct{M}^*$
موندلے شو چې د هغه په ترتيب کښې يو نامعياري غړے~$n^*$ وي۔ په
ځانګړي ډول،~$\Struct{M^*}$ داسې فرعي !!{structure}s""",
 'Restore the ternary relation, the sentence in the expanded language, and the direct compactness argument. The longer four-place construction changes the proof.','477-34 / PROPAGATION 274')
 fix(894,121,123,114,118,ps(894,121).replace('n^*,n^*-k','n^*-k')+'\n'+ps(894,122)+'\n'+ps(894,123).split('؛ دلته')[0]+'، او سټ~$\\mathcal{I}$ د دې','The concluding partial-isomorphism test has one rank index. The separate stage and the added account of predecessors belong only to the proposed argument.','477-34 / PROPAGATION 275')
 fix(904,13,14,13,23,ps(904,13).split('که~$P$')[0]+rows[903]['old'].replace(r'$0$، $1$، $2$، \dots',r'\OLPLatinPhrase{$0$, $1$, $2$, \dots{}}')+' په بله او'+ps(904,14).split('په بله او')[1],
 'Restore the stated decision assumption and bounded-search claim without the extra cases for missing witnesses. Retain the localized direction wrapper.','475-26')
 fix(904,31,34,47,51,ps(904,31,32).replace(r'm_R(\vec{x}',r'm_R(\vec{z}')+r"""
نو $m_R(\vec x, 0)$ په بنسټيز بازګښت داسې تعريفولے شو:""",
 'Restore the parameter vector printed in the third case and the short lead-in to the recursion.','475-27')
 swap(936,98,98,97,100,'EndSequent','EndSeq','The accepted first definition uses the shorter end-sequent name.','476-15')
 fix(936,111,123,109,112,ps(936,123),'The proposition follows the explanation directly. The two additional predicate definitions are absent.','PROPAGATION 936.1')
 fix(936,132,149,120,131,ps(936,132,135).replace('تړلے ترم','ترم')+'\n'+local(loc(936),124,129)+'\n','The source requires a term and gives two cases for initial sequents, without extra truth or falsity cases.','PROPAGATION 936.2–4')
 swap(936,228,228,212,214,'$p$','$d$','The prose names the end-sequent differently from the preceding display.','476-16')
 swap(936,257,257,241,246,'(p)','(d)','The subderivation criterion begins with a different argument from the quantified display.','476-17')
 swap(936,286,286,272,275,'=y$','=x$','The accepted right-side test ends with the derivation code.','476-18')
 swap(1044,53,53,55,57,'د~$c>0$ دپاره، ','','Remove the additional positivity condition on the modulus.','476-43')
 swap(1044,60,60,61,63,'مثبت او ','','The stated hypothesis is just pairwise relative primality. Keep the localized inline list.','476-43')
 fix(1051,56,58,56,61,ps(1051,58)+'\n'+ps(1051,57).replace(' او بديهي اصل~$!Q_5$','')+'\n'+ps(1051,56),'Keep the printed order of the inductive step and consequence. Remove the extra axiom attribution.','476-51 / PROPAGATION 1050')
 swap(1051,186,186,176,180,'$c$',"$c'$",'Only the occurrence selected for existential generalization is primed.','476-52')
 fix(1088,43,44,42,45,ps(1088,43).replace('OProv','Prov')+'\nخو ځکه چې'+ps(1088,44).split('ځکه چې')[1],'The source uses the external predicate name in this sentence and contains no appended comparison with the internal symbol.','476-24 / PROPAGATION 1085')
 fix(1088,85,86,82,84,ps(1088,85).replace(' د اثبات وړ هم‌ارزي','')+'\n'+ps(1088,86).replace(r'\liff',r'\ident'),'Restore identity in the justification and keep the layout break between its two parts.','476-26')
 swap(1125,33,33,33,34,'لامبډا-تعريفېدونکې','بنسټيزه بازګشتي','The accepted proof invokes primitive recursiveness despite the more general lemma statement.','484-21')
 swap(1125,57,63,55,61,r'\fn{Succ}','S','Use the same short successor symbol as the fixed-point equation.','484-22')
 fix(1125,65,97,63,66,r"""د ثبوت د بشپړولو دپاره~$G$ ترم~$\lambd[x][H(\num 0)]$ ونيسئ۔
بيا~$G$،~$g$ !!{lambda define}s کوي؛ په بله وينا، د هر~$m$ دپاره،
که~$g(m)$ تعريف شوې وي، $G(\num m)$،~$\overline {g(m)}$ ته
تقليلېږي، او که نۀ وي، هېڅ عادي بڼه نۀ لري۔""",
 'Restore the short conclusion with both defined and undefined cases. The proposed search algorithm, additional terms and closure proofs do not occur here.','484-22')
 swap(1332,202,203,200,204,r'\TRule{\False}',r'\TRule{\True}','Select the closing branch by its parent formula and restore the printed polarity of the negation justification.','480-87')
 fix(1344,170,172,165,168,ps(1344,170),'The table has no separate qualification concerning the base calculus.','480-55')
 for ln,e in ((180,174),(185,179),(189,183),(194,188),(203,197),(212,206)):
  fix(1344,ln,ln,e,e+1,ps(1344,ln)+r' $\Box$,','Restore the unconditional box preceding the conditional rules for '+local(loc(1344),e,e).split('&')[0].strip()+'.')
 fix(1344,276,278,268,271,ps(1344,276),'The displayed derivation goes directly from the box step to left negation.','480-58')
 fix(1344,306,311,294,297,'څخه ثبوت نۀ لري۔ دلته د~\\Cut{} په کارولو','The example makes an unrestricted claim about cut and immediately introduces the derivation.','480-59')
 swap(1344,353,355,338,340,r'\LeftR{\Exchange}',r'\RightR{\Exchange}','Keep the right exchange label on the antecedent permutation in the diamond-only branch.','480-61')
 fix(1445,27,27,27,31,split(rows[1444]['old'])[0]+'\n'+ps(1445,27),'The convention at the beginning of the part is explicitly referenced before the statement about parameters.','479-53')
 swap(1445,31,31,33,34,'د سټونو تجمعي-تکراري تصور','د سټونو زموږ تجمعي-تکراري تصور','Preserve the possessive in the description of the cumulative-iterative conception.','479-53')
 write(OUT/'REPAIR_B.tsv',S)
 print(len(S),len(edited))
if __name__=='__main__':batch_B()
