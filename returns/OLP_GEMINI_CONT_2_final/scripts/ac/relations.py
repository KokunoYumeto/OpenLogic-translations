# SPDX-License-Identifier: MIT
"""Prove ink intersections of all native combining negations and expose context for inspection."""
from reader_common import *
from links_geometry import scene,shared_ink,touch
from PIL import Image,ImageDraw,ImageFont
from collections import Counter
P=R/'proof_trials/overlay'
S=R/'structure/relations'
def inspect(t,pdf,folder,stage,production=False):
 folder.mkdir(exist_ok=True,parents=True)
 h=sha(pdf);rows=[];sheets=[];counts=Counter();images=[]
 def flush():
  if not images:return
  iw=332;ih=123
  cols=4
  canvas=Image.new('RGB',(iw*cols,ih*((len(images)+cols-1)//cols)),(225,225,227))
  text=ImageDraw.Draw(canvas)
  a=len(rows)-len(images)+1
  for j,(n,page,im)in enumerate(images):
   x,y=j%cols*iw,j//cols*ih
   text.text((x+7,y+2),f'{n}   p{page}',font=ImageFont.load_default(size=14),fill=(0,8,18))
   canvas.paste(im,(x+3,y+22))
  out=folder/f'sheet-{len(sheets)+1:02d}.png'
  canvas.save(out)
  sheets.append((a,len(rows),out.name,sha(out)))
  images.clear()
 with fitz.open(pdf) as doc:
  for i,page in enumerate(doc,1):
   raw=[(x,y)for s in page.get_texttrace()for c,_,(x,y),_ in s['chars']if c==824]
   if not raw:continue
   data=scene(page).ink
   indices=[q.ordinal for q in data if q.char=='\u0338']
   assert len(indices)==len(raw),(i,len(indices),len(raw))
   paths=scene(page,{ix+j for ix in indices for j in [0,1,2]}).outlines
   for idx,(x,y)in zip(indices,raw,strict=True):
    a=data[idx];b=data[idx+1]
    assert abs(a.basex-x)+abs(a.basey-y)<.05
    code=b.char
    if b.char=='|':
     # Kernel models joins the vertical bar to two horizontal strokes.
     b=data[idx+2];assert b.char=='=';code+='='
    assert abs(a.basey-b.basey)<.05 and code in ('|=','=','⊇','⊒','≈','≡','>','⊨','⊣','∋'),(i,a,b)
    point=shared_ink(paths[idx],paths[b.ordinal],a.box,b.box)if touch(a.box,b.box)else None
    state='pass' if point else 'finding'
    counts[state]+=1
    tag=len(rows)+1
    rows.append([tag,i,idx,b.ordinal,' '.join(f'U+{ord(char):04X}'for char in code),round(a.basex,4),round(b.basex,4),round(y,4),*([round(u,6)for u in point]if point else ['','']),state])
    if production or stage in ('control','fixed','short-tack'):
     clip=fitz.Rect(min(x,b.basex)-34,y-15,min(x,b.basex)+47,y+9)
     pix=page.get_pixmap(dpi=288,clip=clip,alpha=False)
     images.append((tag,i,Image.frombytes('RGB',(pix.width,pix.height),pix.samples)))
     if len(images)==32:flush()
  flush()
  summary=dict(stage=stage,target=t,pdf_sha256=h,pages=len(doc),negations=len(rows),found=counts['finding'],intersections=counts['pass'],
     basis='U+0338 transverse stroke. Require a point strictly inside both the transverse stroke and the intended relation contour. A composite semantic tack is tested at its horizontal part. OCR and bounding boxes alone do not establish intersection.')
 dump(folder/'PAIRS.tsv','index page mark_index relation_index relation_code mark_x_pt relation_x_pt baseline_pt witness_x_pt witness_y_pt verdict',rows)
 dump(folder/'SHEETS.tsv','first last file sha256',sheets)
 summary.update(pairs_sha256=sha(folder/'PAIRS.tsv'),sheets_sha256=sha(folder/'SHEETS.tsv'))
 save(folder/'SUMMARY.json',summary)
 print(stage,t,len(rows),counts,h,flush=True)
 if production:
  assert not counts['finding'] and len(rows)=={'sets':8,'basics':0,'complete':334,'debug':310}[t]
 return summary
def record(folder):
 notes=[q.split(' ',1)for q in sys.stdin.read().splitlines()if q.strip()]
 g=load(folder/'SUMMARY.json');out=[]
 assert not g['found'] and sha(folder/'SHEETS.tsv')==g['sheets_sha256']
 for (num,note),r in zip(notes,read(folder/'SHEETS.tsv'),strict=True):
  assert num==r['first']+'-'+r['last'] and len(note)>26,(num,r)
  assert sha(folder/r['file'])==r['sha256']
  out.append([*r.values(),g['pdf_sha256'],note,'pass'])
 dump(folder/'VISUAL.tsv','first last file image_sha256 pdf_sha256 observations verdict',out)
def release(t):
 p,b,d=paths(t)
 pdf=d/p.name
 assert sha(pdf)==load(d/'GATES.json')['pdf_sha256']
 inspect(t,pdf,S/t,'linked',True)
def evidence(t,h):
 f=S/t
 a=load(f/'SUMMARY.json')
 assert a['pdf_sha256']==h and a['found']==0 and sha(f/'SHEETS.tsv')==a['sheets_sha256'] and sha(f/'PAIRS.tsv')==a['pairs_sha256']
 entries=read(f/'PAIRS.tsv')
 assert len(entries)==a['negations']==a['intersections']
 assert all(z['witness_x_pt']and z['witness_y_pt']and z['verdict']=='pass'for z in entries)
 count=0
 for m,v in zip(read(f/'SHEETS.tsv'),read(f/'VISUAL.tsv'),strict=True):
  assert m['first']==str(count+1)==v['first'] and m['last']==v['last'] and v['verdict']=='pass'
  assert m['sha256']==v['image_sha256']==sha(f/v['file']) and h==v['pdf_sha256']
  count=int(m['last'])
 assert count==len(entries)
 return count,[f/'SUMMARY.json',f/'PAIRS.tsv',f/'SHEETS.tsv',f/'VISUAL.tsv']
def pilot():
 import shutil
 for name,stage in [('overlay7/ctrl','control'),('overlay7/fixed','short-tack'),('overlay8/fixed','fixed')]:
  folder=P/stage
  folder.mkdir(parents=True,exist_ok=True)
  src=Path('ac_temp/reader')/name/'locale/ar-classical'
  for fn in ['proofs.pdf','proofs.tex']:
   shutil.copyfile(src/fn,folder/fn)
  if stage=='short-tack':shutil.copyfile(src/'open-logic-relation-ink.lua',folder/'open-logic-relation-ink.lua')
  inspect('subset',folder/'proofs.pdf',folder,stage)
 first=Path('run/records/superseded')
 for t in ['complete','debug','sets','basics']:
  p=paths(t)[0]
  base=first/('ar-classical-discharge' if t in BOOKS else 'ar-classical-slash/builds')/t
  inspect(t,base/p.name,P/'original'/t,'original')
if __name__=='__main__':
 if sys.argv[1]=='pilot':pilot()
 elif sys.argv[1]=='record':record(S/sys.argv[2])
 else:
  for t in sys.argv[1:]:release(t)
