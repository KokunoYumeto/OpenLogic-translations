# SPDX-License-Identifier: MIT
"""Audit TeX open-box markers in the actual reader. Vector location plus raster clearance.
Run with reader target names. Use --trial PDF only for an isolated scratch measurement.
"""
from pathlib import Path
import argparse,os,collections,csv,fitz,hashlib,json,re,sys
import numpy as np
def boxes(ds):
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
 if (loc/'QED.json').exists() and not loc.is_relative_to('ar_temp'):
  if json.loads((loc/'QED.json').read_text())['pdf_sha256']!=h:
   raise ValueError('Move prior review evidence to a superseded directory first')
 
 c=collections.Counter()
 broad=collections.Counter()
 unmatched=[]
 with fitz.open(path) as doc,(loc/'QED.tsv').open('w') as fh:
  w=csv.writer(fh,delimiter='\t',lineterminator='\n')
  w.writerow('pdf sha256 page marker x0_pt y0_pt x1_pt y1_pt fraction_from_left outer_ink inner_ink decision'.split())
  for n,page in enumerate(doc,1):
   drawings=page.get_drawings()
   squarelist=list(boxes(drawings))
   for left,top in horizontal_pairs(drawings):
    broad['left' if left<=350 else 'right']+=1
    if not any(abs(left-m.x0)<1 and abs(top-m.y0)<1 for m in squarelist):
     unmatched.append([n,round(left,3),round(top,3)])
   for k,box in enumerate(squarelist,1):
    rim,inside=ink(page,box)
    u=box.x0/page.rect.width
    state='inspect-side' if u>=.43 else 'inspect-ink' if rim or inside else 'left-clear'
    c[state]+=1
    w.writerow([path.name,h,n,k,*[round(x,3) for x in box],round(u,4),rim,inside,state])
  summary=dict(pdf=path.name,pdf_sha256=h,pages=len(doc),located=sum(c.values()),decision_counts=dict(c),test='Four aligned rules forming an open box. Inspect any square reaching 43 percent of paper width from the left, with ink more than 0.75 pt inside, or with ink in the surrounding two-point strip beyond quarter-point tolerance. Grayscale below 180 at 432 dpi counts as ink.')
 summary.update(horizontal_pair_screen=dict(broad),other_pairs=len(unmatched))
 with (loc/'OTHER_PAIRS.tsv').open('w') as fh:
  w=csv.writer(fh,delimiter='\t',lineterminator='\n')
  w.writerow(['page','x0_pt','y0_pt'])
  w.writerows(unmatched)
 print(summary)
 (loc/'QED.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')

def horizontal_pairs(ds):
 # Reproduce the wider horizontal-pair screen from the supplied build_ar.py.
 hs=[g['rect']for g in ds if 5<=g['rect'].width<=8.5 and g['rect'].height<=1]
 seen=set()
 for a in hs:
  for b in hs:
   if abs(a.x0-b.x0)<.8 and abs(a.width-b.width)<.8 and 5.5<=b.y0-a.y0<=8.5:
    key=round(a.x0),round(a.y0)
    if key in seen:continue
    seen.add(key)
    yield a.x0,a.y0

def paths(t,trial=False):
 if trial:
  p=Path(t)
  return p,p,Path('ar_temp/qed')/p.stem
 if t not in ('complete','complete_machrek','debug'):raise ValueError(t)
 p=Path(os.getenv('BUILD_ROOT','arproofs' if Path('cp/records/superseded/ar-tables/MOVED.tsv').exists() else 'arfinal'))/t/'locale/ar'/('open-logic-'+t.replace('_','-')+'-ar.pdf')
 d=Path('run/releases/ar/builds')/t
 pdf=d/p.name
 gate=d/'GATES.json'
 if gate.exists():assert digest(pdf)==json.loads(gate.read_text())['pdf_sha256']
 return p,pdf,Path('run/records/ar/structure/qed')/t

def arguments(mode=False):
 p=argparse.ArgumentParser()
 if mode:p.add_argument('mode',choices=('magnify','record'))
 p.add_argument('targets',nargs='*',type=str)
 p.add_argument('--trial',type=Path)
 opt=p.parse_args()
 if bool(opt.trial)==bool(opt.targets):p.error('Name staged targets or --trial PDF')
 for t in ([opt.trial] if opt.trial else opt.targets):yield (*paths(t,bool(opt.trial)),opt.mode if mode else '')

if __name__=='__main__':
 for _,pdf,d,_ in arguments():check(pdf,d)
