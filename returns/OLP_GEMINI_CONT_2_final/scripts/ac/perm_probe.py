# SPDX-License-Identifier: MIT
"""Probe only the newly restored normalization permutation pair in the AC layout."""
from order_probe import *
PATCH='open-logic-layout-input-fixes.lua'
def pair2(old):
 lines=old.splitlines(True)
 template=next(x for x in lines if 'OLP-0675-proof-math-carrier-246' in x)
 assert template.count('246')==2
 new=''.join(template.replace('246',str(n)) for n in (266,277))
 assert all('line='+str(n)+',' not in old.split('OLP-0675-proof-math-carrier-246')[1][:540] for n in (266,277))
 return old.replace(template,template+new)
REL='content/proof-theory/normalization/permutations.tex'
def prepare(src,v):
 shutil.copyfile(Path('acproofs/complete/locale/ar-classical')/REL,src/REL)
 old=Path('acproofs/complete/locale/ar-classical').resolve()/PATCH
 assert old.is_file()
 if v=='ctrl':shutil.copyfile(old,src/PATCH)
 else:(src/PATCH).write_text(pair2(old.read_text()))
def current(src,v):
 assert v=='fixed'
 assert (src/REL).read_bytes()==(LOCALE/REL).read_bytes()
 assert (src/PATCH).read_bytes()==Path('acproofs/complete/locale/ar-classical',PATCH).read_bytes()
if __name__=='__main__':
 if sys.argv[1]=='direct':build('perm-direct','fixed',current,[675])
 else:build('perm',sys.argv[1],prepare,[675])
