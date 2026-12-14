# SPDX-License-Identifier: MIT
"""Replay localized corrections against an independent source tree, preserving existing line endings."""
from pathlib import Path
import csv, json, sys, re
from eh_parse import commits
BASE=Path('trees/ps')
EN=Path('trees/en')
OUT=Path('run/records/ps/hunks')
rows=[]
def part(s,i,j):return '\n'.join(s.splitlines()[i-1:j])
def change(k,en_range,before,after,reason,case='missing or divergent passage'):
 h=commits[k-1];f=h.f;s=(BASE/f).read_text()
 en=part((EN/f).read_text(),*en_range)
 if isinstance(before,tuple):before=part(s,*before)
 assert before and s.count(before)==1,(k,before[:70],s.count(before))
 assert after and before!=after,k
 line=s[:s.index(before)].count('\n')+1
 rows.append(['ps',f,line,*[json.dumps(x,ensure_ascii=False) for x in (en,before,after)],case,reason,h.commit+'/'+str(k)])
change(147,(37,42),'د هغه د رمزشننې کار او د ګورډن وېلچمن طرحو د برقي او ميخانيکي بامب په جوړېدو کښې برخه لرله۔ دغه ماشين د اېنيګما د رمز په ماتولو کښې کارېدۀ۔ په بلېچلي پارک کښې د لورېنز د رمز لپاره بل ماشين، کولوسس، وکارول شو۔ ټامي فلاورز او د هغه ډلې دغه الېکټروني ماشين جوړ کړ، چې د ځانګړو دندو لپاره پروګرام کېدے شو۔','په احصائيه او رمزليکنه کښې د ټيورينګ مهارت او د برقي‌ميخانيکي ماشينونو کارول د دې سبب شول چې ډله د «بامب» په نوم د رمز ماتولو د يوه ماشين په جوړولو سره رمز مات کړے شي۔ د هغه خيالونو د نړۍ د لومړي پروګرام کېدونکي الېکټروني کمپيوټر، کولوسس، په جوړولو کښې هم مرسته وکړه، چې په بلېچلي پارک کښې د جرمني د لورېنز د رمز ماتولو دپاره هم وکارول شو۔','The accepted biography credits statistical and cryptographic expertise, identifies the type of machinery and links Turing’s ideas to Colossus. The alternative account named Welchman and Flowers instead.')
change(147,(44,46),'ټيورينګ په 1941 کښې د بلېچلي پارک له خپلې همکارې جون کلارک سره کوژده وکړه۔ له کوژدې لږ وروسته ئې هغې ته څرګنده کړه چې همجنس‌پال دے، او د هماغه کال په وروستيو کښې يې کوژده ماته شوه۔','ټيورينګ همجنس‌پال و۔ له دې سره سره په 1941 کښې ئې د بلېچلي پارک خپلې يوې همکارې جون کلارک ته د وادۀ وړانديز وکړ۔ له وړانديزه لږ وروسته ئې هغې ته څرګنده کړه چې همجنس‌پال دے، او وروسته ئې کوژده ماته کړه۔','The opening statement and the proposal were missing. The final sentence names Turing as the person who later ended the engagement, with no added date.')
change(152,(43,45),'هغه د سولې لپاره اوږد فعاليت وکړ۔ د دويمې نړيوالې جګړې پر مهال ئې د هټلر پر ضد د متحدينو ملاتړ وکړ۔','هغه د سولې دپاره خپل فعاليت جاري وساتۀ۔','The source connects continuing peace activism to the 1961 imprisonment. The additional wartime statement has no counterpart.')
change(153,(40,42),'مخکښې له تدريس څخه لاس واخيست۔','مخکښې په فرايبورګ کښې له تدريس څخه لاس واخيست۔','The withdrawal in 1935 is explicitly located at Freiburg. The appointment paragraph alone previously named the university.')
change(158,(49,50),'نويو ځايي چارواکو\nګېنټسن او د پوهنتون نور پروفېسران','د 1945 د مې پر 7مه نويو ځايي چارواکو\nګېنټسن او د پوهنتون نور غړي','Restores the specific date in May and the wider membership of the university taken into custody.')
change(161,(74,76),r'ټاکل شوې لومړۍ ښځه وه \citep{Feferman1994}۔','ټاکل شوې لومړۍ ښځه وه۔','The mathematics section is already specified. The extra memoir citation here is absent in the accepted paragraph and belongs in the reading list.')
change(188,(47,52),(48,54),r"""جوړښتي لړۍ~\OLPLatinPhrase{$s_0$, \dots, $s_{k-1} = s$} وي چې د جوړښتي قاعدو له مخې
له اټومي !!{formula}s څخه د~$s$ جوړېدل ثبت کړي۔ د هر~$s_i$ کوډ
(او په حقيقت کښې د لړۍ $\tuple{s_0, \dots, s_{k-1}}$ کوډ هم)
د~$s$ له کوډ~$x$ څخه کم دے۔""",'Restore the accepted final index and the asserted strict bound for each entry and the sequence. The additional subformula choice and prime-power bound were proposed in 476-02.')
change(258,(165,167),(166,167),part((EN/commits[257].f).read_text(),165,167),'The display enumerates the first and last tape symbols with an ellipsis. Only the following prose excludes the scanned position. The indexed conjunction belongs to 475-75.','formula differs')
change(258,(169,173),(170,170),r"""پونېنس په وسيله راځي۔ د منځنۍ کرښې هره عاطفه، چې په هغې کرښه کښې
$\Obj S_{\sigma_m}(\num{m},\num{n}')$ نۀ راځي، په~$!C(M, w, n)$ کښې
له اړوندې عاطفې او~$!A(\num{m}, \num{n})$ څخه راځي۔""",'The accepted proof explicitly names the excluded tape position and has no extra argument from successor growth and transitivity at this point.')
change(258,(175,176),r"""که~$m < k$ وي، $!T(M,w) \Entails \num{m} < \num {k}$""",r"""که~$m < k$ وي، $!T(M,w) \Proves \num{m} < \num {k}$""",'The following comparison is stated with syntactic provability in the English proof. The local line used semantic consequence.','formula differs')
change(258,(227,230),(224,226),part((EN/commits[257].f).read_text(),227,230),'The second display, for a left move, repeats the accepted ellipsis and the unchanged blank tail. The explicit indexed exclusion belongs to 475-77.','formula differs')
change(36,(145,147),(144,151),'خو همداسې دي، او ثبوت ئې تاسو ته پرېږدو۔','The source leaves this argument as an exercise. The Cauchy estimates for products and the discussion of representative sequences came from outside the passage.')
change(91,(51,53),(50,51),part((BASE/commits[90].f).read_text(),50,50),'The formula now delimits the first premise correctly. The added verbal scope explanation intervened between the answer and the example about ants.')
change(94,(16,18),(17,18),part((BASE/commits[93].f).read_text(),17,17),'The English moves directly from the displayed instantiation to describing it as a rule. The independent sentence paraphrasing the scope of the quantifier was extra.')
change(137,(103,104),(100,100),part((EN/commits[136].f).read_text(),104,104),'The full stop after optional primitive truth must appear inside the outer conditional. It had survived after both alternatives, even if no such list printed.')
change(182,(72,75),r'د پخپله~$S_i$ د تابعو او هغو',r'د هغو','The next stage uses one application to functions already obtained. The extra alternative explicitly retaining the previous stage does not occur in the definition.')
change(182,(79,80),(74,75),part((BASE/commits[181].f).read_text(),74,74),'The union statement closes the explanation. The additional assertion about a common stage for the inner functions has no source sentence.')
change(233,(47,50),(48,48),'حالت ته ننوځي (او د پټې منځپانګه او د سر ځاے هماغسې پرېږدي)۔','The handover leaves both tape and head alone. The two following statements about stopping in the second machine and extending the alphabet were additional.')
change(296,(35,39),part((BASE/commits[295].f).read_text(),20,20).split('بې‌پايه ده۔ ')[-1],'نو د نامنطقي سمبولونو له ځانګړې زېرمې پرته هم هر هغه څه ويلے شو چې د لومړۍ درجې په ژبه ئې ويلے شو۔','The final comparison concerns all first-order expressible content. The expanded instructions on variable substitutions, arity, avoiding capture and choosing assignments replaced that comparison.')
# More reviewed edits follow.
def write_changes():
 with (OUT/'REPAIR_CANDIDATES.tsv').open('w',newline='',encoding='utf8') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow('edition file line english before after case reason hunk'.split())
  w.writerows(rows)
def apply(root,verify=False):
 for r in rows:
  p=root/r[1];raw=p.read_bytes();s=p.read_text()
  old,new=map(json.loads,r[4:6])
  if new in s and old not in s:continue
  if verify:
   assert new in s,(r[-1],r[1],new[:35])
  else:
   assert s.count(old)==1,(r[-1],old[:40])
   s=s.replace(old,new,1)
   if b'\r\n' in raw:s=s.replace('\n','\r\n')
   p.write_bytes(s.encode())
 print('Verified' if verify else 'Applied',len(rows),'localized changes')
if __name__=='__main__':
 write_changes()
 if len(sys.argv)>1:apply(Path(sys.argv[1]),'--verify' in sys.argv)
