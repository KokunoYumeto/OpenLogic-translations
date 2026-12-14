# SPDX-License-Identifier: MIT
"""Measure the white rim and clear interior of every Persian end mark at 1728 dpi."""
from reader_common import *
import numpy as np
def measure(t):
 q=R/'structure/qed'/t
 p,b,d=paths(t)
 pdf=d/p.name
 h=sha(pdf)
 info=load(q/'QED.json')
 assert h==info['pdf_sha256']
 marks=read(q/'QED.tsv')
 rows=[]
 z=24
 with fitz.open(pdf)as doc:
  for m in marks:
   assert m['sha256']==h
   box=fitz.Rect(*(float(m[k+'_pt'])for k in ('x0','y0','x1','y1')))
   page=doc[int(m['page'])-1]
   pix=page.get_pixmap(matrix=fitz.Matrix(z,z),clip=box+(-2.5,-2.5,2.5,2.5),colorspace=fitz.csGRAY,alpha=False,annots=False)
   u=np.frombuffer(pix.samples,dtype=np.uint8).reshape(pix.height,pix.width)
   y,x=np.nonzero(u<180)
   y=(y+pix.y+.5)/z
   x=(x+pix.x+.5)/z
   dist=np.maximum.reduce([box.x0-x,x-box.x1,box.y0-y,y-box.y1])
   exterior=dist[dist>.075]
   gap=float(exterior.min() if exterior.size else 2.5)
   inside=int(sum(dist<-.75))
   left=box.x0 < page.rect.width*.2
   rows.append([m['page'],m['marker'],box.x0,round(gap,4),inside,left,'pass' if left and gap>.22 and not inside else 'inspect'])
 assert len(rows)==info['located']
 tab=q/'CLEARANCE.tsv'
 dump(tab,'page marker xleft_pt outer_gap_capped_2.5pt inner_pixels in_first_fifth result',rows)
 bad=[x for x in rows if x[-1]!='pass']
 report=dict(pdf_sha256=h,measured=len(rows),resolution_dpi=72*z,table_sha256=sha(tab),minimum_rim_pt=min((z[3]for z in rows),default=None),inner_pixels=sum(z[4] for z in rows),outside_first_fifth=sum(not z[5]for z in rows),inspect=len(bad),method='Raster grayscale below 180. Exterior distance in the maximum norm capped at 2.5 PDF points, excluding a 0.075 point raster tolerance. Interior inset 0.75 PDF point. Require more than 0.22 point exterior spacing and a clear interior.')
 save(q/'CLEARANCE.json',report)
 print(t,len(rows),'marks checked, minimum capped outer gap',report['minimum_rim_pt'],'flags',bad[:25])
 assert not bad
if __name__=='__main__':
 for t in sys.argv[1:]:measure(t)
