# SPDX-License-Identifier: MIT
"""Examine the 120 ambiguous, restored and upstream witnesses from the 30 November log in MSA.
The English anchors were first located during review of the same English changes for ps.
They are line pointers only. Every Arabic passage is read from the current edition.
"""
from sync_map import *
W=Path('work/locale/ar')
U=[i for i,t in tri.items() if t['triage'] in ('RESTORED','UNCLEAR') or (t['change_id'].startswith('U:') and t['triage']=='STILL_NEW')]
assert len(U)==120
windows={}
for r in read(OUT.parents[1]/'ps/sync/PROPAGATION.tsv'):
 i=int(r['row'])
 if i not in U:continue
 assert r['file']==tri[i]['file']
 windows[i]=tuple(map(int,r['english_lines'].split('-')))
def get(i,p,r):
 assert p in (W,AR,EN)
 t=readfile(p/tri[i]['file']).splitlines()
 a,b=(r,r) if isinstance(r,int) else r
 assert 1<=a<=b<=len(t),(i,p,a,b,len(t))
 return '\n'.join(t[a-1:b])
def show(i,e=None,m=None):
 f=tri[i]['file']
 x,y=e or windows[i]
 a,b=m or (max(1,en2ar(f,x,W)-1),min(len(readfile(W/f).splitlines()),en2ar(f,y,W)+1))
 print(i,Path(f).stem,tri[i]['triage'],'EN',x,y,'AR',a,b,rows[i-1]['evidence'][:120])
 for ww,r in ((EN,(x,y)),(W,(a,b))):
  text=get(i,ww,r)
  print(ww.name,' '.join(text.split())[:850])
if __name__=='__main__':
 for arg in sys.argv[1:]:
  i,*j=arg.split('-')
  for n in U:
   if int(i)<=n<=int((j or [i])[0]):show(n)
