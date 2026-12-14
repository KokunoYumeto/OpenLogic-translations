# SPDX-License-Identifier: MIT
"""Stream each numbered volume into a clean verification directory, then audit all stages and the current overlay."""
from pathlib import Path
import sys,tempfile,subprocess,zipfile,shutil,os,hashlib
from restore_c2 import restore,sha,path,rows
from check_distribution import check
def verify(label,active):
 subprocess.run(['bash','run/scripts/resources.sh','Full restoration and release audit of '+label],check=True)
 volumes=sorted(Path('deliveries',label).glob('*.zip'))
 assert volumes
 with tempfile.TemporaryDirectory(prefix='restore-',dir='runtime')as tmp:
  root=Path(tmp)/'run'
  for v in volumes:
   assert v.stat().st_size<=95*1024**2
   with zipfile.ZipFile(v)as z:
    for item in z.infolist():
     out=path(root,item.filename)
     assert not out.exists()
     out.parent.mkdir(parents=True,exist_ok=True)
     # After verifying every byte in the compressed volume, reuse identical
     # immutable media locally. A new workspace expands them from the volume.
     ref=path(Path('run'),item.filename)
     if ref.suffix.lower() in ('.zip','.png','.pdf','.jpg','.otf','.ttf')and ref.is_file() and ref.stat().st_size==item.file_size:
      with z.open(item)as i:
       test=hashlib.file_digest(i,'sha256').hexdigest()
      if sha(ref)==test:
       os.link(ref,out)
       continue
     with z.open(item)as i,out.open('xb')as o:shutil.copyfileobj(i,o,1048576)
  restore(root,Path('cp'))
  for p in sorted((root/'releases').glob('*/DRYRUN_SUMMARY.json')):check(root,p.parent.name)
  if active:
   q=root/'releases'/active
   subprocess.run([sys.executable,'-B','cp/scripts/restore_candidate.py',str(Path('trees')/active),str(q),str(Path(tmp)/'candidate')],check=True)
  print('Restored',label,len(volumes),'parts',sha(root/'FILE_LIST.tsv'))
if __name__=='__main__':verify(sys.argv[1],sys.argv[2]if len(sys.argv)>2 else '')
