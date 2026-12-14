# SPDX-License-Identifier: MIT
"""Join each inspected image to its new PDF only with two exact pixel identities.
Require fresh direct observation of all other pages and any earlier failed page.
The earlier record supplies the image-specific description on unchanged pages.
"""
from edits import *
from pages import pdfpaths
import datetime
old=Path('cp/records/superseded/ar-tables')
def index(t):
 src,base,b=pdfpaths(t)
 new=json.loads((b/'GATES.json').read_text())
 prior=json.loads((old/'builds'/t/'GATES.json').read_text())
 assert new['automatic_gate'] and prior['automatic_gate']
 assert new['pdf_sha256']==digest(b/src.name)
 assert prior['pdf_sha256']==json.loads((old/'builds'/t/'OUTLINE.json').read_text())['final_sha256']
 viewed={int(r['page']):r for r in read(old/f'PAGE_RECORDS_{t}.tsv')}
 previous={int(r['page']):r for r in read(old/'builds'/t/'PAGE_HEALTH.tsv')}
 rows=[];check=[]
 for i,a in enumerate(read(b/'PAGE_HEALTH.tsv'),1):
  assert i==int(a['page']) and digest(b/f'view/{i:04d}.png')==a['image_sha256']
  image=a['image_sha256'];rgb=a['plain_rgb108_sha256']
  changed='new page'
  if i in previous:
   v=viewed[i]
   assert v['pdf_sha256']==prior['pdf_sha256'] and v['image_sha256']==previous[i]['image_sha256']
   same=image==v['image_sha256'] and rgb==previous[i]['plain_rgb108_sha256']
   changed='previous concern' if v['verdict']!='pass' else 'different rendering' if not same else 'identical at both sizes'
  if changed!='identical at both sizes':check.append(i)
  rows.append([t,i,prior['pdf_sha256'],new['pdf_sha256'],previous.get(i,{}).get('image_sha256',''),image,previous.get(i,{}).get('plain_rgb108_sha256',''),rgb,changed])
 assert len(rows)==new['pages']
 d=D/'comparison';d.mkdir(exist_ok=True)
 dump(d/(t+'.tsv'),'target page prior_pdf_sha256 new_pdf_sha256 prior_image_sha256 image_sha256 prior_rgb108_sha256 rgb108_sha256 comparison'.split(),rows)
 print(t,len(rows),'fresh observations needed for',len(check),'pages',check)
 out=D/'views'/t
 out.mkdir(exist_ok=True,parents=True)
 seen=[]
 for z in rows:
  if z[-1]!='identical at both sizes':continue
  v=viewed[z[1]]
  assert v['verdict']=='pass' and v['image_sha256']==z[5] and z[6]==z[7]
  seen.append(['ar',src.name,z[3],z[1],z[5],v['observations'],'pass'])
 dump(out/'identical.tsv','edition pdf pdf_sha256 page image_sha256 observations verdict'.split(),seen)
def review(t,role):
 src,base,b=pdfpaths(t)
 root=D/'views'/t
 idx={int(z['page']):z for z in read(D/'comparison'/(t+'.tsv'))}
 ph=digest(b/src.name)
 prior={int(z['page']):z for z in read(old/f'PAGE_RECORDS_{t}.tsv')}
 assert role in ('first','second','english','last')
 file=root/(role+'.tsv')
 seen={int(z['page'])for f in root.glob('*.tsv')for z in read(f)}
 rows=[list(z.values())for z in read(file)]if file.exists()else []
 # Keep registration times separate from the first-pass preview index.
 receipts=D/'comparison'/(t+'-registered-'+role+'.tsv')
 data=[list(z.values())for z in read(receipts)]if receipts.exists()else []
 for line in sys.stdin:
  if not line.strip():continue
  n,txt=line.strip().split(maxsplit=1);n=int(n);z=idx[n]
  assert n not in seen and z['comparison']!='identical at both sizes' and z['new_pdf_sha256']==ph,n
  seen.add(n)
  assert digest(b/f'view/{n:04d}.png')==z['image_sha256']
  v='pass'
  if txt.startswith('!'):v,txt=txt[1:].split(maxsplit=1)
  assert v in ('pass','fail','finding') and len(txt)>15 and chr(9)not in txt and txt!=prior.get(n,{}).get('observations')
  rows.append(['ar',src.name,ph,n,z['image_sha256'],txt,v])
  data.append([t,ph,n,datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),z['image_sha256'],z['comparison']])
 assert len(rows)==len(set(x[-2]for x in rows))
 dump(file,'edition pdf pdf_sha256 page image_sha256 observations verdict'.split(),rows)
 dump(receipts,'target pdf_sha256 page utc image_sha256 reason_for_new_view'.split(),data)
 print(t,role,len(rows),'direct observations')
if __name__=='__main__':
 if sys.argv[1]=='index':index(sys.argv[2])
 elif sys.argv[1]=='review':review(*sys.argv[2:4])
 else:raise SystemExit(__doc__)
