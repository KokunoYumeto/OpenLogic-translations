# SPDX-License-Identifier: MIT
"""Audit the remaining Arabic source and translation comments and the six carried issues."""
from sync_map import *
from sync_stage import passage
from sync_ledger import change,quote
W=Path('work/locale/ar')
O=OUT.parent/'prose'
key='prose/REPAIR_NOTES'
def before(f):
 return passage(key,f) if key in Path(__file__).with_name('batches.txt').read_text().split() else readfile(W/f)
def nums():
 out={}
 for p in sorted((W/'content').rglob('*.tex')):
  f=str(p.relative_to(W))
  for j,s in enumerate(before(f).splitlines(),1):
   if re.search(r'تصحيح|تصويب|REVIEW-|تدارك|ملاحظة المترجم|استكمال برهان مصدر|قرار مصطلحي',s):
    out[len(out)+1]=(f,j,s)
 return out
def span(t,x,y):
 assert x>0 and x<=y<=len(t.splitlines()),(x,y,len(t.splitlines()))
 return '\n'.join(t.splitlines()[x-1:y])
def show(f,e,m,lim=650):
 et=readfile(EN/f);at=before(f)
 if not e:e=[max(ar2en(f,m[0],W)-1,1),min(len(et.splitlines()),ar2en(f,m[1],W)+1)]
 if not m:m=[max(en2ar(f,e[0],W)-1,1),min(len(at.splitlines()),en2ar(f,e[1],W)+1)]
 print(Path(f).stem, *e, *m)
 for t,r in [(et,e),(at,m)]:print(' '.join(span(t,*r).split())[:lim])
def view(i,x=6,y=1,e=None,m=None,lim=650):
 f,j,s=nodes[i]
 print(i,j,s);show(f,e,m or (max(1,j-x),min(len(before(f).splitlines()),j+y)),lim)
def olderr():
 for r,x in zip(carried,[(124,131),(559,565),(119,125),(132,138),(121,131),(86,94)],strict=True):yield r['erratum'],r['english_file'],x
nodes=nums()
if __name__=='__main__':
 if len(sys.argv)==1:
  for i,(f,j,s) in nodes.items():print(i,Path(f).stem,j,s[:44])
 for arg in sys.argv[1:]:
  if arg=='err':
   for k,f,e in olderr():print(k);show(f,e,None,1000)
  else:
   a,b=(arg.split('-')+[arg])[:2]
   for i in range(int(a),int(b)+1):view(i)
