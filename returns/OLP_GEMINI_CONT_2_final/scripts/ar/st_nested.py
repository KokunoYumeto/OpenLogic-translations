# SPDX-License-Identifier: MIT
"""Audit inline mathematical expressions hidden by normalization of text inside displays."""
import re,collections,csv,sys
from pathlib import Path
import st_audit as audit
def math(s):
 t=audit.clean(s)
 starts=re.compile(r'\\(?:text|textrm|mbox|intertext|shortintertext|tag)\s*\{')
 pairs=[]
 for head in starts.finditer(t):
  n=1
  for m in re.finditer(r'(?<!\\)[{}]',t[head.end():]):
   n+=1 if m[0]=='{' else -1
   if n==0:break
  else:raise ValueError(t[head.start():head.start()+120])
  for x in audit.formulas.MATH_SEG.finditer(t,head.end(),head.end()+m.start()):pairs.append((audit.nmath(x[0]),audit.line(s,x.start()),x[0]))
 return pairs
def main(root=Path('baseline/ar'),dest=Path('ar_temp/structure/NESTED.tsv')):
 counts=collections.Counter()
 with dest.open('w') as h:
  w=csv.writer(h,delimiter='\t',lineterminator='\n');w.writerow('file en_count ar_count en_only ar_only'.split())
  for f in sorted(Path('trees/en/content').rglob('*.tex')):
   file=f.relative_to('trees/en');g=root/file
   if not g.is_file():continue
   a,b=math(f.read_text()),math(g.read_text());c,d=audit.compare(a,b)
   counts.update(files=1,en=len(a),ar=len(b),with_deltas=int(bool(c or d)))
   w.writerow((file,len(a),len(b),','.join(str(k[1])for k in c),','.join(str(k[1])for k in d)))
   if c or d:print(file,*[[(v[1],v[0][:55]) for v in u][:8]for u in [c,d]])
 print(counts)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
