# SPDX-License-Identifier: MIT
"""Extract the three typesetting repairs and the diagnostic margin witness from final linked pages."""
from reader_common import *
DEST=R/'toolchain/rims'
def locate(pdf,t):
 a=sha(pdf)
 with fitz.open(pdf)as doc:
  for title,x0,span in [('نوع',355,(110,166)),('البرنامج',270,(616,719))]:
   found=[]
   for p in doc.pages(*span):
    for x,y,u,v,w,*_ in p.get_text('words'):
     if w!=title or abs(x-x0)>10:continue
     for it in p.get_drawings():
      q=it['rect']
      if q.height<.1 and 100<q.width<225 and 0<q.y0-v<8 and q.x0<x<q.x1:
       found.append((p.number,fitz.Rect(q.x0-2,q.y0-19,q.x1+2,q.y0+10),round(q.y0-v,3)))
   (i,box,gap),=found
   yield t,a,i+1,('operator'if x0>300 else'program'),gap,doc[i].get_pixmap(matrix=fitz.Matrix(5,5),clip=box).tobytes('png')
  states=[]
  for p in doc.pages(264,333):
   heads=[c[2]for s in p.get_texttrace()if .39<s['color'][0]<.6 for c in s['chars']if c[0]==126480]
   if len(heads)==3:
    (x,y),(u,v),(l,h)=heads
    assert abs(x-u)<.1 and abs(l-x-14)<2 and 28<v-y<33 and 28<h-v<33
    states.append((p.number,fitz.Rect(x-35,y-31,x+68,h+14)))
  (i,box),=states
  yield t,a,i+1,'tape','',doc[i].get_pixmap(matrix=fitz.Matrix(5,5),clip=box).tobytes('png')
  if t=='debug':
   for subject,label,kind,span in [
    ('extensionality','fol:syn:ext:{cor:extensionality-sent}','prop.',(123,178)),
    ('step2','inc:req:min:{step2}','equation.',(320,375)),
    ('lob2','inc:inp:lob:{L-2}','equation.',(353,390))]:
    examples=[]
    for p in doc.pages(*span):
     labels=[fitz.Rect(s['bbox'])for s in p.get_texttrace()if s['font'].startswith('LMMono')and label==''.join(chr(c[0])for c in s['chars'])]
     if not labels:continue
     (box,)=labels
     links=[m for m in p.get_links() if m.get('nameddest','').startswith(kind) and m['from'].y0<=box.y1 and m['from'].y1>=box.y0]
     assert links
     examples.append((p.number,box,links))
    (i,box,links),=examples
    assert (0<box.x0<box.x1<72 or 540<box.x0<box.x1<612) and all(not box.intersects(m['from'])for m in links)
    yield t,a,i+1,subject,'',doc[i].get_pixmap(matrix=fitz.Matrix(2,2),clip=fitz.Rect(0,box.y0-40,612,box.y0+48)).tobytes('png')

if __name__=='__main__':
 rows=[]
 for t in BOOKS:
  p,b,d=paths(t)
  g=load(d/'GATES.json')
  assert g['pdf_sha256']==sha(d/p.name)
  for job,h,n,k,gap,png in locate(d/p.name,t):
   f=DEST/f'{t}-{k}.png'
   f.write_bytes(png)
   rows.append([job,h,n,k,gap,f.name,sha(f)])
 dump(DEST/'FINAL.tsv','target pdf_sha256 physical subject word_box_to_rule_center_bp crop crop_sha256',rows)
