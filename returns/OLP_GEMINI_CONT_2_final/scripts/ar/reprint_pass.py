# SPDX-License-Identifier: MIT
"""Inspect a complete engine pass without treating its PDF as a final reader.
For a superseded pass, retain the PDF and log. For the last, use the actual
producing log and copy only the comparisons alongside the current evidence.
"""
from pass_notes import *
from pages import pdfpaths
from st_tag_audit import collect as tags
from st_direction import tokens
from collections import Counter
from eh_rtl import inspect,SEQUENCE
import os
def check(t,n):
 pdf,b,d=pdfpaths(t)
 trial=n>0
 p=Path('ar_temp','final'+str(n),t,pdf.name) if trial else pdf
 q=p.with_suffix('.log')
 text=(b/'console').read_text(errors='replace')
 passes=len(re.findall(r"^Run number [0-9]+ of rule 'lualatex'",text,re.M))
 assert passes>n if trial else 'Latexmk: All targets' in text
 rec=path/('ar-reprint'+str(n))/t if trial else D/'toolchain/print'/t
 rec.mkdir(exist_ok=True,parents=True)
 old=path/'ar-initial/builds'/t
 before=json.loads((old/'GATES.json').read_text())
 a=q.read_text(errors='replace')
 if trial:
  r=copy_trial(rec,p,['.aux'])
  dump(rec/'PASS.tsv','pdf sha256 pages log_sha256 saved_log_sha256'.split(),[r])
 else:
  raw=json.loads((d/'NATIVE.json').read_text())
  assert raw['engine_log']==digest(q) and raw['sha256']==digest(p)
 def peak(key):
  return max(map(int,re.findall('OLP-'+key+'=([0-9]+)',a)),default=0)
 calls={'surname':peak('LUKASIEWICZ-SCOPE'),'refs':peak('ALIGN-REFERENCE-SCOPE'),
        'table':a.count('OLP-TABLE-STRUT='),'bio':a.count('OLP-PETER-NAME-SCOPE='),
        'model':a.count('OLP-LS-DIAGRAM=lower2pt'),'loop':a.count('OLP-FILTRATION-COLUMN=10pt'),
        'circles':a.count('OLP-TREE-SPACING=0.95cm')}
 print(t,'pass',n or passes,'calls',calls,flush=True)
 assert list(calls.values())==[25,29,10,2,1,2,4 if 'machrek' in t else 0],calls
 with fitz.open(old/pdf.name) as orig,fitz.open(p) as doc:
  assert not doc.is_repaired
  newtags=sorted(tags(doc))
  reversed_tags=[v for v in newtags if v[-1]!='pass']
  positions=[]
  for i,pg in enumerate(doc,1):
   for word,flags,x,y in tokens(pg):
    if 'reverse' in flags or word in ('Łukasiewicz','Rózsa','Politzer','Eötvös','Loránd','University'):positions.append([i,word,flags,x,y])
  count=Counter(w for i,w,f,x,y in positions)
  badwords=[z for z in positions if 'reverse' in z[2]]
  dump(rec/'NAME_RUNS.tsv','page spelling features left_pt baseline_pt'.split(),positions)
  refs=[]
  for x,seq in zip(([353,369,371] if t=='debug' else [368,383,385]),SEQUENCE):
   for i in (x-1,x,x+1):
    scope=[r for r in inspect(doc[i-1])]
    found=False
    for j in range(len(scope)):
     group=scope[j:j+len(seq.split())]
     if [v[4]for v in group]==seq.split():
      refs+=group;found=True;break
    if found:break
  assert len(refs)==29
  dump(rec/'ALIGN.tsv','page baseline_pt left_pt right_pt step left_glyph right_glyph'.split(),refs)
  unresolved=sum(r[-2:]!=['(',')']for r in refs)
  oldc=orig.get_toc();newc=doc.get_toc()
  title_changes=sum(r[:2]!=s[:2]for r,s in zip(oldc,newc))+abs(len(oldc)-len(newc))
  shifts=[(i,r[2],s[2])for i,(r,s)in enumerate(zip(oldc,newc),1)if r[2]!=s[2]]
  dump(rec/'OUTLINE_CHANGES.tsv','row prior_page current_page'.split(),shifts)
  record=dict(target=t,pass_number=n or passes,role='superseded' if trial else 'native',sha256=digest(p),raw_log_sha256=digest(q),prior_sha256=before['pdf_sha256'],prior_pages=len(orig),pages=len(doc),callbacks=calls,tag_pairs=len(newtags),reversed_tags=len(reversed_tags),aligned_references=len(refs),reversed_references=unresolved,correct_surnames=count['Łukasiewicz'],reversed_names=len(badwords),bookmarks=len(newc),outline_title_changes=title_changes,moved_starts=len(shifts))
  (rec/'PRINT.json').write_text(json.dumps(record,indent=2)+'\n')
  print(record,flush=True)
  assert not reversed_tags and not unresolved
  if trial and n==1:
   assert not newc and title_changes==len(oldc) and 'Rerun to get outlines right' in a
  else:assert not title_changes
  if not trial:assert not badwords and count['Łukasiewicz']==28
if __name__=='__main__':check(sys.argv[1],int(sys.argv[2]))
