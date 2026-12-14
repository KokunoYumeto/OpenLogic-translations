# SPDX-License-Identifier: MIT
"""Verify physically numbered preliminary views before retaining any observations."""
from reader_common import *
from pages import preview,bind
import shutil
from collections import Counter
OLD=Path('run/records/superseded/fa-warm')
TEMP=Path('fa_temp/reader')
def save_same(src,dst):
 dst.parent.mkdir(exist_ok=True,parents=True)
 if not dst.exists():shutil.copyfile(src,dst)
 assert sha(src)==sha(dst),(src,dst)
def earlier(t,k):
 p,b,d=paths(t)
 source=b/'passes'/str(k)/p.name
 root=TEMP/('warm' if k==1 else 'warm'+str(k))/t
 root.mkdir(exist_ok=True,parents=True)
 ptr=root/p.name
 if not ptr.exists():ptr.symlink_to(source.resolve())
 assert sha(source)==sha(ptr)
 review=root/'review'
 if not (review/'SHEETS.tsv').exists():preview(t,ptr)
 return source,review
def notes(folders):
 found={}
 for file in sorted(folders):
  for line in file.read_text().splitlines():
   if not line.strip():continue
   n,s=line.strip().split(None,1);n=int(n)
   assert n not in found and len(s)>12 and '\t' not in s,(file,n)
   v='pass'
   if s.split()[0] in ('pass','fail','finding'):v,s=s.split(None,1)
   found[n]=(file.name,s,v)
 return found
def verify(pdf,folder):
 h=sha(pdf)
 images=read(folder/'SOURCE.tsv')
 sheets=read(folder/'SHEETS.tsv')
 with fitz.open(pdf)as doc:assert len(doc)==len(images)and not doc.is_repaired
 bypage={}
 for a in sheets:
  assert sha(folder/'sheets'/a['file'])==a['sha256']
  for i in range(int(a['start']),int(a['end'])+1):
   assert i not in bypage
   bypage[i]=a
 for n,r in enumerate(images,1):
  assert r['page']==str(n)and r['native_pdf_sha256']==h and r['dpi']=='72'
  assert sha(folder/'view'/f'{n:04d}.png')==r['image_sha256'] and n in bypage
 assert len(bypage)==len(images)
 return {int(r['page']):r['image_sha256']for r in images},bypage,h
def comparison(t,finish=False):
 assert t in BOOKS
 p,b,d=paths(t)
 final=b/'review'
 im,sh,h=verify(p,final)
 stem='edition pdf pdf_sha256 page image_sha256 observations verdict'
 rows={}
 if finish:
  g=load(d/'GATES.json')
  assert g['source_pdf_sha256']==h and g['pdf_sha256']==sha(d/p.name) and g['automatic_gate']
  save_same(final/'SHEETS.tsv',d/'SHEETS.tsv')
  for file in sorted((final/'sheets').glob('*.png')):save_same(file,d/'sheets'/file.name)
 for k in range(1,3 if t=='complete' else 2):
  pdf,root=earlier(t,k)
  ims,sheets,early=verify(pdf,root)
  old=OLD/(t+'-'+str(k))
  obs=notes(root.glob('notes*.txt'))
  originals=[]
  for n,(file,s,v) in sorted(obs.items()):
   assert n in ims and n not in rows and v==('finding' if n=={'complete':470,'debug':443}[t] else 'pass'),(root,n,v)
   originals.append(['fa',pdf.name,early,n,ims[n],s,v])
   rows[n]=(k,early,ims[n],sheets[n]['sha256'],file,s)
  if finish:
   if h!=early:save_same(pdf,old/pdf.name)
   for file in list(root.glob('notes*.txt'))+[root/'SOURCE.tsv',root/'SHEETS.tsv']:save_same(file,old/file.name)
   dump(old/'PAGE_RECORDS.tsv',stem,originals)
   for n in obs:
    if ims[n]!=im.get(n):save_same(root/'view'/f'{n:04d}.png',old/'view'/f'{n:04d}.png')
    if sheets[n]['sha256']!=sh.get(n,{}).get('sha256'):
     f=sheets[n]['file'];save_same(root/'sheets'/f,old/'sheets'/f)
  print(t,k,len(obs),'observations',sum(ims[n]!=im.get(n)for n in obs),'changed')
 diff=[n for n in im if n not in rows or rows[n][2]!=im[n]]
 print(t,len(diff),'direct inspections required',diff)
 if not finish:return
 fresh=notes(final.glob('direct*.txt'))
 assert sorted(fresh)==diff
 receipt=[];merged=[]
 for n,current in im.items():
  k,early,seen,sheet,file,obs=rows.get(n,('','','','','',''))
  if n in fresh:
   path,obs,v=fresh[n];assert v=='pass'
   how='reviewed on converged rendering'
  else:
   assert seen==current and n in rows
   path=file
   how='same physical page and identical PNG'
  receipt.append([n,k,early,seen,sheet,file,h,g['pdf_sha256'],current,sh[n]['sha256'],path,how])
  merged.append(str(n)+(' finding 'if n=={'complete':470,'debug':443}[t] else ' ')+obs+'\n')
 assert len(merged)==g['pages']
 dump(d/'RETAINED_VIEWS.tsv','page prior_pass prior_pdf_sha256 prior_image_sha256 prior_sheet_sha256 prior_notes native_pdf_sha256 pdf_sha256 image_sha256 sheet_sha256 observation_source basis',receipt)
 for f in final.glob('direct*.txt'):save_same(f,d/f.name)
 (final/'notesMerged.txt').write_text(''.join(merged))
 bind(t,[{'complete':470,'debug':443}[t]])
 out=read(L/f'PAGE_RECORDS_{t}.tsv')
 assert len(out)==len(receipt)
 for n,r in enumerate(out,1):
  assert r['page']==str(n) and r['image_sha256']==im[n] and r['pdf_sha256']==g['pdf_sha256']
  assert r['observations']==(fresh[n][1]if n in fresh else rows[n][-1])
 print(t,Counter(r[-1]for r in receipt))
if __name__=='__main__':
 assert __debug__
 if sys.argv[1]=='preview':earlier(sys.argv[2],int(sys.argv[3]))
 else:
  assert sys.argv[1]in('compare','retain')
  for t in sys.argv[2:]:comparison(t,sys.argv[1]=='retain')
