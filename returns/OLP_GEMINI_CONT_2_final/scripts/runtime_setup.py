# SPDX-License-Identifier: MIT
"""Adapt the pinned restoration to the new output tree, preserving the CP09 configuration and link checks."""
from pathlib import Path
import zipfile,subprocess,sys,shutil,hashlib
d=Path("depot")
out=Path("run/records/toolchain")
out.mkdir(exist_ok=True,parents=True)
Path("runtime").mkdir(exist_ok=True)
files=['records/APT_ARCHIVES.tsv','records/configure_local_tex.py','records/finish3/runtime_zref/restore_fixtounicode.py']
with zipfile.ZipFile(next(d.glob('OLP_WHOLE_FINISH_4_ATTACHMENTS.zip'))) as z:
 for f in files:
  p=d/f;p.parent.mkdir(exist_ok=True,parents=True)
  with p.open('wb') as w,z.open('OLP_WHOLE_FINISH_3_checkpoint_41/'+f) as r:shutil.copyfileobj(r,w,2**20)
for arc,ns in [('4_checkpoint_13',['records/finish4/toolchain/restore_runtime.py','records/finish4/toolchain/restore_fixtounicode.py']),('8_checkpoint_26_part1',['records/finish8/toolchain/'+p+'.json' for p in ('RUNTIME_READY','FIXTOUNICODE_RESTORATION','RESTORED_PACKAGES')])]:
 with zipfile.ZipFile(d/f'OLP_WHOLE_FINISH_{arc}.zip') as z:
  for f in ns:z.extract(f,d)
 files+=ns
with open(out/'SOURCES.tsv','w') as f:
 print('archive','member','bytes','sha256',sep='\t',file=f)
 for p in files:
  n='8_checkpoint_26_part1' if 'finish8/' in p else '4_checkpoint_13' if 'finish4/' in p else '4_ATTACHMENTS'
  with (d/p).open('rb') as r:print(f'OLP_WHOLE_FINISH_{n}.zip',('OLP_WHOLE_FINISH_3_checkpoint_41/' if n=='4_ATTACHMENTS' else '')+p,(d/p).stat().st_size,hashlib.file_digest(r,'sha256').hexdigest(),sep='\t',file=f)
p=Path('cp/scripts/setup_runtime.py')
code=p.read_text().replace('run/scripts/measure.sh','run/scripts/resources.sh').replace('run/scripts/','cp/scripts/').replace('cp/scripts/resources.sh','run/scripts/resources.sh')
if '--configure-only' in sys.argv:code=code.replace("'--skip-configure'","'--skip-configure','--configure-only'")
exec(compile(code,str(p),'exec'),{'__name__':'__main__','__file__':str(p)})
subprocess.run([sys.executable,'cp/scripts/reader_links.py'],check=True)
for n in ['LINK_HELPERS.tsv','READER_LINK_HELPERS.tsv']:
 assert (out/n).read_bytes()==(Path('cp/records/toolchain')/n).read_bytes(),n
print("Link helper bytes match CP09.")
