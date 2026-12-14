# SPDX-License-Identifier: MIT
"""Private checkpoint snapshot. Only completed, sealed evidence uses read-only shared bytes."""
from pathlib import Path
import sys,os,shutil,csv,json,collections
from restore_c2 import sha
root=Path("run")
def checkpoint_snapshot(target):
 assert not target.exists()
 with (root/'CHECKS.tsv').open(newline='') as fh:
  keys={r['id']for r in csv.DictReader(fh,delimiter='\t')}
 sealed=set()
 for p in (root/"releases").glob('*/RELEASE_DOSSIER.md'):
  name=p.parent.name
  if 'c2-'+name+'-commit' in keys and json.loads((p.parent/'DRYRUN_SUMMARY.json').read_text())['final']:
   sealed.add(name)
 counts=collections.Counter()
 def duplicate(source,dest):
  a=Path(source);n=a.relative_to(root).parts
  done=len(n)>2 and n[0] in ('releases','records') and n[1] in sealed
  archived=n[:2]==('records','superseded')
  if done or archived:
   counts['immutable']+=a.stat().st_size
   os.link(a,dest)
   return dest
  counts['private']+=a.stat().st_size
  return shutil.copy2(a,dest)
 shutil.copytree(root,target,copy_function=duplicate,ignore=shutil.ignore_patterns('*.tmp','__pycache__','*.pyc','.git'))
 print('Completed packages',sorted(sealed),'snapshot bytes',dict(counts),flush=True)
if __name__=='__main__':
 checkpoint_snapshot(Path(sys.argv[1]))
