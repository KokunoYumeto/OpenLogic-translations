# SPDX-License-Identifier: MIT
"""Read the eight columns by physical coordinates, then check the two conditionals independently."""
import collections,itertools,sys,re
from reader_common import *
OUT=R/'table_trials'
REL='content/many-valued-logic/three-valued-logics/lukasiewicz.tex'
def cells():
 txt=(Path('work/locale/fa')/REL).read_text()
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
def extract(folder,t,n,first,trial=False):
 pdf=folder/f'open-logic-{t}-fa.pdf'
 with fitz.open(pdf)as doc:
  p=doc[n-1];lines=collections.defaultdict(list)
  rule,=[v['rect']for v in p.get_drawings()if v['rect'].height<.02 and 125<v['rect'].width<145]
  for x in p.get_texttrace():
   for c,i,(a,b),bb in x['chars']:
    if rule.x0<a<rule.x1 and rule.y0-9<b<rule.y0+125:
     lines[round(b,1)].append((a,c))
  wanted=[112,113,172,112,8594,40,112,8594,113,41]
  h=[k for k in sorted(lines)if k<rule.y0]
  assert len(h)==1
  tokens=sorted(lines[h[0]])
  body=[sorted(lines[k]) for k in sorted(lines)if k>rule.y0][:9]
  assert len(body)==9 and all(len(r)==8 for r in body)
  header=[v[1] for v in tokens]
  assert (header==wanted)==(not first),header
  assert sorted(header)==sorted(wanted)
  expected=cells()
  readback=[''.join(chr(c) for x,c in row)for row in body]
  assert (readback==expected)==(not first)
  if first:assert [r[::-1] for r in readback]==expected
  for i,r in enumerate(body):
   for j,(a,c)in enumerate(r):
    assert abs(a-body[0][j][0])<2
  dest=OUT/('proof'if trial else 'control'if first else 'release')/t;dest.mkdir(parents=True,exist_ok=True)
  clip=fitz.Rect(rule.x0-6,rule.y0-15,rule.x1+6,max(k for k in sorted(lines)if k>rule.y0 and len(lines[k])==8)+5)
  p.get_pixmap(clip=clip,dpi=240).save(dest/'TABLE.png')
  dump(dest/'VALUES.tsv','row physical_codepoints_hex expected_codepoints_hex positions_pt matches',[[i,' '.join(f'{ord(c):04X}'for c in got),' '.join(f'{ord(c):04X}' for c in exp),' '.join(f'{a:.2f}' for a,c in z),int(got==exp)]for i,(got,exp,z)in enumerate(zip(readback,expected,body,strict=True),1)])
  save(dest/'TEST.json',dict(edition='fa',job=t,pdf_sha256=sha(pdf),page=n,source=REL,source_sha256=sha(Path('work/locale/fa')/REL),expected_header_hex=[f'{v:04X}' for v in wanted],header_hex=[f'{v:04X}'for v in header],header_x_pt=[round(x,3)for x,c in tokens],numeric_source_check=True,physical_header_matches=header==wanted,physical_rows_match=readback==expected,values_sha256=sha(dest/'VALUES.tsv'),crop_sha256=sha(dest/'TABLE.png')))
  print(t,n,header==wanted,readback==expected)
if __name__=='__main__':
 first=sys.argv[1]=='control'
 for t,n in [('complete',470),('debug',443)]:
  folder=L/'builds'/t
  prior=Path('run/records/superseded/fa-table/releases/fa/builds')/t
  if first and (prior/f'open-logic-{t}-fa.pdf').exists():folder=prior
  trial=sys.argv[1]=='proof'
  if len(sys.argv)>2 and t not in sys.argv[2:]:continue
  if trial:folder=Path('fatables')/t/'passes/1'
  extract(folder,t,n,first,trial)
