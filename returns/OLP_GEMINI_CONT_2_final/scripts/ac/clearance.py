# SPDX-License-Identifier: MIT
"""Measure the white rim and clear interior of every Classical Arabic end mark at 1728 dpi."""
from reader_common import *
import numpy as np
def narrow(pg,box,folder,m,raw):
 # The 0.22 point automatic threshold is a trigger for exact outline checks.
 from links_geometry import scene,inflate,touch,clear
 from st_qed import boxes
 ix=int(m['marker'])-1
 exact=list(boxes(pg.get_drawings()))[ix]
 assert all(abs(x-y)<=.00051 for x,y in zip(exact,box))
 # Add one thousandth of a point beyond the full square to cover rounding.
 bound=inflate(tuple(exact),.001)
 close=[a for a in scene(pg).ink if touch(a.box,inflate(bound,.22))]
 sides=[a for a in close if a.kind=='stroke']
 letters=[a for a in close if a.kind=='glyph']
 assert len(sides)==4 and len(close)==len(letters)+4 and letters
 # All four strokes of the marker have flat ends and nominal width 0.398.
 frame=[]
 for path in pg.get_drawings():
  r=path['rect']
  if not touch(tuple(r),bound):continue
  assert path['type']=='s'and path['lineCap']==(0,0,0)and len(path['items'])==1 and path['items'][0][0]=='l'
  radius=path['width']/2
  assert min(r.width,r.height)<.0001
  dx,dy=(radius,0)if r.width<.0001 else(0,radius)
  edges=(r.x0-dx,r.y0-dy,r.x1+dx,r.y1+dy)
  assert edges[0]>=bound[0]and edges[1]>=bound[1]and edges[2]<=bound[2]and edges[3]<=bound[3]
  frame.append(edges)
 assert len(frame)==4
 for a in sides:
  u,v,w,z=a.box
  assert min(w-u,z-v)<.41 and max(w-u,z-v)<7.68
  assert all(lo-.21<=x<=hi+.21 for x,lo,hi in [(u,box.x0,box.x1),(w,box.x0,box.x1),(v,box.y0,box.y1),(z,box.y0,box.y1)])
 data=scene(pg,{g.ordinal for g in letters})
 # A full 0.07-point band must be clear under de Casteljau subdivision and
 # a winding-number test. The check uses the entire filled square as obstacle.
 for g in letters:assert clear(data.outlines[g.ordinal],inflate(bound,.070))
 image=folder/f"corner-{m['page']}-{m['marker']}.png"
 pg.get_pixmap(matrix=fitz.Matrix(65,65),clip=box+(-2,-5,5,1),alpha=False).save(image)
 return [m['page'],m['marker'],m['sha256'],round(raw,4),.070,' '.join(str(a.ordinal)for a in sides),' '.join(str(a.ordinal)for a in letters),' '.join('U+%04X'%ord(a.char)for a in letters),image.name,sha(image),'clear']
def measure(t,q=None,pdf=None):
 if q is None:
  q=R/'structure/qed'/t
  p,b,d=paths(t)
  pdf=d/p.name
 h=sha(pdf)
 info=load(q/'QED.json')
 assert h==info['pdf_sha256']
 marks=read(q/'QED.tsv')
 rows=[];details=[]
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
   if left and gap<=.22 and not inside:
    details.append(narrow(page,box,q,m,gap))
    gap=.070
   rows.append([m['page'],m['marker'],box.x0,round(gap,4),inside,left,'pass' if left and gap>0 and not inside else 'inspect'])
 assert len(rows)==info['located']
 tab=q/'CLEARANCE.tsv'
 dump(tab,'page marker xleft_pt outer_gap_capped_2.5pt inner_pixels in_first_fifth result',rows)
 bad=[x for x in rows if x[-1]!='pass']
 report=dict(pdf_sha256=h,measured=len(rows),resolution_dpi=72*z,table_sha256=sha(tab),minimum_rim_pt=min((z[3]for z in rows),default=None),inner_pixels=sum(z[4] for z in rows),outside_first_fifth=sum(not z[5]for z in rows),inspect=len(bad),method='Raster grayscale below 180. Exterior distance in the maximum norm capped at 2.5 PDF points, excluding a 0.075 point raster tolerance. Interior inset 0.75 PDF point. Require more than 0.22 point exterior spacing and a clear interior.')
 if details:
  tab=q/'NARROW.tsv'
  dump(tab,'page marker pdf_sha256 raster_pt verified_clear_band_pt marker_paths adjacent_indices adjacent_codes file image_sha256 verdict',details)
  report.update(narrow=len(details),narrow_sha256=sha(tab),method='Raster grayscale below 180 at 1728 dpi. Require a white interior, exterior distance above 0.22 point or an exact contour certificate. For each narrow alert save the raw raster measure and use the independently verified clear band in the clearance table. The band must extend at least 0.070 point beyond the full square enlarged by 0.001 point. All neighboring painted outlines must be excluded by Bezier subdivision and winding.')
 save(q/'CLEARANCE.json',report)
 print(t,len(rows),'marks checked, minimum capped outer gap',report['minimum_rim_pt'],'flags',bad[:25])
 assert not bad
if __name__=='__main__':
 for t in sys.argv[1:]:measure(t)
