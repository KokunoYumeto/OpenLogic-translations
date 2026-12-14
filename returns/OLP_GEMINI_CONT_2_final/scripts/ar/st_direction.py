# SPDX-License-Identifier: MIT
"""Check accent order in the Arabic readers by Latin letter positions.

Command: python -B run/scripts/ar/st_direction.py BEFORE_OR_AFTER TARGET...
BEFORE_OR_AFTER is "before" or "after". Use --base to point to an archived
builds folder in which each target has its PDF and GATES.json. A glyph has a
horizontal position regardless of the document's intended reading direction.
Read contiguous Latin letters from left to right at the same baseline. A
decrease in PDF trace order between adjacent glyph groups prompts inspection.
This checks Scheherazade and Pagella body words, titles, and citations. It
does not try to infer the order of detached words from the positions alone.
"""
import argparse, collections, csv, json, unicodedata
from pathlib import Path
from functools import lru_cache
import fitz
from edits import digest, D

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

def scan(t,d,base,phase):
 path=base/t
 gate=json.loads((path/'GATES.json').read_text())
 pdf=path/gate['pdf']
 h=digest(pdf)
 assert gate['automatic_gate'] and gate['pdf_sha256']==h
 d.mkdir(exist_ok=True,parents=True)
 report=d/f'{t}.json'
 if report.exists():assert json.loads(report.read_text())['pdf_sha256']==h
 names=collections.Counter()
 reversed_words=collections.Counter()
 rows=[]
 with fitz.open(pdf) as doc:
  assert len(doc)==gate['pages']
  for i,page in enumerate(doc,1):
   for txt,flags,x,y in tokens(page):
    names[txt]+=1
    if 'reverse' in flags:reversed_words[txt]+=1
    if not flags and txt not in ('Politzer','University'):continue
    rows.append((i,txt,flags,x,y))
 with open(d/f'{t}.tsv','w')as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(['physical_page','word_in_x_order','features','left_pt','baseline_pt'])
  w.writerows(rows)
 checked={s:names[s]for s in ['Łukasiewicz','Rózsa','Politzer','Eötvös','Loránd','University']}
 clear=not reversed_words and checked['Łukasiewicz']==28 and all(checked.values())
 result={'pdf_sha256':h,'pdf':pdf.name,'pages':gate['pages'],'latin_runs':sum(names.values()),
         'flagged_or_named_runs':len(rows),'reverse':dict(reversed_words),'names':checked,
         'status':'pass' if clear else 'inspect'}
 report.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
 print(t,result,flush=True)
 if phase=='after' and not clear:raise ValueError('Inspect the flagged forms before clearance.')

if __name__=='__main__':
 p=argparse.ArgumentParser()
 p.add_argument('phase',choices=['before','after'])
 p.add_argument('targets',nargs='+',choices=['complete','complete_machrek','debug'])
 p.add_argument('--base',type=Path,default=Path('run/releases/ar/builds'))
 opt=p.parse_args()
 for t in opt.targets:
  scan(t,D/'structure/latin_order'/opt.phase,opt.base,opt.phase)
