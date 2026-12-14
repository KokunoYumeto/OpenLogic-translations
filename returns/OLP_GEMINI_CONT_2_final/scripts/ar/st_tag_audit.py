# SPDX-License-Identifier: MIT
"""Inspect AMS display-tag parentheses on the physical right of each Arabic reader.
Run with "before" for the superseded PDFs, or "after" for the final linked builds.
The target name can be repeated. A trial command reads a single probe page.
The baseline identifies the tag class, not mathematical subscripts.
"""
import argparse, collections, csv, fitz, hashlib, json, re
from pathlib import Path
D=Path('run/records/ar/structure/math_tags')
S=Path('run/records/superseded/ar-tags')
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
    elif body in ('ءارقتسالاضرف','نيفرطلاىلاk+1ةفاضا'):key='manual-prose'
    elif len(doc)==1 and body in ('1','2'):key='automatic'
    elif c+cc==')(':key='unexpected'
    else:break
    verdict='pass' if c+cc=='()' and lg!=gid else 'finding'
    yield (i,round(x,2),round(bb,2),y,key,ord(c),lg,ord(cc),gid,verdict)
    break
def inspect(p,d,t,mode):
 h=sha(p)
 d.mkdir(parents=True,exist_ok=True)
 r=d/(t+'.json')
 if r.exists():assert json.loads(r.read_text())['sha256']==h
 with fitz.open(p)as doc:
  n=len(doc)
  rows=sorted(collect(doc))
 stats=collections.Counter(row[4] for row in rows)
 flags=collections.Counter(row[0] for row in rows if row[-1]!='pass')
 write(d/(t+'.tsv'),'physical_page x0_pt x1_pt baseline_pt tag_class left_codepoint left_gid right_codepoint right_gid verdict',rows)
 write(d/(t+'_PAGES.tsv'),'page checked_tag_pairs outward_or_malformed verdict',[(page,total,flags[page],'finding' if flags[page] else 'pass')for page,total in sorted(collections.Counter(row[0]for row in rows).items())])
 summary=dict(pdf=p.name,sha256=h,pages=n,tag_pairs=len(rows),classes=dict(stats),outward_or_malformed=sum(flags.values()),flagged_pages=dict(sorted(flags.items())))
 r.write_text(json.dumps(summary,indent=2)+'\n')
 print(t,summary,flush=True)
 if mode=='trial':assert len(rows)==17;return
 expected={'automatic':116,'manual-symbol':39 if t=='debug' else 41}
 if t!='debug':expected['manual-prose']=2
 assert stats==expected,(stats,expected)
 if mode=='after':assert not flags
if __name__=='__main__':
 p=argparse.ArgumentParser()
 p.add_argument('mode',choices=['before','after','trial'])
 p.add_argument('targets',nargs='+')
 p.add_argument('--base',type=Path)
 opt=p.parse_args()
 for t in opt.targets:
  if opt.mode=='trial':inspect(S/(t+'.pdf'),S/'tag_counts',t,'trial');continue
  assert t in ['complete','complete_machrek','debug']
  d=(opt.base or (Path('run/records/superseded/ar-initial/builds') if opt.mode=='before' else Path('run/releases/ar/builds')))/t
  gate=json.loads((d/'GATES.json').read_text())
  pdf=d/gate['pdf']
  assert gate['automatic_gate'] and sha(pdf)==gate['pdf_sha256']
  inspect(pdf,D/opt.mode,t,opt.mode)
