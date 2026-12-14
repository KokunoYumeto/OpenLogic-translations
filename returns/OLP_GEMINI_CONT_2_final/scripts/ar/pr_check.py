# SPDX-License-Identifier: MIT
"""Screen the MSA evidence windows for proposal-only readings. Always inspect ambiguous hits in both sources."""
from pr_tools import *
p.AR=Path('work/locale/ar')
def norm(s):return re.sub(r'[\s~]','',s).replace('{}','')
def window(k):
 f,a,b,i,j,m=location(k)
 if not i:return a,b,i,j,'',''
 e=p.read(p.EN,f);q=p.read(p.AR,f)
 a=max(1,a-2);b=min(len(e),b+2);i=max(1,i-4);j=min(len(q),j+4)
 if k=='481-52':i=min(32,i);j=min(len(q),max(36,j))
 if k=='482-57':j=min(len(q),max(108,j))
 if k=='482-58':i=min(130,i)
 if k=='471-05':j=min(len(q),j+16)
 return a,b,i,j,'\n'.join(e[a-1:b]),'\n'.join(q[i-1:j])
def parts(s,t):
 return [(x,n)for x,n in (collections.Counter(s)-collections.Counter(t)).items()]
def deltas(h,mode='spans'):
 def extract(t):
  if mode=='spans':return [a for a in re.findall(r'\$(?:\\.|[^$]){1,300}?\$|\\(?:label|ollabel|olref|RightLabel|LeftLabel|.*?Inf|AxiomC?)\S{2,}?\}(?:\}){0,3}',t) if not re.search('[a-z]{5} ',a)]
  return [s for s in p.focus(h['old'],h['new']) if s and ('\\' in s or '$' in s or '!' in s) and not re.search('[a-z]{3} ',s)]
 old=extract(h['old']);new=extract(h['new'])
 return parts(old,new),parts(new,old)
def examine(k):
 h=p.H[k];a,b,i,j,en,ar=window(k)
 if not ar:return 'none',[],[]
 bad=[];good=[]
 old,new=deltas(h)
 for expr,n in old+new:
  a1=norm(en).count(norm(expr));a2=norm(ar).count(norm(expr))
  if a1==a2:
   if a1 and (expr,n)in old:good.append(expr)
   continue
  if a1<a2 and (expr,n)in new or a1>a2 and (expr,n)in old:bad.append((expr,a1,a2))
 if bad:return 'inspect',good,bad
 return ('spans' if good else 'prose'),good,bad
if __name__=='__main__':
 cnt=collections.Counter()
 for k in p.H:
  if sys.argv[1:] and not k.startswith(tuple(sys.argv[1:])):continue
  label,good,bad=examine(k)
  cnt[label]+=1
  if bad:print(k,p.Path(p.H[k]['path']).stem,' '.join(str(n)+'-'+str(m)+':'+t[:50]for t,n,m in bad[:3]))
 print(cnt)
