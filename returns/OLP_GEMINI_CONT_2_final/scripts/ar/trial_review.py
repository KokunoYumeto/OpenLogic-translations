# SPDX-License-Identifier: MIT
"""Collect partial, superseded end-mark trials, preserving all actual close-ups without counting whole-page coverage."""
from edits import *
from pages import redact
import shutil
path=R/'records/superseded'
def collect(phase,t,p,review):
 d=path/('ar-'+phase)/t
 a=json.loads((review/'QED.json').read_text())
 assert a['pdf_sha256']==digest(p)
 matches={(r['page'],r['marker']):r for r in read(review/'QED.tsv')if r['decision']!='left-clear'}
 annotations=read(review/'QED_REVIEW.tsv')
 assert len(matches)==len(annotations)
 imgs=[]
 for r in annotations:
  k=r['page'],r['marker'];assert k in matches
  pic=review/'closeups'/('page-%04d-mark-%02d.png'%tuple(map(int,k)))
  assert matches.pop(k)['sha256']==digest(p)
  imgs.append([t,a['pdf_sha256'],*k,pic.name,digest(pic),r['observations'],r['verdict']])
 assert not matches
 d.mkdir(parents=True,exist_ok=True)
 shutil.copyfile(p,d/a['pdf'])
 for name in ('QED.json','QED.tsv','OTHER_PAIRS.tsv','QED_REVIEW.tsv'):
  shutil.copyfile(review/name,d/name)
 shutil.copytree(review/'closeups',d/'closeups',dirs_exist_ok=True)
 if p.with_suffix('.log').exists():(d/(p.stem+'.log')).write_text(redact(p.with_suffix('.log').read_text(errors='replace')))
 dump(d/'CROPS.tsv','target pdf_sha256 page marker image image_sha256 observations verdict'.split(),imgs)
 print(t,a['pages'],a['located'],len(imgs))
def claim(add,manual):
 for data in sorted(path.glob('ar-pass*/*/CROPS.tsv')):
  d=data.parent
  a=json.loads((d/'QED.json').read_text())
  phase=d.parent.name[3:];t=d.name
  key='pilot-'+phase+'-'+t
  z=read(data)
  assert a['located']==len(read(d/'QED.tsv'))
  add(key,'intermediate proof endings',t+' '+phase,'finding',str(d.relative_to(R))+'/QED.json '+a['pdf_sha256'],f"The {t} trial {phase} contains {a['located']} visible proof marks on {a['pages']} pages. {len(z)} marks needed closer inspection. Later passes can add or move marks.")
  for r in z:
   pg=r['page'];k=r['marker']
   add(key+'-'+pg+'-'+k,'intermediate close-up',t+' '+phase+' page '+pg+' mark '+k,r['verdict'],str(data.relative_to(R))+' '+r['image_sha256'],r['observations']+f" Arabic {t}, {phase}, page {pg} mark {k}.",manual)
if __name__=='__main__':
 for t,p in [('complete','ar_temp/links/complete-97b961c8.pdf'),('debug','ar_temp/pass1/debug/open-logic-debug-ar.pdf')]:
  collect('pass1',t,Path(p),Path('ar_temp/diagnostics/pass1')/t)
