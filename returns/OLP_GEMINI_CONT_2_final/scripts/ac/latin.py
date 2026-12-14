# SPDX-License-Identifier: MIT
"""Physical order of accented and mixed-font Latin runs inside Classical Arabic paragraphs."""
import collections,unicodedata
from functools import lru_cache
from reader_common import *
@lru_cache(None)
def latin(c):
 return "LATIN" in unicodedata.name(c,"") and unicodedata.category(c).startswith('L')

def tokens(page):
 runs=collections.defaultdict(list)
 for i,s in enumerate(page.get_texttrace()):
  if s["dir"]!=(1.,0.):continue
  f=s['font']
  if not ('Scheherazade' in f or 'GyrePagella' in f):continue
  for ch,_,(x,y),box in s['chars']:
   c=chr(ch)
   if latin(c):runs[round(y,1)].append((x,box[2],c,f,i,s['size']))
 for y,gl in runs.items():
  word=[]
  for g in sorted(gl)+[None]:
   if word and (not g or g[0]-word[-1][1]>max(.4,.1*word[-1][-1])):
    txt=''.join(z[2]for z in word)
    if len(txt)>=3 or not txt.isascii():
     flags=[]
     if not txt.isascii():flags.append('accent')
     if any(a[3]!=b[3]for a,b in zip(word,word[1:])):flags.append('mixed-font')
     if any(a[4]>b[4]for a,b in zip(word,word[1:])):flags.append('reverse')
     yield txt,','.join(flags),round(word[0][0],2),y
    word=[]
   if g:word.append(g)

def scan(pdf):
 rows=[];words=collections.Counter()
 with fitz.open(pdf)as doc:
  for n,page in enumerate(doc,1):
   for word,flags,x,y in tokens(page):
    words[word]+=1
    if flags:rows.append([n,word,flags,x,y])
 return words,rows
def check(t):
 p,b,d=paths(t)
 src=d/p.name
 h=sha(src)
 assert load(d/'GATES.json')['pdf_sha256']==h
 z=R/'structure/latin_order'
 counts,rows=scan(src)
 out=z/(t+'.tsv')
 dump(out,'page word_in_x_order features left_pt baseline_pt',rows)
 bad=[r for r in rows if 'reverse' in r[2]]
 info=dict(target=t,pdf_sha256=h,latin_runs=sum(counts.values()),flagged=len(rows),reverse=len(bad),evidence_sha256=sha(out))
 save(z/(t+'.json'),info)
 print(t,info,flush=True)
 assert not bad,bad[:20]
if __name__=='__main__':
 for t in sys.argv[1:]:check(t)
