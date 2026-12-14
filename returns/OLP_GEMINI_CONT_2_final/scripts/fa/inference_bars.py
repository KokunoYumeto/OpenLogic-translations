# SPDX-License-Identifier: MIT
"""Scan all thin horizontal strokes with nearby mathematical baselines.
The check is deliberately wider than the inference bars and includes aligned
grids and truth tables. For each side, take the longest same-baseline sequence
and detect a return by more than 2.5 points between consecutive paint boxes.
Horizontal gaps over 11 points count separated mathematical groups. Exclude
page-width lines, Persian prose and short rules including the sides of QEDs.
Use the direct page views to verify all pages with a reverse grid hit.
"""
from reader_common import *
import collections
def groups(doc):
 for p in doc:
  bars=[r for r in p.get_drawings()if r['type']=='s'and r['rect'].height<.03 and 14<=r['rect'].width<=458 and .33<r['width']<.43]
  if not bars:continue
  glyph=[(r['seqno'],chr(c[0]),*c[2],c[3][2],r['font'])for r in p.get_texttrace()for c in r['chars']]
  for r in bars:
   i=r['seqno'];a,b,c,_=r['rect']
   upper=[v for v in glyph if v[0]<i and 2.5<b-v[3]<9 and a<v[2]<c]
   lower=[v for v in glyph if v[0]>i and 4<v[3]-b<13 and a<v[2]<c]
   if not upper or not lower:continue
   if any('Scheherazade'in z[5]for z in upper+lower):continue
   def describe(lst):
    blocks=collections.defaultdict(list)
    for j in lst:blocks[round(j[3],1)].append(j)
    main=max(blocks.values(),key=len)
    gaps=[v[2]-u[4]for u,v in zip(main,main[1:])]
    return ''.join(v[1]for v in main),sum(g>11 for g in gaps),round(min([0]+gaps),2)
   u,ng,um=describe(upper);l,m,lm=describe(lower)
   yield [p.number+1,i,round(a,2),round(c,2),round(b,2),u,l,ng,m,um,lm]
def analyze(pdf,folder):
 folder.mkdir(parents=True,exist_ok=True)
 h=sha(pdf)
 with fitz.open(pdf) as doc:data=list(groups(doc))
 counts=collections.Counter()
 bypage=collections.defaultdict(list)
 rows=[]
 codes=lambda s:' '.join(f'{ord(x):04X}' for x in s)
 for n,i,x0,x1,y,u,l,ng,m,um,lm in data:
  backward=min(um,lm)<-2.5
  vote='forward'
  if backward:
   if re.fullmatch('[TFU]+',l)or (re.fullmatch('[012/]+',l) and any(x in u for x in ('∧','∨','→','¬'))):vote='inspect-table'
   else:vote='inspect-direction'
   bypage[n].append((i,x0,x1,y,vote))
  counts[vote]+=1
  rows.append([n,i,x0,x1,y,codes(u),codes(l),ng,m,um,lm,vote])
 dump(folder/'BASELINES.tsv','page sequence x0_pt x1_pt y_pt upper_unicode_hex lower_unicode_hex upper_gaps lower_gaps upper_min_gap_pt lower_min_gap_pt disposition',rows)
 out=[]
 with fitz.open(pdf)as doc:
  for n,items in bypage.items():
   pg=doc[n-1]
   clip=fitz.Rect(min(t[1] for t in items)-20,min(t[3]for t in items)-22,max(t[2]for t in items)+20,max(t[3]for t in items)+32)&pg.rect
   name=folder/f'{n:04d}.png'
   pg.get_pixmap(dpi=175,clip=clip).save(name)
   out.append([n,','.join(str(t[0])for t in items),name.name,sha(name)])
 dump(folder/'DETAILS.tsv','page sequences file image_sha256',out)
 summary=dict(pdf_sha256=h,candidates=len(rows),classes=dict(counts),wide_upper_gaps=sum(r[7]>0 for r in rows),flagged_pages=len(out),details_sha256=sha(folder/'DETAILS.tsv'),baselines_sha256=sha(folder/'BASELINES.tsv'))
 save(folder/'RESULT.json',summary)
 print(folder.name,summary)
 return counts
def gate(t):
 if t in ('ctrl','fixed'):
  stats=analyze(R/'proof_trials'/t/'proofs.pdf',R/'bar_trials'/t)
  if t=='ctrl':assert stats['inspect-direction']>=180
  else:assert not stats['inspect-direction'] and not stats['inspect-table']
 else:
  p,b,d=paths(t)
  pdf=d/p.name
  assert sha(pdf)==load(d/'GATES.json')['pdf_sha256']
  stats=analyze(pdf,R/'structure/bars'/t)
  assert not stats['inspect-direction']
def review(t):
 folder=R/'structure/bars'/t
 notes=[r.split(' ',1) for r in sys.stdin.read().splitlines()if r]
 out=[]
 for row,(n,text)in zip(read(folder/'DETAILS.tsv'),notes,strict=True):
  assert row['page']==n and sha(folder/row['file'])==row['image_sha256']
  out.append([n,row['image_sha256'],text,'pass'])
 dump(folder/'VISUAL.tsv','page image_sha256 observation verdict',out)
if __name__=='__main__':
 for t in sys.argv[2:]:(gate if sys.argv[1]=='scan'else review)(t)
