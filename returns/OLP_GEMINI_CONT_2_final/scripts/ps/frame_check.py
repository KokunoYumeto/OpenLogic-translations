# SPDX-License-Identifier: MIT
"""Identify physical fragments of wide frames with no body text on this page."""
from st_binding import L, D as TOOL, dump, read, digest
D=TOOL.parent
import fitz,sys,json
def check(t):
 d=L/'builds'/t
 g=json.loads((d/'GATES.json').read_text())
 p=d/g['pdf']
 assert digest(p)==g['pdf_sha256']
 a=[]
 with fitz.open(p) as doc:
  for i,pg in enumerate(doc,1):
   lines=[o['rect'] for o in pg.get_drawings() if o['type']=='s' and o['rect'].width<.1]
   boxes=[r for r in lines if 71<r.x0<74 and any(537<q.x0<541 and abs(r.y0-q.y0)<.5 and abs(r.y1-q.y1)<.5 for q in lines)]
   if not boxes:continue
   words=pg.get_text('words')
   for r in boxes:
    n=sum(1 for x,y,xx,yy,*_ in words if r.y0<(y+yy)/2<r.y1 and 72<(x+xx)/2<539)
    a.append([i,round(r.y0,3),round(r.y1,3),n])
 dump(d/'WIDE_FRAMES.tsv','physical_page top bottom words',a)
 summary={'pdf_sha256':g['pdf_sha256'],'frames':len(a),'pages':g['pages'],'empty_segments':[x[0] for x in a if not x[-1]],'frame_details_sha256':digest(d/'WIDE_FRAMES.tsv')}
 (d/'FRAMES.json').write_text(json.dumps(summary,indent=2)+'\n')
 print(t,len(a),'full width frame segments', [r for r in a if not r[-1]])
if __name__=='__main__':
 for t in sys.argv[1:]:check(t)
