# SPDX-License-Identifier: MIT
"""Retain the evidence from the first print and six two-pass diagnostic compilations of unit 288."""
from reader_common import *
import shutil
DEST=R/'axiom_trials'
ASSET='open-logic-figure-layout.lua'
TESTS=[
 ('bound1/ctrl','Control. The terminal square sits above the far right of the definition.'),
 ('bound1/fixed','Reducing each class of mathematical spacing by one math unit still sends the square to the right.'),
 ('bound2/fixed','The sign returns to the left but extends into the margin.'),
 ('bound3/fixed','Text style with one math unit of operator spacing keeps the regular letter height, all terms and a separate square at the left text margin.'),
 ('bound4/fixed','Rebinding the display number operation alone leaves the square at right.'),
 ('bound5/fixed','Script size fits, with a smaller mathematical type size than the retained setting.')]
def trials():
 rows=[]
 for i,(name,reason)in enumerate(TESTS):
  root=Path('fa_temp/reader')/name
  p=root/'locale/fa'
  d=DEST/('setting-'+str(i))
  d.mkdir(exist_ok=True)
  for f in ('proofs.pdf','proofs.tex','proofs.aux','proofs.coverage.csv'):shutil.copyfile(p/f,d/f)
  for f in ('QED.tsv','QED.json','QED_BINDINGS.tsv'):shutil.copyfile(root/f,d/f)
  m=read(d/'QED.tsv');assert len(m)==2
  for j in (1,2):
   text=(root/f'pass-{j}.log').read_text()
   assert text.count('OLP-AXIOM-DISPLAY-QED=compact')==int(i>0)
   assert 'Overfull ' not in text and 'Missing character:' not in text
   assert 'Output written on proofs.pdf (3 pages,' in text
  pic=d/'page-2.png'
  shutil.copyfile(root/'2.png',pic)
  h=load(d/'QED.json')
  assert m[0]['page']=='2'and m[0]['marker']=='1' and m[0]['sha256']==h['pdf_sha256']==sha(d/'proofs.pdf') and h['equal_counts']
  assert float(m[0]['x0_pt'])==[532.188,532.188,65.937,74.306,532.188,74.306][i]
  with fitz.open(d/'proofs.pdf')as doc:
   pix=doc[1].get_pixmap(dpi=90)
   assert hashlib.sha256(pix.tobytes()).hexdigest()==sha(pic)
  ctl=(Path('fa_temp/reader/bound1/ctrl/locale/fa')/ASSET).read_bytes()
  asset=p/ASSET
  assert asset.read_bytes().startswith(ctl)
  if i:(d/'adapter-addition.lua').write_bytes(asset.read_bytes()[len(ctl):])
  rows.append([i,sha(d/'proofs.pdf'),sha(pic),sha(asset),sha(d/'proofs.tex'),sha(p/'content/incompleteness/arithmetization-syntax/proofs-in-ax.tex'),sha(root/'pass-1.log'),sha(root/'pass-2.log'),m[0]['x0_pt'],m[0]['y0_pt'],'retained'if i==3 else 'comparison',reason])
 assert len(set(z[4]for z in rows))==len(set(z[5]for z in rows))==1
 change=read(DEST/'CHANGES.tsv')[0]
 assert change['before_sha256']==rows[0][3] and change['after_sha256']==rows[3][3]==sha(Path('work/locale/fa')/ASSET)
 dump(DEST/'TRIALS.tsv','setting pdf_sha256 image_sha256 support_sha256 driver_sha256 unit_sha256 pass_1_log_sha256 pass_2_log_sha256 left_x_pt top_y_pt treatment reason',rows)
def readings():
 rows=[]
 for t in BOOKS:
  src=Path('fa_temp/reader/first')/t
  d=DEST/('first-'+t)
  d.mkdir(exist_ok=True)
  pp=next(src.glob('*.pdf'))
  for f in (pp,pp.with_suffix('.aux')):
   assert not re.search(rb'/workspace/|/home/|[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}',f.read_bytes())
   shutil.copyfile(f,d/f.name)
  for f in (src/'q').glob('*'):shutil.copyfile(f,d/f.name)
  for f in (src/'figures').glob('*'):shutil.copyfile(f,d/f.name)
  for f in src.glob('profile*.tsv'):shutil.copyfile(f,d/f.name)
  links=pp.with_suffix('.coverage.json')
  shutil.copyfile(links,d/'LINK_FLAGS.json')
  info=load(d/'QED.json')
  assert info['pdf_sha256']==sha(d/pp.name) and info['aux_sha256']==sha(d/pp.with_suffix('.aux').name)
  if t=='complete':
   notes=[(379,'The square beside the long display defining the derivation predicate is above its right edge. It must move to the left.','fail'),(644,'In the induction-free cardinal arithmetic argument the final line of the chain of powers has no square. The following two proofs show their own left squares. The proof marker table requires another TeX pass.','finding'),(645,'The left square after the induction is followed by a second one below the argument with a cardinal between its bounds. Both appear above the two boxed hypotheses.','pass')]
  else:
   assert load(links)[0][:2]==[614,'foreign contact']
   notes=[(614,'The blue marginal label of the Banach–Tarski section collides with the linked red section reference and the next text line in this first print. Recheck after position calibration.','fail')]
   shutil.copyfile(src/'614_detail.png',d/'614-detail.png')
  with fitz.open(pp)as doc:
   for n,text,status in notes:
    image=src/f'{n}.png'
    dpi=100 if t=='complete'else 115
    assert sha(image)==hashlib.sha256(doc[n-1].get_pixmap(dpi=dpi).tobytes()).hexdigest()
    shutil.copyfile(image,d/image.name)
    rows.append(['fa',t,pp.name,sha(pp),n,sha(image),dpi,text,status])
 dump(DEST/'FIRST_PRINT_VIEWS.tsv','edition target pdf pdf_sha256 page image_sha256 dpi observations verdict',rows)
if __name__=='__main__':
 trials()
 readings()
