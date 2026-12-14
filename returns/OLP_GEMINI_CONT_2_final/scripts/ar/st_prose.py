# SPDX-License-Identifier: MIT
"""Find asymmetric prose spans by corresponding formula, reference, list and environment anchors.
Initial sync scratch output had lines relative to the TeX body. Here numbers are file lines.
prose_full.tsv is the raw triage pool, other.tsv the non-sync subset, focused.tsv
the long or sentence-rich outliers for an additional manual check across all 722 files.
Columns: score, sync rows, file, en_first, en_last, ar_first, ar_last, English letters,
Arabic letters, extra Arabic stops, English prose span, Arabic prose span.
"""
from st_audit import *
import math
def clean(s):
 s=re.sub(r'(?<!\\)%.*',lambda m:' '*len(m[0]),s)
 m=re.search(r'\\begin\{document\}(.*)\\end\{document\}',s,re.S)
 return re.sub(r'[^\n]', ' ',s[:m.start(1)])+m[1] if m else s
def read(f):
 with open(f) as h:return list(csv.DictReader(h,delimiter='\t'))
def parts(s):
 s=clean(s)
 m=formulas.MATH_SEG
 out=[]
 for y in m.finditer(s):out.append((nmath(y[0]),y.start(),y.end()))
 for y in re.finditer(r'\\(?:begin|end)\{[^{}]+\}|\\item\b|\\ol(?:label|ref)(?:\[[^\]]*\])?\{[^{}]+\}',s):
  if not any(a<=y.start()<b for _,a,b in out):out.append((y[0],y.start(),y.end()))
 return [('first',0,0)]+sorted(out,key=lambda x:x[1])+[('last',len(s),len(s))]
def count(t):
 t=re.sub(r'\\[a-zA-Z@]+|[{}]',' ',t)
 return sum(x.isalpha()for x in t)
def scan(root='ar_temp/prose'):
 rows=[];allcount=0
 bypath={}
 for r in read('run/records/ar/sync/INITIAL.tsv'):bypath.setdefault(r['file'],[]).append(r['row'])
 for f in P('trees/en/content').rglob('*.tex'):bypath.setdefault(str(f.relative_to('trees/en')),['none'])
 for f,ids in bypath.items():
  if not P(root,f).is_file():continue
  a,b=(clean(P(r,f).read_text(encoding='utf-8-sig'))for r in ('trees/en',root))
  x=parts(a);y=parts(b)
  z=difflib.SequenceMatcher(a=[v[0]for v in x],b=[v[0]for v in y],autojunk=False)
  seq=[(i+k,j+k)for i,j,n in z.get_matching_blocks()for k in range(n)]
  for (u,v),(i,j) in zip(seq,seq[1:]):
   x1,x2=x[u][2],x[i][1];y1,y2=y[v][2],y[j][1]
   ee=a[x1:x2];mm=b[y1:y2];l=count(ee);h=count(mm)
   if h==l==0:continue
   allcount+=1
   ends=mm.count('.')-ee.count('.')
   rank=(h-.96*l)/math.sqrt(l+9) + (ends>0 and h>=30)*2
   if rank>4 and h>=20:
    rows.append([round(rank,1),','.join(ids),f,line(a,x1),line(a,x2),line(b,y1),line(b,y2),l,h,ends,normw(ee),normw(mm)])
 print('files',len(bypath),'units',allcount,'candidates',len(rows))
 P('ar_temp/prose').mkdir(exist_ok=True)
 for name,pick in [('prose_full',rows),('other',[r for r in rows if r[1]=='none']),('focused',[r for r in rows if focus(r)])]:
  with open('ar_temp/prose/'+name+'.tsv','w') as q:
   w=csv.writer(q,delimiter='\t');w.writerows(sorted(pick,reverse=True))
  print(name,len(pick))
def focus(r):
 rank=r[0];l,h,ends=r[7:10]
 return rank>=14 and h>50 or ends>0 and h-l>35 or rank>=9 and h-l>75
def normw(t):return ' '.join(t.split())
if __name__=='__main__':scan(*sys.argv[1:])
