# SPDX-License-Identifier: MIT
"""One remaining addition in the completeness statement, located while checking row 425."""
from sync_ledger import change
from sync_stage import *
W=Path('work/locale/ar')
def repair():
 f=tri[425]['file']
 key='sync/REPAIR_REFINE'
 t=passage(key,f) if key in Path(__file__).with_name('batches.txt').read_text().split() else readfile(W/f)
 b='لكل مجموعة غير خالية من متتاليات كوشي، مأخوذة بفئات تكافئها، إذا كان'
 a='لكل مجموعة غير خالية من متتاليات كوشي، إذا كان'
 assert t.count(b)==1
 x=t[:t.index(b)].count('\n')+1
 why='The completeness theorem concerns sets of Cauchy sequences. The explicit passage to equivalence classes belongs to the preceding ordered-field theorem and exercise, where it remains.'
 en='\n'.join(readfile(EN/f).splitlines()[175:179])
 write(OUT/'REPAIR_REFINE.tsv',[change(f,x,en,b,a,why,'Completeness statement before PROPAGATION 425')])
if __name__=='__main__':repair()
