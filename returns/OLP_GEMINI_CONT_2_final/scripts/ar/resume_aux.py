# SPDX-License-Identifier: MIT
"""Resume Arabic LuaLaTeX from CP09's checked auxiliary files."""
import csv,json,hashlib,shutil
from pathlib import Path as P
from collections import Counter
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
z=P('run/records/ar/proof_tables')
assert sha(z/'INPUTS.tsv')==sha(P('cp/records/ar/proof_tables/INPUTS.tsv'))
for v in csv.DictReader((z.parent/'PRINTING.tsv').open(),delimiter='\t'):
 assert sha(P('work/locale/ar')/v['file'])==v['after_sha256']
r=list(csv.DictReader((z/'INPUTS.tsv').open(),delimiter='\t'))
assert Counter(x['target']for x in r)=={'complete':7,'complete_machrek':7,'debug':6}
for x in r:
 t=x['target'];s=z/t/x['auxiliary']
 assert x['native_seed_pdf_sha256']==json.loads((P('cp/records/superseded/ar-tables/builds')/t/'NATIVE.json').read_text())['sha256']
 assert int(x['bytes'])==s.stat().st_size and x['sha256']==sha(s)
 assert s.suffix in {'.aux','.toc','.bbl','.out','.pcr','.thm','.prb'}
 dest=P('ar_temp/passTrees')/t/s.name
 dest.parent.mkdir(parents=True,exist_ok=True)
 if not dest.exists():shutil.copyfile(s,dest)
 assert sha(dest)==x['sha256']
print('Verified and staged all 20 Arabic seeds.')
