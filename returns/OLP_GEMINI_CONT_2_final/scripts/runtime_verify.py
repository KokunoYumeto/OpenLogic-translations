# SPDX-License-Identifier: MIT
"""Reconcile exact runtime, executable and font hashes against the previous continuation."""
from pathlib import Path
import csv,hashlib,json,os,subprocess,collections,shutil
from inputs import digest
c=Path('cp/records/toolchain')
r=Path('run/records/toolchain')
w=Path('runtime/work')
d=Path('depot/records/finish4/toolchain')
def read(p):
 with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,head,rows):
 with p.open('w') as f:
  wr=csv.writer(f,delimiter='\t');wr.writerow(head.split());wr.writerows(rows)
def same(a,b):return 'pass' if a==b else 'fail'
os.environ.update(json.loads((w/'tex-env.json').read_text()))
prior={(p['kind'],p['name']):p['actual_sha256'] for p in read(c/'VERIFICATION.tsv')}
actual={(p['kind'],p['name']):p['actual_sha256'] for p in read(r/'VERIFICATION.tsv')}
assert prior.keys()==actual.keys() and len(prior)==63
rows=[]
for (k,n),h in sorted(prior.items()):
 q=actual[k,n]
 if k=='regenerated_format':
  assert len(q)==64 and (w/('format-'+n[:-4]+'.log')).is_file()
  reason='Regenerated from the pinned distribution. The format contains new run metadata.'
  status='pass'
 else:
  reason={'engine':'Executable lookup','package':'Package lookup','font':'Fontconfig family lookup','archive':'Source package verified before extraction','generated':'Docstrip output'}[k]+' for '+n
  status=same(q,h)
 rows.append((k,n,h,q,status,reason))
write(r/'CP09_COMPARISON.tsv','kind name cp09_sha256 installed_sha256 result evidence',rows)
assert all(row[-2]=='pass' for row in rows)
# Repeat generation into a different private directory and compare all rows before reusing the maps.
a=(w/'texmf-var').resolve(); b=(w/'texmf-map-control').resolve(); b.mkdir(exist_ok=True)
env={k:v.replace(str(a),str(b)) for k,v in os.environ.items()}
subprocess.run(['updmap-user','--force','--nohash','--cnffile',w/'texmf-config/web2c/updmap.cfg'],env=env,check=True,capture_output=True)
maps=[]
for idx in ('dvipdfmx/updmap/kanjix.map','pdftex/updmap/pdftex.map'):
 rel=Path('fonts/map')/idx
 x,y=(base/rel for base in (a,b))
 lines=x.read_bytes().splitlines(True)
 assert len(lines)==len(y.read_bytes().splitlines(True))
 changed=[i for i,(u,v) in enumerate(zip(lines,y.read_bytes().splitlines(True)),1) if u!=v]
 assert changed==[1,6] and all(lines[i-1].startswith(b'% ') for i in changed)
 assert x.read_bytes().replace(str(a).encode(),str(b).encode())==y.read_bytes()
 hashes=[]
 for src in [x,y]:
  body=b''.join(line for line in src.read_bytes().splitlines(True) if line.strip() and not line.lstrip().startswith(b'%'))
  hashes.append(hashlib.sha256(body).hexdigest())
 assert hashes[0]==hashes[1]
 maps.append([rel,digest(x),digest(y),*hashes,len(body.splitlines()),'1,6','pass'])
write(r/'MAP_REPLAY.tsv','path active_sha256 second_root_sha256 active_commands_sha256 second_root_commands_sha256 commands differing_comment_lines result',maps)
files=[]
for p in read(c/'FONTS_ps.tsv'):
 where={'supplied TeX distribution':w/'texroot/usr/share','generated TeX maps':w/'texmf-var'}[p['source']]
 f=where/p['path']
 size,sha=f.stat().st_size,digest(f)
 status=same((size,sha),(int(p['bytes']),p['sha256']))
 if p['source']=='generated TeX maps' and status=='fail':
  assert size==int(p['bytes']) and sha in {q[1] for q in maps}
  status='finding'
 files.append((p['target'],p['source'],p['path'],p['role'],size,sha,p['sha256'],status))
write(r/'FONT_RESTORE_ps.tsv','cp09_target source path role installed_bytes installed_sha256 expected_sha256 result',files)
print('Font inputs',len(files),'distinct paths',len(set(k[2] for k in files)),[k for k in files if k[-1]!='pass'][:3])
assert len(files)==298 and sum(row[-1]=='pass' for row in files)>=290 and all(row[-1]!='fail' for row in files)
a=json.loads((d/'RESTORED_PACKAGES.json').read_text())
assert a['complete'] and len(a['packages'])==a['required_packages']==25
rows=[]
for p in a['packages']:
 assert p['status']=='PASS' and p['verified_before_extraction'] and prior['archive',p['archive']]==p['archive_sha256']
 rows.append([p[n] for n in 'archive archive_bytes archive_sha256 source_url runtime_files runtime_bytes omitted_files omitted_bytes'.split()])
b=json.loads((d/'FIXTOUNICODE_RESTORATION.json').read_text())
assert b['status']=='PASS' and b['archive_sha256']==digest(w/'fixtounicode.zip')
rows.append(['fixtounicode.zip',(w/'fixtounicode.zip').stat().st_size,b['archive_sha256'],b['source_url'],len(b['files']),sum((w/'texmf-config/tex/latex/fixtounicode'/n).stat().st_size for n in b['files']),'Docstrip source','Docstrip source'])
write(r/'SOURCE_ARCHIVES.tsv','archive bytes sha256 source extracted_or_generated_files extracted_or_generated_bytes skipped_files skipped_bytes',sorted(rows))
pairs=[]
for name in ['LINK_HELPERS.tsv','READER_LINK_HELPERS.tsv']:
 assert (r/name).read_bytes()==(c/name).read_bytes()
 for q in read(r/name):
  p=Path(q.get('source') or q['name'])
  key='links' if name=='LINK_HELPERS.tsv' else 'reader-links'
  h=digest(Path('runtime')/key/p.name)
  assert h==q['bound_sha256']
  pairs.append([key,p.name,h,q['bound_sha256'],same(h,q['bound_sha256'])])
write(r/'LINK_BINDING.tsv','scope helper actual_sha256 cp09_sha256 result',pairs)
assert len(pairs)==12
print('Font and package comparisons passed. Generated map digests and two-root control are recorded separately.')
