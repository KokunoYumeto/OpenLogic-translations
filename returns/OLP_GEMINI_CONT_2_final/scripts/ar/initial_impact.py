# SPDX-License-Identifier: MIT
"""Tie the three extra groups of findings about the previous PDFs to their individual records."""
from edits import *
import shutil
from pages import redact
def impact():
 rows=[]
 for t in ('complete','complete_machrek','debug'):
  p=D/'structure/math_tags/before'/(t+'.tsv')
  a=collections.defaultdict(list)
  for r in read(p):
   if r['verdict']=='finding':
    assert (r['left_gid'],r['right_gid'])==('13','12')
    a[int(r['physical_page'])].append(r['baseline_pt'])
  for n,y in a.items():
   marks=', '.join(y)
   rows.append([t,n,f"An enlarged right margin check at {marks} pt shows reversed manual tag delimiters. The right parenthesis is on the left of the tag."])
  for n,z in zip(([353,369,371] if t=='debug' else [368,383,385]),[
      'Five references in the aligned minimization derivation have reversed outer parentheses, visible beside the Arabic justifications.',
      'Ten pairs enclosing steps of the second incompleteness proof face outwards. These reversed glyphs are inside the explanation column.',
      'Fourteen equation calls in the derivation for Löb have reversed brackets inside the aligned commentary.']):
   rows.append([t,n,z])
  if t!='debug':
   rows.append([t,503,'The upper arc of the reflexive arrow touches the last closing square bracket in the equality label of the filtration diagram.'])
   if t=='complete_machrek':
    rows.append([t,504,'Two negated labels lose the bottoms of their letters to the next pair of circles in the final column of the binary tree.'])
 dump(D/'INITIAL_DIRECTION.tsv','target page observations'.split(),rows)
def demo():
 out=R/'records/superseded/ar-figure'
 a=Path('ar_temp/figure/both')
 p=a/'locale/ar/check-fig-ar.pdf'
 log=p.with_suffix('.log')
 s=log.read_text(errors='replace')
 assert s.count('OLP-FILTRATION-COLUMN=10pt')==2 and s.count('OLP-TREE-SPACING=0.95cm')==4
 assert '1 page, 48187 bytes' in s and p.stat().st_size==48187
 (out/log.name).write_text(redact(s))
 shutil.copyfile(p,out/p.name)
 pic=a/'figures0.png'
 shutil.copyfile(pic,out/pic.name)
 table=out/'REVIEW.tsv'
 rows=read(table)
 if not any(x['image']==pic.name for x in rows):
  dump(table,list(rows[0]),[list(x.values()) for x in rows]+[[p.name,digest(p),1,pic.name,digest(pic),'The loop now clears the closing bracket at the upper left. All four rows of the binary tree show complete labels, including both negations and both lower descenders.','pass']])
if __name__=='__main__':impact();demo()
