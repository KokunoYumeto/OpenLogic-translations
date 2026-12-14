# SPDX-License-Identifier: MIT
"""Restore three local passages preserved by partial reversions in the introductory normalization argument."""
from sync_ledger import change
from sync_stage import *
W=Path('work/locale/ar')
def repair():
 result=[]
 key='sync/REPAIR_REFINE3'
 def add(i,h,x,y,b,a,why):
  f=tri[i]['file']
  t=passage(key,f) if key in Path(__file__).with_name('batches.txt').read_text().split() else readfile(W/f)
  assert t.count(b)==1,(i,t.count(b))
  line=t[:t.index(b)].count('\n')+1
  en='\n'.join(readfile(EN/f).splitlines()[x-1:y])
  result.append(change(f,line,en,b,a,why,'PROPAGATION '+str(i)+' / '+h))
 add(781,'483-38',40,45,r"""تحدد الاستراتيجية المستعملة في البرهان السابق ترتيبًا بعينه للتحويلات التي
تطبّق على~!!a{proof} لكي تنتج~!!{proof} سويًا: نعالج دائمًا مقطع قطع أقصى
علويًا في أقصى اليمين. والحجة السابقة تثبت انتهاء التطبيع لهذه الاستراتيجية
المختارة وحدها. أما القول إن تطبيق تحويلات التبديل والاختزال بترتيب اعتباطي
ينتهي دائمًا إلى برهان سوي، فهو نتيجة
أقوى هي التطبيع القوي، ويحتاج إلى مبرهنة مستقلة لا يثبتها هذا البرهان.""",r"""تقترح الاستراتيجية المستعملة في البرهان السابق (أن نعالج دائمًا قطعًا أقصى
علويًا في أقصى اليمين) ترتيبًا بعينه لتطبيق التحويلات على~!!a{proof}
لكي نحصل على~!!{proof} سوي. ومن المدهش أن الترتيب لا يهم في الواقع.
فتطبيق تحويلات التبديل والاختزال بأي ترتيب ينتهي في آخر الأمر إلى برهان سوي.""",'After giving the suggested order the source states that every order eventually works. It adds no caveat about what the previous argument establishes or a separate theorem of strong normalization.')
 add(788,'483-45',13,19,r"""نتيجةً إما لاستدلال
!!a{introduction} أو لـ~\FalseInt، ومقدمةً كبرى""",r"""نتيجةً لاستدلال
!!a{introduction} ومقدمةً كبرى""",'The initial definition gives an introduction followed by elimination. The additional falsity alternative was present before the November transition sentence.')
 add(790,'483-47',19,24,'عند تطبيق التحويل على قطع أقصى مختار علويًا وفي أقصى اليمين، يكون~!!{proof}','يكون~!!{proof}','The first comparison of rank and cut length is unqualified. The later discussion of the rightmost cut remains in the paragraph concerning duplicated cuts.')
 write(OUT/'REPAIR_REFINE3.tsv',result)
 print(len(result))
if __name__=='__main__':repair()
