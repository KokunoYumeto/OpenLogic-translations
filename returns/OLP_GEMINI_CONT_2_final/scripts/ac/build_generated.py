# SPDX-License-Identifier: MIT
"""Bind the two generated coverage files and preserve their pre-generation manifest."""
from build_check import *
def generated(t):
 p,b,d=paths(t)
 raw=b/'build-input.tsv'
 previous=b/'pre-generation.tsv'
 source=previous if previous.exists() else raw
 coverage=b/'coverage-input.sha256'
 data=manifest(source)
 update=manifest(coverage)
 assert set(update)=={'COVERAGE.json','open-logic-coverage.sty','open-logic-coverage-map.tex'}
 different={n for n in update if data[n]!=update[n]}
 assert different=={'COVERAGE.json','open-logic-coverage-map.tex'}
 loc=b/'locale/ar-classical'
 for name,h in data.items():
  actual=update.get(name,h)
  assert sha(loc/name)==actual,name
 if not previous.exists():shutil.copyfile(raw,previous)
 new=''.join(update.get(str(Path(n)),h)+'  '+n+'\n' for h,n in (line.split('  ',1)for line in previous.read_text().splitlines()))
 raw.write_text(new)
 assert manifest(raw)==data|update
 dest=RECS/'PRE_GENERATION.tsv'
 if dest.exists():assert sha(dest)==sha(previous)
 else:shutil.copyfile(previous,dest)
 return [t,sha(previous),sha(coverage),sha(raw),len(data),'; '.join(sorted(different))]
if __name__=='__main__':
 out=[generated(t)for t in TARGETS]
 assert len({tuple(v[1:])for v in out})==1
 dump(RECS/'GENERATED.tsv','target pre_generation_sha256 regenerated_coverage_sha256 engine_input_sha256 source_files generated_changes',out)
 print(*out,sep='\n')
