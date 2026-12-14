# SPDX-License-Identifier: MIT
"""Pair LuaLaTeX proof starts and PDF end marks, using physical named destinations and the same job's aux."""
import csv,fitz,json,re
from st_qed import arguments,digest

def starts(path,doc):
 anchors=doc.resolve_names()
 entries=[]
 for line in path.read_text().splitlines():
  if r'\contentsline {proof}' not in line:continue
  # The PDF anchor counter may advance in the course of a display or list.
  m=re.search(r'\}\{(\d+)\}\{.*\}\}\{\\babelsublr\s*\{([^{}]+)\}\}\{(proof\.[^{}]+)\}',line)
  assert m and int(m[1])==len(entries)+1,line[:200]
  dst=anchors[m[3]]
  assert 0<=dst['page']<len(doc)
  entries.append([int(m[1]),m[2],dst['page']+1,m[3]])
 assert len({e[3]for e in entries})==len(entries)
 return entries

def check(p,pdf,d):
 f=p.with_suffix('.aux')
 info=json.loads((d/'QED.json').read_text())
 assert digest(pdf)==info['pdf_sha256']
 with fitz.open(pdf) as doc:
  entries=starts(f,doc)
  assert info['pages']==len(doc)
 raw=digest(p)
 if raw!=info['pdf_sha256']:
  with fitz.open(p) as doc:assert len(doc)==info['pages'] and entries==starts(f,doc)
 with (d/'QED.tsv').open() as fh:marks=list(csv.DictReader(fh,delimiter='\t'))
 assert all(m['sha256']==info['pdf_sha256'] for m in marks)
 exact=len(entries)==len(marks)==info['located']
 print(d.name,'proof starts',len(entries),'squares',len(marks))
 marks.sort(key=lambda z:(int(z['page']),float(z['y0_pt'])))
 flags=[]
 with (d/'QED_BINDINGS.tsv').open('w') as fh:
  w=csv.writer(fh,delimiter='\t',lineterminator='\n')
  w.writerow('proof printed_start physical_start anchor physical_end page_marker next_proof_or_last_page start_end_order'.split())
  for j,e in enumerate(entries):
   k=int(marks[j]['page']) if j<len(marks) else 0
   end=entries[j+1][2] if j+1<len(entries) else info['pages']
   match='within' if e[2]<=k<=end else 'inspect'
   if match=='inspect':flags.append([e[0],e[2],k,end])
   w.writerow([*e,k,marks[j]['marker'] if k else '',end,match])
 print(d.name,'page range flags',len(flags),flags[:20])
 info.update(aux_sha256=digest(f),compiled_pdf_sha256=raw,numbered_proofs=len(entries),equal_counts=exact,proof_page_flags=flags)
 (d/'QED.json').write_text(json.dumps(info,ensure_ascii=False,indent=2)+'\n')
 if not exact or flags:raise ValueError('The proof boundaries and the PDF endmarks require individual review.')

if __name__=='__main__':
 for raw,pdf,d,_ in arguments():check(raw,pdf,d)
