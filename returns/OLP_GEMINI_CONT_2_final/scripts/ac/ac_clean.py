# SPDX-License-Identifier: MIT
"""Relocate the historical runtime examples and remove the contact address in the vendor comment."""
from pathlib import Path
import re,json,ast
from reader_common import dump,sha
ORIG=Path('trees/ar-classical')
LIVE=Path('work/locale/ar-classical')
REC=Path('run/records/ar-classical')
def apply():
 rows=[]
 def install(p,value,why):
  f=LIVE/p
  old=(ORIG/p).read_bytes()
  new=value.encode()
  if b'\r\n' in old:new=new.replace(b'\n',b'\r\n')
  assert f.read_bytes()in (old,new)and old!=new,p
  if p.endswith('.py'):ast.parse(value)
  if f.read_bytes()!=new:f.write_bytes(new)
  rows.append([p,sha(ORIG/p),sha(f),why])
 k='build/PORTABLE_RUNTIME_ENV.json'
 v=json.loads((ORIG/k).read_text())
 prefix=v['TEXMFCACHE'].rsplit('/',1)[0]
 assert all(prefix in x for x in v.values())
 v={a:b.replace(prefix,'$OLP_TEX_RUNTIME')for a,b in v.items()}
 v['TEXMF']=v['TEXMFHOME']+':'
 install(k,json.dumps(v,ensure_ascii=False,indent=2)+'\n','Express the shared TeX overlay by its configured root and defer host search paths to the installed distribution.')
 for k in ['build/qa_classical_runtime_successor_20261130.py','build/run_lualatex_20261130.py']:
  s=(ORIG/k).read_text()
  term=re.search(r"'[^']+/openlogic-classical-tex-20261130\.lock'",s)[0]
  lock="str(Path(tempfile.gettempdir())/'openlogic-classical-tex-20261130.lock')"
  s=s.replace(term,lock).replace('\nfrom pathlib import Path','\nimport tempfile\nfrom pathlib import Path',1)
  if 'import tempfile\n' not in s:
   i=s.index('import ');s=s[:i]+'import tempfile\n'+s[i:]
  if 'run_lualatex' in k:
   phrase=s.split('[td,tm,',1)[1].split(']',1)[0]
   assert phrase.count('Path(')==3
   s=s.replace(phrase,"Path(os.sep,'usr','share','texlive','texmf-dist'),Path(os.sep,'usr','share','texmf'),Path(os.sep,'etc','texmf')")
  install(k,s,'Resolve the shared lock under the configured temporary directory and retain the original locking call.'+(' Construct system TeX directories from path components.' if 'run_lualatex'in k else ''))
 for k in ['edition/README.original.md','edition/README_BUILD_AR.before-instruction-migration.md']:
  s=(ORIG/k).read_text()
  s,n=re.subn(r' at \x60[^\x60]+/openlogic-classical-tex-20261130\.lock\x60',' named ' + chr(96)+'openlogic-classical-tex-20261130.lock'+chr(96)+' in the system temporary directory',s)
  assert n==1
  install(k,s,'Refer to the shared historical lock by filename in the configured temporary directory.')
 k='source/sty/bussproofs-extra.sty'
 s=(ORIG/k).read_text()
 s,n=re.subn(r'(?m)^(%% Copyright \(C\) 2019 by Richard Zach)[^\n]*@[^\n]*$',r'\1',s)
 assert n==1
 install(k,s,'Remove the contact address in the copyright comment only. Preserve name, year, licence and all TeX commands.')
 dump(REC/'ASSET_REPAIRS.tsv','file before_sha256 after_sha256 reason',rows)
if __name__=='__main__':apply()
