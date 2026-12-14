# SPDX-License-Identifier: MIT
"""Pashto changes discovered by direct comparison of unmerged proposals."""
from pathlib import Path
import csv,json,sys
import pr_map as p
from eh_parse import commits
OUT=Path('run/records/ps/proposals')
rows=[]
def edit(id,before,after,reason,form=False,en_lines=None):
 fn=p.H[id]['path'] if id in p.H else commits[181].f
 src=Path('trees/en')/fn
 a,b=en_lines or p.pos(p.H[id])[:2]
 en='\n'.join(src.read_text().splitlines()[a-1:b])
 assert before and after and before!=after
 rows.append([fn,id,en,before,after,reason,'formula differs' if form else 'missing or divergent passage'])
def add():
 edit('accepted-182','د همدې پړاو پر تابعو',r'د~$S_i$ پر تابعو','The current stage was expressed verbally after the explicit inclusion of the preceding functions was removed. The accepted definition uses the indexed stage itself.',True,(73,75))
 edit('470-07',r'\citealt[\S{}XV]{Berkeley1734}',r'\citealt[\S{}XIII]{Berkeley1734}','The source gives section thirteen for the quotation on the double use of a sign. The fifteenth section belongs to the proposal.')
 edit('470-13',r"""د کانتور له نتيجې څخه په الهام، پېانو وپوښتل چې ايا له يوې
تړلې عددي وقفې څخه داسې \emph{پيوسته} تصوير شته چې د مربع
هرې نقطې ته ورسېږي۔ داسې تصوير ته \emph{ځای ډکوونکے منحني خط}
وايو۔ په \citeyear{Peano1890} کښې پېانو همداسې منحني جوړه کړه۔
پيوستون د دې جوړښت شرط دے۔ که د منحني مشتق هم پيوسته وے، نو
انځور به يې صفر مساحت لرلے او مربع به يې نۀ شوے ډکولے۔
اقليدس خط «بې پلنوالي اوږدوالے» تعريف کړے و (لومړے کتاب،
تعريف 2)۔ د پېانو منحني بيا د مربع پر هرې نقطې تېرېږي۔""",r"""د کانتور له نتيجې څخه په الهام، پېانو په دې فکر پيل وکړ چې ايا يو خط
په يوه مستوي باندې په \emph{همواره توګه} انځورېدلے شي۔ دا به
\emph{ځای ډکوونکے منحني خط} وي۔ په \citeyear{Peano1890} کښې پېانو همداسې منحني جوړه کړه۔
دا په رښتيا له وجدان سره مخالفه خبره ده۔ اقليدس خط «بې پلنوالي اوږدوالے» تعريف کړے و (لومړے کتاب،
تعريف 2)، خو پېانو ښودلې وه چې که خط په مناسبه توګه تاو راتاو شي، اوږدوالے ئې په پلنوالي بدلېدے شي۔""",'Restores the smooth mapping question and Euclid’s contrast with turning length into breadth. The explanation using area and a continuous derivative belongs outside this passage.',False,(52,58))
 edit('471-03',r'= [\mathrm{b} \circ \mathrm{a}]$، يا $\mathrm{a} \sqsubseteq \mathrm{b}$،',r'= [\mathrm{b} \circ \mathrm{a}]$، يا $\mathrm{a} \sqsubseteq b$،','Only the second disjunct uses an italic final letter in the accepted line. The succeeding comparison retains its own upright letter.',True)
 edit('472-15','په همدې ډول د جوړښتي استقرا وړ سټونو غړي هم له خپل بنسټ نه په متناهي ګامونو جوړېږي۔','دا د هر هغه سټ ځانګړنه ده چې استقرا پرې کولے شو۔','The accepted statement ranges over any set admitting induction. Restricting the claim to sets admitting structural induction narrows its scope.')
 edit('472-16',r'د لومړنيو $n$ مثبتو طبيعي عددونو جمع',r'د لومړنيو $n$ طبيعي عددونو جمع','Retain the initial natural numbers as stated, without the additional positivity condition.')
 edit('472-16','د صفر عددونو جمع','د لومړنيو صفر طبيعي عددونو جمع','The corresponding base case identifies the first zero natural numbers explicitly.')
 edit('472-18','هر عملګر له داسې تابعې سره سمون لري چې له اړينو !!{formula}s څخه يو نوے !!{formula} جوړوي او هماغه عملګر پرې کاروي۔','هر عملګر د !!{formula}s له داسې تابعې سره سمون لري چې دغه دوه د هماغه عملګر په وسيله سره تړي او يو نوے !!{formula} ورکوي۔','The accepted explanation joins two formulas. The count had been replaced by an unspecified number of required inputs. The existing safe formula token denotes the first schematic letter.',False,(90,95))
 edit('472-21','طبيعي عددونه تر ټولو کوچنے سټ دے چې صفر پکښې غړے وي او','طبيعي عددونه تر ټولو کوچنے سټ دے چې','The smallest-set condition in the accepted item is successor closure alone. The explicit zero-membership requirement was added in the proposal.')
def apply(root,verify=False):
 out=[]
 for fn,id,en,old,new,why,case in rows:
  t=root/fn;src=t.read_bytes();s=t.read_text()
  if old in s:
   assert not verify and s.count(old)==1,(id,old[:70],s.count(old))
   s=s.replace(old,new,1)
   t.write_bytes((s.replace('\n','\r\n') if b'\r\n' in src else s).encode())
  assert new in s and old not in s,(id,fn,old[:55])
  out.append(['ps',fn,s[:s.index(new)].count('\n')+1,*[json.dumps(x,ensure_ascii=False) for x in (en,old,new)],case,why,id])
 with (OUT/('REPAIR_470_477.tsv' if __name__=='__main__' else 'REPAIR_470_477_BATCH.tsv')).open('w',encoding='utf8',newline='') as fh:
  w=csv.writer(fh,delimiter='\t',lineterminator='\n')
  w.writerow('edition file line english before after case reason hunk'.split())
  w.writerows(out)
 print(len(out),'validated')
if __name__=='__main__':
 add();apply(Path(sys.argv[1]),'--verify' in sys.argv)
