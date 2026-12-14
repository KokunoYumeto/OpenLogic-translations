# SPDX-License-Identifier: MIT
"""Record the completed pass counts and an identity for the exact prefix consulted."""
from edits import *
from datetime import datetime,timezone
data=[]
for name in ('complete','debug'):
 raw=Path('psreaders',name,'console').read_bytes()
 text=raw.decode('utf8','replace')
 pages=re.findall(r'Output written on [^ ]+\.xdv \((\d+) pages',text)
 nums=re.findall(r"Run number (\d+) of rule 'xelatex'",text)
 current=re.findall(r'^\[(\d+)\]',text,re.M)
 counts=re.findall(r'Overfull \\[hv]box \(([0-9.]+)pt too',text)
 state='TeX' if "of rule 'xdvipdfmx'" not in text else 'PDF and links'
 if 'Latexmk: All targets' in text:state='built'
 if 'Errors, so I did not complete' in text:state='stopped'
 row=[name,datetime.now(timezone.utc).isoformat(timespec='seconds'),len(nums),','.join(pages),current[-1],state,max(map(float,counts),default=0),len(raw),hashlib.sha256(raw).hexdigest()]
 print(*row[:7])
 data.append(row)
dump(D/'BUILD_PROGRESS.tsv','target utc xelatex_passes_started completed_pass_page_counts latest_bracket state peak_observed_pt prefix_bytes console_prefix_sha256'.split(),data)
