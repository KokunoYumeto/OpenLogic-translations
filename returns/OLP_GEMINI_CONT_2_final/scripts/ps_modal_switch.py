# SPDX-License-Identifier: MIT
"""Keep the first readings, archive both old proofs and install the two tested drivers."""
from events import *
import shutil,subprocess,os
p=D/'ps';l=R/'releases/ps';w=Path('work/locale/ps');s=D/'superseded/ps-first'
def move(f,r):
 if f.exists():
  q=s/r
  assert not q.exists(),q
  q.parent.mkdir(exist_ok=True,parents=True)
  f.rename(q)
def swap():
 assert not s.exists()
 h=Path('run/scripts/ps/modal-clearance.tex').read_bytes()
 patch=Path('run/scripts/ps/linked-ps.tex').read_bytes()
 for t in ('debug','complete'):
  dst=Path('psfinal')/t
  name='open-logic-'+t+'.tex'
  assert (dst/'LINK_WORKERS.tsv').is_file() or t=='debug'
  assert (dst/'locale/ps'/(name[:-4]+'-ps.olp-links.json.gz')).is_file() or (t=='debug' and 'Stable auxiliary files verified' in (dst/'console').read_text())
  assert (dst/'locale/ps'/name).read_bytes()==(w/name).read_bytes().replace(patch,h+patch)
  n=904 if t=='complete' else 829
  assert len(read(l/f'PAGE_RECORDS_{t}.tsv'))==n
  assert sha(l/'builds'/t/f'open-logic-{t}-ps.pdf')==obj(l/'builds'/t/'GATES.json')['pdf_sha256']
 for t in ('debug','complete'):
  name='open-logic-'+t+'.tex'
  move(l/'builds'/t,Path('builds')/t)
  move(l/f'PAGE_RECORDS_{t}.tsv',f'PAGE_RECORDS_{t}.tsv')
  for n in [t,f'PROOFTREES_{t}.tsv',f'views/{t}',f'structure/qed/{t}',f'toolchain/INPUT_BINDING_{t}.tsv',f'toolchain/FAMILIES_{t}.tsv',f'arrow_input/TABLES_{t}_updated.tsv']:
   move(p/n,'records/'+n)
  for f in (p/'comparison').glob(t+'*.tsv'):move(f,'records/comparison/'+f.name)
  (p/t).mkdir(exist_ok=True)
  if (Path('psfinal')/t/'LINK_WORKERS.tsv').exists():shutil.copyfile(Path('psfinal')/t/'LINK_WORKERS.tsv',p/t/'LINK_WORKERS.tsv')
  shutil.copyfile(Path('psfinal')/t/'locale/ps'/name,w/name)
  q=Path('psreaders')/t/'review-copy.pdf'
  if q.exists():shutil.copyfile(q,D/'superseded/ps'/('unlinked-'+t+'.pdf'))
 for n in ['COMPLETE_INCLUSION.json','ALIAS_LINKS.tsv','BUILD_INPUTS.tsv','hunks/DRIVER_BINDING.tsv','RESTORE_CURRENT.log','layout_ps/SUMMARY.json']:
  move(p/n,'records/'+n)
 for n in ['READER_INPUTS.tsv','REPO_DELTA.tsv','FILE_LIST.tsv']:move(l/n,n)
 Path('psreaders').rename('psfirst')
 Path('psreaders').symlink_to('psfinal',target_is_directory=True)
 for t in ('debug','complete'):
  subprocess.run([sys.executable,'-B','run/scripts/ps_debug_review.py','inputs',t],check=True)
  folder=Path('psreaders')/t/'locale/ps'
  for n in ['aux','toc','out','thm','pcr','bbl']:
   f=folder/('open-logic-'+t+'-ps.'+n)
   if f.exists():assert sha(f)==sha(Path('psfirst')/t/'locale/ps'/f.name)
 print('Switched both readers and verified their auxiliary files.')
if __name__=='__main__':swap()
