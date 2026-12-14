# SPDX-License-Identifier: MIT
"""Find the paired display delimiters at the left of a native Classical Arabic text block.
The font substitutes mirrored glyphs in TRT runs. Unicode parenthesis codes and
glyph IDs are both recorded, and all non-numeric cases receive enlarged views.
The PDF CMap assigns the first encountered parenthesis character to each glyph.
The Scheherazade outlines at glyph IDs 12 and 13 identify the actual shapes.
"""
import collections, re
def candidates(doc):
 for i,page in enumerate(doc,1):
  rows=collections.defaultdict(list)
  for s in page.get_texttrace():
   for c,g,(x,y),bb in s['chars']:
    if x<245 and c!=32:rows[round(y,1)].append((x,chr(c),bb[2],s['font'],g))
  for y,got in rows.items():
   line=sorted(got)
   if not line:continue
   for index,(xx,cc,bb,ff,gid)in enumerate(line):
    if cc not in '()' or 'Scheherazade'not in ff or xx>116:continue
    if index and xx-line[index-1][2]<3:continue
    for k in range(index+1,len(line)):
     x,c,b,font,rg=line[k]
     if c not in '()' or 'Scheherazade' not in font:continue
     if x-xx>133 or (k+1<len(line) and line[k+1][0]-b<3):break
     body=''.join(n[1] for n in line[index+1:k])
     if not body:break
     if re.fullmatch(r'[٠-٩]+\.[٠-٩]+',body):key='automatic'
     elif re.search(r'[ء-ي]',body):key='manual-prose'
     else:key='manual-symbol'
     verdict='pass' if set(cc+c)==set('()') and gid==12 and rg==13 else 'finding'
     yield (i,round(xx,2),round(b,2),y,key,ord(cc),gid,ord(c),rg,verdict),body
     break
def collect(doc):
 for row,body in candidates(doc):
  if min(abs(row[1]-v)for v in (73.75,98.65))>.85:continue
  yield row
