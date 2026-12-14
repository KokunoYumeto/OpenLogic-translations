# SPDX-License-Identifier: MIT
"""Cross-check the parallel health scan against the serialized predecessor."""
import pages as z
from pathlib import Path
if __name__=='__main__':
 t='complete'
 p,b,d=z.paths(t,'fafinal')
 old=Path('run/records/superseded/fa-table/releases/fa/builds')/t
 new=Path('fa_temp/reader/pagechecks')
 new.mkdir(exist_ok=True)
 for f in ('NATIVE.json',p.with_suffix('.log').name,p.name,p.with_suffix('.olp-links.json.gz').name):
  if not(new/f).exists():(new/f).symlink_to((old/f).resolve())
 z.paths=lambda t:(p,b,new)
 if not(new/'GATES.json').exists():z.health(t)
 records=[]
 for f in ('PAGE_HEALTH.tsv','ASCII_UDF.tsv','POSITION_FLAGS.tsv','OUTLINE_FLAGS.tsv','SOURCE_URLS.tsv','GATES.json'):
  assert z.sha(old/f)==z.sha(new/f),f
  records.append([f,z.sha(old/f),z.sha(new/f),'match'])
 assert len(z.read(new/'PAGE_HEALTH.tsv'))==810
 z.dump(z.R/'toolchain'/'HEALTH_DISPATCH.tsv','file serial_sha256 parallel_sha256 comparison',records)
