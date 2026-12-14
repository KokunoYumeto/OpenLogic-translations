# SPDX-License-Identifier: MIT
"""Apply identical typesetting to both book drivers. No changes to content or standalone inputs."""
from edits import *
import shutil
def apply():
 for t in ('complete','debug'):
  p=root/('open-logic-'+t+'.tex');key=rb'\begin{document}'
  fragment=Path(__file__).with_name('linked-ps.tex').read_bytes()
  b=p.read_bytes()
  assert b.count(key)==1 and b.count(fragment)<=1
  if fragment not in b:p.write_bytes(b.replace(key,fragment+key))
  assert p.read_bytes()==(R/'records/superseded/ps-pairs/repo'/p.name).read_bytes().replace(key,fragment+key)
  for name in ('sets','basics'):
   assert not any(x['project_path_or_font']==p.name and x['scope']=='locale' for x in read(D/'toolchain'/('INPUT_BINDING_'+name+'.tsv')))
  seed=Path('psreaders',t,'locale/ps');seed.mkdir(exist_ok=True,parents=True)
  for src in (D/'arrow_input'/t).glob('*'):
   assert src.suffix in ('.aux','.out','.bbl','.toc','.thm','.prb','.pcr')
   if not(seed/src.name).exists():shutil.copyfile(src,seed/src.name)
if __name__=='__main__':apply()
