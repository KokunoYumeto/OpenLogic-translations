# SPDX-License-Identifier: MIT
"""Supplementary audit of diagram interiors, callouts, tables and short paths.
Usage: python -B run/scripts/ac/figures.py TARGET [RAW_PDF OUT]
Looks at every dark vector path including thin, vertical and short segments.
A contour screen conservatively treats all curves as solid, ignoring dashes,
clipping and occlusion. Intentional joins in composite math symbols are counted.
"""
import sys,json,csv,math,hashlib,collections,unicodedata
from pathlib import Path
import numpy as np
from links_geometry import F,scene,touch,inside,inflate,dig,clear
from reader_common import paths,sha,R,save,dump,read,load
def edges(k):
 for seg in k['items']:
  kind,q,*tail=seg
  if kind in ('l','c'):yield tuple(map(tuple,seg[1:]))
  elif kind in ('re','qu'):
   for j,l in [(q.tl,q.tr),(q.tr,q.br),(q.br,q.bl),(q.bl,q.tl)]:yield (tuple(j),tuple(l))
  else:raise ValueError(seg)
def close(segments,g):
 # Exclude a segment only if all its control points lie beyond at least
 # one side, possibly after de Casteljau subdivision. Keep uncertain cases.
 stack=[(pts,0)for pts in segments]
 while stack:
  pts,depth=stack.pop()
  x,y=zip(*pts)
  b=min(x),min(y),max(x),max(y)
  if not touch(g,b):continue
  if depth>=18 or inside(g,b):return True
  levels=[pts]
  while len(levels[-1])>1:
   r=levels[-1]
   levels.append([((x0+x1)/2,(y0+y1)/2) for (x0,y0),(x1,y1) in zip(r,r[1:])])
  stack.append(([r[0] for r in levels],depth+1))
  stack.append(([r[-1]for r in reversed(levels)],depth+1))
 return False
def screen(doc):
 stats=collections.Counter();hh=hashlib.sha256();signs=collections.Counter()
 exceptions=[]
 for p in doc:
  pn=p.number+1;stats['pages']+=1
  drawn=p.get_drawings()
  if not drawn:continue
  stats['drawings']+=len(drawn)
  glyph=[q for q in scene(p).ink if q.kind=='glyph']
  if not glyph:continue
  xx,yy,zz,ww=np.array([q.box for q in glyph]).T
  for i,k in enumerate(drawn):
   if k['color'] and min(k['color'])>.95:continue
   if not k['color'] and k['fill'] and min(k['fill'])>.95:continue
   stats['screened']+=1
   m=(k['width']or 0)/2
   a,b,c,e=inflate(tuple(k['rect']),m)
   # Conservative control hull screen, including the path interior.
   locs=np.flatnonzero((zz>=a-.55)&(xx<=c+.55)&(ww>=b-.55)&(yy<=e+.55))
   stats['glyph_pairs']+=len(locs)
   segs=list(edges(k))
   for j in locs:
    q=glyph[j]
    if not close(segs,inflate(q.box,m+.55)):continue
    ar='ARABIC' in unicodedata.name(q.char or ' ','-') or 0x600<=ord(q.char or ' ')<0x700
    if not close(segs,inflate(q.box,m+.01)):
     kind='separate_arabic' if ar else 'separate_other'
    elif q.char=='√' and abs(e-b)<.5 and q.box[0]<a<q.box[2]+.1 and abs(b-q.box[1])<.5:
     kind='radical_join'
    elif q.char=='�' and (k['type']=='f' and len(segs)==4 and abs(e-b)<1.3 or k['type']=='s' and e-b<.5 and c-a>68):
     # TeX assembles these symbols from separate glyphs and rules.
     assert abs(q.box[0]-c)<1.4 or abs(q.box[2]-a)<1.4,(pn,i,q,a,b,c,e)
     kind='brace_or_large_radical_join'
    elif len(segs)==1 and len(segs[0])==2 and abs(segs[0][0][1]-segs[0][1][1])<.001 and k['lineCap']==(0,0,0) and clear(scene(p,[q.ordinal]).outlines.get(q.ordinal),(a+m,b,c-m,e)):
     kind='clear_butt_cap_or_contour'
    else:
     exceptions.append([pn,i,q.ordinal,ord(q.char or ' '),q.box,(a,b,c,e)])
     kind='inspect'
    signs[kind]+=1
    hh.update(f'{pn} {i} {q.ordinal} {kind} {q.box}\n'.encode())
 return dict(**stats,scope='Dark drawing edges versus painted glyph boxes. Curve subdivision to depth 18, near threshold 0.55 and contact threshold 0.01 PDF points inclusive of stroke radius. White paths excluded. Occlusion, clipping and dashing ignored. A short horizontal rule with flat ends is compared directly to outlines for ambiguous near contacts. The measurement excludes glyph versus glyph and path versus path contacts.',
  results=signs,exception_details=exceptions,screen_sha256=hh.hexdigest())
def audit(t,pdf=None,out=None):
 if pdf is None:
  p,b,d=paths(t)
  pdf=d/p.name
  out=R/'figures'/t
 out.mkdir(parents=True,exist_ok=True)
 with F.open(pdf) as doc:
  result=screen(doc)
  result.update(target=t,pdf_sha256=sha(pdf))
  rows=[]
  for ix,(pn,i,ordinal,code,box,rule)in enumerate(result['exception_details'],1):
   x0,y0,x1,y1=box
   clip=F.Rect(x0-40,y0-24,x1+40,y1+24)
   image=out/f'contact-{pn:04d}-{ix}.png'
   doc[pn-1].get_pixmap(dpi=432,clip=clip).save(image)
   rows.append([pn,i,ordinal,code,image.name,sha(image)])
 save(out/'EDGES.json',result)
 dump(out/'CONTACTS.tsv','page path glyph_index character_code image sha256',rows)
 print(t,result['results'],len(rows))
def review(t,folder=None):
 if folder is None:folder=R/'figures'/t
 g=load(folder/'EDGES.json')
 contacts=read(folder/'CONTACTS.tsv')
 notes=[line.split(' ',1) for line in sys.stdin.read().splitlines()if line.strip()]
 assert len(g['exception_details'])==len(contacts)==len(notes)
 details=[]
 for i,(row,(key,observation)) in enumerate(zip(contacts,notes,strict=True),1):
  assert str(i)==key and len(observation)>20 and '\t' not in observation
  assert row['sha256']==sha(folder/row['image'])
  details.append([i,*row.values(),g['pdf_sha256'],observation,'pass'])
 assert len(set(row[-2]for row in details))==len(details)
 dump(folder/'VISUAL.tsv','index page path glyph_index character_code image image_sha256 pdf_sha256 observation verdict',details)
def evidence(folder,g):
 contacts=read(folder/'CONTACTS.tsv')
 assert len(contacts)==len(g['exception_details'])==g['results'].get('inspect',0)
 if not contacts:return []
 notes=read(folder/'VISUAL.tsv')
 for i,(entry,n,record)in enumerate(zip(contacts,notes,g['exception_details'],strict=True),1):
  assert str(i)==n['index'] and entry['sha256']==n['image_sha256']==sha(folder/entry['image'])
  assert n['verdict']=='pass'and n['pdf_sha256']==g['pdf_sha256'] and n['image']==entry['image']
  for j,k in enumerate(('page','path','glyph_index','character_code')):
   assert n[k]==str(record[j])==entry[k]
 return [folder/'VISUAL.tsv']
if __name__=='__main__':
 if sys.argv[1]=='review':review(sys.argv[2])
 else:audit(sys.argv[1],*map(Path,sys.argv[2:]))
