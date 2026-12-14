# SPDX-License-Identifier: MIT
"""Check the three size-command warnings per book against the three arrays actually printed."""
from reader_common import *
RECS=R/'toolchain'
REL='content/sets-functions-relations/size-of-sets/pairing-alt.tex'
SOURCE=Path('work/locale/ar-classical')/REL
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
 assert warnings==[20,28,37]
 rows=arrays(t,d/p.name,unit)
 print(t,'three ten-column headers numbered from the right and',sum(r[9] for r in rows),'printed pairs with matching centers')
 return rows
def arrays(t,proof,unit):
 source=SOURCE.read_text().splitlines()
 rows=[]
 a=sha(proof)
 with fitz.open(proof)as doc:
  blocks=[]
  for page in doc.pages(14,68):
   for s in page.get_texttrace():
    if ''.join(chr(c[0])for c in s['chars'])=='١٢٣٤٥٦٧٨٩١٠':
     blocks.append((page.number,round(s['chars'][0][2][1],1)))
  assert len(blocks)==6
  assert blocks[::2]==blocks[1::2]
  for i,((first,last),(idx,top))in enumerate(zip([(20,25),(28,34),(37,43)],blocks[::2],strict=True)):
   page=doc[idx]
   words=sorted(((x,u,y,s)for x,y,u,_,s,*_ in page.get_text('words')if s!='.'),reverse=True)
   assert source[first-1].strip()==r'\[\small' and source[last-1].strip()==r'\]'
   headers=[((x+u)/2,int(s[::-1]))for x,u,y,s in words if abs(y-top+6.7)<1]
   assert [e for _,e in headers]==list(range(1,11))
   body=[(x,u,s)for x,u,y,s in words if abs(y-top-15.5)<1.5]
   assert len(body)==5*[5,8,10][i],(body,idx,top)
   printed={}
   for j in range(0,len(body),5):
    group=body[j:j+5]
    center=(group[0][1]+group[-1][0])/2
    m=re.fullmatch(r'\u27e9(\d),(\d)\u27e8',''.join(x[2]for x in group))
    digit,=[k for v,k in headers if abs(v-center)<.05]
    aa,bb=map(int,m.groups())
    assert 2**aa*(2*bb+1)==digit and digit not in printed
    printed[digit]=(aa,bb,center)
   columns=re.sub(r'\{\\OLMathNumeral\{(\d)\}\}',r'\1',' '.join(source[first+2:last-2])).split('&')
   assert len(columns)==11
   for k,((x,num),col)in enumerate(zip(headers,columns[:10],strict=True),1):
    m=re.fullmatch(r'\\tuple\{(\d),(\d)\}',col.strip())
    assert num==k and bool(m)==(k in printed)
    if m:assert tuple(map(int,m.groups()))==printed[k][:2]
    else:assert not col.strip()
    rows.append([t,a,idx+1,unit['unit'],unit['edition_sha256'],first,last,k,
       round(x,3),int(k in printed),round(printed[k][2],3)if m else '',
       round(abs(printed[k][2]-x),4)if m else ''])
 return rows
if __name__=='__main__':
 assert __debug__
 rows=[]
 for t in BOOKS:rows.extend(inspect(t,paths(t)[2],RECS))
 dump(RECS/'FONT_ARRAYS.tsv','target pdf_sha256 page unit source_sha256 start_line warning_line column header_center_bp occupied pair_center_bp center_offset_bp',rows)
