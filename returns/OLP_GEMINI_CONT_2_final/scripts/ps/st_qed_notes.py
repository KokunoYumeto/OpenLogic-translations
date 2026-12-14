# SPDX-License-Identifier: MIT
"""Magnify flagged Pashto proof endings and verify individually supplied observations."""
import csv,fitz,json,sys
from pathlib import Path as P
from pages import pdfpaths
from st_binding import read,dump
from st_qed import digest
def inspect(t,mode):
 root=P('run/records/ps/structure/qed')/t
 p,b,d=pdfpaths(t)
 pdf=d/p.name
 info=json.loads((root/'QED.json').read_text())
 assert info['pdf_sha256']==digest(pdf)
 rows=[q for q in read(root/'QED.tsv') if q['decision']!='left-clear']
 assert all(q['sha256']==info['pdf_sha256'] for q in rows)
 print(t,len(rows),'flagged squares')
 if mode=='record':
  notes=[line.strip().split(maxsplit=3) for line in sys.stdin if line.strip()]
  assert len(set(z[-1] for z in notes))==len(notes)==len(rows)
  out=[]
  for q,(n,k,status,note) in zip(rows,notes,strict=True):
   assert (n,k)==(q['page'],q['marker']) and status in ('pass','fail','finding')
   out.append([n,k,note,status])
  dump(root/'QED_REVIEW.tsv','page marker observations verdict',out)
  return
 assert mode=='magnify'
 clips=root/'closeups'
 if rows:clips.mkdir(exist_ok=True)
 with fitz.open(pdf) as doc,fitz.open() as show:
  for k in range(0,len(rows),12):
   sheet=show.new_page(width=272,height=6*42)
   for j,q in enumerate(rows[k:k+12]):
    n=int(q['page']);m=int(q['marker'])
    x=136*(j%2);y=42*(j//2)
    box=fitz.Rect(*map(float,[q[i+'_pt'] for i in ('x0','y0','x1','y1')]))
    dst=fitz.Rect(x+1,y+9,x+135,y+41)
    src=fitz.Rect(box.x0-10,box.y0-12,box.x0+124,box.y0+20)
    doc[n-1].get_pixmap(dpi=540,clip=src).save(clips/(f'page-{n:04d}-mark-{m:02d}.png'))
    sheet.insert_text((x+2,y+7),f'page {n}, mark {m}',fontsize=7)
    sheet.show_pdf_page(dst,doc,n-1,clip=src)
   sheet.get_pixmap(matrix=fitz.Matrix(5,5)).save(clips/(f'sheet-{k//12+1:02d}.png'))
if __name__=='__main__':
 inspect(*sys.argv[1:3])
