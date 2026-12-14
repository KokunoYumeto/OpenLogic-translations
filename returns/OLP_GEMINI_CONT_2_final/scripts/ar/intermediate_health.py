# SPDX-License-Identifier: MIT
import fitz,sys,re,collections
from pathlib import Path
for v in sys.argv[1:]:
 p=Path(v);hits=[];nd=[];bad=[];starts=collections.Counter();lefts=[]
 with fitz.open(p) as doc:
  for i,pg in enumerate(doc,1):
   words=pg.get_text()
   c=pg.get_texttrace()
   for s in c:
    for q in s['chars']:
     if q[1]==0:nd.append((i,s['font'],q[0]))
     if not pg.rect.contains(fitz.Point(*q[2])):bad.append((i,s['font'],q[2]))
   if not words.strip() and not pg.get_images() and not pg.get_drawings():lefts.append(i)
   for m in re.finditer(r'\budf\b|-NoValue-|!!(?:[a-zA-Z]*\{|\w+\})|(?<!\w)![A-Z](?:\b|_\d)|\\(?:olimport|printtoken|ollabel|olref|begin\{|end\{)|\ufffd',words):
    hits.append((i,words[m.start()-12:m.end()+12]))
  print(p.name,len(doc),'empty',lefts,'missing',len(nd),nd[:3],'markers',len(hits),hits[:6],'outside',len(bad),bad[:3],flush=True)
