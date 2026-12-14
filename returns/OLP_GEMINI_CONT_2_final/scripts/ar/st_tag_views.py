# SPDX-License-Identifier: MIT
"""Show the same manual tag occurrences in the original and revised Arabic readers."""
from st_tag_audit import *
def read(f):
 with f.open()as h:return sorted(csv.DictReader(h,delimiter='\t'),key=lambda q:(int(q['physical_page']),float(q['baseline_pt'])))
def view(t,d,mode):
 old=read(D/'before'/(t+'.tsv')); now=read(D/mode/(t+'.tsv'))
 assert [r['tag_class']for r in old]==[r['tag_class'] for r in now]
 mark=json.loads((D/mode/(t+'.json')).read_text())
 pdf=d/t/mark['pdf']
 assert sha(pdf)==mark['sha256']
 out=S if mode=='before' else D/'after'
 pic=out/(t+'-tags.png')
 records=[]
 with fitz.open(pdf)as doc,fitz.open()as book:
  page=book.new_page(width=176,height=5*30)
  for k,(a,b) in enumerate(zip(old,now,strict=True),1):
   if a['verdict']=='pass':continue
   i=int(b['physical_page']);j=len(records);x=88*(j%2);y=30*(j//2)
   x1=float(b['x1_pt']);y0=float(b['baseline_pt'])
   r=fitz.Rect(x1-54,y0-11,x1+7,y0+9)
   page.insert_text((x+1,y+7),f'page {i}, row {k}',fontsize=7)
   page.show_pdf_page(fitz.Rect(x+10,y+8,x+71,y+28),doc,i-1,clip=r)
   records.append([k,a['physical_page'],i,b['baseline_pt'],a['verdict'],b['verdict']])
  page.get_pixmap(dpi=432).save(pic)
 write(out/(t+'-impact.tsv'),'row original_page this_page baseline_pt original_direction this_direction',records)
 print(t,sha(pic),len(records))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('mode',choices=['before','after'])
 p.add_argument('targets',nargs='+')
 p.add_argument('--base',type=Path)
 opt=p.parse_args()
 for t in opt.targets:
  d=opt.base or (Path('run/records/superseded/ar-initial/builds') if opt.mode=='before' else Path('run/releases/ar/builds'))
  view(t,d,opt.mode)
