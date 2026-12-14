# SPDX-License-Identifier: MIT
"""Parse both the serial changes and the endpoint diff with original hunk IDs."""
from pathlib import Path
from dataclasses import dataclass,field
import re,difflib,collections,sys
HISTORY=Path('inputs/english')
@dataclass
class Hunk:
 id:int
 commit:str
 f:str
 header:str
 before:int
 after:int
 lines:list=field(default_factory=list)
 @property
 def added(self): return [l[1:] for l in self.lines if l[0]=='+']
 @property
 def removed(self): return [l[1:] for l in self.lines if l[0]=='-']
 @property
 def post(self):return [l[1:] for l in self.lines if l[0]!='-']
 @property
 def changed(self):
  ix=self.after
  I=[]
  for l in self.lines:
   if l[0]!=' ':I.append(ix)
   if l[0]!='-':ix+=1
  return min(I),max(I)
 def key(self):return self.f,tuple(self.removed),tuple(self.added)
 def compact(self):
  a=' '.join(self.removed).split(); b=' '.join(self.added).split()
  return ' | '.join(' '.join(a[i:j])+' > '+' '.join(b[k:l]) for op,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if op!='equal') or '(space)'
def read(paths):
 result=[]
 for p in paths:
  h=None
  for row in p.read_text(encoding='utf-8').splitlines():
   if row.startswith('diff --git '):f=row.split(' b/',1)[1];h=None
   elif row.startswith('@@ '):
    tag,old,post,_=row.split(maxsplit=3)
    h=Hunk(len(result)+1,p.stem.split('_')[-1] if p.suffix=='.patch' else '2e19d095..a699128f',f,' '.join((tag,old,post,'@@')),int(old[1:].split(',')[0]),int(post[1:].split(',')[0]))
    result.append(h)
   elif result and h and row and row[0] in '+- ':h.lines.append(row)
 return result
commits=read(sorted((HISTORY/'commits').glob('*.patch')))
cumulative=read(HISTORY.glob('*.diff'))
if __name__=='__main__':
 s={h.key():h for h in commits}
 for h in commits:print(h.id,h.f.split('/')[-1][:-4],h.changed[0],h.compact()[:170])
 print('Unlinked',{h.id:(h.f,h.compact()[:50]) for h in cumulative if h.key() not in s})
 print('Repeated',[(k[0],n) for k,n in collections.Counter(h.key() for h in commits).items() if n>1])
