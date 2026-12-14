# SPDX-License-Identifier: MIT
"""Check the six size-command warnings per book against the three arrays actually printed."""
from reader_common import *
RECS=R/'toolchain'
REL='content/sets-functions-relations/size-of-sets/pairing-alt.tex'
SOURCE=Path('work/locale/fa')/REL
def inspect(t,d,units):
 p=paths(t)[0]
 g=load(d/'GATES.json')
 log=d/p.with_suffix('.log').name
 assert g['saved_log_sha256']==sha(log)
 assert g['pdf_sha256']==sha(d/p.name)
 unit,=[r for r in read(units/f'READER_UNITS_{t}.tsv')if r['path']==REL]
 assert unit['edition_sha256']==sha(SOURCE)
 warnings=[]
 for line in log.read_text().splitlines():
  for src in re.findall(r'\(\./(content/[^() ]*?\.tex)\b',line):active=src
  m=re.search(r'LaTeX Font Warning: Command \\small invalid in math mode on input line (\d+)',line)
  if m:
   assert active==REL
   warnings.append(int(m[1]))
 assert warnings==[31,31,40,40,49,49]
 n,top,gap={'complete':(50,496.85,65.06),'debug':(44,432.09,62.41)}[t]
 source=SOURCE.read_text().splitlines()
 rows=[]
 with fitz.open(d/p.name)as doc:
  page=doc[n-1]
  words=sorted((x,u,y,s)for x,y,u,_,s,*_ in page.get_text('words')if s!='.')
  for i,(first,last)in enumerate([(26,31),(34,40),(43,49)]):
   assert source[first-1].strip()==r'\[\small' and source[last-1].strip()==r'\]'
   headers=[((x+u)/2,int(s))for x,u,y,s in words if abs(y-top-i*gap)<1]
   assert [e for _,e in headers]==list(range(1,11))
   body=[(x,u,s)for x,u,y,s in words if abs(y-top-i*gap-22)<1]
   assert len(body)==2*[5,8,10][i]
   printed={}
   for (x,b,l),(a,u,r) in zip(body[::2],body[1::2],strict=True):
    center=(x+u)/2
    assert b<a
    m=re.fullmatch(r'\u27e8(\d),(\d)\u27e9',l+r)
    digit,=[k for v,k in headers if abs(v-center)<.05]
    aa,bb=map(int,m.groups())
    assert 2**aa*(2*bb+1)==digit and digit not in printed
    printed[digit]=(aa,bb,center)
   columns=' '.join(source[first+2:last-2]).split('&')
   assert len(columns)==11
   for k,((x,num),col)in enumerate(zip(headers,columns[:10],strict=True),1):
    m=re.fullmatch(r'\\tuple\{(\d),(\d)\}',col.strip())
    assert num==k and bool(m)==(k in printed)
    if m:assert tuple(map(int,m.groups()))==printed[k][:2]
    else:assert not col.strip()
    rows.append([t,g['pdf_sha256'],n,unit['unit'],unit['edition_sha256'],first,last,k,
       round(x,3),int(k in printed),round(printed[k][2],3)if m else '',
       round(abs(printed[k][2]-x),4)if m else ''])
 print(t,n,'three ascending ten-column headers and',sum(r[9]for r in rows),'printed pairs with matching centers')
 return rows
if __name__=='__main__':
 assert __debug__
 rows=[]
 for t in BOOKS:rows.extend(inspect(t,paths(t)[2],RECS))
 dump(RECS/'FONT_ARRAYS.tsv','target pdf_sha256 page unit source_sha256 start_line warning_line column header_center_bp occupied pair_center_bp center_offset_bp',rows)
