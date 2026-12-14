# SPDX-License-Identifier: MIT
"""Four local interventions found by reviewing apparently direct matches against the wording in the active Arabic files."""
from sync_ledger import change
from sync_stage import *
W=Path('work/locale/ar')
def repair():
 result=[]
 key='sync/REPAIR_REFINE2'
 def add(i,h,x,y,b,a,why):
  f=tri[i]['file']
  t=passage(key,f) if key in Path(__file__).with_name('batches.txt').read_text().split() else readfile(W/f)
  assert t.count(b)==1,(i,t.count(b))
  line=t[:t.index(b)].count('\n')+1
  en='\n'.join(readfile(EN/f).splitlines()[x-1:y])
  result.append(change(f,line,en,b,a,why,'PROPAGATION '+str(i)+' / '+h))
 add(156,'474-05',38,45,r'لكل حد مغلق $t$ ولكل مجموعة~$\Gamma$',r'لكل حد $t$ ولكل مجموعة~$\Gamma$','The first proposition ranges over any term. The preceding axiom schemas keep their explicit restriction to closed terms.')
 add(764,'483-21',40,47,r"""!!{proof}s في~\Log{N2i} لمتتاليات تقابل مقدمات تلك القاعدة. وبإعادة
  الوسم عند الحاجة، نستطيع أن نفترض أن وسوم التفريغ والوسوم المقيّدة في هذه
  البراهين متميزة، وأنها متباينة بعضها عن بعض بين براهين المقدمات المختلفة
  أو المنسوخة، وأن الوسم~$x$ لا يظهر فوق استدلال يفرّغه إلا إذا كان ذلك
  الاستدلال يفرّغه بالفعل.""",r"""!!{proof}s في~\Log{N2c} لمتتاليات تقابل مقدمات تلك القاعدة. وبإعادة
  الوسم عند الحاجة، نستطيع أن نفترض أن وسوم التفريغ في تلك البراهين
  متميزة، وأن الوسم~$x$، إذا فُرّغ أصلًا، لا يظهر إلا فوق استدلال يفرّغه.""",r'The induction step names $\Log{N2c}$ and asks for distinct discharge labels with occurrences above the discharging inference. It adds no condition on bound labels or copies of premise proofs.')
 add(1300,'480-35',101,106,'عند جميع الأعداد الزوجية الموجبة ولا يصدق','عند جميع الأعداد الزوجية ولا يصدق','The text calls these even numbers. Positivity is already specified in the definition of the worlds and does not qualify this phrase.')
 add(1320,'480-79',23,30,'على الصيغة الموقعة الواحدة إلا مرةً واحدةً أيضًا','إلا مرةً واحدةً أيضًا','The phrase about each signed formula belongs to the preceding sentence about propositional rules. The next sentence states one application producing one new prefix.')
 write(OUT/'REPAIR_REFINE2.tsv',result)
 print(len(result))
if __name__=='__main__':repair()
