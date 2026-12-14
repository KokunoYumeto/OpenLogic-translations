# SPDX-License-Identifier: MIT
"""History-adjacent local restorations after comparing the integrated passages."""
import eh_repair as v
from eh_repair import BASE,EN,commits,part,change,Path,sys,csv,rows
rows.clear()
def old(k,lo,hi):return part((BASE/commits[k-1].f).read_text(),lo,hi)
change(304,(48,50),(47,47),old(304,47,47).split('۔ دا تابع')[0]+'۔','The hint ends at the tangent function. The argument about monotonicity and limits gave an extra solution.')
change(319,(9,11),(10,11),'پکار دي چې د (نامتناهيت هاخوا) بازګښت په وسيله د تعريف وړاندې کولو هره هڅه به بريالۍ وي۔','The section states a general aim about any attempt at recursive definition. The claim was narrowed to a rule with a unique value for each initial segment.')
change(326,(17,17),(20,23),r"""چې وروسته راځي۔ نو څرنګه چې
$a$ او $b$ دواړه په پړاو $M$ کښې موجود دي، سټ
$\{a,b\}$ له $M$ نه په هر وروستي پړاو کښې جوړېدلے شي۔""",'The source picks the later stage and uses availability there once. An equal-stage instruction and a repeated justification had been added.')
change(346,(65,67),(64,65),'په تش ډول رښتينے دے۔ همداسې، که له يوې نړۍ هېڅ نړۍ ته لار نۀ وي،','The comparison to terminal worlds follows the vacuous announcement immediately. A supplementary sentence described omitting restriction and reevaluation.')
change(350,(41,44),(43,48),'به روان وي»۔','The closing temporal gloss ends the section. A separate discussion of endpoints under reflexive or irreflexive relations does not appear there.')
change(447,(23,26),(23,26),"""لرونکي ترمونه يې «ارزښتونه» دي او پر ترمونو د راکمېدو اړيکه يې
«د محاسبې قاعدې» برابروي۔ د چرچ--روسر خاصيت وايي چې که محاسبه په
څو لارو پرمخ تللے شي، نو بيا هم د عبارت يوازې يو ارزښت وي۔""",'The reduction relation supplies the rules. The English states that there is one value even with multiple paths and includes no existence proviso.')
change(453,(23,25),(24,28),'عددنښې ته ورسېدئ، هماغه د ځواب په توګه ورکړئ؛ که نۀ، نو تابع ناتعريفه ده۔','The proof returns the numeral and states the undefined case. The level-by-level guarantee and a discussion of search termination were additional.')
change(481,(71,73),(76,77),old(481,76,76),'The definition ends at the freshness condition. There is no rule here concerning lookup outside the list.')
change(450,(17,18),(17,18),r'$\Zero$ يوازې $\lambd[x][\lambd[y][y]]$ دے۔','The accepted proof writes the numeral directly. The ignored outer argument and the explanations of the binder and body implement the open proposal in 484.','formula differs')
def write():
 with (v.OUT/'REPAIR_B.tsv').open('w',newline='',encoding='utf8') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow('edition file line english before after case reason hunk'.split());w.writerows(rows)
if __name__=='__main__':
 write()
 if len(sys.argv)>1:v.apply(Path(sys.argv[1]),'--verify' in sys.argv)
