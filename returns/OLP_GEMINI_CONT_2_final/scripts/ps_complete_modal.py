# SPDX-License-Identifier: MIT
"""Measure the tops of modal signs and bottoms of their conclusions from
embedded CFF curves, compare proof-table rules and verify all other pages.
Run from the work root. See records/ps/modal/README.md.
"""
from pathlib import Path as P
from collections import Counter
import csv,fitz,io,sys,hashlib,json,shutil,subprocess
from fontTools.cffLib import CFFFontSet
from fontTools.pens.boundsPen import BoundsPen
from inputs import digest
D=P('run/records/ps/modal')
S=P('run/records/superseded/ps')
M=S/'modal-view'
T=P('runtime/modal')
pages={'complete':[599,602,604],'debug':[575,579,582]}
assertions=['rules-for-K','more-rules','simple-S5']
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):
 with p.open(newline='')as f:return list(csv.DictReader(f,delimiter='\t'))
def write(path,fields,rows):
 with path.open('w',newline='')as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(fields.split());w.writerows(rows)
def render(job):
 stage=P('psfinal')/job
 if not stage.is_dir():stage=P('psreaders')/job
 src=stage/'locale/ps'
 xdv=src/f'open-logic-{job}-ps.xdv'
 assert 'Stable auxiliary files verified for proof-table pass' in (stage/'console').read_text()
 assert P('run/scripts/ps/modal-clearance.tex').read_text() in (src/f'open-logic-{job}.tex').read_text()
 h=digest(xdv)
 T.mkdir(exist_ok=True,parents=True)
 tmp=T/f'{job}.pdf'
 subprocess.run(['bash','-c','source "$1" && exec xdvipdfmx -q -E -o "$2" "$3"','bash',P('runtime/work/tex-env.sh').resolve(),tmp.resolve(),xdv.name],cwd=src,check=True)
 assert h==digest(xdv)
 dst=M/f'{job}-after.pdf'
 if dst.exists() and digest(dst)!=digest(tmp):
  duplicate=M/f'{job}-after-{digest(dst)[:12]}.pdf'
  dst.rename(duplicate)
 shutil.copyfile(tmp,dst)
 write(M/f'{job}-after.tsv','target xdv_sha256 pdf_sha256 patch_sha256',[(job,h,digest(dst),digest(P('run/scripts/ps/modal-clearance.tex')))])
 print(job,'stable XDV',h,'preview',digest(dst),flush=True)
def scan(job,stage,pdf,ids,out):
 h=digest(pdf)
 cc={};markers=[];bars=[];bottoms=[];images=[];candidate=[]
 def bounds(p,s,g):
  font=s['font']
  id=next(f[0]for f in p.get_fonts() if f[3].split('+')[-1]==font)
  if id not in cc:
   name,ext,ty,data=p.parent.extract_font(id)
   assert ext=='cff'
   c=CFFFontSet();c.decompile(io.BytesIO(data),None)
   cc[id]=c[c.fontNames[0]],sha(data)
  table,fh=cc[id]
  name=table.charset[g]
  pen=BoundsPen(table.CharStrings);table.CharStrings[name].draw(pen)
  assert table.FontMatrix==[.001,0,0,.001,0,0]
  return name,pen.bounds,fh
 with fitz.open(pdf) as d:
  for n,p in enumerate(d,1):
   ss=[s for s in p.get_texttrace() if s['font'] in ('MSAM10','PazoMathBlackboardBold','MSBM10')]
   if not ss:continue
   lines=[(q['rect'],q['width'])for q in p.get_drawings() if q['rect'].height<.01 and q['rect'].width>48 and q['width']]
   if n in ids:
    i=ids.index(n)
    frame=[(r,w)for r,w in lines if r.width>80]
    frame=sorted(frame,key=lambda t:t[0].y0)
    frame=[(r,w) for r,w in frame if abs(frame[0][0].x0-r.x0)<.01 and abs(frame[0][0].x1-r.x1)<.01]
    assert len(frame)==[3,6,3][i],(n,frame)
    for k,(r,w) in enumerate(frame,1):bars.append([n,assertions[i],k,round(r.x0,4),round(r.x1,4),round(r.y0,4),round(w,5)])
    clip=fitz.Rect(frame[0][0].x0-5,frame[0][0].y0-3,frame[0][0].x1+5,frame[-1][0].y1+8)
    img=out/f'{job}-{stage}-{n:04d}.png'
    p.get_pixmap(dpi=280,clip=clip).save(img)
    images.append([job,stage,n,h,img.name,digest(img),sha(p.get_pixmap(dpi=72).tobytes('png'))])
    # Distinguish the lower phi in each column of every proof row.
    for k,((r,w),(nextbar,width))in enumerate(zip(frame,frame[1:]),1):
     loc=[]
     for sp in p.get_texttrace():
      if sp['font'] not in ('PazoMath-Italic','CMMI10'):continue
      for u,g,o,b in sp['chars']:
       if chr(u)!='φ' or not r.x0<o[0]<r.x1 or not r.y0<o[1]<nextbar.y0:continue
       gn,box,fh=bounds(p,sp,g)
       bottom=o[1]-sp['size']*box[1]/1000
       loc.append((bottom,o,gn,fh))
     assert len(loc)==4,(job,n,k,len(loc))
     for bottom,o,gn,fh in sorted(loc,reverse=True)[:2]:
      gap=nextbar.y0-width/2-bottom
      bottoms.append([n,k,gn,round(o[0],4),round(bottom,5),round(nextbar.y0-width/2,5),round(gap,5),fh])
   for s in ss:
    for u,g,o,b in s['chars']:
     if chr(u)not in ('□♢' if s['font']=='MSAM10' else 'TF'):continue
     gn,box,fh=bounds(p,s,g)
     sf=s['size']/1000
     y=o[1]-box[3]*sf
     for r,w in lines:
      if not (r.x0<o[0]+box[2]*sf and r.x1>o[0]+box[0]*sf):continue
      gap=y-(r.y0+w/2)
      if -.6<gap<3.:
       markers.append([n,gn,round(o[0],4),round(y,5),round(r.y0+w/2,5),round(gap,5),fh])
       if gap<0:candidate.append(n)
 assert len(images)==len(ids) and len(bottoms)==18
 if stage=='before':
  tips=[a[0] for a in markers if a[1]=='diamond' and a[5]<0]
  assert Counter(tips)==dict(zip(ids,[2,5,2]))
  if job=='trial':
   # In the reduced three-page trial the baseline and frame rounding
   # also put one capital T 0.00035 PDF point into a horizontal rule.
   assert all(v[1]=='diamond' or v[5]>-0.001 for v in markers)
  else:assert Counter(candidate)==Counter(tips)
 elif stage=='down':
  assert min(a[6] for a in bottoms)<0
 else:
  assert not candidate and min(a[6] for a in bottoms)>.7
  assert min(a[5] for a in markers)>.7
 key=f'{job}-{stage}'
 write(out/f'{key}-bars.tsv','page source rule x0_pt x1_pt y_pt stroke_pt',bars)
 write(out/f'{key}-signs.tsv','page cff_glyph x_pt glyph_top_pt rule_bottom_pt clearance_pt font_sha256',markers)
 write(out/f'{key}-tails.tsv','page row cff_glyph x_pt glyph_bottom_pt rule_top_pt clearance_pt font_sha256',bottoms)
 write(out/f'{key}-images.tsv','target stage page pdf_sha256 image image_sha256 page_png_sha256',images)
 print(job,stage,len(markers),'nearby signs',len(candidate),'overhangs, minimum gap',min(a[5]for a in markers),'lower',min(a[6] for a in bottoms),flush=True)
def check(job,stage):
 D.mkdir(exist_ok=True,parents=True)
 old=read(M/f'{job}-before.tsv')
 if stage=='before':
  pdf=S/f'unlinked-{job}.pdf'
  assert {v['preview_pdf_sha256']for v in old}=={digest(pdf)}
 elif stage=='after':
  pdf=M/f'{job}-after.pdf'
  assert digest(pdf)==read(M/f'{job}-after.tsv')[0]['pdf_sha256']
 elif stage=='final':
  folder=P('run/releases/ps/builds')/job
  g=json.loads((folder/'GATES.json').read_text())
  pdf=folder/g['pdf']
  assert g['automatic_gate'] and g['olp_links'] and digest(pdf)==g['pdf_sha256']
  assert g['xdv_sha256']==read(M/f'{job}-after.tsv')[0]['xdv_sha256']
 else:raise ValueError(stage)
 scan(job,stage,pdf,pages[job],D)
 if stage!='before':
  bpath=D/f'{job}-before-bars.tsv'
  assert digest(bpath)==digest(D/f'{job}-{stage}-bars.tsv')
 if stage=='final':
  for k in ('signs','tails','bars'):
   for a,b in zip(read(D/f'{job}-after-{k}.tsv'),read(D/f'{job}-final-{k}.tsv'),strict=True):
    # Fresh invocations assign fresh CFF subset names. Compare the full
    # metrics here. The delta check also compares font bytes after names.
    assert all(a[key]==b[key] for key in a if key!='font_sha256')
  for a,b in zip(read(D/f'{job}-after-images.tsv'),read(D/f'{job}-final-images.tsv'),strict=True):
   assert a['image_sha256']==b['image_sha256']and a['page_png_sha256']==b['page_png_sha256']
  now=read(folder/'PAGE_HEALTH.tsv')
  pairs=[]
  for a,b in zip(old,now,strict=True):
   assert a['page']==b['page']
   n=int(a['page'])
   assert b['image_sha256']==digest(folder/'view'/f'{n:04d}.png')
   diff=a['image_sha256']!=b['image_sha256']
   assert diff==(n in pages[job]),(n,diff)
   pairs.append([n,a['preview_pdf_sha256'],g['pdf_sha256'],a['image_sha256'],b['image_sha256'],'modal table' if diff else 'same'])
  write(D/f'{job}-comparison.tsv','page before_pdf_sha256 final_pdf_sha256 before_png_sha256 final_png_sha256 change',pairs)
  print(job,'all pages compared, changes only on',pages[job])
if __name__=='__main__':
 stage,job=sys.argv[1:]
 if stage=='render':render(job)
 else:check(job,stage)
