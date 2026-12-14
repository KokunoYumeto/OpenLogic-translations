# SPDX-License-Identifier: MIT
"""Save stable LuaLaTeX pass boundaries for preflight. Never use a partial copy as a final PDF."""
from pages import *
import time
def capture(t,n):
 p,b,d=pdfpaths(t)
 base=Path('ar_temp')/('proof'+str(n) if b.parent.name=='arproofs' else 'item'+str(n) if b.parent.name=='aritems' else 'tree'+str(n) if b.parent.name=='artrees' else 'pass'+str(n) if b.parent.name=='arbuilds' else ('final'+str(n) if b.parent.name=='arfinal' else 'fixed'+str(n)))/t
 base.mkdir(parents=True,exist_ok=True)
 assert not (base/p.name).exists()
 with (b/'console').open('rb') as f:
  count=0;started=False
  while True:
   raw=f.readline()
   if not raw:
    time.sleep(.06);continue
   if raw.startswith(b'Output written on '):
    count+=1
    if count<n:continue
    m=re.search(rb'\((\d+) pages?, (\d+) bytes',raw)
    pages,size=map(int,m.groups())
    q=base/p.name
    shutil.copyfile(p,q)
    assert q.stat().st_size==size,(size,q.stat().st_size)
    for ext in ('.log','.aux','.fls','.coverage.csv','.toc','.bbl'):
     a=p.with_suffix(ext)
     if a.exists():shutil.copyfile(a,base/a.name)
    with fitz.open(q) as doc:
     assert len(doc)==pages and not doc.is_repaired
    print(t,n,pages,digest(q),flush=True)
    return
   if b'Fatal error occurred' in raw or b'Latexmk: All targets' in raw:
    print(t,raw.decode(errors='replace')[:160]);return
if __name__=='__main__':capture(sys.argv[1],int(sys.argv[2]))
