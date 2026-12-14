# SPDX-License-Identifier: MIT
from inputs import *
import json,shutil
d=home/'depot'
specs=json.loads((d/'SPLIT_MANIFEST.json').read_text())
for item in specs['files']:
 if sys.argv[1] not in item['name']:continue
 final=d/item['name']
 parts=[]
 with final.open('wb') as f:
  for part in item['parts']:
   p=d/part['name']
   with p.open('rb') as inp:
    assert (p.stat().st_size,sha(inp))==(part['bytes'],part['sha256'])
    inp.seek(0)
    shutil.copyfileobj(inp,f,2**20)
   with open(home/'run/records/INPUTS.tsv','a') as w:print(p.name,p.name,p.stat().st_size,part['sha256'],True,sep='\t',file=w)
   parts.append(p)
 check([final])
 for p in parts:p.unlink()
