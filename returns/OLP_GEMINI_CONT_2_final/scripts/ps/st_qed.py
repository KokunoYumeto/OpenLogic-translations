# SPDX-License-Identifier: MIT
"""Audit TeX open-box markers in the actual reader. Vector location plus raster clearance.
Run with reader target names. Use --trial PDF only for an isolated scratch measurement.
"""
from pathlib import Path
import argparse,collections,csv,fitz,hashlib,json,re,sys
import numpy as np
def boxes(page):
 ds=page.get_drawings()
 v=[]
 for i,d in enumerate(ds):
  r=d['rect']
  if r.width<.02 and 4.0<r.height<11 and d['width'] and .35<d['width']<.46:v.append(i)
 hits=set()
 for a in v:
  if a in hits:continue
  l=ds[a]['rect']
  for b in v:
   r=ds[b]['rect']
   if not (.85*l.height<r.x0-l.x0<1.05*l.height and abs(l.y0-r.y0)<.05 and abs(l.y1-r.y1)<.05):continue
   hx=[(j,d['rect'])for j,d in enumerate(ds) if d['rect'].height<.02 and abs(d['rect'].x0-l.x0-.2)<.05 and abs(d['rect'].x1-r.x0+.2)<.05]
   if not all(any(abs(h.y0-y)<.05 for j,h in hx)for y in [l.y0+.2,l.y1-.2]):continue
   hits.update((a,b))
   yield fitz.Rect(l.x0-.2,l.y0,r.x0+.2,l.y1)
   break
def ink(page,rect,z=6):
 clip=rect+(-2,-2,2,2)
 pix=page.get_pixmap(matrix=fitz.Matrix(z,z),clip=clip,colorspace=fitz.csGRAY,alpha=False,annots=False)
 a=np.frombuffer(pix.samples,dtype=np.uint8).reshape(pix.height,pix.width)
 yy,xx=np.nonzero(a<180)
 x=(xx+pix.x+.5)/z;y=(yy+pix.y+.5)/z
 # Ink >0.25 pt outside or >0.75 pt inside the square never belongs to the four rules.
 depth=np.minimum.reduce([x-rect.x0,rect.x1-x,y-rect.y0,rect.y1-y])
 return np.sum(depth<-.25).item(),np.sum(depth>.75).item()
def digest(p):
 h=hashlib.sha256()
 with open(p,'rb') as fh:
  while chunk:=fh.read(1048576):h.update(chunk)
 return h.hexdigest()
def check(path,loc):
 loc.mkdir(exist_ok=True,parents=True)
 h=digest(path)
 c=collections.Counter()
 with fitz.open(path) as doc,(loc/'QED.tsv').open('w') as fh:
  w=csv.writer(fh,delimiter='\t',lineterminator='\n')
  w.writerow('pdf sha256 page marker x0_pt y0_pt x1_pt y1_pt fraction_from_left outer_ink inner_ink decision'.split())
  for n,page in enumerate(doc,1):
   for k,box in enumerate(boxes(page),1):
    rim,inside=ink(page,box)
    u=box.x0/page.rect.width
    state='inspect-side' if u>=.43 else 'inspect-ink' if rim or inside else 'left-clear'
    c[state]+=1
    w.writerow([path.name,h,n,k,*[round(x,3) for x in box],round(u,4),rim,inside,state])
  summary=dict(pdf=path.name,pdf_sha256=h,pages=len(doc),located=sum(c.values()),decision_counts=dict(c),test='Four aligned rules forming an open box. Inspect any square reaching 43 percent of paper width from the left, with ink more than 0.75 pt inside, or with ink in the surrounding two-point strip beyond quarter-point tolerance. Grayscale below 180 at 432 dpi counts as ink.')
 print(summary)
 (loc/'QED.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('targets',nargs='*');p.add_argument('--trial',type=Path)
 opt=p.parse_args()
 if opt.trial:check(opt.trial,Path('st_work_ps/qed'))
 if opt.targets:
  from pages import pdfpaths
  for t in opt.targets:
   a,b,d=pdfpaths(t)
   check(d/a.name,Path('run/records/ps/structure/qed')/t)
