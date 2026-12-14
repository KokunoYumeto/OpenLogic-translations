# SPDX-License-Identifier: MIT
"""Pashto passages that still use wording from earlier proposed improvements."""
from pathlib import Path
import sys,json,csv,re,collections
import pr_map as P
root=Path('work/locale/ps')
pr={r['id']:r['reason'] for p in Path('run/records/proposals').glob('PR48[234].tsv') for r in csv.DictReader(p.open(),delimiter='\t')}
changes=collections.defaultdict(list)
def c(n,l,e,new='',why=None):
 k=n if isinstance(n,str) else '484-%02d'%n
 f=P.H[k]['path']; t=(root/f).read_text();u=(P.EN/f).read_text()
 a,b=(l,l) if type(l)==int else l
 m,j=(e,e) if type(e)==int else e
 x=t.splitlines(True)
 old=''.join(x[a-1:b]).removesuffix('\n')
 before=sum(map(len,x[:a-1]))
 if callable(new):new=new(old)
 if isinstance(new,tuple):
  assert old.count(new[0])==1,(k,old)
  new=old.replace(*new)
 if new=='':old+='\n'
 assert new!=old and old.strip()
 changes[f].append((before,a,'\n'.join(u.splitlines()[m-1:j]),old,new,why or pr[k],k))
def done(name):
 rows=[];out={}
 for f,li in changes.items():
  p=root/f;t=p.read_text();prev=len(t)
  for i,a,e,old,new,why,k in sorted(li,reverse=True):
   assert i+len(old)<=prev and t[i:i+len(old)]==old,(f,k,i)
   rows.append(['ps',f,a,*[json.dumps(s,ensure_ascii=False)for s in(e,old,new)],'divergent passage',why,k,i])
   t=t[:i]+new+t[i+len(old):];prev=i
  out[p]=t
 assert len(set(r[7] for r in rows))==len(rows)
 with (P.OUT/('REPAIR_'+name+'.tsv')).open('w')as fh:
  w=csv.writer(fh,delimiter='\t');w.writerow('edition file line english before after case reason hunk offset'.split());w.writerows(rows)
 if '--apply' in sys.argv:
  for p,t in out.items():p.write_bytes(t.replace('\n','\r\n' if b'\r\n' in p.read_bytes() else '\n').encode())
 print(name,len(rows),'restorations',len(out),'files')
if __name__=='__main__':
 c(1,14,(13,16),'هم صدق کوي۔')
 c(1,25,(21,25),r'  \olref[pbe]{thm:refl} کاروو۔ نور حالتونه د','The proof sends all remaining cases to the earlier lemma. No derivation inside a subterm is included here.')
 c(2,(16,17),(16,18),(' وي او انقباض د ترم په سر کښې\n    ',' '))
 c(2,23,(19,21),'','The parallel application argument ends at its reference to clause four. No extra induction for contractions below the root follows.')
 c(14,43,(44,45))
 c(15,54,(54,55))
 c(18,20,(20,21),('په بدنه کښې','په ټوله کښې'))
 c(26,95,(98,100))
 c(27,126,(129,130),('په درېيمه کرښه کښې مو د جوړې دپاره','له وروستۍ نه په دويمه کرښه کښې مو'))
 c(28,(61,62),(64,65),lambda s:s.split('د متغير هغه')[0]+r'''هغه متغيرونه چې د يوې $\lambd$ په ساحه
کښې وي، '''+"``تړلي''، او نور متغيرونه ``ازاد''")
 c(29,(29,30),(29,30),lambda s:s.replace('د بېټا راکمول وړ','رېډکس').replace(r'\red ',r'\redone '))
 c(32,(59,63),(55,59),r'''د $\fn{Fac'}\, f$ ارزښت هماغه~$f$ دے، په دې شرط چې $f$ فکتوريال وي۔
داسې تابع~$f$ چې $\fn{Fac}' \, f \equal[\beta] f$
خاصيت ولري، د $\fn{Fac}'$ \emph{ثابت ټکے} بلل کېږي۔
نو فکتوريال د $\fn{Fac}'$ ثابت ټکے دے۔''')
 c(33,94,89,('راکمېدونکے عبارت','رېډکس'))
 c(33,(103,108),(96,100),r'''پر خپل ځان تطبيقېږي۔ که~$g$ ورباندې يو ځل
نور هم تطبيق کړو، ګواکې څۀ نۀ زياتېږي؛ که~$g$ په
هغۀ~$g$ تطبيق شي چې پر~$Yg$ بې‌شمېره ځله تطبيق شوے وي،
بيا هم~$g$ پر~$Yg$ بې‌شمېره ځله تطبيق شوے وي۔''','The comparison applies the function to itself infinitely many times, then applies it once more. The editorial caution at the end is absent.')
 c(38,40,37,'  چې $Y$ پکې د ثابت ټکي هر يو ترکيب کوونکے دے۔')
 c(38,45,40,r'  رابولي۔ نو $(Y \, \fn{Search}) F','After the recursive call the argument passes directly to the least-number claim, without a separate statement about fixed parameters.')
 c(38,49,(42,44),'','The zero-test result leads immediately to the displayed computation, with no additional convention for the bound variable.')
 c(43,77,(77,79),('انعکاسيت، ',''))
 c(49,(16,18),(15,16),r'$\eta$-راکمول او $\eta$-پراختيا کاروو۔','The example introduces reduction and extension, without importing a side condition from the definition that follows.')
 c(50,(46,48),(42,44))
 c(55,(54,55),(51,53),r'''  دپاره چې تعويض ئې ټاکلے وي،
  $\Subst{\rep{M}}{\rep{R}}{y}$ تعريفېږي۔''')
 done('LAMBDA')
