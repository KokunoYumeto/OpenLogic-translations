# SPDX-License-Identifier: MIT
"""Bind the 120 written in_026 decisions to concrete English and Arabic passages. Refresh after source line changes."""
from eh_u import *
def review():
 result=[]; quotes=[]
 for row in (OUT/'U_notes.txt').read_text().splitlines():
  k,e,why=row.split(' ',2); i=int(k)
  f=tri[i]['file'];x,y=map(int,e.split('-'))
  a=max(1,en2ar(f,x,W)-1);b=min(len(readfile(W/f).splitlines()),en2ar(f,y,W)+1)
  en=get(i,EN,(x,y));ar=get(i,W,(a,b));assert en and ar
  check=why.startswith('! ') or i==94
  if check:
   if i==511:assert 'قبل إلحاق' not in ar
   elif i==94:assert ar.count(r'\Delta, !')==4
   else:
    ch,=[r for p in ['REPAIR_U','REPAIR_U2'] for r in read(OUT/(p+'.tsv')) if r['hunk']=='PROPAGATION '+str(i)]
    assert json.loads(ch['after']) in ar and json.loads(ch['before']) not in ar,(i,ar)
  decision='accepted English after repair' if check else 'accepted English'
  s=dict(row=i,file=f,english_lines=e,arabic_lines=f'{a}-{b}')
  result.append(dict(s,decision=decision,reason=why.removeprefix('! ')))
  quotes.append(dict(s,english=json.dumps(en,ensure_ascii=False),arabic=json.dumps(ar,ensure_ascii=False)))
 assert [s['row'] for s in result]==U and len(set(s['reason'] for s in result))==120
 write(OUT/'U_review.tsv',result)
 write(OUT/'U_passages.tsv',quotes)
 print(collections.Counter(x['decision'] for x in result))
if __name__=='__main__':review()
