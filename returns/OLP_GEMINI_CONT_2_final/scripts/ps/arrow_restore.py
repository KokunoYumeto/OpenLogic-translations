# SPDX-License-Identifier: MIT
"""Recreate the separate local input commit, and confirm the revised delta by independent application."""
from edits import *
from restore_candidate import recover
from stage_ps import mp,BASE
import tempfile,subprocess
L=R/'releases/ps'
if not (root/'.git').exists():
 subprocess.run(['git','init','--quiet','-b','main',str(root)],check=True)
 cmd=['git','--git-dir='+str((root/'.git').resolve()),'--work-tree='+str(original.resolve()),'-c','core.autocrlf=false','-c','core.hooksPath=/dev/null']
 subprocess.run(cmd+['add','--all','-f','.'],cwd=original,check=True)
 subprocess.run(cmd+mp.IDENT+['commit','--quiet','--no-gpg-sign','-m','Input tree '+BASE],cwd=original,check=True)
assert subprocess.check_output(['git','-C',str(root),'log','-1','--format=%s'],text=True).strip()=='Input tree '+BASE
with tempfile.TemporaryDirectory(dir='.') as tmp:
 dest=Path(tmp)/'restored'
 recover(original,L,dest)
 files=read(L/'FILE_LIST.tsv')
 assert len(files)==4452 and {r['path'] for r in files}=={str(p.relative_to(dest)) for p in dest.rglob('*') if p.is_file()}
 for r in files:
  assert digest(dest/r['path'])==r['sha256']==digest(root/r['path'])
 s=R/'scripts/restore_candidate.py'
 dump(D/'RESTORE_TEST.tsv','script script_sha256 delta_sha256 files inventory_sha256 verdict'.split(),[[str(s.relative_to(R)),digest(s),digest(L/'REPO_DELTA.tsv'),len(files),digest(L/'FILE_LIST.tsv'),'pass']])
