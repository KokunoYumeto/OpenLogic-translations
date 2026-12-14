# SPDX-License-Identifier: MIT
"""Rebuild one local commit using the ZIP bytes, avoiding any synthetic public history."""
import subprocess as sp,sys,json,shutil,runpy
from pathlib import Path
key=sys.argv[1]
src=Path('trees')/key
dst=Path('work/locale')/key
meta=json.loads((Path('depot')/key/'REPO.json').read_text())
pkg=next((Path('inputs')/key).glob('package_*release.py'))
ids=runpy.run_path(str(pkg))['IDENT']
assert not (src/'.git').exists() and not (dst/'.git').exists()
def git(*args):
 return sp.check_output(['git','-C',str(src),'-c','core.autocrlf=false','-c','core.hooksPath='+__import__('os').devnull,*ids,*args]).decode().strip()
git('init','-q','-b',meta['branch'])
git('add','-f','--all','--','.')
git('commit','-q','--no-gpg-sign','-m','Input tree '+meta['head_commit'])
assert not git('remote') and not git('status','--porcelain')
print(meta['branch'],meta['head_commit'],git('rev-parse','HEAD'))
shutil.move(src/'.git',dst/'.git')
