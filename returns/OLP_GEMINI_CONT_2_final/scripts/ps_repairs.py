# SPDX-License-Identifier: MIT
"""Apply only the specific findings to the verified checkpoint Pashto text."""
from pathlib import Path
import csv,hashlib,json
root=Path('work/locale/ps')
cp=Path('cp/releases/ps')
rec=Path('run/records/ps')
def lines(s):return s.splitlines()
def sha(b):return hashlib.sha256(b).hexdigest()
def append(p,row):
 with p.open('a',newline='') as w:csv.writer(w,delimiter='\t').writerow(row)
def span(p,a,b):return '\n'.join(lines(p.read_text(encoding='utf-8-sig'))[a-1:b])
def rd(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
units={r['path']:r for r in rd(cp/'FILE_LIST.tsv')}
sources={}
repairs=[];findings=[]
def fix(item,stub,ea,eb,ps,old,new,why,kind,english_problem='',proposed=''):
 n='content/'+stub+'.tex'
 base=(cp/'repo'/n if (cp/'repo'/n).exists() else Path('trees/ps')/n).read_bytes()
 assert sha(base)==units[n]['sha256']
 original=sources.setdefault(n,base)
 en=span(Path('trees/en')/n,ea,eb)
 sep='\r\n' if b'\r\n' in original else '\n'
 assert old.count('\n')==new.count('\n')
 a=old.replace('\n',sep).encode();b=new.replace('\n',sep).encode()
 start=original.index(a,sum(len(line)for line in original.splitlines(True)[:ps-1]))
 assert original[:start].count(b'\n')+1==ps,(n,ps,start)
 sources[n]=original[:start]+b+original[start+len(a):]
 repairs.append(['ps2-'+item,'ps',n,ps,en,old,new,kind,why,'a699128f '+n+' '+str(ea)+'–'+str(eb),item])
 if english_problem:findings.append([n,str(ea)+'-'+str(eb),en,english_problem,proposed,'No match in supplied PRs 470–484.'])
fix('OLCMP-001','computability/recursive-functions/introduction',41,43,39,
'له بنسټيزو تابعو څخه د\nترکيب او بنسټيز بازګښت په کارولو','يوازې د\nبنسټيز بازګښت په کارولو',
'The older correction inserted the initial functions and composition. The accepted parenthesis says just primitive recursion. Neither the proposal diffs nor the errata register includes this insertion.',
'unrecorded addition','The informal description omits the initial functions and closure under composition used in the subsequent definition.','Say that the functions are built from the initial functions by composition and primitive recursion.')
fix('OLCMP-018','computability/computability-theory/introduction',36,39,37,
'$k$-مې $n$-ځاييزې جزوي محاسبه کېدونکې تابع','$k$-مې $n$-ځاييزې جزوي بازګشتي تابع',
'The final noun phrase deliberately substituted computable for recursive. Keep the English distinction in the enumeration without touching the preceding universal-function discussion.',
'unrecorded substitution','The last phrase switches from partial computable to partial recursive within the same enumeration, without indicating the equivalence used.','Keep the term partial computable in the final noun phrase or cite the equivalence.')
fix('OLNML-035','normal-modal-logic/tableaux/soundness',40,42,41,
'تعريف مودالي مدلونو او مخکښونو ته وغځوو۔','تعريف مودالي مدلونو او مخکښونو ته وغځوو۔ خو له دې سره بيا ثبوت اسانه دے۔',
'The paragraph stopped at the extension to prefixes. Supply the closing assessment of the proof before the definition.', 'missing sentence')
fix('OLCNT-002','counterfactuals/introduction/material-conditional',42,44,43,
'د مادي شرطي نفي د هغه د مقدم او د پايلې د نفي له\n    عطف سره هم‌ارزښته ده',
'کاذب مادي شرطي د هغه د مقدم او د پايلې د نفي له\n    عطف سره هم‌ارزښته دے',
'The earlier source note replaced a false conditional with its negation. Restore the adjective and its agreement. Preserve both formal entailments and the following truth condition.',
'unrecorded substitution','A false conditional and its negation have opposite truth values. The two entailments use the negation of the conditional.','Begin with the negation of a material conditional.')
fix('OLCMP-123a','proof-theory/cut-elimination/introduction',92,94,90,
r'په حقيقت کښې ښيو چې يوازې \Cut{} نۀ،',r'په حقيقت کښې دا نۀ ښيو چې \Cut{} لرې کېدے شي،',
'The English separates the rule proved eliminable from the ordinary cut. The extra word for only turned the distinction into a claim about both rules.', 'translation slip')
fix('OLCMP-123b','proof-theory/cut-elimination/introduction',100,104,99,
'د ګډ سياق په پرېکون کښې دواړه مقدمې يو سياق لري او پايله ئې يو نقل ساتي۔','',
'The source goes from the rule display directly to weakening and contraction. The intervening explanation is a historical addition outside the recorded label proposal.', 'unrecorded addition')
fix('OLLAM-032','lambda-calculus/syntax/beta',49,51,54,
'هر ترم عادي بڼې ته نۀ رسېږي۔ که د يوه ترم عادي بڼه شته،\nنو يکتا ده، لکه وروسته چې به ئې ووينو۔',
'پوښتنه کېدے شي چې د يوه ترم عادي بڼه يکتا ده که نۀ۔\nځواب هو دے، لکه وروسته چې به ئې ووينو۔',
'The prior correction replaced the question with an assertion about existence. Restore the question and its answer, leaving the definition and the promised later proof in place.', 'unrecorded substitution')
# additional findings
fix('NML-PREFIX','normal-modal-logic/tableaux/countermodels',31,34,33,
'ځله پلې شي، خو د هرې مقدمې او کارېدلي مخکښ د جوړې لپاره\n  يو ځل بس دے۔ د بشپړې تابلو د جوړولو په ثبوت کښې مو وليدل\n  چې د مودالي ژورتيا حد د نويو مخکښونو شمېر محدودوي۔ نو',
'ځله پلې شي، خو د هر مخکښ لپاره يوازې يو ځل، او يوازې\n  متناهي ډېر نوي مخکښونه جوړېږي۔ نو له متناهي ډېرو\n  پړاوونو وروسته',
'The English limits application per prefix and states finiteness directly. The added premise pairs and modal-depth justification are absent. Restore the omitted finite stage count, retaining the outcome registered under ES-FORM-13-12.', 'unrecorded addition and omission')
fix('NML-BRANCH','normal-modal-logic/tableaux/countermodels',174,178,182,
'}{}\n\\iftag{prvDiamond}{','}\n{',
'The two translated examples form the then and else arguments of a single Box test in the accepted source. Two independent guards had printed both examples when both connectives were primitive.', 'unrecorded branch change')
fix('NML-CLOSE','normal-modal-logic/tableaux/countermodels',303,305,317,
'}{}','}', 'The second example now closes the else argument. The former empty fallback belonged to a second, independent Diamond test.', 'unrecorded branch change')
for n,b in sources.items():
 p=root/n
 assert sha(p.read_bytes()) in (units[n]['sha256'],sha(b)),n
 p.write_bytes(b)
 print(n,sha(b))
for f,rows in [('REPAIR.tsv',repairs),('ENGLISH_FINDINGS.tsv',findings)]:
 p=Path('run')/f;old=rd(p);ids={tuple(r.values())for r in old}
 for row in rows:
  if tuple(map(str,row))not in ids:append(p,row)
with (rec/'TEXT_CHANGES.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['path','cp09_sha256','current_sha256','repairs'])
 for n,b in sources.items():w.writerow([n,units[n]['sha256'],sha(b),','.join(r[0] for r in repairs if r[2]==n)])
