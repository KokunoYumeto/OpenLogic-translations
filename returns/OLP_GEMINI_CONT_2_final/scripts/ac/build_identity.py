# SPDX-License-Identifier: MIT
"""Check the engine files against their release paths, with only three verified credit comments."""
from reader_common import *
from collections import Counter
paths_to_verify={'open-logic-build-layout-20261130.tex':[2],'open-logic-fixed-stems-20261130.tex':[2,190]}
def same(n,h):
 file=Path('work/locale/ar-classical')/n
 if sha(file)==h:return True
 assert n in paths_to_verify,n
 original=Path('trees/ar-classical')/n
 assert sha(original)==h
 old=original.read_bytes().splitlines(keepends=True)
 new=file.read_bytes().splitlines(keepends=True)
 assert [i for i,(x,y)in enumerate(zip(old,new,strict=True),1)if x!=y]==paths_to_verify[n]
 for i in paths_to_verify[n]:
  assert old[i-1].startswith(b'% AI-produced: ') and new[i-1].rstrip(b'\r\n')==b'% AI-produced: GPT-6 Astra (ChatGPT Pro mode).'
  assert new[i-1][-1:]==old[i-1][-1:]
 return True
EXCLUSIONS={'COVERAGE.json': ('17224e51d13b9ba43968535fb439d661808660d2bcc48da6908b176fa4184235', '04076cd3bf5a39a84d60eb45cae67e848388afdecac6c8b49faf8dc02761d161'), 'content/proof-theory/normalization/permutations.tex': ('4a85260c821fce1ee8be346bff78539e9314226fb2e3a7753f0133d1680ead2b', '61e0a04d5812f1c9419af6b0db2be1eca44cf8f1f99e74c989b3f8ea14d479f2')} 
def unused(t,n,h):
 if t in BOOKS or n not in EXCLUSIONS or sha(Path('work/locale/ar-classical')/n)==h:return False
 assert (h,sha(Path('work/locale/ar-classical')/n))==EXCLUSIONS[n]
 folder=R/'toolchain'
 for f in (folder/f'INPUT_BINDING_{t}.tsv',folder/f'FONT_EVIDENCE_{t}.tsv',folder/f'READER_UNITS_{t}.tsv'):
  if f.exists():assert n not in f.read_text()
 return True
def identity():
 rows=[];audit=[]
 for t in TARGETS:
  p,b,d=paths(t)
  path=d/'build-input.tsv' if (d/'build-input.tsv').exists()else b/'build-input.tsv'
  data={str(Path(n)):h for h,n in (l.split('  ',1)for l in path.read_text().splitlines())}
  for n,h in data.items():
   if unused(t,n,h):
    f=R/'toolchain'/f'INPUT_BINDING_{t}.tsv'
    assert sha(f)==load(d/'RECORDER.json')['input_binding_sha256']
    for trial in (b/'passes').iterdir():
     assert n not in (trial/p.with_suffix('.fls').name).read_text()
    audit.append([t,n,h,EXCLUSIONS[n][1],sha(f),len(list((b/'passes').iterdir())),0])
   else:assert same(n,h)
  if t not in BOOKS:
   old=load(b/'locale/ar-classical/COVERAGE.json')
   new=load(Path('work/locale/ar-classical/COVERAGE.json'))
   for row in old['units']:
    if old != new and row['path'] in EXCLUSIONS:
     assert row['id']=='OLP-0675' and row['sha256']==EXCLUSIONS[row['path']][0]
     row['sha256']=EXCLUSIONS[row['path']][1]
   assert old==new
  for n in paths_to_verify:
   original=data[n]
   after=sha(Path('work/locale/ar-classical')/n)
   rows.append([t,sha(path),len(data),n,original,after,','.join(map(str,paths_to_verify[n]))if original!=after else '',0])
 dump(R/'toolchain'/'STANDALONE_SCOPE.tsv','target file standalone_preflight_sha256 released_sha256 input_binding_sha256 passes_checked engine_reads',audit)
 dump(R/'toolchain'/'COMMENT_IDENTITY.tsv','target engine_input_sha256 files_checked path engine_sha256 release_sha256 replaced_full_line_comments other_differences',rows)
if __name__=='__main__':identity()
