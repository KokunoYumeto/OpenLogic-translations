# SPDX-License-Identifier: MIT
"""Test actual slash registration in the previously sealed right-to-left prose editions."""
import fitz
from concurrent.futures import ProcessPoolExecutor
from checks import *
import glyph_index
out=d/'proof_trials/other-editions'
out.mkdir(exist_ok=True,parents=True)
def test(x):
 ed,t,f=x
 result=[]
 with fitz.open(f)as doc:
  for i,page in enumerate(doc,1):
   chars=[(chr(c[0]),c[2],c[3])for v in page.get_texttrace()for c in v['chars']]
   for k,(cc,(x,y),bb)in enumerate(chars):
    if cc!='\u0338':continue
    near=[(jj,z) for jj,z in enumerate(chars) if abs(z[1][1]-y)<.1 and abs(z[1][0]-x)<.5 and z[0]!='\u0338' and z[2][2]>x+1]
    right=next((z[0]for jj,z in near if jj==k+1),near[0][1][0]if near else '')
    result.append([ed,t,i,k,round(x,4),round(y,4),right,'paired' if right else 'review'])
    if t in ('sets','complete') and len(result)==1:
     page.get_pixmap(matrix=fitz.Matrix(5,5),clip=fitz.Rect(x-35,y-11,x+35,y+6)).save(out/(ed+'-'+t+'.png'))
 return result
if __name__=='__main__':
 jobs=[(e,f.parent.name,f)for e in ['ps','ar','fa'] for f in sorted((R/'releases'/e/'builds').glob('*/*.pdf'))]
 assert len(jobs)==13
 with ProcessPoolExecutor(3)as ex:groups=list(ex.map(test,jobs))
 write(out/'STROKES.tsv','edition target page token x y symbol status',[r for g in groups for r in g])
 for (ed,t,f),g in zip(jobs,groups):
  c=collections.Counter(r[6] for r in g)
  print(ed,t,len(g),c)
  if 'log' in sys.argv and 'c2-ar-classical-separate-'+ed+'-'+t not in old:
   assert '' not in c
   log('separate-'+ed+'-'+t,'combining relation position check',f.name,'records/ar-classical/proof_trials/other-editions/STROKES.tsv and PDF '+sha(f),f"The {ed} {t} file has {len(g)} combining negation strokes. "+('All start within 0.5 point horizontally and 0.1 point vertically of the corresponding symbol. The symbol counts are '+', '.join(f'{glyph_index.display(a)} {b}'for a,b in c.items())+'.'if g else 'There is no U+0338 glyph to offset.'),kind=auto)
 glyph_index.index('log' in sys.argv)
