# SPDX-License-Identifier: MIT
"""Load and independently verify a single declared working snapshot."""
from events import *
import zipfile,shutil,subprocess
ed=sys.argv[1]
order=['ps','ar','fa','ar-classical']
assert ed in order[2:]
previous=order[order.index(ed)-1]
assert 'c2-'+previous+'-commit' in old and obj(R/'releases'/previous/'DRYRUN_SUMMARY.json')['final']
base=Path('trees')/ed
meta=Path('depot')/ed
work=Path('work/locale')/ed
def checkzip(zpath):
 h=sha(zpath)
 assert any(r['sha256']==h and r['match']=='True' and r['name']==zpath.name for r in read(D/'INPUTS.tsv'))
 z=zipfile.ZipFile(zpath)
 assert len(z.namelist())==len(set(z.namelist()))
 assert all(not Path(n).is_absolute() and '..' not in Path(n).parts and '\\' not in n for n in z.namelist())
 return z
if not base.exists():
 with checkzip(Path('depot')/('OLP_GEMINI_CONT_'+ed+'_repo.zip')) as z:
  z.extractall(meta)
  shutil.move(meta/'repo',base)
rows=read(meta/'FILE_LIST.tsv')
inventory={x['path'][5:]:(int(x['bytes']),x['sha256']) for x in rows if x['path'].startswith('repo/')}
def verify(d):
 found={p.relative_to(d).as_posix():(p.stat().st_size,sha(p)) for p in d.rglob('*') if p.is_file() and '.git' not in p.relative_to(d).parts}
 assert found==inventory,(len(found),len(inventory),set(inventory)-set(found))
verify(base)
j=obj(meta/'REPO.json')
print(ed,len(inventory),j['head_commit'],j['branch'],j['working_tree_changes'],flush=True)
src=Path('src')
with checkzip(next(Path('upload').glob('OLP_GEMINI_CONT_'+ed+'_work*.zip')))as z:
 for name in z.namelist():
  if name.endswith('/'):continue
  if not name.startswith(ed+'/'):
   assert name in ['FILE_LIST.tsv','LEFT_OUT.tsv','README.md']
   z.extract(name,meta/'work')
   continue
  path=src/name
  if path.exists():
   assert sha(path)==hashlib.sha256(z.read(name)).hexdigest(),name
  else:z.extract(name,src)
 members=read(meta/'work/FILE_LIST.tsv')
 for r in members:
  q=src/r['path']
  assert (q.stat().st_size,sha(q))==(int(r['bytes']),r['sha256'])
 print(len(members),'work entries verified')
if not work.exists():shutil.copytree(base,work)
verify(work)
if not (work/'.git').exists():subprocess.run([sys.executable,'-B','run/scripts/localbase.py',ed],check=True)
git=lambda *args:subprocess.check_output(['git','-C',str(work),*args],text=True).strip()
assert not git('status','--porcelain') and not git('remote') and git('branch','--show-current')==j['branch']
assert len(git('ls-files').splitlines())==len(inventory)
d=D/ed
d.mkdir(parents=True,exist_ok=True)
write(d/'BASE.tsv','edition branch input_commit local_commit input_inventory_sha256 verified_paths supplied_changes',[[ed,j['branch'],j['head_commit'],git('rev-parse','HEAD'),sha(meta/'FILE_LIST.tsv'),len(inventory),j['working_tree_changes']]])
add('restore',ed,'verify ZIP and synthetic base',j['branch']+' '+j['head_commit'],'records/'+ed+'/BASE.tsv '+sha(d/'BASE.tsv'),f"Both copies of the {ed} snapshot match all {len(inventory):,} paths, lengths and hashes. The local root commit contains the ZIP working tree and has no remote.")
