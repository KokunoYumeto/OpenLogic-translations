# SPDX-License-Identifier: MIT
"""Inspect AMS display-tag parentheses on the physical right of each Persian reader.
Pass a document to collect() to find physical tag pairs.

The baseline identifies the tag class, not mathematical subscripts.
"""
import argparse, collections, csv, fitz, hashlib, json, re
from pathlib import Path
D=Path('run/records/fa/structure/math_tags')
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def write(p,fields,rows):
 with p.open('w')as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(fields.split())
  w.writerows(rows)
def collect(doc):
 for i,page in enumerate(doc,1):
  rows=collections.defaultdict(list)
  for s in page.get_texttrace():
   for c,g,(x,y),bb in s['chars']:
    if x>350 and c!=32:rows[round(y,1)].append((x,chr(c),bb[2],s['font'],g))
  for y,got in rows.items():
   line=sorted(got)
   if not line:continue
   xx,cc,bb,ff,gid=line[-1]
   if cc not in '()' or 'Scheherazade' not in ff or min(abs(bb-v)for v in (540,515.09))>.8:continue
   for k in range(len(line)-2,-1,-1):
    x,c,b,font,lg=line[k]
    if c not in '()' or 'Scheherazade' not in font:continue
    if xx-x>118 or k and x-line[k-1][2]<=3:break
    body=''.join(n[1] for n in line[k+1:-1])
    if re.fullmatch(r'[0-9]+\.[0-9]+',body):key='automatic'
    elif body in ('Q','K','dual','W','T','B','4','5','*','Dual'):key='manual-symbol'
    elif body in ('ضرف','فرطودهبk+1ندوزفا'):key='manual-prose'
    elif len(doc)==1 and body in ('1','2'):key='automatic'
    elif c+cc==')(':key='unexpected'
    else:break
    verdict='pass' if c+cc=='()' and lg!=gid else 'finding'
    yield (i,round(x,2),round(bb,2),y,key,ord(c),lg,ord(cc),gid,verdict)
    break
