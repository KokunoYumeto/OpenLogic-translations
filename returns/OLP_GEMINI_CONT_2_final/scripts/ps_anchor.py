# SPDX-License-Identifier: MIT
"""Bind historic hunk locations to the corrected book driver bytes."""
from pathlib import Path
import csv,hashlib
def sha(data):return hashlib.sha256(data).hexdigest()
def read(p):
 with p.open(newline='') as inp:return list(csv.DictReader(inp,delimiter='\t'))
def write(p,rows):
 with p.open('w',newline='') as out:
  w=csv.DictWriter(out,fieldnames=rows[0],delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
d=Path('records/ps/hunks')
changes={}
fg=Path('cp/scripts/ps/linked-ps.tex').read_bytes()
hook=Path('run/scripts/ps/modal-clearance.tex').read_bytes()
if hook in Path('work/locale/ps/open-logic-complete.tex').read_bytes():fg=hook+fg
for t in ['complete','debug']:
 n=f'open-logic-{t}.tex'
 a=(Path('cp/records/superseded/ps-pairs/repo')/n).read_bytes()
 b=(Path('work/locale/ps')/n).read_bytes()
 marker=rb'\begin{document}'
 assert a.count(marker)==1 and b==a.replace(marker,fg+marker)
 changes[n]=(a,b,a[:a.index(marker)].count(b'\n')+1)
proof=[]
for table in [Path('ENGLISH_HUNKS_ps.tsv'),d/'CUMULATIVE.tsv',d/'PASSAGE_FILES.tsv']:
 rows=read('cp'/table)
 for r in rows:
  n=r['edition_file']
  if n not in changes:continue
  a,b,start=changes[n]
  if 'edition_SHA256' in r:
   assert sha(a)==r['edition_SHA256']
   r['edition_SHA256']=sha(b)
   continue
  span=r['edition_lines']
  lo,*rest=[int(x) for x in span.split('-')]
  hi=rest[0] if rest else lo
  assert hi<start or lo>=start
  shift=fg.count(b'\n') if lo>=start else 0
  before=a.splitlines()[lo-1:hi]
  after=b.splitlines()[lo-1+shift:hi+shift]
  assert before==after and len(before)==hi-lo+1
  r['edition_lines']='-'.join(str(int(x)+shift) for x in span.split('-'))
  proof.append(dict(table=table.name,id=r['id'],driver=n,prior_file_sha256=sha(a),release_file_sha256=sha(b),prior_lines=span,release_lines=r['edition_lines'],span_sha256=sha(b'\n'.join(after)),result='pass',reason=r['reason']))
 write('run'/table,rows)
assert len(proof)==12
write('run'/d/'DRIVER_BINDING.tsv',proof)
