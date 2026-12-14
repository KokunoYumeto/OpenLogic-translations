# SPDX-License-Identifier: MIT
"""Attach the reviewed proof observations from stdin in log order. Each line begins with the physical page and a space."""
import csv,re,pathlib,hashlib,json,sys
from pathlib import Path
t=sys.argv[1]
d=Path('run/releases/ar/builds')/t
g=json.loads((d/'GATES.json').read_text())
pages={int(q['page']):q for q in csv.DictReader((d/'PAGE_HEALTH.tsv').open(),delimiter='\t')}
log=(d/('open-logic-'+t.replace('_','-')+'-ar.log')).read_text().splitlines()
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert digest(d/g['pdf'])==g['pdf_sha256']
warnings=[i for i,r in enumerate(log,1) if r.startswith('Package prooftrees Warning: Merging conflicting justifications for line ')]
rows=[]
for i,s in zip(warnings,sys.stdin.read().strip().splitlines(),strict=True):
 pg,obs=s.split(' ',1);n=int(pg)
 assert pages[n]['image_sha256']==digest(d/'view'/(f'{n:04d}.png'))
 line=re.search(r'line (\d+)!.*?on input line (\d+)',log[i-1])
 rows.append((t,g['pdf_sha256'],i,line[2],line[1],n,pages[n]['image_sha256'],obs,'pass'))
assert len(rows)==len(warnings)
with (Path('run/records/ar')/('PROOFTREES_'+t+'.tsv')).open('w') as f:
 w=csv.writer(f,delimiter='\t'); w.writerow('target pdf_sha256 log_line tex_input_line proof_line physical_page image_sha256 observations verdict'.split());w.writerows(rows)
print(len(rows))
