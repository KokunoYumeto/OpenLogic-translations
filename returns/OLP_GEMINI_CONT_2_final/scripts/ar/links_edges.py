# SPDX-License-Identifier: MIT
"""Supplementary audit of diagram interiors, callouts, tables and short paths.
Usage: python -B run/scripts/ar/links_edges.py before|after TARGET [BUILDS [OUT]]
Looks at every dark vector path including thin, vertical and short segments.
A contour screen conservatively treats all curves as solid, ignoring dashes,
clipping and occlusion. Intentional joins in composite math symbols are counted.
"""
import sys,json,csv,math,hashlib,collections,unicodedata
from pathlib import Path
import numpy as np
from links_geometry import F,scene,touch,inside,inflate,dig,clear
from links_figures import NEAR,fmt
BASE=Path('run/releases/ar/builds')
BEFORE=Path('cp/records/superseded/ar-loop')
AFTER=Path('run/records/ar/links/edges')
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
def column(p,index,measure):
 # Find the unique right-hand equality and its bracket on the level of
 # the leftmost world. The loop is a single cubic attached to the low node.
 draw=p.get_drawings()
 k=draw[26];r1=draw[19]['rect'];r2=draw[20]['rect'];r4=draw[23]['rect']
 assert r1.x1<r4.x0 and r2.y1<r1.y0 and r1.y1<r4.y0 and abs(r2.x0-r4.x0)<.01
 label=[q for q in scene(p).ink if q.kind=='glyph' and r1.x1<q.box[0]<r4.x1 and r1.y0<q.box[1] and q.box[3]<r1.y1]
 assert ''.join(q.char for q in label)=='[w1]=[w3]',label
 end=label[-1];segs=list(edges(k))
 assert len(segs)==1 and len(segs[0])==4
 # Horizontal signed clearance of the closing bracket box against the
 # left edge of the loop stroke within the vertical band of that bracket.
 # Expand the band by the stroke radius, use rightward bisection.
 a,b,c,e=end.box;m=k['width']/2
 lo=r1.x1;hi=r4.x1
 def enters(x):
  return close(segs,(r1.x1,b-m,x+m,e+m))
 assert enters(hi) and not enters(lo)
 for _ in range(32):
  v=(hi+lo)/2
  if enters(v):hi=v
  else:lo=v
 measure('self-loop',p,26,'right',c,lo,r4.x0-r1.x1)
 x,y=(r1.x0+r1.x1)/2,(r1.y0+r1.y1)/2
 return (x-28,y-45,x+116,y+51)
def tree(p,index,measure):
 draw=p.get_drawings()
 assert all(k['type']=='fs' and len(k['items'])==4 for k in draw[:7])
 # Three gap tests, including the middle pair whose gap contracts as
 # the two sibling groups open. Anchors use painted node circles.
 ink=scene(p).ink
 for j,ix in enumerate([2,3,5]):
  nx=[3,5,6][j];a=draw[ix];b=draw[nx]
  low=a['rect'].y1+a['width']/2; high=b['rect'].y0-b['width']/2
  glyphs=[q for q in ink if q.kind=='glyph' and q.char=='q' and a['rect'].x0<q.box[0]<a['rect'].x1 and low<q.box[1]<high]
  assert len(glyphs)==1,glyphs
  measure(('first siblings','middle cousins','last siblings')[j],p,nx,'down',glyphs[0].box[3],high,high-low)
 return (draw[0]['rect'].x0-20,draw[2]['rect'].y0-10,draw[6]['rect'].x1+79,draw[6]['rect'].y1+28)
def screen(doc,name,phase,loop,treepage):
 stats=collections.Counter();hh=hashlib.sha256();signs=collections.Counter()
 initial={(r[4]if name=='debug'else r[3]) for r in NEAR}
 exceptions=[]
 seen=set()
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
    elif phase=='before' and (pn,i)in initial and ar:
     kind='initial_rule_or_frame'
     seen.add((pn,i))
    elif phase=='before' and pn==loop and i==26 and q.char in (']','3'):
     kind='initial_loop'
    elif phase=='before' and name=='complete_machrek' and pn==treepage and i in (3,6) and q.char in ('¬','q'):
     kind='initial_tree'
    elif q.char=='√' and abs(e-b)<.5 and q.box[0]<a<q.box[2]+.1 and abs(b-q.box[1])<.5:
     kind='radical_join'
    elif q.char=='�' and (k['type']=='f' and len(segs)==4 and abs(e-b)<1.3 or k['type']=='s' and e-b<.5 and c-a>68):
     # TeX assembles these symbols from separate glyphs and rules.
     assert abs(q.box[0]-c)<1.4 or abs(q.box[2]-a)<1.4,(pn,i,q,a,b,c,e)
     kind='brace_or_large_radical_join'
    elif len(segs)==1 and len(segs[0])==2 and abs(segs[0][0][1]-segs[0][1][1])<.001 and k['lineCap']==(0,0,0) and clear(scene(p,[q.ordinal]).outlines[q.ordinal],(a+m,b,c-m,e)):
     kind='clear_butt_cap_or_contour'
    else:
     exceptions.append([pn,i,q.ordinal,ord(q.char or ' '),q.box,(a,b,c,e)])
     kind='inspect'
    signs[kind]+=1
    hh.update(f'{pn} {i} {q.ordinal} {kind} {q.box}\n'.encode())
 return dict(**stats,scope='Dark drawing edges versus painted glyph boxes. Curve subdivision to depth 18, near threshold 0.55 and contact threshold 0.01 PDF points inclusive of stroke radius. White paths excluded. Occlusion, clipping and dashing ignored. A short horizontal rule with flat ends is compared directly to outlines for ambiguous near contacts. The measurement excludes glyph versus glyph and path versus path contacts.',
  results=signs,exception_details=exceptions,screen_sha256=hh.hexdigest(),initial_rule_or_frame_locations=len(seen))
def run(phase,name,base=BASE,root=None):
 assert phase in ('before','after') and name in ('complete','complete_machrek','debug')
 src=base/name/('open-logic-'+name.replace('_','-')+'-ar.pdf')
 out=(root or (BEFORE if phase=='before' else AFTER))/name
 out.mkdir(exist_ok=True,parents=True)
 pdfsha=dig(src.read_bytes())
 loop,treepage=(483,480)if name=='debug' else (503,504)
 rows=[]
 def measure(location,p,drawing,direction,end,start,spacing):
  rows.append(dict(location=location,page=p.number+1,drawing=drawing,axis=direction,label_end=fmt(end),edge_start=fmt(start),
   signed_gap=fmt(start-end),node_edge_spacing=fmt(spacing),status='clear'if start-end>.01 else 'overlap'))
 with F.open(src)as d:
  for fn,pn,index in [(column,loop,26),(tree,treepage,3)]:
   p=d[pn-1];clip=fn(p,index,measure)
   if phase=='before':clip=(207,254,347,350) if fn==column else (165,62,450,280)
   p.get_pixmap(matrix=F.Matrix(*(2*[5 if fn==column else 3])),clip=F.Rect(clip)).save(out/(fn.__name__+'.png'))
  with (out/'MEASURE.tsv').open('w')as f:
   wr=csv.DictWriter(f,fieldnames=rows[0].keys(),delimiter='\t',lineterminator='\n');wr.writeheader();wr.writerows(rows)
  print(rows,flush=True)
  report=screen(d,name,phase,loop,treepage)
  report.update(phase=phase,target=name,pdf=src.name,sha256=pdfsha,units='PDF points increasing right and down. Horizontal gap uses the closing bracket band expanded by the loop stroke radius. Vertical gaps use the bottom of the Latin letter and the upper tangent of the circle including stroke. Negative values indicate overlapping projections.',
   source_column='content/normal-modal-logic/filtrations/euclidean-filtrations.tex lines 62, 67, 72, 74',source_tree='content/normal-modal-logic/filtrations/examples-of-filtrations.tex lines 181–196')
  (out/'EDGES.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
  print(json.dumps(report,ensure_ascii=False),flush=True)
  assert not report['exception_details']
  if phase=='before':
   assert report['initial_rule_or_frame_locations']==11
   assert [r['status']=='overlap' for r in rows]==[name!='debug',name=='complete_machrek',False,name=='complete_machrek']
  else:
   assert all(float(r['signed_gap'])>.5 for r in rows)
   old=list(csv.DictReader((BEFORE/name/'MEASURE.tsv').open(),delimiter='\t'))
   for now,prior,offset in zip(rows,old,[10*72/72.27]+([8.504,-8.504,8.504] if name=='complete_machrek' else [0]*3)):
    assert now['location']==prior['location'] and abs(float(now['node_edge_spacing'])-float(prior['node_edge_spacing'])-offset)<.025
if __name__=='__main__':
 if not __debug__ or len(sys.argv) not in (3,4,5):raise SystemExit(__doc__)
 run(*sys.argv[1:3],*map(Path,sys.argv[3:]))
