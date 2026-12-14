# SPDX-License-Identifier: MIT
"""Register typed observations, one per line prefixed by the physical page number.
Use e.g. python run/scripts/ar/view_notes.py complete first 1 < notes
Use !finding or !fail before a note to withhold clearance.
"""
from pathlib import Path
import sys,re,json,hashlib,csv
from edits import D,read,dump,R
L=R/"releases/ar"
from inputs import digest
def observe(t,role,first):
 assert t in ('complete','complete_machrek','debug') and re.fullmatch('[a-z]+',role)
 d=L/'builds'/t
 path=D/'views'/t/(role+'.tsv')
 path.parent.mkdir(parents=True,exist_ok=True)
 pg={int(q['page']):q for q in read(d/'PAGE_HEALTH.tsv')}
 pdf=d/('open-logic-'+t.replace('_','-')+'-ar.pdf')
 sha=digest(pdf)
 assert sha==json.loads((d/'GATES.json').read_text())['pdf_sha256']
 old=read(path) if path.exists() else []
 rows=[];seen={r['observations'] for r in old}
 for line in sys.stdin:
  if not line.strip():continue
  i,msg=line.strip().split(maxsplit=1);i=int(i)
  assert i==first+len(rows) and i in pg and all(int(r['page'])!=i for r in old),i
  verdict='pass'
  if msg.startswith('!'):
   ver,msg=msg.split(maxsplit=1);verdict=ver[1:];assert verdict in ('finding','fail')
  assert msg not in seen and len(msg)>10 and '\t' not in msg
  seen.add(msg)
  im=digest(d/f'view/{i:04d}.png');assert pg[i]['image_sha256']==im
  rows.append(['ar',pdf.name,sha,i,im,msg,verdict])
 assert rows and all(o['pdf_sha256']==sha for o in old)
 dump(path,'edition pdf pdf_sha256 page image_sha256 observations verdict'.split(),[list(x.values()) for x in old]+rows)
 print(t,role,first,rows[-1][3],len(old)+len(rows))
if __name__=='__main__':observe(*sys.argv[1:3],int(sys.argv[3]))
