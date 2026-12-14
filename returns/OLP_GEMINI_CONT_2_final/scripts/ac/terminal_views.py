# SPDX-License-Identifier: MIT
"""Direct inspection of the replacements and comparison with the exact linked PDF."""
from final_crosswalk import *
from st_qed import boxes
from st_qed_aux import starts as scan
import os
def run(t,mode):
 b=D/'superseded/ar-classical-terminal'/t
 v=b/'proofs'
 v.mkdir(exist_ok=True,parents=True)
 name='open-logic-'+t+'-ar-classical.pdf'
 raw=Path('acresolved')/t/'passes/1'/name
 f=b/name
 if mode=='first' and not f.exists():
  os.link(raw,f)
 assert sha(f)==sha(raw)
 final=mode=='linked'
 dest=d/'structure/reinspection'/t if final else v
 dest.mkdir(exist_ok=True,parents=True)
 if final:f=l/'builds'/t/name
 h=sha(f)
 with fitz.open(f)as pdf:
  if final:
   marks=sorted(read(d/'structure/qed'/t/'QED.tsv'),key=lambda r:(int(r['page']),float(r['y0_pt'])))
   rects=[(int(m['page']),float(m['x0_pt']),float(m['y0_pt'])) for m in marks]
   anchors=[r['anchor']for r in read(d/'structure/qed'/t/'QED_BINDINGS.tsv')]
  else:
   rects=[(pg.number+1,r.x0,r.y0)for pg in pdf for r in sorted(boxes(pg.get_drawings()),key=lambda r:r.y0)]
   anchors=[e[3] for e in scan(raw.with_suffix('.aux'),pdf)]
  assert len(anchors)==len(rects)==(771 if t=='complete' else 743)
  proof_ids,_=prior(t)
  info=[]
  for i in proof_ids:
   j,x,y=rects[i-1];page=pdf[j-1]
   assert 70<x<80
   y=round(y,2)
   a=dest/(str(i)+'.png')
   page.get_pixmap(dpi=144,clip=fitz.Rect(53,round(y)-38,550,round(y)+39),annots=False).save(a)
   info.append([t,h,i,anchors[i-1],j,round(x,2),y,a.name,sha(a)])
  print(t,'pages',[(r[2],r[4])for r in info],flush=True)
  if final:
   source=read(v/'VIEWS.tsv')
   for a,r in zip(source,info,strict=True):
    same=a['page']==str(r[4]) and a['crop_sha256']==r[-1]
    if not same:print('inspect again',r[2])
    r.extend([a['observation'] if same else '', 'same page and crop' if same else 'new review'])
  write(dest/'CROPS.tsv','target pdf_sha256 proof anchor page left_pt top_pt crop crop_sha256'+(' observation match' if final else ''),info)
def record(t,final):
 folder=d/'structure/reinspection'/t if final else D/'superseded/ar-classical-terminal'/t/'proofs'
 entries=read(folder/'CROPS.tsv')
 fresh={}
 if (folder/'observations.txt').is_file():
  fresh={k:v for k,v in [r.split(' ',1) for r in (folder/'observations.txt').read_text().splitlines()]}
 assert set(fresh)=={r['proof']for r in entries if not r.get('observation')}
 for row in entries:
  i=row['proof']
  a=row.get('observation')or fresh[i]
  assert len(a)>30 and sha(folder/row['crop'])==row['crop_sha256']
  p=row['page']
  test=('linked' if final else 'trial')+' end after a block'
  key=('linked'if final else 'reprint')+'-crop-'+t+'-'+i
  annotation='Identical page and 144 dpi crop. ' if i not in fresh else 'Viewed at 144 dpi. '
  log(key,test,t+' proof '+i+' on p. '+p,str((folder/row['crop']).relative_to(R))+' '+row['crop_sha256'],annotation+a,kind=review if i in fresh else carry)
  row['observation']=a;row['verdict']='pass'
 write(folder/'VIEWS.tsv',' '.join(entries[0]),[r.values()for r in entries])
if __name__=='__main__':
 t,mode=sys.argv[1:3]
 if mode in ('first','linked'):run(t,mode)
 else:record(t,mode=='verify')
