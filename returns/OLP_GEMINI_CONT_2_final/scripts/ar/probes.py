# SPDX-License-Identifier: MIT
"""Keep the font and QED trials, separate from the production targets."""
from edits import *
from pages import redact
import shutil,fitz
loc=Path('ar_temp')
Q=R/'records/superseded/ar-probes'
Q.mkdir(parents=True,exist_ok=True)
def logdata(src,dest):
 t=src.read_text(errors='replace');dest.write_text(redact(t))
 assert str(Path.cwd()) not in dest.read_text()
 return t
def collect():
 rows=[]
 for i,p in enumerate([loc/'fontprobe/complete/console',loc/'fontprobe2/complete/console']):
  f=Q/('first-attempt-'+str(i+1)+'.log')
  t=logdata(p,f)
  assert ('no writeable cache path','Illegal parameter number')[i] in t
  rows.append([f.name,digest(f),'fail',('LuaTeX could not initialize the probe because the cache was unwritable.','After isolating the cache, the reference interface stopped on a nested parameter token.')[i]])
 for n in ['complete','complete_machrek','debug']:
  d=loc/'fontprobe2'/n
  v=Q/n;v.mkdir(exist_ok=True)
  for p in sorted((d/'locale/ar').glob('ar-*-ar.pdf')):
   s=logdata(p.with_suffix('.log'),v/(p.stem+'.log'))
   assert 'Output written on '+p.name in s and 'Missing character:' not in s and not re.search('^!',s,re.M)
   shutil.copyfile(p,v/p.name)
   body=p.with_name(p.stem.removesuffix('-ar')+'.tex').read_text()
   (v/(p.stem+'-body.tex')).write_text(body[body.index(r'\begin{document}'):])
   with fitz.open(p) as doc:
    assert all(all(c[1]!=0 for span in pg.get_texttrace() for c in span['chars']) for pg in doc)
   note=f"The {n} font test emitted the mixed Arabic, Latin and mathematics sample without lost glyphs."
   if 'ar-qed' in p.name:
    data=loc/'qed'/p.stem
    info=json.loads((data/'QED.json').read_text())
    assert info['pdf_sha256']==digest(p) and info['decision_counts']=={'left-clear':info['located']} and info['equal_counts']
    shutil.copytree(data,v/p.stem,dirs_exist_ok=True)
    note=f"All {info['located']} probe endings aligned left. Each mark matched a proof start and cleared the inner and outer ink tests."
   rows.append([n+'/'+p.name,digest(p),'pass',note])
 for p in loc.glob('qed-*.png'):shutil.copyfile(p,Q/p.name)
 for p in (loc/'fontprobe2/complete').glob('console-*'):logdata(p,Q/(p.name+'.log'))
 dump(Q/'TRIALS.tsv','path sha256 result reason'.split(),rows)
if __name__=='__main__':collect()
def replay_controls():
 data=loc/'qed-replay';hashes=set();pages=[]
 notes=[
 ['The square beside the second display sits at the right edge. Only the ending after prose reaches the left.','The first alignment and the display below the two items close at right. The centered formula, proof tree and derivation end near mid-page.'],
 ['The square beside the display now aligns with the preceding prose mark on the left.','The aligned rows, list and two-column formula have left marks. The last three diagrams are centered and their squares are in the same left column.']]
 for i,n in enumerate(('before','after')):
  base=data/n;src=base/'locale/ar'
  p=src/f'probe-{n}-ar.pdf';hashes.add(digest(src/f'probe-{n}.tex'))
  info=loc/'qed'/p.stem
  a=json.loads((info/'QED.json').read_text())
  assert a['located']==a['numbered_proofs']==11 and a['decision_counts']['left-clear']==(5 if not i else 11)
  assert digest(p)==a['pdf_sha256']
  dest=Q/n;dest.mkdir(exist_ok=True)
  shutil.copytree(info,dest,dirs_exist_ok=True)
  shutil.copyfile(p,dest/p.name)
  for f in base.glob('*.sha256'):shutil.copyfile(f,dest/f.name)
  logdata(p.with_suffix('.log'),dest/(p.stem+'.log'))
  for page in (1,2):
   im=data/f'{n}{page}.png'
   shutil.copyfile(im,dest/im.name)
   pages.append(['ar',n+'/'+p.name,digest(p),page,digest(im),notes[i][page-1],'pass' if i else 'fail'])
 assert len(hashes)==1
 dump(Q/'CONTROLS.tsv','edition pdf pdf_sha256 page image_sha256 observations verdict'.split(),pages)
if __name__=='__main__':replay_controls()
