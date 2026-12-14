# SPDX-License-Identifier: MIT
"""Check the converter's color-stack warning, including two pages on either side.
Rendering at 144 dpi is diagnostic only. Moved pages still require fresh views.
"""
import csv,hashlib,json,re
from pathlib import Path as P
import fitz
from inputs import digest
def sha(data):return hashlib.sha256(data).hexdigest()
def scan(ed):
 root=P(ed)/'releases/ps/builds/complete'
 receipt=json.loads((root/'GATES.json').read_text())
 pdf=root/receipt['pdf']
 log=root/'console.log'
 assert receipt['automatic_gate'] and digest(pdf)==receipt['pdf_sha256']
 lines=log.read_text()
 warning='xdvipdfmx:warning: Color stack underflow.'
 targets=re.findall(r'\[(\d+)\s+'+re.escape(warning),lines)
 assert lines.count(warning)==len(targets)==2 and len(set(targets))==1
 center=int(targets[0])
 with fitz.open(pdf) as book:
  for n in range(center-2,center+3):
   p=book[n-1]
   assert p.rect==fitz.Rect(0,0,612,792)
   rendered=p.get_pixmap(dpi=144,colorspace=fitz.csRGB,alpha=False).samples
   assert rendered[0::3]==rendered[1::3]==rendered[2::3]
   colors={s['color'] for b in p.get_text('dict')['blocks'] for l in b.get('lines',[]) for s in l['spans']}
   drawings=p.get_drawings()
   strokes={d.get(k) for d in drawings for k in ('fill','color') if d.get(k)!=None}
   assert colors=={0} and not strokes-{(0.,0.,0.)}
   body=p.get_pixmap(dpi=144,colorspace=fitz.csRGB,clip=fitz.Rect(0,55,612,738),alpha=False).samples
   yield [ed,receipt['pdf_sha256'],digest(log),n,targets.count(str(n)),len(drawings),'black',0,sha(rendered),sha(body)]
if __name__=='__main__':
 old=list(scan('cp'))
 new=list(scan('run'))
 assert old[2][1]!=new[2][1]
 assert new[2][3]==883 and old[2][3]==884
 assert [q[-1] for q in old]==[q[-1] for q in new]
 with P('run/records/ps/complete/COLOR_STACK.tsv').open('w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow('edition_run pdf_sha256 console_sha256 page warnings vector_paths text_color chromatic_pixels rgb144_sha256 body_55_to_738_pt_rgb144_sha256'.split())
  w.writerows(old+new)
 print('Two converter warnings at p883. Black type and strokes. No colored pixels on pp881–885. Five page bodies match CP09 pp882–886.')
