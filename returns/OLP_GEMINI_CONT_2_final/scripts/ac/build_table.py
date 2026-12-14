# SPDX-License-Identifier: MIT
"""Read the eight columns by physical coordinates, then check the two conditionals independently."""
import collections,itertools,sys,re
from reader_common import *
OUT=R/'table_trials'
REL='content/many-valued-logic/three-valued-logics/lukasiewicz.tex'
def cells():
 txt=(Path('work/locale/ar-classical')/REL).read_text()
 txt=re.sub(r'\{\\OLId\{latin-ordinary\}\{([pq])\}\}',r'\1',txt)
 data=txt.split(r'\begin{tabular}{cc|cccccc}')
 assert len(data)==2
 block=data[1].split(r'\end{tabular}')[0]
 rows=[[k.strip() for k in z.split('&')]for z in block.splitlines()if '&'in z]
 assert len(rows)==10
 assert [v.removesuffix('\\\\ \\hline').strip()for v in rows[0]]==['$p$','$q$',r'$\lnot$','$p$',r'$\lif$',r'$\smash{(}p$',r'$\lif$',r'$q\smash{)}$']
 code={r'\True':'T',r'\Undef':'U',r'\False':'F'}
 values=[''.join(code[k.rstrip('\\ ')]for k in z)for z in rows[1:]]
 score='FUT'
 cond=lambda a,b:min(2,2-a+b)
 generated=[''.join(score[j] for j in (a,b,2-a,a,cond(2-a,cond(a,b)),a,cond(a,b),b)) for a,b in itertools.product((2,1,0),repeat=2)]
 assert values==generated
 return values
def extract(t,pdf,n=None,trial=False):
 first=False
 with fitz.open(pdf)as doc:
  wanted=[0x1ee0f,0x1ee10,172,0x1ee0f,8592,41,0x1ee0f,8592,0x1ee10,40]
  if n is None:
   matches=[]
   for i,page in enumerate(doc,1):
    if sum(s in ('T','F','U')for *_,s,b,l,w in page.get_text('words'))<70:continue
    for q in page.get_drawings():
     r=q['rect']
     if r.height>.02 or not 125<r.width<158:continue
     x=sorted([(a,c)for z in page.get_texttrace()for c,_,(a,b),bb in z['chars'] if r.x0<a<r.x1 and r.y0-9<b<r.y0],reverse=True)
     if [c for _,c in x]==wanted:matches.append(i)
   n,=matches
  p=doc[n-1];lines=collections.defaultdict(list)
  rule,=[v['rect']for v in p.get_drawings()if v['rect'].height<.02 and 125<v['rect'].width<158]
  for x in p.get_texttrace():
   for c,i,(a,b),bb in x['chars']:
    if rule.x0<a<rule.x1 and rule.y0-9<b<rule.y0+125:
     lines[round(b,1)].append((a,c))
  h=[k for k in sorted(lines)if k<rule.y0]
  assert len(h)==1
  tokens=sorted(lines[h[0]],reverse=True)
  body=[sorted(lines[k],reverse=True) for k in sorted(lines)if k>rule.y0][:9]
  assert len(body)==9 and all(len(r)==8 for r in body)
  header=[v[1] for v in tokens]
  assert header==wanted,header
  assert sorted(header)==sorted(wanted)
  expected=cells()
  readback=[''.join(chr(c) for x,c in row)for row in body]
  assert readback==expected
  for i,r in enumerate(body):
   for j,(a,c)in enumerate(r):
    assert abs(a-body[0][j][0])<2
  dest=(Path('ac_temp/grid') if trial else OUT/'release')/t;dest.mkdir(parents=True,exist_ok=True)
  clip=fitz.Rect(rule.x0-6,rule.y0-15,rule.x1+6,max(k for k in sorted(lines)if k>rule.y0 and len(lines[k])==8)+5)
  p.get_pixmap(clip=clip,dpi=240).save(dest/'TABLE.png')
  dump(dest/'VALUES.tsv','row physical_codepoints_hex expected_codepoints_hex positions_pt matches',[[i,' '.join(f'{ord(c):04X}'for c in got),' '.join(f'{ord(c):04X}' for c in exp),' '.join(f'{a:.2f}' for a,c in z),int(got==exp)]for i,(got,exp,z)in enumerate(zip(readback,expected,body,strict=True),1)])
  save(dest/'TEST.json',dict(edition='ar-classical',reading_order='right to left',job=t,pdf_sha256=sha(pdf),page=n,source=REL,source_sha256=sha(Path('work/locale/ar-classical')/REL),expected_header_hex=[f'{v:04X}' for v in wanted],header_hex=[f'{v:04X}'for v in header],header_x_pt=[round(x,3)for x,c in tokens],numeric_source_check=True,physical_header_matches=header==wanted,physical_rows_match=readback==expected,values_sha256=sha(dest/'VALUES.tsv'),crop_sha256=sha(dest/'TABLE.png')))
  print(t,n,header==wanted,readback==expected)
if __name__=='__main__':
 for t in sys.argv[1:] or BOOKS:
  p,b,d=paths(t)
  g=load(d/'GATES.json')
  assert sha(d/p.name)==g['pdf_sha256']
  extract(t,d/p.name)
