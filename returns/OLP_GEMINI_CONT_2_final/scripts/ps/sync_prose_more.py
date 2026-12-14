# SPDX-License-Identifier: MIT
"""Review of Pashto editorial notes and shorter prose differences after REPAIR_PR."""
from sync_ledger import *
from sync_stage import passage
def original(f):return passage('prose/REPAIR_PR2',f)
D=OUT.parent/'prose'
scope='applied-modal-logic counterfactuals lambda-calculus many-valued-logic normal-modal-logic turing-machines'.split()
files=[str(p.relative_to(EN)) for k in scope for p in (EN/'content'/k).rglob('*.tex')]
R=[];G=[];texts={}
def get(f):
 a=[p for p in files if p.endswith('/'+f+'.tex')];assert len(a)==1,(f,a);return a[0]
def line(f,n,m=None):return '\n'.join(original(get(f)).splitlines()[n-1:m or n])
def edit(f,x,y,a,b,new,why):
 old=line(f,a,b);f=get(f);s=texts.setdefault(f,original(f))
 assert s.count(old)==1 and old!=new,(f,a)
 R.append(change(f,s[:s.index(old)].count('\n')+1,local(f,x,y),old,new,why,f'Additional prose, English lines {x}–{y}'))
 texts[f]=s.replace(old,new)
def sub(f,x,y,n,b,a,why):
 l=line(f,n);assert l.count(b)==1
 edit(f,x,y,n,n,l.replace(b,a),why)
def editorials():
 edit('applied-modal-logic',9,12,10,10,'په دې برخه کښې د مودالي منطق د ځينو کارونو، لکه زماني او معرفتي منطقونو، په اړه د ازمايښتي مسودې مواد راځي۔','The part note describes experimental draft material. Its list of applications alone omitted that status.')
 edit('normal-modal-logic',9,13,10,11,'  دا برخه د نورمال مودالي منطقونو ميتاتيوري څېړي۔ اوس دا برخه د بنسټيز مودالي\n  منطق د کلاسيکې مطابقت تيورۍ په اړه د الډو انتونېلي له يادښتونو جوړه ده۔','Preserve the present composition of the part as Antonelli’s notes. The previous statement described a discussion merely based on them.')
 edit('normal-modal-logic/sequent-calculus/sequent-calculus',10,13,11,13,'  د مودالي منطق د سېکوېنټي حسابونو په اړه د باب مسوده ده۔ نورو\n  بېلګو او د سموالي او بشپړتيا ثبوتونو ته اړتيا لري۔','The editor calls for examples and soundness and completeness proofs. A topical account of rules and cut had replaced the request.')
 edit('normal-modal-logic/tableaux/tableaux',10,14,11,13,'  د مودالي منطق د مخکښ‌لرونکو تابلوګانو په اړه د باب مسوده ده۔ نورو\n  بېلګو، د بشپړتيا ثبوتونو، او دې بحث ته اړتيا لري چې د تړلو تابلوګانو\n  له ناکامو لټونونو څخه څنګه ضدمدلونه موندلے شو۔','The tableaux editorial asks for further examples, proofs and a discussion of countermodels after failed searches. It does not list those as completed contents.')
 edit('normal-modal-logic/tableaux/soundness',13,20,14,15,'  د سموالي دا ثبوت د کلاسيک قضيېيز منطق د سموالي ثبوت بيا کاروي، يعنې\n  هر څه له سره ثابتوي۔ که د سموالي يو خپلواک ثبوت غواړئ، دا سمه ده۔\n  که مو د عادي تابلو سموالی له مخکې ليدلے وي، دا به تکراري وي۔\n  په پلان کښې ده چې د خپلواکې بڼې او پر نامودالي حالت ولاړې بڼې تر منځ\n  د اوښتو امکان برابر شي۔','Reinstate the repeated classical proof, its intended audience and the proposed switch between two versions. The former explanation only discussed prefix semantics.')
 edit('infinite-valued-logics/goedel',13,15,14,14,'  دا د ګوډل د نامتناهي ارزښته منطق په اړه د يوې برخې لنډه خاکه ده۔','The editorial calls the section a stub on infinite-valued Gödel logic. It does not outline matrices, chains or links to intuitionistic logic.')
 edit('infinite-valued-logics/lukasiewicz',13,16,14,14,'  دا د لوکاشېوېچ د نامتناهي ارزښته منطق په اړه د يوې برخې لنډه خاکه ده۔','The Łukasiewicz note reports the provisional, short form of the section, without an account of rational and finite matrices.')
def particulars():
 sub('primitive-recursion',26,30,28,'تر هغه چې ټول لازم بازګښتي ارزښتونه تعريف شوي وي، ','','The normalization assertion does not require a separate definedness premise for intermediate recursive values.')
 sub('S5-fmp',26,30,29,' تر ټولو نرے فلټريشن تل شته۔','','The filtration argument continues by counting subformulas. It does not assert existence of the finest filtration here.')
 sub('S5-fmp',52,57,57,'د فرعي فارمولونو لپاره تړلے او ','','The observation about the set immediately before taking the filtration is finiteness alone.')
 sub('church-rosser/definitions-and-properties',59,65,60,'د دواړو لړيو وروستي ترمونه د جال د دوو پولو پایونه دي۔ ','','The two chains introduce the grid construction directly, without describing their endpoints before the grid is specified.')
 sub('church-rosser/definitions-and-properties',76,80,75,'، ځکه د دواړو مخکينيو ټکو ګډ پيل د جال د مخکنۍ ليکې او ستنې په تقاطع کښې دے','','The existence of the term is attributed to the Church–Rosser property without the added explanation about an intersection of the preceding row and column.')
 edit('undecidability/verification',231,234,229,229,r'    \num{0}$۔) خو دا هماغه $!C(M, w, n+1)$ دے۔','After identifying the scanned square the source simply identifies the configuration, without a description of the separate tape conjuncts.')
 sub('trakhtenbrot',34,38,37,'د اوږدوالي له دواړو څخه لويه شمېره وي','د اوږدوالي تر منځ لويه شمېره وي','The earlier finite-domain construction chooses the larger of the step count and input length. It does not take a number strictly larger than both.')
 edit('epistemic-logic/properties-accessibility',28,33,29,30,line('epistemic-logic/properties-accessibility',30),'The closure row leaves its condition cell empty. Supplying a description of every binary relation changes the table.')
 edit('bisimulations',96,101,99,102,line('bisimulations',99)+'\n!!{propositional variable}s پوره کول، نو خبره به بله وه۔','The alternative about different propositional variables only states that things would differ. The impossibility argument from atomic valuations is additional.')
 edit('frame-completeness',161,166,159,161,r"""  \item دا سملاسي د~\olref{prop:anotherfive-a} برخې او په
  \olref{thm:completeframeprops} کښې د مسلسل‌والي له ثبوته راځي۔""",'Both cited results supply the conclusion directly. The division of the biconditional into separate directions and the partial-function interpretation are additional.')
 sub('more-filtrations',66,69,67,' د هرې ليکې شرط پر ټولو اړوندو فارمولونو پلي کېږي۔','','The caption names conditions on possible worlds, ending without a universal qualification on each row.')
 edit('public-announcement-logic-lang',37,43,38,40,'د عام اعلان عامل د بکس په شان کار کوي، او د ژبې استقرايي تعريف\nمو هم له دې سره سم ورکړے دے:','The transition introduces the inductive definition by analogy with box. The added explanation about the following formula and a biconditional clause conflicts with the accepted language list.')
 edit('sphere-models',38,43,41,42,r"""$S' \setminus S$ د $S$ او له~$S'$ څخه د بهرنيو نړۍو ترمنځ «پوړ»
دے۔""",'The outer comparison is with worlds outside the larger sphere. The boundary description and its second explanatory sentence were supplied locally.')
 edit('language-epistemic-logic',77,85,79,84,r"""ډلې مشترکه پوهه وي، نو معنا ئې دا ده چې په هغې ډلې کښې د عاملانو
په هر ترکيب کښې دوى ټول پوهېږي چې يو بل پوهېږي چې يو بل
پوهېږي \dots{} تر نامتناهي پورې۔ دا د ډلې له پوهې څخه ډېره پياوړې
ده، او داسې اړيکيز مدلونه په آسانۍ موندلے شو چې پکښې يو !!a{formula}
د ډلې پوهه وي، خو مشترکه پوهه نۀ وي۔ $\CKnows_G !A$ به د دې""",'The epistemic gloss states iteration without end and the stronger status of common knowledge. The finite lists and repetition convention had displaced this explanation.')
if __name__=='__main__':
 editorials();particulars()
 for f,t in texts.items():
  old=original(f);assert t.count('$')==old.count('$') and t.count('{')-t.count('}')==old.count('{')-old.count('}'),f
 write(D/'REPAIR_PR2.tsv',R)
 print(len(R),len(texts))
def editorial_report():
 keep={
 ('epistemic-logic',10):'The chapter note retains the parallel with Antonelli and the rewrite by Yap to add bisimulation and dynamic logic.',
 ('temporal-logic',10):'The short note says only that the chapter covers temporal logics.',
 ('lambda-calculus',9):'The part introduction names Avigad, the overlap, Qian’s internship and the outstanding review and revision.',
 ('parallel-beta-reduction',69):'The missing account of recursive definitions and the promise of a later fix are both retained.',
 ('term-revisited',83):'The note describes transport from raw terms, cites substitution and appeals to the reader’s intuition. The surplus qualification was already removed under prose span 114.',
 ('lambda-definability',10):'Experimental status, explanations and requests for a better organization with proofs and examples remain.',
 ('arithmetical-functions',108):'The editorial shows the shorter multiplication term and the prerequisite explanation of eta reduction.',
 ('arithmetical-functions',134):'The base, exponent and warning about exponent zero appear without the surplus argument removed in earlier batch K.',
 ('introduction',10):'The notes are attributed to Jeremy and the requested consolidation of sections and definability material is explicit.',
 ('many-valued-logic',9):'The opening identifies the material on propositional many-valued logics as a draft.'}
 out=[];pat=r'\\begin\{editorial\}(.*?)\\end\{editorial\}'
 for f in sorted(files):
  en=readfile(EN/f);ps=texts.get(f,original(f))
  for x,y in zip(re.finditer(pat,en,re.S),re.finditer(pat,ps,re.S),strict=True):
   a=en.count('\n',0,x.start())+1;b=ps.count('\n',0,y.start())+1
   key=Path(f).stem,a
   if key in keep:why=keep[key];state='retained after earlier batches'
   else:why=next(z['reason'] for z in R if z['file']==f and 'editorial' in json.loads(z['english']));state='restored'
   out.append(dict(file=f,english_lines=f"{a}-{a+x[0].count(chr(10))}",pashto_lines=f"{b}-{b+y[0].count(chr(10))}",english=quote(x[0]),pashto=quote(y[0]),decision=state,reason=why))
 assert len(out)==17
 write(D/'PR_EDITORIAL.tsv',out)
if __name__=='__main__': editorial_report()
