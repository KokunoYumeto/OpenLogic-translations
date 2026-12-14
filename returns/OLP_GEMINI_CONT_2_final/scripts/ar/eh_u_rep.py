# SPDX-License-Identifier: MIT
"""Remaining November variant corrections in Modern Standard Arabic. No changes to locale files."""
from eh_u import *
from sync_ledger import change
from sync_stage import passage
def collect(name):
 out=[]
 def before(i):
  f=tri[i]['file']
  return passage('sync/'+name,f) if 'sync/'+name in Path(__file__).with_name('batches.txt').read_text().split() else readfile(W/f)
 def amend(i,x,y,old,new,why):
  f=tri[i]['file'];t=before(i)
  assert t.count(old)==1,(i,old)
  out.append(change(f,1+t[:t.index(old)].count('\n'),get(i,EN,(x,y)),old,new,why,'PROPAGATION '+str(i)))
 def lines(i,x,y):return '\n'.join(before(i).splitlines()[x-1:y])
 def drop(i,x,y,tag,why):
  old,=[s for s in before(i).splitlines(True) if s.lstrip().startswith('%') and tag in s]
  amend(i,x,y,old,'',why)
 return out,amend,lines,drop
if __name__=='__main__':
 out,amend,lines,drop=collect('REPAIR_U')
 b=lines(80,117,122)
 a=b.replace(' على فرع مفتوح','').replace('مفتوح يحتوي','يحتوي').replace(' ولا ينطبق شرط عدم التكرار هذا\nإلا على الصيغ غير الذرية في الفروع المفتوحة.','')
 assert 'مفتوح' not in a
 amend(80,118,124,b,a,'The ordinary selection rule addresses each leaf node and every branch including the formula. Remove two open-branch restrictions and the extra limitation on nonrepetition.')
 amend(207,28,37,'لتكن $f$ أي دالة جزئية قابلة للحساب؛','لتكن $f$ أي دالة قابلة للحساب؛','The theorem says partial, but the opening line of its proof assumes any computable function. Preserve the difference between the two passages.')
 amend(307,28,33,'ولا يصح عكس ذلك عمومًا: قد\nتكون الـ!!{structure} غير قياسية مع أن الأعداد القياسية تستنفد مجالها،\nكما يبين تمرين القسم السابق.','ومن ثم لا بد أن تحتوي كل !!{structure} غير قياسية على عنصر غير قياسي واحد على الأقل.','The accepted text infers that any nonstandard structure must contain a nonstandard element. The November paragraph disputes precisely that inference and refers to another exercise.')
 drop(101,88,96,'0584-I1','The proof again cites defnomega. Remove the obsolete comment claiming the use of an explicit closure argument instead.')
 drop(382,162,169,'MVL-L0-I1','The R-Mingle language retains the symbol for falsity. The comment asserting its removal is obsolete.')
 drop(1110,95,110,'0340-I1','The coding discussion again describes any set $Y$ coding the power set without the additional uniqueness stipulation. Remove the superseded change note.')
 write(OUT/'REPAIR_U.tsv',out)
 print(len(out),'corrections')
