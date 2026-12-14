# SPDX-License-Identifier: MIT
"""Audit ink next to horizontal table rules and above / below figure paths.
Usage: python -B run/scripts/ar/links_figures.py before|after TARGET [BUILDS [OUT]]
BUILDS contains TARGET/open-logic-...-ar.pdf. Before is the superseded PDF.
Measures are PDF points, not TeX points. Does not change a reader.
"""
import sys,csv,json,math,hashlib,collections
from pathlib import Path
from links_geometry import F,scene,touch,inside,inflate,dig
OUT=Path('run/records/ar/links/figures')
# Physical sheets, then the zero-based path index on the original print.
# A refreshed PDF must also match the width, nearest letter and profile.
MOD='normal-modal-logic/frame-definability/properties-accessibility.tex'
EPI='applied-modal-logic/epistemic-logic/properties-accessibility.tex'
PT='proof-theory/propositions-as-types/introduction.tex'
NEAR=[
 ('main operator','first-order-logic/syntax-and-semantics/main-operator.tex',78,(149,2),(138,2),'ع'),
 ('two nested domains','model-theory/lindstrom/ls-property.tex',82,(279,0),(266,0),'ي'),
 ('first frame heading',MOD,28,(472,5),(450,5),'ي'),
 ('second frame heading',MOD,138,(472,55),(451,5),'ي'),
 ('frame completeness','normal-modal-logic/completeness/frame-completeness.tex',27,(494,17),(474,5),'ي'),
 ('temporal heading','applied-modal-logic/temporal-logic/properties-accessibility.tex',27,(524,5),(501,5),'ي'),
 ('epistemic heading',EPI,25,(529,5),(506,5),'ي'),
 ('positive introspection',EPI,37,(529,21),(506,21),'ي'),
 ('negative introspection',EPI,42,(529,26),(506,26),'ي'),
 ('logic and program',PT,109,(680,6),(647,11),'ج'),
 ('empty type',PT,119,(680,7),(647,12),'ي')]
def cross(items,g):
 # The reported path bounds include control points. Bisect any curves until
 # their whole convex hulls miss the expanded glyph box. An ambiguous case
 # is kept as a candidate, never treated as a proof of separation.
 for k,*t in items:
  if k not in ('l','c'):return True
  stack=[(list(map(tuple,t)),0)]
  while stack:
   pts,depth=stack.pop()
   u=tuple(zip(*pts));box=(min(u[0]),min(u[1]),max(u[0]),max(u[1]))
   if not touch(g,box):continue
   if depth>=16 or inside(box,g):return True
   levels=[pts]
   while len(levels[-1])>1:
    r=levels[-1]; levels.append([((x0+x1)/2,(y0+y1)/2)for (x0,y0),(x1,y1) in zip(r,r[1:])])
   stack.append(([r[0]for r in levels],depth+1))
   stack.append(([r[-1] for r in reversed(levels)],depth+1))
 return False
def extremes(c):
 # Exact in the reported PDF coordinates up to floating point arithmetic.
 ys=[t[1]for t in c]
 yield ys[0];yield ys[-1]
 if len(ys)==2:return
 i,j,k,l=ys
 a,b,d=-i+3*j-3*k+l,2*(i-2*j+k),j-i
 disc=b*b-4*a*d
 if disc<0:return
 ts=() if a==b==0 else (-d/b,) if not a else ((-b+math.sqrt(disc))/(2*a),(-b-math.sqrt(disc))/(2*a))
 for t in ts:
  if 0<t<1:yield (1-t)**3*i+3*(1-t)**2*t*j+3*(1-t)*t**2*k+t**3*l
def fmt(n):return format(n,'.7f')
def run(phase,name,base=Path('run/releases/ar/builds'),archive=None):
 assert phase in ('before','after') and name in ('complete','complete_machrek','debug')
 src=base/name/('open-logic-'+name.replace('_','-')+'-ar.pdf')
 out=(archive or (OUT/phase))/name
 sha=dig(src.read_bytes())
 targets={r[0]:r for r in NEAR}
 here={r[4 if name=='debug' else 3]:r[0] for r in NEAR}
 previous={} if phase=='before' else {r['location']:r for r in csv.DictReader((OUT/'before'/name/'MEASURE.tsv').open(),delimiter='\t')}
 picks={};failed=[];stats=collections.Counter()
 proof=hashlib.sha256()
 with F.open(src) as d:
  pages=d.page_count
  for p in d:
   glyphs=None;pn=p.number+1
   for i,k in enumerate(p.get_drawings()):
    r=k['rect'];stats['paths']+=1
    # Exclude tiny fragments (such as the line within a fraction), but
    # include long thin rules as well as compact diagram shapes.
    if r.width<15 or r.height<3 and r.width<40:continue
    if k['color'] and min(k['color'])>.95:continue
    if glyphs is None:
     stats['pages_with_candidates']+=1
     glyphs=[q for q in scene(p).ink if q.kind=='glyph']
    margin=(k.get('width')or 0)/2
    a,b,c,e=inflate(tuple(r),margin)
    relevant=[q for q in glyphs if q.box[2]>a and q.box[0]<c]
    above=[q for q in relevant if q.box[1]<b-1 and q.basey<b]
    below=[q for q in relevant if q.box[3]>e+1 and q.basey>e+1]
    low=max((q.box[3] for q in above),default=0)
    high=min((q.box[1] for q in below),default=p.rect.height)
    closest=[q for q in above if q.box[3]>=low-.0001]
    top=b-low;bottom=high-e
    proof.update(f'{pn} {i} {a:.5f} {b:.5f} {c:.5f} {e:.5f} {top:.5f} {bottom:.5f}\n'.encode())
    stats['screened']+=1
    loc=here.get((pn,i))
    if loc:
     _,path,line,_,_,char=targets[loc]
     assert k['items'][0][0]=='l' and k['type']=='s'
     assert char in [q.char for q in closest],(pn,i,loc,closest)
     assert (r.height>100)==(line==82)
     assert any(seg[0]=='l' and abs(seg[1].y-r.y0)<.0002 and abs(seg[2].y-r.y0)<.0002 for seg in k['items'])
     if phase=='after':
      ref=previous[loc]
      # In this auto-width table, the final space before the strut is
      # now interior glue. This adds one Scheherazade space, split equally.
      space=2.689 if loc=='frame completeness' else 0
      assert abs(float(ref['rule_width'])+space-r.width)<.025,(loc,'width mismatch')
      if loc=='two nested domains':
       # CP09 retains the measured first frame and its reviewed second
       # raster hashes. Require both second-print sizes as well as all
       # dimensions on the current page to agree with those receipts.
       old=Path("cp/records/superseded/ar-tables")
       pg=list(csv.DictReader((old/'builds'/name/'PAGE_HEALTH.tsv').open(),delimiter='\t'))[pn-1]
       assert int(pg['page'])==pn and dig(p.get_pixmap(dpi=72).tobytes("png"))==pg['image_sha256']
       assert dig(p.get_pixmap(dpi=108).samples)==pg['plain_rgb108_sha256']
       records=list(csv.DictReader((old/'records/links/figures/after'/name/'MEASURE.tsv').open(),delimiter='\t'))
       saved,=[m for m in records if m['location']==loc]
       assert saved['status']=='pass' and int(saved['page'])==pn and int(saved['drawing'])==i
       assert max(abs(float(saved[key])-z) for key,z in [('rule_width',r.width),('rule_x',a),('rule_top',b),('rule_bottom',e)])<.001
       dx=a-float(ref['rule_x']);dy=b-float(ref['rule_top'])
       assert abs(dx+1.345)<.025 and abs(dy-2*72/72.27)<.025 and abs((a+c)/2-p.rect.width/2)<1,(dx,dy)
       assert len(p.get_drawings())>=8
      else:assert abs(float(ref['rule_x'])-space/2-a)<.025,(loc,'x mismatch')
     # A cached glyph box may differ by several thousandths of a point
     # from the painted contour. Recompute all close upper and lower
     # coordinates by finding the stationary points on each cubic.
     aa=[q for q in above if q.box[3]>=low-.25]
     bb=[q for q in below if q.box[1]<=high+.25]
     outlines=scene(p,[q.ordinal for q in aa+bb]).outlines
     low2=max(z for q in aa for arc in outlines[q.ordinal]for z in extremes(arc))
     high2=min(z for q in bb for arc in outlines[q.ordinal]for z in extremes(arc))
     assert abs(low-low2)<.05 and abs(high-high2)<.05
     low,high=low2,high2
     top,bottom=b-low,high-e
     closest=[q for q in aa if max(z for arc in outlines[q.ordinal]for z in extremes(arc))>=low-.0001]
     assert all(a<=q.box[0]<=q.box[2]<=c for q in closest)
     ok=top>=.5 and bottom>0
     picks[loc]=dict(location=loc,source='content/'+path,line=line,page=pn,drawing=i,rule_x=fmt(a),
      rule_width=fmt(r.width),rule_top=fmt(b),rule_bottom=fmt(e),upper_ink=fmt(low),lower_ink=fmt(high),
      upper_gap=fmt(top),lower_gap=fmt(bottom),nearest_letter=char,
      x_ranges=' '.join(fmt(q.box[0])+'..'+fmt(q.box[2])for q in closest),
      status='pass' if ok else 'finding')
    if top>.01 and bottom>.01:continue
    stats['near_bounds']+=1
    for edge,near in [('top',[q for q in above if b-q.box[3]<=.01]),('bottom',[q for q in below if q.box[1]-e<=.01])]:
     for q in near:
      if not cross(k['items'],inflate(q.box,margin+.01)):
       stats['separated_by_subdivision']+=1
       continue
      stats['close_glyphs']+=1
      if loc and edge=='top' and phase=='before':continue
      failed.append([pn,i,edge,q.char,list(q.box)])
 assert len(picks)==len(NEAR)
 out.mkdir(parents=True,exist_ok=True)
 with (out/'MEASURE.tsv').open('w')as f:
  wr=csv.DictWriter(f,fieldnames=next(iter(picks.values())),delimiter='\t',lineterminator='\n')
  wr.writeheader();wr.writerows(picks.values())
 summary=dict(phase=phase,target=name,pdf=src.name,sha256=sha,pages=pages,measures='PDF points from page top, positive gaps are clear',
  scope='Vertical gap from outside text to horizontal rules at least 40 points wide and diagram paths at least 15 points wide and 3 points tall, skipping white strokes. Closely bounding curves checked by subdivision. Internal symbols are reviewed visually.',
  **stats,all_measures_digest=proof.hexdigest(),identified=len(picks),
  minimum_rechecked_upper_gap=min(float(r['upper_gap']) for r in picks.values()),other_near=failed)
 (out/'SUMMARY.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps(summary,ensure_ascii=False),flush=True)
 assert not failed
 assert all(r['status']==('finding' if phase=='before' else 'pass')for r in picks.values())
if __name__=='__main__':
 if len(sys.argv) not in (3,4,5)or not __debug__:raise SystemExit(__doc__)
 run(*sys.argv[1:3],*map(Path,sys.argv[3:]))
