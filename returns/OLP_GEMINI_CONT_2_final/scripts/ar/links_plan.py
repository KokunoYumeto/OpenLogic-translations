# SPDX-License-Identifier: MIT
"""Diagnostic geometric projection only. Arguments are native PDF, report, optional maximum zero-based page index."""
import sys,time,json
from links_geometry import *
s=time.time(); c=collections.Counter(); pp=[]
doc=F.open(sys.argv[1])
for j,p in enumerate(doc):
 try:k,b,t=page_plan(p)
 except Exception as e:
  if j<90:raise
  pp.append([j+1,'ERROR',repr(e)[:250]]);continue
 pp+=b;c.update(t)
 if j%100==0:print(j,round(time.time()-s),len(pp),c,flush=True)
 if len(sys.argv)>3 and j>=int(sys.argv[3]):break
print(len(pp),collections.Counter(x[1] for x in pp),c)
Path(sys.argv[2]).write_text(json.dumps(pp,ensure_ascii=False))
