# SPDX-License-Identifier: MIT
"""Record the completed pass counts and an identity for the exact prefix consulted."""
from edits import *
from pages import pdfpaths
from datetime import datetime,timezone
data=[]
for name in ('complete','complete_machrek','debug'):
 p,base,d=pdfpaths(name)
 raw=((Path('ar_temp/shell/debug/console-session') if base.parent.name=='arbuilds' and name=='debug' and Path('ar_temp/shell/debug/console-session').exists() else base/'console')).read_bytes()
 text=raw.decode('utf8','replace')
 pages=re.findall(r'Output written on [^ ]+\.pdf \((\d+) pages',text)
 nums=re.findall(r"Run number (\d+) of rule 'lualatex'",text)
 current=re.findall(r'^\[(\d+)\]',text,re.M)
 counts=re.findall(r'Overfull \\[hv]box \(([0-9.]+)pt too',text)
 state='TeX'
 if 'Latexmk: All targets' in text:state='built'
 if base.parent.name=='arprint' or 'Errors, so I did not complete' in text:state='stopped'
 row=[str(base),datetime.now(timezone.utc).isoformat(timespec='seconds'),len(nums),','.join(pages),current[-1] if current else '',state,max(map(float,counts),default=0),len(raw),hashlib.sha256(raw).hexdigest()]
 print(*row[:7])
 data.append(row)
dest=D/'BUILD_PROGRESS.tsv'
if dest.exists():data=[list(r.values()) for r in read(dest)]+data
dump(dest,'target utc lualatex_passes_started completed_pass_page_counts latest_bracket state peak_observed_pt prefix_bytes console_prefix_sha256'.split(),data)
