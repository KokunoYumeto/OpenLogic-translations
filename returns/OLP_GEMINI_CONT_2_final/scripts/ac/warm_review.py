# SPDX-License-Identifier: MIT
"""Record only directly viewed warm impressions. Enforce page, PNG and RGB108 agreement before reuse."""
from reader_common import *
import pages,shutil
from collections import Counter
W=Path('run/records/superseded/ar-classical-warm')
def locations(t,k):
 p,b,d=paths(t,os.getenv('PREVIEW_ROOT','acrepair' if t=='complete'else 'acresolved'))
 f=b/'passes'/str(k)/p.name
 return f,f.parent/'review',W/t/str(k)
def rgb108(pg):
 rgb=pg.get_pixmap(dpi=108,alpha=False)
 return hashlib.sha256(rgb.samples_mv).hexdigest()
def prepare(t,k):
 f,v,out=locations(t,k)
 out.mkdir(parents=True,exist_ok=True)
 if not (out/f.name).exists():shutil.copyfile(f,out/f.name)
 assert sha(f)==sha(out/f.name)
 if not(v/'SHEETS.tsv').is_file():pages.preview(t,f)
 for name in ['SHEETS.tsv','SOURCE.tsv']:shutil.copyfile(v/name,out/name)
 listing=read(out/'SOURCE.tsv');seen=sha(f)
 rgb=[]
 with fitz.open(f)as doc:
  for pg,row in zip(doc,listing,strict=True):
   assert sha(v/'view'/f'{pg.number+1:04d}.png')==row['image_sha256'] and row['native_pdf_sha256']==seen
   rgb.append([pg.number+1,row['image_sha256'],rgb108(pg)])
 dump(out/'RGB108.tsv','page image_sha256 rgb108_sha256',rgb)
 save(out/'METADATA.json',dict(target=t,printing=k,pdf=f.name,pdf_sha256=seen,pages=len(rgb),png_dpi=pages.DPI,source_sha256=sha(out/'SOURCE.tsv'),rgb_sha256=sha(out/'RGB108.tsv'),sheets_sha256=sha(out/'SHEETS.tsv')))
 archive(t,k)
def archive(t,k):
 f,v,out=locations(t,k)
 m=load(out/'METADATA.json')
 assert m['pdf_sha256']==sha(f)==sha(out/f.name)
 for name in ('view','sheets'):
  (out/name).mkdir(exist_ok=True)
  for x in read(out/('SOURCE.tsv'if name=='view'else'SHEETS.tsv')):
   file=f"{int(x['page']):04d}.png" if name=='view'else x['file']
   digest=x['image_sha256'if name=='view'else'sha256']
   origin=v/name/file;dest=out/name/file
   assert sha(origin)==digest
   if not dest.exists():os.link(origin,dest)
   assert sha(dest)==digest
def observations(path):
 result={}
 for z in sorted(path.glob('notes*.txt')):
  for line in z.read_text().splitlines():
   if not line.strip():continue
   i,note=line.split(None,1)
   assert int(i)not in result and len(note)>12
   result[int(i)]=note
 return result
def partial(t,k):register(t,k,partial=True)
def register(t,k,partial=False):
 f,v,out=locations(t,k)
 h=sha(f);hashes=read(out/'RGB108.tsv')
 notes=observations(v)
 assert notes and all(1<=i<=len(hashes) for i in notes)
 assert partial or len(notes)==len(hashes)
 rows=[]
 for i,z in enumerate(hashes,1):
  if i not in notes:continue
  note=notes[i]
  m=re.match(r'(?i)^(pass|fail|finding)\b[. ]*',note)
  outcome=m[1].lower() if m else 'pass'
  rows.append([i,f.name,h,i,z['image_sha256'],note[m.end():] if m else note,outcome])
 earlier=out/'INSPECTED.tsv'
 if earlier.is_file():
  for r in read(earlier):
   assert list(r.values())==list(map(str,next(x for x in rows if x[0]==int(r['page']))))
 dump(earlier if partial else out/'READINGS.tsv','observation pdf pdf_sha256 page image_sha256 observations verdict',rows)
def compare(t,k):
 f,v,out=locations(t,k)
 p,b,d=paths(t)
 w=b/'review'
 warm=read(out/'READINGS.tsv');h=sha(f);g=sha(p)
 assert h==sha(out/f.name)==load(out/'METADATA.json')['pdf_sha256']
 rgb=read(out/'RGB108.tsv');old=read(out/'SOURCE.tsv');new=read(w/'SOURCE.tsv')
 assert len(rgb)==len(old)==len(warm)
 rows=[];notes=[];changed=[]
 with fitz.open(p)as doc:
  assert len(doc)==len(new)
  for i in range(1,max(len(new),len(old))+1):
   file=f'{i:04d}.png'
   a=c=e=y=''
   if i<=len(old):
    a=sha(v/'view'/file);c=rgb[i-1]['rgb108_sha256']
    assert i==int(old[i-1]['page']) and a==old[i-1]['image_sha256']==rgb[i-1]['image_sha256']==warm[i-1]['image_sha256']
    assert h==warm[i-1]['pdf_sha256'] and int(warm[i-1]['page'])==i
   if i<=len(new):
    e=sha(w/'view'/file);y=rgb108(doc[i-1])
    assert i==int(new[i-1]['page'])and e==new[i-1]['image_sha256'] and g==new[i-1]['native_pdf_sha256']
   same=(a==e and c==y)
   assert not same or a
   if same:assert warm[i-1]['verdict']=='pass',(i,warm[i-1])
   if same:notes.append(str(i)+' '+warm[i-1]['observations'])
   else:
    if a:assert sha(out/'view'/file)==a
    if e:changed.append(i)
   rows.append([i,a,c,e,y,'identical' if same else ('removed'if not e else 'review again')])
 dump(out/'COMPARE.tsv','page old_png old_rgb108 native_png native_rgb108 action',rows)
 save(out/'COMPARE.json',dict(target=t,prior_printing=k,prior_sha256=h,native_sha256=g,reused=len(notes),fresh=changed,readings_sha256=sha(out/'READINGS.tsv'),table_sha256=sha(out/'COMPARE.tsv')))
 (w/'notes-retained.txt').write_text(''.join(x+'\n'for x in notes))
 print(t,len(notes),'identical',len(changed),'fresh',changed)
def finish(t,k):
 f,v,out=locations(t,k)
 p,b,d=paths(t)
 new=read(d/'IDENTITY.tsv');g=load(d/'GATES.json');a=load(out/'COMPARE.json')
 assert a['prior_sha256']==sha(out/f.name) and a['native_sha256']==g['source_pdf_sha256']
 assert a['readings_sha256']==sha(out/'READINGS.tsv') and a['table_sha256']==sha(out/'COMPARE.tsv')
 old=read(out/'READINGS.tsv');table=read(out/'COMPARE.tsv')
 cur=read(L/f'PAGE_RECORDS_{t}.tsv')
 rows=[]
 for i,(r,z)in enumerate(zip(cur,new,strict=True),1):
  x=table[i-1]
  assert int(x['page'])==int(r['page'])==int(z['page'])==i and x['native_png']==r['image_sha256']==z['image_sha256']
  assert z['rgb108_sha256']==x['native_rgb108'] and g['pdf_sha256']==z['pdf_sha256']==r['pdf_sha256']
  if x['action']=='identical':
   assert r['observations']==old[i-1]['observations']
   assert x['old_png']==x['native_png'] and x['old_rgb108']==x['native_rgb108'] and i not in a['fresh']
  else:assert i in a['fresh']
  rows.append([i,k,a['prior_sha256'],x['old_png'],x['old_rgb108'],g['pdf_sha256'],x['native_png'],x['native_rgb108'],'retained'if x['action']=='identical' else 'new view'])
 dump(d/'RETAINED_VIEWS.tsv','page printing prior_pdf_sha256 prior_image_sha256 prior_rgb108_sha256 linked_pdf_sha256 linked_image_sha256 linked_rgb108_sha256 decision',rows)
if __name__=='__main__':
 fn=globals()[sys.argv[1]]
 assert fn in (prepare,register,compare,finish,archive,partial)
 fn(sys.argv[2],int(sys.argv[3]))
