# SPDX-License-Identifier: MIT
"""Bind the excluded-middle layout split to its two physical occurrences per reader."""
from reader_common import *
from build_check import WORK
DEST=R/'structure/justifications/joint'
REL='content/first-order-logic/natural-deduction/proving-things.tex'
def locate(pdf):
 found=[]
 with fitz.open(pdf)as doc:
  for page in doc.pages(68,211):
   if page.get_text().count('⊥')<4:continue
   traces=[(x,y,chr(c))for s in page.get_texttrace()for c,i,(x,y),_ in s['chars']if 210<x<392]
   hits=sorted(y for x,y,c in traces if c=='⊥' and 317<x<319)
   if len(hits)<3:continue
   assert len(hits)==3
   assert abs(hits[1]-hits[0]-58.686)<.1 and abs(hits[2]-hits[1]-41.880)<.1
   for pos,num in zip(hits,'٢٣١',strict=True):
    assert [c for x,y,c in traces if abs(y-pos)<5 and c in '١٢٣']==[num]
   box=fitz.Rect(207,hits[0]-45,401,hits[-1]+21)
   assert page.rect.contains(box)
   found.append((page.number+1,hits,page.get_pixmap(clip=box,matrix=fitz.Matrix(3,3)).tobytes('png')))
 assert len(found)==2
 return found
def main(t):
 p,b,d=paths(t)
 linked=d/p.name
 g=load(d/'GATES.json')
 assert sha(linked)==g['pdf_sha256']
 item,=[r for r in read(R/'toolchain'/f'READER_UNITS_{t}.tsv') if r['path']==REL]
 assert item['edition_sha256']==sha(WORK/REL) and item['unit']=='OLP-0089'
 readings=locate(linked)
 assert len(readings)==2
 with fitz.open(linked)as pdf:
  for n,positions,png in readings:
   dest=DEST/(t+f'-{n}.png')
   dest.write_bytes(png)
   yield [t,sha(linked),n,item['unit'],REL,sha(WORK/REL),'222-249',*[round(k,3)for k in positions],'2,3,1',dest.name,sha(dest)]
if __name__=='__main__':
 DEST.mkdir(exist_ok=True,parents=True)
 dump(DEST/'LOCATIONS.tsv','target pdf_sha256 page unit file file_sha256 source_lines first_contradiction_y second_contradiction_y joint_contradiction_y discharge_numbers crop crop_sha256',[r for t in BOOKS for r in main(t)])
