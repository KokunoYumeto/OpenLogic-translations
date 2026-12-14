# SPDX-License-Identifier: MIT
"""Verify a review of the last Pashto leaves against final physical pages and image hashes.
Run 'preview' after the plain images exist and 'bind' after final views and typed notes.
"""
from pathlib import Path as P
import hashlib,json,csv,sys
from inputs import digest
D=P('run/records/ps/complete')
Prev=P('psreaders/complete')
Final=P('run/releases/ps/builds/complete')
def read(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def verify():
 rows=read(D/'EARLY_VIEWS.tsv')
 pages=[int(r['page']) for r in rows if int(r['page'])>=800 and r['review']=='inspect']
 assert sorted(set(pages))==pages
 print('Review count',len(pages),pages[:4],pages[-4:])
 for n in pages:
  assert digest(Prev/'builds/complete/view'/f'{n:04d}.png')==rows[n-1]['image_sha256']
 return pages,rows
def bind():
 pages,rows=verify()
 g=json.loads((Final/'GATES.json').read_text())
 assert g['olp_links'] and g['automatic_gate'] and digest(Final/g['pdf'])==g['pdf_sha256']
 assert len(rows)==g['pages']
 a=read(Final/'PAGE_HEALTH.tsv')
 review=read(P('run/records/ps/comparison/complete.tsv'))
 assert len(a)==len(review)==len(rows)
 fresh=[int(v['page']) for v in review if int(v['page'])>=800 and v['comparison']!='identical at both sizes']
 assert fresh==pages
 join=Prev/'notes800.txt'
 if join.exists():notes=[s.strip().split(maxsplit=1) for s in join.read_text().splitlines() if s.strip()]
 else:notes=[[v['page'],v['observations']]for v in read(Final.parents[1]/'PAGE_RECORDS_complete.tsv')if int(v['page']) in pages]
 assert [int(k) for k,_ in notes]==pages
 assert len(set(msg for _,msg in notes))==len(notes)
 result=[]
 for n,(key,msg) in zip(pages,notes,strict=True):
  assert n==int(key)==int(rows[n-1]['page'])==int(a[n-1]['page'])
  h=rows[n-1]['image_sha256']
  assert h==a[n-1]['image_sha256']==digest(Final/f'view/{n:04d}.png')==review[n-1]['image_sha256']
  assert rows[n-1]['xdv_sha256']==g['xdv_sha256']
  assert not msg.startswith('!') and len(msg)>15
  result.append((n,rows[n-1]['preview_pdf_sha256'],g['pdf_sha256'],h,hashlib.sha256(msg.encode('utf8')).hexdigest(),'pass'))
 with (D/'TAIL_MATCH.tsv').open('w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow('physical_page preview_pdf_sha256 final_pdf_sha256 identical_png_sha256 observations_utf8_sha256 result'.split())
  w.writerows(result)
 print(len(result),'same-page PNGs matched the linked PDF and review notes')
def carry(job):
 first=P('run/records/superseded/ps-first')
 fst=first/'builds'/job
 current=P('run/releases/ps')
 final=current/'builds'/job
 a,b=[json.loads((f/'GATES.json').read_text()) for f in [fst,final]]
 assert all(g['automatic_gate'] and g['olp_links'] and digest(f/g['pdf'])==g['pdf_sha256'] for g,f in [(a,fst),(b,final)])
 old=read(first/f'PAGE_RECORDS_{job}.tsv')
 new=read(current/f'PAGE_RECORDS_{job}.tsv')
 image=read(first/'records'/job/'EARLY_VIEWS.tsv')
 assert len(image)==len(old)==len(new)==a['pages']==b['pages']
 begin={'complete':800,'debug':757}[job]
 out=[]
 o=read(fst/'PAGE_HEALTH.tsv')
 c=read(final/'PAGE_HEALTH.tsv')
 for n in range(begin,len(new)+1):
  i=n-1
  assert all(int(v[i]['page'])==n for v in [old,new,image,o,c])
  assert old[i]['pdf_sha256']==a['pdf_sha256'] and new[i]['pdf_sha256']==b['pdf_sha256']
  assert old[i]['verdict']==new[i]['verdict']=='pass'
  assert image[i]['review']=='inspect'
  h=image[i]['image_sha256']
  assert h==old[i]['image_sha256']==new[i]['image_sha256']==o[i]['image_sha256']==c[i]['image_sha256']==digest(final/f'view/{n:04d}.png')
  assert o[i]['plain_rgb108_sha256']==c[i]['plain_rgb108_sha256']
  assert old[i]['observations']==new[i]['observations']
  out.append([n,image[i]['preview_pdf_sha256'],a['pdf_sha256'],b['pdf_sha256'],h,c[i]['plain_rgb108_sha256'],hashlib.sha256(new[i]['observations'].encode('utf8')).hexdigest(),'pass'])
 result=P('run/records/ps')/job/'TAIL_MATCH.tsv'
 with result.open('w')as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow('physical_page preview_pdf_sha256 first_linked_pdf_sha256 final_pdf_sha256 identical_png_sha256 identical_rgb108_sha256 observations_utf8_sha256 result'.split())
  w.writerows(out)
 print(job,len(out),'reviewed tail pages matched at both resolutions on final PDF')
if __name__=='__main__':
 if sys.argv[1]=='carry':carry(sys.argv[2])
 else:{'preview':verify,'bind':bind}[sys.argv[1]]()
