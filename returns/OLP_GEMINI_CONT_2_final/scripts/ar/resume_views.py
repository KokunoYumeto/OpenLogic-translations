# SPDX-License-Identifier: MIT
"""Bind the four extra magnified views from the first Machrek pass to the release."""
from pathlib import Path
import csv,fitz,hashlib,json
from pages import digest
target='complete_machrek'
leaf='open-logic-complete-machrek-ar.pdf'
root=Path('run/records/ar/comparison')
build=Path('run/releases/ar/builds')/target
def crop(doc,n):
 page=doc[n-1]
 if n==506:rect=fitz.Rect(189,79,425,461)
 elif n==662:rect=fitz.Rect(180,140,520,243)
 else:
  frame=[r['rect']for r in page.get_drawings()if r['rect'].height<.05 and 115<r['rect'].width<290]
  assert len(frame)=={509:6,512:3}[n]
  rect=fitz.Rect(frame[0].x0-4,frame[0].y0-4,frame[-1].x1+4,frame[-1].y0+4)
 dpi=250 if n==662 else 210
 return page.get_pixmap(clip=rect,dpi=dpi).tobytes('png'),dpi,rect
def compare(first,linked=None):
 with (root/f'{target}-first-observations.tsv').open(newline='')as f:
  rows={int(r['page']):r for r in csv.DictReader(f,delimiter='\t')}
 h=digest(first)
 reports=[]
 if linked:
  g=json.loads((build/'GATES.json').read_text())
  assert g['automatic_gate'] and digest(linked)==g['pdf_sha256']
  folder=root/'machrek-enlarged'
  folder.mkdir(exist_ok=True,parents=True)
 for n in (506,509,512,662):
  with fitz.open(first)as p:data,dpi,rect=crop(p,n)
  r=rows[n]
  assert h==r['first_pdf_sha256'] and r['verdict']=='pass'
  viewed=Path('ar_temp')/('m-662.png'if n==662 else f'modal-complete_machrek-{n}.png')
  if viewed.exists():assert data==viewed.read_bytes()
  if linked:
   with fitz.open(linked)as p:
    assert crop(p,n)==(data,dpi,rect)
    assert hashlib.sha256(p[n-1].get_pixmap(dpi=72).tobytes('png')).hexdigest()==r['image_sha256']
   path=folder/f'{n:04d}.png'
   path.write_bytes(data)
   reports.append([n,h,g['pdf_sha256'],path.name,dpi,','.join(map(str,rect)),digest(path),r['observations'],'identical'])
  print(n,dpi,hashlib.sha256(data).hexdigest())
 if linked:
  with (folder/'DETAILS.tsv').open('w',newline='')as f:
   w=csv.writer(f,delimiter='\t',lineterminator='\n')
   w.writerow('page first_pdf_sha256 final_pdf_sha256 image dpi clip_pt image_sha256 observation comparison'.split())
   w.writerows(reports)
if __name__=='__main__':
 compare(Path('ar_temp/proof1')/target/leaf,build/leaf)
