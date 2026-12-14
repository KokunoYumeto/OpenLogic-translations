# SPDX-License-Identifier: MIT
"""Locator reader. Display explicitly selected proposal windows, avoiding full-file review."""
from ac_proposals_audit import *
def fragments(old,new):
 def words(s):return flat(s).split()
 a,b=words(old),words(new)
 diff=[]
 for op,l,k,r,j in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
  if op!='equal':diff.append((' '.join(a[l:k]),' '.join(b[r:j])))
 return diff
def summary(key,limit=120):
 x=H[key]if key in H else er[first(key)-1]
 if key in H:
  d=fragments(x['old'],x['new'])
  z=' | '.join(y+' → '+t for y,t in d)
 else:z=x['suggested_fix']
 if len(z)>limit:z=z[:limit-1]+'…'
 return z
def lines(p,f,x,bring=0):
 a,b=bound(x);d=doc(p,f)
 return ' '.join(str(i)+':'+d[i-1].strip() for i in range(max(1,a-bring),min(len(d),b+bring)+1))
def show(key,detail=False,step=0,snippet=220):
 assert key in H or re.fullmatch(r"E[0-9]+", key),key
 z=H[key]if key in H else er[first(key)-1]
 f=z['file'];en=z['en'];fa=z['ac']
 if detail:
  print(key,f,en,fa)
  if key in H:print('PROPOSED',flat(z['new']))
  else:print(z['source_ids'][:80],z['suggested_fix'])
  print(lines(E,f,en,step));print(undo(lines(P,f,fa,step)))
 else:
  x=z['affected']if key in H else en
  if key in H and not z['exact']:x=en
  y=mapped(f,x,0)
  t=undo(lines(P,f,y))
  if len(t)>snippet:t=t[:snippet]+'…'
  print(key,x,y,summary(key),';',t)
if __name__=='__main__':
 compact=False;step=0;limit=220
 for a in sys.argv[1:]:
  if a=='-c':compact=True;continue
  if a.startswith('-w'):step=int(a[2:]);continue
  if a.startswith('-l'):limit=int(a[2:]);continue
  keys=[]
  if ':'in a:
   prefix,lo,hi=a.split(':');keys=[prefix+('-'if prefix.isnumeric()else '')+str(i).zfill(2) for i in range(int(lo),int(hi)+1)]
  elif a.startswith('E!'):
   start,end=map(int,a[2:].split('-'));keys=['E'+str(i)for i in range(start,end+1)if not er[i-1]['in_open_pr'].startswith('yes')]
  else:keys=[a]
  for key in keys:show(key,not compact,step,limit)
