# SPDX-License-Identifier: MIT
"""Manual Pashto changes to passages flagged by asymmetric prose spans."""
from pathlib import Path
import sys,csv,json
from sync_apply import apply
from st_quote import extract,write
D=Path('run/records/ps/prose')
# Frozen coordinates in the initial secondary screen, keyed by prose_full row.
F={278: ['12.4', '1387', 'content/intuitionistic-logic/semantics/topological-semantics.tex', '70', '70', '71', '72'], 289: ['12.0', '660,661,662,663,664,665,666,667,668,669,670,671,672', 'content/proof-theory/sequent-calculus/proof-examples.tex', '271', '273', '215', '216'], 310: ['11.5', '1390,1391,1392,1393', 'content/intuitionistic-logic/soundness-completeness/lindenbaum.tex', '100', '100', '102', '104'], 355: ['10.6', '772,773,774,775,776,1560', 'content/proof-theory/natural-deduction/translation-N2i.tex', '96', '97', '103', '105'], 440: ['9.3', '32,1382,1383', 'content/intuitionistic-logic/introduction/bhk-interpretation.tex', '110', '111', '105', '106'], 876: ['6.6', 'none', 'content/proof-theory/natural-deduction/rules-N2.tex', '103', '104', '103', '105'], 1018: ['5.9', '788,789,790,791,792', 'content/proof-theory/normalization/reductions.tex', '1', '13', '1', '14'], 1082: ['5.7', '708,709,710,711,712,713,714,715,716,717,718', 'content/proof-theory/cut-elimination/ce-topmost.tex', '37', '39', '33', '34'], 1228: ['5.2', '70,71,72,73,74,75,76,635', 'content/proof-theory/proof-search/search-algorithm.tex', '47', '49', '49', '51'], 1332: ['4.9', 'none', 'content/intuitionistic-logic/soundness-completeness/truth-lemma.tex', '61', '61', '72', '73'], 1588: ['4.2', '762,763,764,765,766,767,768,769,770,771', 'content/proof-theory/natural-deduction/translation-G2i.tex', '92', '94', '100', '103'], 1613: ['4.2', '1381', 'content/intuitionistic-logic/introduction/axiomatic-derivations.tex', '1', '17', '1', '18'], 1683: ['4.0', '442,443,444', 'content/propositional-logic/syntax-and-semantics/completeness.tex', '35', '35', '32', '32']}
base=sys.argv[1] if len(sys.argv)>1 else 'work/locale/ps'
rows=[];notes=[]
def passrow(i,why):
 r=F[i];notes.append([i,r[2],*r[3:7],'retained',why])
def add(ii,n,m,j,k,a,why):
 if not isinstance(ii,list):ii=[ii]
 i=ii[0];r=F[i];f=r[2]
 en=extract(Path('trees/en',f).read_text(),n,m)
 ps=Path(base,f).read_text()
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
 rows.append(['ps',f,j,*[json.dumps(s,ensure_ascii=False)for s in (en,old,after)],'missing or divergent passage',why,'Secondary prose span '+','.join(map(str,ii))+f' English lines {n}-{m}'])
add(278,69,71,71,71,r'رښتيا وي چې~$!A$ پکې رښتيا وي؛ يعنې د هر~$X$ دپاره،','The source quantifies over each space. The edition substituted all topological models with every open valuation.')
add(289,270,272,215,215,[('په عمومي ډول د قواعدو','د قواعدو'),('که ټاکلے ثابت په کيڼ فورمول کښې په رښتيا راځي، لاندې','لاندې')],'The alternate order and the invalid proof are asserted without a restriction on actual occurrence of the constant.')
add(310,99,101,103,103,'  وي۔ د هر','The finite subset is followed by the per-member stage choice. The source does not split off the empty subset first.')
add(355,96,97,103,104,r'\item که $R$ د \FalseCl{} قاعده وي، $\delta$ داسې ختمېږي:','The classical absurdity case opens without a qualification about the presence of the displayed labelled assumption.')
add(440,109,111,105,105,[('همدا مطلوبه جوړونه ده۔','اوف!{}')],'The example concludes with an exclamation of relief. It had been changed into a statement that this is the required construction.')
add(876,102,105,104,105,r'نۀ راځي۔ $\Gamma_i$~د نښه لرونکو \psOblique{!!{formula}s}~$x :','The rule caption imposes the condition on the conclusion only here, without adding the major premise of existential elimination.')
add(1018,13,16,13,13,[('لومړے د معرفي کولو د قاعدې حالت اخلو۔ ','')],'The reduction discussion starts with the length-one cut condition and does not preselect an introduction-rule case.')
add(1082,37,39,34,34,[('؛ رتبه لومړے د کمېدو معيار دے، او په عين رتبه کښې لوړوالے کمېږي','')],'The statement of double induction lists height and rank. A separate convention for their priority had been inserted.')
add(1228,46,49,50,50,[('دا شمېرنه په اغېزمنه توګه کوو، مثلاً د ترمونو د نښو د کوډ د اوږدوالي او بيا د الفبا د ترتيب له مخې۔ ','')],'The choice of the first absent constant leads to assigning sets to sequents, without fixing an enumeration by code length and alphabet.')
add(1332,60,62,72,74,r'''        \subseteq \Delta(\sigma')$ وي، نو که $\Delta(\sigma') \Proves !B$ وي،
        $\Delta(\sigma') \Proves !C$ هم وي۔''','The inclusion is followed by a conditional derivability assertion. The intermediate claim about propagating the conditional and naming its elimination were supplied.')
add(1588,92,94,101,102,r'    په~\Log{N2i} کښې !!a{proof} ده۔','The contraction translation ends at the proof assertion. An instruction on maintaining discharge sites was added before the next item.')
add(1613,13,15,14,16,'''او په تاريخي لحاظ لومړني !!{derivation} نظامونه دي۔ د کلاسيک
قضييز منطق په څېر کار کوي۔''','The first paragraph states that the systems work as in classical logic. A breakdown into finite sequences, modus ponens and choice of schemas replaced the general statement.')
add(1683,34,38,32,32,[('، نو دواړه غړي يو ځاے کېدے نۀ شي',''),('دا د $\\Gamma$ له اعظمي والي سره ټکر لري۔ نو له دغو دوو فورمولونو څخه کټ مټ يو په سټ کښې دے او دواړه لوري ثابت شول۔','دا معنا لري چې $\\Gamma$ اعظمي نۀ دے۔ بل لورے په همدغه ډول ثابتېږي۔')],'The first truth-lemma item concludes with nonmaximality and a parallel proof of the converse. It had been replaced by a claim that both directions were already established.')
import re
def ed(key,file,text,reason):
 f='content/'+file+'.tex'
 def item(root):
  src=Path(root,f).read_text()
  hit=re.search(r'\\begin\{editorial\}(.*?)\\end\{editorial\}',src,re.S)
  return src[:hit.start()].count('\n')+1,src[:hit.end()].count('\n')+1
 n,m=item('trees/en');j,k=item(base)
 F[key]=['','',f,n,m,j,k];add(key,n,m,j+1,k-1,text,reason)
ed('ed1','intuitionistic-logic/semantics/semantics','''دا باب د شهودي منطق د معناپوهنې تعريفونه راغونډوي۔ تر اوسه
يوازې د کرېپکي او توپولوژيکي معناپوهنې بيان شوې دي۔ لا د دې
بېلګې نشته چې مدلونه څنګه فارمولونه رښتيني کوي، او نۀ د هغو
ثبوتونو بېلګې شته چې فارمولونه معتبر دي۔''','The semantics editorial specifies the two approaches covered so far and the two kinds of examples still missing. Those limitations had disappeared.')
ed('ed2','intuitionistic-logic/introduction/bhk-interpretation','''  د بي‌اېچ‌کې د تفسير په کارولو د شهودي قضيو د اعتبار ثبوتونه
  ګنګس کوونکي دي؛ په ښه ډول وضاحت ئې پکار دے۔''','The BHK editorial calls the proofs confusing and asks for clearer explanations. A new summary of the construction clauses displaced that request.')
ed('ed3','intuitionistic-logic/tableaux/tableaux','''د شهودي منطق د مخکښ‌لرونکو تابلوګانو د باب مسوده ده۔ نورې
بېلګې، د بشپړتيا ثبوتونه او دا بحث غواړي چې د تړلو تابلوګانو
له ناکامو لټونونو څخه څنګه مخالف مدلونه موندلے شو۔''','The draft tableau notice identifies missing examples, completeness proofs and countermodel discussion. It had been replaced by a synopsis of soundness.')
ed('ed4','intuitionistic-logic/soundness-completeness/soundness-completeness','''دا باب د قضييز شهودي منطق د سموالي او بشپړتيا پايلې راغونډوي۔
يوه پېژندګلو غواړي۔ د بشپړتيا ثبوت د ثابتېدنې په اړه داسې
حقيقتونه کاروي چې بايد چرته په څرګنده بيان او ثابت شي۔''','The introduction and explicit provability facts still required by the editorial were omitted in favor of a description of the two results.')
ed('ed5','intuitionistic-logic/soundness-completeness/soundness-axd','''د سموالي ثبوت پر دې حقيقت ولاړ دے چې ټول بديهي اصول په شهودي
منطق کښې معتبر دي؛ دا لا ثابتول غواړي، مثلاً د معناپوهنې په باب کښې۔''','The note identifies the unproved validity premise and suggests the semantics chapter. The translation instead described possible derivation lines.')
ed('ed6','sets-functions-relations/sets/proofs-about-sets',r'''د دې برخې ځاے \verb|content/methods/proofs| نيولے دے او په
اصلي ټاکنه کښې له دې بابه لرې شوې ده۔''','The methods path points to the superseding section. The original editorial also says this section was removed from the chapter by default.')
write(D/'REPAIR_ST2.tsv','edition file line english before after case reason hunk',rows)
write(D/'REVIEW_ST2.tsv','prose_full_or_editorial file en_start en_end ps_start ps_end disposition reason',notes)
print(len(rows),'secondary edits')
if len(sys.argv)>2:apply(Path(sys.argv[2]),D/'REPAIR_ST2.tsv')
