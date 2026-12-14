# SPDX-License-Identifier: MIT
"""Review of new printings. First index differences. View every sheet in the
range before registering it. Give a fresh observation for every changed raster
and every former concern. For the same pixels on the same page, the prior
specific description may stand once checked visually against the new PDF.
  python -B run/scripts/ar/print_views.py index complete
  python -B run/scripts/ar/print_views.py review complete first 1 48 < notes
Only new notes are needed on stdin, each starting with a physical page number.
"""
from edits import *
from pages import pdfpaths
import datetime
old=R/'records/superseded/ar-initial'
def index(t):
 src,base,b=pdfpaths(t)
 new=json.loads((b/'GATES.json').read_text())
 prior=json.loads((old/'builds'/t/'GATES.json').read_text())
 assert new['automatic_gate'] and prior['automatic_gate']
 assert new['pdf_sha256']==digest(b/src.name) and prior['pdf_sha256']==digest(old/'builds'/t/src.name)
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
def review(t,role,lo,hi):
 assert role in ('first','second','english','last') and 1<=lo<=hi
 src,base,b=pdfpaths(t)
 pr={int(r['page']):r for r in read(old/f'PAGE_RECORDS_{t}.tsv')}
 ids={int(r['page']):r for r in read(D/'comparison'/(t+'.tsv'))}
 ph=digest(b/src.name)
 root=D/'views'/t
 root.mkdir(exist_ok=True,parents=True)
 f=root/(role+'.tsv');a=read(f)if f.exists() else []
 earlier={int(r['page']) for r in a}
 new={}
 for line in sys.stdin:
  if not line.strip():continue
  n,text=line.strip().split(maxsplit=1);n=int(n)
  assert lo<=n<=hi and n not in new and len(text)>10 and '\t' not in text
  new[n]=text
 need=[n for n in range(lo,hi+1) if ids[n]['comparison']!='identical at both sizes'and n not in new]
 assert not need,('New observations needed',need)
 rows=[list(x.values())for x in a]
 for n in range(lo,hi+1):
  z=ids[n];assert ph==z['new_pdf_sha256'] and n not in earlier
  assert digest(b/f'view/{n:04d}.png')==z['image_sha256']
  v='pass'
  if n in new:
   txt=new[n]
   if txt.startswith('!'):
    v,txt=txt[1:].split(maxsplit=1);assert v in ('finding','fail')
   if n in pr:assert txt!=pr[n]['observations']
  else:
   assert pr[n]['verdict']=='pass' and pr[n]['image_sha256']==z['image_sha256'] and z['prior_rgb108_sha256']==z['rgb108_sha256']
   txt=pr[n]['observations']
  rows.append(['ar',src.name,ph,n,z['image_sha256'],txt,v])
 assert len(rows)==len(set(r[-2]for r in rows))
 log=D/'comparison'/(t+'-'+role+'.tsv')
 data=[list(x.values()) for x in read(log)] if log.exists() else []
 sheets=[]
 for start in range(1+12*((lo-1)//12),hi+1,12):
  p=b/'sheets'/f'{start:04d}-{min(start+11,len(ids)):04d}.jpg'
  sheets.append(p.name+' '+digest(p))
 data.append([t,ph,lo,hi,datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),len(new),' | '.join(sheets)])
 dump(f,'edition pdf pdf_sha256 page image_sha256 observations verdict'.split(),rows)
 dump(log,'target pdf_sha256 first last utc new_descriptions inspected_sheets_and_sha256'.split(),data)
 print(t,role,lo,hi,'fresh',len(new),'visually reconfirmed',hi+1-lo-len(new))
if __name__=='__main__':
 if sys.argv[1]=='index':index(sys.argv[2])
 elif sys.argv[1]=='review':review(*sys.argv[2:4],*map(int,sys.argv[4:]))
 else:raise SystemExit(__doc__)
