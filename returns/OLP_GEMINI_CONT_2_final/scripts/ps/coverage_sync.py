# SPDX-License-Identifier: MIT
"""Recheck every build-source hash against the edition manifest without touching TeX files."""
import json,csv,shutil
from pathlib import Path
from edits import digest
W=Path('work/locale/ps')
with open('run/records/ps/BUILD_INPUTS.tsv','w') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['target','unit','file','expected_sha256','build_sha256'])
 for k in ['complete','debug']:
  d=Path('psreaders')/k/'locale/ps'
  for n in ['open-logic-coverage.sty','open-logic-coverage-map.tex']:assert digest(W/n)==digest(d/n)
  z=json.loads((W/'COVERAGE.json').read_text())
  assert len(z['units'])==722
  for r in z['units']:
   p=r['path'];h=digest(d/p)
   assert h==digest(W/p)==r['sha256']
   w.writerow([k,r['id'],p,r['sha256'],h])
  shutil.copyfile(W/'COVERAGE.json',d/'COVERAGE.json')
  print(k,'all content hashes and dispatch files match')
