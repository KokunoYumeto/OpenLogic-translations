# SPDX-License-Identifier: MIT
"""Read the additional Computer Modern extension faces directly from its CP09-pinned Debian archive."""
from build_record import *
import subprocess,tarfile,io,urllib.request
archives=Path('run/records/toolchain')
r,=[x for x in read(archives/'SOURCE_ARCHIVES.tsv')if x['archive']=='texlive-base_2024.20250309-1_all.deb']
v,=[x for x in read(Path('cp/records/toolchain/VERIFICATION.tsv'))if x['kind']=='archive'and x['name']==r['archive']]
assert r['sha256']==v['actual_sha256'] and r['source'].startswith('https://deb.debian.org/debian/')
f=Path('runtime/work/downloads-tex')/r['archive']
if not f.is_file():
 with urllib.request.urlopen(r['source'],timeout=45)as res:blob=res.read()
 assert hashlib.sha256(blob).hexdigest()==r['sha256']
 f.write_bytes(blob)
assert f.stat().st_size==int(r['bytes'])and sha(f)==r['sha256']
data=subprocess.run(['dpkg-deb','--fsys-tarfile',str(f)],check=True,capture_output=True)
rows=[]
with tarfile.open(mode='r:',fileobj=io.BytesIO(data.stdout))as tar:
 for item in tar:
  if not item.isfile() or not item.name.endswith('.pfb'):continue
  rel=str(Path(item.name))
  if not rel.startswith('usr/share/texlive/texmf-dist/fonts/type1/public/amsfonts/cmextra/cmex'):continue
  path=PIN/'texroot'/rel
  h=hashlib.sha256(tar.extractfile(item).read()).hexdigest()
  assert sha(path)==h
  rows.append([r['archive'],r['sha256'],'runtime/texroot/'+rel,h])
assert any(x[2].endswith('/cmex7.pfb')for x in rows)
dump(RECS/'CM_EXTENSION.tsv','archive cp09_archive_sha256 path member_sha256',sorted(rows))
print('CM extension, verified',len(rows),'faces')
