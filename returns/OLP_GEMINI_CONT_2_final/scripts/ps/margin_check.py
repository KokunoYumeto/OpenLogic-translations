# SPDX-License-Identifier: MIT
"""Count tiny Cursor label spans and bind each shipped note to the TeX position read back from its final auxiliary."""
from st_binding import dump,digest
from pathlib import Path
import fitz,sys,collections,json,re
def placements(aux):
 raw=aux.read_text()
 pattern=r'\\OLPMarginMetricVTwo\{(\d+)\}\{(\d+)\}\{(\d+)\}\{([LR])\}\{(-?\d+)\}'
 met={int(k):(int(h),int(d),s,int(o)) for k,h,d,s,o in re.findall(pattern,raw)}
 points=re.findall(r'\\zref@newlabel\{olpmargin-(\d+)\}\{\\posx\{(-?\d+)\}\\posy\{(-?\d+)\}\\abspage\{(\d+)\}\}',raw)
 assert len(points)==raw.count('zref@newlabel{olpmargin-')
 bypage=collections.defaultdict(list)
 for k,x,y,page in points:
  unit=72/72.27/65536
  h,d,s,offset=met[int(k)]
  bypage[int(page)].append((int(k),int(x)*unit,(int(y)+h)*unit,(h+d)*unit))
 return bypage,sorted(met.keys()-set(int(k)for k,*_ in points))
def margins(pdf,out,diagnostic=True,aux=None):
 rows=[];bad=[];counts=collections.Counter();notes=[]
 pos,unused=placements(aux) if aux else ({},[])
 if aux and diagnostic:assert pos
 with fitz.open(pdf) as doc:
  for i,p in enumerate(doc,1):
   spans=[s for b in p.get_text('dict',flags=0)['blocks'] for line in b.get('lines',[]) for s in line['spans'] if s['text'].strip()]
   side=[s for s in spans if s['font'].startswith('TeXGyreCursor') and 5.0<s['size']<6.5]
   rects=[fitz.Rect(s['bbox']) for s in side]
   intersect=[];outbounds=[];inbody=[];matches=collections.Counter();missing=[]
   for j,r in enumerate(rects):
    if not p.rect.contains(r):outbounds.append(j)
    if r[2]>72 and r[0]<540:inbody.append(j)
    for k,v in enumerate(rects[:j]):
     area=r&v
     if area.width>1.5 and area.height>1:intersect.append((k,j))
   for k,x,up,h in pos.get(i,[]):
    y=p.rect.height-up
    hit=[j for j,r in enumerate(rects) if x-1.0<(r.x0+r.x1)/2<x+49 and y<(r.y0+r.y1)/2<y+h]
    if not hit:missing.append(k)
    matches.update(hit)
    notes.append([i,k,round(x,3),round(y,3),round(h,3),len(hit)])
   mismatch=[j for j in range(len(rects)) if matches[j]!=1] if aux else []
   if any((intersect,outbounds,inbody,missing,mismatch)): bad.append((i,len(intersect),len(outbounds),len(inbody),missing[:3],mismatch[:3]))
   left=sum(r[0]<69 for r in rects);right=sum(r[2]>541 for r in rects)
   rows.append([i,left,right,len(intersect),len(outbounds),len(inbody),len(pos.get(i,[])),len(missing),len(mismatch)])
   counts.update({'spans':len(rects),'left':left,'right':right,'pages_with_labels':int(bool(rects))})
 assert len(notes)==sum(map(len,pos.values()))
 dump(out/'MARGINS.tsv','page left_spans right_spans overlaps outside_sheet inside_body placements missing_boxes ambiguous_or_unbound_spans',rows)
 dump(out/'MARGIN_BOXES.tsv','page id x y height spans',notes)
 summary=dict(sha256=digest(pdf),pages=len(rows),**counts,flags=len(bad),placements=len(notes),metrics_without_shipout_position=unused,aux_sha256=digest(aux) if aux else None,boxes_sha256=digest(out/'MARGIN_BOXES.tsv'),margins_sha256=digest(out/'MARGINS.tsv'))
 (out/'MARGINS.json').write_text(json.dumps(summary,indent=2)+'\n')
 print({k:v for k,v in summary.items()if not isinstance(v,list) and not isinstance(v,str)},bad[:12])
 assert not bad and (not diagnostic or counts['spans']>0)
if __name__=='__main__':
 from pages import pdfpaths
 for target in sys.argv[1:] or ['debug']:
  p,base,d=pdfpaths(target)
  assert digest(p)==digest(d/p.name)==json.loads((d/'GATES.json').read_text())['pdf_sha256']
  margins(d/p.name,d,target!="complete",p.with_suffix('.aux'))
