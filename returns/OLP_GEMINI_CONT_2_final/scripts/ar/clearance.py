# SPDX-License-Identifier: MIT
import fitz,numpy as np,csv,sys
from pathlib import Path
def clearance(t):
 stage=Path('ar_temp/diagnostics/pass2')/t
 rows=list(csv.DictReader((stage/'QED.tsv').open(),delimiter='\t'))
 src=Path('ar_temp/pass2')/t/rows[0]['pdf']
 d={}
 z=24 # 1728 dpi
 with fitz.open(src) as doc:
  for m in rows:
   if m['decision']=='left-clear':continue
   box=fitz.Rect(*(float(m[k+'_pt'])for k in ('x0','y0','x1','y1')))
   pix=doc[int(m['page'])-1].get_pixmap(matrix=fitz.Matrix(z,z),clip=box+(-2.5,-2.5,2.5,2.5),colorspace=fitz.csGRAY,alpha=False,annots=False)
   u=np.frombuffer(pix.samples,dtype=np.uint8).reshape(pix.height,pix.width)
   y,x=np.nonzero(u<180)
   y=(y+pix.y+.5)/z
   x=(x+pix.x+.5)/z
   dist=np.maximum.reduce([box.x0-x,x-box.x1,box.y0-y,y-box.y1])
   exterior=dist[dist>.075]
   d[(m['page'],m['marker'])]=(float(exterior.min() if exterior.size else 2.5),int(sum(dist<-.75)))
 with (stage/'CLEARANCE.tsv').open('w')as fh:
  w=csv.writer(fh,delimiter='\t',lineterminator='\n')
  w.writerow('page marker outer_gap_pt inner_pixels'.split())
  for (n,k),(gap,ink) in d.items():w.writerow([n,k,round(gap,3),ink])
 print(t,'checked',len(d),'minimum gap',min(d.values()),'flags',[(a,b)for a,b in d.items()if b[0]<.22 or b[1]])
for t in sys.argv[1:]:clearance(t)
